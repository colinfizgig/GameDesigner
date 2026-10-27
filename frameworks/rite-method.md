---
title: RITE method (Rapid Iterative Testing and Evaluation)
type: framework
status: draft
domains: [playtesting, process, evaluation]
feeds: [handbook, instruments]
evidence: practitioner
tags: [rite, usability, microsoft-games-studios, age-of-empires-ii, fix-and-verify, must-do-list, stop-rule, small-samples]
sources: ["[[sources/medlock-2002-rite-method]]"]
created: 2026-10-26
updated: 2026-10-26
---

# RITE method

A discount usability method named and written up by Microsoft Games Studios'
user-testing leads with an Ensemble Studios designer
([[sources/medlock-2002-rite-method|Medlock et al. 2002]]). Its aim is not to
find every problem but to get problems fixed and to know the fixes work. The
build changes between participants, sometimes after a single one, and the
next participants show whether each fix held.

## The parts

1. **A must-do list.** Agreed before testing: what every player must be able to
   understand or do by the end of the stretch under test. Problems are judged
   against it (p. 2).
2. **Issue bins after each participant.** Obvious cause and quick fix: change
   now. Obvious cause, slow fix: start now and swap it in when ready. No obvious
   cause, or possibly an artefact of the test: gather more data first (p. 2).
3. **Fix when the cause and the fix are clear**, not after a set count of
   participants (p. 2).
4. **Verification.** Later participants check each fix; a fix that fails or
   breaks something else is fixed again (pp. 2, 4).
5. **Decision makers present.** People who can approve changes watch the
   sessions and decide straight after them; changes must be possible within
   hours; the observer knows the domain (p. 2).
6. **A stopping run.** After the last change, a run of clean fresh participants,
   with the number chosen for the chance of catching a remaining problem (six in
   the case; p. 4).

## Claims

- [E] In the Age of Empires II tutorial (16 participants new to real-time
  strategy), the build changed after participants 1, 2, 5, 8, 9 and 10; failures
  and errors fell to zero or one by the end; 30 of 31 problems found were fixed;
  6 of 36 changes needed a re-fix (pp. 3-4). Single uncontrolled case.
- [E] Errors rose briefly after early fixes, because players got further and met
  material no one had reached before (p. 4).
- [P] Confidence belongs on the fix, not the finding: an observation can be
  enough when the observer's knowledge explains it (p. 6).
- [P] Findings go unfixed when teams doubt them, lack time, hear too late, or
  doubt the fix; the method is designed against all four (pp. 1-2).

## What it is for

Fast, verified fixing of usability problems ("can the player do X?"),
especially in tutorials and first contact. It is not a method for judging
whether a game is fun; Valve's playtests aim at fun and Fullerton gives the two
questions separate chapters (see the `[!contradiction] Usability or fun?` on
[[concepts/playtesting]]).

## Known critiques and limits

- One case, no control, no comparison with ordinary formative testing; the
  commercial results cited cannot be tied to the method (pp. 4-5).
- The authors' own named dangers: changing when cause or fix is unclear, too many
  changes at once, skipping verification, missing rare problems with small
  samples (p. 6).
- Lewis and Sauro (2020, MeasuringU; via the source page) add that no study
  compares RITE with standard testing, that stopping rules in practice are
  informal, and that most later uses drop the verification step.
- Its threshold for change is the observer's ability to explain, not a sample
  size, which sits uneasily with a measurement regime built on noise floors
  (see `[!contradiction] Change after one player?` on
  [[concepts/iterative-design]]).

## Concepts

[[concepts/playtesting]] · [[concepts/iterative-design]] ·
[[concepts/fresh-testers]] · [[concepts/feedback-and-legibility]]

## Use

### Author side

- Before a usability session, write the list of what every player must manage
  by the end of the stretch.
- Between sessions, fix what you can both explain and repair; watch more play
  on the rest.
- Check each fix on the next player who has never seen the game, and expect the
  next problem to appear further in.

### Instrument side

- Per-participant failure and error counts against the must-do list, plotted
  against build revisions.
- Impact ratio (problems found that received a fix) and re-fix ratio (fixes
  that needed fixing again).
- Verification count: clean fresh participants since the last change, with
  the detection probability it buys.
