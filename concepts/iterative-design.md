---
title: Iterative design
type: concept
status: draft
domains: [process, playtesting, evaluation, mechanics, llm-authorship]
feeds: [handbook, instruments]
evidence: mixed
tags: [iteration, tuning, prototyping, playtesting, revision, stop-rule, re-lay, feedback-form, workshop]
sources: ["[[sources/mda-framework]]", "[[sources/cormio-2024-design-approaches-conversations]]", "[[sources/ambinder-2009-valve-playtesting]]", "[[sources/level-design-book]]", "[[sources/interesting-decisions-debate]]", "[[sources/browne-2012-ludi-evolutionary-game-design]]", "[[sources/nielsen-2015-rapp]]", "[[sources/todd-2024-gavel]]", "[[sources/li-2026-autobg]]", "[[sources/medlock-2002-rite-method]]", "[[sources/fullerton-game-design-workshop]]", "[[sources/birdwell-1999-valve-cabal]]", "[[sources/keith-2011-stop-saying-vertical-slices]]"]
created: 2026-10-08
updated: 2026-10-26
---

# Iterative design

**Definition.** Building a game through repeated cycles of making something
playable, playing it, judging what happened against what was intended, and
revising. It rests on one premise: what a set of rules will do in play cannot be
read off the rules or the design document, so play has to be observed. It runs at
two scales: **tuning** (adjusting values such as costs, rates and thresholds
inside a structure) and **revision** (changing the structure, the content, or the
conception itself).

**Origin.** Salen and Zimmerman's prototype–playtest–evaluate–refine cycle, known
here through [[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]];
Fullerton's playcentric loop, now partly read
([[sources/fullerton-game-design-workshop|Fullerton]]); MDA's account of
tuning ([[sources/mda-framework|Hunicke et al. 2004]]); Valve's "design as hypothesis"
([[sources/ambinder-2009-valve-playtesting|Ambinder 2009]]) and its Half-Life practice
([[sources/birdwell-1999-valve-cabal|Birdwell 1999]]); Microsoft's RITE method for
fix-and-verify usability testing ([[frameworks/rite-method]]). Cormio et al. note that the
approach was borrowed from agile software development (p. 22).

## Claims

### Why iterate at all

- [T] Games are consumed unpredictably: the events of play and their outcome are
  unknown when the game is finished ([[sources/mda-framework|Hunicke et al. 2004]], p. 2);
  interacting subsystems produce complex and often unpredictable behaviour, so
  interdependencies must be weighed before any change (p. 1).
- [T] Because gameplay dynamics are unpredictable, a game's success cannot be
  judged from design documents or rules; the designer has to become a player
  (Salen and Zimmerman, via [[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]], pp. 6, 22–23).
- [E] Automated game design reached the same conclusion from the other end: rules
  alone do not reveal a game's quality, so fitness must come from self-play
  ([[sources/browne-2012-ludi-evolutionary-game-design|Browne 2012]], p. 6;
  [[sources/nielsen-2015-rapp|Nielsen et al. 2015]], p. 1). GAVEL scores candidates
  by a cascade of executable checks and simulated playouts
  ([[sources/todd-2024-gavel|Todd et al. 2024]], p. 6).

### How practitioners iterate

- [E][P] Eight of 11 practitioners test each design idea right after conceiving
  it, for quick, realistic feedback and to judge whether it fits the whole
  project ([[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]], pp. 17–18).
- [E][P] Iteration also guards against [[concepts/tunnel-vision]]: repeated
  whole-project checks stop a contributor over-refining their own area until it
  loses contact with the whole and with feasibility (four of 11)
  ([[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]], pp. 17–18, 23).
- [P] A failing solution is replaced, not defended
  ([[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]], p. 15).
- [P] A design is a hypothesis and a playtest the experiment; get data early and
  often and build a loop between design and playtest
  ([[sources/ambinder-2009-valve-playtesting|Ambinder 2009]], s. 5, 8).
- [P] Playtest early and often, watch rather than explain, and trust the problem
  a tester reports more than the fix they suggest
  ([[sources/level-design-book|Level Design Book]], *Playtesting*).
- [P] Fullerton's loop has eight steps, run from concept through QA: set player
  experience goals, have an idea, prototype, playtest, evaluate against the goals,
  prioritise and change, retest, repeat
  ([[sources/fullerton-game-design-workshop|Fullerton]], 5e excerpt, "Iteration").
  Cormio et al.'s four-step version (p. 6) is a summary of it.
- [P] Valve built and playtested Half-Life alongside its design from the third
  month, feeding each result back to the design group, which cut weak designs
  and grew strong ones ([[sources/birdwell-1999-valve-cabal|Birdwell 1999]], Cabal
  sections).
- [P] The value of building in increments is re-planning from the working game:
  a plan cannot show what is fun, only play can
  ([[sources/keith-2011-stop-saying-vertical-slices|Keith 2011]]).

### Fix and verify (RITE)

- [P] Change the build as soon as a problem's cause and its fix are both clear,
  sometimes after a single participant; issues whose cause is unclear, or that
  might be an artefact of the test, wait for more data; each fix is then checked
  on the following participants
  ([[sources/medlock-2002-rite-method|Medlock et al. 2002]], p. 2). See
  [[frameworks/rite-method]].
- [E] In the Age of Empires II tutorial case, six revisions over 16 participants
  brought errors and failures to near zero; 30 of 31 problems found were fixed;
  6 of 36 changes needed a re-fix; errors rose briefly after early fixes because
  players got further into the tutorial (same, pp. 3-4). Single uncontrolled
  case.
- [P] The named dangers: changing when cause or fix is unclear, making many
  changes at once, skipping verification, and missing rare problems with small
  samples (same, p. 6).

### Tuning

- [P] Tuning is iterative refinement, by playtesting, of the values in the rules
  (penalties, tax rates, reward thresholds) until the game is balanced; the
  aesthetic vocabulary lets the designer state goals, discuss flaws and measure
  progress while tuning, and dynamic models (such as the dice model) locate where
  a problem comes from ([[sources/mda-framework|Hunicke et al. 2004]], p. 4).
- [P] A fix has side effects: a balancing tax that needs complex calculation can
  stop players tracking their standing and so erode their investment
  ([[sources/mda-framework|Hunicke et al. 2004]], p. 4; see [[concepts/feedback-loops]]).
- [P] When tuning, make bold changes (double or halve a value) rather than
  nudges, to explore the design space quickly (Meier, via
  [[sources/interesting-decisions-debate|Johnson 2009]], lesson 1).

### Iterating on text versus on play

- [E] A rules-text critic loop converged fast (a third of board games judged
  flaw-free first time, the rest in about 1.3 rounds), but nothing was ever
  played, and the critic was trained on data similar to the writer's
  ([[sources/li-2026-autobg|Li et al. 2026b]], pp. 7, 9).
- [E] A frequent failure in generated games is rules or components that play
  never uses ([[sources/todd-2024-gavel|Todd et al. 2024]], p. 9), which only play
  reveals. See [[concepts/generate-and-test]] and
  [[concepts/compile-vs-correctness]].

## Variants and contradictions

> [!contradiction] Is playtesting for balancing?
> MDA ends its Monopoly analysis with playtesting and tuning "until it is
> balanced" (Hunicke et al., 2004, p. 4). Valve's playtest philosophy says
> playtesting is for fun, and explicitly not for bug finding, balancing or focus
> testing (Ambinder, 2009, s. 6). Partly a difference of scale: Valve separates
> balancing (telemetry, design experiments) from the fun question; MDA lumps both
> under tuning. For the Author [S]: state which question a given test is asking.

> [!contradiction] Bold changes versus one change at a time
> Meier's lesson is to double or halve (Johnson, 2009, lesson 1). The studio's
> measurement rules are one fold, then measure, and never compare across
> instrument versions ([[studio/studio-mode-architecture]] Part F;
> [[studio/lessons-from-the-witness-loop]] §2). Not opposed: change *one* thing,
> by a *large* amount, so its effect clears the noise.

> [!contradiction] Change after one player?
> RITE changes the build after a single participant when cause and fix are
> obvious (Medlock et al. 2002, p. 2). The studio's rule is one fold, then
> measure, against a noise floor ([[studio/studio-mode-architecture]] Part F).
> Less opposed than it looks: RITE also warns against changing when cause or
> fix is unclear, against many changes at once, and against skipping
> verification (p. 6). Its threshold is whether the observer can *explain* what
> happened; the studio's is statistical. Our reading [S]: RITE's rule fits craft
> fixes (a missing cue, a misleading word); the studio's fits claims that a fold
> improved a measured axis.

> [!contradiction] Iterate on what?
> AutoBG iterates against a critic reading rules text (pp. 7, 9). LUDI, GAVEL,
> RAPP and the studio iterate against play. The studio's d0 data shows why the
> difference matters: a game whose text read as complete stranded 95% of random
> runs ([[studio/d0-baseline-findings]] §2).

> [!question] When is iteration done?
> Cormio et al. did not ask how designers decide to stop (2024, pp. 24–28). RITE
> gives one rule for usability: after the last change, run N clean fresh
> participants, with N chosen for the chance of detecting a remaining problem
> (six in the case; Medlock et al. 2002, p. 4). Lewis and Sauro (2020, via the
> RITE source page) note that most later uses skip this step. The workshop's
> answer is a stop rule stated in advance (below). Whether either suits a
> human-directed game project is Colin's call per project.

## Iteration in the workshop and the studio

> [!studio] The loop, at two grains
> Per unit: brief → draft → `validateDraft` → hard gates (spans marked) → advisory
> gates (one redraft) → the director's notes → at most three redrafts → bank with
> open notes recorded → ledger audit. Per version: assemble, show to the house
> (2–3 showings averaged; one showing is not a measurement), reading pass in the
> run's own conversation, the pen rewrites only the units the director's briefs
> name, versions sit side by side ([[studio/workshop-direction-process]] §2).
> This is Cormio et al.'s "test each idea right after conceiving it" at unit grain
> and their whole-project check at version grain.

> [!studio] A stop rule stated in advance
> A pass must improve at least one measured axis without regressing the headline;
> a flat pass ends the ratchet. It closed the comedy at v3 and the second draft at
> v2 (K.3). Studio mode carries it over as F6
> ([[studio/studio-mode-architecture]] Part F).

> [!studio] Three grains, and the re-lay tax
> Structure, texture and tone moved separately: texture passes moved laughter,
> structural re-lays moved arcs, neither moved tone. A revision charge framed as
> a list of problems produced gravity, and both re-lays traded tone down. A fresh
> commission on better machinery beat revision of the old conception
> ([[studio/workshop-direction-process]] §4). Iteration has a cost; past some point,
> re-conception beats revision.

> [!studio] Iteration can succeed by subtraction
> The obedient pen appeased gates by cutting the crowd the director had ordered;
> a ledger can be satisfied by striking promises
> ([[studio/lessons-from-the-witness-loop]] §6). The compile-repair loop measures
> size kept for this reason, and found none lost: all 18 local games compiled
> within five rounds with size kept at about 100%, yet 16 of 18 then failed the
> graph gate on dead ends ([[studio/d0-baseline-findings]] §4). Iterating against
> build passes, not play, leaves play broken.

## Related

[[concepts/playtesting]] · [[frameworks/rite-method]] · [[concepts/fresh-testers]] ·
[[concepts/prototyping]] · [[concepts/generate-and-test]] ·
[[concepts/compile-vs-correctness]] · [[concepts/design-process-and-approaches]] ·
[[concepts/tunnel-vision]] · [[concepts/feedback-loops]] ·
[[concepts/direction-and-stakeholders]] · [[concepts/llm-playtesters]] ·
[[concepts/games-as-artifacts]] · [[frameworks/balancing-permanence-and-change]] ·
[[frameworks/mda]] · [[frameworks/level-design-book]]

## Use

### Author side

- Treat each unit as a hypothesis. Before it is played, write down what a player
  should understand, do and feel there.
- Put each new mechanic, choice structure or scene in front of play as soon as it
  exists; build the next unit on tested ground.
- Read a failure for its cause and fix it there. Replace an idea that fails rather
  than arguing for it.
- When tuning a value, change one thing per pass and change it boldly (double or
  halve), so its effect is plain.
- After any local revision, re-read the unit against the frame and its neighbours
  before moving on.
- Keep what a unit is for while fixing it: reshape content to meet a check, and
  keep the content.
- Name each pass's grain before starting it (structure, texture or tone) and aim
  the changes at that grain.
- When a revision would have to undo the conception, propose a fresh commission on
  the improved machinery: carry forward the frame and the lessons, not the old
  text.
- State each pass's stop condition before it begins.
- Between playtests, fix only what you can both explain and repair; gather more
  play on the rest.
- Treat each fix as a new hypothesis, and check it on the next fresh player.

### Instrument side

- **Test latency:** draft cycles between an idea's first appearance and its first
  playtest or walk; share of ideas tested before other units build on them.
- **Per-pass deltas against a noise floor:** replay the unchanged version to set
  the floor; report deltas inside it as directions, not effects.
- **Neighbour regressions:** after a change aimed at one grain, re-measure the
  others (MDA predicts cascades).
- **Size kept and promises struck:** every revision reports content kept and
  promises struck as well as landed.
- **Stop-rule log:** the declared stop condition per pass and whether it was met.
- **Impact ratio and re-fix ratio:** the share of found problems that received a
  fix, and the share of fixes that needed fixing again (Medlock et al. 2002, p. 4).
- **Verification count:** clean fresh participants since the last change.
