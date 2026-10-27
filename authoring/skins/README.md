---
title: Skins
type: meta
status: draft
created: 2026-10-08
updated: 2026-10-27
---

# Skins

A skin is a role that the session Author takes on to run part of a stage. The format is in [[authoring/SKIN-FORMAT]]. Each skin is versioned, and any change to one is a fold.

**The wall between the sides.** Author-side skins load `handbook/`, and read concept pages only as far as their *Author side*. They never read `instruments/` or `outputs/instrument-candidates/`. Instrument-side skins (the critic, the playtest analyst and the exploiter) always run as separate agents. They reach the author side only through observations and wants. Consultant and voice skins are unmeasured personas, consulted through a translated question.

## Stages

The **director** runs every stage (its stage plan heads each packet) and carries the
project's stance (`authoring/stances/`).

| Stage | What happens | Skins |
|---|---|---|
| S0 Pitch | play-first elicitation, ending in the brief | interviewer (+ critic) |
| S1 Rough design doc | lens takes, then a chosen doc | lead-designer, puzzle-smith (+ critic; consultants on call) |
| riff | Colin's notes, sorted into vision and means; a revised version | lead-designer (+ critic) |
| S2 Worked design | world bible; every scene, puzzle and mechanic | world-builder, puzzle-smith, writer (+ critic; consultants and voices on call) |
| S3 Build hand-off | per-engine specs | technical-designer (+ critic) |
| S4 Playtest and revise | findings, a revision brief, then a revised version | playtest-analyst, then lead-designer |

## All skins

| Skin | Side | Stages | Role | Version | Status |
|---|---|---|---|---|---|
| [[authoring/skins/director\|director]] | author | all | runs the team: stage plans, the paper gate, the build order, reading agreement, asking Colin, the record; carries the project's stance | 2 | draft |
| [[authoring/skins/interviewer\|interviewer]] | author | S0 | asks about play before feeling, and what the genre's habits mean here; writes the brief | 2 | draft |
| [[authoring/skins/lead-designer\|lead-designer]] | author | N, S1, S2, riff | runs the lens takes and synthesises them; owns the design doc, the laws with the world-builder, and the direction loop | 3 | draft |
| [[authoring/skins/world-builder\|world-builder]] | author | S1, S2 | the laws ledger (S1); world bible: setting grammar, regions, lore iceberg, mystery spine, clue economy | 2 | draft |
| [[authoring/skins/puzzle-smith\|puzzle-smith]] | author | N, S1, S2 | verbs and grammar, units with three or more ways through, dependency charts, help ladders, checks | 3 | draft |
| [[authoring/skins/writer\|writer]] | author | S2 | scene descriptions, in-world text, captions, voice lines | 2 | draft |
| [[authoring/skins/technical-designer\|technical-designer]] | author | S3 | build hand-off for each engine, following `authoring/engines/<engine>.md`; flags, never substitutes | 2 | draft |
| [[authoring/skins/critic\|critic]] | instrument | any | reviews against the stage checks and instruments; reports observations only, each with its play check | 2 | draft |
| [[authoring/skins/pitch-setter\|pitch-setter]] | instrument | S0 | writes sealed held-out pitches, frozen and hashed before the team changes | 1 | draft |
| [[authoring/skins/playtest-analyst\|playtest-analyst]] | instrument | S4 | turns playtests into findings and a revision brief | 1 | draft |
| [[authoring/skins/exploiter\|exploiter]] | instrument | S3, S4 | tries to break a playable build: cheese, loopholes, soft-locks, lies, crashes; black box or white box, each finding with its repro | 1 | draft |
| wells | consultant | S1, S2, riff | H. G. Wells: worlds, the scientific romance, the explained marvel | — | v1 |
| dudeney | consultant | S1, S2, riff | Henry Dudeney: puzzle construction | — | v1 |
| mackenzie | consultant | S1, S2 | MacKenzie: course and hole design | — | v1 |
| lovecraft | voice | S2 | weird fiction craft (consult or voice) | — | v1 |
| blackwood | voice | S2 | Algernon Blackwood: the uncanny in place and nature (consult or voice) | — | v1 |
| howard | voice | S2 | Robert E. Howard: pulp pace and menace (consult or voice) | — | v1 |
| wright-editor | voice | S2 | Farnsworth Wright: editor's notes for *Weird Tales* | — | v1 |

The persona skins are being written by another agent. Their rows will be filled in from their frontmatter when they land.
