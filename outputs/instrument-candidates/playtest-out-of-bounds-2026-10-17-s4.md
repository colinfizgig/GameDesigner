---
title: Playtest working sheet — Out of Bounds, S2 morning, 2026-10-17 (fourth session)
type: instrument-candidate
status: draft
project: out-of-bounds
grounding: ["[[instruments/the-house]]", "[[instruments/experience-constructs]]", "[[concepts/playtesting]]", "[[concepts/quit-points-and-drop-off]]", "[[concepts/llm-playtesters]]"]
instrument_page: "[[instruments/the-house]]"
addresses: "The analysis behind projects/out-of-bounds/playtests/2026-10-17-s4-findings.md and -s4-revision-brief.md: per-player, per-morning coding of the fourth session (S2 morning v9 build, phase one), first meetings, referrals, shortcuts, the thaw ladder, quit coding, the cold check, self-report kept apart, the four-session comparison, the Author's nine build suspicions tested against code and logs, the readiness reasoning, and the instrument mapping"
created: 2026-10-17
updated: 2026-10-17
provenance: machine-written by playtest-analyst@v1 (instrument side, separate agent), 2026-10-17, fourth session. Instrument side only; never loaded into an author skin or the pen.
---

# Working sheet: the morning, 2026-10-17 (fourth session)

> [!warning] Instrument side
> Panel labels, self-report ratings, quit codes and construct mapping stay
> here. The author side gets only the findings and the brief, written as
> observations and wants.

## 0. Sources and how they were read

| Id | Kind | Panel label (as the harness set it) | Build | Read |
|---|---|---|---|---|
| P1 | simulated player, cold | "casual explorer" | `morning-play-v9/morning.js` @ S2 morning v9, phase one (byte-identical to `morning-cli/morning.js`) | `players/p1.json.log` (547 KB, 265 commands), `p1.json`; then `s2-morning-v9-panel/player-1-explorer.md` |
| P2 | simulated player, cold | "puzzle veteran" | the same | `p2.json.log` (719 KB, 311), `p2.json`; then `player-2-puzzler.md` |
| P3 | simulated player, cold | "story and character fan" | the same | `p3.json.log` (771 KB, 338), `p3.json`; then `player-3-story.md` |

**Method.**

- Each log was split on its `$ ` prompts by a throwaway script in the session
  scratchpad (not kept in the vault). Each block was tagged with:
  - the morning, counted by `new`/`wake`;
  - the clock after the action;
  - the place;
  - the event lines with the room header and menu stripped (planner dumps cut
    to the "people you can see" line and the last "mornings tried" line).
- The menus were kept for an offer count: how many commands, on which
  mornings, listed each action code.
- Behaviour was coded from the condensed logs and each save's `mem` before any
  report was read. The `mem` fields used were thaw, notes, keys, found,
  noticed, glinted, arc and dog.
- `morning.js` was read afterwards, to test the Author's nine suspicions and to
  sort design from build. Functions read: `events`, `hostOpal`, `hostDot`,
  `thaw`, `ringAt10`, `sittings`, `fill1`, `dotGuard`, `opalMovesPegs`,
  `endMorning`, `askActions`, the office and diner action builders, the walk
  builder and the still-sounds list. `test-route.js` was read for what its 66
  checks cover.
- **Scripted checks:**
  - the same answer to the same ask within one morning;
  - referral asks;
  - spent replies;
  - refused codes;
  - the longest stand run;
  - stands at Opal's board, 7:00 to 7:09;
  - stands and sits at empty places;
  - sits whose output named what they passed;
  - notices by route.

**Cold check.**

- The run folder (`morning-play-v9/`) held the README, `morning.js` and
  `players/` only. The cold protocol asked for in the second and third
  sheets is met.
- All three reports state README-only.
- **29 refused codes** (P1 13, P2 7, P3 9):
  - **11 tries to pass time at Opal's board:** P1 8 (`wait` and `watch` after
    plugging, mornings 2 and 6; `sit-beside` and `watch` at 7:05 with the
    clock set back, morning 5); P2 1 (morning 7, after her cords); P3 2
    (`wait-until 7:10`, mornings 2 and 4);
  - 4 after the end;
  - 13 codes listed at another moment (`pegs-reach` 7:10, `shim-coaster` after
    the napkin, `sit-beside`/`watch`/`ring` after 7:10, `pegs-even` at 7:05,
    `shim-matchbook` before a look, an ask during the sitting's thick,
    `mind` ×2 after the sitting cleared, `give-slip` without a slip,
    `booth3` before a look, `wait-until` missing at the post office);
  - 1 guess (`echo-ore`, from the tag's name).
- None shows knowledge from outside play.

**Panel check (informal; no written priority profiles were fixed in advance,
so this is not a house run).**

- **P1** wandered widely on morning 1 (seven places by 7:35) and took the
  tower's dare. He tried a different office method on each of five mornings,
  then deferred. He asked least: 27 asks.
- **P2** ran single-variable tests:
  - the switch, deduced from the register, cable and lamp legend (morning 2);
  - the honest solve (3);
  - three table fixes on three mornings;
  - the hand-rung room (6);
  - her cords before she sat (7).
  He died three times, two of them on purpose.
- **P3** asked most (80 over 8 mornings). He used her key on every morning
  after the first and spent search mornings on Walt and on Opal's thread.
  He never stole.

Behaviour matches the labels. There were no per-turn would-continue,
felt-intensity or skim fields, one showing per player, and no noise floor.

## 1. Action counts

| | P1 | P2 | P3 |
|---|---|---|---|
| Mornings | 6 | 7 (M7 stopped at 9:20) | 8 |
| Commands (all) | 265 | 311 | 338 |
| `do` actions | 228 | 268 | 321 |
| `look` | 22 | 27 | 7 |
| Planner views | 9 | 9 | 2 |
| Stand | 22 (10%) | 32 (12%) | 34 (11%) |
| Stands at Opal's board, 7:00–7:09 | 5 | 7 | 14 |
| Sit: for what comes | 41 | 42 | 21 |
| Sit: to the quarter | 0 | 0 | 8 |
| Sit: until an hour held | 12 | 12 | 21 |
| Sits whose output named what they passed | 10 | 8 | 11 |
| Ask actions | 27 | 37 | 80 |
| of which referral asks | 7 | 9 | 12 |
| Same answer to the same ask, within a morning (extra repeats) | 0 | 1 | 13 (11 excluding spent replies) |
| Echo actions | 4 | 2 | 3 |
| Refused codes | 13 | 7 | 9 |
| Stands and sits at empty places (Sunup, PO, Comet, Second St) | 19 | 14 | 18 |
| Longest single-stand run | 3 | 4 (M7 7:07–7:10) | 5 (M6, M8 7:06–7:10) |

**Offered and taken** (commands whose menu listed the code; taken):

| Code | P1 | P2 | P3 |
|---|---|---|---|
| `buy-ticket` | 42 / 0 | 62 / 0 | 66 / 0 |
| `take-till` | 12 / 0 | 13 / 1 | 17 / 0 |
| `take-pie` / `pay-pie` | 99 / 1 / 1 | 143 / 1 / 1 | 151 / 0 / 1 |
| `bed` | 10 / 0 | 13 / 0 | 13 / 0 |
| `clock-back` | 10 / 1 | 15 / 0 | 20 / 0 |
| `ring` (by hand) | 11 / 0 | 15 / 1 | 20 / 0 |
| `shake` | 101 / 0 | 143 / 1 | 151 / 0 |
| `unplug-juke` | 52 / 0 | 70 / 0 | 62 / 0 |
| `cords-herway` (Opal's key) | 0 | 8 / 1 | 10 / 6 |
| `set-herway` (Dot's key) | 0 | 12 / 3 | 13 / 4 |
| `work` | 8 / 2 | 10 / 4 | 8 / 5 |
| `cup` | 5 / 0 | 5 / 4 | 9 / 5 |
| `board` | 8 / 1 | 11 / 1 | 9 / 0 |

## 2. Per-morning coding

**Legend.**

- **Met:** how Opal was first seen that morning or met as host.
  - s: by standing;
  - h: hosted (lingering before 7:05).
- **Office:**
  - A: beside her, the odd six;
  - A*: begun after 7:07 and granted (B54);
  - Ak: her key, cords laid before she sits;
  - B: even blade;
  - C: pegs before she sat;
  - ck: office clock back;
  - pg: her pegs beside her;
  - p1: one room, then hers;
  - 12: nothing; all twelve.
- **Late:** the plug straddled 7:08.
- **Fixes:**
  - mb: matchbook; co: coaster; nap: napkin;
  - mv: off the joist;
  - b3: booth 3, with its time;
  - cd: coin door;
  - P: the player won the free game.
- **Sit:** size of the first sitting.
  - W: worked;
  - Wf: worked with her flap, by her key;
  - –: not worked.
- **Bus:**
  - S: signed via minding;
  - Sa: she signed alone (flap);
  - U: unsigned;
  - F: a stop flagged (C Comet, P post office, S Sunup).
- **Ball:**
  - D: Dot rang it;
  - D-: rang while the player was away;
  - none.
- **Cup:**
  - ✓: true line;
  - o: offered and passed;
  - x: away.
- **9:20:**
  - H: the phase-one hitch;
  - N: nothing slowed, who woke the court;
  - –: none.
- **Q:** the closing question: floor, cup, 12.

### P1

| M | Met | Office | Fixes | Sit | Bus | Ball | Cup | 9:20 | Q | End and notes |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | s 7:08 | 12 | mb; P (7:23) | — | — | — | — | — | — | the tower: 1 pry, ledge, 7:35. Dot met at the table's window |
| 2 | h 7:05 (rung 0) | C + plug-odd, late | co; b3 7:46 | 6, – (sat through her ask) | U | none | — | — | floor | false box credit. Opal in colour |
| 3 | h | p1 → 12 | pie taken (seen); cd; mb; b3 7:40; P again 9:02 | 12, W (flood) | U | — | — | — | — | the mast, 9:03. Opal heard; Dot in colour |
| 4 | h | B (open 7:01, closed 7:15) | mv | 6, W | S; F-S (unneeded) | D- (8:27, at Sunup) | o (sat 9:06–9:20) | – | cup (read as Opal) | Dot heard; towel seen |
| 5 | h | ck 5 | pie paid | 12 (7:55) | U | none | — | — | 12 | B55: twelve early stools, false hand-rung note; boarded without a ticket |
| 6 | h | pg | — | not at the diner | F-P (pouch) | — | — | — | 12 (again) | waking line word for word; dance echo again; stop |

### P2

| M | Met | Office | Fixes | Sit | Bus | Ball | Cup | 9:20 | Q | End and notes |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | s 7:07 | 12 (blade 7:12, too late) | P (7:22) | not there | F-S (flag from 7:30) | — | — | — | — | dance card at 7:03 before sighting (shut); the tower: 2 pries, ledge, 8:33 |
| 2 | h 7:02 (rung 0) | B + plug-odd, late | nap → mv | 6, W | S | D | ✓ | N | — | true line; pouch at window; Opal colour; Dot colour, heard |
| 3 | h | A (7:05–7:07) | slip; set-herway; mb | 6, Wf | Sa | D | ✓ | H | — | old card echo; carton at Comet 9:29 (B57). Opal heard and shadow; Dot shadow |
| 4 | h | 12 (wait 7:05→7:10) | cd; pie taken (seen) | — | — | — | — | — | — | the shake, 7:12 |
| 5 | h | A | slip; set-herway; b3 7:40 (table tilted) | 6, Wf | Sa (while at Sunup) | D | ✓ | H | — | Sunup 8:03–8:26 for Walt. Reflection (both) |
| 6 | h ("love") | C + ring 2 | till (unseen) | 7, – | U | none | — (Dot alone, two-round line) | — | — | early stool 7:42; families; sittings 7 and 5; boarded without a ticket; the mast 9:21 |
| 7 | h | Ak | slip; set-herway; mv; pie paid | 6, Wf | Sa; F-S (unneeded) | D | ✓ | H | — | stop at 9:20 |

### P3

| M | Met | Office | Fixes | Sit | Bus | Ball | Cup | 9:20 | Q | End and notes |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | s 7:05 (at her sit-down) | A* (7:07–7:09) | pie paid; b3 7:30 (dark); mb; P (7:33); b3 8:19 | not there | F-C (carton); U | — | — | — | floor | Dot hosted by sitting 7:25; her two-round line ×5; old card and dance echoes; false box credit. Opal colour and heard |
| 2 | h | Ak (left 7:08) | mb; mv 7:42 | 6, W (from 8:10) | S | D | ✓ | H | — | pouch at window. Opal shadow earned out of sight; Dot colour, heard |
| 3 | h (stand 7:02) | Ak (left 7:08) | mb; mv | 6, W | S | D- (at Sunup) | x (wait-until 9:00 at Sunup) | – | cup | waited for Walt. Deferred shadow shown "for the first time". Reflection earned out of sight |
| 4 | none (1 min) | Ak | slip; set-herway; mb; mv | 6, Wf | Sa | D | ✓ | H | — | carton at Comet; truth once; old card spent. Dot shadow |
| 5 | — | — | — | — | — | — | — | — | — | the mast, 7:02 |
| 6 | h ("love") | Ak | slip; set-herway (no shim) | 6, – (in the office to 8:10, by choice) | U | none | Dot alone | — | floor (again) | stayed with Opal past 8:00; verdict: nobody truly helped; false box credit |
| 7 | h | Ak (left 7:09) | set-herway (no slip); mb; mv | 6, Wf | Sa | D | ✓ | H | — | pouch at window. Dot reflection |
| 8 | h | Ak | slip; set-herway; mb; mv; b3 7:45 | 6, Wf | Sa | D | ✓ | H | — | stop |

### Totals

- **Office mornings:**
  - A by plug: 3 (P2 2, P3 1*);
  - Ak: 7 (P2 1, P3 6);
  - B: 2;
  - C: 2;
  - ck: 1; pg: 1; p1: 1;
  - all twelve with no help: 3;
  - deaths before 7:05: 1.
- **First route A:** P2 M3; P3 M1* (M2 by her key); P1 never.
- **First floor work on a six:** P1 M4, P2 M2, P3 M2. Passed on a six while in
  the diner: 1 (P1 M2).
- **Ball mornings:** 10 (P1 1, P2 4, P3 5).
  - True line: 8 (P2 4, P3 4).
  - Misses: P1 M4 (o), P3 M3 (x).
- **The hitch:** 7 (P2 3, P3 4). Broken-chain line: 1 (P2 M2).
- **Flags:** Comet 1, PO 1, Sunup 3 (2 unneeded).
- **The town's box (phase one):** 6 mornings, 5 credited as by hand.
- **Days ended early:** 6 (ledge 2, mast 3, shake 1).
- **Waking line word for word:** 1 (P1 M6).

## 3. Mementos and echoes

| Memento | P1 | P2 | P3 |
|---|---|---|---|
| The pinball ticket | standing, 7:16 M1; echo 7:20 | standing, 7:15 M1; echo 7:16 | standing, 7:16 M1; echo 7:19 |
| The ore tag | standing, 7:26 M1 | standing, 7:28 M1 | standing, 7:37 M1 |
| The dance card | the stray, 7:10 M1; echo 7:12 (again M6) | standing 7:03 M1, before sighting (card only); the stray 7:11; **echo never played** | the stray, 7:10 M1; echo 8:31 |
| The old card (thirteenth) | never freed (no route A) | standing, 7:10 M3; echo 7:13 | standing, 7:14 M1; echo 8:27 |

- **Notice routes:** standing 9; the stray 3; the glint while sitting 0
  (`glinted` empty in all three saves).
- **Echoes played:** 10 of 12. P1 lacked the old card; P2 lacked the dance
  echo.
- **Played before a first sighting:** none (the rule held for P2's card).

## 4. The thaw ladder (from the saves' planner notes)

| | Rung 1 | Rung 2 | Rung 3 | Rung 4 |
|---|---|---|---|---|
| **Opal, P1** | M2 | M3 | — | — |
| **Opal, P2** | M2 | M3 | M3 | M5 |
| **Opal, P3** | M1 | M1 | M2 (out of sight) | M3 (out of sight) |
| **Dot, P1** | M3 | M4 | — | — |
| **Dot, P2** | M2 | M2 | M3 | M5 |
| **Dot, P3** | M2 | M2 | M4 | M7 |

- **Deferred showings:** P3 M3 and M4, the shadow and the reflection shown
  "since you last saw her" after the entrance line had shown them (B60). P1 had
  one too: on M3 the work rung (heard) was given at 7:10 after he had left
  for the diner at 7:06, and shown when he walked back in at 9:03 (log line
  4389).
- **Final saves:**
  - P1: Opal 2, Dot 2, no keys, `officeBroken` 4.
  - P2: 4 and 4, both keys.
  - P3: 4 and 4, both keys.
- **Rung 4 truths:**
  - Opal: P2 M5 and M7; P3 M4, M6 and M8. None repeated within a morning.
  - Dot: P2 M6 and M7; P3 M8.
- Dot's rung-4 truth is the substance of her right word (see §8 note).

## 5. First meetings, referrals, regard

| | P1 | P2 | P3 |
|---|---|---|---|
| Opal first seen | s 7:08 M1 (after register, cards, leaflet, brochure from 7:04) | s 7:07 M1 (arrived 7:06) | s 7:05 M1 (register, cards, leaflet 7:02–7:04; the stand ran 7:04→7:05 across her sit-down) |
| Opal first hosted | M2 | M2 | M2 |
| Dot first met | host via `bob` 7:16 M1 (planner: "when I sat down") | host via `bob` 7:19 M1 (same note) | host via sitting 7:25 M1 |
| Referral asks / followed to a voice on M1 | 7 / Sunup, PO | 9 / Sunup (flag), PO | 12 / Sunup, PO |
| Witnessed thefts | pie M3 → short answers, a cup without a word | pie M4 (died 2 min later) | — |
| Unwitnessed | — | till M6 → nothing | — |
| Opal cooled | never | never | never |

**Design versus build on meeting.** The host rule: lingering before 7:05,
where reading is not lingering. It excluded every first-morning player,
because all read on arrival. Standing found her at 7:05 to 7:08 instead, as in
the last three sessions. Dot's "or goes to the pinball table" is design. The
planner's "when I sat down" is build (B61).

## 6. Quit coding (the house's codes)

| Player | Stopped at | Code | Could continue | Leading signs |
|---|---|---|---|---|
| P1 | after M6 (9:30) | **confused**: he cannot tell what counts as her choice. Secondary: **nothing new** at the places he can reach | yes | five office methods in five mornings, then deference; the word-for-word waking line; 19 stands and sits at empty places; no closing question ever about the office |
| P2 | M7, 9:20 (cup), by choice | **finished** (M3). Secondary: **stalled** on the loose thread, unsure whether it can close in the slice | yes | two mornings at Sunup waiting for a voice; an unneeded flag to test the slack |
| P3 | after M8 (9:30) | **finished** (M2). Secondary: **nothing new** within reach, with a strong pull to keepers out of reach (not "nothing to care about": the opposite) | yes | search mornings (M3 Walt, M6 Opal past 8:00) costing Dot mornings; old-card asks all spent; 4–5 stands at her board on key mornings |

**Survival** (share still playing at the start of each morning):

| Session | M1–M4 | M5 | M6 | M7 | M8 | after |
|---|---|---|---|---|---|---|
| 2026-10-16 | 3/3 | 3/3 | 2/3 | 1/3 | 1/3 | 0/3 |
| second | 3/3 | 3/3 | 2/3 | 2/3 | 0/3 | — |
| third | 3/3 | 2/3 | 1/3 | 1/3 | 0/3 | — |
| **fourth** | 3/3 | 3/3 | 3/3 | 2/3 | 1/3 | 0/3 |

- **Hazard:** 1/3 after M6 (P1); 1/2 after M7 (P2); 1/1 after M8.
- **Morning of first true line:** P2 M2, P3 M2, P1 none.
  - Content-spent stops came 5 (P2) and 6 (P3) mornings after it: the longest
    yet.
  - P1's stop is the only one before the content was spent.
- **New quit family this session: the slice's edge.** Two of three stops cite
  people or threads beyond 9:30. Code it apart from "nothing new" next time
  (§10).
- No noise floor: this is a shape, not a curve.

**Structural stops:** none.

## 7. Self-report (unvalidated, kept apart)

Ratings the players gave (1 to 5). The headings are their own. They are not
comparable across players and are not used in the findings.

| P1 | P2 | P3 |
|---|---|---|
| curiosity 4 (fading after M4); clarity 3; caring 4 (Dot more); help satisfying 4 (Dot M4), 2 (Opal) | fairness 4; clarity 3; solve 5 (bells, pinball), 3 (the ending); caring 4 | cared 4; alive 3; clarity 3; helping 4 |

**Read against behaviour.**

- **P1.** The 2 for Opal matches F1, his unfound office help. Clarity at 3 sits
  with five office methods in five mornings.
- **P2.** The 3 for the ending matches his reading of the hitch as an unsolved
  puzzle. His fairness complaint, about the deadline text and the napkin,
  matches B54 and B59.
- **P3.** Alive at 3 matches his complaint that only two people can be
  reached and that lines repeat (B63: 13 repeats).
- **Would continue:**
  - P1: one more morning, with a hint;
  - P2: a few, if the thread can close;
  - P3: yes, for the people beyond, but not for the morning.

**Checkable items** (story so far against state).

- **P1:**
  - "Opal sits down twice" (M5) is **contradicted**: one host entrance at
    7:05, one sit-down at 7:10.
  - "booth 3 too late at 7:46" (M2) is **contradicted**: the slow record came
    at 8:05.
  - The rest of his account matches his notes.
- **P2:**
  - The sittings of 7 and 5 with Dot's thanks matches the log.
  - The 55-minute flag jump matches it.
  - The till's silence matches it.
- **P3:**
  - "the set-places action never appeared" (M7) is **contradicted**: he set
    them at 7:11.
  - "swallowed replies" is **contradicted**: every answer printed.
  - "the dance-card ask was offered before I'd seen any card" (M1) is
    **contradicted**: the stray showed it at 7:10 and he asked at 7:12.
  - "planner dates stages a morning early" matches the notes, but the rungs
    were earned on those mornings, out of his sight.

## 8. The Author's suspicions, tested against code and logs

| Suspicion | Logs | Code | Verdict |
|---|---|---|---|
| Office clock: breakfast line ×12, false hand-rung credit | P1 M5: `wait-until 8:15` from 7:21 prints twelve early-stool lines at 7:50, the hand-rung note, then 12 at 7:55 | `ringAt10()` calls `wake(r, 10)` (true time); the early-stool check in `events()` uses `x < 50 + N()`, so every room arriving at 50 counts as early when N = 5 | **confirmed** (B55). The double sit-down P1 reports is **refuted**: `hostOpal()` at 7:05, the sit at 10 + N |
| Summary credits a box flagged by hand that the town delivered | P1 M2, M5, M6; P3 M1, M6 | at 8:25, `townBox` sets `D.freight.box = "the town"`; `endMorning()` prints `Object.keys(D.freight)` without filtering by source | **confirmed** (B56) |
| The jukebox heard across town | P1 M2 at the Comet; P1, P2, P3 stands at the PO, Sunup and the Comet | the still-sounds list (line 819) adds the jukebox anywhere from 7:40. Walks run `pass(e[2])` before `arrive(to)`, so events crossed on a walk use the origin's `here` (the 8:30 record line at the Comet, the 8:40 fill at the PO) | **confirmed** (B58) |
| A napkin described after the table moved | P2 M2 (napkin, then `move-table`); P3 every shim-and-move morning | the room line (494) is keyed to `D.shim` only; shim actions are offered only while `!D.shim` | **confirmed** (B59) |
| Dot's "somebody's been kind" line on the wrong morning | P3 M1 ×5 (7:25–9:15, rung 0, before any help); P2 M2 7:25 (switch); P2 M6 9:20 (pegs plus hand ring, sittings 7/5, no help) | `dotGuard()` returns it whenever `D.rang10.length < 12`; the manifest row V01-dot-guard-six triggers on "a two-round morning". The rung-0 self-answer has no `said` check | **confirmed: the design row's trigger, plus a build repeat** (B63) |
| A timed event swallows an answer | P3 M1 7:10 (bells, then the box answer); P3 M2 8:27 (ball, then the spent line: he asked at 7:09) | `pass(0.5)` runs events before `say()` of the answer; the answer always prints | **refuted**; legibility only |
| Planner dates rungs a morning early | P3 M2, M3: notes say shadow M2, reflection M3; shown M3, M4 | `thaw()` at the 7:10 handler runs whether or not the player is present; away, it stores `pendingShow`, printed in the next morning's description after `hostOpal`/sit lines already used `lookOf()` | **refuted as dating; confirmed as a showing fault** (B60) |
| The "set her way" first-sitting text fires wrongly | P3 M7: `set-herway` 7:11, then `work` with the flap text | `set-herway` gated on `M.keys.dot`, not the slip; the flap text needs `D.herWay` | **refuted** |
| Summary before the last action's result | P2 M3: `leave-carton` at 9:29 | the action calls `pass(1)` before setting `cartonLeft` and `say()`; `pass()` calls `endMorning()` at END | **confirmed** (B57) |

**Also found in code.**

- **B54.** `plug-odd`, `plug-pegs` and `plug-some` are listed while
  `t < 8.05 + N()`, and each runs `pass(2)` first. That crosses 7:07 and 7:08
  inside the action, which prints both lines and sets `besidePlug = "none"`.
  Then the action overwrites `besidePlug` and, on a fresh board, calls
  `opalMovesPegs()` (route A).
  - On a changed board the text says the odd six were plugged, while
    `ringAt10()` plugs `pegs-at-7 ∪ besideSet`: all twelve on P2 M2.
  - The solver checks only an idle stool to 7:08.5 (`test-route.js` morning
    13).
- **B64.** The `cordsHerWayOK` branch sets `D.beside = true`, so `wait` is not
  built until 7:10.
- **B65.** `D.nudge = "pie"` is set at wake for `officeBroken >= 2`, and only
  appends to the 7:20 radio in room, office or diner. P1 M5 (walking at 7:20)
  and M6 (at the PO) never heard it.
- **The office question.** "Who woke the court?" lives only in
  `finishDot(true)` on a non-route-A morning. `endMorning()` picks its question
  from Dot's pad alone.
- **Dot's right word.** Her rung-4 truth (`TRUTH.dot`) states the fact v9
  names as her right word. Since the right word only helps below rung 4, this
  has no effect in play. It is a note for the critic, not a finding.

## 9. Session-to-session comparison (for the instrument)

| Metric | 2026-10-16 (v3, primed) | second (v5) | third (v7) | **fourth (v9)** | Direction (third → fourth) |
|---|---|---|---|---|---|
| First-morning Opal sightings | 1/3 | 3/3 | 3/3 | 3/3 | held |
| Players reaching route A | 2/3 | 3/3 | 3/3 | 2/3 (one by fault) | **down** |
| Ball mornings ending in TL | — | 1/5 | 5/5 | 8/10 | held (two misses with outside causes) |
| Dot's true line | 3/3 | 1/3 | 3/3 | 2/3 | down (P1 never reached the cup) |
| Mornings to first TL | — | P2 M6 | M4, M6, M2 | —, M2, M2 | **up** (sooner) |
| Mornings to first floor work on a six | — | M5, M4, never | M4, M6, M2 | M4, M2, M2 | up |
| Floor work passed on a six | — | 4 | 6 | 1 | **down** |
| Closing question aimed at the wrong cause | — | — | 7/7 | 0/7 | **down** |
| Stands as share of actions | 29%, 27%, 38% | 46%, 50%, 40% | 13%, 22%, 13% | 10%, 12%, 11% | down |
| Longest stand run | — | 15, 25, 19 | 3, 6, 3 | 3, 4, 5 | flat (now at her board) |
| Help mornings lost to a sit | — | 3 | 1 + ½ | 2 (+1 informed) | flat |
| First-morning sitters plugging in time | — | 0/2 | 0/2 | 0/3 | flat |
| Same answer twice in a morning | — | — | truth ×3 (3/3) | 0, 1, 13 (none the truth) | moved down a layer |
| Asks per morning | 3.0, 2.3, 5.4 | 7.3, 5.0, 11.0 | 11.2, 7.4, 22.3 | 4.5, 5.3, 10.0 | down |
| Keys used | — | — | 1 | 14 | **up** |
| Rang a room by hand | 3/3 | 0/3 | 0/3 | 1/3 | up |
| Rode out | 2/3 | 0/3 | 2/3 | 0/3 | down (tickets) |
| Days ended early | — | — | 3 | 6 | up (tower) |
| Stops at the slice's edge | 0 | 0 | 0 (2 named the pull) | 2 (3 named the pull) | **up** |
| Morning of stop | 6, 8, 5 | 7, 7, 5 | 5, 7, 4 | 6, 7, 8 | later |

**Confounded.** The panel, the build and the design are all new. The house
page asks for two showings per version before any of these is a delta. The
large moves are directions, not effects:
- the closing question's aim, 7/7 to 0/7;
- floor work passed, 6 to 1;
- keys used, 1 to 14.

The route A drop rests on one player. It is credible as a mechanism, because
the logs show the path he took. It is not credible as a rate.

## 10. Readiness reasoning (instrument side)

- **The morning's hinge set.**
  - Each hinge now holds for at least 2 of 3: route A, the first sitting,
    minding, the ball, the second sitting, the cup.
  - The four earlier-met items held across four sessions.
  - That is the best evidence a three-player simulated panel can give that the
    structure is stable: no hinge has regressed below 2/3 in two consecutive
    sessions since v5.
- **The residual morning costs.**
  - Each touches one or two players: the plain wait 2, the window 1, the
    office pointer 1.
  - Each has a mechanism visible in the logs, so they are fixable without
    another full read.
- **The pull past 9:30** is the dominant stop reason. A morning-only session
  cannot measure it further, so a fifth morning-only session would mostly
  re-measure the slice's edge.
- **The recommendation** is a patch (v10) plus the build list, with the
  morning then re-read as a regression check inside the first session that
  plays past 9:30.
- **The risk.** Items 2 and 3 are read only after B54, B64 and the office
  pointer are in. If the first combined session shows either still costing 2
  of 3, the morning returns.

## 11. Instrument mapping

| What this session observed | Instrument it belongs to | What to change next time |
|---|---|---|
| a plug straddling its deadline | the solver (`test-route.js`) | a must-fail check: a plug begun at 7:07 (and 7:06:30) gives route A; a must-succeed: the take-back line never prints inside the player's own plug |
| a plain wait begun with a help listed | the house's stall fields plus the **offer log** | log, for each sit, the help actions listed at its start and whether any closed inside it; a solver check: no sit begun with a help listed passes that help's window silently |
| the office's pointer on a broken morning | hint-ladder telemetry | log each closing question with which units broke; flag mornings where the office broke and the question named only the diner |
| nudges fired versus perceived | the dog's telemetry (`dog.signals`) | log each nudge as fired, delivered (printed) and followed (the player's next place); the dog's rate cannot be read without this |
| the hitch, then search mornings | a **thread-search code** in the house log | code mornings spent at a place or keeper beyond the current region's helps after the hitch, and the helps lost on them |
| stops at the slice's edge | [[outputs/instrument-candidates/ic004-quit-hazard-analysis]] | a quit family of its own ("beyond the slice"), apart from "nothing new"; in a combined morning-and-forenoon session, record the morning of first crossing 9:30 with a reason to |
| repeats below the top rung | the line-repeat counter | per keeper per morning, count identical lines to the same ask, including referrals and memento lines; a build smoke test of zero |
| host-first meetings | the house's per-turn log | log first meeting by kind (host, standing, sitting) per keeper; read whether readers on arrival are ever hosted |
| key use and leaving before the ring | the offer log | log `cords-herway` mornings with the player's place at 7:10 and whether the slip was given |
| false credits | the build's smoke tests | the end summary is checked against `D.freight` sources and against the last action's result |
| caring about the unseen people | the experience-constructs rule (behaviour-anchored only) | anchor on referral asks followed, waits at a voice's place (P2, P3 at Sunup), and thread searches; not on self-report |
| the cold protocol | the house protocol | met; keep the clean folder; strip internal names from echo codes (P1 guessed one) |

**Gate for the next session** (the first to play past 9:30).

- **Setup.**
  - The build list (B54–B68) in.
  - Three fresh players, cold, from a clean folder.
  - Two showings each if time allows.
  - Fix a noise floor by replaying the v9 morning once alongside.
- **The morning as a regression check:**
  - first-morning sitters plugging in time (0/3 now);
  - helps lost to a plain wait (2 now);
  - players reaching route A by their fourth office morning (2/3 now);
  - closing questions naming the office on broken office mornings;
  - the first sitting (1 pass now);
  - ball mornings to TL (8/10 now);
  - first-morning Opal sightings;
  - same lines within a morning;
  - false credits (0 expected).
- **The handoff:**
  - the morning of first crossing 9:30 with a reason;
  - whether the hitch's thread is followed into the forenoon;
  - the stop reason against the morning of first TL;
  - whether "beyond the slice" stops move to "beyond the forenoon" or turn
    into play.
