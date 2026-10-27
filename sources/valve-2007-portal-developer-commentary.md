---
title: "Valve (2007): Portal developer commentary"
type: source
status: draft
domains: [mechanics, playtesting, process, structure]
evidence: practitioner
tags: [portal, valve, developer-commentary, teaching, playtesting, momentum, fling, portal-rendering, narbacular-drop, puzzle-design]
sources: []
citation: "Valve Corporation. (2007). Portal [Video game; in-game developer commentary]. Transcript retrieved October 8, 2026, from The Portal Wiki: https://theportalwiki.com/wiki/Portal_developer_commentary"
url: https://theportalwiki.com/wiki/Portal_developer_commentary
raw_artifact: raw/web/valve-2007-portal-developer-commentary.md
license: wiki transcript CC BY-NC-SA 3.0; audio (c) Valve
created: 2026-10-08
updated: 2026-10-08
---

# Valve (2007): Portal developer commentary

**Citation.** In-game commentary, read as a community transcript (The Portal
Wiki; a second transcript is on the Combine OverWiki). Cited by commentary
location: "TC NN" = Test Chamber NN, plus speaker.

## Summary

Some thirty Valve developers comment on the test chambers of *Portal*. Nearly
every node is the same story told about a different room: playtesters did
something unexpected, and the room was changed so that the next player learned
the right thing. Portal is built as a training course. Each chamber teaches one
idea, then tests it, then mixes it with the others. The commentary also gives
the technical side of see-through portals (a virtual camera at the far portal,
stencil-buffer recursion, collision and object cloning across the portal
plane), which matters directly for a physics game with portals.

## Key claims

1. **The portal rule must be taught from a fixed reference point.** Players of
   the student original thought portals led to another dimension; the first
   room gives a stable landmark, and the first portal is placed so players see
   themselves through it (TC00, Swift). [P]
2. **Players form wrong rules, and the level must break them.** Testers assumed
   the orange portal was exit-only, so a chamber makes them enter it (TC03,
   Davis). [P]
3. **Gate puzzles so wandering dead-ends rather than succeeds by accident**
   (TC01, Walker). [P]
4. **Momentum through portals ("flinging") was the hardest idea to teach.** It
   was introduced in steps, with a level feature that cues the move, and
   reintroduced later because players forgot it once they had the full gun
   (TC10, Rickey, Coomer; TC12, Chin; TC15, Swift). [P]
5. **Players don't look up.** Exit portals were put on moving pistons because
   static high targets went unseen (TC10, Van Buren). [P]
6. **Make the safe landing visible through the portal before the leap.**
   Players jumped blindly, so the exit was placed where it must be seen through
   the portal first (TC11, Dalton). [P]
7. **Simplify the space to what must be learned.** Cluttered art distracted;
   non-portal surfaces were made visually distinct at range (TC05, Maggiore;
   TC06, Lundeen). [P]
8. **Some exploits are kept.** A tester-found skip was kept as a "ninja"
   solution; few-portal solutions went to optional challenge maps (TC14,
   Barnett; TC13, Maggiore). [P]
9. **Make the portal route clearly the better one** (stairs replaced by slow
   lifts) (TC15, Lovejoy). [P]
10. **Portal rendering and physics are engineering problems that shape play**:
    virtual camera at the far portal (TC03), recursion capped at nine views
    (TC14), collision near portals cut from 500 ms to 10 ms update delay (TC04),
    moving objects cloned across the portal (TC08) (all Kircher). [P]

## Methods and limits

- Developer testimony recorded after release: a success story told by its
  makers, with no data shown. Survivorship and hindsight bias apply.
- Read through a fan transcription (not the audio); speaker attributions are
  the wiki's.
- One game, 2007, mouse-and-keyboard, first-person.

## What this gives the Game Author

- Teach one portal fact per space, and design the space so the wrong belief
  fails visibly.
- Let the player see the destination through the portal before committing.
- Expect players to miss anything above eye level unless something moves there.
- Keep good exploits when they feel clever; push the optimised solutions to
  optional content.

## Instrument implications

(Kept separate.) Each commentary node is effectively a logged observation:
"testers did X, so we changed Y". A playtest log for portal holes can record
the wrong belief, where it formed, and which change removed it.

## Feeds

- [[concepts/portal-mechanics-and-puzzles]] (primary)
- [[concepts/physics-puzzles-and-emergence]], [[concepts/core-toy-first]],
  [[concepts/playtesting]], [[concepts/feedback-and-legibility]]
- [[lit/swift-kim]]
