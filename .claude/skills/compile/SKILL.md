---
name: compile
description: Recompile a handbook or instruments page from its concept pages, keeping the Goodhart and exemplar walls. Use when lint lists a stale compile or a handbook page is marked stale.
---

# Compile a handbook or instruments page

The handbook says how to *make*; the instruments say how work is *observed*. They draw on the same concepts, in
different words, and never share wording (`CLAUDE.md` §3).

1. Read the page in full, then the concept pages in its `compiled_from` that changed. Lint's "stale compile" lists
   them.
2. **For a handbook page**, read each concept page only up to its `### Instrument side` heading. Never open
   `instruments/`, `outputs/instrument-candidates/`, `held-out/`, game drafts or playtest transcripts.
3. **Write in our words:**
   - no quotes;
   - no reproduced framework text;
   - no rubric wording, thresholds, judge criteria or persona descriptions in the handbook;
   - no generated game text anywhere;
   - write the wanted manner, never the unwanted one.
4. **Keep the page's shape** (numbered practices, tensions, questions for the director).
   - Correct whatever the concepts now contradict.
   - Fold new guidance into an existing practice before adding one.
   - Mark thin grounding in a short parenthesis.
   - Grow by about a quarter at most, unless a whole topic was missing.
5. **Frontmatter:** `status: draft`, `updated:` today, and `compiled_from:` extended with every page used.
6. Run `python tools/lint.py`: no wall terms, no quotes, no broken links, and the page is off the stale list. Log it
   as `compile`.

Several pages can run in parallel, one agent each, with this skill as the brief. A handbook compile agent is an
author-side subagent, and the wall hook blocks it from the instrument folders.
