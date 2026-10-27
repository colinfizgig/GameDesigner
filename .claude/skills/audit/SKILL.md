---
name: audit
description: Monthly provenance audit: sample graded claims and check them against the raw pages they cite, to catch summary drift. Use once a month, or after a large batch ingest or synthesis.
---

# Provenance audit

Compiled wikis drift: summaries of summaries move away from their sources. This audit samples and measures that.

1. Draw a seeded random sample of about 20 graded claims from `concepts/` (and 5 from `synthesis/`). Each must cite
   a source page number. Record the seed.
2. For each claim, a **separate agent** (not the one that wrote the page) reads the cited raw text page
   (`raw/text/<slug>.txt`, at the `[page N]` marker, or the web pointer's URL) and rules:
   - **supported**;
   - **overstated** (the grade or scope is wider than the source);
   - **unsupported**;
   - **misattributed**.
3. Fix what failed: correct the claim, lower its grade, or mark it. Note the fix on the page.
4. File `synthesis/audit-YYYY-MM.md` with the seed, the sample, the verdicts and the rate. Compare it with last
   month's. Log it as `audit`.
