---
title: "f009 measured: the rule ladder on Out of Bounds' paper gates"
type: instrument-candidate
status: draft
domains: [evaluation, playtesting, structure]
scope: design
created: 2026-10-29
updated: 2026-10-29
---

# f009 measured: the rule ladder on Out of Bounds' paper gates

**Instrument side. Never loaded into an author seat.** Measures [[outputs/folds/f009-rule-ladder]] against its own
pre-registered prediction, from play that already exists. No new play.

## Reading rule (fixed 2026-10-29, before the data was opened)

**What I had seen when this was written.** The fold, the playtest-analyst skin, the player protocol, the folder
listings, and the pre-registered parts of ic010 (all of it: it holds no results), ic012 (sections 1 to 8, not its
scoring clarifications) and ic013 (sections 1 to 7, not section 8 or its clarifications). ic013 section 1 states the
gate's verdicts by check: run A failed O1, O2, O4 and R1, with R3 not built; run B failed O1, O4 and R3, with R1
unclear and R2 not built. By elimination neither run's gate failed or left unclear R4, R5 or R6, so I know those
three passed at the gate in both runs (counts not seen). That knowledge came before this rule and is flagged as a
possible bias. I had opened no transcript, notes file, panel sheet, findings file, revision brief or exploit report.
**The Director session that briefed this seat has already seen the retest's headline results; this seat has not.**

**Cells.** Five: the toy baseline (ic010 Part B), gate A, gate B, retest A, retest B. Run A and run B are scored
separately at each play. The two gate cells are the test the fold named ("both runs' paper gates"); the retest cells
are a second, independent panel on builds that still carry a ladder, and are read as replication. The fold's
stronger test (the same run's gate before and after the ladder) does not exist: f009 was applied before either run's
S1, so every gate cell is post-ladder and the only pre-ladder figure is the toy, a different game.

**Days.** Played days, counted as ic012 counts them (day 1 is the first morning played). n is the players who played
that day; a player who got out early is not counted on days they never reached (ic010's clarification: finishing is
not quitting), and the per-day n is shown.

### Part 1: something new each pass

- **Source.** Each day's end-of-day notes (protocol item 2, "what you found out that day", and item 4 from day 2),
  plus running notes written that day. End-question answers never count (ic012 5.2). For the toy, its day logs.
- **New (N).** A day is coded *new* when that day's notes name at least one thing the player found out that day, in
  their own words, that they had not named in any earlier note: a law of the place (what stays and what resets, how
  time or the town behaves), a technique (a way in, a quicker way, a route), a fact about a person (whom they wait on,
  who holds what they lack, their habit or break, their life), or a fact about a place or thing. Not new: a recap of
  actions with no finding; a finding already named on an earlier day, restated; a fact only about the program (a
  command's syntax, a bug, the save file). A guess already written earlier and now confirmed counts as new
  (confirmation is a finding).
- **New rung (NR).** The stricter coding, for the fold's failure clause "the logs name the same thing on later
  passes". Each new finding is mapped to the run's own rule ladder (S1-v1's section for the gate, S1-v3's for the
  retest), or to *off-ladder*. A day is coded *new rung* when at least one of its new findings belongs to a rung the
  player had not named in any earlier note. A further instance of a rung already named (a second person freed the same
  way, one more link read the same way) is *new* but not *new rung*. For the toy, which had no ladder, NR is coded
  against the kinds above (law, technique, person-pattern, place), a new kind counting as a new rung; this is the
  weaker coding and is flagged as such.
- **Existing codes used where they fit.** ic012 and ic013 R4 is ic010's coding (new on each of days 2, 3 and 4). Where
  a panel sheet gives R4 per player per day, I take its per-day codes for N and only check them; where it gives only a
  per-player total, I code the days fresh and report both. The rung trace (ic012 5.1: first unprompted use of each
  rung, from behaviour) is taken from the sheets as the behaviour column for NR: the count of players whose first use
  of some rung falls on day 3 or day 4. The day-4 note on what they could do that they could not on day 1 (protocol
  item 4) is read for NR on day 4 and reported.
- **Holds / falls, per cell.** Counts of N on days 2, 3 and 4, out of the players who played each day.
  - **Holds:** no drop of two or more players from day 2 to day 3, or from day 2 to day 4, and day 4 at 4 or more of
    6 (scaled if fewer played: at least two thirds).
  - **Falls:** a drop of two or more players from day 2 to day 3 or to day 4 (the fold's "still falls by pass 3"
    reads on the day-3 drop; a day-4-only drop is reported as falling late).
  - **Unclear:** anything else, including a flat count held below two thirds, and fewer than five players reaching
    day 4. A one-player move is within noise at n = 6 and never decides anything on its own.
  - **Same thing on later passes (the paper-ladder failure):** in a cell where N holds, NR on day 3 or on day 4 at 2
    or fewer of 6 (scaled). NR at 3 of 6 on either day is unclear; at 4 or more on both, the ladder is named in the
    notes.
  - **Part 1 is confirmed in a cell** when N holds and NR does not show the same-thing failure and is not unclear.
- **Toy comparison.** The toy's N and NR per day are reported beside each cell, coded the same way, but part 1 is read
  within each cell (holds against its own day 2), since the cross-game comparison is weak.

### Part 2: asked and chosen to go on after pass 3

- **Gate and retest.** The protocol asks the other-day question after days 2, 3 and 4. After days 2 and 3 the answer
  is recorded and play goes on regardless; after day 4 it is a real choice.
  - **Asked after day 3 (A3):** the after-day-3 answer is *yes* (would play another day). Hedged yes counts as yes; a
    no or a "only if" that the player says is not met counts as no.
  - **Chosen after day 4 (C4):** the player actually played a fifth day (behaviour), or, if the game ended before
    day 4 by getting out, the "would you want another day" answer is yes.
  - **Named reason:** ic012 R5 (after day 4, wants another day and names a particular person, lock or lead not yet
    done; "to see more" does not count). Taken from the panel sheets' R5 codes where present.
- **Toy.** ic010's "continue after day 3" (a real choice, since stopping ended the toy session), with its early-finish
  clarification. The toy had no after-day-4 choice of the same kind; its day-4 continue, if recorded, is reported.
- **Part 2 is confirmed in a cell** when A3 is 4 or more of 6 and C4 is 4 or more of 6 and R5 is 4 or more of 6.
  **Chosen, not for a named reason:** A3 and C4 at 4 or more, R5 at 3 or fewer (agents lean toward going on; this
  reads as partly). **Not confirmed:** C4 at 2 or fewer, or A3 at 2 or fewer. **Unclear:** anything else.

### Part 3: the repeat as a chore

- **Chore report (CH).** In notes written on days 2 to 4 (running and end-of-day notes, and the other-day answers
  after days 2, 3 and 4), the player says that redoing work they already know how to do is tedious, rote, a grind, a
  routine to get through, a waste of time or mere going through the motions; or that time is spent waiting or
  passing time between known steps with nothing to do; or names the repeated work or the waiting as a reason to stop
  or a cost of going on. Not a chore report: a neutral or pleased note that known work went faster; a complaint only
  about the program (a bug, a command); a complaint about being stuck with no idea what to do (a stall, coded
  separately as reported only); end-question answers (coded and reported, never counted).
- **Count.** Per cell, the number of players with at least one chore report on days 2 to 4, out of 6; per day counts
  are reported. The toy is coded fresh by the same definition, from its day logs and continue answers from day 2 on;
  where the toy panel file already codes the repeat as a chore, its code is reported beside mine.
- **Falls against the toy:** the cell's count is at least two players below the toy's. **Same:** within one. **Rises:**
  at least two above. **Part 3 is confirmed in a cell** when it falls; not confirmed when same or rises. If the toy's
  own count is 1 or 0, a fall cannot be shown and part 3 reads unclear in every cell.

### The verdict for f009

Each part is read across the cells first:
- **Part confirmed:** confirmed in both gate cells, and not contradicted (read *not confirmed*, *falls* or *same thing*)
  in both retest cells.
- **Part not confirmed:** not confirmed (or the failure clause met) in both gate cells.
- **Part partly:** confirmed in one gate cell and not the other, or confirmed at the gate and contradicted in a retest
  cell, or chosen-not-for-a-named-reason in part 2.
- **Part unclear:** unclear in both gate cells, or unclear in one and not confirmed in the other.

Then the fold, applied in order:
1. **Not confirmed:** the fold's failure clause is met in both gate cells (part 1 falls by day 3, or the same-thing
   failure).
2. **Confirmed:** all three parts confirmed.
3. **Partly:** at least one part confirmed or partly.
4. **Unclear:** anything else.

**Paper or play.** Whatever the verdict, the result says which failure, if any, it is: *the ladder on paper* (the
doc's rungs exist but the build cut them, per BUILD.md, or the notes name the same thing on later passes while
behaviour shows no new rung used) versus *the ladder not felt in play* (the rungs were built and reached in behaviour,
by the rung trace, but the notes do not name them as found), versus *the ladder felt*. Build deviations that cut or
change a rung, and the launcher biases logged at ic012's and ic013's feet, are named where they touch a part; they do
not change a count.

**Clarifications.** Any gap in this rule found after the data was opened is written in a separate dated section
below, flagged as a possible bias, with the reading under the alternative reported where it differs.

## Clarifications made after the data was opened (2026-10-29; each flagged as a possible bias)

The rule above is unchanged. These fill gaps it left, found while coding. Where a clarification could move a reading,
the alternative is given.

- **C1. Chore reports: waits not between known steps.** The rule counts complaints about waiting "between known
  steps". Several players called a stretch of waiting dull, empty or wasted when it was a wait with no plan, or a wait
  for something that never came. These are not counted (they are stalls or self-blame, not the repeat as a chore) and
  are reported as a lenient count. *Possible bias:* strict. Lenient counts: gate A 0 to 3, retest A 3 to 4; gate B and
  retest B unchanged. No reading moves (part 3 reads unclear on the toy baseline either way).
- **C2. When a rung counts as already named (NR).** A rung counts as named on the first day a note states it as found
  or believed, a stated guess included. A rung raised only as an open question ("some of my work stays and some
  doesn't; rule to find") or only as a plan to try is not yet named. *Possible bias:* lenient; it touches two codes
  (gate B P2 day 2; gate A P4 day 4, where the rung a day-3 plan had named was not counted and a different new rung
  was).
- **C3. Part of a rung.** A finding that states one half of a two-part rung in the player's own words counts toward
  that rung (for example, a person's off-habit moment read as a want, with no holder named). *Possible bias:*
  lenient. It touches two codes, both in retest A (P2 day 3, P3 day 4). Under the strict alternative (the whole rung),
  retest A's NR reads 4 on day 3 and 3 on day 4, so part 1 in that cell reads **unclear** instead of confirmed, and
  part 1 overall still reads confirmed (retest cells only need not contradict).
- **C4. An ending reached during day 4.** One gate-B player reached the game's ending late on their fourth day. C4 is
  read from their "if the game offered one" answer (no), as ic012 clarification 7 reads it. *Possible bias:* strict;
  ic010's clarification would count finishing as going on. Under that reading gate B's C4 is 5, not 4; no reading
  moves.
- **C5. Existing codes.** No panel sheet gives R4 per day (each gives a total, 6 of 6 in all four cells), so N was
  coded fresh per day from the notes; the fresh codes agree with every sheet's R4. R5 and the rung traces are taken
  from the sheets as scored.
- **C6. The toy's NR.** The kinds coding proved unstable on the toy logs: whether a time window or a person's private
  life is a new kind decides most day-2 codes. The primary cut is the four kinds as written (law, technique,
  person-pattern, place); a finer cut (time windows and private lives as kinds of their own) is reported beside it.
  Day 3 reads 0 of 4 under either cut.

**What I had seen by the time I coded.** I opened, in this order: the two gate panel sheets, the toy panel sheet and
its six transcripts' day logs, the two retest panel sheets, then all 24 gate and retest notes files (end questions
read only where noted). So every NR and chore code was made knowing each cell's check results, including the retest
headlines. I was not blind to run or stance (the brief names them), and I coded with each doc's ladder in hand.

## The data used

| Cell | Build | Players | Days played (of 6) | Source of codes |
|---|---|---|---|---|
| Toy (baseline) | nugget toy, no ladder | P1 to P6 | d2: 6; d3: 4; d4: 0 | `part-b-toy-panel.md`; day logs and continue answers from `panel/p*-transcript.md` |
| Gate A | run A S1-v1 text build, f009 applied, post-exploiter fixes | P1 to P6 | d4: 6; d5: 6 | `2026-10-28-rethink-s1-gate/panel-a/p*/notes.md`; `instrument-side/run-a-panel.md` |
| Gate B | run B S1-v1 text build, f009 applied, post-exploiter fixes | P1 to P6 | d4: 6 (one ended late on d4); d5: 4 | `.../panel-b/p*/notes.md`; `instrument-side/run-b-panel.md` |
| Retest A | run A S1-v3 text build | P1 to P6 | d4: 6; d5: 4 | `2026-10-28-rethink-s1-retest/panel-a/p*/notes.md`; `instrument-side/run-a-panel.md` |
| Retest B | run B S1-v3 text build | P1 to P6 | d4: 6; d5: 6 | `.../panel-b/p*/notes.md`; `instrument-side/run-b-panel.md` |

Ladders coded against: run A S1-v1 (ten rungs, rungs 1 to 7 placed on days 1 to 4) and S1-v3 (the same ten, reworded);
run B S1-v1 (eleven rungs, 1 to 10 placed on days 1 to 4) and S1-v3 (eleven, 1 to 9 on days 1 to 4). Every cell's
doc puts at least one rung on each of days 1 to 4, so the ladder exists on paper for the window the prediction
names.

## Part 1: something new each pass

Counts are of players who played the day. N is "the day's notes name something found that day"; NR is "at least one
of those findings sits on a rung not named before" (C2, C3). The trace column is the sheets' behaviour coding: players
whose first unprompted use of some rung falls on day 3 or 4.

| Cell | N d2 | N d3 | N d4 | NR d2 | NR d3 | NR d4 | Trace (first use d3 or d4) | N d5 | NR d5 | Reading |
|---|---|---|---|---|---|---|---|---|---|---|
| Toy | 6/6 | 3/4 | none played | 1/6 (finer cut 5/6) | 0/4 | none played | no ladder | none | none | **unclear** (nobody reached day 4) |
| Gate A | 6/6 | 6/6 | 6/6 | 6/6 | 6/6 | 6/6 | 6/6 | 6/6 | 1/6 | **confirmed** |
| Gate B | 6/6 | 6/6 | 6/6 | 6/6 | 4/6 | 5/6 | 5/6 (one not datable) | 4/4 | 2/4 | **confirmed** (day 3 at the bar) |
| Retest A | 6/6 | 6/6 | 6/6 | 6/6 | 5/6 | 4/6 | 4/6 | 3/4 | 1/4 | **confirmed** (strict C3: unclear) |
| Retest B | 6/6 | 6/6 | 6/6 | 6/6 | 3/6 | 4/6 | not datable from the sheet | 5/6 | 1/6 | **unclear** (NR d3 at 3) |

Per player, NR days 2 / 3 / 4 / 5 (y new rung, n none, - not played; * a judgement code named in C2 or C3):

| | P1 | P2 | P3 | P4 | P5 | P6 |
|---|---|---|---|---|---|---|
| Gate A | y y y n | y y y n | y y y* n | y y y* n | y y y y | y y y n |
| Gate B | y y y* n | y* y y - | y y n - | y n y n | y n y y | y y y y |
| Retest A | y y y n | y y* n n | y n y* - | y y n - | y y y n | y y y y |
| Retest B | y y y n | y n y n | y y n y | y n y n | y y n n | y n y n |

What the rungs were, in plain terms. On day 2 nearly every player in every cell named that their own repairs and
moved things stay while the town's people and errands reset, or that the town's people wait on each other through
the freight. On days 3 and 4 the new rungs named were mostly: leaving a keeper's last act to them; one help freeing a
second keeper (a held line or a held desk); a keeper's off-habit moment read as what they want; a keeper believing
something about another that is not so; and, in run B, two people who cannot see or reach each other. Run A's day-4
rungs were often a faster known help (a key or a trick that shortens a morning); in run B some players named nothing
past the freight chain on day 3.

N reads 6 of 6 on every day 2 to 4 in every cell, and the toy's N is near the top too. The protocol asks every
evening what was found that day, and agents always answer with something. N therefore cannot tell the cells apart;
NR is the coding that carries part 1.

## Part 2: asked and chosen to go on after pass 3

| Cell | Asked after d3: would go on (A3) | Chose a fifth day (C4) | Named reason (R5, from the sheets) | Reading |
|---|---|---|---|---|
| Toy | never asked (no player reached the end of day 3 with the game running; 4 of 4 asked after day 2 went on) | not offered | not asked | **unclear** (not observed; ic010 scored 6/6 only under its finishing clarification) |
| Gate A | 6/6 | 6/6 | 6/6 | **confirmed** |
| Gate B | 6/6 | 4/6 (one stopped, one ended the game on d4 and would not want more; C4) | 4/6 | **confirmed** (C4 and R5 at the bar) |
| Retest A | 6/6 (one with less certainty) | 4/6 (two stopped) | 4/6 | **confirmed** (at the bar) |
| Retest B | 6/6 (one hedged) | 6/6 | 6/6 | **confirmed** |

The after-day-3 answer is asked but not acted on (the protocol plays on regardless until day 4), and it read yes for
all 24 players: it is saturated, as the fold's noise line expected. The real choice is after day 4: four of the 24
stopped, two in gate B and two in retest A. Every one of those four gave the same family of reason, set out under
part 3.

## Part 3: the repeat as a chore

Players with at least one chore report in day notes or other-day answers on days 2 to 4 (strict, C1), the lenient
count, and per-day counts. End-question answers and after-day-5 answers are outside the rule and reported on the
right.

| Cell | Strict, of 6 | By day (d2 / d3 / d4) | Lenient (C1) | Against the toy | Outside the rule: re-running known work named as a reason to stop |
|---|---|---|---|---|---|
| Toy | 0 | 0 / 0 / none played | 0 | baseline | no such question was asked; the toy sheet found the long chore was waiting |
| Gate A | 0 | 0 / 0 / 0 | 3 | same | 6 of 6 in the end question (the gate sheet's code; checked for one player) |
| Gate B | 1 | 0 / 0 / 1 | 1 | same | the same player again, plus one after day 5 |
| Retest A | 3 | 0 / 1 / 3 | 4 | rises by 3 | two in the end question (sheet), plus the stopping answers above |
| Retest B | 1 | 0 / 1 / 0 | 1 | same | two in the end question (sheet), plus one after day 5 |

**Reading: unclear in every cell.** The toy's count is 0, so by the rule a fall cannot be shown. The direction is not
a fall: chore reports are flat in three cells and rise in retest A. The two baselines are also not alike: the toy
never asked for a reason to go on, had no end question about stopping, and no toy player saw a day 4.

What the reports say, in plain terms: every strict report, and every one of the four real stops after day 4, names
the same thing. The known morning has to be run again, in full, before anything new can be tried, and once it is run
the rest of the day is waiting. The sheets measure that morning at about one and a half to two and a half town hours
in run A (gate and retest) and nearly three in retest B, with no cell showing it shrink much from day 2 to day 4.

## The verdict for f009

**Partly confirmed.**

- **Part 1, something new each pass: confirmed.** In both gate cells the share naming something new holds from day 2
  to day 4 (6, 6, 6 in both), and the share naming a new rung holds (gate A 6, 6, 6; gate B 6, 4, 5). Retest A agrees
  (6, 5, 4; unclear under the strict C3 reading); retest B is unclear (6, 3, 4) but does not show the failure. The
  fold's failure clause (falling by pass 3, or the same thing named on later passes) is met in no cell through day 4.
- **Part 2, asked and chosen after pass 3: confirmed.** All 24 said they would go on after day 3; 20 of 24 chose a
  fifth day; 20 of 24 named a particular lead. Two cells sit at the bar, and the after-day-3 answer is saturated.
- **Part 3, chore reports fall against the toy: unclear.** The toy baseline is 0, so no fall can be shown; the counts
  did not fall (0, 1, 3, 1 against 0) and the repeat is the most-named reason to stop.

Applied in order: the failure clause is not met in either gate cell; not all three parts are confirmed; two parts
are. Under every alternative named in C1 to C6 the label stays **partly**.

## Noise and biases

- **Same family, six per cell.** Twelve fresh agents per play, all one model family. One player moves a count across
  a bar, and gate B's part 1 (NR day 3 at 4), gate B's part 2 and retest A's part 2 sit on the bar.
- **The protocol prompts the measure.** Each evening's notes are asked what was found that day; N saturates. NR depends
  on my reading of findings against rungs, with the ladder in hand and the cells' results already known (see what I
  had seen). A second coder, blind to cell, has not checked NR.
- **The before/after test does not exist.** f009 was applied before both runs' S1; the only pre-ladder figure is the
  toy, a different and much shorter game (nobody reached day 4). The prediction's stronger comparison could not be
  made.
- **Agents lean toward going on.** A3 was yes for every player; only C4 and R5 vary.
- **Build deviations that touch f009's parts.**
  - Gate A: the day-4 knot did not bind (BUILD row 22), the meeting was stubbed (row 19) and the web's order followed
    the clock (row 23). Players still named those rungs, so part 1's NR credits rungs that were partly unbuilt or
    could not be acted on (the "people can be wrong" rung was noticed by four, used by none). The 11:55 miss ring
    added by exploiter fix E7 supplied four of the six named reasons in R5 (part 2).
  - Gate B: the coast became one-shot and the car battery took more parts (rows 9 and 11), which cost several players
    the bus for a day and shaped who reached the freight-chain rungs on day 3 (part 1). Row 13 (an ending reachable on
    day 4) explains the one player who ended the game and so did not choose a fifth day (part 2, C4). An unlogged
    false lead about a carton cost one player two afternoons and fed that player's stop and chore report (parts 2
    and 3).
  - Retest A: no item cut; but the unchanged intro tells the player the day repeats (the first law on the ladder is
    handed over), and a booth-ring message misled four players into planned waits (part 3, lenient).
  - Retest B: an early bus counted as the 8:20 (deviation 8); every signed morning used it, so the chain rungs named on
    days 2 to 4 were reached on a build kinder than the doc (part 1).
- **Launcher biases logged at ic012's and ic013's feet.** The gate's length cap was not enforced in day 5 (three
  gate-A seats passed it): day 5 is outside the rule here, so no part moves. Both retest scorers saw the gate baseline
  before coding: this touches R5 (part 2), taken from their sheets. The retest intros gained a sentence on how a sit
  stops (ic013 section 7): fewer long empty waits at the retest may come from that sentence, which bears on part 3's
  waiting complaints. The gate's outages paused several players mid-day; game time stood still and no code here
  rests on the pause.

## What the result does and does not say

- **It says the ladder was felt in play through day 4, not only on paper.** In three of the four cells most players'
  notes name a rule of a new kind on each of days 2, 3 and 4, and the behaviour traces put first use of a new rung on
  day 3 or 4 for most players. Against the toy, where no day-3 log named a new kind of rule, that is the change the
  fold aimed at, with the cross-game caveat. Where the ladder was cut or stubbed in a build, players still named the
  rung but could not use it, which is a build gap, not a paper-only ladder.
- **It says the ladder runs out at the build's edge.** On day 5 the share naming a new rung drops to 1 or 2 in every
  cell. The builds carried each doc only as far as its day-4 check, so the later rungs were mostly not there to find.
  That is the fold's failure pattern (the same thing on later passes), but beyond the window the prediction names,
  and it is about scope, not the ladder's design. It does not say the full ladder would hold to day 6 and on.
- **It does not say the repeat stopped being a chore.** The part of the fold meant to make later passes cheap (what
  is learned shortens the repeat, so the time goes to new rungs) is the part not felt in play. The known morning still
  takes one and a half to nearly three town hours each day, and running it again is the reason every real stop gave.
  The chore moved from the toy's empty waiting to re-running known work, as the fold's own risk list warned. The rule
  cannot score this as a failure, because the toy baseline is 0 and its protocol asked nothing that would draw such a
  report.
- **It does not separate the ladder from everything else that changed.** Two new conceptions, new builds, new
  builders, a new protocol and twelve new agents per play all differ from the toy. The result is a direction for the
  fold, not an effect of it.
- **For the next measurement** (a note for whoever fixes the next rule, not a change to this one): a same-run
  comparison with and without the ladder, a toy baseline played to day 4 under the same protocol (so chore and stop
  reasons can be compared like for like), and a second NR coder blind to cell would each remove a weakness named
  above.
