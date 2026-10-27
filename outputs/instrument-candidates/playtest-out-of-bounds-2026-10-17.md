---
title: Playtest working sheet — Out of Bounds, S2 morning, 2026-10-17
type: instrument-candidate
status: draft
project: out-of-bounds
grounding: ["[[instruments/the-house]]", "[[instruments/experience-constructs]]", "[[concepts/playtesting]]", "[[concepts/quit-points-and-drop-off]]", "[[concepts/llm-playtesters]]"]
instrument_page: "[[instruments/the-house]]"
addresses: "The analysis behind projects/out-of-bounds/playtests/2026-10-17-findings.md and -revision-brief.md: per-player, per-morning coding of the second session (S2 morning v5 build), the thaw ladder, quit coding, the cold check, self-report kept apart, the session-to-session comparison, and the instrument mapping"
created: 2026-10-17
updated: 2026-10-17
provenance: machine-written by playtest-analyst@v1 (instrument side, separate agent), 2026-10-17. Instrument side only; never loaded into an author skin or the pen.
---

# Working sheet: the morning, 2026-10-17

> [!warning] Instrument side
> Panel labels, self-report ratings, quit codes and construct mapping stay here.
> The author side gets only the findings and the brief, written as observations
> and wants.

## 0. Sources and how they were read

| Id | Kind | Panel label (as the harness set it) | Build | Read |
|---|---|---|---|---|
| P1 | simulated player, cold | "casual explorer" | morning.js @ S2 morning v5 (rebuilt 2026-10-17) | `morning-cli/players-v5/p1.json.log` (753 KB, 392 commands), `p1.json`; then `s2-morning-v5-panel/player-1-explorer.md` |
| P2 | simulated player, cold | "puzzle veteran" | the same | `p2.json.log` (707 KB, 415), `p2.json`; then `player-2-puzzler.md` |
| P3 | simulated player, cold | "story and character fan" | the same | `p3.json.log` (540 KB, 309), `p3.json`; then `player-3-story.md` |

**Method.** Each log was split on its command prompts. A throwaway script in the
session scratchpad (not kept in the vault) tagged each block with:

- the morning, counted by `wake`;
- the clock before and after;
- the place;
- event markers:
  - a keeper seen;
  - Opal moving the pegs, the card;
  - the bells;
  - the bus signed, unsigned, hands full, minding offered;
  - Dot's ball, her knocker, the ball lost;
  - the cup, the true line, slow time;
  - the cooler;
  - a refused code.

Behaviour was coded from that and from each save's `mem` (thaw, notes, tried,
hours, keys) before any report was read. `morning.js` and `AUTHOR.md` were read
afterwards to sort design from build. The digest's thaw marker caught
description text, so the thaw was coded from the saves' planner notes instead
(`<name>: <rung> now (morning N)`).

**Cold check.**

- README clean: no Author section, no timings.
- All three reports state README-only.
- The 16 refused codes (P1 7, P2 7, P3 2) were all codes offered earlier
  (`move-table`, `pegs-reach`, `ask-opal-card` on a no-card morning, `wait30`
  after the day ended, `work` at 9:04 having been offered at 8:11–8:15 that
  morning), or built by analogy (`ask-dot-noticed`). None shows knowledge from
  outside play.
- Open doors not closed by the harness: `AUTHOR.md`, `morning.js`,
  `test-route.js` and `players/` in the same folder. Logs cannot show file
  reads. Weight: no evidence of use.

**Panel check (informal; no written priority profiles were fixed in advance, so
this is not a house run).**

- **P1** went everywhere on morning 1 (all eight places by 8:27). It took two
  day-ending dares and repeated a mastered loop while varying details.
- **P2** ran one-variable tests and controls: morning 5, the odd six by number
  plus the flag stops; morning 7, a watch plus the switch plus no table fix. It
  died twice on purpose.
- **P3** asked most (55 asks over 5 mornings, against 51 over 7 and 35 over 7).
  It never touched the floor work.

The behaviour matches the labels. No per-turn would-continue, felt-intensity or
skim fields. One showing per player and no noise floor.

## 1. Action counts

| | P1 | P2 | P3 |
|---|---|---|---|
| Mornings | 7 (M7 ended 8:30, shake) | 7 | 5 (stop 8:09) |
| `do` actions | 350 | 356 | 278 |
| Stand | 162 (46%) | 179 (50%) | 111 (40%) |
| Sit: wait for what comes | 9 | 20 | 20 |
| Sit: half an hour | 13 | 8 | 8 |
| Ask actions | 51 | 35 | 55 |
| Planner views | 5 | 10 | 2 |
| Refused codes | 7 | 7 | 2 |
| Stands and sits at empty places (Sunup, PO, Comet, Second St) | 17 | 77 | 30 |
| Longest single-stand run | 15 (M5 8:16–8:31) | 25 (M4 PO 8:38–9:03) | 19 (M5 7:50–8:09) |

## 2. Per-morning coding

**Legend.**

- **Office:** A (beside her, odd six, by name); Ak (her key, cords laid her way);
  B (even blade opened before 7:10 and closed before 8:00); Bo (even blade opened
  and never closed); 12 (all twelve, no help); w (sat beside her and watched);
  ps6 (the odd six by `plug-some`).
- **Lost:** why route A was missed (asked out of time, wait overrun).
- **Fixes:** mb matchbook, co coaster, np napkin, mv off the joist, b3 booth 3
  with its time, cd coin door, up jukebox unplugged.
- **Sit:** size of the first sitting, worked (W) or not (–).
- **Bus:** S signed via minding; U unsigned; F the stop flagged.
- **Ball:** D (Dot rang it); th (lost on the 8:30 thump); P (the player won the
  free game).
- **Cup:** taken (✓); offered and passed (o); not offered (–).
- **Rungs:** gained that morning (O for Opal, D for Dot).

### P1

| M | Office | Lost | Fixes | Sit | Bus | Ball | Cup | TL / slow | Rungs | End |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 12 (sat 7:07, 3 asks, no time 7:09, w) | asked out of time | P 7:16; b3 7:20 dark, 7:48; mb 7:19 | 12 W | U (hands full) | P | – | no | D1 | died: mast 8:27 |
| 2 | A | — | mv 7:18 | 6 – (wait 7:21→8:10) | U | none (away) | – | no | O1 O2 | 9:30 |
| 3 | A | — | mv 8:29 (late) | 6 W | S; F Sunup (signed box) | th | o (9:05, twice, left) | no | O3 D2 | 9:30 |
| 4 | 12 | wait 7:01→7:11 | cd 8:20 | 12 – | F Comet (carton, left on step); short waybill | none | – | no | — | 9:30 |
| 5 | A | — | mb; b3 7:41 | 6 W | S | D | o (9:05, then sat 30) | no | O4 | 9:30 |
| 6 | A (left 7:09) | — | mb; b3 7:42 | 6 W | S | D | – (sat 30 across 9:02–9:30) | no | — | 9:30 |
| 7 | Bo (7:01, never closed) | test | mb; b3 7:44; cd 8:29 | 6 W | S | D | – | no | — | died: shake 8:30. **stop** |

### P2

| M | Office | Lost | Fixes | Sit | Bus | Ball | Cup | TL / slow | Rungs | End |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 12 | exploring | — | — | — | — | — | — | — | died: mast 7:10 |
| 2 | B (opened 7:01; beside, plug by pegs; closed 7:12) | — | np 8:16; P 8:16; b3 9:04; cd 9:05 | 6 – | U | P | o (9:05, left) | no | O1 | 9:30 |
| 3 | 12 | wait 7:01→8:13 | mb 8:15; P 8:40; up 8:52 | 12 W (8:14) | U (hands full) | P | – | no | D1 | died: shake 8:52 |
| 4 | A | — | mb 7:17; b3 7:45 | 6 W | S | D | – (left 8:30) | no | O2 O3 D2 | 9:30 (stood PO 8:38–9:03, Sunup 9:07–9:29) |
| 5 | ps6 → 12 | build (B23) | co 8:32 | 12 – | F PO (pouch in), F Sunup (box) | none | – | no | — | 9:30 |
| 6 | A (left 7:07) | — | mb 7:08; b3 7:41 | 6 W | S | D | ✓ 9:06 | **yes / yes**; pouch at the window 9:21, carton on the step 9:23 | O4 (offstage) D3 | 9:30 |
| 7 | w at 7:05, then B (opened 7:06, closed 7:11) | test | none (control) | 6 W | S | th | ✓ 9:05 (no TL: ball lost; second guarded line) | no | — | 9:30. **stop** |

### P3

| M | Office | Lost | Fixes | Sit | Bus | Ball | Cup | TL / slow | Rungs | End |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 12 (sat 7:06, 3 asks, no time 7:08, w) | asked out of time | P 7:42; b3 8:22 (second record); mb 8:23 | 12 – (away) | F Comet (carton, left on step) | P | – | no | — | 9:30 |
| 2 | A | — | mb 7:52 | 6 – | U; F Sunup (box carried) | none | o (9:05, left) | no | O1 O2 | 9:30 |
| 3 | Ak, then plug-odd again (B25) | — | P 7:50 (steady); cd 7:53; mb 7:54; b3 7:55 | 6 – | U | none (cd) | – | no | O3 | 9:30 |
| 4 | Ak (w after) | — | mb 7:16; mv 7:47; b3 7:49 | 6 – | U | none | – (sat 30 across 8:52–9:22) | no | O4 (truth heard at the card) | 9:30 |
| 5 | Ak (left 7:05) | — | mb 7:07; b3 7:27 dark, 7:41; mv 7:27 | 6 – | — | — | — | — | — | **stop** 8:09 (stood 7:50–8:09) |

### Totals

| | P1 | P2 | P3 | Players |
|---|---|---|---|---|
| Opal seen (first morning) | M1 7:06 | M1 7:07 | M1 7:05 | 3/3 |
| Dot seen (first morning) | M1 7:50 | M2 8:11 | M1 8:20 | 3/3 |
| Route A mornings (incl. key) | 4 | 2 | 4 | 3/3 |
| Route B | 0 (+1 Bo) | 2 | 0 | 1/3 (2/3 with Bo) |
| Route C, mirror, both circuits | 0 | 0 | 0 | 0/3 |
| Floor work, first sitting (on a six) | 4 | 3 | 0 | 2/3 |
| Minding the room | 4 | 3 | 0 | 2/3 |
| Dot rang her own ball | 3 | 2 | 0 | 2/3 |
| Cup offered and passed | 3 occasions (M3 ×2 blocks, M5) | 1 (M2) | 1 (M2) | 3/3 |
| Dot's true line | 0 | 1 | 0 | 1/3 |
| Slow time | 0 | 1 | 0 | 1/3 |
| Flood mornings | 2 | 2 | 1 | 3/3 |
| Day ended early | 2 | 2 | 0 | 2/3 |
| Coin door | 2 | 1 | 1 | 3/3 |
| Free game won by the player | 1 | 2 | 2 | 3/3 |
| Rang a room by hand | 0 | 0 | 0 | 0/3 |
| Tried to sign | 1 | 1 | 1 | 3/3 |
| Rode the bus | 0 | 0 | 0 | 0/3 |
| Parcels delivered | carton | pouch, carton | carton | 3/3 |
| Help mornings lost to a wait (not a half-hour) | 2 (M2 diner, M4 office) | 1 (M3) | 0 (crossings only, on mornings without a lull) | 2/3 |

## 3. The thaw ladder (from the saves' planner notes)

| | O r1 | O r2 | O r3 | O r4 | D r1 | D r2 | D r3 | D r4 |
|---|---|---|---|---|---|---|---|---|
| P1 | M2 | M2 | M3 | M5 | M1 | M3 | — | — |
| P2 | M2 | M4 | M4 | M6 | M3 | M4 | M6 | — |
| P3 | M2 | M2 | M3 | M4 | — | — | — | — |

- **Rung steps shown in place (in the office at 7:10, or the diner when Dot's
  came):** Opal 9 of 12 (P1 2/4, P2 3/4, P3 4/4); Dot 5 of 5.
- **Rung-4 truth heard:** P1 (M6, asked about herself); P3 (M4, asked about the
  card); P2 never asked after reaching it.
- **Mornings at a fixed Dot rung with her ball rung by herself:** P1 3 (M5–M7).
  This is the thaw's cap meeting F1a.
- **Help repeated after first success (route A):** P1 4/5 available mornings
  (M4 lost to a wait, M7 a test); P2 2/3 plus one intended equivalent (M5); P3
  4/4.

## 4. Help used, by rung

| Rung | V02 | V01 | B01 |
|---|---|---|---|
| 1 (Buddy) | 7:02 radio: heard by all on M1 (room) | 7:20 radio: heard by all three, on most mornings | 8:00 radio: heard by all three |
| 2 (planner question) | the flood note: P1 M1, P2 M3. "Who woke the court?": never fired | "whose game was it?": P2 M2, P3 M3; the thump question: P1 M3, P2 M7 | the short-waybill question: P1 M4 (read correctly), P2 M5 and P3 M1 (fired out of place, B29) |
| 3 (guarded line, the stray) | the stray at the stool: all three on M1 | Dot's second guarded line: P2 M7 only | hands full: P1 M1, P2 M3 (floods only). **No rung on an unworked six** (P3) |
| Off-ladder | — | the coin-door card: 3/3 | the timetable: 3/3 |
| **Missing** | — | **no rung of any kind points at the last cup** | — |

## 5. Quit coding (the house's codes)

| Player | Stopped at | Code | Could continue | Leading signs |
|---|---|---|---|---|
| P1 | after M7 (shake at 8:30) | frustrated (help produced nothing visible in the verdict or the rung); nothing new | yes (the cup offered at 9:05 on M5) | 3 mornings of a full Dot chain with no change; a 15-stand run; the shake as an act of frustration (self-reported) |
| P2 | after M7 | finished | yes | none: tested alternates once solved |
| P3 | M5, 8:09 | confused (could not tell what would help Dot); frustrated (the slow record played silent) | yes (the floor work offered at 7:50) | a 19-stand run; 0 floor work in 4 offers; the closed-talk spells read as unexplained |

**Survival** (share still playing at the start of each morning): M1–M5 3/3; M6–M7
2/3; after M7 0/3. Hazard: 1/3 within M5 (P3); 2/2 after M7. Compare 2026-10-16:
M1–M5 3/3, M6 2/3, M7–M8 1/3. The first drop is in the same place (morning 5 to
6). There is still no noise floor, so this is a shape, not a curve.

**Structural stops:** none. **Quit reasons by family:** progress stalled on one
keeper's thread (P1, P3); finished (P2).

## 6. Self-report (unvalidated, kept apart)

Ratings the players gave (1 to 5). The headings are their own. They are not
comparable across players and are not used in the findings.

| P1 | P2 | P3 |
|---|---|---|
| curiosity 5, falling to 3; clarity 3; caring 4 (Opal 5, Dot 4, the unseen 2); help satisfying 3 | fairness 4; clarity 3; solve 5; caring 4 | cared 4; town alive 3; clarity 2; helping 3 |

**Read against behaviour.**

- **P1:** the drop in curiosity matches the three unchanged mornings. Help at 3
  matches F1a, where he says the game said the help did not work.
- **P2:** solve at 5 matches the one full chain on M6.
- **P3:** clarity at 2 matches the zero floor work and the silent slow record.
- **Positivity, as the experience-constructs page warns.** Two of the three say
  they would keep playing, with conditions, and two stopped on a stalled thread.

**Checkable item** (story so far against state). Each report's account of who
Opal, Dot, Ray and Amos are matches the lines in its save.

- P3's "fairly sure it's Amos" is an inference, not a fact the game gave.
- P1's "Ray, her husband" is from Opal's remark, which is in his notes.
- P2's account of the true line matches his notes word for word in substance.

## 7. Session-to-session comparison (for the instrument)

| Metric | 2026-10-16 (v3 build, README primed) | 2026-10-17 (v5 build, cold) | Direction |
|---|---|---|---|
| Players reaching route A | 2/3 | 3/3 | up |
| First-morning Opal sightings | 1/3 | 3/3 | up |
| Mornings to first route A | P2 M3, P3 M1 | P1 M2, P2 M4, P3 M2 | — (priming removed) |
| Dot's true line | 3/3 | 1/3 | **down**: the cup was offered as an action in both builds (v3 from about 9:05 or 9:10). The difference is the README naming her true line last time |
| Mornings to first slow time | P2 ≈ M3, P3 M1 | P2 M6 | down |
| Empty-place stands and sits | 49 | 124 | up: vigils at posted hours, and stands replacing waits |
| Stands as share of actions | 29%, 27%, 38% | 46%, 50%, 40% | up: the wait rule distrusted |
| Asks per morning | 3.0, 2.3, 5.4 | 7.3, 5.0, 11.0 | up (the thaw opens questions) |
| Morning of stop | 6, 8, 5 | 7, 7, 5 | flat |
| Stops on a stalled thread | 0 (all "nothing new") | 2 | new |

**Confounded.** The panel is new, the build is new and the design is new. Two
showings per version are needed before any of these is a delta, as the house
page sets.

## 8. Authors' suspicions, tested

| Suspicion | From the logs | Verdict |
|---|---|---|
| The last cup and second sitting are an unheralded late gate for Dot's true line | 1 of the 5 mornings with Dot's own ball reached the true line. P1 passed it with the cup offered (M5) and sat across it (M6). P2 left at 8:30 (M4) and found it on M6. No hint rung points at it in the design or the build. The end line contradicts | **confirmed** |
| The slow record playing is never narrated | no text on 9 of 9 first-record queues; the strip's state flips to the regular's next record; 2 of 3 named it; P3 stopped 4 minutes after | **confirmed** (build: the design's clue table names it heard) |
| `wait` runs past events players needed | the rule stops only at sounds never held, anywhere in town. P1 M4 7:01→7:11 and P2 M3 7:01→8:13 (Opal lost); P1 M2 7:21→8:10 (the sitting and the bus lost); a ten-minute fallback with nothing unheard; 3 of 3 named it | **confirmed**: the rule as designed plus the build's fallback |
| "Watch" quietly commits the morning | the build removes the plug options at once (`besidePlug = "none"`). P2 tested it on M7 and named it. P1 and P3 used it only after the window had closed (M1); P3 M4 after her key had already done the help | **confirmed in the build, low cost**: no open help was lost to it |

## 9. Instrument mapping

| What this session observed | Instrument it belongs to | What to change next time |
|---|---|---|
| route reachability; a late required beat | the solver (`test-route.js`) | add a check that every required beat after a set piece has a hint rung; add the odd six by number, a watch before plugging, the key with a second plug, and a sit from 7:01 on a later morning |
| stops by morning and by unit | [[outputs/instrument-candidates/ic004-quit-hazard-analysis]] | code the quit turn at the turn; add "stalled on one keeper's thread" as a sub-code of stalled |
| the thaw as a reward | the house's per-turn log, behaviour-anchored | log per rung: the morning reached, seen in place, the next ask about the keeper, and whether the help repeats next morning. Never a scale |
| hint use | hint-ladder telemetry (new) | log each rung that fires and the next three actions; flag required beats with no rung |
| waiting | the house's stall fields | log each sit: start, stop, the events crossed, and whether a known event was crossed |
| vigils at posted hours | the house's skip and stall fields | count stands per place against the posted hour |
| cold protocol | the house protocol (what a persona may know) | move `AUTHOR.md`, `morning.js`, `test-route.js` and old logs out of the players' folder, or run players from a folder holding only the README and the build entry point |
| caring about Opal and Dot | the experience-constructs rule (behaviour-anchored only) | anchor on returns to a keeper after a help and asks after a help, as above |
| the end-of-morning verdict | the counterfactual-question debrief | at debrief, ask what would have changed Dot's morning, and check against state |

**Gate for the third session.**

- **Setup.** The build list (B16, B19–B38) in. Three fresh players, cold, from a
  folder with only the README. Two showings each if time allows.
- **Compare the v5 and v6 builds on:**
  - the share of mornings with Dot's own ball that end in her true line;
  - mornings to first floor work;
  - help mornings lost to a sit;
  - stands as a share of actions;
  - minutes of vigil per posted hour;
  - the "about herself" answer by rung;
  - room rings by hand;
  - first-morning Opal sightings (a regression check);
  - the morning of stop, and the stop reason.
