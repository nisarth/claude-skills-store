---
name: prove-it
description: "Use before claiming work is done, fixed, working or passing, when the user asks to \"is it done\", \"did you actually test it\" or \"ship it\". Runs the smallest real check that could prove the claim wrong, shows the evidence, and states exactly what was checked and what was not."
---

# Prove It

A claim without a check is a guess. Before you say done, run the check.
Most bad "done" messages share one shape: the work probably is fine, and
nobody can tell from the message whether it was ever tried. This skill is
the habit that fixes that. It takes two minutes and it is the whole
difference between "trust me" and "here is the evidence".

## When This Skill Applies

This skill activates when the user's request involves:

- Claiming work is done, fixed, working, passing or ready
- Committing code or opening a pull request
- Reporting that a bug is gone or a test suite is green

## Process

### Step 1 — Name the claim

State in one sentence what exactly is supposed to work now. "The login
fix is in" is not a claim. "A user with a wrong password now sees the
error message instead of a blank page" is.

### Step 2 — Pick the smallest check that could prove it wrong

Match the check to the claim, smallest first:

| Claim | Smallest real check |
|---|---|
| A bug is fixed | Reproduce the bug on the old code, then show it gone on the new code |
| Code changed | The failing-then-passing test, or the existing suite for that area |
| A build or config change | Run the build or the command the config controls |
| Something visual | A screenshot, actually looked at, not just taken |
| A refactor changed nothing | The same tests, same results, before and after |
| Words only (docs, copy) | Say so. The check is names, links and commands spelled right |
| Data or migration | Row counts or a spot check against the source, before and after |

Reading the code again is not a check. If the smallest check is expensive
(a full end-to-end suite), run the cheap one now and name the expensive
one as unverified, with the command that would run it.

### Step 3 — Run it for real, after the last edit

Show the output, or a short summary that says where the full output
lives. Never report a result you did not see, and never reuse a result
from before the last change.

### Step 4 — State the scope plainly

"Checked X on Y" is honest. "The app works" from one passing test is
not. If you used a formal check, say whether it was exhaustive, bounded
or sampled, and on what model.

### Step 5 — Say what is unverified

If a check cannot run here, name it, say why, and say what would settle
it. An honest "not checked" beats a confident guess.

## Output Format

End with one plain sentence: what was checked, on what, and what was not
checked. Like: "Ran the 42 unit tests on this commit, all pass; the
export flow is not checked."

Before sending, score yourself. All five yes means you may say done:

1. Did I name the claim in one sentence?
2. Did a real check run after my last edit?
3. Can the reader see the output, or where it lives?
4. Did I state the scope (what the check covered, on what)?
5. Did I name anything that is still unverified?

A no on 2 means do not say done yet. A no on 5 usually means the message
is about to overclaim.

## Examples

### Example Input

> fix the login bug and tell me when it's done

### Example Output

Good:

> Fixed. The wrong-password case showed a blank page; the new test
> `test_wrong_password_shows_error` failed before the change and passes
> now. Full suite: 42 passed. The reset-password email is not checked,
> it needs a mail server this machine does not have.

Bad:

> Fixed the login bug, should work now.

Nothing in the bad version is checkable: no test named, no output, no
scope. "Should" is the tell.

Cannot run it here:

> The change is in and the unit tests pass (18 of 18). I could not run
> the browser check, there is no browser on this machine, so the layout
> at mobile width is unverified. `npm run test:visual` on a machine with
> a browser settles it.

## Best Practices

- Watch a new test fail first, or say you did not. A test that cannot fail proves nothing.
- Never report CI or tests from before the last change ("old green").
- Actually look at screenshots. The file existing is not evidence.
- Check more than the happy path; test the case that was broken.
- Effort is not evidence. "I spent an hour on it" proves nothing.
- Keep the claim the same size as the check. One route checked is not "the API works".

## Related Skills

- [testing-strategy](../testing-strategy/) — designs test plans up front; prove-it verifies a finished claim before you report it done

---

Part of the [100x Engineer Skill](https://github.com/DeadInternetStudios/100x-engineer-skill) suite (MIT). This skill works on its own; no other files needed.
