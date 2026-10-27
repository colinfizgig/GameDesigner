---
name: lint
description: Health-check the Designer (or a game repo with --root): mechanical lint plus the semantic checks only an LLM can do. Use periodically, after big ingests, and before commits that touch many pages.
---

# Lint

1. **Mechanical:** run `python tools/lint.py`, or `python tools/lint.py --root <game repo>` for a game. It reports:
   - broken and wanted links;
   - orphans;
   - missing frontmatter;
   - concept pages without `## Use`;
   - handbook wall terms and quotes;
   - generated-text markers outside game folders;
   - **stale compiles**: compiled pages older than a page they were compiled from.
2. **Semantic** (read, judge, fix or file):
   - contradictions not yet called out;
   - claims with no evidence tag;
   - concepts mentioned with no page;
   - superseded claims still standing (retire them with the `retire` skill);
   - **scope**: game-world research that has crept into the Designer (it moves to its game's `research/`), and
     design knowledge stuck in a game repo (propose it as a lesson);
   - studio pages older than the Ships of Thespis status log;
   - research gaps worth a search.
3. **The walls:**
   - scan `handbook/` for rubric or persona wording and for quotes;
   - check that generated text sits only in game repos;
   - read `tools/hooks/wall-log.jsonl` for any blocked attempts since the last lint, and report them to Colin.
4. Log it as `lint`, with counts.
