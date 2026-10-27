---
title: The Game Author, eighteen days in — where the original goal stands
type: synthesis
status: draft
domains: [process, llm-authorship, evaluation]
tags: [author, author-studio, ratchet, skins, out-of-bounds, retrospective]
sources: ["[[outputs/author-build-plan]]", "[[authoring/README]]", "game:out-of-bounds/verdicts", "game:out-of-bounds/uptake", "[[outputs/instrument-candidates/critic-calibration-out-of-bounds]]"]
created: 2026-10-26
updated: 2026-10-26
---

# The Game Author, eighteen days in

A filed answer to Colin's question (2026-10-26): where does the original goal stand? The goal was a generic game
designer agent, like the Ships of Thespis characters, that directs a team of other agents to develop a game concept
and make it better. This answer is read from `log.md`, the Author Studio, the Out of Bounds project files, and the
Ships of Thespis `game-designer` branch (read only, at c05c6eb).

## What was decided about the goal (8 October)
- **The Author is a ratcheted designer spec** (`d1`, `d2` and on), improved on the quality of the games it makes.
  It has no persona.
- **Historical designers join as consultant twins,** ratcheted on fidelity, as the playwrights are.
- **Two tracks:**
  - the measured track in the repo (`d1` against `d0` on held-out pitches, [[outputs/author-build-plan]]);
  - the in-session **Author Studio** ([[authoring/README]]): stages, versioned skins, `author.py`, Colin's
    verdicts.

## Where it stands

### Built, and it works
- **Grounding:** the vault, with 13 handbook pages.
- **The studio's frame:**
  - the stages S0, N, S1 to S4 and the riff;
  - 17 skins;
  - `author.py` with `check`, `verdict` and `report`.
- **Memory:** the brief, direction log, decisions and uptake. It carried one project through 18 days and some 150
  rounds without losing a ruling.
- **The team pattern was exercised for real:**
  - blind and informed conception tracks;
  - lens takes;
  - a critic run as a separate agent on every version (84 observations on the five region files alone);
  - four cold player panels with the analyst;
  - card tests;
  - the exploiter, black box and white box;
  - a seven-seat workshop whose seats converged blind on three ideas;
  - greybox panels.
- **One strong method emerged:** the text build. The whole day runs as a deterministic engine with 225 scripted
  checks, played cold before any 3D.
- **Results:** accepted stages: N v4 at 5 of 5, S1 v12 at 4 of 5, the S2 morning, and addendum 2.

### Not there yet
- **The ratchet never turned.**
  - Every skin is still v1.
  - The seven folds f001 to f007 have been `proposed` since 8 October; none was applied or measured.
  - The only process folds are the N stage and play-first elicitation, both made on day 2.
  - The `game-designer` branch has not moved since c05c6eb (6 October), so `d1` does not exist.
- **The director is the session, not a skin.** Which seats to call, when the critic runs, when to panel, and how to
  merge what they return all lived in the session's judgement. No spec says how to do it, so it can't be repeated or
  improved as a unit.
- **The ledgers lapsed.**
  - `uptake.md` stops at 19 October, with 41 suggestions still pending.
  - The critic calibration has 18 rows, every one with Colin's verdict pending.

  These are the in-session ratchet's measurements, so without them `author.py report` has almost nothing to report
  (seven verdicts, one project).
- **Generic is untested.** One game, one engine profile, and handbook additions shaped by that game.
- **The work drifted from the goal.** Since 20 October nearly every round has gone to the town's land, buildings,
  light and rendering. That is a technical art track. It made the greybox good, but it didn't exercise the designer.
- **Who designed the game.** The ideas that reshaped it came mostly from Colin, with the Author shaping them:
  - the ghost town;
  - the party;
  - relics as ghosts;
  - mementos;
  - one rule for every relic;
  - no fake moves.

  That is the direction loop working. But the uptake ledger, which would show how much the Author originates and how
  much of it lands, is not being kept.

## The shortest path from here
1. **Harvest Out of Bounds into the Author.** Write a process retrospective, then turn its lessons into fold
   candidates for the skins and stages. Ground each in the literature, not just in this project (repo rule 11).
   Candidates:
   - the text build as S2's gate;
   - card tests;
   - blind convergence as a signal;
   - a world law with no exceptions;
   - no fake moves, and props first.
2. **Write the director down.** Make a showrunner skin, or a stage-level orchestration spec: which seats each stage
   calls, in what order, what budget, how disagreements and convergence are read, and when Colin is asked.
3. **Close the ledgers.** Settle the 41 pending uptake rows and the critic calibration with Colin, and keep both
   current.
4. **Test generality.** Run a second, smaller game (or a held-out pitch) from S0 through the text build under the
   folded skins. Compare its verdicts and rounds to acceptance with Out of Bounds at v1. Make one fold at a time.
5. **Decide the measured track.** Revive `d1` in the repo, or let the in-session studio be the main ratchet and say
   so.

> [!question] Open
> Is the director meant to be a character Colin talks to, a persona in the Thespis manner? Or is it the role the
> session plays, made explicit? The 8 October decision gave the Author no persona, and allowed only a thin
> `kind: "original"` front that consults the studio.
