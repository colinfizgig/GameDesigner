---
name: ingest
description: Ingest one source into the Designer: raw pointer, source page, concept claims graded, contradictions called out, index and log. Use when Colin adds a paper, article, talk or web page about how games, play, puzzles or stories work.
---

# Ingest one source

**First, scope.** A source about how games, play, puzzles, stories, motivation or design process work belongs here.
A source about a game's world (its period, places, technology, references) belongs in that game's repo:
`research/sources/` there, by the same steps, with `scope: project:<slug>`. Scope follows the subject, not the
reason it was read. When unsure, it belongs here.

1. **Raw.**
   - A PDF goes in `raw/papers/`, with its text extract in `raw/text/` (`=== [page N] ===` markers).
   - A web source gets a pointer note in `raw/web/<slug>.md`: URL, accessed date, license, our notes, never a copy
     of copyrighted text.
   - `raw/` is immutable after this.
2. **Source page:** `sources/<slug>.md`. Frontmatter (`CLAUDE.md` §5) plus `citation:` (APA 7), `url:`/`doi:`,
   `raw_artifact:` and `license:`. The body holds:
   - a one-paragraph summary;
   - 4–10 key claims, each with a page number and an evidence tag;
   - methods and limits (sample, genre, date);
   - "What this gives the Game Author";
   - links to the concepts it feeds.
3. **Concepts:** create or update the concept, framework and lit pages it touches.
   - Grade every claim: `[E]` empirical, `[M]` meta-analysis, `[P]` practitioner, `[T]` theory, `[S]` speculation.
   - Add a `> [!contradiction]` callout where it disagrees with a page, naming both sides.
   - Bump `updated:`.
4. **Compiled pages:** don't edit them silently. `python tools/lint.py` will list any handbook, instrument or skin
   page that is now older than a page it was compiled from; mark it `status: stale`, to recompile later.
5. **Record:** run `python tools/build_index.py`, then append `## [YYYY-MM-DD] ingest | <title>` to `log.md`.

For a batch, use parallel agents, one source each, with this skill as the brief. Then reconcile the concept pages
yourself, so that two agents never write the same page.
