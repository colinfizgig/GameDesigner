---
title: Playtest working sheet — Out of Bounds, S2 morning, 2026-10-17 (third session)
type: instrument-candidate
status: draft
project: out-of-bounds
grounding: ["[[instruments/the-house]]", "[[instruments/experience-constructs]]", "[[concepts/playtesting]]", "[[concepts/quit-points-and-drop-off]]", "[[concepts/llm-playtesters]]"]
instrument_page: "[[instruments/the-house]]"
addresses: "The analysis behind projects/out-of-bounds/playtests/2026-10-17-s3-findings.md and -s3-revision-brief.md: per-player, per-morning coding of the third session (S2 morning v7 build), memento routes, the thaw ladder, quit coding, the cold check, self-report kept apart, the three-session comparison, the Author's build suspicions tested against code and logs, and the instrument mapping"
created: 2026-10-17
updated: 2026-10-17
provenance: machine-written by playtest-analyst@v1 (instrument side, separate agent), 2026-10-17, third session. Instrument side only; never loaded into an author skin or the pen.
---

# Working sheet: the morning, 2026-10-17 (third session)

> [!warning] Instrument side
> Panel labels, self-report ratings, quit codes and construct mapping stay
> here. The author side gets only the findings and the brief, written as
> observations and wants.

## 0. Sources and how they were read

| Id | Kind | Panel label (as the harness set it) | Build | Read |
|---|---|---|---|---|
| P1 | simulated player, cold | "casual explorer" | morning.js @ S2 morning v7 (rebuilt 2026-10-17, B19–B38 claimed fixed) | `morning-cli/players-v7/p1.json.log` (619 KB, 301 commands), `p1.json`; then `s2-morning-v7-panel/player-1-explorer.md` |
| P2 | simulated player, cold | "puzzle veteran" | the same | `p2.json.log` (765 KB, 371), `p2.json`; then `player-2-puzzler.md` |
| P3 | simulated player, cold | "story and character fan" | the same | `p3.json.log` (687 KB, 324), `p3.json`; then `player-3-story.md` |

**Method.**

- Each log was split on its command prompts by a throwaway script in the
  session scratchpad (not kept in the vault).
- Each block was tagged with:
  - the morning, counted by `wake`;
  - the clock after the action (slow-time headers parsed separately);
  - the place;
  - the event lines before the room header;
  - room lines that changed since the last visit;
  - the action codes added to or removed from the menu since the last
    command in the same place.
- The menu diff is what shows when `work`, `cup`, the plug choices and the
  ask lists came and went, and so which offers were passed by.
- Behaviour was coded from that and from each save's `mem` (thaw, notes,
  tried, timetable, found, noticed, glinted) before any report was read.
- `morning.js` was read afterwards, at the event loop, the sit and wait
  functions, the office and diner action builders, `askActions`, `finishDot`,
  `strayShows` and `endMorning`. It was read to test the Author's six
  suspicions and to sort design from build.
- Scripted checks:
  - repeated lines or sentences within one command's output: none, beyond
    the fact and its planner note;
  - event timestamps out of order within one output: 2;
  - consecutive sits at 9:29;
  - refused codes;
  - stands at empty places;
  - the longest stand run.

**Cold check.**

- The README is clean: no names, no timings. It now says standing takes a
  minute.
- All three reports state README-only.
- **30 refused codes** (P1 10, P2 6, P3 14):
  - 15 after the morning had ended;
  - 9 offered earlier in the same morning or at another time: the plug
    choices after 7:08, `watch` after 7:08, `wait-until` from the second
    stool, asks during Opal's thick, `move-table` after a shim;
  - 3 `booth3` or `move-table` on a morning whose box or floor had not been
    looked at;
  - 1 unheld hour (`wait-until 7:50`, P3 morning 2);
  - 1 built from an internal action code: `ring 13`, from the code
    `echo-card13` / `ask-opal-card13` (B50).
- None shows knowledge from outside play.
- **Open doors still not closed.** These sit in the run folder:
  - `AUTHOR.md`, which names the pad, the slip, the echoes, the glint and
    test routes;
  - `morning.js` and `test-route.js`;
  - `players/` and `players-v5/`.
- Logs cannot show file reads. Weight: no evidence of use. Third session
  running; the cold protocol in §9 is still unmet.

**Panel check (informal; no written priority profiles were fixed in advance,
so this is not a house run).**

- **P1** went everywhere on morning 1 (nine places by 8:36), took one
  day-ending dare, and rode the bus out. On morning 5 it repeated a mastered
  loop and asked everything again.
- **P2** ran single-variable tests: the switch on morning 2; a third table
  fix and an absence test on morning 4; winning the free game for her as a
  test (morning 4); a control morning on 7. It died twice on purpose.
- **P3** asked most: 89 asks over 4 mornings, against 56 over 5 and 52 over 7.
  It chose to follow Opal to her 8:00 ring over Dot's sitting.

Behaviour matches the labels. There were no per-turn would-continue,
felt-intensity or skim fields, one showing per player, and no noise floor.

## 1. Action counts

| | P1 | P2 | P3 |
|---|---|---|---|
| Mornings | 5 | 7 (M7 ended 8:29, shake) | 4 |
| Commands (all) | 301 | 371 | 324 |
| `do` actions | 261 | 332 | 282 |
| `look` | 32 | 28 | 34 |
| Planner views | 3 | 4 | 4 |
| Stand | 34 (13%) | 73 (22%) | 36 (13%) |
| Sit: for what comes | 44 | 41 | 29 |
| Sit: to the quarter | 3 | 3 | 13 |
| Sit: until an hour held | 14 | 23 | 10 |
| Ask actions | 56 | 52 | 89 |
| Echo actions | 4 | 5 | 5 |
| Refused codes | 10 | 6 | 14 |
| Stands and sits at empty places (Sunup, PO, Comet, Second St) | 16 | 25 | 34 |
| Longest single-stand run | 3 | 6 (M2 7:17–7:22) | 3 |
| Consecutive sits at 9:29 (slow time) | 6 (M5) | 2+ (M6; 3 wait-quarters at 9:29) | 6 (M3) |

## 2. Per-morning coding

**Legend.**

- **Office:**
  - A: beside her, the odd six, by name;
  - Ak: her key, cords laid her way;
  - B: even blade opened before 7:10 and closed before 8:00;
  - 12: all twelve, no help.
- **Lost:** why route A was missed.
- **Fixes:**
  - mb: matchbook; co: coaster;
  - mv: off the joist;
  - b3: booth 3, with its time;
  - cd: coin door;
  - up: jukebox unplugged;
  - P: the player won the free game.
- **Sit:** size of the first sitting.
  - W: worked.
  - –: not worked, with how it was passed.
- **Bus:**
  - S: signed via minding;
  - U: unsigned;
  - F: a stop flagged;
  - R: ridden out.
- **Ball:**
  - D: Dot rang it;
  - P: the player won it;
  - none.
- **Cup:**
  - ✓: taken;
  - o: offered and passed;
  - c: dried "beside" on a morning without her ball (no true line).
- **Q:** the closing planner question (ball, 12).
- **Rungs:** gained that morning (O for Opal, D for Dot).

### P1

| M | Office | Lost | Fixes | Sit | Bus | Ball | Cup | TL / slow | Q | Rungs | End |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 12 (sat 7:07, 3 asks, plug gone 7:08, `watch` refused) | asked out of time | mb 7:18; P 7:20; b3 7:20 dark, 8:19 (second record); cd 7:21 | 12 – (away at the Comet) | F Comet (carton to step); U | P | – | no | — | — | died: mast 8:36 |
| 2 | A (watch, plug-odd 7:07); slip 7:16 | — | mb 7:16; b3 8:00 | 6 – (wait-until 8:00 from 7:30, 7:50 not held; `work` listed 8:00–8:13, passed) | U | none | o (listed 9:15, sat past) | no | ball | O1 O2 | 9:30 |
| 3 | A; slip 7:14 | — | mb 7:15; b3 7:40 | 6 – (plain wait stopped 7:50; `work` listed 7:50–8:13, passed) | U; R 8:21 | none | c (9:20, after work2) | no | ball (again) | O3 D1 | 9:30 (PO vigil 8:27–9:00) |
| 4 | A; slip 7:13 | — | mb 7:14; b3 7:40 | 6 W (7:50) | S | D | ✓ | **yes / yes**; pouch 9:21, carton 9:23 | — | O4 D2 D3 | 9:30 |
| 5 | A; slip 7:13 | — | mb 7:13; b3 7:40 | 6 W | S | D | ✓ | yes / yes; pouch 9:21 | — | D4 | 9:30 (7 sits at 9:29). **stop** |

### P2

| M | Office | Lost | Fixes | Sit | Bus | Ball | Cup | TL / slow | Q | Rungs | End |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 12 (never sat; reached for a peg 7:09) | exploring | P 7:19 (Dot unseen); b3 7:21 dark; mb 7:21; mv 7:23; cd 7:24 | 12 – (away) | F Comet (carton to step); U | P | – | no | — | — | died: mast 8:56 |
| 2 | B (even open 7:02; sat 7:06; watch; plug-pegs 7:08; closed 7:11) | — | co 7:14; b3 7:40 | 6 – (plain wait stopped 7:50; `work` listed 7:50–8:14, passed) | U; F Sunup (box; set down 8:28) | none | c (9:20) | no | ball | O1 | 9:30 |
| 3 | A (asks, watch ×2, plug-odd 7:09); slip 7:16 (pad: second 0) | — | mb 7:17; b3 7:40 | 6 – (wait-until 8:00 from 7:41, 7:50 held; `work` listed 8:00–8:13, passed) | U | none | c (9:20) | no | ball (again) | O2 O3 | 9:30 |
| 4 | A; slip 7:11 | — | mb 7:12; mv 7:14 (a third fix as a test) | 6 – (wait-until 8:00 from 7:16, 7:50 held; `work` listed at 8:00; wait-until 8:15) | U | P 9:28 (test, Dot seen) | c (9:20) | no | ball (again) | O4 | 9:30 |
| 5 | A; slip 7:15 | — | mb 7:16; mv 7:18; b3 7:40 | 6 – (wait-until 8:15 from 7:40, 7:50 held: **`work` never listed**) | U (left 8:16) | none | o (Dot dried alone) | no | ball (again) | — | 9:30 (PO vigil 8:35–9:15). Woke to "helped nobody" |
| 6 | A; slip 7:12 | — | mb 7:13; mv 7:15; b3 7:40 | 6 W (wait-until 7:50, then look) | S | D | ✓ | **yes / yes**; pouch 9:23, carton 9:26 | — | D1 D2 | 9:30 |
| 7 | 12 (left alone, test) | test | none | 12 – (hands full) | R 8:21 | none | – | no | — | — | up 8:29; died: shake. **stop** |

### P3

| M | Office | Lost | Fixes | Sit | Bus | Ball | Cup | TL / slow | Q | Rungs | End |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 12 (sat 7:06, 3 asks, plug gone 7:08; `watch` and `plug-odd` refused) | asked out of time | mb 7:22; b3 7:22 dark, 8:29 (second record); P 7:24 | **12 W** (7:51, Dot seen 7:51) | U (hands full) | P | – | no | 12 | D1 | 9:30 (PO 8:44–9:02, Sunup 9:06–9:30, chalk seen) |
| 2 | A (plug-odd 7:07; asks across the ring); slip 7:14 (pad: second 0) | — | mv 7:21; b3 8:20 (second record) | 6 W (plain wait stopped 7:50) | S | D (seen) | ✓ | **yes / yes**; pouch 9:22, carton 9:24 | — | O1 O2 D2 D3 | 9:30 |
| 3 | Ak (cords 7:03); slip 7:16 | — | mv 7:18; cd 9:22 (after TL) | 6 W | S (then to Sunup 8:17–8:26 for the box) | D (unseen: walking back at 8:27) | ✓ | yes / yes | — | O3 D4 | 9:30 (7 sits at 9:29) |
| 4 | A; slip 7:17 | — | mv 7:19 | 6 – (to the office 7:20; wait-until 8:00 for the even ring, 7:50 held; diner 8:02 with `work` listed, passed) | U | none | o (Dot dried alone) | no | ball | — | 9:30. **stop** |

### Totals

| | P1 | P2 | P3 | Players |
|---|---|---|---|---|
| Opal seen (first morning) | M1 7:07 | M1 7:07 | M1 7:06 | 3/3 |
| Dot seen (first morning) | M1 8:20 | M1 8:20 | M1 7:51 | 3/3 |
| Route A mornings (incl. key) | 4 | 4 | 3 | 3/3 |
| Route B | 0 | 1 | 0 | 1/3 |
| Route C, mirror, both circuits | 0 | 0 | 0 | 0/3 |
| First-morning sit beside Opal lost to asking | yes | (did not sit) | yes | 2/2 sitters |
| Floor work on a six | 2 | 1 | 2 | 3/3 |
| Floor work listed and passed (mornings) | 2 | 3 (+1 never listed, sat past) | 1 | 3/3 |
| Minding the room | 2 | 1 | 2 | 3/3 |
| Dot rang her own ball | 2 | 1 | 2 | 3/3 |
| Ball mornings ending in TL | 2/2 | 1/1 | 2/2 | 5/5 |
| Slow time | 2 | 1 | 2 | 3/3 |
| Closing question "ball" on an unworked six | 2 | 4 | 1 | 3/3 (7 mornings) |
| Flood mornings | 1 | 2 | 1 | 3/3 |
| Day ended early | 1 | 2 | 0 | 2/3 |
| Coin door | 1 | 1 | 1 | 3/3 |
| Free game won by the player | 1 | 2 | 1 | 3/3 |
| Rang a room by hand | 0 | 0 | 0 | 0/3 |
| Rode the bus out | 1 | 1 | 0 | 2/3 |
| Opal's slip given and delivered | 4/4 | 4/4 | 3/3 | 3/3 (11/11) |
| Her key used (Opal / Dot) | 0 / 0 | 0 / 0 | 1 / 0 | 1/3 / 0/3 |
| Help mornings lost to a sit | 0 | 1 (M5) | ½ (M4) | 2/3 touched |

## 3. Mementos and echoes

| Memento | P1 | P2 | P3 |
|---|---|---|---|
| Ticket | stand 7:16 → echo 7:17 (M1) | stand 7:13 → echo 7:14 (M1); replayed M4 | stand 7:12 → echo 7:14 (M1); replayed 8:29 |
| Ore tag | stand 7:27 → echo 7:28 (M1) | stand 7:27 → echo 7:28 (M1) | stand 7:28 → echo 7:29 (M1) |
| Dance card | stray 7:11 → echo 8:32 (M1) | stand 7:03 (pre-sighting, card only); stray 7:11; **echo never played** | stray 8:32 → echo 8:34 (M1) |
| Old card | stand 7:10 → echo 7:11 (M2) | stand 7:10 → echo 7:11 (M3) | stand 7:09 → echo 7:11 (M3) |

- **Routes:** standing 10, the stray 2 (it also pointed P2 at one he had
  already noticed), the glint while sitting 0. `glinted` is empty in all three
  saves.
- **Code:** `stand` notices the place's memento on the first stand there
  (line 472); `sit` glints only for an unnoticed one. Standing is the morning's
  first verb in every place, so the glint is pre-empted by construction.
- **Echoes before a first sighting:** 0. The rule held (line 479); P2's early
  look gave the card only.
- **Self-report, coded (not used in findings as evidence of effect):**

| Memento | life | secret | method | way | needs of a keeper |
|---|---|---|---|---|---|
| Ticket | 3/3 | — | 3/3 (knocker is hers) | — | 3/3 (Dot) |
| Dance card | 3/3 | 2/3 (blank last dance) | 0 | 0 | 1/3 (P3: why the pegs mattered) |
| Old card | 3/3 | 3/3 (hidden on purpose) | 0 | 0 | 0 |
| Ore tag | 3/3 | 0 | 0 | 0/3 followed (build: no exit east, B53) | 0 |
| Ray's card (not a memento) | — | — | 3/3 (the shim, booth 3) | — | P3: Ray's care |

- **Behaviour against the ticket's method.** All three won the free game
  themselves on M1, 3–10 minutes after its echo and before seeing Dot. None
  did so on a morning meant for her, except P2's deliberate test.

## 4. The thaw ladder (from the saves' planner notes)

| | O r1 | O r2 | O r3 | O r4 | D r1 | D r2 | D r3 | D r4 |
|---|---|---|---|---|---|---|---|---|
| P1 | M2 | M2 | M3 | M4 | M3 (work2) | M4 | M4 | M5 |
| P2 | M2 (B, work beside) | M3 | M3 | M4 | M6 | M6 | — | — |
| P3 | M2 | M2 | M3 | M4 | M1 (flood) | M2 | M2 | M3 |

- **Rung steps shown in place:** Opal 12/12, Dot 10/10.
- **"About herself" by rung, heard:**
  - Opal: r1 P2; r2 P1 P3; r3 3/3; r4 3/3.
  - Dot: r1 3/3; r2 P1 P3; r3 P3; r4 P3.
  - Every rung's line was distinct.
- **Rung-4 truth repeated within a morning:**
  - P1 M4: self, card13, dance (3 in a row);
  - P3 M4: self, dance, card13 (3 in a row);
  - P2 M5: card13 only.
  - Code: `askActions` returns `TRUTH[k]` for any secret memento at rung ≥ 4,
    with no `said` guard (B45).
- **The spent-layer reply fired:** P3 M2 (Dot on Ray, on Opal), and the
  planner's warmer-day note. The design's spent rule works below the top.
- **First ask of the day about a person** gives the rung-0 remark at any rung
  (`if (r === 0 || !D.said[k + x])`). The source of F8.
- **Help repeated after first success (route A):** P1 4/4, P2 4/4, P3 3/3.

## 5. Help used, by rung

| Rung | V02 | V01 | B01 |
|---|---|---|---|
| 1 (Buddy) | 7:02 radio: 3/3 on most mornings (office, room) | 7:20 radio: 3/3 | 8:00 radio: 3/3 |
| 2 (planner question) | the flood note: P3 M1. "Who woke the court?": never fired | **"what spoils her ball, or who took it?": 7 mornings, 3/3, never the cause** (B46); "why so many at once?": P3 M1, acted on next morning; "whose game was it?": P2 M4; the thump question: never (no ball lost) | the 8:20 note: 3/3 on M1 |
| 3 (guarded line, the stray, the room) | the stray at the stool: M1; Opal's clock line: 3/3 (misread as the deadline by P1, P3) | Dot's word after her ball: 5/5, followed 5/5; her second guarded line: never | hands full: P3 M1, P2 M7 (floods only). **No rung on an unworked six** (design, unchanged since the second session) |
| Off-ladder | — | the ticket's echo (method): 3/3; the coin-door card: 3/3; the pad: 3/3 | the timetable: 3/3 |
| **Missing** | the time the plugging must begin | **anything at 7:50 that asks for hands** | — |

## 6. Quit coding (the house's codes)

| Player | Stopped at | Code | Could continue | Leading signs |
|---|---|---|---|---|
| P1 | after M5 (9:30) | nothing new; secondary: nothing to care about *for the unseen people* (self-report) | yes | a second identical full chain; 11 asks at Opal's top rung across M4–M5, one new line among them; 7 sits at 9:29 |
| P2 | after M7 (shake, deliberate) | finished | yes | none: tests after the solve |
| P3 | after M4 (9:30) | frustrated (a help lost to a chosen sit and an unannounced hinge), with nothing new at the top rung (self-report: would stop if lines dry up) | yes | the top-rung paragraph three times; the closing question pointing at the table |

**Survival** (share still playing at the start of each morning):

| Session | M1–M4 | M5 | M6 | M7 | after M7 |
|---|---|---|---|---|---|
| 2026-10-16 | 3/3 | 3/3 | 2/3 | 1/3 | 1/3 (M8) |
| 2026-10-17, second | 3/3 | 3/3 | 2/3 | 2/3 | 0/3 |
| 2026-10-17, third | 3/3 | 2/3 | 1/3 | 1/3 | 0/3 |

- **Hazard:** 1/3 after M4 (P3); 1/2 after M5 (P1); 1/1 after M7.
- **Morning of first TL:** P1 M4, P2 M6, P3 M2. Stops came 1, 1 and 2 mornings
  after the content was spent. Read the earlier curve as faster completion,
  not worse retention.
- There is still no noise floor: this is a shape, not a curve.

**Structural stops:** none. **Quit reasons by family:**

- content spent on the reachable keepers (P1);
- finished (P2);
- a help lost at an unannounced hinge, with the top rung flat (P3).

## 7. Self-report (unvalidated, kept apart)

Ratings the players gave (1 to 5). The headings are their own. They are not
comparable across players and are not used in the findings.

| P1 | P2 | P3 |
|---|---|---|
| curiosity 5; clarity 3; caring 4 (Dot more; Opal 5 if past reflection); help satisfying 4 (M4), 2 (M2–M3) | fairness 3; clarity 3; solve 4; caring 4 | cared 4; alive 4; clarity 3; helping 4 |

**Read against behaviour.**

- **P1:** help at 2 for M2–M3 matches F7, the closing line after partial
  help. Curiosity at 5 sits against a stop for nothing new: positivity, as
  the experience-constructs page warns.
- **P2:** fairness at 3 matches three mornings with `work` listed and passed.
  P2 attributes this to the waits; the logs show a plain wait stopped at 7:50
  on M2.
- **P3:** clarity 3 matches the lost M4.
- **Two of three say they would keep playing** with conditions (P2 yes, P3
  2–3 mornings); P1 one or two.

**Checkable item** (story so far against state).

- **P1:** the thaw stages and lines in his account match his notes. His claim
  that no text showed the stray is contradicted by his own log (§8).
- **P2:** the solve chain matches his M6 notes. His claim that waits "never
  stopped" at 7:50 is contradicted on M2.
- **P3:** "A. is Amos, who walked her home" is an inference. Nothing in his
  notes states it; the prospector's line that would is not in the morning.
  His Dot contradiction (who won the game) matches his notes exactly (B41).

## 8. The Author's suspicions, tested against code and logs

| Suspicion | Logs | Code | Verdict |
|---|---|---|---|
| A multi-event wait prints out of order | P2 M5 (`wait-until 8:15` from 7:40): 8:05, then 7:50, then 8:15. P1 M5 (`wait-until 8:40` from 8:16): 8:30, then 8:20, then 8:27, then 8:40. No other out-of-order output in 996 | `events(a, b)` runs `CHANGES.forEach(...)` (8:05, 8:30 …) before the 7:40, 7:50, 8:00, 8:15, 8:20 and 8:27 handlers | **confirmed** (B39) |
| Slow time makes waits crawl at 9:29 | 3/3: P1 M5 7 sits at 9:29; P3 M3 7; P2 M6 3 wait-quarters at 9:29; `wait-quarter (9:30)` from 9:26 lands at 9:27–9:28 | `pass(m)` advances `m/3` when `D.slow`; `sit(target)` passes `target − t + 0.05`, so each sit covers a third of the gap | **confirmed** (B40) |
| Some lines print twice | no repeated line or sentence in any output, beyond the event plus its planner note (the 8:15 layover) and the event plus the room line (Dot behind the counter) | — | **refuted** (cosmetic near-duplicates only) |
| Dot's rung-2 memory of Ray says he won | P3 M2 8:17 and M3 9:21; in his planner | `MEMORIES.dot.ray` (line 65) still has him winning | **confirmed** (B41) |
| The stray's planner note appears without its text | the dog line prints in the same output as the note in all three logs (P1 M1 7:11, P2 M1 7:11, P3 M1 8:32) | `strayShows()` always `say`s before `note` | **refuted**; P1 filtered his own output. Related: the showing waits for office or court after 7:10.5 (B49) |
| Opal's asks consume the plug window silently | P1 M1 and P3 M1: choices gone at 7:08; `watch` / `plug-odd` refused with the generic reply | choices listed only while `t < 8.05`; the "no time" `say` sits inside the action, which is no longer listed | **confirmed** (B42) |
| `wait` / `wait-until` past 7:50: fault or choice? | plain `wait` stopped at 7:50 whenever unheld (P1 M3, P2 M2, P3 M2); every crossing of 7:50 was a `wait-until` to a later chosen hour, with 7:50 in the listed held hours (P2 M3–M5, P3 M4) or not yet held (P1 M2) | `wait` caps at the next held hour and the next unheard sound; `wait-until` runs to its target | **choice**, every time. The cost is the unannounced hinge |

**Also found in code.**

- **B43.** `events()` pencils any hearable sound crossed, even when its event
  does not happen. The 8:27 slot is pencilled whenever the player is in the
  diner across 8:27, whether or not she plays. `nextUnheard()` stops a plain
  wait at any unheld sound anywhere and pencils it with no output (P1 M2
  7:30; P2 M1 8:27). This produced 8:27 in P2's list from M3 and P3's from
  M2.
- **B46.** `endMorning()` picks `padqBall` whenever the count was ≤ 6 and the
  second sitting known, regardless of the first line's strike.

## 9. Session-to-session comparison (for the instrument)

| Metric | 2026-10-16 (v3, primed) | 2026-10-17 second (v5, cold) | 2026-10-17 third (v7, cold) | Direction (second → third) |
|---|---|---|---|---|
| First-morning Opal sightings | 1/3 | 3/3 | 3/3 | held |
| Players reaching route A | 2/3 | 3/3 | 3/3 | held |
| Ball mornings ending in TL | — | 1/5 | 5/5 | **up** |
| Dot's true line | 3/3 | 1/3 | 3/3 | **up** |
| Mornings to first TL | — (primed) | P2 M6 | P1 M4, P2 M6, P3 M2 | up |
| Mornings to first floor work on a six | — | P1 M5, P2 M4, P3 never | P1 M4, P2 M6, P3 M2 | mixed (all three now) |
| Floor work listed and passed | — | P3 4 | P1 2, P2 3, P3 1 | spread to all |
| Stands as share of actions | 29%, 27%, 38% | 46%, 50%, 40% | 13%, 22%, 13% | **down** |
| Longest stand run | — | 15, 25, 19 | 3, 6, 3 | **down** |
| Help mornings lost to a sit | — | 3 | 1 + ½ | down |
| Empty-place stands and sits | 49 | 124 | 75 | down |
| Asks per morning | 3.0, 2.3, 5.4 | 7.3, 5.0, 11.0 | 11.2, 7.4, 22.3 | up |
| First-morning sitters losing Opal's window | — | 2/2 | 2/2 | flat |
| Rang a room by hand | 3/3 | 0/3 | 0/3 | flat |
| Morning of stop | 6, 8, 5 | 7, 7, 5 | 5, 7, 4 | earlier (content spent sooner) |
| Stops on a stalled thread | 0 | 2 | 1 (after a lost help) | down |

**Confounded.** The panel is new, the build is new and the design is new. The
house page asks for two showings per version before any of these is a delta.
The large moves (5/5 ball mornings to TL; stands) are well outside what a
three-player panel's noise would plausibly produce. Even so, they are
directions.

## 10. Instrument mapping

| What this session observed | Instrument it belongs to | What to change next time |
|---|---|---|
| an offered action passed by (`work` 6 times) | the solver (`test-route.js`) plus a new **offer log** | log, per morning, each required action's first listing, its last, and whether it was taken. Add a solver check that every required action at a set piece has a non-list invitation (a room line or a keeper's look) |
| the closing question's aim | hint-ladder telemetry | log each planner question with the morning's actual first failure (the pad line), and flag a mismatch. A must-fail check: the ball question on a steady table |
| a chosen sit across a held hour with an action | the house's stall fields | log each sit: start, stop, held hours crossed, and actions that opened and closed inside it |
| slow-time sit creep; out-of-order output | the build's smoke tests | a sit always reaches its target in one command; output timestamps are monotonic |
| hours held without being perceived | the solver | a must-fail check: an hour in `wait-until` whose event the player has not seen |
| the top-rung repetition | a line-repeat counter | no identical spoken line twice in one morning, per keeper |
| quit after content spent | [[outputs/instrument-candidates/ic004-quit-hazard-analysis]] | code "content spent" separately from "nothing new" (stalled), with the morning of first TL as a covariate |
| echo routes | the house's per-turn log | log notice route (stand, stray, glint), the echo played, and the next action on that keeper |
| caring about Opal and Dot | the experience-constructs rule (behaviour-anchored only) | anchor on asks after a help, returns to a keeper, and following a thread (the 8:00 ring chosen over Dot by P3) |
| the cold protocol | the house protocol (what a persona may know) | run players from a folder holding only the README and the entry point; strip internal names from action codes |

**Gate for the fourth session.**

- **Setup.** The build list (B39–B53) in. Three fresh players, cold, from a
  clean folder. Two showings each if time allows. Fix a noise floor by
  replaying v7 once alongside.
- **Compare v7 and v8 on:**
  - the first floor work: first morning in the diner at 7:50 with Dot seen;
  - offers passed;
  - closing questions matching the actual first failure;
  - first-morning sitters losing Opal's window;
  - help mornings lost to a chosen sit;
  - identical lines within a morning;
  - ball mornings ending in TL (a regression check, 5/5 now);
  - stands as a share of actions (a regression check);
  - first-morning Opal sightings (a regression check);
  - the morning of stop, and the stop reason, against the morning of first
    TL.
