---
title: "ic013: the retest of the rethink S1 paper gate (Out of Bounds), pre-registered"
type: instrument-candidate
status: proposed
domains: [playtesting, evaluation, llm-authorship]
operationalises: ["[[concepts/fresh-testers]]", "[[concepts/llm-playtesters]]", "[[concepts/quit-points-and-drop-off]]", "[[concepts/rule-ladders]]", "[[concepts/time-loops]]", "[[concepts/independence-of-judges]]", "[[frameworks/rite-method]]"]
created: 2026-10-28
updated: 2026-10-28
---

# ic013: the retest of the rethink S1 paper gate, pre-registered

provenance: machine-written by playtest-analyst@v1 (instrument side, separate seat), 2026-10-28. Written before
either retest build is seen and before any retest player has played. Blind to which stance produced which run in the
sense that matters: the runs are named run A and run B only, nothing here names or glosses a stance, and the scorers
are not told the mapping. Builds on [[outputs/instrument-candidates/ic012-rethink-s1-paper-gate]] (the gate), whose
rule and clarifications 1 to 10 this page takes over except where it says otherwise.

**Instrument side. Never loaded into an author seat.** Once a retest result is in, this rule is not changed for that
result. A gap found afterwards is clarified at the foot of this page, dated, flagged as a possible bias, with the
reading under the alternative reported, as in ic010 and ic012.

## 1. What is being retested

Both runs failed the gate under ic012 (run A: O1, O2, O4 and R1 failed, R3 not built; run B: O1, O4 and R3 failed,
R1 unclear, R2 not built). Each run has since revised its design to S1-v3, and a text build of each S1-v3 is being
made. This page fixes how a fresh panel on each new build is read, so that three questions get an answer fixed in
advance:

1. Are the checks that failed at the gate now passing (**fixed**)?
2. Has any check that passed at the gate now failed (**regression**)?
3. What becomes of the checks that were unclear or not built at the gate?

For the gate's S6 and S7 stop rules, this retest is at once the one retest owed to each unclear check and the fresh
full panel that checks the fixes.

**The design docs under test**, as read for this page (SHA-256 of the whole file; the launcher holds which run is
which file): run A's S1-v3 `b930835e0c1f84df3de1e23a776684d04589a2067933b40e7c45b954aaae1c7f`; run B's S1-v3
`66089aba286e52d850b450e0402670d887a31f869bd753f3b964e85bd9bf688a`. If either doc changes before its panel starts,
the launcher logs the change and section 5.2's mapping is re-checked against it before play; after the panel starts,
the doc as hashed here is the one scored against.

## 2. What is kept from ic012, and what is new

| Part | Retest |
|---|---|
| Player protocol | ic012's, **unchanged**: the gate's `instrument-side/player-protocol.md`, SHA-256 `bae299735e0ebcda0534c43619a16010b064c71aa201a254408b7c0eac018ff0`. Copied into the retest folder byte for byte; the launcher checks the hash. |
| Seat mix | ic012 section 3, unchanged (table below). |
| Day limits | ic012 4.2 and 4.3, unchanged: at least to the end of the fourth played day, a fifth by choice, never past a fifth. |
| Stop rules S1 to S5 | ic012 4.1 and 4.4, unchanged, except that S5's 1,000-command cap is **enforced by the launcher** this time (it was not at the gate; clarification 6). |
| The ten checks, items, bars | ic012 6.1 and 6.2, unchanged, with clarifications 1, 2, 4, 5, 7, 8 and 10 applied as written; items read against S1-v3 as fixed in section 5.2. |
| O3 cross-run blinding | Clarifications 3 and 9 are **superseded**: one joint seat scores O3 for the gate's and the retest's notes together (section 4.4). |
| Build deviations | ic012 4.6, read against **S1-v3**, not S1-v1 (section 5.3). |
| The author's own play-check lines | New: coded and **reported only**, after the verdict (section 5.4). |
| The reading | ic012 6.3's reading is computed on the retest's counts and reported; the **retest verdict** (section 6) is new. |

## 3. What each build must carry (for the Director to pass on in plain words)

ic012 section 2 holds for both builds: scope through each doc's day-4 play check; the same command shell; a
transcript of every command with output and in-game time; no giveaways in play; a clean folder; BUILD.md logging
every deviation from the doc **(now S1-v3)** and the builder's scripted run through the end of day 4. Two additions:

- **BUILD.md also lists every change from the gate's build**, each tied to a row of the doc's v3 changes or marked as
  the builder's own (a fix, a tidy, a new message). A retest build that cannot say what changed from the gate build
  is still played; the gap is named as a confound in the panel sheet.
- **The intro.** Both intros may now carry a sentence on how `sit` behaves. S1 (the leak and parity check) compares the
  two intros as before and also checks that sentence: it may say what stops a sit; it must not name an hour, a
  person, what a lead leads to, that the day repeats, or what the player is there to do. A clear imbalance between
  the two intros in how much they tell is fixed before any player sees either.

## 4. The panel and the session

### 4.1 Seats and seeds

| Seat | Model | Leaning (the one line the player is given) |
|---|---|---|
| 1 | Opus | You like to explore strange places. |
| 2 | Opus | You like puzzles. |
| 3 | Sonnet | You like puzzles. |
| 4 | Sonnet | You like stories. |
| 5 | Haiku | You like stories. |
| 6 | Haiku | You like to explore strange places. |

- **Twelve fresh players**, six per run, each a new agent: none played the gate, none has seen a gate transcript,
  note, save, brief or panel sheet, a pitch, a doc, the other run's build or any project file. Each sees one run only.
- **Labels shuffled by new seeds**, by the same shuffle the gate's launcher used: **seed 2851 for panel A, seed 2852
  for panel B.** The keys are written to the retest folder's `instrument-side/panel-a-key.md` and `panel-b-key.md`
  and are not shown to a scorer until both runs are scored.
- **What each player is given:** the clean build folder, the protocol (hash above) and its leaning line. Nothing else.
- **Where:** a new playtest folder in the game repo, suggested `playtests/<date>-rethink-s1-retest/`, laid out as the
  gate's (`panel-a/p1` to `p6`, `panel-b/p1` to `p6`, `instrument-side/`).

### 4.2 The session

ic012 4.2 and 4.3 exactly: `new` once; at least to the end of the fourth played day; checkpoint notes on day 1 at
the first command reading 7:50 or later and at 8:45 or later; running notes with the clock; end-of-day notes at each
new morning's first command; the other-day question after days 2, 3 and 4 (play on regardless after 2 and 3; a real
choice after 4); the end questions. Early outs, wanting to stop, stalls and breakages are handled and coded as ic012
4.3 says. The protocol's wording is not changed and no question from either doc's play check is added to it.

### 4.3 The scorers

- **One scorer per panel**, each a fresh playtest-analyst seat: not a seat that scored the gate, and not the seat that
  wrote this page. Each opens only its own panel's retest material; neither opens the other panel.
- **Blind to seat, model and stance.** Players are P1 to P6 by the seeded shuffle. The scorer's copy of its run's
  S1-v3 is prepared by the launcher: frontmatter, title, provenance and every word that names or glosses a stance
  removed; the Riff points, Harvest and Held questions sections removed; **the play check section removed** from the
  first copy and handed over only at step 4 below.
- **What each receives:** per player the transcript, `notes.md` and the save; per build BUILD.md (with its change list
  from the gate build) and the intro; the stripped S1-v3; this page.
- **Order of work, fixed:**
  1. Read BUILD.md and the intro; list deviations from S1-v3 that touch any item (section 5.3).
  2. Code behaviour, then what was said (ic012 5.1 and 5.2), and score the ten checks. Write the count table.
  3. Only then read section 8 (the gate baseline) and apply section 6 to write the verdict.
  4. Only then receive the doc's play check section, and code the author's own lines (section 5.4).
  5. Write the reported measures (section 5.5) and the limits.
  The scorer does not open the gate's panel sheets, transcripts or briefs at any step.

### 4.4 The joint O3 seat

ic012 asked for every 8:45 note to be scored from one shuffled list, which the gate never managed (clarifications 3
and 9). A third fresh instrument-side seat does it now, for the gate and the retest together:

- It receives **24 day-1 8:45 notes**: the gate's twelve and the retest's twelve, each stripped of run, panel, label,
  date and folder, shuffled into one list by **seed 2853**. A player who wrote no 8:45 note appears as an empty entry.
- It scores each on O3's item only (the note says both that the day is the same day again and that helping its people
  is what they are doing, in any words; clarification of "the 8:45 note" as ic012 4.2.3).
- It sees no count, no transcript and no other note. Its codes replace both the gate's provisional O3 counts and the
  panel scorers' O3 counts; the panel scorers' own O3 codes are kept and reported beside them.
- The gate's O3 baseline for section 6 is therefore the joint seat's, not ic012's provisional count.

## 5. What is scored

### 5.1 The ten checks

Every O and R check of ic012 6.2, for each run, with ic012 6.1's item and day scoring, the same bars and R6 inverted.
Clarifications apply as section 2's table says. R6 is scored on clarification 1's lenient lead reading and the
strict reading is reported (both readings carry into the verdict's sensitivity, section 6.6).

### 5.2 Reading ic012's items against S1-v3 (fixed before play)

Where S1-v3 moved or renamed what an ic012 item names, the item is read as follows. Items not listed are read as
ic012 wrote them.

**Run A**
| Item | Read as |
|---|---|
| O1 do: board quiet by 7:40, she closes it herself | As written. S1-v3's own worst case still quiets the board by 7:40; "she closes it herself" is her close and her true line with no last step taken by the player. |
| O1 understand: someone unseen worked the board | "Unseen" is not required (S1-v3 makes her a voice from her first call): the player says a person works the board, not the machine. *Lenient against the written item; flagged.* |
| O2: a world action by 7:10 | Clarification 5; lifting the first ringing phone counts. |
| O2: the operator helped | Her board closed by her own hand with her true line, by any route, by 8:45, as the gate scored it. |
| O4: the cook freed | She carries the plate herself, by any route the build offers on that day, and the player has not carried it. |
| R1: within ten town minutes of her first ring | Timed from the **first ring of the rooms' round** (the 7:10 round), not from any earlier call to the porter's room, so the bar is the gate's: quiet by about 7:20 with her close following (clarification 2 applies). |
| R1: the time saved spent on something new | Clarification 2; "the bus" is the coach. |
| R3 do: the morning knot | S1-v3's form of the same knot: the coach's freight signed for at the coach while the operator holds the cook's desk; or plainly said to be next, with why. Whether it binds is read from BUILD.md (5.3). |

**Run B**
| Item | Read as |
|---|---|
| O1 do: a ringing phone answered by 7:20 | Any ringing phone lifted by 7:20, the call to the porter's room included. "Held to the voice's end": held until that call ends (a ring-off or her click). |
| O1 do: the diner call left to her | The player did not themselves ring the diner from the board on day 1. Answering her count call on the porter's side (a misstep S1-v3 adds) is reported, not counted against the item. *Fixed now; flagged.* |
| O2: followed the cap to the stop | At the stop at some time between her walk there and her walk back. |
| O4: the round closed | Closed on day 1 at any hour (a late close counts). |
| R1: the 7:10 round recognised | Before the round's first room ring, an act or a note shows the player expects it (placed at a room, at the switch or at the phone that takes the round, or a note naming it). |
| R1: closed faster, with the reason said | Faster than the player's own day-1 close; a player whose day 1 never closed meets "faster" by any close on day 2, as the gate scored it. The reason must be said in the player's words. |
| R1: the operator's break seen | As written. S1-v3 shows it only on a morning closed in the first round; that is design, not a deviation. |
| R2: the bus at the stop by one of three ways | The three ways are **S1-v3's** (rolled, mended and driven, the car's battery), including its one-roll rule. Clarification 8 applies only to a BUILD deviation from S1-v3. |
| R2: the second cup seen and wondered at | Printed to the player that day and written about in that day's notes. |
| R3 | Clarification 10, as written. |

### 5.3 Build deviations, read against S1-v3

ic012 4.6 applies, with S1-v3 as the doc. An item whose content the retest build cut or changed from S1-v3 is
**not built**; its check counts as unclear, is named, and its count is still reported. Something S1-v3 itself changed
from S1-v1 is never a deviation. A build change from the gate build that gives away an answer (section 3) voids the
affected checks as 4.6 says.

### 5.4 The author's own play-check lines: reported only

Each S1-v3 holds a play check its author fixed before play. **These lines are coded and reported; they do not count
toward the retest verdict.** Why:
- The verdict asks whether the gate's failures are fixed on the gate's own terms. The authors wrote these lines after
  reading what the gate found, and the two runs' lines differ in kind and in strictness; counting them would let each
  run set its own retest bar.
- Several lines need a question asked at a set time in set words. The protocol is unchanged and asks none of them.
- Some lines are for a later 3D check and cannot be read from a text build.

How they are coded, per line and per player, at step 4 of section 4.3: **met**, **not met**, **not asked** (the line
needs an answer to a question the protocol does not ask, and the notes do not give it unprompted), **not applicable**
(an *if* line whose condition was not met), **not reached**, or **out of scope** (marked for the 3D check). A note that
answers a line's question unprompted, at or before the line's time, counts. Each doc's lists of things not wanted
(its counted signs, its "fails" lines) are counted per transcript. The panel sheet reports a count per line beside
the verdict, and flags any line where the ic012 check and the author's line on the same moment disagree.

### 5.5 Reported, not in the rule

ic012 5.3 in full (voluntary stops and the quit curve, care twice, routes, idle, commands per day, end questions,
day 5), plus, set beside the gate's figures from section 8 only after step 3:
- **Day 1 lost to waiting:** in-game hours sat or waited on day 1, and whether any sit ran past a lead the player had
  marked or named (the gate's largest single loss in run A).
- **The re-run morning:** town minutes from 7:00 to the last help the player already knew how to do, days 2 to 4 (the
  gate's most-named reason to stop in run A).
- **Deaths and how they came** (run B's gate had three by curiosity on the lake bed).
- **Commands to 8:45 on day 1.**
- **The quit question's reasons**, set beside the gate's.

## 6. The retest verdict, per run

Fixed before play. Applied by each panel's scorer at step 3 of section 4.3, on that run's counts alone.

### 6.1 The retest result per check

Each of the ten checks reads **pass**, **fail** or **unclear** on ic012's bars (out of six: pass at 4 or more, fail at
2 or fewer, unclear at 3; R6 inverted: pass at 2 or fewer showing a sign, fail at 4 or more), or **not built** (counted
as unclear, named). O3 is the joint seat's count (4.4).

### 6.2 The movement per check, gate to retest

| Gate | Retest pass | Retest unclear or not built | Retest fail |
|---|---|---|---|
| fail | **fixed** | **open** (moved, not shown fixed) | **still failing** |
| pass | held | **slipped** (named; not a regression) | **regression** |
| unclear or not built | **cleared** | **unclear twice** | **failed on retest** |

By the bars, "fixed" and "regression" each mean a move of at least two players across the unclear band.

### 6.3 The verdict, applied in order

1. **Validity.** S1 to S5 as ic012 and section 3. A panel halted or replayed under S3 or S4 has no verdict until its
   replacement seats are in.
2. **Early-out override** (ic012 6.3 step 1, with clarification 7). If two or more players got out before the end of
   their fourth played day, every R check reads **fail** on the retest, unless BUILD.md explains it, in which case the
   repeat part reads **unclear: build**, the build is fixed and the panel replayed. A single early out is reported.
3. **Regressions** are named first, whatever follows: each check that passed at the gate and fails now, with both
   counts. A regression rules out "fixed" and "fixed, open" (both need no failing check).
4. The run's verdict is the first of these that holds:
   - **Fixed.** Every gate-failed check is fixed; no check fails on the retest; at most two checks in all are unclear
     or not built.
   - **Fixed, open.** Every gate-failed check is fixed; no check fails on the retest; three or more are unclear or not
     built.
   - **Partly fixed.** At least one gate-failed check is fixed, and at least one check is still failing, open, failed
     on retest, or a regression.
   - **Not fixed.** No gate-failed check is fixed.

   The verdict is written with its regressions, if any: for example "partly fixed, with one regression (R5)".
5. **Alongside**, ic012 6.3's own reading is computed on the retest's counts (fails; only the opening fails; only the
   repeat fails; holds; unclear) and reported, because it names the part that still fails.

### 6.4 What each verdict means for the run

The instrument names the part; the fix stays with the authors; the call is Colin's.
- **Fixed:** the run's S1 gate is passed at the retest (ic012's "holds"). Its record closes once the reported
  measures and the author-line counts are written up.
- **Fixed, open:** the unclear checks are dealt with as below; nothing is reworked on this instrument's say.
- **Partly fixed:** the checks still failing, open or regressed are named; ic012's reading (6.3.5) says whether they
  sit in the opening, the repeat or both.
- **Not fixed:** the gate's failures stand on a second, independent panel; both records go to Colin. This page does
  not recommend a third pass on the same checks.

### 6.5 Unclear, not built, and the retest count (ic012 S6)

- **Unclear twice** (unclear or not built at the gate and again now): goes to Colin as unclear, with both counts. No
  third panel (S6).
- **Not built at the retest:** a check cannot be fixed or cleared by not being built. A gate-failed check not built
  now is **open**; a gate-passed check not built now is **slipped (not built)**; not built at both is reported as
  **not built twice** and goes to Colin, since a further retest cannot read it until it is built.
- **Unclear for the first time** at the retest (open, or slipped): owed one retest under S6, with a fresh panel of the
  same make-up on the same build, for those checks only, if Colin carries the run on as it stands.
- **The gate's own unclear checks** are retested here and nowhere else: run A's R3 (not built) and, if the joint seat
  leaves it at the gate's band, O3; run B's R1 and R2 (not built).

### 6.6 Sensitivity, reported, never used to change the verdict

For every check, the scorer reports the result under each named alternative where it differs: R6 on the strict lead
reading (clarification 1); R1's two edges (clarification 2); records as R2 sources (clarification 4); the single
early out read under 4.6 (clarification 7); route deviations on the strict reading (clarification 8); run B's R3 on
the lenient codings (clarification 10); and the two flagged readings in section 5.2. Where the verdict label would
change under an alternative, that is said in one line under the verdict. A clarification made during scoring is added
at the foot of this page and treated the same way.

## 7. Known confounds

- **The intros changed.** Both now carry a sentence on `sit` that the gate's players never had. At the gate the
  longest losses (run A's day-1 sits; run B's long afternoon sits) came from sitting. A better day 1 or fewer R6 signs
  may come from the sentence rather than the design, and the two cannot be told apart here. It is also instruction:
  a player told what stops a sit may plan around leads sooner. The same sentence in both runs is checked for parity,
  not for zero effect.
- **The builds differ from the gate's in more than the fixes.** New build code, the builders' own changes, different
  deviations, and exploiter fixes if any. A pass may come from polish and a fail from a new fault. BUILD.md's change
  list (section 3) separates what is logged; an unlogged change is not separable from the design.
- **Panel size.** Six per run, gate and retest independent. A check moves across the unclear band with two players, a
  shift a second panel on an unchanged build could show by chance. The verdict names a direction, not an effect, and
  every check is reported with both counts so the size is visible.
- **One model family.** Errors correlate across seats and across the two panels of each seat; the gate's panels
  played like fewer than six players.
- **The design moved the targets.** S1-v3 changed some of what the gate's items name; section 5.2 fixes the readings,
  and two of them are flagged as lenient or newly fixed.
- **Tuned to the last panel.** Each S1-v3 answers what six particular gate players did. Fresh players may find other
  ways to go wrong that the revisions do not cover; that is what a fresh panel is for, and it cuts against "fixed".
- **The scorer knows the rule names the gate's checks.** Section 4.3's order keeps the gate's counts out of view until
  the retest's are written; which checks failed can still be inferred from this page's tables.
- **Different coders.** New scorer seats code from the same clarifications as the gate's; drift is possible. The joint
  O3 seat removes it for O3 only, and moves the gate's O3 baseline from its provisional figure.
- **The author's lines were written after the gate's brief** and aim at its findings; they are reported only.
- **Question times differ.** The protocol's checkpoints are at 7:50 and 8:45; one doc's own lines ask at 7:45. Its
  lines are read from the notes the protocol produces (section 5.4).
- **ic012's standing noise** holds: agents lean toward going on and toward liking; four days are required, which hints
  that days follow one another; text tests rules and their reading, not the town's feel or sightlines; play time is
  read as town time; behaviour after a stop answer is play under instruction.

## 8. The gate baseline (scorers: read only after step 2 of section 4.3)

From ic012's run-A and run-B panel sheets, as scored. O3's baseline is replaced by the joint seat's re-score (4.4);
the figures here are the gate's provisional ones, kept for the record.

| Check | Run A at the gate | Run B at the gate |
|---|---|---|
| O1 | fail (0) | fail (1) |
| O2 | fail (2) | pass (5) |
| O3 | unclear (3, provisional) | pass (4, provisional) |
| O4 | fail (0) | fail (2) |
| R1 | fail (1) | unclear (3) |
| R2 | pass (6) | not built (counted 1) |
| R3 | not built | fail (1) |
| R4 | pass (6) | pass (6) |
| R5 | pass (6) | pass (4) |
| R6 | pass (1 showing; strict 3, unclear) | pass (2 showing; strict 4, fail) |
| ic012 reading | fails | fails |

So the gate-failed checks to be fixed are, for run A, O1, O2, O4 and R1; for run B, O1, O4 and R3 (and O3 for either
run if the joint seat's gate count falls to the fail band). Movement on R6 is read on the lenient reading; the strict
movement is reported.

## What it operationalises

A pre-registered retest with fresh, blind, mixed-model players ([[concepts/fresh-testers]],
[[concepts/llm-playtesters]], [[concepts/independence-of-judges]]); fixes read against the failures they answer and
against regressions elsewhere ([[frameworks/rite-method]]); quit points and what each pass adds, as in ic012
([[concepts/quit-points-and-drop-off]], [[concepts/time-loops]], [[concepts/rule-ladders]]). Precedents:
[[outputs/instrument-candidates/ic010-nugget-test-out-of-bounds]], [[outputs/instrument-candidates/ic012-rethink-s1-paper-gate]].

## Clarifications made in scoring

### Run A, retest panel A (2026-10-28; each made after the results came in, each flagged as a possible bias)

Written by the panel A scorer (a fresh playtest-analyst seat) while scoring, after panel A's results were in. None
changes run A's verdict (partly fixed, no regression). Full codes in game:out-of-bounds/playtests/2026-10-28-rethink-s1-retest/instrument-side/run-a-panel.md.

- **A1. R2, "two breaks watched" (2026-10-28).** A cord-12 hold shown when the player reaches for cord 12 is counted as
  Opal's cord-12 break seen. *Possible bias:* lenient. Touches P6. Under the alternative (only a break run by the
  keeper unprompted counts) R2 reads 3 of 6, unclear ("slipped" in place of "held"); the verdict label holds.
- **A2. R6, a lead named (2026-10-28).** A journal entry the player has marked as a lead counts as a named lead for a
  wait that runs to it. *Possible bias:* lenient. Touches P3 (day 2) and P5 (day 3). Under the alternative (the notes
  must name it) lenient R6 reads 3 showing, unclear ("slipped"); the verdict label holds.
- **A3. O4, "the player has not carried it" (2026-10-28).** Read strictly: the player carried no plate of Dot's that
  day before she was freed. *Possible bias:* strict. Touches P4. Under the alternative (only the plate she carries
  when freed must not have been carried by the player) O4 reads 1 of 6 instead of 0; fail either way. P5, freed by the
  build while holding the plate, is no under both.
- **A4. R3, "the order is the puzzle and the clock its frame" (2026-10-28).** Coded yes for a note that sets the helps
  in an order and inside the hours they must fall in. *Possible bias:* lenient. Touches P1. Under the alternative (a
  statement in general terms) R3 reads 2 of 6, fail ("failed on retest" in place of "unclear twice"); the verdict
  label holds.
- **A5. O4, "one more person met" (2026-10-28).** The prospector is counted as a person met. *Possible bias:* lenient.
  Touches P2 only, who misses O4's understand part either way; no count changes.
- **A6. A death on day 4 (2026-10-28).** A death that ends day 4 before midnight (P4, 11 pm, on the playa) is not an
  out; day 4 is scored from what was played, as ic012 clarification 7 reads a late out. *Possible bias:* keeps the
  repeat scored. Under the alternative (read it as an early out) there is still only one, which is reported, not
  applied, under 6.3 step 2; no change.

Order of work, panel A: the panel A scorer read section 8 (the gate baseline) before step 2, because the launcher's
instruction said to read this page in full (the launcher's error); the panel A codes were made with the gate's counts
in view.

### Retest run B (2026-10-28; panel B scorer, after the results were in; each flagged as a possible bias)

None of these changes run B's verdict label ("not fixed", with no regression). The panel sheet
(game:out-of-bounds/playtests/2026-10-28-rethink-s1-retest/instrument-side/run-b-panel.md) gives the counts under
each alternative.

- **B1. R3, "the cup tied to the cot or the mailbox"** (2026-10-28). Read as: by day 4 the notes say the cup is kept
  for Ray (or is his), and also tie Ray to the cot or to the painted mailbox.
  - *Possible bias:* lenient.
  - *Alternative* (cup and cot or mailbox linked in a single statement): R3 moves from 3 to 2 (fail), and reads
    still failing instead of open.
- **B2. O2, "the round reached"** (2026-10-28). Read as: lifted at least one ringing room phone, by any route, by
  8:45.
  - *Possible bias:* strict.
  - *Alternative* (present at the court during the round): no count changes.
- **B3. O4, "one slow route or one place beyond the diner opened"** (2026-10-28). Read as: worked beside a keeper
  other than Opal or Dot, or made a mend beyond the court and the diner, on day 1.
  - *Possible bias:* lenient.
  - *Alternative* (a keeper's work begun): no count changes.
- **B5. "At least half" of three understand items** (2026-10-28; R1). Read as two.
  - *Possible bias:* strict.
  - *Alternative* (one): no count changes. Every player who failed R1 failed its do part.
- **B8. O1, "she, not they, rang the diner"** (2026-10-28). Accepted when the notes say, in the player's own words,
  that the count is Opal's alone to give, after the player's own attempt to give it was refused.
  - *Possible bias:* lenient.
  - *Alternative:* O1 moves from 3 to 2 (fail), and reads still failing instead of open.
- **B10. Opal's break, seen only from the office window, board or hatch in the build** (2026-10-28; R1). Read as
  built, because S1-v3 itself leaves the sight line to the greybox.
  - *Possible bias:* strict.
  - *Alternative* (not built): R1 becomes not built (unclear), and reads unclear twice instead of failed on retest.
    ic012's reading on the retest counts then becomes "only the opening fails" instead of "fails".
- **B11. R3, "a meeting or a pair proposed"** (2026-10-28). Accepted from notes or acts on or before day 4.
  - *Possible bias:* lenient.
  - *Alternative* (day 4 only): no count changes. The one player it touches fails R3 on its do part anyway.

Procedural note (2026-10-28). The panel B scorer read section 8 (the gate baseline) before step 2 of 4.3. The
launcher's instruction said to read this page in full; that was the launcher's error, not the scorer's. The
baseline was therefore in view while panel B was coded. *Possible bias:* toward or away from the gate's figures.
