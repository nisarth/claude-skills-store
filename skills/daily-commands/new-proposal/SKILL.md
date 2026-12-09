---
name: new-proposal
description: >-
  Command /new-proposal <client>: turn a brief (pasted, or in the client's folder) into a
  priced proposal in the user's format and voice, saved as Word and markdown. Creates the
  client folder if new. Use when the user types /new-proposal or says "quote this",
  "proposal for <client>", or "write up this lead".
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [daily-commands, proposal, sales]
---

# /new-proposal <client>

1. Resolve or create the client with `client-context` (new: ask the 5 basics).
2. Save the brief the user pasted to `clients/<slug>/BRIEF.md` (append if it exists).
3. If budget, deadline or goals are unclear, ask up to 3 questions (`grill-the-brief` style), then continue.
4. Run `my-services` for scope and price, then `my-proposal` for the document.
5. Output: file paths, price total, `TBD` items, and a 3-line cover email draft in `my-brand-voice` (draft only, not sent).
