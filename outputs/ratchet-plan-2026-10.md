---
title: The first ratchet — feed Out of Bounds back, write the Director, rethink the game
type: synthesis
status: draft
domains: [process, llm-authorship, evaluation]
tags: [author, director, ratchet, skins, folds, out-of-bounds, plan]
sources: ["[[synthesis/game-author-status-2026-10-26]]", "[[authoring/README]]", "[[authoring/SKIN-FORMAT]]", "[[studio/integrity-rules-for-the-author]]", "[[outputs/author-build-plan]]"]
created: 2026-10-26
updated: 2026-10-26
---

# The first ratchet

Colin, 2026-10-26: "I think the Director should be both a character and a role.. I think they have some general
personality and thoughts about the design which can be written down and tweakable (this allows games to be different
per style or push for a design type.) ... let's feed this all back and Designer, Document it and then ratchet the
designer and the team we've built to then have them rethink the direction of the game to make it better."

## The Director: a role with a stance

The Director is written in two layers, which change in different ways.

| | **The role** | **The stance** |
|---|---|---|
| What it is | how the team is run: which seats each stage calls, in what order, on what budget, how disagreement and convergence are read, when Colin is asked, which ledgers are kept | the Director's design taste: what it leans toward, what it pushes the team for, how it weighs one good against another |
| Where it lives | `authoring/skins/director.md` | `authoring/stances/<name>.md`, chosen per project in its `authoring.json` |
| How it changes | a fold: grounded, one at a time, measured by verdicts and rounds | a creative choice: Colin picks or tweaks it for a game, logged as a direction, not measured as a fold |
| Measured? | yes | no (it is held fixed while a role fold is measured) |

**Rules for the stance**, from the Thespis studio's experience (rule 8: an invented psyche's absolutes quietly
outrank the brief):
- **Leanings, never absolutes.** Each item of a stance is a preference with a weight, phrased as what it pushes
  for. It ranks below the brief, below Colin's direction, and below the project's accepted rulings.
- **Design values, not a biography.** Its personality shows in what it notices and argues for: a temperament and
  a taste. It has no invented life story.
- **The walls hold.** A stance holds no judge criteria and no rubric wording (Goodhart). It quotes no generated game
  text (exemplar).
- **A stance can be learned from a project.** The first one can be read off Colin's rulings on Out of Bounds (what
  he pushed for, again and again). It would be named for the stance, not for him. Contrasting stances can then be
  written, so that games come out different by style or design type.

## Phases

1. **Harvest** (running). Write a process retrospective of Out of Bounds, covering:
   - Colin's corrections, grouped by theme;
   - which ideas came from whom;
   - which methods found what;
   - where the process cost rounds.

   It is filed in `synthesis/`. **Checkpoint:** does it match Colin's memory of the project?
2. **Ground.** Tie each lesson to the vault's concepts and sources, with evidence grades, and research the gaps.
   Then write the fold candidates (f008 onward), and revisit f001 to f007.
3. **Document.** Write:
   - the Director skin (role) and its first stance;
   - the version 2 skins;
   - the stage changes;
   - the README and `author.py` updates.

   **Checkpoint:** Colin reads the Director and its stance.
4. **Ratchet.** Apply the folds and pre-register what should move:
   - riff rounds to acceptance;
   - recurrence of the corrected themes;
   - Colin's ratings;
   - his verdict on the rethink.
5. **Rethink.** The Director, with the version 2 team, reviews Out of Bounds as it stands and proposes a better
   direction. Each proposal states its cost against what is built (the town, the engine's 225 checks).
   **Checkpoint:** Colin sets the rethink's scope before it starts, and gives the verdict after.
6. **Measure honestly.** The rethink can't show the team improved, because the team learned from this very game.
   Running a small held-out pitch can. Run it through the text build with the version 2 team, and compare its
   rounds and verdicts with Out of Bounds at version 1.

## Decided (Colin, 2026-10-26)
- **One batch, then one at a time.** The harvest goes in as one declared batch to version 2. Credit to single folds
  is given up for this batch, and that is recorded. After it, one fold at a time.
- **The rethink may reopen the nugget.** "The point is whether the original idea is playable and fun. If we test it
  and it isn't we rethink the idea and move forward rather than waste more time." The rethink therefore starts by
  testing the current idea for playability and fun. Only if it fails does it reconceive.
- **Who writes the held-out pitch is a question the Director asks.** "It should be a question that get's asked, it
  might mean finding or creating a new skin to write it." The Director's role includes choosing or making the
  pitch's author. The Author's recommendation for this first one: a new **pitch-setter** skin run as a separate
  agent, sealed from `handbook/`, the folds, this plan, the retrospective and `projects/`. It writes a few pitches
  across different design types, frozen (hashed) before the version 2 team sees them, and Colin picks one.
