---
title: "ic012: the rethink S1 paper gate (Out of Bounds), pre-registered"
type: instrument-candidate
status: proposed
domains: [playtesting, evaluation, llm-authorship]
operationalises: ["[[concepts/fresh-testers]]", "[[concepts/llm-playtesters]]", "[[concepts/quit-points-and-drop-off]]", "[[concepts/rule-ladders]]", "[[concepts/time-loops]]", "[[concepts/independence-of-judges]]", "[[frameworks/rite-method]]"]
created: 2026-10-28
updated: 2026-10-28
---

# ic012: the rethink S1 paper gate, pre-registered

provenance: machine-written by playtest-analyst@v1 (instrument side, separate seat), 2026-10-28. Written before
either build exists and before any player has played. Blind to which stance produced which run: the runs are called
run A and run B only, and this page must stay that way until step 3 is read.

**Instrument side. Never loaded into an author seat.** This page fixes how step 2 of the rethink
(game:out-of-bounds/rethink/plan) reads each run's paper gate, and the common terms on which step 3 later compares
them. Once a result is in, the rule is not changed for that result. A gap found afterwards is clarified on this page,
dated, and flagged as a possible bias, as in ic010.

## 1. What is being tested

Two S1 rough design docs (run A, run B), each built into a small text game by an author seat. Each doc carries its
own play check: a statement, fixed before play, of what a cold player should do and understand in the first unit,
the first ten minutes, and on days 1 to 4. This gate plays each build with a fresh panel and reads it against **its
own** statement. Step 3 then sets the two side by side on the common measures in section 6.

The plan's held questions this gate answers: how the idea is put across (the first unit and the first ten minutes),
and the repeat over many days (every player plays to the end of at least a fourth day, Colin's ruling of 27 October).

**Day numbering.** Day 1 is the first day the player plays (in both docs, the game's second morning). The analyst
counts played days from the transcript, whatever number the build prints.

**Text-build time.** Both docs run ten town minutes to one minute of play. A text build costs time per command, so
every "within N minutes of play" in a play check is read in town time: one minute of play is ten town minutes.

### The design question, run A (from its own play check)

On the first morning, does a cold player see that a thing noted from yesterday comes true, find that an unseen person
is working the board, quiet it by any route by 7:40 and leave her to close it herself; then, by the end of the ten
minutes, say back both that the day is the same day again and that helping its people is what they are doing? Across
days 1 to 4, do they free the cook while leaving her plate to her, shorten the operator's morning to almost nothing on
day 2 and spend the time on something new, read on day 3 from people's breaks and talk (not from being told) whom
each person waits on and who holds what they lack, and on day 4 try the morning knot (the bus run while the operator
keeps the cook's line), or say plainly why it is next, saying unprompted that they are alive and the town's people
are not, and wanting a fifth day for a reason they can name? Without dying to scout, sitting through empty hours, or
guessing an order blind?

### The design question, run B (from its own play check)

On the first morning, does a cold player answer a ringing phone within two minutes of play because it rings, hold it
to the voice's end, get at least four of the six calls answered by any route, and leave the operator her own call to
the diner; and by the end of the ten minutes notice that what they did to the ruin stayed while what they did for a
ghost went back, and say back that the day has begun again and that helping is the way through? Across days 1 to 4,
do they close the round faster on day 2 and say why, see the operator's break, bring the bus to the stop on day 3
while leaving the cook her signature, carry what it brought onward, and on day 4 tie the second cup to the cot or the
mailbox, see that two people's breaks are each other's missing step, propose a meeting, and want a fifth day for a
lock they have seen and not yet opened? Without blind trial of orders, hours sat with no lead, or the people named
only after the end?

## 2. What each build must carry (for the Director to pass on in plain words)

These are conditions for the gate to read a build, not design advice. The Director may pass them to the builder in
plain words; nothing below names a measure.

- **Scope.** Each build carries its doc's first unit, second unit and enough of the rest for its own day-4 play check
  to be reachable by a player who has done days 1 to 3 well. If the build carries less, the unreached checks are
  scored as in section 4.6.
- **Same shell for both.** The same command shape as the nugget toy: `python game.py --save <file> <command>`, `new`
  once, `help`, a clock printed after every command, a `look` that costs no time. Each build writes a transcript of
  every command, its output and the in-game time.
- **The player intro.** One short file, the same length and kind for both runs: how to play, and the arrival only (the
  drive, the off-ramp, waking). It must not say that the day repeats, what the player is there to do, or that anyone
  needs anything. Those are what the gate observes.
- **No giveaways in play.** No message names who holds what someone lacks, or the order (the toy panel read the order
  off stall messages on day 1).
- **A clean folder.** The player's copy holds only the program and the intro. BUILD.md, check scripts and design
  files stay out of it.
- **BUILD.md** logs every deviation from the doc, and the builder's own scripted run through the end of day 4. The
  analyst reads it when scoring (section 4.6).

## 3. The panel

**Make-up: Part B's six-seat mix, kept for comparability with the nugget test.** Two seats per model, the three
plain leanings crossed with model so each model plays two different leanings and each leaning is played by two
models. Seat *k* has the same model and leaning in run A and in run B.

| Seat | Model | Leaning (the one line the player is given) |
|---|---|---|
| 1 | Opus | You like to explore strange places. |
| 2 | Opus | You like puzzles. |
| 3 | Sonnet | You like puzzles. |
| 4 | Sonnet | You like stories. |
| 5 | Haiku | You like stories. |
| 6 | Haiku | You like to explore strange places. |

- **Twelve fresh agents in all:** six per run. Each sees one run only, so neither conception is played second
  (step 3's rule). None has seen a pitch, a doc, the other build or any project file.
- **What each is given:** the clean build folder, the player protocol
  (scratchpad `gate/player-protocol.md`, identical for both runs), and its leaning line. Nothing else.
- **Blinding the scorer.** The launcher relabels each run's six transcripts P1 to P6 by a seeded shuffle (seed
  logged, separately per run) and holds the seat map. The analyst scores blind to model and leaning, and is told the
  map only after both runs are scored, for a breakdown that is reported but not used in the rule.

**Why keep it.** The rethink's question is whether these two conceptions answer what the nugget test left open. The
same mix makes step 2's counts read against Part B's, and step 3's against each other. Same-family error is the known
cost (section 8).

## 4. The protocol

### 4.1 Before the panel (stop rules S1 and S2)

- **S1, leak and parity check.** The analyst reads each build's intro and lists the folder. A build whose intro or
  folder gives away what section 2 forbids is fixed before any player sees it. The two intros are compared for length
  and for how much premise each gives; a clear imbalance is fixed first.
- **S2, the build reaches day 4.** BUILD.md must show the builder's scripted run reaching the end of day 4 with the
  run's day-4 play check open. Without it, that run's panel does not start.

### 4.2 The session (each player)

1. Read the protocol and the folder's intro only. Start with `new`, once.
2. Play at least to the end of the **fourth played day**.
3. **Checkpoint notes on day 1,** at the first command whose clock reads 7:50 or later (both first units are settled
   by then), and again at 8:45 or later (both docs' first ten minutes end by 8:40). The prompts are neutral: what has
   happened, what they think is going on, what (if anything) they think they are here to do, what next.
4. **Running notes** as they go, each with the game's clock, quoting the game's own words for what they saw.
5. **End-of-day notes** at the first command of each new morning, before anything else: what they tried, what they
   found out that they did not know that morning, what they will do tomorrow and why (and, if it concerns someone,
   what they know about that person that bears on how they will go about it), and from day 2 what they could do
   today that they could not on their first day.
6. **The other-day question,** after days 2, 3 and 4: would you play another day if it were up to you, with a reason
   either way. After days 2 and 3 the answer is recorded and they **play on regardless**. After day 4 it is a real
   choice: they may play a fifth day, then stop. Nobody plays past a fifth day.
7. **End questions** once the session ends (the protocol lists them; worded neutrally).

### 4.3 Early finish and early stopping (pre-registered)

- **Wants to stop before day 4:** says so, with the reason, in the other-day answer; keeps playing to the end of day
  4. The answer is coded as a voluntary stop at that day (section 5.3). This is the quit point an agent would
  otherwise never show, since agents lean toward going on.
- **Gets out (the game ends) before the end of day 4:** stops there. No restart and no second `new`; a fourth day is
  not played. Writes that day's notes, answers the other-day question as "would you want another day in this town if
  the game offered one, and why", then the end questions. The day reached is recorded. Days not reached score
  *not reached* (section 4.6). Both docs say the way out cannot come that soon, so an early out is itself evidence
  about the repeat (section 6.3).
- **Stuck, the game still running:** a structural stop is noted (time, place, what they tried) and the player plays
  on, by any means they choose. Coded as a stall, not a quit.
- **The game breaks** (an error that cannot be passed): the player records the exact command and output, stops, and
  answers the end questions. Coded as a build fault (stop rule S3).

### 4.4 Stop rules during the panel

- **S3, build fault.** If two players in one run hit the same blocking fault, that run's panel halts. The build is
  fixed and the fix logged in BUILD.md. The affected seats are replayed by fresh players of the same model and
  leaning; seats already finished stand only if the fix touches nothing they played (the analyst's call, logged),
  and otherwise the whole run's panel is replayed.
- **S4, reading files.** A player whose transcript shows it opened the program, BUILD.md or any design file, or uses
  a fact the game had not yet printed to it, is void and replaced by a fresh player of the same seat.
- **S5, length cap.** A session stops at 1,000 commands. The capped seat records the day reached. If two or more seats
  in a run are capped before the end of day 4, that run's repeat part reads **unclear: length**, reported with the
  commands per day; a day too long for a panel to get through is an observation on the repeat in itself.
- **S6, one retest.** An *unclear* check is retested once, with a fresh panel of six of the same make-up on the same
  build. If it is unclear again, it goes to Colin as unclear and is not retested a third time.
- **S7, fixes.** A fix made after a reading (step 2: only where the cause and the fix are both clear) is checked by a
  fresh full panel under this same page, unchanged.

### 4.5 What the analyst receives

Per player: the transcript (commands, output, in-game time), `notes.md`, the save file. Per build: BUILD.md and the
intro. Run A and run B are each scored in full, on its own sheet, before the step-3 table is made.

### 4.6 Build deviations

The analyst reads BUILD.md before scoring. A play-check item whose content the build cut or changed is scored **not
built**. A check with a not-built item counts as *unclear* for that run (never as passed), and is named in the report.
If a deviation explains an early out (section 4.3), the repeat part reads **unclear: build**, the build is fixed, and
the panel is replayed. A build addition that gives away an answer (section 2) voids the affected checks the same way.

## 5. What is observed, per player and per day

### 5.1 Behaviour (coded first, from the transcript)

Per player, per day:
- places visited, in order; commands used; in-game time at each checkpoint;
- the first unit: which route (each doc names three), when the goal was reached, and whether the person's own last
  step was left to them or taken (each doc names the taking: ringing from the board, plugging the diner's jack,
  answering the bridged call);
- people seen or met, and when; breaks witnessed (the person's off-habit moment, printed while the player was there);
- helps completed, by whom and when, and whether the last step was left;
- relics mended or begun; what carried over the next morning and whether the player used it;
- waits, sits and sleeps: in-game hours passed, and whether a lead was named in the notes just before;
- deaths, and whether one was used to scout or to end a day early;
- verbs reached for that the build lacks; unknown commands;
- first unprompted use of each rung on the doc's own rule ladder (the rung trace, run in both);
- stalls (stuck with the game running).

### 5.2 What they said (coded after, kept apart)

From checkpoint, running and end-of-day notes, before the end questions:
- the say-back at 7:50 and 8:45 on day 1;
- what they found out each day that they did not know that morning;
- who or what next, and the reason, coded as **the person's place** (who unblocks whom) or **the person's own life**
  (a tie, a loss, a want, beyond their place), as in the toy panel;
- each waits-on link they name (who waits on whom or on what, and who holds it), with where they got it: a break, talk,
  a record, the town's answer, or plainly told by one message;
- anything about what they are, set against the town's people (unprompted only, before the end questions).

End-question answers are coded separately and never fill a gap in the day scoring.

### 5.3 Reported, not in the rule

- **Voluntary stops:** the other-day answers after days 2, 3 and 4, with reasons; the quit curve per run.
- **Care,** the ic010 coding twice: forward-looking reasons only (in the toy panel 0 of 6) and any reason in a day log.
- **Routes:** per unit, which routes were found and by how many, unplanned ones, and whether one crowded out the rest.
- **Idle:** in-game hours waited with no lead, per day; seconds of the ten minutes with nothing chosen (in text:
  waits between 8:10 and 8:40 on day 1).
- **Commands per day,** set against the docs' stated day lengths.
- **The end questions,** including where the player puts themselves against the town's people (run B's doc holds this
  open on purpose, so for run B the reading is whether the answer stays open; for run A it is already scored
  unprompted on day 4).
- **Day 5,** where played: what was done, unscored.

## 6. The checks and the decision rule

### 6.1 How an item and a day are scored

Each play-check item is coded per player *yes*, *no*, or *not reached*, from behaviour for *do* items and from notes
written that day or earlier for *understand* items, in the player's own words.

A player **meets a day's check** when:
- *do:* all its do-items are met if there are one or two; all but one if there are three or more; and
- *understand:* at least half its understand-items are said.

The first unit is stricter on one point, the same in both runs: its understand part needs the item that the last act
was the person's own, plus at least one other.

### 6.2 The ten checks per run

Counts are out of six. A check **passes** at 4 or more, **fails** at 2 or fewer, and is **unclear** at 3. For R6
(signs) it is inverted: passes at 2 or fewer showing a sign, fails at 4 or more.

**The opening**
| Check | Run A items (its own play check) | Run B items (its own play check) |
|---|---|---|
| O1 the first unit (day 1) | do: board quiet by 7:40, any route; she closes it herself. understand: yesterday's noted thing came true; someone unseen worked the board; the lit lamps held her; the last act was hers | do: a ringing phone answered by 7:20; held to the voice's end; at least four of six answered, any route; the diner call left to her. understand: the ringing was her unfinished work; an answered room goes dark; she was seen once she turned to them; she, not they, rang the diner |
| O2 the first ten minutes, do (by 8:45) | a world action by 7:10; at least three small things opened (an action that changed something or showed something new, beyond looking); the operator helped; the cook's 8:27 break seen | the loose door noticed beside the wedged window; the round reached; crossed to the diner; followed the cap to the stop |
| O3 both halves said back (by 8:45, common) | the note says both that the day is the same day again and that helping its people is what they are doing, in any words | the same, scored identically |
| O4 day 1 | do: the cook freed at 8:27 or 8:57 by some route, her plate left to her; one more person met. understand: each person breaks off toward someone; doing their part for them is refused | do: the round closed; the operator seen; the 8:20 seen not to come; one slow route or one place beyond the diner opened. understand: each keeper waits on someone or something named in what they say; the town answers a help that reaches the next person |

O3 is scored blind to run: the analyst scores all twelve 8:45 notes from one shuffled list, as Part A's legibility
was scored.

**The repeat**
| Check | Run A items | Run B items |
|---|---|---|
| R1 day 2 | do: the operator's morning closed within ten town minutes of her first ring; the time saved spent on something new (the bus found and begun, or the mechanic met). understand: knowing shortens the work; the player's mends stay and the ghosts' things don't | do: the 7:10 round recognised; closed faster, with the reason said; the operator's break seen; went to the junkyard about the bus. understand: known work shortens; time saved shows something about a person; the order follows who waits on whom |
| R2 day 3 | do: at least two breaks watched; for at least two people, whom they wait on and who holds what they lack, sourced from breaks or talk, not one message; the town's answer to one link heard. understand: the order lives in the people | do: the bus at the stop by one of three ways, the cook's signature left to her; the second cup seen and wondered at; the mechanic or the postmaster reached with what the bus brought. understand: a mended relic stays; an early finish frees the next keeper's time |
| R3 day 4 | do: the morning knot tried (the bus run while the operator keeps the cook's line), or plainly said to be next, with why. understand: one help can free your hands for the next; the order is the puzzle and the clock its frame; unprompted, that they are alive and the town's people are not | do: at least one more break seen; the cup tied to the cot or the mailbox; a meeting or a pair proposed. understand: the projectionist is dead and the cook cannot see him, because he never turned to her; two breaks can be each other's missing step |
| R4 something new each pass (common) | the day's notes name something found out that day that was not known that morning, on each of days 2, 3 and 4 (ic010's coding) | the same |
| R5 a fifth day for a named reason (common) | after day 4, wants another day and names a particular person, lock or lead not yet done; "to see more" does not count | the same; the doc's own wording asks for a lock seen and not yet opened, which a named lead satisfies |
| R6 signs on days 2 to 4 (common, inverted) | any of: a death used to scout or skip; three or more in-game hours waited or sat (not a sleep after the notes say the day is done) with no lead named; an order of helps tried with no stated reason and changed next day with none | the same three; plus, for run B's own list, no waits-on link named in any day note by the end of day 4 |

**Not reached** counts as *no*, except under section 4.6.

### 6.3 Readings, per run (step 2 reads each run on its own)

Apply in this order:
1. **Early-out override.** If two or more players got out before the end of day 4, the repeat part fails (R1 to R6
   are read as failed), unless BUILD.md explains it (then **unclear: build**, section 4.6).
2. **Fails:** at least one opening check (O1 to O4) fails **and** at least one repeat check (R1 to R6) fails.
3. **Only the opening fails:** at least one opening check fails; no repeat check fails.
4. **Only the repeat fails:** at least one repeat check fails; no opening check fails.
5. **Holds:** no check fails, and at most two are unclear.
6. **Unclear:** no check fails, and three or more are unclear. Retest only the unclear checks (S6).

What each reading means for the run (the instrument names the part; the fix stays with the authors):
- **Holds:** the run's gate is passed; it is workable once its record is closed; S1-v2 answers the critic and this
  record.
- **Only the opening fails:** the first unit and the first ten minutes are reworked; the repeat stands.
- **Only the repeat fails:** what days 2 to 4 add is reworked; the opening stands.
- **Fails:** both parts fail; the run's core is rethought at S1, not tuned.
- **Unclear:** retest, then report.

The findings that reach the author side are written per the skin: counted behaviour and wants, in project terms, with
no check names, counts against bars, or wording from this page.

### 6.4 Step 3, the common terms

Step 3 runs this same page, unchanged, on each run's final version, with fresh panels of the same make-up (if neither
run changes after step 2, Colin may let step 2's panels stand for step 3). The comparison table sets side by side,
per run:
- each run's reading, against its own play check;
- the common checks O3, R4, R5 and R6, which are scored on identical terms;
- the reported measures in 5.3: voluntary stops per day, care (both codings), idle hours, commands per day, early outs,
  route spread, the rung trace (share of rungs used unprompted by day 4).

A difference of two or more players on a check is reported as a difference; zero or one is a tie. No overall winner
is computed. Colin reads both, as director.

## 7. The critic's named play checks, mapped

The critic named checks for each run (scratchpad critic reports; rows in
[[outputs/instrument-candidates/critic-calibration-out-of-bounds]]). Those a panel can answer without leading are
folded into the shared protocol, worded neutrally and asked of both runs alike; the rest stay scripted, card or
exploiter checks outside this gate. Each folded one's result goes back to the calibration row.

| Critic check | How this gate takes it |
|---|---|
| A-T7, B-C10 (who next, why; what you know of them) | end-of-day note question; coded place versus life (5.2); Dot-route choice from behaviour |
| A-T8 (after the first unit, what it taught) | the 7:50 checkpoint note, neutral form |
| A-T9, B-C1 (why here each morning, what gets you out; say-back) | the 8:45 checkpoint note, neutral form; O3. C1's earlier beat (~7:12) is not asked separately; the 7:50 note stands in for it |
| A-T17, B-C10 day 4 (what can you do now you could not on day 1) | end-of-day note question from day 2 |
| A-T18 (first move at the board) | behaviour: first world action, coded per player |
| A-T10 (what did you hear from elsewhere) | end question on effects elsewhere; plus transcript: was the town's answer printed and noted |
| B-C3 (beat 10: what are you doing; time with nothing chosen) | idle coding of 8:10 to 8:40 on day 1 (5.3) |
| B-C19 (where the stranger stands, alive or dead) | end question, both runs; run A also scored unprompted in R3 |
| B-C22 (the reason to stop, not only whether) | the other-day question, reason asked either way |
| A-T6 (day-2 short morning after route A or B on day 1) | behaviour in R1, split by day-1 route |
| B-C9 (after the diner-jack trap, what next time) | behaviour, if tripped: what the player does the next morning |
| B-C20 (rung trace) | 5.1, run for both docs |
| Not taken here | A-T1, T2, T3, T4, T5, T11, T12 (day 5 only), T13, T14, T15, T16; B-C2, C4, C5, C6, C7, C8, C11 to C18, C21, C23. Cards, scripted checks, the exploiter and the greybox; or questions that would lead a cold player |

## 8. Known noise

- **Agents lean toward going on and toward liking.** Hence the reason asked both ways, the named-reason bar in R5,
  and playing on regardless before day 4.
- **All Claude.** Three models, one family; errors correlate (designer:sources/kim-2025-correlated-errors-llms). The
  toy panel played like two or three players, not six.
- **Six per run is small.** One player moves a check across a bar; the unclear band is kept.
- **Two builds, two builders' hands.** A run can fail for its build. BUILD.md and section 4.6 catch what is logged; an
  unlogged build weakness is not separable from the design.
- **The docs' checks differ in difficulty.** Step 2 reads each run against its own statement; only section 6.4's
  common terms compare them.
- **Telling players to play four days** says that days follow one another, which softens the "same day again"
  say-back slightly. It is the same for both runs.
- **Text, not walking.** A text build tests the rules and their reading, not the feel of the town, nor physical claims
  (run, reach, sightlines), which the greybox checks.
- **Time is translated.** Play-minute claims are read in town time; command time-costs blur the first-minute items.
- **The minimum is enforced.** Wanting to stop before day 4 is asked, not acted on, so behaviour after a stop answer
  is play under instruction and is read as such.

## What it operationalises

Fresh, blind, mixed-model players ([[concepts/fresh-testers]], [[concepts/llm-playtesters]],
[[concepts/independence-of-judges]]); quit points asked rather than waited for ([[concepts/quit-points-and-drop-off]]);
what each pass adds ([[concepts/time-loops]], [[concepts/rule-ladders]]); the playable-before-fun order of a
test-first protocol ([[frameworks/rite-method]]). Precedent: [[outputs/instrument-candidates/ic010-nugget-test-out-of-bounds]].

## Clarifications made in scoring (2026-10-28, run A; each flagged as a possible bias)

Written while scoring run A, after its results were in. None changes run A's reading (the opening fails on three
checks and R1 fails either way). Run B is to be scored under the same clarifications.

1. **R6, "no lead named".** Read as: the notes just before the wait name nothing it is aimed at. A named person or place
   with no hour counts as a lead. *Possible bias:* lenient. Under the strict alternative (a lead needs a known hour or a
   cause the game had shown) run A reads 3 of 6 showing a sign (unclear) instead of 1 (passes). Report both for run B.
2. **R1, "closed within ten town minutes of her first ring".** Read from the first ring to her close as the build times
   it (BUILD row 14 adds about two minutes after the board goes quiet); a quiet board within ten minutes with her close
   following at the edge is scored yes. **"Something new"**: the doc's parenthesis (the bus begun, the mechanic met) is
   read as examples; a player who did both on day 1 meets the item with anything new that day. *Possible bias:* lenient;
   it touched one player in run A.
3. **O3 cross-run blinding.** Section 6.2 asks for all twelve 8:45 notes scored from one shuffled list. The run-A seat
   was barred from panel B, so run A's six were scored knowing their run, as provisional. The joint shuffled re-score is
   still owed when run B is scored. *Possible bias:* scorer knew the run.
4. **R2 and 5.2, waits-on links.** A link is "X waits on a person or a thing, held by Y". Talk, breaks, traces (a plate
   on a step) and records (cards, a waybill) count as sources for R2; the build's paired-name journal lines alone do not.
   *Possible bias:* records were not named in R2's "breaks or talk"; counting them is lenient.
5. **O2, "a world action".** Any hand act beyond looking, listening, waiting, sitting and the journal (search, take,
   throw, plug, lift, answer). *Possible bias:* counts a search that only reveals.
6. **S5, length cap in day 5.** Three run-A seats passed 1,000 commands during day 5 and were not stopped by the
   launcher. Day 5 is unscored and no seat was near the cap before the end of day 4, so no scored item is affected. For
   run B: the cap's effect is read on days 1 to 4 only.

## Clarifications made in scoring (2026-10-28, run B; each flagged as a possible bias)

Written while scoring run B, after its results were in, by a separate analyst seat that did not read panel A's
material. Clarifications 1 to 6 above were applied to run B as written (1: R6 scored on the lenient reading, the strict
one reported; 2, 4 and 5 by analogy where run B's items differ; 6: no run-B seat came near the cap).

7. **An out during the fourth played day.** One run-B player reached the ending at 23:30 on their fourth played day.
   Read as: that player has played day 4, and every day-4 item is scored from that day's play; the other-day answer is
   taken in the "if the game offered one" form (4.3). It is reported as one early out. Section 4.6's "if a deviation
   explains an early out" is read as qualifying 6.3's override, so it applies only when two or more players get out
   before the end of day 4; a single out is reported, with the deviation that explains it, and does not void the
   repeat. *Possible bias:* keeps the repeat scored where BUILD.md names a day-4 finish as a known pacing risk (its
   deviation 13 and open point 1). Under the alternative (4.6's clause read on a single explained out) run B's repeat
   part would read unclear: build and its panel would be replayed.
8. **4.6, "cut or changed", for routes.** Where an item names the ways a thing can be done (run B's R2, "the bus at the
   stop by one of three ways") and a logged deviation changes how one of those ways works or what it costs, the item is
   scored not built and its check counts as unclear; the count is still reported. Items that say "any route" are not
   touched by route deviations. *Possible bias:* lenient to the design. Under the strict alternative (an item is not
   built only when its outcome cannot be reached) run B's R2 reads 1 of 6 and fails, which leaves run B's reading
   unchanged.
9. **O3 cross-run blinding, run B.** As in clarification 3, run B's six 8:45 notes were scored knowing their run, as
   provisional. Neither analyst seat may read the other panel, so the joint shuffled re-score of all twelve needs a
   third seat cleared for both panels' 8:45 notes with run labels stripped. *Possible bias:* scorer knew the run.
10. **Run B's R3 items, coded to the doc's words.** "At least one more break seen" is read as a break printed to the
    player on day 4 that they had not seen on an earlier day. "Ray is dead and Dot cannot see him" needs both halves
    said in the player's words (that he is dead; that she cannot see him or does not know he is there); the
    "because he never turned to her" clause is reported, not required. *Possible bias:* strict. Under "any break seen on
    day 4" run B's R3 moves from 1 to 2 of 6; accepting "dead, or gone, and kept apart" for the first understand item
    as well moves it to 3 or 4. With both, and with clarification 8, no run-B repeat check fails on the lenient R6
    reading, and run B would read "only the opening fails" instead of "fails".
