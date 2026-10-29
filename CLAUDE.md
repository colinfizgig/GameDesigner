# CLAUDE.md: the Game Designer

## 1. What this is
This repo is **the Designer**: the design knowledge and the working studio of a **Game Author**, an AI
designer-writer that takes direction from Colin and comes back with good game design *and* narrative.
- **A design-knowledge compiler.** Raw sources become graded concepts. Concepts compile into two walled outputs: the
  **handbook** (how to make) and the **instruments** (how work is observed). These shape the **skins and stages**
  of the Author Studio. **Folds** change the Author one at a time and are measured on real games. **Lessons** from
  those games come back as field reports.
- **Games live in their own repos.** `games.json` lists them; the default home is `../Games/<slug>/`. A game holds
  its own memory, design, world research, playtests and builds. Out of Bounds was the first, and the test bed.
- **Ships of Thespis** (`E:\projects2\Ripples_Colin_Riffs\1_Ships of Thespis\Ships_of_Thespis`, branch
  `game-designer`) holds the measured Author spec (`d1`, `d2`, …). This repo never writes to it. Colin carries
  folds across by hand.

Scope: everything Colin works on. Choice-based IF and narrative design (ink first); mechanical, board and card
games; game design broadly (motivation, evaluation, practice, the weird genre, LLM authorship).

## 2. The map
| Layer | Where | Notes |
|---|---|---|
| Raw | `raw/` | Immutable after ingest. Papers and text extracts (git-ignored, private study), web pointers, studio snapshots `raw/studio/<file>@<sha>.md`, game lessons `raw/games/<slug>/…@<sha>.md`. |
| Wiki | `sources/ concepts/ frameworks/ lit/ synthesis/ studio/ field-reports/` | Our words, cross-linked, claims graded. |
| Author-facing | `handbook/` | Compiled from the wiki. Safe to load into any author seat. |
| Instrument-facing | `instruments/`, `outputs/instrument-candidates/`, `held-out/` | How work is observed. **Never loaded into an author seat.** |
| Studio | `authoring/` (skins, stages, stances, engines, `game-template/`), `tools/author.py` | Read `authoring/README.md` before running a stage. |
| Proposals | `outputs/folds/`, `outputs/` | Fold candidates and plans. |
| Catalogue | `index.md` (one-screen map), `index/*.md` (generated) | `python tools/build_index.py` after any page change. |
| History | `log.md` (this month), `log/YYYY-MM.md` | Append-only: `## [YYYY-MM-DD] <op> \| <title>`. |

**Tools** (`tools/`, Python 3; each takes `--root <game repo>`):
- `build_index.py`;
- `lint.py`, the mechanical lint, including stale compiles;
- `find.py`, a frontmatter query;
- `retire.py`;
- `author.py`, the studio driver.

`tools/hooks/wall.py` enforces §3.

## 3. The walls (load-bearing)
1. **The Goodhart wall.** No rubric wording, house persona descriptions, thresholds or judge criteria in
   `handbook/`, skins' author sides, or anything an author seat loads. A concept can feed both sides, but each side
   is written separately, in different words. The Author learns *how to make* a meaningful choice, never *how one is
   scored*.
   - **Enforcement (soft):** the `wall.py` hook refuses every subagent except the instrument-side agents in
     `.claude/agents/` (critic, playtest-analyst, pitch-setter, exploiter) access to the three instrument folders
     and to each game's `playtests/*/instrument-side/`. It checks Read, Grep, Glob, Bash and PowerShell.
   - So author seats run as subagents, and instrument seats run as the named agents.
   - Refusals are logged to `tools/hooks/wall-log.jsonl`.
   - If the wall ever leaks, the instruments move to their own repo.
2. **The exemplar wall.** Text a model generated for a game never becomes an example in `handbook/`, `concepts/`,
   `instruments/`, a skin or a fold. Games may *describe* what happened; they never quote generated game text as a
   model of good work.
3. **Write the wanted manner, never quote the unwanted one.** A fold or handbook entry that names a bad behaviour
   plants it.
4. **Concepts and names, never prose.** Name frameworks (MDA, GameFlow, Ashwell's patterns); never reproduce
   them.
   - Wiki pages may hold short quotes: one sentence at most, attributed, with a page number.
   - Handbook, instrument, skin and fold pages hold none.

## 4. Scope and the membrane
- **Scope follows the subject.** A page about how games, play, puzzles, stories, motivation or design process work
  belongs here. A page about one game's world (its period, places, technology, references) belongs in that game's
  `research/`, whatever caused it to be read. When unsure, it belongs here.
- **Down:** a game repo reads the Designer: the studio, the handbook, the concepts. It never edits them; its
  `.claude/settings.json` denies it.
- **Up:** only through **lessons**. A lesson is written in the game's `lessons/` as an abstract claim in our words,
  with its evidence described, never quoted, and the game's SHA. It is taken in here with the `field-report` skill.
  Nothing else crosses.
- **Cross-repo references are plain text, never wikilinks:** `game:out-of-bounds/standing` here, and
  `designer:concepts/flow` there.

## 5. Page conventions
```yaml
---
title: <Title>
type: source | concept | framework | lit | studio | synthesis | field-report | handbook | instrument | fold | instrument-candidate | meta
status: stub | draft | mature | stale | superseded
domains: [narrative, choice, mechanics, systems, motivation, aesthetics, structure, process, evaluation, playtesting, weird, llm-authorship, gamification]
feeds: [handbook, instruments]          # concept/framework pages; [] if neither yet
evidence: empirical | practitioner | theoretical | mixed | speculative
scope: design                            # or project:<slug> (in a game repo)
sources: ["[[sources/...]]"]
compiled_from: ["[[concepts/...]]"]      # compiled pages: lint flags them stale when one of these changes
supersedes: / superseded_by:             # written at both ends (retire.py)
created: YYYY-MM-DD
updated: YYYY-MM-DD
---
```
- **Source and lit pages** also carry `citation:` (APA 7), `url:`/`doi:`, `raw_artifact:` and `license:`.
- **Links:** `[[concepts/meaningful-choice]]`, with the folder; slugs are kebab-case. **Redirects:** when two slugs
  merge, the loser is a short page tagged `redirect` that begins "See [[…]]".
- **Evidence grading** on every substantive claim: `[E]` empirical, `[M]` meta-analysis, `[P]` practitioner, `[T]`
  theory, `[S]` speculation. Cite raw text by page: `(Hunicke et al., 2004, p. 2)`.
- **Callouts:** `> [!contradiction]` (name both sides), `> [!question]`, `> [!studio]` (where a concept meets a
  measurement or a field report).
- **Page shapes:**
  - **concept:** a definition in our words; origin; graded claims; variants and contradictions; related; then
    `## Use`, with `### Author side` and `### Instrument side` (either may say "none").
  - **source:** citation, summary, 4–10 paged and graded claims, methods and limits, what it gives the Author, the
    concepts it feeds.
  - **framework:** its parts, purpose, critiques, concepts.
  - **handbook:** imperative craft in our words, linked back to its concepts.
  - **instrument:** what it observes, how, its noise, the concept it operationalises.
  - **field-report:** the lesson, its evidence and grade, the `game:` reference, what it confirms or contradicts.
  - **fold:** see the `fold` skill.

## 6. Memory and forgetting
- **Hot memory** is what sessions load: this file, the index map, the handbook, skins and stages, and in a game
  repo, `standing.md` and the accepted designs. Keep it small and current.
- **The archive** is append-only logs and `archive/` folders. It is read only to check a point, and is left out of
  the index, lint and default searches.
- **Retire, never delete.** Use the `retire` skill (`tools/retire.py`): the old page goes to `archive/`, with the
  supersession written at both ends and the links repointed. Overturned claims are marked superseded, not erased.
- **Compiled pages go stale by dependency.** When a page in a page's `compiled_from` changes, lint lists it.
  Recompile it with the `compile` skill. Never edit it silently.
- **Lock-in follows polish** (games). Before a game reaches a playable, enjoyable landmark, everything but its
  purpose and its nugget is harvest.

## 7. Operations
Each operation is a skill in `.claude/skills/`; invoke it and follow it.
- `ingest`, `query`;
- `compile`, `fold`;
- `lint`, `audit` (monthly provenance);
- `studio-sync`, `field-report`;
- `retire`, `new-game`.

Running a stage on a game, with the `direct` log op, follows `authoring/README.md`. Log every operation
(`ingest`, `research`, `query`, `synth`, `compile`, `fold`, `instrument`, `direct`, `lint`, `audit`, `decision`,
`studio-sync`, `field-report`, `retire`) in `log.md`. `_staging/` is scratch for batch ingests: empty it once its
notes are folded in, committing first.

## 8. Working practices (learned)
- **Agents, not the API.** Panels, cold readers, players and scorers run as Claude Code subagents with a model
  override. Each panelist opens only its own packet. Players get clean folders, never source they could read the
  answer from.
- **One fold at a time** since f008: apply, measure, then the next. Skin changes bump the version and add a note.
- **Sealing.** `held-out/` is git-ignored and only its hashes are committed. Author seats never read the pitches.
  If Colin reads them, the test pitch is drawn by seeded random.
- **Decision rules are fixed in advance** on the instrument side, before results come in. A rule found to be
  incomplete afterward is clarified on the page and flagged as a possible bias.
- **Commits** only when Colin asks; push only on "commit and push". End messages with the `Co-Authored-By` line.
- **Files.**
  - Python writes use `newline=""` to keep each file's line endings.
  - Write scripts with the Write tool, not shell heredocs that hold quotes.
  - Never put double quotes in GLSL comments.

## 9. Boundaries
- `raw/` is immutable.
- **Read-only inputs:**
  - the Ships of Thespis repo;
  - Colin's other vaults;
  - `C:\Users\Colin\Downloads`;
  - engine repos (e.g. the Godot project);
  - `E:\projects2\Personal\SudokuMinesweep`.
- **Living people:** their private material never enters; published work and public statements are fine.
- **Copyright:** papers are for private study, never redistributed; summarise in our own words.
- **Privacy:** parent-project (Paradowski) assets stay private, never published.
