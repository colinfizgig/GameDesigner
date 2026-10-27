---
title: Playtest working sheet — Out of Bounds, the whole-day text build, 2026-10-20
type: instrument-candidate
status: draft
project: out-of-bounds
grounding: ["[[instruments/the-house]]", "[[instruments/experience-constructs]]", "[[concepts/playtesting]]", "[[concepts/quit-points-and-drop-off]]", "[[concepts/llm-playtesters]]"]
instrument_page: "[[instruments/the-house]]"
addresses: "The analysis behind projects/out-of-bounds/playtests/2026-10-20-day-findings.md and -day-revision-brief.md: sources and method, per-player per-day coding, the moment matrix, offers seen and taken, windows against presence, vigils and retries, glimpses, the reported defects tested against code, quit coding and survival, self-report kept apart, comparison with earlier sessions, and the instrument mapping"
created: 2026-10-20
updated: 2026-10-20
provenance: machine-written by playtest-analyst@v1 (instrument side, separate agent), 2026-10-20, from playtests/day-cli/players/p1–p3.json(.log), playtests/day-cli-panel/player-1..3 reports, day.js, AUTHOR.md, README.md, test-route.js, addendum 2, addendum 1 and the five region files. Instrument side only; never loaded into an author skin or the pen.
---

# Working sheet: the whole day, 2026-10-20

> [!warning] Instrument side
> Panel labels, self-report, quit codes and instrument mapping stay here. The
> author side gets only the findings and the brief.

## 0. Sources and method

| Id | Kind | Panel label (as the harness set it) | Build | Read |
|---|---|---|---|---|
| P1 | simulated player, cold | "casual explorer" | day.js 2026-10-19, phase one throughout | `p1.json.log` (486 KB, 471 commands: 461 do, 5 planner, 4 wake, 1 new), `p1.json`; then `player-1-explorer.md` |
| P2 | simulated player, cold | "puzzler and planner" | the same | `p2.json.log` (841 KB, 689: 643 do, 25 look, 14 planner, 6 wake, 1 new), `p2.json`; then `player-2-puzzler.md` |
| P3 | simulated player, cold | "story reader" | the same | `p3.json.log` (415 KB, 407: 398 do, 5 planner, 3 wake, 1 new), `p3.json`; then `player-3-story.md` |

**Method.**
- **Scratchpad scripts** (not kept in the vault):
  - split each log on its `$ ` prompts, tagging each command with day (counted by `wake`), clock after the action, place, and death or refusal;
  - scan event lines for each true line's fixed fragment, giving the moment matrix;
  - sum the clock gaps per day, and the gaps inside `wait` and `wait-until`, giving the sitting share.
- **Offer counts:** `grep` of the menus for each hinge action's bracketed code.
- **Saves' `mem` read for:** phase, gate, tried, thaw, keys, doors, dog, relic, glimpses and days.
- **day.js read in full afterwards,** to place each reported fault and each window.
- **Reports read last,** and coded apart (§8).

**Cold check:**
- each player says it read only the README;
- no save shows the author's `phase2` switch;
- nothing in the logs refers to internal names.

**Met.**

## 1. Per-player, per-day coding

| Player, day | Ended | Do-commands | Commands by 10:15 | Town minutes | Of which sitting | Moments |
|---|---|---|---|---|---|---|
| P1 d1 | died 9:00 pm, transformer | 231 | 87 | 840 | 493 (59%) | Opal, Walt |
| P1 d2 | died 9:39 am, tower | 48 | 46 | 159 | 76 | — |
| P1 d3 | died 10:16 pm, rail | 114 | 37 | 916 | 761 (83%) | — |
| P1 d4 | died 11:33 am, bad air | 23 | 8 | 273 | 248 (91%) | — |
| P1 d5 | died 8:04 pm, hoist | 45 | 23 | 784 | 684 (87%) | Amos noon, Walt |
| P2 d1 | died 10:30 am, tower | 114 | 110 | 210 | 34 | Opal |
| P2 d2 | died 11:00 pm, transformer | 180 | 65 | 960 | 693 (72%) | Opal |
| P2 d3 | midnight | 110 | 42 | 1019 | 885 (87%) | Amos noon |
| P2 d4 | midnight | 89 | 31 | 1019 | 718 (70%) | Opal, Walt, Amos noon, Hal (no winner) |
| P2 d5 | died 2:48 pm, bad air | 57 | 44 | 468 | 241 | Opal, Walt, Amos noon |
| P2 d6 | midnight | 48 | 36 | 1019 | 803 (79%) | Opal, Walt, Amos noon, Hal |
| P2 d7 | midnight | 45 | 25 | 1019 | 812 (80%) | Opal, Walt, Amos noon, Hal |
| P3 d1 | midnight | 221 | 119 | 1019 | 706 (69%) | Opal |
| P3 d2 | died 12:03 pm, tower | 53 | 25 | 303 | 206 | Walt, Amos noon |
| P3 d3 | midnight | 69 | 26 | 1019 | 942 (92%) | Walt, Amos noon |
| P3 d4 | midnight | 55 | 26 | 1019 | 907 (89%) | Opal, Walt, Amos noon |

**Final saves:**

| Player | Thaw | Tried (of 7) | Planner notes |
|---|---|---|---|
| P1 | Opal 2, Walt 3, Amos 3 | 3 | 39 |
| P2 | Opal 4, Walt 4, Amos 4, Hal 4 | 4 | 37 |
| P3 | Opal 3, Walt 4, Amos 4 | 3 | 35 |

- Gate false and phase 1 for all three.
- Dog step 2, not home, for all three.
- Planner growth at each wake: P1 34, 35, 38, 39; P2 27, 33, 34, 35, 37, 37; P3 33, 34, 35.

## 2. The moment matrix

| Moment | Player-days achieved | Players |
|---|---|---|
| Opal's morning | P1 1; P2 6; P3 2 | 3/3 |
| Dot's morning | 0 | 0/3 |
| Walt | P1 2; P2 4; P3 3 | 3/3 |
| Amos at noon | P1 1; P2 5; P3 3 | 3/3 |
| Hal | P2 3 | 1/3 |
| Buddy | 0 | 0/3 |
| Amos at dusk | 0 (live on 7 evenings: P1 d5; P2 d3, d4, d6, d7; P3 d3, d4) | 0/3 |
| Dot's night | 0 | 0/3 |
| Ray | 0 | 0/3 |
| Opal's night | 0 | 0/3 |

Most on one day: P1 2, P2 4, P3 3. The solver gets 10 on day 4.

## 3. Offers seen and taken (hinge actions)

| Code | P1 seen / taken | P2 | P3 | Window |
|---|---|---|---|---|
| mind | 0 / 0 | 0 / 0 | 0 / 0 | 8:27–8:45 |
| close-up | 0 / 0 | 0 / 0 | 0 / 0 | 4:15–4:45 |
| prove | 2 / 0 | 13 / 6 | 0 / 0 | 12:00–12:30 |
| hour | 0 | 0 | 0 | 5:00–5:05 |
| throw12 | 0 | 0 | 0 | 7:40–7:43 pm |
| invite | 1 / 0 | 5 / 4 | 0 | 7:50–8:00 pm |
| say-word | 0 | 0 | 0 | needs the reveal (B5) |
| reels | 0 | 0 | 0 | 9:10–9:15 pm |
| answer-night | 0 | 0 | 0 | 11:00–11:10 pm |
| answer-even | 0 | 2 / 1 | 0 | 8:00–8:03 |
| take-envelope | 15 / 1 | 26 / 4 | 15 / 1 | after each sort |
| master-key | 5 / 2 | 4 / 0 | 2 / 0 | vault open, before 11:55 |

**Refused codes** (the "No action" line):
- P1, 4: ask-opal before 9, sit-counter, ball, go-up.
- P2, 4: blind, drive-links, invite, go-up.
- P3, 6: ask-opal before 9, hats, sit-counter, powder, wrench, ball.

## 4. Windows against presence

| Help | Player-day | Place and clock | Code |
|---|---|---|---|
| plate | all 15 player-days at the Starlite at 8:20 | left 8:20–8:24 | never in window |
| close-up | P1 d1 | Starlite, sat 2:36 to 5:00 | passed in a sit |
| prove | P1 d3 | Links 12:00 and 12:09, offered | offered, walked on |
| prove | P1 d5 | Links, sat 11:30 to 1:10 | passed in a sit |
| hour | P2 d3 | station, sat 3:00 to 5:55 (no card) | passed in a sit |
| hour | P2 d7 | station, card given 3:45, sat to 5:05 | boundary miss |
| letter | P2 d4 | post office 3:47 to 7:18, then booth | left 22 min early |
| letter | P3 d4 | post office 11:59 to 7:17, then booth | left 23 min early |
| reels | P3 d4 | booth, sat 9:01 to 11:59 pm | passed in a sit |
| night round | P2 d3 | linen 8:13 to 10:01, office 10:02 to 11:59 | wrong room through it |
| night round | P3 d1 | linen 9:12 to 10:00, office 10:00 to 11:59 | wrong room through it |
| night round | P1 d3, P3 d3 | linen until 10:00 or 10:01 | left |

## 5. Vigils, retries and deaths

**Vigils** (waiting at a clue's place for its hour, with nothing happening): 16 in all.

| Vigil | P1 | P2 | P3 | Total |
|---|---|---|---|---|
| booth after Ray met | d3, d5 | d3, d4 | d3, d4 | 6 |
| mine or trail at nine | d3 | d2, d4, d5 (9 am) | d1 | 5–6 |
| linen room "after ten" | d3 | d3 | d1, d3 | 4 |
| office "letter at dusk" | — | — | d3, noon to 8 pm | 1 |

**Retries.** Still-dog with no step left: 17 "waiting for something more" plus 8 "not today", 25 in all. Visits to the face (the plant): P1 7, P2 7, P3 5.

**Opal's round after the key's 7:05 line:**
- skipped: P1 d2, d3, d4, d5; P2 d3; P3 d2, d3;
- answered: P2 d2, d4–d7; P3 d4;
- that is 7 skipped of 13 post-key mornings.

**Deaths and glimpses:**

| Player, day | Way | Clock | Glimpse | Deliberate? | Cost seen |
|---|---|---|---|---|---|
| P1 d1 | transformer | 9:00 pm | empty (Opal's morning done that day) | yes, "to see what it did" | none |
| P1 d2 | tower | 9:39 am | full (Amos at the open vault) | yes, "to see what would happen" | the day |
| P1 d3 | rail | 10:16 pm | full (shot crowd) | yes, for the glimpse | none |
| P1 d4 | bad air | 11:33 am | full (survey flags) | yes, for the glimpse | the day |
| P1 d5 | hoist | 8:04 pm | empty (Walt done) | yes, "to end it" | none |
| P2 d1 | tower | 10:30 am | full | read Amos's "hands" as clock hands | the day |
| P2 d2 | transformer | 11:00 pm | empty | yes, for a night glimpse | none |
| P2 d5 | bad air | 2:48 pm | full | yes, for a day glimpse | Hal's moment |
| P3 d2 | tower | 12:03 pm | empty (Amos noon done that day) | reason unstated | the afternoon |

- Full glimpses 5, empty 4. The same way twice: 0.
- A glimpse followed by an action it showed: 1 (P2's tower, then the vault on d2).

## 6. Reported defects, tested

| Report | Players | Verdict | Where |
|---|---|---|---|
| The bus in two places | P1 | real | 219 |
| Wire, truck, cap and wall text static | P1, P2, P3 | real | 217, 218, 222 |
| Bus "flat" after the tyre | P1, P2 | real (until all three repairs) | 219 |
| "Ashtray, mended" | P1, P2, P3 | real | 219 |
| Tank wording; pour stays offered | P1 | wording real; offer not (only with a can) | 359, 375 |
| Cash repeatable | P1 | real | 409 |
| Clock loose | P1 | not real (whole-minute display) | 32 |
| Water tower's foot blank | P1 | real | `P` lacks the key |
| Booth inside shown from outside | P1, P3 | real | 227 |
| Master key never given | P1, P3 | real | 408 |
| No truck fuel | P1 | real (not built) | 415, 591 |
| Day 1 "three lines" | P1, P2, P3 | real | 758 |
| ask-opal fails before 9 | P1, P3 | real | 293 |
| Prospector's Ray answer ambiguous | P1 | real (wording) | 722 |
| The rush passive | P1 | as designed for phase one | 164 |
| Hats only on day 1 | P1, P2, P3 | real (carried silently) | 779, 289 |
| Postcards come back | P2, P3 | real | 307 |
| Key tossed twice | P2 | real | 591 |
| Jack "from under the truck" | P2 | real | 545 |
| Drive command, no refusal | P2 | not real (log line 5776) | 800 |
| Five-minute layover instant | P2 | real (phase-one cover) | 156 |
| Sort length varies | P2 | not real (street and key) | 577 |
| Silent actions | P2 | real | 358, 374, 416, 719, 721 |
| Night glimpses empty | P2 | real against §12 | 734 |
| Opal no ask early | P3 | real | 293 |
| Ray never again | P2, P3 | real (no presence line; window) | 443–451 |
| Prospector at work after nine | P2, P3 | real | 232 |
| Pinball with no dimes | P3 | real (minor) | 315 |
| Flat battery wording | P3 | wording only | 369 |

**Defects found in code, not reported:**
- B5: the right word;
- B7: planner columns;
- B11: "drawn in" and "at rest";
- B12: the count;
- B19: "dead" on the menu;
- B22: the closing question;
- B23: the hour window;
- B24: unbuilt hint channels;
- car fuel never burns.

## 7. Quit coding and survival

| Player | Stopped | Code | Could go on | Leading signs |
|---|---|---|---|---|
| P1 | after d5 | **nothing new**; secondary **confused** (the plant, "hands", the junction) | yes | 4 scouting deaths; 4 skipped rounds; vigils |
| P2 | after d7 | **stalled** at a plateau (4 moments, 3 full days) | yes | identical days 6–7; 4 invitations; the boundary miss |
| P3 | after d4 | **stalled** on the thread cared about (Dot and Ray), after its prep | yes | 13 hours sat on d3–4; the reels sat through |

**Survival:** 3/3 through day 4, 2/3 at day 5, 1/3 at days 6–7, 0/3 after.

**Hazard:** 1/3 after d4, 1/2 after d5, 1/1 after d7.

**Structural stops:** none. **Gate reached:** 0/3. This is a new quit family for the house: **"behind an unpointed hour"**. Every remaining moment was reachable; none had a pointer the player had met.

## 8. Self-report (unvalidated, kept apart)

| | P1 | P2 | P3 |
|---|---|---|---|
| Best moments | the round; the echo trail; the ghost logic; the thaw stages; glimpses; persisting repairs | the round; the ninth's bell; glimpses; the moment count; the car and truck; Hal's and Walt's manner | the round; the echo trail; the prospector; Amos's letter; the midnight roll call |
| Why stopped | out of ideas; 40 commands to set up each day; long option lists | plateau; routine as "the boring part" | stuck on Dot and Ray; chore replays and waiting |
| Repeat named as chore | yes | yes | yes |
| Death | died on purpose for glimpses | "a research tool" | tower death "cost me the dusk letter" |
| What the game wants (their read) | help each ghost finish; Dot and Ray to row three | all ten moments in one day | each ghost at rest, ideally in one day |

**Commands counted in the reports:** about 270, 290 and 240, against logs of 461, 643 and 398. Reports undercount by 40–60%.

## 9. Comparison with earlier sessions

| Measure | 2026-10-17 (fourth morning) | 2026-10-19 (cards 3) | 2026-10-20 (whole day) |
|---|---|---|---|
| Helps lost to a sit | 2 | — | 5, plus 1 boundary miss |
| Death as scouting | — | 2/3 planned | 2/3 deliberate |
| Ray's death deduced | — | 3/3 by day 5 | 0/3 |
| Repeat named a chore | — | 3/3 | 3/3 |
| Reached the gate | 0 (phase one only) | — | 0/3 |
| Envelope refused | — | 2/3 planned | 0/3 in play |

## 10. Instrument mapping

| Observed | Instrument | Change next time |
|---|---|---|
| Helps opening and closing inside a sit | the house's stall fields plus an **offer log** | log, per sit, every help whose window opened during it and whether it was named; a solver must-fail for any silent pass |
| No gate in 16 player-days | the solver (`test-route.js`) | a "player-like" route: arrive at each keeper's place without its hour and check a pointer is met within one day; record the day of gate per player |
| Vigils at clue places | a **vigil code** in the house log | code waits of 30 or more town minutes at a place a clue named, with no event; count per clue |
| Opal's key read as release | the offer log | log post-key mornings with the player's place at 7:10 and the round answered or not |
| The moment count read as a target | a planner-display check | a smoke test that the day summary carries no count (round 10) |
| The reveal not reached | a **belief probe**, behaviour-anchored | at stop, record what the player says about Ray, Dot and the spring, coded against §9's discrepancy table; no construct inferred |
| Planner columns gated | a planner smoke test | a column per met keeper from the first meeting |
| The right word's second route | the solver | a must-succeed: echo and bill, without Opal, make "say-word" available |
| Glimpse "owed" by day | the solver | a must-succeed: a first-day transformer death after Opal's morning shows a full glimpse |
| Reports undercount | the house protocol | use log counts only; ask players for the day of stop, not command totals |
| "Behind an unpointed hour" stops | [[outputs/instrument-candidates/ic004-quit-hazard-analysis]] | a quit family of its own, separate from "nothing new" |

**Gate for the next session:**
- the build list in;
- three fresh simulated players, cold, from a clean folder, README only;
- at least five days each;
- read the brief's stop items 1–5 off the offer log and the moment matrix;
- replay this build once beside it, if time allows, as a noise floor.
