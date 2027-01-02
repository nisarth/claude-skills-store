"""Fetch pages into memory (never to disk) and report malware signs.
Usage: python -I memscan.py <url> [<url> ...]   or   python -I memscan.py ALL <sites.csv with a "site" column>
Prints only addresses with a sign or a non 200 status."""
import re, sys, csv, urllib.request, concurrent.futures as cf

sys.stdout.reconfigure(encoding="utf-8")
PAT = {
    "_0x": r"_0x[0-9a-f]{4,6}",
    "kutly": r"kutly",
    "hidden iframe": r"<iframe[^>]+(?:display:\s*none|width=.?0\b|height=.?0\b)",
    "eval/atob/fromCharCode": r"eval\(|atob\(|fromCharCode\(",
    "document.write": r"document\.write\(",
}
UA = {"User-Agent": "Mozilla/5.0 (Linux; Android 14) Mobile"}


def get(u):
    if not u.lower().startswith(("http://", "https://")):
        return "NOT A WEB ADDRESS", ""
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40) as r:
            return r.status, r.read(5_000_000).decode("utf-8", "ignore")
    except Exception as e:
        return getattr(e, "code", "ERR"), ""


def defang(s):
    """Swap brackets so antivirus does not react to a printed snippet."""
    return s.translate(str.maketrans("<>()", "[]{}"))


def scan(u):
    s, h = get(u)
    out = {}
    head = h[:3000].lstrip("\ufeff \r\n\t").lower()
    if h and not head.startswith(("<!doctype", "<html", "<?xml")):
        out["code before page"] = defang(head[:60])
    for k, p in PAT.items():
        n = len(re.findall(p, h, re.I))
        if n:
            out[k] = n
    return u, s, out


urls = sys.argv[1:]
if not urls or urls[0] in ("-h", "--help"):
    sys.exit(__doc__)
if urls[:1] == ["ALL"]:
    urls = [r["site"].rstrip("/") + "/" for r in csv.DictReader(open(sys.argv[2] if len(sys.argv) > 2 else "discovery.csv", encoding="utf-8-sig"))]
with cf.ThreadPoolExecutor(8) as ex:
    for u, s, o in ex.map(scan, urls):
        if o or s != 200:
            print(s, u, o)
