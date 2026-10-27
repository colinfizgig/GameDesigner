---
title: "S2: Worked design — world, scenes, puzzles, mechanics"
type: stage
stage: S2
status: draft
lead: lead-designer
support: ["world-builder", "puzzle-smith", "writer"]
consult: ["wells", "dudeney", "mackenzie", "lovecraft", "blackwood", "howard", "wright-editor"]
inputs: ["brief.md", "standing.md", "design/S1-accepted.md", "uptake.md"]
output: "design/S2-v{n}.md"
required_sections: ["World bible", "Mechanics reference", "Regions and map", "Units", "State model", "Mystery spine and reveal", "Clue economy", "Pacing", "Hints", "Endings", "In-world text", "Open questions"]
min_solutions: 3
created: 2026-10-08
updated: 2026-10-27
---

# S2: Worked design

**Purpose.** The full design, written out: every region, scene, puzzle and
mechanic described well enough to build, and the narrative written well enough
to read. This is the game on paper.

## Procedure
0. **The skeleton first (the Director).** Before any region is written in full,
   stand up a stubbed version of the whole loop (a text build or cards) that runs
   end to end on the S1 laws, and put one cold panel on it. The order is the toy,
   then the skeleton, then the regions. S2 adds no world law: a new law reopens
   S1, on the record.
1. **The world-builder** writes the World bible, Regions and map, the Mystery
   spine and reveal, and the Clue economy.
2. **The puzzle-smith** writes the Mechanics reference and every Unit's puzzle,
   with its solutions, `deps` block and checks.
3. **The writer** writes each unit's Narrative beat and the In-world text (signs,
   notes, tapes, voice lines, captions). It may adopt one voice skin's craft
   principles for the whole game or for one region, never its phrasing; the
   choice is logged in `decisions.md`.
4. **The lead-designer** integrates them, writes Pacing, Hints and Endings, and
   runs `check`.
5. **The critic** (a separate agent) reviews every version.
6. **Every playable build runs in the Director's order:** its scripted checks;
   the exploiter (white box) and a random walk, each repro made a must-fail
   check; the fixes; then a cold panel, with the design question written
   beforehand.
7. **The texture pass.** Once a region's structure is accepted, the writer's
   named texture and writing pass, with an editor voice skin in consult mode as a
   separate reader.
8. **Hand to Colin** for the riff loop. The record closes with every
   observation, brief item and consult letter answered, and the verdict rated.

S2 can run region by region (`design/S2-<region>-v{n}.md`). The check runs per
file.

## Template (H2 headings, in order)
- **World bible**: what the place is, its rules (the setting grammar), its
  history, the iceberg: what is shown, what is hinted, and what is held for the
  reveal.
- **Mechanics reference**: every atom and its exact rules, the combination
  table, controls (each target platform), and the physics limits that the engine
  imposes.
- **Regions and map**: each region's identity, its units, how it joins its
  neighbours, gates, hidden places and shortcuts.
- **Units**: one `### Unit <id>: <name>` per room, scene, hole or encounter.
  Each holds:
  - **Place** and an ASCII sketch;
  - **Narrative beat**: what this unit tells or reveals;
  - **Mechanics used**;
  - `#### Solutions` (at least 3, or a stated exemption);
  - a `deps` block;
  - **Teach, test, twist**: the role this unit plays;
  - **Rung**: the rule from the S1 ladder that this unit teaches or uses again
    (a unit with no rung is cut or given one);
  - **Clues placed**;
  - **Hint ladder**: where to look, what to notice, what to do;
  - **Checks**: what must succeed on each route, and the cheats that must fail.
- **State model**: a `state` block covering every variable in the game, written
  from the S1 laws ledger.
- **Mystery spine and reveal**: the Why, how it is assembled, the reveal scene
  and what it re-frames.
- **Clue economy**: a `clues` block, at least 2 routes per key fact.
- **Pacing**: a beat table with intensity 0–5 per unit, the rest beats, and the
  set pieces.
- **Hints**: the system and its voice.
- **Endings**: each one, what earns it, and its final beat.
- **In-world text**: every sign, note, tape and line, grouped by unit, in the
  chosen voice.
- **Open questions**: what Colin still has to decide.
