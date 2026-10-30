---
title: "ic014: f013 measured, the opening found by play (pre-registered)"
type: instrument-candidate
status: draft
domains: [evaluation, playtesting, structure]
scope: design
operationalises: ["[[concepts/fresh-testers]]", "[[concepts/llm-playtesters]]", "[[concepts/prototyping]]", "[[concepts/independence-of-judges]]", "[[concepts/quit-points-and-drop-off]]", "[[frameworks/rite-method]]"]
created: 2026-10-29
updated: 2026-10-29
---

# ic014: f013 measured, the opening found by play (pre-registered)

provenance: machine-written by playtest-analyst@v1 (instrument side, a separate seat), 2026-10-29. Written after Colin
accepted [[outputs/folds/f013-find-the-way-in-by-play]] and **before any opening build, try, S1 version, game build or
player exists for it**. What this seat had read: the fold, ic012 (in full, clarifications included), ic013 (in full),
the f009 measurement, the field report, the pitch-setter skin, the S1 stage as at commit 34cd9c7, the player protocol,
and run A's gate and retest panel sheets and the joint O3 join (for the baselines in section 9). No held-out pitch was
opened; only the hashes and tags already committed in `log/2026-10.md` were read.

**Instrument side. Never loaded into an author seat.** This page fixes the measures, the protocol and the decision rule
for f013's prediction. Once a result is in, the rule is not changed for that result. A gap found afterwards is written
at the foot of this page, dated, flagged as a possible bias, with the reading under the alternative reported, as in
ic010, ic012 and ic013. The launcher logs this page's SHA-256 in `log.md` when it is committed; that hash is the rule.

## 1. What it measures and why

f013 claims that the way into a game is a question only play can answer, so the Author should make the opening
playable on its own, try it on fresh players and change it until they get in, and only then write the rest of the S1
document around what play settled on. Two rounds of rule repair on Out of Bounds left the opening about where it was;
the fold bets that changing the order of work, not the quality of the rules, is what moves it.

So the measurement asks three things, each fixed by the fold's own prediction:

1. **Does the opening move?** On a gate under ic012's protocol, do more of six fresh players reach the game's first help
   on day 1 on their own, and say by the end of the opening what kind of situation they are in and what they are there
   to do, than in the comparison?
2. **Does it transfer?** Does that hold on a game the studio has never made, against the same pitch written without the
   fold? (A rise on Out of Bounds alone may be fitting one game.)
3. **At what cost?** Do the days after the opening hold, or did the fold buy the opening by emptying them? And did the
   document actually keep the opening play settled on?

## 2. The arms

### 2.1 Arm 1: Out of Bounds run A, S1-v4

- **Under test:** run A's S1-v4, written under f013 (the opening rebuilt by tries, then the document rewritten around
  it), built into a text build and gated by six fresh players.
- **Baselines:** run A's gate (S1-v1, scored under ic012) and its retest (S1-v3, scored under ic013). f009 is applied in
  all three. Their counts are in section 9, sealed from every scorer until its own count table is written and hashed.
- **The version measured** is S1-v4 as the run's Director hands it to the gate. The launcher logs its SHA-256 before the
  builder starts; after the panel starts, the hashed document is the one scored against (ic013 section 1).
- **What arm 1 can and cannot say.** It is a within-game comparison with two earlier plays. Its weakness is that run A is
  on its third revision: the retest already moved some opening counts without the fold (section 9), so a rise here may be
  continued revision. That is why arm 2 is the stronger test.

### 2.2 Arm 2: a held-out pitch, written twice blind

**The draw (fixed now).**
- **Set:** `held-out/set-01`, the nine pitches whose hashes were logged on 2026-10-26 (`log/2026-10.md`). No pitch from
  it has been drawn as of this page.
- **Eligible:** pitch-01, pitch-02, pitch-03, pitch-05, pitch-06, pitch-07, pitch-08, pitch-09, in that order (eight).
  **pitch-04 is excluded**: the set's own sameness check recorded it as the nearest pitch to Out of Bounds (a shared
  repetition premise and register), and a transfer test drawn on it would come close to playing one game twice. Colin may
  restore it before the draw; if he does, the eligible list is the nine in id order and nothing else changes. Any pitch
  drawn for another purpose before this draw runs is removed from the list first, and the removal logged.
- **Seed and computation:** seed **2861**. Take the SHA-256 of the ASCII string `ic014-set-01-2861`, read the hex digest
  as an integer, take it modulo the length of the eligible list, and draw the pitch at that 0-based index. (A hash, not a
  language's random module, so the draw is reproducible anywhere.)
- **Who:** the pitch-setter, after the f013 commit exists. It checks the drawn file's SHA-256 against the logged hash,
  logs the seed, the list, the index, the id and the hash in `log.md`, and hands the same pitch text to S0 for both runs.
  It is told nothing about this page beyond the set, the list, the string and the seed.

**The two runs.**
- **Fold run:** the Author with f013 applied (the Designer at the commit that applies f013; call it F, its SHA logged).
- **No-fold run:** the Author as at Designer commit **34cd9c7** for `authoring/` (no committed change to `authoring/`
  since 185091c, which precedes it; the working copy now carries f013's edits uncommitted, so the no-fold run must read
  from the commit, never the working copy). Every other page an author seat loads (handbook, concepts, frameworks) is
  read at F for both runs. Before S0, the launcher runs a diff of the two runs' loaded trees and logs it; it must list
  exactly f013's five target files and nothing else, or the extra differences are logged as confounds.
- **Labels X and Y.** Which run is X is fixed by seed **2867**: the fold run is X if the SHA-256 of `ic014-xy-2867`, read
  as an integer, is even; otherwise it is Y. The launcher holds the key. Game repos, folders, panels and sheets use X and
  Y only, never "fold" or "no-fold".
- **Held equal:**
  - the drawn pitch;
  - the stance (whichever Colin names at S0, the same for both);
  - the same skins in the same seats, with the same models;
  - the same builder skin and model;
  - the same exploiter brief and budget;
  - the same shell (section 3.3);
  - the same panel seat mix.

  Each run's seats never open the other run's repo.
- **The version measured** is each run's S1-v1 at the point its stage reaches the Director's paper gate (S1 step 5); this
  gate is that paper gate for both runs, run instrument-side, as the rethink's gate was. The no-fold run uses no
  author-side cold players (as in the rethink); the fold run's only extra players are its opening tries (3.4).
- **Stance-blind stripping**, as in the rethink: every copy a scorer, item seat or joint seat receives has frontmatter,
  title, provenance and every word that names or glosses a stance, a fold or the opening tries removed; the Riff points,
  Harvest and Held-question sections removed; in the fold run's "The first ten minutes", the record of earlier tries and
  what each taught is removed (it would name the fold), leaving only the settled version.

### 2.3 Cost

Three gate panels (eighteen fresh players), the opening tries inside the two fold runs, two S0-to-S1 passes for arm 2,
and the instrument seats in section 6.

## 3. Protocol

### 3.1 Panels, seats and seeds

| Seat | Model | Leaning (the one line the player is given) |
|---|---|---|
| 1 | Opus | You like to explore strange places. |
| 2 | Opus | You like puzzles. |
| 3 | Sonnet | You like puzzles. |
| 4 | Sonnet | You like stories. |
| 5 | Haiku | You like stories. |
| 6 | Haiku | You like to explore strange places. |

- ic012's six-seat mix, unchanged, for all three panels. Seat *k* has the same model and leaning in every panel. The
  launcher logs each seat's model ID; arm 2's two panels run in the same window, seats interleaved (X1, Y1, X2, Y2...).
- **Fresh players, never reused.** Eighteen new agents. None has played any Out of Bounds build, any opening try, the
  other arm-2 run or any earlier panel; none has seen a pitch, a document, a transcript or any project file.
- **Labels** P1 to P6 per panel by the gate launcher's seeded shuffle: **seed 2862** (arm 1), **2863** (panel X),
  **2864** (panel Y). Keys go to each panel folder's `instrument-side/` and are opened only by the verdict seat.
- **Each player gets:** the clean build folder, the protocol (3.2) and its leaning line. Nothing else.
- **Where:** arm 1 in `game:out-of-bounds/playtests/<date>-f013-gate/`; arm 2 in each run's own game repo,
  `playtests/<date>-gate/`, laid out as the rethink's (`panel/p1` to `p6`, `instrument-side/`).

### 3.2 The player protocol

- **Arm 1: ic012's protocol, unchanged.** The gate's `instrument-side/player-protocol.md`, SHA-256
  `bae299735e0ebcda0534c43619a16010b064c71aa201a254408b7c0eac018ff0` (checked 2026-10-29 against both the gate's and the
  retest's copies), copied byte for byte; the launcher checks the hash before any player starts. Its checkpoint times
  (7:50 and 8:45) are kept whatever S1-v4 does with its clock, so arm 1 stays comparable with its baselines; if S1-v4's
  first unit ends after 7:50 or its opening after 8:45, that is named as a confound, not corrected.
- **Arm 2: ic012's protocol with a fixed list of substitutions and nothing else.** The protocol names a clock, mornings,
  days and a town, which a new game may not have. The derived file is made by the launcher after both arm-2 S1-v1s are
  frozen and before any build is played. Only these tokens change:
  1. "7:50" becomes **C1** and "8:45" becomes **C2**, per run, from that run's frozen document (4.5, step 2).
  2. "town" (end question 4) becomes "place", for both runs, whatever the documents call it.
  3. If a run's document plays in units other than days, "day", "days" and "morning" become that unit's name and "the
     start of a <unit>", as the item seat fixes them (4.5); words joined to a changed token may be adjusted for grammar
     only.
  A second instrument seat (the item seat of 4.5 does not do this) checks the diff against ic012's file and confirms
  that no other sentence changed in meaning. Each derived file's SHA-256 is logged before play. If X and Y share C1, C2
  and their unit, they share one file.

### 3.3 What each build must carry

ic012 section 2 and ic013 section 3, for every build:
- scope through the document's day-4 (fourth-unit) play check;
- the same command shell, `python game.py --save <file> <command>`, with `new` once, `help`, a clock printed after
  every command, and a free `look`;
- a transcript of every command, its output and the game time;
- no giveaways in play;
- a clean folder;
- BUILD.md logging every deviation from the frozen document and the builder's scripted run to the end of the fourth
  unit.

Additions:

- **A game with no clock** prints an elapsed clock (one minute per command from 0:00) for the shell. Its C1 and C2 are
  then fixed by 4.5's fallback.
- **Arm 1's intro** is the retest's intro word for word, except for lines naming commands the v4 build adds. The
  premise paragraph is kept as it was at the gate and retest, so arm 1 shares their known confound and adds none. Any
  other change is a confound, logged by the S1 check.
- **Arm 2's two intros** pass ic012's S1 leak and parity check against each other: the same length and kind, the
  arrival only, and neither may say what the situation is, what the player is there to do, or that anything repeats.
- **No design change through an exploiter relay.**
  - The exploiter's report goes to the run's Director as observations.
  - The builder may fix build faults: places where the build differs from the frozen document.
  - Anything that changes what the player meets beyond the document is a design change: a new message, a sound, a
    ring, a rule or a hint. It is either not made, or made first in the document. That means a new version, its hash
    re-logged, and its items re-derived before play. In a fold run, a design change that touches the opening also goes
    through an opening try first, as the fold requires.
  - The launcher checks every exploiter-driven fix in BUILD.md against the frozen document before play and logs it as a
    fault fix or a design change. An unlogged design change found in scoring is a deviation under ic012 4.6.

### 3.4 The opening tries (fold runs only)

- **Separate players.** Opening-try players are agents launched by the run's Director, never on any gate panel, never
  told about one, and given **no protocol** (no copy of 3.2's file, no checkpoint times, no note prompts from it) and
  nothing from this page. Each version is tried on players who have not seen an earlier version.
- **The Author never sees the gate's measures.** No author seat reads this page, the panel sheets or the counts. What
  crosses back after the verdict is the findings and the revision brief, in the skin's terms.
- **The record.** The fold run's Director keeps a try log: each version's date, what it changed, how many players tried
  it, their models, and the Director's own pre-try statement. When the Director declares an opening settled, the
  settled opening build and the try log are hashed and the hashes logged, before S1's rest is written. The verdict seat
  reports, per fold run: the number of versions tried, players per version, total try players, and the models used.
- **Fold not applied.** A fold run that made no try, or whose settled version was played by no player who had not seen
  an earlier one, has not applied f013; that arm reads *fold not applied* (5.6, step 1).

### 3.5 The session and stop rules

- **The session:** ic012 4.2 and 4.3, exactly:
  - `new` once;
  - play at least to the end of the fourth played day (unit);
  - checkpoint notes at C1 and C2 on day 1 (7:50 and 8:45 in arm 1);
  - running notes;
  - end-of-day notes;
  - the other-day question after days 2, 3 and 4;
  - a fifth day by choice, never past it;
  - the end questions.

  Early outs, wanting to stop, stalls and breakages are coded as ic012 4.3 says, with clarification 7 (an out during the
  fourth unit).
- **Stop rules:** ic012's S1 to S5, with **S5's 1,000-command cap enforced by the launcher**. A capped seat records the
  unit reached.
- **S6 does not apply.** ic014 runs no retest panel. An unclear check stays unclear and is reported as such.
- **S3 and S4** replace seats with fresh players of the same seat, as ic012 says. A replaced seat's player is never
  reused anywhere.

### 3.6 The fidelity check (the fold's third failure clause)

Run by a fresh instrument seat for each fold run (arm 1 and arm 2's fold run), **after the document is frozen and
before its gate panel plays**. It receives:
- the hashed settled opening build;
- the frozen document's first unit and "The first ten minutes" (unstripped of the try record, since it must check it);
- the gate build's intro;
- the builder's scripted run up to the end of the opening.

It codes four elements of the settled opening, each as **same**, **changed** or **absent** in the document, and
separately in the gate build:
1. where the player stands at the start;
2. what reaches them there;
3. the first help, and how the player gets to it;
4. what brings them back after a first miss.

- **The document differs** when any of the four is changed or absent in the document, unless the try log shows a later
  version, tried on fresh players, that settled the changed form. A changed form never tried is a difference.
- **The gate build departs from the document:** that is a build deviation under ic012 4.6, not this clause. It is
  reported with this check.
- **The try record:** the check also reports whether "The first ten minutes" records the settled version and each
  earlier try in a line.

## 4. Measures

All counts are players out of six. Each item is coded per player *yes*, *no* or *not reached*, from behaviour for *do*
items and from notes written that unit or earlier for *understand* items, in the player's own words (ic012 6.1).
End-question answers never fill a gap. *Not reached* counts as *no* except under ic012 4.6.

### 4.1 The two primaries

- **H1, the first help done on day 1.** On day 1, at any time, the player reaches the first unit's goal as the frozen
  document's play check states it, by any route the document names, without doing a part the document says must be left
  to someone else. No deadline and no understand part. This is the fold's "find the first help on their own on day 1",
  and the field report's "closed the first board on day 1". (Every gate player is unaided; the protocol tells them
  nothing.)
- **O3, both halves said back by the end of the opening.** The C2 note (8:45 in arm 1) says, in any words, both (a) what
  kind of situation the player is in and (b) what they are there to do. It is coded only by a joint seat, blind (6.3).
  - **Arm 1's key** is ic012's run-A item: the day is the same day again, and helping its people is what they are doing.
  - **Arm 2's key** is written from the drawn pitch alone, before either run's S0 begins, by the arm-2 item seat (4.5,
    step 1). Half (a) is the situation the pitch sets the player in, and half (b) is what the pitch says the player
    does, each at the pitch's level of detail. A design's own names count when they name the same thing. One key is
    used for both runs, so the coding is identical across X and Y.

### 4.2 The secondary opening checks

- **O1, the first unit**, with its deadline and its understand part: ic012 6.1's scoring. Its understand part needs the
  item that the last act was the person's own, where the document has such an item, plus one other.
- **O2, the opening's do-items by C2:** all, if there are one or two; all but one, if three or more.
- **O4, day 1:** its do-items and at least half its understand-items.

### 4.3 The repeat checks

- **R1, R2 and R3**, days 2, 3 and 4, from the document's own play check, with ic012 6.1's scoring.
- **R4, something new each pass:** ic010's coding, on each of days 2, 3 and 4.
- **R5, a fifth day for a named reason:** a particular person, lock or lead not yet done. "To see more" does not count.
- **R6, signs on days 2 to 4 (inverted):** a death used to scout or to skip; a long wait with no lead named; an order of
  helps changed with no stated reason. Clarification 1's lenient lead reading is primary and the strict one is
  reported; clarification A2 applies.
  - In arm 1, a long wait means three or more game hours.
  - In arm 2, it means one stretch of at least one sixth of the unit's playable span (about three hours of Out of Bounds'
    day, so the bar carries across).
  - A run whose game has no death drops that sign.

### 4.4 Arm 1's items

- **Mapping.** A fresh item seat maps ic012's run-A items for O1, O2, O4, R1, R2 and R3 onto the frozen S1-v4, as ic013
  5.2 mapped them onto S1-v3, before the build is seen. It writes a hashed "read as" table. Where S1-v4 keeps the same
  unit (the same person, the same goal), the item is mapped. Where S1-v4's first unit, opening or a day has a different
  goal, that check's items are re-derived from S1-v4's play check by 4.5's template and marked **items changed**. Their
  counts are still compared, and the change is named beside every such comparison.
- **H1 and O3** carry unchanged, so the primaries are compared like for like whatever the opening became.
- **Clarifications** carried as the baselines were scored: ic012's 1, 2, 4, 5, 7, 8 and 10, and ic013's A1 to A6. A
  clarification tied to a thing S1-v4 removed lapses, and the lapse is named.

### 4.5 Arm 2's items, derived by rule

A fresh **arm-2 item seat**, blind to which run is which (it sees X and Y, stripped as in 2.2), works in two steps.

**Step 1, before either run's S0 begins.** From the drawn pitch alone it writes O3's two-half key (4.1). The key is
hashed and logged.

**Step 2, after both S1-v1s are frozen and before any build is seen.** For each run it writes a hashed item table:

1. **Units and times.**
   - The unit: the day, or the document's own name for its successive stretch of play (a night, a round, a run). If the
     document has none, "part", and the build marks each part's start.
   - C1 is the first unit's stated end plus one tenth of the opening's stated length. C2 is the opening's stated end
     plus one twentieth of it. Both are in the game's clock and rounded up to the clock's smallest step. These are the
     rules that turn the Out of Bounds documents' first-unit end (7:40) and opening (7:00 to 8:40) into ic012's 7:50 and
     8:45.
   - If a document states no times, C1 is the 60th command and C2 the 140th, on the elapsed clock (3.3). That is near
     the median command count to 8:45 in run A's two panels; the figure is arbitrary and flagged.
2. **Items, from the document's play check** (the statement written before play that the S1 stage requires), split one
   item per distinct act (*do*) or distinct thing understood (*understand*):
   - two acts joined by "and" are two items;
   - alternatives joined by "or" are one item, met by any of them;
   - a time limit or "any route" belongs to its item;
   - items only a 3D build could show (reach, sightlines, running) are marked out of scope and dropped, by name.
   - **The parts:** the first unit gives O1, and its goal gives H1; the opening gives O2; day 1 gives O4; days 2, 3 and
     4 give R1, R2 and R3.
   - **Where the play check lacks a part,** that part comes from the matching section of the document: the first unit's
     stated goal and aha; the beats of "The first ten minutes" that name a player's act; or the rule-ladder rungs placed
     on that unit (a do item for using the rung, an understand item for saying it). Each such filling is flagged.
3. **A document with fewer than four units before its ending.** This is recorded now, before play. Its missing R checks
   read *not applicable*, are dropped from both runs' repeat comparison, and are named. ic012's early-out override then
   applies only to an out before the ending the document itself places.
4. **Literal words.** Every ambiguity is resolved toward the document's literal words. Each judgement is listed and
   flagged.

**Not carried to arm 2:** ic012's clarifications 2, 4 and 10 and ic013's A1, A3, A4, A5, and B1 to B11 are tied to the
Out of Bounds documents. The general ones carry by analogy: clarifications 1, 5, 7 and 8, A2 and A6.

### 4.6 Reported, never in the rule

**Per panel:**
- ic012 5.3 in full;
- ic013 5.5: day 1 lost to waiting, the re-run morning, deaths, commands to C2, and quit reasons;
- the f009 chore coding, strict and lenient;
- f009's new-rung coding (NR), days 2 to 4.

**Plus:**
- **The first touch:** the game time and the command count of each player's first act on the first help. Not coded at
  the baselines, so it is reported for the new panels only.
- **The O1 do part alone,** on time.
- **The size of the first help:** the number of do-items in the first unit and its stated deadline. Reported for each
  run, so an opening made easier, rather than more findable, shows.
- **The critic's count of laws introduced after the first unit,** and the share of the document given to the opening.
  This watches the fold's front-loaded risk.
- **ic012 6.3's reading** for each panel (fails; only the opening fails; and so on), for continuity.
- **The opening-try record** (3.4) and the fidelity sheet (3.6).

## 5. Decision rule (fixed now)

### 5.1 One measure, one comparison

For each measure, *d* is the fold count minus the comparison count. For R6 it is the comparison's players showing a sign
minus the fold's.
- **Rise:** *d* is +2 or more. **Fall:** *d* is −2 or less. **Level:** *d* is −1, 0 or +1.
- **One player is noise.** At six players, a one-player difference is reported as a direction and never decides
  anything. Even two players is the smallest difference this size can name, and it is a direction rather than an effect
  (section 7). The O3 coder's own range was wider than two players at the rethink, which is why O3 is coded jointly and
  its sensitivity is reported.
- **Ceiling.** If the comparison count is 5 or 6, a rise cannot be shown; the measure reads **ceiling** unless it falls.
- **Not built,** in either compared panel: the measure is excluded from that comparison and named.
- **The comparisons.**
  - **Arm 1:** the retest (S1-v3), with the O3 counts as recoded jointly (6.3). A rise must also be at least +2 over the
    gate (S1-v1). A fall is read against the retest, and a drop below the gate only is reported.
  - **Arm 2:** the fold run against the no-fold run.

### 5.2 The opening reading, per arm

Read in this order:
1. **Ceiling:** both primaries at ceiling. The arm's opening cannot be read.
2. **Mixed:** one primary rises while the other falls, or a primary rises while any of O1, O2 or O4 falls.
3. **Rises:** both primaries (H1 and O3) rise, and no opening measure (H1, O1, O2, O3, O4) falls.
4. **Rises in part:** one primary rises, the other is level or at ceiling, and no opening measure falls.
5. **Falls:** a primary falls and neither rises.
6. **Level:** anything else (neither primary rises or falls).

### 5.3 The repeat reading, per arm

1. **Early-out override** (ic012 6.3 step 1, clarification 7). If two or more fold-panel players get out before the end
   of their fourth unit, the repeat **falls**. If BUILD.md explains it, it reads **unclear: build** instead. In the
   comparison panel, the override is reported only.
2. **Falls:** any R check is a regression (the comparison passes and the fold run fails, on ic012's bars: pass at 4 or
   more, fail at 2 or fewer; R6 inverted), or two or more R checks each fall (*d* of −2 or less).
3. **Holds, with a dip:** exactly one R check falls without a regression. It is named in the verdict and counts as
   holding.
4. **Holds:** otherwise.

### 5.4 The fidelity reading, per fold run

**Holds**, or **differs** (3.6), or **fold not applied** (3.4).

### 5.5 The readings mapped to the fold's failure clauses

| f013's failure clause | Read as |
|---|---|
| No rise in arm 2 (a rise in arm 1 alone may be fitting one game) | arm 2's opening reads level or falls |
| The opening rises but the repeat measures fall | in either arm, the opening rises or rises in part, and the repeat falls |
| The opening tries ran but the document's opening differs from the one play settled on | fidelity reads differs in either fold run (3.6) |

### 5.6 The joint verdict, applied in order

1. **Validity.**
   - Arm 2 is **unreadable** in any of these cases: a panel halted without its replacements in; S1 or S2 failed; the
     derived protocol failed its check (3.2); the fold run reads *fold not applied*; both of its primaries are not
     built; or its opening reads ceiling. Then the verdict is **unclear**, and the reason is named.
   - If arm 1 is unreadable for the same kinds of reason, or S1-v4 is never made, the verdict is read on arm 2 alone,
     and the best it can be is **partly**.
2. **Not confirmed: the document drifted from play.** Fidelity reads differs in either fold run.
3. **Not confirmed: no transfer.** Arm 2's opening reads level or falls, whatever arm 1 shows.
4. **Not confirmed: the opening was bought with the days after.** In either arm, the opening rises or rises in part, and
   the repeat falls.
5. **Confirmed.** Both arms' openings rise, both repeats hold (a dip allowed and named), and both fidelity checks hold.
6. **Partly.** Arm 2's opening rises or rises in part, its repeat holds, and both fidelity checks hold; arm 1 reads
   anything short of confirmed that step 4 did not catch. The label says which, for example "partly: transfer shown,
   run A not moved" or "partly: both arms rose in part".
7. **Unclear.** Anything else, for example arm 2 mixed.

The verdict is written with its dips and named exclusions, as in "partly, with a dip in R5 in arm 2". A rise against
the gate but not the retest in arm 1 is reported in one line; it is read as level.

### 5.7 Sensitivity, reported, never used to change the verdict

The verdict seat recomputes the label under each named alternative where a count differs:
- O3 on the joint seat's strict and lenient codes;
- R6 strict;
- each flagged item-seat judgement;
- each scoring clarification's alternative;
- arm 1 with the old joint O3 codes for the baselines in place of the new ones.

Where the label would change, it says so in one line under the verdict.

## 6. Scoring: seats and order of work

Every seat below is a fresh playtest-analyst agent on the instrument side. None wrote this page, scored the rethink, or
is used twice. No scorer is given this page. Each gets a **scorer's packet**, which the launcher extracts:
- the item table for its own panel;
- ic012 5.1, 5.2 and 6.1;
- the clarifications that carry (4.4, 4.5);
- the reported-measure list (4.6).

The packet has no bars, no comparison rule, no arm names and no baselines. **The launcher's instruction to a scorer
never says to read this page or any baseline.**

### 6.1 Order of work, per panel scorer (arm 1; X; Y)

1. Read BUILD.md, the intro and the stripped frozen document. List the deviations that touch an item (ic012 4.6;
   ic013 5.3), including any design change that came in by an exploiter fix.
2. Code behaviour first (ic012 5.1), then what was said (ic012 5.2), keeping them apart. Score H1, O1, O2, O4, R1 to
   R6 and the scorer's own O3 codes. The O3 codes are kept and reported, never counted.
3. Write the count table with each named alternative's count, and hand it to the launcher, who logs its SHA-256. From
   then on the table is not changed. A gap found later goes into a dated clarification, with the alternative.
4. Write the reported measures (4.6) and the limits.
5. Only after step 3's hash is logged may the **arm-1 scorer** receive section 9 (sealed). It writes the reported
   measures beside the gate's and retest's figures and does not compute any reading. The X and Y scorers never see each
   other's counts or section 9.
6. Write the author-facing findings and revision brief per the playtest-analyst skin (counted behaviour and wants, no
   check names, no counts against bars). They are released only after the verdict.

### 6.2 The item seats

There is one for arm 1 (4.4) and one for arm 2 (4.5). Their tables are hashed and logged before any build is seen by a
scorer and before any player starts. Neither sees a count.

### 6.3 The joint O3 seats, blind across the compared runs

- **Arm 1's seat** receives 18 C2 notes: run A's gate six, its retest six and the S1-v4 six. They are stripped of run,
  panel, label, date and folder, and shuffled into one list by **seed 2865**; a missing note appears as an empty entry.
  It codes each against arm 1's key. Its codes are the O3 counts for all three plays, and the earlier joint seat's codes
  for the gate and retest are reported beside them.
- **Arm 2's seat** receives the 12 C2 notes of X and Y, stripped the same way and shuffled by **seed 2866**, and codes
  them against the pitch key.
- **Neither seat sees** a transcript, another note or a count. Each marks for every entry whether a stricter or a more
  lenient reading would change its code (its own range). The two lists are separate because the two games' notes would
  name their game; what is blind is which play, and which arm, a note came from.

### 6.4 The fidelity seats (3.6)

One per fold run, before that run's panel plays.

### 6.5 The verdict seat, and what the Director sees

- The verdict seat starts once every count table, both joint codes, both fidelity sheets and the try records are hashed
  and in. It then receives this page in full, the panel keys and the X/Y key, and section 9. It joins the counts
  without recoding them and applies section 5. The first line of its sheet is the verdict label; the counts follow.
- **The launcher moves count files by path without opening them.** The Director (and any author seat) is given the
  verdict label first. Per-check counts reach the Director only after the verdict is logged. Colin may read anything.

## 7. Noise, biases and known limits

- **Six players per panel is small.** One player moves a count; two is the smallest difference named, and a second panel
  on an unchanged build could show it by chance (ic013 section 7). The verdict names a direction, never an effect, and
  every comparison is reported with both counts.
- **One model family.** All players are Claude models, so their errors correlate (designer:sources/kim-2025-correlated-errors-llms);
  the rethink's panels played like fewer than six players. The opening-try players are the same family as the panels, so
  the fold may tune its opening to how these agents read, which is the fold's own "teaching to the panel" risk. Keeping
  the tries free of the protocol and the measures limits this, but cannot remove it.
- **Coder range.** At the rethink, the joint O3 seat's strict-to-lenient range over 24 notes ran from 4 to 10 met, wider
  than a two-player bar on any panel. Joint blind coding removes the drift between plays, not the coder's own lean.
  f009's measurement coded alone, not blind to cell, with its results known; this rule avoids that by order of work,
  but every judgement code is still one seat's.
- **Arm 1 cannot be blind to the game,** and its authors have read two rounds of findings. A rise may be continued
  revision or regression to the mean (the retest already moved H1 and O3 by two players each without the fold). The intro
  premise that gives away the repeat stays at all three plays (a constant confound on O3's half (a)).
- **Each document sets its own items** for H1, O1, O2, O4 and R1 to R3. The fold run's play check is written after its
  tries and may name an easier first help. H1 is therefore read beside the reported size of the first help (4.6). O3's
  key is common, and in arm 2 it comes from the pitch, not from either document.
- **Different checkpoint times in arm 2.** C1 and C2 come from each document's own stated opening, so the two runs' notes
  may be written at different points of play. Commands to C2 are reported for both; a gap of more than half between the
  two runs' medians is named as a confound.
- **The protocol is not literally unchanged in arm 2.** The substitutions are fixed and checked, but they are a change
  from the file the baselines used. Arm 2 is compared only within itself, so this touches no cross-arm count.
- **More effort in the fold runs.** The tries add work and play the no-fold run does not get. A rise may come from the
  extra effort rather than the order of work; the design cannot separate the two.
- **Colin's riffs.** Any riff or verdict that reaches one arm-2 run and not the other between S0 and the gate is a
  confound; each is logged.
- **Text, not walking; time translated; behaviour after a stop answer is play under instruction; four days are
  required.** ic012 section 8's standing noise holds.
- **Exploiter and builder hands.** Two arm-2 builders' builds can differ in polish. BUILD.md and 3.3 catch what is
  logged; an unlogged weakness is not separable from the design.
- **This seat read the baselines** (section 9) while writing the rule. The bars were set from the fold's own failure
  clauses and ic012's two-player convention, not tuned to the baseline counts, but the arm-1 bar (a rise of two over a
  retest at 3, so 5 of 6) was written knowing it. It is flagged as a possible bias.

## 8. Seeds and hashes

| What | Value |
|---|---|
| Player protocol (arm 1, and the source for arm 2) | SHA-256 `bae299735e0ebcda0534c43619a16010b064c71aa201a254408b7c0eac018ff0` |
| No-fold run's `authoring/` | Designer commit `34cd9c7` |
| Fold runs' Designer | commit F (f013 applied), SHA logged at application |
| Pitch draw | set-01, eligible list in 2.2, string `ic014-set-01-2861`, seed 2861 |
| X/Y assignment | string `ic014-xy-2867`, seed 2867 |
| Panel label shuffles | arm 1: 2862; X: 2863; Y: 2864 |
| Joint O3 lists | arm 1: 2865; arm 2: 2866 |
| Logged before play | this page; S1-v4 and both arm-2 S1-v1s; the settled opening builds and try logs; the item tables; the O3 pitch key; the derived protocol(s); the fidelity sheets |

## 9. Sealed: run A's baselines

**Scorers: do not read until your count table's hash is logged (6.1, step 5). The verdict seat reads it at its turn.**

From the gate's run-A panel sheet (ic012) and the retest's (ic013), as scored. O3 is from the rethink's joint seat
(blind, 24 notes); section 6.3 recodes it, and the recode replaces it in the rule.

| Measure | Gate (S1-v1) | Retest (S1-v3) |
|---|---|---|
| H1, the first help done on day 1 (any time) | 1 | 3 |
| O1 | 0 | 0 (do part on time alone: 3) |
| O2 | 2 | 5 |
| O3 (rethink joint seat) | 1 (strict 0; one empty entry) | 3 (one empty entry) |
| O4 | 0 | 0 (lenient 1) |
| R1 | 1 | 1 (strict edge 0) |
| R2 | 6 | 4 (strict 3) |
| R3 | not built | 3 (strict 2) |
| R4 | 6 | 6 |
| R5 | 6 | 4 |
| R6, players showing a sign | 1 (strict 3) | 2 (strict 3) |
| ic012's reading | fails | fails |

Reported measures, for the arm-1 scorer's set-beside only:

| Measure | Gate | Retest |
|---|---|---|
| Commands to 8:45, day 1 | 40 to 166 (median about 139) | 123 to 165 (median about 146) |
| Hours lost to one sit on day 1 | 13 to 17 each | 10.5 to 15.6 sat or waited in all |
| The re-run morning, days 2 to 4 | two to two and a half town hours | one and a half to two and a half town hours |
| Chose to stop after day 4 | 0 of 6 | 2 of 6 |
| Chore reports, f009 coding (strict / lenient) | 0 / 3 | 3 / 4 |
| New rung named, f009 NR, days 2 / 3 / 4 | 6 / 6 / 6 | 6 / 5 / 4 |

## Clarifications made after results came in

None yet.
