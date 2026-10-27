---
name: query
description: Answer a design question from the Designer's knowledge with wikilink citations, and file answers worth keeping. Use for any question about game design the vault might hold.
---

# Query

1. Read `index.md` (the map), then only the catalogues in `index/` that the question touches.
2. Narrow down with `python tools/find.py` (by type, domain, status, scope or text) rather than loading whole
   catalogues.
3. Read the pages, and answer with wikilink citations and the evidence grades. Say where the vault is thin, and
   where sources disagree.
4. If the answer is worth keeping, file it in `synthesis/`, run `build_index`, and log it as `query`.
