---
title: Playtest working sheet — Out of Bounds, the whole-day text build, second panel, 2026-10-20
type: instrument-candidate
status: draft
project: out-of-bounds
grounding: ["[[instruments/the-house]]", "[[instruments/experience-constructs]]", "[[concepts/playtesting]]", "[[concepts/quit-points-and-drop-off]]", "[[concepts/llm-playtesters]]"]
instrument_page: "[[instruments/the-house]]"
addresses: "The analysis behind projects/out-of-bounds/playtests/2026-10-20-day-2-findings.md and -day-2-revision-brief.md: sources and method, per-player per-day coding, the moment matrix, sits and stops, nudges, the bus by phase-two day, vigils, deaths, the finale trace, reported defects tested against code, quit coding and survival, self-report kept apart, comparison, and the instrument mapping"
created: 2026-10-20
updated: 2026-10-20
provenance: machine-written by playtest-analyst@v1 (instrument side, separate agent), 2026-10-20, second panel, from playtests/day-cli/players-2/p1–p3.json(.log), playtests/day-cli-panel-2/player-1..3 reports, day.js (2026-10-20, mtime 12:57, before play), AUTHOR.md, README.md, test-route.js (run into the scratchpad: 173 checks pass), the first panel's findings, brief and working sheet, addenda 1 and 2, and the region files (morning v12, forenoon v5, afternoon v2, dusk v2, night v2, night v1 hints). Instrument side only; never loaded into an author skin or the pen.
---

# Working sheet: the whole day, second panel, 2026-10-20

> [!warning] Instrument side
> Panel labels, self-report, quit codes and instrument mapping stay here. The
> author side gets only the findings and the brief.

## 0. Sources and method

| Id | Kind | Panel label (as the harness set it) | Build | Read |
|---|---|---|---|---|
| P1 | simulated player, cold | "casual explorer" | day.js 2026-10-20 | `p1.json.log` (630 KB, 487 commands: 472 do, 5 planner, 5 look, 4 wake, 1 new), `p1.json`; then `player-1-explorer.md` |
| P2 | simulated player, cold | "puzzler and planner" | the same | `p2.json.log` (1.07 MB, 709: 667 do, 20 look, 14 planner, 7 wake, 1 new), `p2.json`; then `player-2-puzzler.md` |
| P3 | simulated player, cold | "story reader" | the same | `p3.json.log` (847 KB, 608: 573 do, 23 look, 5 planner, 6 wake, 1 new), `p3.json`; then `player-3-story.md` |

**Method.** Scratchpad scripts (not kept):
- split each log on `$ `, tagging day (by `wake`), clock, place and slow time from each response's location line;
- the moment matrix from each true line's fixed fragment;
- sitting share from clock gaps inside `wait` and `wait-until`, with scripted jobs counted as action;
- every "You stop sitting", "While you sat", nudge line ("The stray turns up", Buddy's nudge patter, the lamps) and death, with the next six commands;
- long sits (20 minutes or more, no stop) listed and coded by hand as vigils.

The saves' `mem` was read for gate, phase, keys, found, nudges, relic, dog, ever and days. day.js was read in full; `test-route.js` was run.

**Cold check:** each player says it read only the README; no save shows the `phase2` switch; no log refers to internal names. **Met.**

## 1. Per-player, per-day coding

"Do" excludes planner, look, wake and new. Sitting is the share of town minutes spent in a sit.

| Player, day | Ended | Do | By 10:15 | Sitting | Moments (slow times) |
|---|---|---|---|---|---|
| P1 d1 | died 11:03 pm, transformer | 191 | 87 | 396/963 (41%) | 3 (phase one) |
| P1 d2 | died 11:03 pm, hoist | 111 | 41 | 548/963 (57%) | 6 |
| P1 d3 | midnight; gate at 6:00 pm | 77 | 25 | 543/1019 (53%) | 7 |
| P1 d4 | died 6:09 pm, rail | 53 | 32 | 266/669 (40%) | 2 (2) |
| P1 d5 | died 10:00 am, tower; stop | 40 | 39 | 84/180 | 2 (2) |
| P2 d1 | died 11:56 am, tower | 120 | 93 | 103/296 | 2 |
| P2 d2 | died 11:16 pm, transformer | 166 | 50 | 494/976 (51%) | 7 |
| P2 d3 | died 11:15 pm, rail; gate at 10:50 pm | 87 | 36 | 475/975 (49%) | 6 |
| P2 d4 | midnight | 65 | 36 | 936/1019 (92%) | 4 (2) |
| P2 d5 | midnight | 87 | 41 | 630/1019 (62%) | 8 (6) |
| P2 d6 | midnight | 50 | 36 | 814/1019 (80%) | 5 (3) |
| P2 d7 | midnight | 92 | 36 | 524/1018 (51%) | 10 (10) |
| P2 d8 | woke; stop | 0 | — | — | — |
| P3 d1 | died 10:29 am, tower | 97 | 81 | 33/209 | 2 |
| P3 d2 | midnight | 117 | 38 | 467/1019 (46%) | 5 |
| P3 d3 | midnight; gate at 6:00 pm | 119 | 43 | 511/1019 (50%) | 3 |
| P3 d4 | midnight | 119 | 44 | 822/1019 (81%) | 2 (2) |
| P3 d5 | midnight | 20 | 18 | 969/1019 (95%) | 2 (2) |
| P3 d6 | midnight | 84 | 35 | 522/1019 (51%) | 8 (7) |
| P3 d7 | 8:21 am; stop | 17 | 17 | — | 1 (1) |

## 2. The moment matrix (days found)

| Moment | P1 | P2 | P3 | Found |
|---|---|---|---|---|
| Opal's morning | 1–5 | 1–7 | 1, 2, 4–7 | 3/3 |
| Dot's morning | 1–5 | 2–7 | 2, 4–6 | 3/3 |
| Walt | 1–3 | 1–3, 5–7 | 1–3, 6 | 3/3 |
| Amos at noon | 2, 3 | 2, 3, 5, 7 | 6 | 3/3 |
| Hal | 2, 3 | 2, 3, 5, 7 | 2, 3, 6 | 3/3 |
| Buddy | 3 | 3, 5, 7 | 3, 6 | 3/3 |
| Amos at dusk | — | 2, 7 | 6 | 2/3 |
| Dot's evening | 2 | 2, 4–7 | — | 2/3 |
| Ray | — | 6, 7 (via the refused offer) | — | 1/3 |
| Opal's night | 3 | 4, 5, 7 | 2, 6 | 3/3 |

**Gate:** P1 d3 (Buddy last), P2 d3 (Ray last), P3 d3 (Buddy last). **Opal's reveal:** P1 d2, P2 d2, P3 never.

**Post-key rounds:** P1 4/4, P2 6/6, P3 5/6 (missed d3).

**Chain breaks on phase-two days** (the first missed hinge):
- the bus: 7 of 10 (P1 d4, d5; P2 d4, d6; P3 d4, d5, d7);
- the canceller: 1 (P2 d5);
- the booth: 1 (P3 d6);
- none: 1 (P2 d7).

## 3. Sits and stops

| | P1 | P2 | P3 | All |
|---|---|---|---|---|
| Sits | 48 | 93 | 69 | 210 |
| Stopped by a help opening | 29 | 53 | 38 | 120 |
| Stop taken up within 3 commands | 29 | 52 | 36 | 117 |
| Sits with a "passed" line | 2 | 3 | 3 | 8 (11 lines) |

**Passes:**

| Player, day | Passed | A real loss? |
|---|---|---|
| P1 d2 | lamp, ore car | no: the whistle brought the dog home |
| P1 d3 | the canceller | **yes**: no letter at 7:40; Amos at dusk lost |
| P2 d2 | lamp, ore car | no |
| P2 d3 | the canceller | **yes** |
| P2 d5 | the canceller | **yes** |
| P3 d4 | points | no: no box, the action can't succeed |
| P3 d4 | lamp, ore car | no |
| P3 d4 | the reels | no: already failed (no carbons) |

**Silent loss** (a help that opened and closed inside a sit with no line): **0**, by code (`sitTo` stops on any fresh TIMED code) and in the logs.

## 4. Nudges

| # | Player, day | Help (at) | Level | The player's state | Followed |
|---|---|---|---|---|---|
| 1 | P1 d1 | plate (8:00) | stray | walking, Second Street | yes (8:22 line on leaving; minded at 8:35) |
| 2 | P1 d1 | close-up (3:45) | stray | truck jobs | no |
| 3 | P1 d1 | hour (4:30) | stray | **sit** at the Comet, 4:16–7:00 | no |
| 4 | P1 d1 | reels (8:40 pm) | stray | **sit** at the mine | yes (booth at 9:08) |
| 5 | P1 d1 | night (10:30 pm) | stray | reels job | yes |
| 6 | P1 d2 | hour (4:30) | town | **sit** in the office, 4:10–7:30 | no |
| 7 | P1 d2 | letter (7:10 pm) | stray | the same sit | no |
| 8 | P2 d1 | plate | stray | at the face | no (Starlite 8:18–8:21) |
| 9 | P2 d2 | plate | town | at the yard | yes |
| 10 | P2 d2 | prove (11:30) | stray | **sit** at the bank | yes (noon) |
| 11 | P2 d2 | hour | stray | at the yard | no (station 4:33–4:37) |
| 12 | P2 d2 | letter | stray | at the Comet | yes (7:48) |
| 13 | P2 d2 | reels | stray | **sit** on the field | no |
| 14 | P3 d1 | plate | stray | **sit** at the post office | no (Starlite 8:18–8:21) |
| 15 | P3 d2 | close-up | stray | at the Comet | yes |
| 16 | P3 d2 | hour | stray | **sit** at the post office | no |
| 17 | P3 d2 | night | stray | reels job | yes |

**Totals:**
- 17 nudges, matching the saves' counts: P1 7, P2 6, P3 4;
- 8 followed;
- 7 fired during a player's own sit, of which 2 were followed;
- planner questions: 0. The third level never came, because each help nudged twice at most;
- phase-two nudges: 0, by rule (`M.found`);
- bus nudges: none exist.

## 5. The bus, by phase-two day

See findings §3, Q3. Coded:

| | P1 | P2 | P3 |
|---|---|---|---|
| Phase-two days | 2 | 4 | 4 |
| Days beginning with the bus mended | 0 | 4 | 2 |
| Runs in time | 0 | 2 | 1 |
| Late run | 0 | 1 | 0 |
| By hand | 1 | 1 | 0 |
| Searched at the wrong place | 0 | 1 | 1 |
| Batteries | 2 taken: 1 lost at a death, 1 fitted to the car | 2 fitted | 1 on the charger across a death (kept), 2 fitted |

## 6. Vigils (sits of 20 minutes or more where the awaited thing could not happen that day)

| Kind | Instances |
|---|---|
| the 8:20, which couldn't come, or at the wrong place | P1 d4; P2 d4, d6; P3 d4, d5, d7 (6) |
| the 7:40 letter, which couldn't come | P1 d3, P2 d3, P2 d5 (the canceller passed); P2 d4, P3 d3, P3 d4 (no noon moment) (6) |
| a forenoon keeper removed by the broken chain | P1 d4 Sunup and the bank; P3 d4 the bank (3) |
| the plant on a broken night | P3 d6 (1) |
| the whole day at the yard | P3 d5 (1) |

17 in all; the first panel had 16. No linen-room vigils at ten, and no nine-o'clock watches at the mine without a line.

**Retries:**
- standing near the stray: 21 (the first panel: 25+), of which 3 reached "something more";
- refusals: 5, 3 and 16.

## 7. Deaths

| Player, day | Way, time | Glimpse | After |
|---|---|---|---|
| P1 d1 | transformer, 11:03 pm | full | night round at 11:02; Opal's night lost; **a charged battery lost for good** |
| P1 d2 | hoist, 11:03 pm | empty (Walt found on day 1) | night round; Opal's night lost |
| P1 d4 | rail, 6:09 pm | full | a day broken at 8:20 |
| P1 d5 | tower, 10:00 am | empty (Amos's noon found on day 2) | the stop |
| P2 d1 | tower, 11:56 am | full | used: the lock blown on day 2 |
| P2 d2 | transformer, 11:16 pm | full | night round; Opal's night lost |
| P2 d3 | rail, 11:15 pm | full | night round; Opal's night lost |
| P3 d1 | tower, 10:29 am | full | none stated |

## 8. The finale trace (P2, day 7)

- **10:50:** reels with Ray, the ninth slow time.
- **10:50, in slow time:** Dot's door to Second Street, then the court and the linen room.
- **11:00:** the sit stopped for the night round; answered at 11:01.
- **11:01:** a sit to 11:58.
- **11:20 (printed inside the sit):** Opal's line; slow time to midnight; the key.
- **11:58:** planner; midnight; all seven at rest; no closing question.
- **Day 8:** woke, two planner reads, stopped.

**Preconditions at 11:20:**
- the door to the hill: open;
- the claim papers: given;
- the plant: belted, flywheeled, fuel 1;
- the strings: hung (Walt's moment);
- **the carousel: false.**

`start-plant` would have been on offer at the face. `startPlant` would have printed the no-strings line.

Planner contents relevant to the plant: Walt's bulbs question, and the door. The prospector's promise is not in the planner.

## 9. Reported defects, tested

See findings §9 for the confirmed list (N1 to N15) and the false reports. Method: each report item was located in the log at its day and minute, then in day.js by line. An item counts as confirmed when the code produces the reported behaviour for the state the save shows.

## 10. Quit coding and survival

| Player | Stopped | Code | Could go on | Leading signs |
|---|---|---|---|---|
| P1 | after d5 | **structural (build)**: an unmendable relic gates every phase-two day | not to a whole day | 2 broken phase-two days; deaths used as day-ends |
| P2 | on waking d8 | **completion without closure**: the whole day done, no next step met | yes | ten moments; the last slow time sat through |
| P3 | d7, 8:21 am | **lost relic**: the morning broken by a bus not found | yes | a day sat through; the booth unsolved |

**Survival:**
- 3/3 through day 5;
- 2/3 at days 6–7;
- 1/3 woke on day 8;
- 0/3 after.

**New quit families for the house:**
- "completion without closure";
- "lost relic". It shares a mechanism with "behind an unpointed hour" (the first panel): a needed thing exists and is not shown.

## 11. Self-report (unvalidated, kept apart)

| | P1 | P2 | P3 |
|---|---|---|---|
| Best moments | the round; row three and the dog at 9:00 on day 2; Opal's reveal; the ninth's bell; persisting relics | deaths as scouting; the waking doors; the tightening; the hats; the dog; Opal's night line | the prospector and the Grandstand; the dog; minding the counter; the echoes; box 12; the hats |
| Why stopped | stuck at the bus; out of commands | did the whole day; nothing followed | the bus lost again; tired of the replay |
| Repeat named as chore | "a wall" (days 4–5) | no | yes |
| Death | curious, and for glimpses | "on purpose", paid off | "harsh" |
| What the game wants (their read) | help each finish their beat; one day with the whole town in | one perfect day; the ending at the plant or the bulbs | set the town right in one day; the plant powers the bulbs |
| Ray's death | stated (from Opal) | stated (from Opal) | a loss in April, from the envelope |

The reports undercount commands by 18–49% (about 390, 390 and 310, against 487, 709 and 608).

## 12. Comparison with earlier sessions

| Measure | 2026-10-17 | 2026-10-20, first panel | 2026-10-20, second panel |
|---|---|---|---|
| Reached the gate | — | 0/3 | 3/3 (day 3) |
| Helps lost to a sit | 2 | 5 silent, plus 1 | 0 silent, 3 with a line |
| Moments found by anyone | — | 4 | 10 |
| Post-key rounds | — | 6/13 | 15/16 |
| Death as scouting | — | 2/3 | 2/3 |
| Ray's death stated | — | 0/3 | 2/3 |
| Repeat named a chore | — | 3/3 | 1/3 (+1 "wall") |
| Structural stops | — | 0 | 1 (build) |

## 13. Instrument mapping

| Observed | Instrument | Change next time |
|---|---|---|
| Helps open at a sit's start, passed | the house's **offer log** | per sit, log every help on offer at the start and its fate; a solver route that sits once with no re-sit |
| "Passed" lines that weren't losses | the offer log | code each pass as a loss or not, by whether the hinge still landed |
| Nudges heard mid-sit | a **nudge log** | per nudge: level, player state (sit, job, walk), whether followed within the window |
| The bus's daily fate | a **relic log** | per phase-two day: the relic's place and state at 7:00, the run's time, the parcels delivered |
| Unmendable relics | a solver **lock check** | for each relic, a must-succeed: still mendable after a death or midnight holding each part |
| The finale's hour | a **last-slow-time probe** | record the player's place and action every 5 town minutes from 11:20 |
| Beliefs about Ray | the belief probe (first sheet) | keep, at each stop |
| Quit families | [[outputs/instrument-candidates/ic004-quit-hazard-analysis]] | add "completion without closure" and "lost relic" |
| Reports undercount | the house protocol | log counts only |

**Gate for the next session:**
- the build list in;
- three fresh simulated players, cold, README only, at least seven days each;
- read stops 1–5 off the relic, offer and nudge logs and the moment matrix;
- if time allows, replay this build once beside it as a noise floor.
