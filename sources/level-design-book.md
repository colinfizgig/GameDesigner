---
title: "The Level Design Book: Pacing, Typology, Gates, Critical path, Playtesting"
type: source
status: draft
domains: [structure, process, playtesting, mechanics]
evidence: practitioner
tags: [level-design, pacing, beats, intensity, teach-test-twist, typology, hub-and-spoke, gates, lock-and-key, critical-path, playtesting, telemetry]
sources: []
citation: "Yang, R., et al. (n.d.). The level design book [Chapters: Pacing; Typology; Gates; Critical path; Playtesting]. Retrieved October 8, 2026, from https://book.leveldesignbook.com/"
url: https://book.leveldesignbook.com/
raw_artifact: raw/web/level-design-book.md
license: CC BY-NC-SA 4.0 (concepts only; no text reproduced)
created: 2026-10-08
updated: 2026-10-28
---

# The Level Design Book: Pacing, Typology, Gates, Critical path, Playtesting

**Citation.** Yang, R., et al. (n.d.). *The Level Design Book*. Free web book founded by Robert Yang, with contributors including Andrew Yoder. Chapters read: Pacing, Typology, Gates, Critical path, Playtesting.

> [!note] Locators
> Living web book, no page numbers; claims cite chapter and section.

## Summary

A free, volunteer-run reference on level design for 3D games, licensed CC BY-NC-SA 4.0. The five chapters read here give the spatial-design side of structure and process. **Pacing** treats a level as a sequence of beats whose order and intensity must be planned, with practical tools (beat sheets, intensity graphs) and patterns (teach-test-twist, alternate intensity), and an honest caution that plans go stale. **Typology** names reusable room and level layouts. **Gates** classifies the devices that control progression (hard/soft/hidden, forward/backward, lock and key, shortcuts). **Critical path** defines the intended main route and uses it to scope, while noting that path-first design can feel artificial. **Playtesting** is a field guide: test early and often, watch rather than explain, and trust the problem a tester reports more than the fix they propose.

## Key claims

1. **Pacing has five concerns.** Scope, hierarchy, causality, information and intensity (Pacing, What is pacing?). [P]
2. **Beats are the unit; variation is the craft.** Self-contained beats are arranged with musical-style variation (pulse, accent, rest, motif, syncopation); set pieces are costly, memorable beats (Pacing, Beats and variation; Set pieces). [P]
3. **Pile of beats.** Build and test many isolated encounters, then arrange the strongest (Portal's chambers) (Pacing, "Pile of beats"). [P]
4. **Teach, test, twist.** Introduce an idea safely, ask the player to repeat it with support, then vary it without prompting (Pacing, Teach, test, twist). [P]
5. **Alternate intensity and start quiet.** Sustained high intensity numbs; open low; a finale should feel inevitable rather than maximal (Pacing, Pacing advice). [P]
6. **Plans go stale.** Pacing documents help align a team early, but the built and playtested game must win over the planned one (Pacing, Against pacing). [P]
7. **Typologies are shared shorthand.** Named layouts (corridor, switchback, arena, hub-and-spoke, loopback) each produce a typical experience of control, exploration and navigation; overused, they feel artificial (Typology; Against typology). [P]
8. **Gates vary by strictness and direction.** Hard gates must be passed, soft gates can be skipped but usually aren't, hidden exits reward search; forward gates block progress, backward gates block retreat (Gates, Gate types). [P]
9. **Show the lock before the key.** Players should see the obstacle first, so finding the key feels like solving a problem; remind them of the lock when they get the key (Gates, Lock and key). [P]
10. **Shortcuts reward return.** Gates opened from the far side make backtracking quick (Gates, Shortcuts). [P]
11. **The critical path is the scoping spine.** The intended route through beats determines what is essential vs optional, and helps find a minimum viable layout (Critical path). [P]
12. **Path-first design has a cost.** Designing spaces first and deriving the route later (GoldenEye 007) can feel more real (Critical path, alternatives). [P]
13. **Observe, don't explain.** Brief briefly, watch silently, note behaviour, trust actions over words; testers' diagnoses are usually right even when their fixes are not; playtest early and often (Playtesting). [P]
14. **Safety is a game state, not a shape** (added 2026-10-28, from the Blockout > Massing > Prospect-refuge page, read for the cozy batch). The page prefers sightline and vista to "prospect", and cover, enclosure or base to "refuge"; it holds that no geometry is safe in itself, since safety comes from encounter design, earlier events and rules, as when a boss arena becomes a quiet save point once the boss is dead; and it treats the theory's evidence as shaky, citing the review that supported prospect and not refuge (Prospect-refuge). [P]

## Methods and limits

- Practitioner synthesis with industry examples; no studies.
- Written for 3D action, shooter and puzzle levels. The concepts translate to IF via the passage graph (beats = scenes, gates = state conditions, critical path = the minimal story route), but the translation is ours.

## What this gives the Game Author

- **Draft a beat sheet before writing.** List scenes as beats with an intensity value; alternate tense and quiet scenes; open quietly; let the last beat land rather than shout.
- **Teach a recurring choice-type before testing it.** The first time a mechanic (trust, a resource, a skill check) matters, make it safe and clear; then let it bite; then twist it.
- **Show the lock before the key.** Let the player meet the locked door, the suspicious guard, the sealed letter before they find the means to open it, and remind them of it when they do.
- **Use gates of different strictness.** Some story conditions must be met; some are soft (most will pass); some are hidden and reward curiosity.
- **Find the critical path and protect it.** Know the shortest route through the story that still makes sense; make sure every run passes the beats that carry the meaning, and treat the rest as optional depth.
- **Playtest early, watch, don't explain.** When a reader stumbles, the problem is real even if their suggested fix is wrong.

## Instrument implications

(Kept separate from the guidance above.)
- **Intensity trace:** tag each passage with intended intensity; plot over a run; check alternation and finale shape.
- **Lock-before-key order:** for each gated unlock, check in playtraces whether the player met the obstacle before acquiring the means.
- **Critical-path coverage:** fraction of runs that hit every critical beat; minimal run length.
- **Gate strictness audit:** classify each state condition as hard, soft or hidden; flag soft gates nobody passes and hidden ones nobody finds.
- **Observation protocol:** silent observation with action logging is the default playtest method; it pairs with telemetry from ink (visited knots, choice frequencies).

## Feeds

- [[frameworks/level-design-book]] (primary)
- [[concepts/pacing-and-intensity]]
- [[concepts/prospect-refuge]] · [[concepts/cozy-space]] (claim 14)
- [[concepts/gating-and-lock-and-key]]
- [[concepts/critical-path]] (new)
- [[concepts/playtesting]], [[concepts/iterative-design]]
- [[concepts/branching-structure]] (typology ↔ Ashwell's patterns)
- [[lit/yang-robert]]
