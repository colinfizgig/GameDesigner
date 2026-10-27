---
title: Playtest working sheet — Out of Bounds, S2 morning, 2026-10-16
type: instrument-candidate
status: draft
project: out-of-bounds
grounding: ["[[instruments/the-house]]", "[[instruments/experience-constructs]]", "[[concepts/playtesting]]", "[[concepts/quit-points-and-drop-off]]", "[[concepts/llm-playtesters]]"]
instrument_page: "[[instruments/the-house]]"
addresses: "The analysis behind projects/out-of-bounds/playtests/2026-10-16-findings.md and -revision-brief.md: per-player, per-morning coding, quit coding, contamination weights, self-report kept apart, and what instruments the session maps onto"
created: 2026-10-16
updated: 2026-10-16
provenance: machine-written by playtest-analyst@v1 (instrument side, separate agent), 2026-10-16. Instrument side only; never loaded into an author skin or the pen.
---

# Working sheet: the morning, 2026-10-16

> [!warning] Instrument side
> Panel labels, self-report ratings, quit codes and construct mapping stay here.
> The author side gets only the findings and the brief, written as observations
> and wants.

## 0. Sources and how they were read

| Id | Kind | Panel label (as the harness set it) | Build | Read |
|---|---|---|---|---|
| P1 | simulated player, cold | "casual explorer" | morning.js @ S2 morning v3 | `projects/out-of-bounds/playtests/morning-cli/players/p1.json.log` (355 KB), `p1.json`; then `s2-morning-panel/player-1-explorer.md` |
| P2 | simulated player, cold | "puzzle veteran" | the same | `p2.json.log` (392 KB), `p2.json`; then `player-2-puzzler.md` |
| P3 | simulated player, cold | "story and character fan" | the same | `p3.json.log` (291 KB), `p3.json`; then `player-3-story.md` |
| X1–X5 | consult letters, design reading | Wells, Blackwood, wright-editor, Marcus, Dudeney | design/S2-morning-v3.md | `s2-morning-panel/expert-*.md` |

Method: each log was cut into command blocks (command, action label, response
text before the next clock header, the clock and place after) by a throwaway
digest script, not kept. Behaviour was coded per morning before any
report was read. The source code of `morning.js` was then read to sort design
findings from build behaviour.

**Panel check (the house's consistency check, informal).** The labels match the
behaviour: P1 wandered (17 waits at empty places, most varied actions, two
day-ending experiments); P2 ran controlled one-variable mornings (M4 bus by hand,
M6 table moved, M7 no fix, M8 booth 3 alone); P3 asked most (27 ask actions in 5 mornings, against 18 each for P1 and P2 over 6 and 8) and skipped the table on morning 1. No
written priority profiles were fixed in advance, so this is not a house run in
the instrument's sense: no blind protocol held (README), no per-turn
would-continue or felt-intensity fields, no showings, no noise floor.

## 1. Action counts

| | P1 | P2 | P3 |
|---|---|---|---|
| Mornings | 6 (M6 partial, stop 8:27) | 8 | 5 |
| `do` actions | 210 | 230 | 188 |
| Stand still | 60 | 63 | 71 |
| Ask actions | 18 | 18 | 27 |
| Sit and wait | 13 | 17 | 9 |
| Stands and sits at empty places (Sunup, PO, Comet gate, Second St) | 17 | 10 | 22 |
| Mistyped numbers ("No such action") | 7 | 0 | 2 |
| Wrong action from a shifted number (self-reported) | 1 (coin door, M2) | 1 (wrong ask, M4) | 0 |

## 2. Per-morning coding

Legend. Office: A beside her (odd only); B switch; C pegs; all = twelve at 7:10;
help-all = sat beside and plugged all twelve. Fixes: mb matchbook, mv moved off
the joist, b3 booth 3 (time), cd coin door, up jukebox unplugged. Sit = first
sitting size (worked / not worked). Ball: Dot = she rang it; thump = lost on
8:30; none(x) = no ball, reason. TL true line. Slow = slow time.

### P1

| M | Office | Opal seen | Diner | Sit | Bus | Ball | TL | Slow | End |
|---|---|---|---|---|---|---|---|---|---|
| 1 | B by accident (even opened 7:09, never closed) | no (standing in court 7:00–7:06) | player plunged 7:14 (free game); b3 8:30; mb 8:38 | 6 worked | signed (P1 riding the bus 8:16) | none (spent) | no | no | died: transformer 8:54 |
| 2 | B 7:08 + help-all 7:06; closed 8:01 | yes 7:05 | mb 7:11; cd 7:12 (mistyped); b3 7:40 | 6 worked | signed | none (cd) | no | no | 9:30 |
| 3 | B 7:02, closed 8:02 | — | mv + mb 7:13; up 7:40; b3 7:40 | 6 worked | signed | none (up) | no | no | 9:30 |
| 4 | all (no switch, "to save time") | — | mb 7:02; mv 7:40; b3 7:46 | 12 flood | unsigned | player plunged 8:35 (free game won for her) | no | no | died: tilt 8:40 |
| 5 | B 7:01, closed 8:00 | — | mv + mb 7:09; b3 7:40 | 6 worked | signed | Dot | yes | no ("missed") | 9:30 |
| 6 | — | — | — | — | flag Sunup (one wait 7:03→8:25), box down | — | — | — | **stop** 8:27 |

### P2

| M | Office | Opal seen | Diner | Sit | Bus | Ball | TL | Slow | End |
|---|---|---|---|---|---|---|---|---|---|
| 1 | all (switch opened 7:11, after ring) | no (standing in court 7:02–7:08) | mb 7:23; cd 7:24 (Dot unseen); player plunged 7:32; b3 8:18 | 12 (arrived 8:18) | flag Comet 8:10 (carton); unsigned | none (spent) | no | no | died: transformer 8:33 |
| 2 | B 7:01 + help-all 7:08; closed 8:33 | yes 7:05 | mb 7:18; b3 7:40 | 6 worked | signed | Dot | yes | no ("missed") | 9:30, carton walked to Comet |
| 3 | C 7:02 then A 7:06 | — | mb 7:11; b3 7:40 | 6 worked | signed | Dot | yes | **yes** | 9:30 |
| 4 | A (cards read 7:06, after she sat) | — | mb 7:10; b3 7:40 | 6, not worked (left 7:50) | flag Comet + Sunup; unsigned | none (no lull) | no | no | 9:30 |
| 5 | A | — | mb 7:08; b3 7:40 | 6 worked | signed + flag Sunup | Dot | yes | **yes** | 9:30 |
| 6 | A; stood in office to 7:22 | — | mv 7:25; b3 7:40 | 6 worked | signed | Dot | yes | **yes** | 9:30 |
| 7 | A | — | none (control) | 6 worked | signed | thump | no | no | 9:30 |
| 8 | A | — | b3 7:40 only | 6 worked | signed | Dot | yes | **yes** | **stop** after 9:30 |

### P3

| M | Office | Opal seen | Diner | Sit | Bus | Ball | TL | Slow | End |
|---|---|---|---|---|---|---|---|---|---|
| 1 | A (cards 7:04, still 7:04→7:05, odd 7:07) | yes 7:05 | looked at bob and floor, no fix; b3 8:16 | 6 worked | signed | thump | no | no | 9:30 |
| 2 | A chosen 7:09, ring came first: all (B2) | — | mb 7:12; cd 7:13; b3 7:40 | 12 flood | unsigned | — | no | no | 9:30 |
| 3 | A | — | mb 7:17; b3 7:40 | 6 worked | signed | Dot | yes | **yes** | 9:30 |
| 4 | A; stood in office 7:10–8:02 | — | none | 6 worked | signed; P3 rode the bus 8:16 | thump (offstage) | no | no | 9:30 |
| 5 | A; rang room 9 at 7:07 | — | none | 6, not worked | flag PO (pouch) + Sunup (box); unsigned | — | no | no | **stop** after 9:30 |

### Totals

| | P1 | P2 | P3 | Players |
|---|---|---|---|---|
| Opal seen (first morning) | M2 | M2 | M1 | 3/3 |
| Dot seen (first morning) | M1 | M2 | M1 | 3/3 |
| Route A mornings | 0 | 6 | 4 | 2/3 |
| Route B mornings | 4 | 1 | 0 | 2/3 |
| Route C alone | 0 | 0 | 0 | 0/3 |
| Dot rang her own ball | 1 | 5 | 1 | 3/3 |
| Slow time | 0 | 4 | 1 | 2/3 |
| Flood mornings | 1 | 1 | 1 | 3/3 |
| Day ended early | 2 | 1 | 0 | 2/3 |
| Coin door opened | 1 | 1 | 1 | 3/3 |
| Rang a room by hand | 2 | 2 | 1 | 3/3 |
| Tried to sign | 1 | 1 | 1 | 3/3 |
| Tried to deliver a parcel after 9:20 | 1 | 2 | (followed box M4, M5) | 3/3 |

## 3. Help used, by rung

| Rung | V02 | V01 | B01 |
|---|---|---|---|
| 1 (Buddy) | 7:02 office radio present; heard by all three from M2 (P1 M2, P2 M2, P3 M2 onward) | 7:20 line **absent** from build | 8:00 line **absent** |
| 2 (planner question) | **absent** (build writes statements) | **absent** (statement only) | statement only |
| 3 (guarded line) | Opal's present on first sighting (all three) | Dot's thump line **absent** | hands-full line **absent** |
| Off-ladder | the 9:20 "missed" note: decoded by P2 (primed), not by P1 | the coin-door card: used by 3/3; for P3 the most valued object; forfeits the day's true line | the timetable: read by 3/3 on M1 |

The diner effectively ran on the coin-door card plus the menu (confound 1); its
designed ladder was not tested.

## 4. Quit coding (the house's codes)

| Player | Stopped at | Code | Could continue | Leading signs |
|---|---|---|---|---|
| P1 | M6, 8:27, Sunup | nothing new; confused (the 9:20 note) | yes | one 82-minute wait; 17 empty-place waits; M3 and M6 described as mostly waiting; "needs a notebook and a stopwatch" |
| P2 | after M8 | finished (own experiments exhausted) | yes | replay cost ~25 commands per morning; named quit risk: undeliverable parcels |
| P3 | after M5 | nothing new (the people) | yes | all ask pairs used by M2; self-lines fixed; no new person findable |

**Survival** (share still playing at the start of each morning): M1–M5 3/3; M6
2/3; M7–M8 1/3. Hazard: 1/3 at the M5→M6 boundary, 1/2 within M6, then 1/1
after M8 (the last player). Three runs is far below any noise floor; this is a
shape to compare next time, not a curve.

**Structural stops:** none. No dead ends or loops.

## 5. Self-report (unvalidated, kept apart)

Ratings the players gave, 1 to 5. Not comparable across players (each chose its
own headings); not used in the findings.

| P1 | P2 | P3 |
|---|---|---|
| curiosity 4; clarity 2; caring 3; help satisfying 3 | fairness 3; clarity 3; solve 4; cared 3 | cared 4; town alive 3; clarity 3; helping 4 (Dot) / 2 (Opal) |

Read against behaviour: P1's low clarity tracks his 7 mistypes, his missed true
route and the undecoded note. P3's split helping score (Dot 4, Opal 2) tracks
F2. P2's solve score tracks four slow-time mornings. The positivity bias the
experience-constructs page warns of is visible: all three say they would keep
playing, with conditions, though all three stopped.

Checkable item (story so far vs state): all three summaries of who Opal, Dot and
Ray are match the remarks they actually received (checked against `mem.notes` in
each save, which hold 32, 33 and 33 notes). P3's report omits two lines he cut off himself (he says so); his
planner holds them.

## 6. Contamination weights

| Finding | Weight after the README caveat |
|---|---|
| Time of first sighting, Opal and Dot | low (timings named) |
| P3 route A on M1 | low ("helped beside her" named) |
| P2 decoding "something missed" on M3 | low (switch "breaks the chain" named) |
| P2 M1 at the Comet's gate | low ("stopped by hand at the gate" named) |
| P1, P2 missing Opal on M1 despite reading 7:05 | raised |
| P1, P2 spending Dot's ball on M1 despite "her own ball" | raised |
| P1 never finding route A | raised (also caused by B1) |
| F1–F6, the bugs, the clue wording | unaffected |

## 7. Expert × finding matrix

| | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 | F12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Wells | + | | | + | | + | | + | | | |
| Blackwood | | | | | | | | | | | |
| Editor | | − | | | | + | + | | | | + |
| Marcus | + | + | | | | | | | | | |
| Dudeney | + | | + | | | | + | | | + | |

(+ agrees, − reads the same evidence the other way.) Blackwood's notes are about
land, light and sound, which the text build cannot show; none corroborate or
contradict play.

## 8. Instrument mapping

| What this session observed | Instrument it belongs to | Status / what to change next time |
|---|---|---|
| route reachability (A/B/C, the bus) | the solver (`test-route.js`) and walker-style route enumeration | add combinations: C then A; B left open past 8:00; a choice straddling 7:10; booth 3 by record; each table fix alone |
| where players stopped, by morning | [[outputs/instrument-candidates/ic004-quit-hazard-analysis]] | log quit per morning and per unit, coded at the turn, not after |
| who saw what, when | the house's per-turn log | add would-continue and a one-line reason per command; record when the player first states the seeing rule |
| what the players were primed with | the house protocol (what a persona may know) | split the README; give players only the For-players block; record what each received |
| help per rung | hint-ladder telemetry (new) | log which rung fired and the next three actions after it |
| empty-place waits | the house's skip and stall fields | count waits with no event per place |
| caring about Opal and Dot | the house's character appetite plus the experience-constructs rule (behaviour-anchored only) | anchor on behaviour: returns to a keeper after their help; asks after the help; never a scale |
| 9:20 note decoding | the counterfactual-question debrief (experience-constructs) | ask at debrief: what would have made the day slow? check against state |

**Gate for the next session.** The same three panel labels, rotated wording,
README split, B1–B10 and B7 fixed, and the hint texts in. Compare the version
pair (v3 build vs v4 build) on: share of players reaching route A unprimed;
first-morning Opal sightings; mornings to first slow time; empty-place waits;
morning of stop. Two showings each before reading any delta.
