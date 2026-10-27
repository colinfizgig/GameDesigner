---
name: retire
description: Retire superseded work without deleting it: archive the page, write supersession at both ends, repoint links. Use when a page, design version, plan or claim has been replaced, or when a game's standing.md drops an item.
---

# Retire (forget without losing)

Memory comes in two tiers.
- **Hot:** what sessions load. That's `CLAUDE.md`, the index map, the handbook and skins, and in a game repo,
  `standing.md` and the accepted designs.
- **Archive:** append-only logs and `archive/` folders. These are read only to check a point, and are left out of
  the index, lint and default searches.

**A page replaced by another page:**
```
python tools/retire.py <old-slug> --by <new-slug> --why "..."            # Designer
python tools/retire.py <old-slug> --by <new-slug> --root <game repo>     # a game
```
This moves the page to `<folder>/archive/`, writes `status: superseded` with `superseded_by:` on the old page and
`supersedes:` on the new one, repoints the links, and logs it.

**A claim on a concept page overturned by a newer source:** don't delete it. Mark it *(superseded by [[...]],
date)*, keep the reasoning visible, and move it under a `### Superseded` heading at the end of the claims.

**A game's directions:** when Colin's ruling ends something, move it from its place in `standing.md` to "Ruled out"
(if a fresh seat might propose it again) or drop it. The direction log keeps the history. *Lock-in follows polish*:
before a game's playable landmark, almost everything is harvest.

**The log** rotates each month: `log/YYYY-MM.md`. `log.md` holds only the current month.
