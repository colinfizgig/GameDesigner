---
title: The Author Studio (in-session, no API)
type: meta
status: draft
created: 2026-10-08
updated: 2026-10-28
---

# The Author Studio

A staged, in-session framework for authoring games: design and narrative
together. **No API.** Claude runs `tools/author.py`, takes on the skin each
stage names, writes the documents, and the tool checks them. Colin directs,
riffs and gives a verdict at every stage.

It serves Colin's 3D puzzle and exploration games (Out of Bounds, Escape Artist,
Above Paradowski), and can serve any game with an engine profile.

```
 S0 PITCH ─► W WORKSHOP ─► N NUGGET ─► S1 ROUGH DESIGN DOC ─► riff ─► S2 WORKED DESIGN ─► riff ─► S3 BUILD HAND-OFF ─► S4 PLAYTEST
 interviewer 5 scouts,      lead-designer  lead-designer (+lens takes)   world-builder, puzzle-smith,    technical-designer  playtest-analyst
             then a chair:  + one proof    puzzle-smith, world-builder    writer (+voice skin)            (engine profile)    (separate agent)
             A/B/C pitches    unit
          consultants on call: wells · dudeney · mackenzie      voices: lovecraft · blackwood · howard · wright-editor
          critic: a separate agent, the only skin besides the analyst that reads instruments/
```

## Parts
- **The Director runs the team** ([[authoring/skins/director]], added 2026-10-26
  in [[outputs/folds/f008-harvest-batch]]). It is a role with a stance. The role
  (which seats, in what order; the paper gate; the build order; reading
  agreement; asking Colin; the record as part of done) is folded and measured.
  The **stance** (`stances/`, chosen per project) is its design taste, as
  weighted leanings ranked below the brief and Colin's direction. Every stage
  packet carries the Director and the project's stance.
- **Held-out pitches** come from the sealed **pitch-setter**
  ([[authoring/skins/pitch-setter]]), frozen and hashed before the team changes.
- **The nugget comes first.** Stage **N** settles the one sentence everything
  hangs on, and proves it with a single playable unit, before any design doc is
  written. (Added 2026-10-10 from Out of Bounds: a design doc built on a Why
  that didn't click had to be set aside.)
- `stages/`: one spec per stage (S0, N, S1–S4, riff), and `CONVENTIONS.md`, the
  machine-checkable formats (units, `deps`, `state`, `clues`).
- `skins/`: the roles, versioned (`SKIN-FORMAT.md`). There are four sides:
  author, instrument, consultant and voice.
- `stances/`: the Director's design tastes, one per style (`stances/README.md`).
- `engines/`: per-game build profiles for S3.
- `tools/author.py`: `new` (a game repo, registered in `games.json` and wired
  to the Designer), `wire`, `status`, `stage` (writes a packet), `check`,
  `riff`, `verdict`, `report`.
- `game-template/`: what `new` copies into a game repo (its `CLAUDE.md`,
  `vault.json`, brief, standing, ledgers).
- `<game>/` below means the game's own repo (its path is in `games.json`).
  Game sessions run there, with the Designer attached read-only; packets name
  Designer pages by absolute path, so they read the same from either side.
- Project state lives in `<game>/`:
  - `authoring.json`, `verdicts.md`
  - `takes/`, `design/`, `handoff/`, `playtests/`, `packets/`
  - the brief, and `standing.md`: what still binds, the hot memory every stage
    loads
  - the archive ledgers: direction log, decisions and uptake (append-only;
    read to check a point)
  - superseded design versions in `design/archive/`; reference images in
    `reference/`
  - `authoring.json` `input_map` renames a stage input for a project or a run
    (for example, which harvest is current); a run's `takes/` never fall back
    to the project's

## A stage run
1. `python tools/author.py stage <slug> S1` writes `<game>/packets/S1-vN-packet.md`,
   with the Director and the project's stance (`"stance"` in `authoring.json`).
   The Director writes its stage plan at the head of the packet first.
2. Claude reads the packet, loads the pages it lists, takes on the lead skin
   (sub-agents for lens takes or supporting skins), and writes the output named
   in the packet.
3. `python tools/author.py check <output> --stage S1` must pass.
4. The **critic** runs as a separate agent (the named `critic` agent; the
   wall hook lets only the instrument-side agents into the instrument folders)
   and returns observations. The lead
   skin answers them.
5. Colin reads and riffs: `author.py riff <slug> "<note>"`, then a new version.
   He gives a verdict: `author.py verdict <slug> S1 vN accept|revise|reject --rating N`.
   In a parallel run, both take `--run <run>`: the riff goes to `runs/<run>/direction-log.md`, the verdict to
   `runs/<run>/verdicts.md`, and the round counts are the run's own, so neither run sees the other's direction.
6. An accepted document becomes `design/<stage>-accepted.md`, the input to the
   next stage.

## The ratchet, without the API
- **Skins are versioned.** A change to a skin is a **fold**: one at a time,
  noted in the skin's version notes and logged in `log.md`, grounded in the vault
  (repo rule 11's spirit).
- **The measurements:**
  - `check` (structural: solutions, dependency charts, state, clue routes)
  - Colin's verdicts (accept, revise or reject; a rating; the number of riff
    rounds to acceptance)
  - the solver and playtests, where the engine has them
- `author.py report` aggregates the verdicts per skin version across projects.
  With few projects, read it as a direction, not a finding.
- The rigorous, API-measured ratchet remains the separate track in
  [[outputs/author-build-plan]]. The skins written here become the specs it
  measures.

## The walls, here
- Author-side skins never read `instruments/`. The critic and the
  playtest-analyst run as separate agents and report observations only.
- Persona skins (consultant and voice) give **craft in our words**, never
  phrasing. They are **unmeasured**, they are not Thespis twins, and each has a
  vantage date.
- Generated text never becomes an example in `handbook/`, `concepts/` or a
  fold (the exemplar wall).
