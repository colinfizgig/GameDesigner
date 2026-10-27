# CLAUDE.md: <Project name> (a game repo of the Game Designer)

This repo is one game: its memory, its design, its own research, its playtests and its builds. The **Designer**
(`<designer-path>`) is the design knowledge, the handbook, the instruments and the Author Studio. Here it is
read-only: never edit it from this repo (a deny rule enforces it).

## Where things are
- **Hot memory:** `brief.md` and `standing.md` (what still binds). Every stage loads these. Read the logs only to
  check a point.
- **Archive:** `direction-log.md`, `decisions.md` and `uptake.md` (append-only); `design/archive/` (superseded
  versions); `harvest*.md` (an earlier version's ideas: carry, adapt or drop).
- **Design:** `design/` (stage documents; `*-accepted.md` are current); `runs/<run>/` (parallel runs, blind to each
  other); `takes/`, `packets/`, `handoff/`.
- **Research about this game's world** (its period, places, technology, references): `research/sources/`,
  `research/synthesis/`, `research/raw/web/`. Same page shapes as the Designer's (`designer:CLAUDE` §5), with
  `scope: project:<project-slug>`. Research about how games, play or stories work belongs in the Designer, not here:
  propose it as a lesson.
- **Playtests, drafts, builds:** `playtests/`, `drafts/`. Drafts are machine-written (the exemplar wall applies).
- **Lessons:** `lessons/`, the only way anything from this game reaches the Designer (below).

## Rules
- **The walls hold here too** (`designer:CLAUDE` §3). Author seats never read the Designer's `instruments/`,
  `outputs/instrument-candidates/` or `held-out/`. A hook enforces this for subagents; the instrument-side seats are
  the named agents in `.claude/agents/` (critic, playtest-analyst, pitch-setter, exploiter).
- **Cross-repo references are plain text, never wikilinks:** `designer:concepts/meaningful-choice`. Wikilinks are
  for pages in this repo only.
- **Lock-in follows polish.** Before the game reaches a playable, enjoyable landmark, everything but its purpose and
  its nugget is harvest. After that landmark, more locks in, as Colin rules.
- **Colin's directions** go in `direction-log.md` in his words, the same day. Whatever now binds, or has stopped
  binding, goes in `standing.md`.

## Lessons (outbound)
When something learned here could hold for other games, write `lessons/<YYYY-MM-DD>-<slug>.md`. A lesson is:
- the claim, in our words, abstracted from this game;
- the evidence described, never quoted (no generated game text);
- how strong the evidence is (agent panels, Colin's play, outside players);
- this repo's commit SHA.

The Designer takes lessons in as field reports, and turns them into concept claims or folds. Nothing else crosses.

## Tools
Run them from the Designer, pointed here:
- `python <designer-path>/tools/author.py stage <project-slug> <stage>` (and `check`, `riff`, `verdict`, `status`);
- `python <designer-path>/tools/lint.py --root .` and `python <designer-path>/tools/build_index.py --root .`.
