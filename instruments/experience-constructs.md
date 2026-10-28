---
title: Experience constructs (questionnaires, headings and their validity)
type: instrument
status: draft
domains: [evaluation, playtesting, motivation]
operationalises: ["[[concepts/questionnaire-validity]]", "[[concepts/player-experience-measurement]]", "[[concepts/flow]]", "[[concepts/immersion-and-presence]]", "[[concepts/narrative-transportation]]", "[[concepts/agency]]", "[[frameworks/pens-and-sdt-in-games]]", "[[frameworks/gameflow]]", "[[frameworks/play-and-hep-heuristics]]", "[[frameworks/bartle-and-player-typologies]]"]
studio_status: candidate
tags: [psychometrics, geq, pens, imi, pxi, gameflow, narrative-engagement, immersion, flow, self-report, llm-self-report, rubric-headings, E5]
sources: ["[[sources/law-2018-geq-systematic-review]]", "[[sources/johnson-2018-pens-geq-validation]]", "[[sources/ryan-rigby-przybylski-2006-motivational-pull]]", "[[sources/abeele-2020-player-experience-inventory]]", "[[sources/sweetser-wyeth-2005-gameflow]]", "[[sources/desurvire-2004-hep-heuristics]]", "[[sources/busselle-bilandzic-2009-narrative-engagement]]", "[[sources/jennett-2008-immersion]]", "[[sources/caroux-pujol-2023-meta-analysis-design-choices]]", "[[sources/lu-2026-narrative-and-sdt]]", "[[sources/fendt-2012-illusion-of-agency]]", "[[sources/iten-meaningful-choices]]", "[[sources/busch-2016-player-type-models-validation]]", "[[sources/hamari-tuunanen-2014-player-types]]", "[[sources/li-2026-meeplelm]]", "[[sources/chiu-2022-real-life-escape-room]]", "[[sources/lomas-2013-optimizing-challenge-educational-game]]", "[[sources/lomas-2017-is-difficulty-overrated]]", "[[sources/oudeyer-kaplan-2007-typology-intrinsic-motivation]]", "[[sources/tolkien-1947-on-fairy-stories]]", "[[sources/costikyan-2013-uncertainty-in-games]]"]
compiled_from: ["[[concepts/questionnaire-validity]]", "[[concepts/player-experience-measurement]]", "[[concepts/flow]]", "[[concepts/immersion-and-presence]]", "[[concepts/narrative-transportation]]", "[[frameworks/pens-and-sdt-in-games]]", "[[frameworks/gameflow]]", "[[frameworks/play-and-hep-heuristics]]", "[[studio/lessons-from-the-witness-loop]]", "[[concepts/learning-progress]]", "[[concepts/world-consistency-and-secondary-belief]]"]
created: 2026-10-08
updated: 2026-10-28
---

# Experience constructs

> [!warning] Instrument side only
> Construct names, item wording and any heading built from them stay here.
> The Author meets the underlying craft (give the player a reason they can
> hold; answer every action) on concept pages' Author side, in other words.

**What this page is for.** Every house report form and judge rubric the studio
writes is itself a new, unvalidated questionnaire
([[concepts/questionnaire-validity]]). This page says which named player-
experience constructs from the literature can be borrowed, for which seat, and
on what evidence:

- **E5 (human sessions)**: real self-report from Colin, and later from players
  on the Narratives site (G8).
- **The house (E3)**: LLM persona self-report.
- **Judges (E4)**: a reader assessing a transcript, not reporting an
  experience.

**Status.** The spec names none of these as instruments except "GameFlow
headings rewritten" for E4. Everything else here is a candidate.

## 1. Construct by construct

| Construct (scale) | Validation status | E5 (human) | House item | Judge heading |
|---|---|---|---|---|
| **GEQ** (all seven components) | never peer-reviewed; item count changed 42→33 unexplained; 47 of 73 papers did not report item count; **seven-factor structure not recovered** in N = 633: tension and negative affect merged, challenge weak, flow shrank to time loss; positive affect and immersion held, competence acceptable; authors advise against use as is [E] (Law et al. 2018, pp. 1, 6–10). Independent N = 571: five factors, eight items removed [E] (Johnson et al. 2018). Flow subscale unreliable in a real escape room, α = .43 [E] (Chiu 2022, pp. 217, 223) | **no** as a scale; positive affect and immersion subscales only, if any | no | no |
| **Tension / challenge / negative affect** as separate things | collapsed into one factor in two samples [E] | only as one combined strain item | no | no |
| **PENS** (autonomy, competence, relatedness, presence, intuitive controls) | largely supported in N = 571, with competence and controls merging and three items dropped [E] (Johnson et al. 2018); founding studies predicted preference for future play [E] (Ryan et al. 2006); commercial provenance, items not published in the founding paper | **yes**, per need, if items can be obtained under licence; treat competence and controls as one for practised players | headings only, as labels for behaviour items | autonomy and competence are experiences, not script properties: no |
| **Presence** (PENS subscale; spatial, social) | rose with felt autonomy, competence and intuitive controls [E] (Ryan et al. 2006, pp. 352, 361); headset plus motion control raised it strongly (second-hand [M]), yet headsets showed no pooled enjoyment gain, *g* = 0.00, k = 3, wide interval [M] (Caroux & Pujol 2023, pp. 5, 16): presence and enjoyment come apart (suggestive; the contrasts differ) | yes, on its own scale, never as a stand-in for enjoyment or immersion | no | no (needs players) |
| **IMI Interest/Enjoyment** | the most used standardised enjoyment measure: 19 of 70 experiments [E] (Caroux & Pujol 2023, pp. 9–10); two of the 70 measured enjoyment with flow-scale items (p. 10) | **yes**, for enjoyment; never an enjoyment measure built from flow items | no | no |
| **PXI** (five functional, five psychosocial) | ten-construct structure held across five studies, N = 529, with invariance tests [E]; criterion validity only against other questionnaires (including PENS); invariance failed between immediate and delayed recall; **no narrative construct** (Abeele et al. 2020, pp. 6–11) | functional constructs (clarity of goals and rules, feedback) usable; administer immediately, not from recall | no | the clarity and feedback constructs map onto judge-safe headings |
| **GameFlow** (eight elements) | one expert review of two games, ranking known beforehand; no inter-rater reliability; explanatory, not predictive (Sweetser & Wyeth 2005, pp. 11, 19, 22) | no | no | **goal clarity and feedback only**; the authors say pacing, skill fit and immersion need players (p. 22) |
| **HEP / PLAY** heuristics | face validity; on one mock-up HEP found more issues than four think-aloud sessions, with large overlap [E] (Desurvire et al. 2004, p. 1510); no predictive validity | no | no | a structure-and-clarity screen on early drafts; measure overlap with house |
| **Narrative engagement** (four dimensions) | validated on film and television viewers (abstract only); **no choice or agency dimension** (Busselle & Bilandzic 2009) | yes, paired with an agency item | **understanding only**: the persona's summary of the story so far, checked against game state | no |
| **Transportation** | in narrative games, transportation, narrative engagement and enjoyment barely separate in self-report [E] (Lu & Moller 2026, p. 503); strengthened by transportability, need for affect and prior knowledge, need for cognition inconclusive (p. 504, as reported) | one absorption measure, not both, and never counted as an independent confirmation of enjoyment; record the moderators beside it | no | no |
| **Immersion** (Jennett et al.) | five factors under a strong general factor, n = 244: sub-scores mostly measure one thing; behavioural correlates (slower return to a real task, narrowing gaze); immersion can include anxiety [E] (pp. 26–27, 32–33) | yes, as **one** dimension | **no**: the behavioural proxies have no persona equivalent | no (expert review cannot judge it) |
| **Flow** | theorised as a rich state; the most used subscale measures time loss only [E] (Law, p. 8), and failed in search-heavy play (Chiu, above); flow needs a challenge-skill balance, enjoyment does not [T] (Caroux & Pujol, p. 3); time played rose as an educational game got easier, with no inverted U [E] (Lomas et al. 2013, pp. 92–96), so time played is not flow; read computationally as competence still rising, with no fixed right difficulty [T] (Oudeyer & Kaplan 2007); much IF aims at reflection or unease [S]; puzzle and strategy play are partly made of deliberate breaks in flow, a new kind of problem or a plan undone that makes the player stop and think [P] (Costikyan 2013, pp. 25–26, 62), against GameFlow's flow as the target | not as a target for IF; never from a single time-loss item; drop items about forgetting the surroundings for exploration or search play | no self-report; a trace proxy only (long stretches with no backtracking, re-reading or confusion), read per stretch: a break at a jolt the brief or unit intent declares is not a defect unless play stalls or stops after it; players set on staying absorbed may resist such halts (p. 91), so log quits next to declared jolts apart from other quits | no |
| **Felt agency** (Murray-derived items, Fendt et al.) | one study, six choices, self-report; the **counterfactual item** (would the story have differed?) was the only one that separated branching from acknowledged linearity (p ≈ .03) [E] | **yes**, with the counterfactual item reported on its own | as a debrief question only, unvalidated | no |
| **Appreciation** (reflective, moved response) vs enjoyment | moral, social and consequential choices raised appreciation [E] (Iten et al. 2018, abstract only) | yes, kept apart from enjoyment | no | no |
| **Player-type scales** (Bartle, BrainHex) | BrainHex psychometrics need improvement [E] (Busch et al. 2016, abstract); types used as boxes when they should be scales [T] (Hamari & Tuunanen 2014) | as moderators only | they define **persona profiles**, not outcomes | no |

## 2. Why LLM self-report on these is unvalidated

No source validates **any** of these constructs for LLM-generated
self-report. The failure modes have already arrived in the studio's own
history:

- **Acquiescence (demand inflation).** Asked per scene, personas filled every
  column ("restless" at 98–100%) until an empty answer was allowed
  ([[studio/lessons-from-the-witness-loop]] §4).
- **Reliability between items meant to agree.** A persona laughed in 14 of 15
  scenes, then reported no wit: two channels that never met.
- **Positivity bias.** General models collapse to safe high scores and miss the
  negative tail of polarised reception [E] (MeepleLM, p. 7).
- **Wrong persona kind.** General models simulate systems-minded players
  reasonably and fail on experience-driven ones [E] (MeepleLM, p. 43); IF
  experience constructs are about exactly those players.
- **No body.** Immersion and fear have behavioural and physiological correlates
  in humans (task-return latency, gaze, heart rate); personas have none.

**Rule for the house.** Constructs may name **behaviour-anchored items**
(would-continue, quit reason, skipped text, signs of skimming such as very
short dwell or rapid choices, a story summary checked against game state, the
counterfactual question at debrief). They are never
administered as multi-item scales, never averaged into scale scores, and no
factor structure is assumed. Any borrowed human construct applied to persona
self-report stays unvalidated until it tracks Colin's E5 verdicts.

## 3. Rules for any form or rubric the studio writes

- Record exact item wording and version with every result; changing an item
  makes a new instrument with a new name.
- Allow "none" or an empty list on every item.
- Check that dimensions separate before trusting them
  ([[outputs/instrument-candidates/ic008-dimension-separation-check]]).
- Compute related items from one continuous log, and check they agree.
- Sample at several points in a run, not only at the end (Caroux & Pujol,
  pp. 19–20).
- Never let a rater rate a game it chose or already favours: favourite-game
  recall inflates positive scales and floors negative ones (Johnson et al.,
  p. 19).
- Check every rate's denominator is comparable across the games compared.
- Prefer behavioural anchors (quit point, would-continue, retries) to scalar
  feelings; continued-play intention and quit depth were the founding PENS
  studies' outcome too.
- Where a test varies difficulty, run it both assigned and player-chosen: the
  preferred level differed between the two (Lomas et al. 2017, abstract only).
  Log success per kind of task over time and report its slope apart from its
  level; they predict different things ([[concepts/learning-progress]]).
- Beside any presence or transportation result, log the world-rule breaches on
  that run (the continuity gate's list, and remarks that a rule looked like a
  bug). Whether a breach lowers measured presence is untested, and no construct
  for it is ingested (Tolkien [T] only;
  [[concepts/world-consistency-and-secondary-belief]]).

## 4. E5 with one human

While Colin is the only human player, scales are not scales: an N of 1 has no
factor structure and no reliability estimate. For now, E5 is best recorded as
**pairwise verdicts** between versions, **quit points and reasons**, the
**counterfactual question** per significant choice, and free notes, logged as
data in `projects/` ([[studio/lessons-from-the-witness-loop]] §5). The
validated scales above (PENS per need, presence on its own, IMI
Interest/Enjoyment, Jennett's immersion as one dimension, narrative engagement
with an agency item) become useful when G8 brings more players; record each
player's transportability, need for affect and familiarity with the setting
then, so divided reactions can be explained.

## Concepts operationalised

[[concepts/questionnaire-validity]] · [[concepts/player-experience-measurement]] ·
[[concepts/flow]] · [[concepts/immersion-and-presence]] ·
[[concepts/narrative-transportation]] · [[concepts/agency]] (felt sense) ·
[[frameworks/pens-and-sdt-in-games]] · [[frameworks/gameflow]] ·
[[frameworks/play-and-hep-heuristics]] · [[frameworks/bartle-and-player-typologies]]
