---
title: Playtest working sheet — Out of Bounds, the whole-day text build, third panel, 2026-10-20
type: instrument-candidate
status: draft
project: out-of-bounds
grounding: ["[[instruments/the-house]]", "[[instruments/experience-constructs]]", "[[concepts/playtesting]]", "[[concepts/quit-points-and-drop-off]]", "[[concepts/llm-playtesters]]"]
instrument_page: "[[instruments/the-house]]"
addresses: "The analysis behind projects/out-of-bounds/playtests/2026-10-20-day-3-findings.md and -day-3-revision-brief.md: sources and method, per-player per-day coding, the moment matrix, the phase-two windows log, sits and stops, nudges, the bus by phase-two day, vigils, deaths, the exploiter merge, quit coding and survival, self-report kept apart, comparison, and the instrument mapping"
created: 2026-10-20
updated: 2026-10-20
provenance: machine-written by playtest-analyst@v1 (instrument side, separate agent), 2026-10-20, third panel. Sources: playtests/day-cli/players-3/p1–p3.json(.log), playtests/day-cli-panel-3/player-1..3 reports, day.js (sha1 cf87eacd2b2b), AUTHOR.md ("The second 2026-10-20 pass"), addendum 2's round-14 amendment, test-route.js (re-run in the scratchpad: 184 checks pass), the second panel's findings, brief and working sheet, and the exploiter@v1 white-box and black-box reports on the same build. Instrument side only; never loaded into an author skin or the pen.
---

# Working sheet: the whole day, third panel, 2026-10-20

> [!warning] Instrument side
> Panel labels, self-report, quit codes and instrument mapping stay here. The
> author side gets only the findings and the brief.

## 0. Sources and method

| Id | Kind | Panel label (as the harness set it) | Build | Read |
|---|---|---|---|---|
| P1 | simulated player, cold | "casual explorer" | day.js cf87eacd2b2b | `p1.json.log` (909 KB; 620 `$` lines: 613 do, look or planner, 6 wake, 1 new), `p1.json`; then `player-1-explorer.md` |
| P2 | simulated player, cold | "puzzler and planner" | the same | `p2.json.log` (991 KB; 656 lines: 649, 6 wake, 1 new), `p2.json`; then `player-2-puzzler.md` |
| P3 | simulated player, cold | "story reader" | the same | `p3.json.log` (1.0 MB; 711 lines: 704, 6 wake, 1 new), `p3.json`; then `player-3-story.md` |
| W | exploiter@v1, white box | — | the same | `2026-10-20-exploit-white.md` |
| K | exploiter@v1, black box | — | the same | `2026-10-20-exploit-black.md` |

**Method.** Scratchpad scripts (not kept):
- split each log on `$ `, tagging day (by `wake`), clock, place and slow time from each response's location line;
- the moment matrix from each true line's fixed fragment, checked against each save's `mem.days`;
- sitting share from clock gaps inside `wait` and `wait-until` (scripted jobs and `keep-counter` counted as action);
- every "You stop sitting", "won't wait past", "While you sat", nudge line and death, with the next three commands;
- the phase-two windows coded by hand per afternoon, dusk and night;
- `test-route.js` re-run on copies of day.js and test-route.js.

The saves' `mem` was read for gate, phase, keys, found, nudges, relic, dog, ever and days. day.js was read in full.

**Cold check:** each player says it read only the README; no save shows the `phase2` switch; no log refers to internal names beyond the bracketed codes. **Met.**

**Exploiter repros checked** (by code, where this sheet leans on them):
- K LIE-6 (334);
- K LOOPHOLE-2 (CLOSE lacks pegs and linger; `charged` not TIMED);
- K LOOPHOLE-3 (918);
- W S1 (P2's log, day 1);
- W C4 (261, 265, 278);
- W L8 (943).

The rest are taken as reported.

## 1. Per-player, per-day coding

"Cmds" counts do, look and planner. Sitting is the share of town minutes spent in a sit.

| Player, day | Ended | Cmds | By 10:15 | Sitting | Moments | Phase |
|---|---|---|---|---|---|---|
| P1 d1 | died 7:32 am, transformer | 24 | 24 | 4/32 | 1 | 1 |
| P1 d2 | midnight | 164 | 74 | 44% | 4 | 1 |
| P1 d3 | midnight | 90 | 38 | 61% | 3 (Opal's round skipped) | 1 |
| P1 d4 | midnight; gate 6:00 pm | 100 | 37 | 62% | 5 | 1 |
| P1 d5 | midnight | 73 | 45 | 60% | 4 (Hal at sunset) | 2 |
| P1 d6 | midnight | 79 | 40 | 61% | 6 | 2 |
| P1 d7 | midnight; stop | 83 | 36 | 61% | 8 | 2 |
| P2 d1 | died 11:20 pm, transformer (after Opal's night) | 186 | 87 | 42% | 4 | 1 |
| P2 d2 | died 11:00 am, tower | 57 | 40 | 40% | 3 | 1 |
| P2 d3 | died 11:22 pm, hoist | 95 | 38 | 56% | 5 | 1 |
| P2 d4 | midnight; gate 6:00 pm | 118 | 49 | 49% | 9 | 1 |
| P2 d5 | died 9:04 am, rail | 40 | 40 | 55% | 1 | 2 |
| P2 d6 | died 9:05 pm, bad air | 89 | 39 | 54% | 7 | 2 |
| P2 d7 | 4:02 pm; stop | 64 | 36 | 46% | 5 | 2 |
| P3 d1 | midnight | 182 | 90 | 66% | 2 | 1 |
| P3 d2 | died 10:51 pm, tower | 90 | 44 | 83% | 1 (Opal's round skipped) | 1 |
| P3 d3 | midnight; gate 6:00 pm | 110 | 46 | 58% | 5 (Opal's round skipped) | 1 |
| P3 d4 | died 11:50 pm, transformer | 70 | 42 | 63% | 4 (Hal at sunset) | 2 |
| P3 d5 | midnight | 104 | 46 | 63% | 8 | 2 |
| P3 d6 | midnight | 86 | 40 | 55% | 9 | 2 |
| P3 d7 | 7:45 pm; stop | 62 | 41 | 53% | 6 | 2 |

## 2. The moment matrix (days found)

| Moment | P1 | P2 | P3 | Found |
|---|---|---|---|---|
| Opal's morning | 1, 2, 4–7 | 1–7 | 1, 4–7 | 3/3 |
| Dot's morning | 5–7 | 2–4, 6, 7 | 4–7 | 3/3 |
| Walt | 2–4, 6, 7 | 1–4, 6, 7 | 2, 3, 5–7 | 3/3 |
| Amos at noon | 7 | 4, 6, 7 | 3, 5–7 | 3/3 |
| Hal | 2–7 | 1, 3, 4, 6, 7 | 3–7 | 3/3 |
| Buddy | 4, 6, 7 | 4, 6 | 5–7 | 3/3 |
| Amos at dusk | 7 | 6 | 3 | 3/3 |
| Dot's evening | — | 4 | 5, 6 | 2/3 |
| Ray | — | 4 | 6 | 2/3 |
| Opal's night | 2–7 | 1, 3, 4 | 1, 3–6 | 3/3 |

**Gate:** P1 d4, P2 d4, P3 d3; Buddy's hour the last keeper tried for all three.

**Opal's reveal:** P1 d3, P2 d2, P3 d4.

**Post-key rounds:** P1 5/6 (missed d3), P2 6/6, P3 4/6 (missed d2, d3).

**First missed hinge, phase-two days:**
- the bus by hand: P1 d5, P3 d4 (also unmended);
- the counter left: P2 d5;
- the letter taken: P1 d6;
- the close-up: P1 d7, P2 d6, P2 d7 (at the stop);
- the canceller: P3 d5, d6, d7.

## 3. The phase-two windows log

| Player, day | Close-up (4:15–4:45) | Dusk (cancel by 7:00) | Reels (9:10–9:15) |
|---|---|---|---|
| P1 d5 | at the Starlite 4:11–4:12: missed | posted 6:02 before Buddy's word: the cards wait | — |
| P1 d6 | 3:41–4:02, sat to 4:00: missed | 6:02 post, 6:30 cancel; no letter (box emptied) | — |
| P1 d7 | 3:40–4:06, sat to 4:00, then 4:05: missed | 6:00 post, 6:30 cancel; the letter thrown | Dot asleep |
| P2 d5 | died 9:04 am | — | — |
| P2 d6 | 3:45–4:01, sat to 4:00: missed | 6:00 post, 6:30 cancel; the letter thrown | died 9:05 pm |
| P2 d7 | 3:43–4:02, stood to 4:02: stop | — | — |
| P3 d4 | arrived 4:18; warned at 4:40; done | — | in the booth at 9:00 (warning mid-sit); left |
| P3 d5 | sat to 4:00, refused, then the sit to 4:40 stopped at 4:15: done | sat 6:00 to 7:40; the cards passed | at the booth 9:15: missed |
| P3 d6 | sat to 4:40, stopped at 4:15: done | sat to 7:30; posted 7:32; no cancel | 9:10 with Ray |
| P3 d7 | the same: done | sat to 7:00; posted 7:02; no cancel; stop 7:45 | — |

**Counts:**
- arrivals inside phase one's window and outside phase two's: 7 (close-up 5, reels 1, canceller 1, P3 d7);
- phase-two evenings without the letter, cards in hand: 3 (P3).

**P3's cancel history:** never once (`M.found` has no `cancel`). His one dusk moment, on day 3, came by the 7:00 cover (277), with the cards posted at 7:37.

## 4. Sits and stops

| | P1 | P2 | P3 | All |
|---|---|---|---|---|
| Sits | 86 | 76 | 90 | 252 |
| Stopped by a help opening | 49 | 44 | 52 | 145 |
| Warned before a close | 0 | 0 | 3 | 3 |
| Stop taken up within 3 commands | 47 | 39 | 49 | 135 of 148 |
| "Passed" lines | 0 | 0 | 1 | 1 (a real loss) |

**The one pass:** P3 d5, the cards, on a sit whose target equalled the closing minute.

**The parcels' stops at 8:20 in phase one, followed by leaving before 8:27:** 7 (P1 d2–4, P2 d1, P3 d1–3).

## 5. Nudges

| # | Player, day | Help (at) | Level | Player's state | Followed |
|---|---|---|---|---|---|
| 1 | P1 d2 | plate (8:00) | stray | walking into the Starlite | no (left at 8:20 with the parcels) |
| 2 | P1 d2 | hour (4:30) | stray | wiring row three | no (station 4:38–4:41) |
| 3 | P1 d2 | night (10:30 pm) | stray | the reels job | yes |
| 4 | P1 d3 | hour | town | **sit** on the porch, 4:16–6:30 | no |
| 5 | P1 d5 | plate | town | **sit** at the yard (stopped by the run at 8:00) | yes |
| 6 | P2 d1 | plate | stray | walking, Second Street | no (Starlite 8:06–8:21) |
| 7 | P2 d1 | prove (11:30) | stray | at the face | yes |
| 8 | P2 d1 | hour | stray | towing the bus | no |
| 9 | P2 d1 | night | stray | the reels job | yes |
| 10 | P2 d2 | plate | town | **sit** at the post office | yes |
| 11 | P2 d3 | hour | town | **sit** at the post office, 4:10–6:00 | no |
| 12 | P3 d1 | plate | stray | walking | no (Starlite 8:06–8:21) |
| 13 | P3 d1 | hour | stray | **sit** at the Comet, 4:19–8:00 | no |
| 14 | P3 d1 | night | stray | the reels job | yes |
| 15 | P3 d2 | hour | town | **sit** on the porch, 4:13–6:30 | no |
| 16 | P3 d3 | prove | stray | **sit** at the bank | yes |
| 17 | P3 d4 | bus to mend (7:30) | stray | **sit** in the office to 7:30 | partly (the yard at 7:35; mended at 9:07) |
| 18 | P3 d4 | plate | town | driving | yes |

**Totals:**
- 18 nudges, matching the saves (P1 5, P2 6, P3 7);
- 8 followed, plus 1 partly;
- 8 during a sit, of which 3 followed and 1 partly.

**By help:**
- the hour: 0 of 6;
- the plate: stray level 0 of 3, town level 3 of 3;
- the mended bus's nudge: 0 fired (3/3 were at the yard by 7:45);
- phase-two nudges for helps already found: 0, by rule;
- planner questions: 0.

**Ray's 8:50 warning** (not a nudge): fired 2, both mid-sit, followed 0.

## 6. The bus, by phase-two day

| | P1 | P2 | P3 |
|---|---|---|---|
| Phase-two days | 3 (d5–7) | 3 (d5–7) | 4 (d4–7) |
| Began mended (tyre, battery) | 3 | 3 | 3 (d4 had no battery) |
| Tank dry at 7:00 | 0 | 0 | 2 (d6, d7; fed by 8:05 and 7:41) |
| Ran in time | 3 | 3 | 3 |
| Ran whole | 2 | 2 | 3 |
| By hand first | d5 | d5 | d4 |
| At the yard at 7:00, found | 3/3 | 3/3 | 4/4 |
| Searched at the wrong place | 0 | 0 | 0 |
| Batteries | both fitted | both fitted | both fitted |

## 7. Vigils (sits where the awaited thing couldn't happen that day)

| Kind | Instances |
|---|---|
| the 7:40 letter, which couldn't come | P1 d4, d6; P2 d3; P3 d2, d5, d6, d7 (7) |
| through intermission in the booth or the car | P2 d3; P3 d3, d4 (3) |
| the Starlite at 7:35–7:50 for a Dot who couldn't go | P1 d5 (1) |
| waits at 4:00 for a close-up opening at 4:15 | P1 d6, d7; P2 d6, d7; P3 d5 (5, under 20 minutes each) |

**Retries:**
- standing near the stray: 27, of which 14 reached "waiting for something more";
- refusals: 6, 4 and 9.

## 8. Deaths

| Player, day | Way, time | Glimpse | After |
|---|---|---|---|
| P1 d1 | transformer, 7:32 am | full | a day spent; gate on d4 |
| P2 d1 | transformer, 11:20 pm | full | after Opal's night; nothing lost |
| P2 d2 | tower, 11:00 am | full | used: the lock blown on d4; the hour missed that day |
| P2 d3 | hoist, 11:22 pm | empty (Walt on d1) | after Opal's night |
| P2 d5 | rail, 9:04 am | full | "to restart" after a short run and the counter left |
| P2 d6 | bad air, 9:05 pm | full | after the dog home and Dot asleep |
| P3 d2 | tower, 10:51 pm | full | used: the lock blown on d3 |
| P3 d4 | transformer, 11:50 pm | empty (Opal's two on earlier days) | after the booth must-fail |

**Midnight questions seen by P2:** 1 in 6 ended days.

## 9. Exploiter merge

See findings §13: R1 to R10 players met; R11 to R35 exploiter-only.

Player confusions matching an exploiter finding:
- Opal before 7:05 (P1, P3; K LIE-6);
- Dot in the pantry (3/3; K LIE-6);
- the truck in the bay (P1, P2; K);
- "wanting no battery" (P1; K);
- the booth's door (P2, P3; K);
- far-off events (P2, P3; K);
- the charger (P2; K LOOPHOLE-2);
- the hats (P1; K LOOPHOLE-3);
- Walt's truck (P1, P3; K LOOPHOLE-1);
- Ray after 10:50 (P2, P3; K LIE-2);
- the plain ask (P2; W S1);
- the early letter (P1; the honest side of W C4).

No exploiter found the close-up's moved start or the canceller's hidden step. Both are design: correct code, a rule the player can't read.

## 10. Quit coding and survival

| Player | Stopped | Code | Could go on | Leading signs |
|---|---|---|---|---|
| P1 | end of d7 | **behind a moved hour**, with the budget near | yes | two refusals of `close-up` at 4:00; "nobody closed up for her" while he had stood there |
| P2 | d7, 4:02 pm | **behind a moved hour** | yes | stood minute by minute; no hypothesis left |
| P3 | d7, 7:45 pm | **a step hidden by a cover** | yes | three dusks without the letter; a closing line naming a wrong cause |

**Survival:**
- 3/3 through day 7;
- 0/3 to day 8.

**New quit families for the house:**
- **"behind a moved hour":** a window learned in phase one opens later in phase two;
- **"a step hidden by a cover":** phase one's cover carried a help, so its step was never met.

Both are kin to "behind an unpointed hour" (the first panel).

## 11. Self-report (unvalidated, kept apart)

| | P1 | P2 | P3 |
|---|---|---|---|
| Best moments | the round; the ninth's bell; Opal's reveal; the dog; box 12; the midnight summary | the round; the ninth's bell; row three with the tray; deaths as research; driving the 8:20; the planner's lines | the round; the reveal; the plate walked home; driving the 8:20; the bell; the dog and Ray at one minute; the glimpses |
| Why stopped | near budget; believed an option missing | believed a bug; no hypothesis | no new clue after a replayed day |
| Repeat named as chore | "draining" | the cost of a replay | yes |
| Death | curious | research, "on purpose" | rewards, not punishment |
| What the game wants (their read) | all seven at rest in one day; the plant and bulbs for the night the town's in | the same, then the prospector counts you in | the same; the plant powers the bulbs and the carousel |
| Ray's death | stated | implied | stated |

The reports undercount commands by about a third: about 430, 420 and 480, against 613, 649 and 704.

## 12. Comparison with earlier sessions

| Measure | First panel | Second panel | Third panel |
|---|---|---|---|
| Gate | 0/3 | 3/3, d3 | 3/3, d3–4 |
| Phase two by day 4 | — | 3/3 | 1/3 |
| Dot's morning by day 3 | 0/3 | 3/3 | 1/3 |
| Mended runs in time | — | 3 of 6 | 9 of 9 |
| Helps lost to a sit | 5 silent, plus 1 | 3 with a line | 1 with a line |
| Booth or car at 9:00 | — | 3 | 3 |
| Moments found by anyone | 4 | 10 | 10 |
| Best day | 4 | 10 | 9 |
| Opal's reveal | 0/3 | 2/3 | 3/3 |
| Deaths; full glimpses | 9; 5 | 8; 6 | 8; 6 |
| Repeat named a chore | 3/3 | 1/3 (+1) | 1/3 |
| Structural stops | 0 | 1 | 0 |

## 13. Instrument mapping

| Observed | Instrument | Change next time |
|---|---|---|
| A sit to a help's exact close | the house's **offer log** | log the sit's target against each open help's close; flag equality |
| Phase-two windows met at phase-one hours | a **window log by phase** | per help, the player's arrival and leaving times against both phases' windows; tag start-moved and end-moved |
| Helps carried by a cover in phase one | a **cover log** | per player, which helps phase one's covers did for them before the gate; the steps never seen |
| Closing questions | a **closing-line check** | compare the named cause with the first missed help's actual cause, every midnight |
| Nudges and warnings mid-sit | the **nudge log** | add Ray's 8:50 warning; code the player's state and whether the sit ran through |
| The relics' rule | the **relic log** | keep; add the tank at 7:00 and the can fed |
| Phase one's 8:20 | a **morning hold probe** | the player's place every minute from 8:18 to 8:28 on phase-one mornings |
| The finale | the last-slow-time probe | keep, unchanged; it has not yet fired |
| Quit families | [[outputs/instrument-candidates/ic004-quit-hazard-analysis]] | add "behind a moved hour" and "a step hidden by a cover" |
| Solver gaps | the solver | add routes that carry phase one's hours into phase two (sit to 4:00; post at 7:02) as must-shows, per the Author's ruling |

**Gate for the next session:**
- the build list in;
- three fresh simulated players, cold, README only, at least eight days each;
- the two exploiter runs repeated;
- read stops 1–6 off the window, cover, offer, nudge and relic logs and the moment matrix;
- if time allows, replay this build once beside it as a noise floor.
