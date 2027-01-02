"""Offline scanner for a downloaded WordPress site copy (files and SQL dumps).

Usage:
  python -I scan_site_copy.py <folder or home-backup.tar.gz> [dump.sql(.gz) ...] --out report.md [--no-net]

What it does (reads only, except step 1):
  1. Blanks DB_PASSWORD and the 8 salts in every wp-config.php of the COPY (never the live site).
  2. Finds every WordPress install, its version, table prefix, plugins, themes, mu-plugins, drop-ins.
  3. Compares core and wordpress.org plugin files with the official checksums (needs internet,
     plain public API calls, nothing about the site is sent except plugin names and versions).
  4. Searches all files for injection and backdoor patterns, PHP in uploads, odd .htaccess/.user.ini.
  5. Searches SQL dumps for site URLs, admin users (logins only), spam comments and spam or code
     in posts and options.
Writes the full report to --out and prints a short summary.
"""
import argparse, gzip, hashlib, io, json, os, re, sys, tarfile, urllib.request
from collections import Counter, defaultdict

SECRET_KEYS = ["DB_PASSWORD", "AUTH_KEY", "SECURE_AUTH_KEY", "LOGGED_IN_KEY", "NONCE_KEY",
               "AUTH_SALT", "SECURE_AUTH_SALT", "LOGGED_IN_SALT", "NONCE_SALT"]
SECRET_RE = re.compile(r"""(define\(\s*['"](?:%s)['"]\s*,\s*)(['"]).*?\2(\s*\))""" % "|".join(SECRET_KEYS))
SPAM = ["casino", "betting", "slot", "poker", "viagra", "cialis", "pharmacy", "porn", "xxx", "escort",
        "loan", "replica", "usptlkj", "bet365", "1xbet", "togel", "gacor", "judi"]
SPAM_RE = re.compile(r"\b(?:%s)" % "|".join(SPAM), re.I)
CODE_PATTERNS = [
    ("eval of decoded data", r"eval\s*\(\s*(?:base64_decode|gzinflate|gzuncompress|str_rot13|strrev|\$)"),
    ("long base64 string", r"base64_decode\s*\(\s*['\"][A-Za-z0-9+/=]{200,}"),
    ("assert on input", r"assert\s*\(\s*\$_"),
    ("preg_replace /e", r"preg_replace\s*\(\s*['\"].{1,80}/[a-z]*e[a-z]*['\"]\s*,"),
    ("call from request input", r"\$_(?:POST|GET|REQUEST|COOKIE|SERVER)\s*\[[^\]]{1,40}\]\s*\("),
    ("create_function", r"create_function\s*\("),
    ("prepend or append file", r"auto_(?:prepend|append)_file"),
    ("echo script tag", r"(?:echo|print)\s*\(?\s*['\"]\s*<script"),
    ("hex escaped string", r"(?:\\x[0-9a-fA-F]{2}){20,}"),
    ("char code obfuscation", r"(?:chr\(\d+\)\s*\.\s*){10,}"),
    ("remote include", r"(?:include|require)(?:_once)?\s*\(?\s*['\"]https?://"),
    ("file write from request", r"file_put_contents\s*\([^;]{0,120}\$_(?:POST|GET|REQUEST)"),
    ("hidden div", r"display\s*:\s*none[^>]{0,200}>\s*<a\s"),
    ("hacker text", r"hacked\s+by|>\s*hacker\s*<"),
    ("obfuscated js (_0x names)", r"_0x[0-9a-f]{4,6}\s*[(=,]"),
    ("xor char code builder", r"fromCharCode\s*\(\s*\.\.\.|\^\s*\d{3,5}\s*;\s*\}\s*\)"),
    ("known bad domain", r"kutly\.|livedashboardkit"),
]
CODE_RES = [(n, re.compile(p, re.I)) for n, p in CODE_PATTERNS]
SCAN_EXT = {".php", ".phtml", ".php5", ".php7", ".inc", ".js", ".html", ".htm", ".ini", ".ico", ".txt", ".suspected"}


def defang(s):
    """Break up code in report snippets so antivirus does not quarantine the report."""
    return s.replace("<", "[").replace(">", "]").replace("(", "{").replace(")", "}").replace("eval", "ev-al").replace("http", "hxxp")


def rel(p, root):
    return os.path.relpath(p, root).replace("\\", "/")


def extract(tgz):
    dest = re.sub(r"\.tar\.gz$|\.tgz$", "", tgz) + "-extracted"
    if not os.path.isdir(dest):
        os.makedirs(dest)
        with tarfile.open(tgz) as t:
            t.extractall(dest, filter="data")
    return dest


def mask_configs(root, out):
    n = 0
    for d, _, files in os.walk(root):
        if "wp-config.php" in files:
            p = os.path.join(d, "wp-config.php")
            t = open(p, encoding="utf-8", errors="replace").read()
            t2, k = SECRET_RE.subn(lambda m: m.group(1) + "'REMOVED'" + m.group(3), t)
            if k:
                open(p, "w", encoding="utf-8").write(t2)
                n += k
    out.append(f"- Secrets blanked in wp-config.php copies: {n} values\n")


def php_header(path, field):
    try:
        t = open(path, encoding="utf-8", errors="replace").read(8192)
    except OSError:
        return ""
    m = re.search(r"^[ \t/*#@]*%s:\s*(.+)$" % re.escape(field), t, re.M | re.I)
    return m.group(1).strip() if m else ""


def get_json(url, cache):
    if url in cache:
        return cache[url]
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "site-copy-scanner"})
        with urllib.request.urlopen(req, timeout=30) as r:
            cache[url] = json.loads(r.read().decode("utf-8"))
    except Exception:
        cache[url] = None
    return cache[url]


def md5(p):
    h = hashlib.md5()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(65536), b""):
            h.update(b)
    return h.hexdigest()


def install_info(wp, root, net, cache, out, summary):
    name = rel(wp, root) or "."
    ver = ""
    vp = os.path.join(wp, "wp-includes", "version.php")
    if os.path.exists(vp):
        m = re.search(r"\$wp_version\s*=\s*'([^']+)'", open(vp, encoding="utf-8", errors="replace").read())
        ver = m.group(1) if m else ""
    cfg = open(os.path.join(wp, "wp-config.php"), encoding="utf-8", errors="replace").read()
    m = re.search(r"\$table_prefix\s*=\s*['\"]([^'\"]+)", cfg)
    prefix = m.group(1) if m else "wp_"
    m = re.search(r"define\(\s*['\"]DB_NAME['\"]\s*,\s*['\"]([^'\"]+)", cfg)
    db = m.group(1) if m else "?"
    out.append(f"\n## Install: {name}\n\n- WordPress {ver or 'unknown'}, table prefix `{prefix}`, database `{db}`\n")
    wc = os.path.join(wp, "wp-content")
    plugins = []
    pdir = os.path.join(wc, "plugins")
    if os.path.isdir(pdir):
        for slug in sorted(os.listdir(pdir)):
            sp = os.path.join(pdir, slug)
            if not os.path.isdir(sp):
                continue
            pv, pname = "", ""
            for f in os.listdir(sp):
                if f.endswith(".php"):
                    pname = php_header(os.path.join(sp, f), "Plugin Name")
                    if pname:
                        pv = php_header(os.path.join(sp, f), "Version")
                        break
            plugins.append((slug, pname, pv))
    out.append("\n| Plugin folder | Name | Version | Latest | Last updated | Changed files |\n|---|---|---|---|---|---|\n")
    for slug, pname, pv in plugins:
        latest = upd = changed = "-"
        if net:
            info = get_json(f"https://api.wordpress.org/plugins/info/1.2/?action=plugin_information&request[slug]={slug}", cache)
            if info and "version" in info:
                latest, upd = info["version"], str(info.get("last_updated", ""))[:10]
            else:
                latest = "not on wordpress.org (or closed)"
            sums = get_json(f"https://downloads.wordpress.org/plugin-checksums/{slug}/{pv}.json", cache) if pv else None
            if sums and "files" in sums:
                bad, extra = [], []
                known = sums["files"]
                for d, _, fs in os.walk(os.path.join(pdir, slug)):
                    for f in fs:
                        rp = rel(os.path.join(d, f), os.path.join(pdir, slug))
                        if rp not in known:
                            if f.endswith(".php"):
                                extra.append(rp)
                        else:
                            exp = known[rp].get("md5")
                            exp = exp if isinstance(exp, list) else [exp]
                            if md5(os.path.join(d, f)) not in exp:
                                bad.append(rp)
                changed = f"{len(bad)} changed, {len(extra)} extra php"
                for x in bad[:10] + extra[:10]:
                    summary.append(f"PLUGIN FILE CHANGED/EXTRA: {name} {slug}/{x}")
        out.append(f"| {slug} | {pname or '(no header, suspicious)'} | {pv} | {latest} | {upd} | {changed} |\n")
    for sub in ("themes",):
        tdir = os.path.join(wc, sub)
        if os.path.isdir(tdir):
            out.append("\nThemes: " + ", ".join(
                f"{t} {php_header(os.path.join(tdir, t, 'style.css'), 'Version')}" for t in sorted(os.listdir(tdir))
                if os.path.isdir(os.path.join(tdir, t))) + "\n")
    mu = os.path.join(wc, "mu-plugins")
    if os.path.isdir(mu) and os.listdir(mu):
        out.append("\nmu-plugins (run on every request, check each): " + ", ".join(os.listdir(mu)) + "\n")
        summary.append(f"MU-PLUGINS present in {name}: {', '.join(os.listdir(mu))}")
    drop = [f for f in os.listdir(wc) if f.endswith(".php") and f != "index.php"] if os.path.isdir(wc) else []
    if drop:
        out.append("\nDrop-ins / loose php in wp-content: " + ", ".join(drop) + "\n")
    if net and ver:
        sums = get_json(f"https://api.wordpress.org/core/checksums/1.0/?version={ver}&locale=en_US", cache)
        files = (sums or {}).get("checksums") or {}
        if isinstance(files, dict) and ver in files:
            files = files[ver]
        if files:
            bad = [f for f, h in files.items() if not f.startswith("wp-content/")
                   and os.path.exists(os.path.join(wp, f)) and md5(os.path.join(wp, f)) != h]
            extra = []
            for top in ("wp-admin", "wp-includes"):
                for d, _, fs in os.walk(os.path.join(wp, top)):
                    for f in fs:
                        rp = rel(os.path.join(d, f), wp)
                        if rp not in files and f.endswith(".php"):
                            extra.append(rp)
            extra += [f for f in os.listdir(wp) if f.endswith(".php") and f not in files and f != "wp-config.php"]
            out.append(f"\nCore check: {len(bad)} changed core files, {len(extra)} extra php files in core folders or root\n")
            for x in bad + extra:
                out.append(f"- {x}\n")
                summary.append(f"CORE FILE CHANGED/EXTRA: {name}/{x}")
        else:
            out.append("\nCore check: no checksums available for this version\n")
    return prefix


def scan_files(root, out, summary):
    hits = []
    newest = []
    for d, dirs, files in os.walk(root):
        for f in files:
            p = os.path.join(d, f)
            r = rel(p, root)
            ext = os.path.splitext(f)[1].lower()
            try:
                newest.append((os.path.getmtime(p), r))
            except OSError:
                pass
            low = r.lower()
            if "/uploads/" in low and ext in {".php", ".phtml", ".php5", ".php7"}:
                hits.append((r, 0, "php file in uploads", ""))
            if f in (".user.ini", "php.ini") or f == ".htaccess":
                t = open(p, encoding="utf-8", errors="replace").read()
                for i, line in enumerate(t.splitlines(), 1):
                    if re.search(r"auto_(prepend|append)_file|php_value|RewriteRule\s+.*https?://(?!%\{HTTP_HOST\})|SetHandler|AddHandler", line, re.I):
                        hits.append((r, i, "server config line", line.strip()[:160]))
                if f == ".htaccess" and "/uploads/" not in low and "/wp-content/" in low and "/cache/" not in low:
                    hits.append((r, 0, ".htaccess inside wp-content (check)", ""))
                continue
            if ext not in SCAN_EXT or os.path.getsize(p) > 5_000_000:
                continue
            t = open(p, encoding="utf-8", errors="replace").read()
            if ext == ".ico" and "<?php" in t:
                hits.append((r, 0, "php code inside .ico file", ""))
            for i, line in enumerate(t.splitlines(), 1):
                if ext in {".php", ".phtml", ".inc"} and len(line) > 3000 and re.search(r"[A-Za-z0-9+/=]{1000}", line):
                    hits.append((r, i, "very long encoded line", defang(line[:120])))
                for n, rx in CODE_RES:
                    if rx.search(line):
                        hits.append((r, i, n, defang(line.strip()[:160])))
                if ext in {".php", ".html", ".htm", ".js"} and SPAM_RE.search(line) and "lang" not in low and "/languages/" not in low:
                    hits.append((r, i, "spam word", defang(line.strip()[:160])))
    out.append(f"\n## Suspicious file lines ({len(hits)})\n\nPatterns also match some normal plugin code; the list is for a human check.\n\n")
    by = Counter(h[2] for h in hits)
    out.append("Counts: " + ", ".join(f"{k} {v}" for k, v in by.most_common()) + "\n\n")
    for r, i, n, s in hits[:600]:
        out.append(f"- `{r}:{i}` {n}: `{s.replace('`', '')}`\n")
    for r, i, n, s in hits:
        if n == "server config line" and re.search(r"auto_(prepend|append)_file", s, re.I):
            summary.append(f"PREPEND SETTING: {r}:{i} {s}")
        if n in ("obfuscated js (_0x names)", "xor char code builder", "known bad domain",
                 "prepend or append file", "php file in uploads", "php code inside .ico file", "eval of decoded data",
                 "echo script tag", "hacker text", "long base64 string", "call from request input"):
            summary.append(f"{n.upper()}: {r}:{i}")
    newest.sort(reverse=True)
    import datetime
    out.append("\n## 40 most recently changed files\n\n")
    for t, r in newest[:40]:
        out.append(f"- {datetime.datetime.fromtimestamp(t):%Y-%m-%d %H:%M} {r}\n")


def scan_dump(path, out, summary):
    op = gzip.open if path.endswith(".gz") else open
    name = os.path.basename(path)
    out.append(f"\n## Database dump: {name}\n\n")
    users, admins, opts = {}, set(), {}
    comments_total = comments_spam = 0
    spam_posts = Counter()
    finds = defaultdict(list)
    needles = {"obfuscated js": re.compile(r"_0x[0-9a-f]{4,6}|fromCharCode|kutly|livedashboardkit", re.I),
               "script tag": re.compile(r"<script", re.I), "php code": re.compile(r"<\?php|eval\(|base64_decode", re.I),
               "private address": re.compile(r"192\.168\.\d+\.\d+"), "hidden block": re.compile(r"display:\s*none", re.I)}
    with op(path, "rt", encoding="utf-8", errors="replace") as f:
        for line in f:
            m = re.match(r"INSERT INTO `(\w+)`", line)
            if not m:
                continue
            table = m.group(1)
            if table.endswith("_users"):
                for um in re.finditer(r"\((\d+),'([^']*)','", line):
                    users[um.group(1)] = um.group(2)
            elif table.endswith("_usermeta"):
                for um in re.finditer(r"\(\d+,(\d+),'\w*capabilities','([^']*)'", line):
                    if "administrator" in um.group(2):
                        admins.add(um.group(1))
            elif table.endswith("_options"):
                for key in ("siteurl", "home", "active_plugins", "template", "stylesheet"):
                    om = re.search(r"\(\d+,'%s','((?:[^'\\]|\\.)*)'" % key, line)
                    if om:
                        opts[key] = om.group(1)[:400]
            elif table.endswith("_comments"):
                for row in line.split("),("):
                    comments_total += 1
                    cm = re.search(r"(?:VALUES\s*\(|^\(?)(\d+),(\d+),", row)
                    if SPAM_RE.search(row):
                        comments_spam += 1
                        if cm:
                            spam_posts[cm.group(2)] += 1
                continue
            if table.endswith(("_posts", "_options", "_postmeta")):
                for label, rx in list(needles.items()) + [("spam word", SPAM_RE)]:
                    for hm in rx.finditer(line):
                        if len(finds[(table, label)]) < 8:
                            a = max(0, hm.start() - 80)
                            finds[(table, label)].append(defang(line[a:hm.end() + 80].replace("\n", " ")))
                        else:
                            finds[(table, label)].append("")
    for k in ("siteurl", "home", "template", "stylesheet", "active_plugins"):
        if k in opts:
            out.append(f"- {k}: `{opts[k]}`\n")
    out.append(f"- Users: {len(users)}. Administrators (logins): " + ", ".join(users.get(a, a) for a in sorted(admins)) + "\n")
    out.append(f"- Comments: {comments_total} rows, {comments_spam} with spam words; by post ID: {dict(spam_posts.most_common(10))}\n")
    summary.append(f"DB {name}: admins={','.join(users.get(a, a) for a in sorted(admins))} spam_comments={comments_spam}/{comments_total}")
    for (table, label), items in sorted(finds.items()):
        out.append(f"\n{table}: {label}, {len(items)} matches. Examples:\n")
        for s in [x for x in items if x][:5]:
            out.append(f"- `{s.replace('`', '')}`\n")
        if label == "obfuscated js":
            summary.append(f"DB {name}: OBFUSCATED JS in {table} ({len(items)})")
        if label in ("script tag", "php code", "hidden block", "spam word") and table.endswith("_options"):
            summary.append(f"DB {name}: {label} in {table} ({len(items)})")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("target")
    ap.add_argument("dumps", nargs="*")
    ap.add_argument("--out", required=True)
    ap.add_argument("--no-net", action="store_true")
    a = ap.parse_args()
    root = extract(a.target) if a.target.endswith((".tar.gz", ".tgz")) else a.target
    out, summary, cache = [f"# Site copy scan: {os.path.basename(a.target)}\n\n"], [], {}
    mask_configs(root, out)
    installs = sorted(d for d, _, fs in os.walk(root) if "wp-config.php" in fs)
    out.append(f"- WordPress installs found: {len(installs)}\n")
    for wp in installs:
        install_info(wp, root, not a.no_net, cache, out, summary)
    scan_files(root, out, summary)
    for d in a.dumps:
        scan_dump(d, out, summary)
    with open(a.out, "w", encoding="utf-8") as f:
        f.write("".join(out))
    print(f"Installs: {len(installs)}. Report: {a.out}")
    for s in summary[:60]:
        print(s)
    if len(summary) > 60:
        print(f"... {len(summary) - 60} more lines in the report")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
