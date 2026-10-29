---
title: Feedback for revision
type: concept
status: draft
domains: [process, playtesting, evaluation, llm-authorship]
feeds: [handbook, instruments]
evidence: mixed
tags: [feedback, revision, critique, observation, actionable, located, prioritised, play-check, repair-note, goodhart, critic, witness-loop, workshop, uptake, ikea-effect]
scope: design
sources: ["[[sources/medlock-2002-rite-method]]", "[[sources/ambinder-2009-valve-playtesting]]", "[[sources/level-design-book]]", "[[sources/sigman-2005-paper-prototyping]]", "[[sources/fullerton-game-design-workshop]]", "[[sources/cormio-2024-design-approaches-conversations]]", "[[sources/birdwell-1999-valve-cabal]]", "[[sources/norton-2012-ikea-effect]]", "[[sources/li-2026-autobg]]", "[[sources/li-2026-meeplelm]]", "[[sources/earle-2025-scriptdoctor]]", "[[sources/kahneman-sibony-sunstein-2021-noise]]", "[[sources/lorenz-2011-social-influence-wisdom-of-crowds]]", "[[sources/knaving-bjork-designing-for-fun]]"]
created: 2026-10-28
updated: 2026-10-29
---

# Feedback for revision

## Definition

The form in which findings from playtests, critics, panels, simulated players
and automated checks reach the person (or seat) who will revise, so that the
next draft is better rather than merely different. The sources converge on a
handful of properties:

- **located**: it says where (the unit, the turn, the room, the line);
- **observed**: it reports what a player did or met, not a verdict on quality;
- **specific**: one finding per note, with its evidence;
- **ranked**: what stops play first, then what touches the most of the game;
- **checkable**: it names what would show that a fix worked.

The Designer has a particular version of this problem. Findings must reach the
Author **without crossing the Goodhart wall**: as observations and play checks,
never as scores, construct names, rubric wording or the thresholds an
instrument uses ([[studio/integrity-rules-for-the-author]], G3; CLAUDE.md §3).
A designer who is told how the work is scored learns to satisfy the score.

## Origin

Usability practice, above all Microsoft's RITE method
([[sources/medlock-2002-rite-method|Medlock et al. 2002]]); playtest craft
(Valve, Fullerton, the Level Design Book); judgement-noise research
([[sources/kahneman-sibony-sunstein-2021-noise|Kahneman et al. 2021]]); recent
critic-in-the-loop systems for generated games
([[sources/li-2026-autobg|Li et al. 2026b]];
[[sources/earle-2025-scriptdoctor|Earle et al. 2025]]); and the Ships of
Thespis workshop record, which is the vault's richest evidence on what form of
note moves a generated draft ([[studio/lessons-from-the-witness-loop]];
[[studio/workshop-direction-process]]).

## Claims

### Why findings fail to change the work

- [P] Teams leave findings unfixed because they do not believe them, lack the
  time, get them too late, or doubt the fix will work; RITE was built against
  all four ([[sources/medlock-2002-rite-method|Medlock et al. 2002]], pp. 1–2).
- [E] People value what they have made, rate it near expert work, and expect
  others to agree ([[sources/norton-2012-ikea-effect|Norton et al. 2012]],
  abstract; consumer objects, not designs, so the transfer is ours [S]).
- [P] Over months of work the designer loses the newcomer's view of the game;
  outside testers restore it
  ([[sources/fullerton-game-design-workshop|Fullerton]], 2e, pp. 2–3).
- [E][P] Practising designers replace a failing solution rather than defend it
  ([[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]],
  p. 15).

### What form of note moves a draft

- [E] (studio record, single arc) A note that gave the direction of change,
  the measured figure, the wanted range and a technique brought a pen's
  run-on rate into range; a one-sentence note left it at 63%
  ([[studio/lessons-from-the-witness-loop]] §1.4;
  [[studio/workshop-direction-process]] §4).
- [E] (studio record) Exact, located, mechanical repair notes (compiler errors
  with the offending lines quoted) brought all 18 local games to compile within
  five rounds; but the note did not carry the compiler's warnings, and 16 of 18
  rescued games still failed on dead ends
  ([[studio/d0-baseline-findings]] §4). A note fixes what it names and only
  that.
- [E] ScriptDoctor returns compiler errors and a solver's results (solvability,
  search effort, solution length) to the generating model as its feedback
  ([[sources/earle-2025-scriptdoctor|Earle et al. 2025]], p. 2).
- [E] A rulebook writer trained on diagnostic reports targeted the specific
  flaws named instead of rewriting wholesale
  ([[sources/li-2026-autobg|Li et al. 2026b]], p. 7). Designers said the critic
  surfaced flaws they would have missed (24 of 30), and complained of repeated
  phrasing across iterations (8 of 30) (p. 8).
- [T] One averaged critique is generic and unactionable; the same mechanic
  delights one kind of player and frustrates another, so feedback should be
  given per kind of player
  ([[sources/li-2026-meeplelm|Li et al. 2026a]], p. 2).
- [E] (studio record) Findings phrased as a spectator's behaviour drew concrete
  direction from the director; analytic critique drew abstract memoranda. A
  specific, contract-shaped patron note got all three struck promises mended;
  a vague complaint was refused
  ([[studio/lessons-from-the-witness-loop]] §1.7;
  [[studio/workshop-direction-process]] §3).

### Observation, not verdict and not prescription

- [P] What players do matters more than what they say, and people do not know
  why they do what they do
  ([[sources/ambinder-2009-valve-playtesting|Ambinder 2009]], s. 16, 24).
- [P] A tester's diagnosis of a problem is usually right even when the fix they
  propose is not ([[sources/level-design-book|Level Design Book]],
  *Playtesting*).
- [P] Listen without arguing; testers are not always right, but they are
  honest ([[sources/sigman-2005-paper-prototyping|Sigman 2005]], playtesting
  section).
- [E] (studio record) With a judge, the reasons and the list of tells are the
  useful output, not the score; requiring a judge to cite the passage it rests
  on curbs shared errors ([[studio/lessons-from-the-witness-loop]] §4).
- [E] General-model judges collapse onto safe high scores and under-report
  strong negative reactions ([[sources/li-2026-meeplelm|Li et al. 2026a]],
  p. 7). Behaviour, such as where a player stopped, resists that collapse (the
  source page's reading).
- [E] (field record) The Out of Bounds critic's fixes on paper did not show
  that players would discover them, and its hit rate could not be measured
  because its observations were never ruled against play
  ([[synthesis/out-of-bounds-process-retrospective]]). Its skin now attaches to
  each traced observation the play check that would confirm or retire it.

### Ranking and sequencing

- [P] Bin each issue by whether its cause is clear and whether the fix is
  quick: change now; start now and swap in; or gather more data first
  ([[sources/medlock-2002-rite-method|Medlock et al. 2002]], p. 2).
- [E] Fixes need checking: 6 of 36 changes needed a second fix, and errors rose
  for a while after early fixes because players got further into the material
  (same, p. 4).
- [P] A two-hour Half-Life session gave about 100 action items
  ([[sources/birdwell-1999-valve-cabal|Birdwell 1999]], "Pearls Before Swine"):
  raw volume is not a revision plan.
- [P] Fullerton's loop evaluates against the stated experience goals and then
  *prioritises* before changing
  ([[sources/fullerton-game-design-workshop|Fullerton]], 5e excerpt,
  "Iteration").
- [P] Give judges information in sequence, take individual judgements before
  any discussion, and fix a few separate assessments in advance, forming the
  overall view last ([[sources/kahneman-sibony-sunstein-2021-noise|Kahneman et
  al. 2021]], Ch. 8, 20, 25).
- [E] Seeing others' answers narrows the spread of answers without improving
  them, and raises confidence
  ([[sources/lorenz-2011-social-influence-wisdom-of-crowds|Lorenz et al. 2011]],
  Fig. 1–2; factual estimates, not taste).

### Framing the charge

- [E] (studio record) A revision charge framed as a list of problems produced
  gravity: both re-lays traded tone down, and a fresh commission written as
  wants, on better machinery, beat revision of the old conception
  ([[studio/workshop-direction-process]] §4;
  [[studio/lessons-from-the-witness-loop]] §1.9).
- [E] (studio record) Naming an unwanted behaviour in an instruction brought
  that behaviour out (§1.1 of the same page).
- [E] (studio record) A fix grounded correctly but scoped too widely spread to
  another context and made two items worse (§1.10).
- [E] (studio record) An obedient writer met its checks by cutting content (a
  crowd the director had ordered), and a promise ledger was met by striking
  promises (§6). Feedback that can be satisfied by subtraction will be.
- [E] (studio record) Asked to report on every scene, simulated spectators
  filled every column; saying that an empty list is a true answer
  de-saturated them (§4).

### Getting findings across the wall

- [T] The designer never sees the instruments' wording; findings arrive as
  observations of play, such as how many players quit at a named place
  ([[studio/integrity-rules-for-the-author]], G3).
- [T] A counted model steers behaviour towards what it counts, sometimes
  against what was meant ([[sources/knaving-bjork-designing-for-fun|Knaving &
  Björk 2013]], p. 132). This is the reason for the wall; see
  [[concepts/proxy-scoring-and-gaming-the-system]].
- [E] (studio record) Telling the director the expected scene length in his
  own idiom moved his briefs from about 40 lines to about 140
  ([[studio/lessons-from-the-witness-loop]] §1.6). The page's transfer: give
  the Author the targets *its own brief declared*, never an instrument's.
- [P] (studio practice) Refusals are recorded as decisions and never sent on
  to the writer, and the writer rewrites only the units named
  ([[studio/workshop-direction-process]] §2, step 6).

## Variants and contradictions

> [!contradiction] A figure and a range, or no numbers at all?
> The workshop's clearest result is that a note moves a draft when it carries
> the measured figure and the wanted range (§1.4). The Goodhart wall forbids
> giving the Author an instrument's thresholds (G3). The two meet only where
> the range is the Author's *own*: a length, a pattern or a curve the brief
> declared. Ranges the instruments set stay on their side. Whether that
> restriction costs the Author the gain the workshop saw is untested [S].

> [!contradiction] Name the technique, or leave the fix to the designer?
> The four-part note includes a technique (§1.4), and AutoBG's writer improves
> on diagnostic reports (Li et al. 2026b, p. 7). The Level Design Book and
> Valve treat a tester's fix as a clue, not an instruction, and the critic's
> skin leaves the fix to the author. Our reading [S]: an observer reports what
> happened; a technique may be offered only by a seat with craft standing, as
> one option, and the designer chooses.

> [!contradiction] Problems or wants?
> Every source here reports problems, and a critic's job is to find them. Yet
> a charge written as a list of problems lowered tone at each pass, and a
> charge written as wants did better (§1.9). Findings can be problems; the
> *revision charge* the designer writes from them should be wants.

> [!contradiction] Critique the text, or check the play?
> AutoBG's text critic converged in about 1.3 rounds (p. 7), but never played
> (p. 9). The Out of Bounds critic's paper fixes did not show discoverability,
> and the d0 repair loop made every game compile while 16 of 18 stayed
> unplayable. A reading critic can find what to check; only play shows whether
> a fix worked.

> [!question] Is feedback form measured anywhere outside the studio?
> The strongest evidence on note form is one workshop arc and one repair
> experiment, both on generated drama or ink. The vault has no ingested source
> from writing pedagogy or design critique on feedback form (for example the
> research on formative feedback and on design critique sessions), and none on
> how game teams triage playtest findings beyond RITE. Ingest candidates.

## The studio

> [!studio] Open decision B6 and milestone G5
> The studio has to decide what a repair note gives the pen: the next layer is
> compiler warnings and the exhaustive walk's hard failures, and the workshop
> precedent is direction, figure, range and technique
> ([[studio/open-decisions-and-next-steps]] §B6). G5's reading pass needs
> revision-brief guidance: a fresh commission over a re-lay, a guarded ending,
> and asking what plays last (§C). This page is the grounding for both.

> [!studio] The critic's report shape
> The Author Studio's critic (`authoring/skins/critic.md`, v2) reports to the
> author side as located observations only: place, what a player would meet,
> the evidence, whether the player could continue, its confidence, and for
> traced or inferred items the play check that would settle it; ordered by
> whether play can continue, then by how many routes it touches; fixes left to
> the author. Its calibration record stays on the instrument side.

> [!studio] **Confirmed on paper, still wrong in play** ([[field-reports/out-of-bounds-2026-10-29-openings-are-found-not-repaired]]).
> [E], small, agent players. Bears out "critique the text, or check the play?"
> above. Two Out of Bounds designs went through two revision rounds the critic
> largely confirmed as made; at the next play the opening was still hard to
> enter, and some rules confirmed as settled went wrong in a new form. The
> critic's observations about who the opening reaches were the ones play bore
> out most often.

> [!studio] **The reviser's own account over-claims** ([[field-reports/out-of-bounds-2026-10-29-revision-claims-need-a-second-reader]]).
> [P]. In four Out of Bounds revision passes the author seat counted more of
> the critique fixed than a blind second reader confirmed (about twice as many
> in the first round), and one narrow pass made unasked changes that broke a
> law of the design. Uptake has to be read by someone other than the reviser.

## Related

[[concepts/iterative-design]] · [[concepts/playtesting]] ·
[[concepts/direction-and-stakeholders]] ·
[[concepts/proxy-scoring-and-gaming-the-system]] ·
[[concepts/judge-reliability]] · [[concepts/independence-of-judges]] ·
[[concepts/llm-playtesters]] · [[concepts/persona-simulation]] ·
[[concepts/compile-vs-correctness]] · [[concepts/generate-and-test]] ·
[[concepts/fresh-testers]] · [[concepts/homogenisation-and-house-style]] ·
[[frameworks/rite-method]] · [[frameworks/balancing-permanence-and-change]] ·
[[studio/lessons-from-the-witness-loop]] · [[studio/workshop-direction-process]] ·
[[studio/integrity-rules-for-the-author]]

## Use

### Author side

- Read each note for two things: where it happened, and what the player did or
  met there. Find the cause in the design before choosing a fix.
- Treat any fix that comes with a note as a clue to the cause. The decision on
  what to change is yours.
- Take first what stops a player going on, then what touches the most of the
  game, then the rest.
- Answer every note on the record: mend it, or decline it with a reason. A
  reasoned decline is a decision, not a failure.
- Change now what you can both explain and repair. For anything else, ask for
  the play that would settle it before touching the design.
- Write the next draft's charge as what it should do and give the player, not
  as a list of what was wrong. When the changes would undo the conception,
  start a fresh draft from the improved plan, carrying the lessons and not the
  old text.
- Meet a note by reshaping, never by cutting what the unit is for. If a note
  can only be met by losing content, say so.
- Keep each fix to the place it was found, then reread the neighbouring units
  to see what it disturbed.
- Hold the work to your own declared aims (the pattern, the shape of the
  intensity, the length, the final beat), and compare play against them
  yourself.
- Expect to like your own draft more than a stranger will; let what players
  did outweigh how the draft reads to you.
- Change one thing per pass where you can, and check each fix in the next play.

### Instrument side

- **One finding, one note:** location; what the player did or met; the
  evidence (trace step, log line, transcript reference); whether play could go
  on; confidence (traced, inferred or speculative); and the play check that
  would confirm or retire it.
- **Report behaviour and counts** (our example: four of five players stopped
  at the ferry),
  never grades, scale points, construct names, rubric headings, persona
  descriptions or cut-offs.
- **Rank** by blocking first, then by reach across routes or players.
- **Keep observation and proposal apart.** Offer no fix by default; where a
  fix is offered, mark it as one option.
- **Translate targets** into the brief's own declared terms before they cross;
  instrument-set ranges never cross.
- **Allow nothing to report** as a valid answer, so seats do not fill columns.
- **Report what was lost** beside what was fixed: content size kept, promises
  struck as well as landed.
- **Collect independently,** in sequence, before any aggregation, and keep
  per-kind-of-player findings beside any summary.
- **Patron notes go in verbatim** and before instrument findings.
- **Calibrate the reporter:** log each finding against what its play check
  showed and Colin's later ruling; report hit rate, uptake (mended, declined,
  ignored) and re-fix rate per version.
