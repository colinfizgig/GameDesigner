---
title: Challenge and difficulty
type: concept
status: draft
domains: [mechanics, motivation, aesthetics, evaluation, playtesting]
feeds: [handbook, instruments]
evidence: mixed
tags: [challenge, difficulty, dynamic-difficulty-adjustment, dda, skill-fit, inverted-u, flow, failure, teach-test-twist, meta-analysis, null-results]
sources: ["[[sources/caroux-pujol-2023-meta-analysis-design-choices]]", "[[sources/mda-framework]]", "[[sources/sweetser-wyeth-2005-gameflow]]", "[[sources/knaving-bjork-designing-for-fun]]", "[[sources/lu-2026-narrative-and-sdt]]", "[[sources/jennett-2008-immersion]]", "[[sources/johnson-2018-pens-geq-validation]]", "[[sources/law-2018-geq-systematic-review]]", "[[sources/andersen-2020-playing-with-fear]]", "[[sources/perron-2012-silent-hill-terror-engine]]", "[[sources/interesting-decisions-debate]]", "[[sources/choice-of-games-design-articles]]", "[[sources/failbetter-kennedy-qbn-resource-narrative]]", "[[sources/desurvire-2004-hep-heuristics]]", "[[sources/level-design-book]]", "[[sources/xiao-yang-2024-llm-difficulty-testers]]", "[[sources/nielsen-2015-rapp]]", "[[sources/haahr-2023-lovecraftian-horror-story-driven-games]]", "[[sources/automaton-2024-kotake-platform-8-interview]]", "[[sources/chiu-2022-real-life-escape-room]]", "[[sources/veldkamp-2020-escape-education]]", "[[sources/gilbert-1989-why-adventure-games-suck]]", "[[sources/elumir-2018-2019-escape-room-puzzle-design]]", "[[sources/lazzaro-2004-why-we-play-games]]"]
created: 2026-10-08
updated: 2026-10-26
---

# Challenge and difficulty

## Definition

**Challenge** is what the game demands of the player relative to what the
player can do: skill, knowledge, judgement, nerve. **Difficulty** is the
setting of that demand. Caroux & Pujol's review distinguishes three ways of
setting it: a fixed level (easier or harder), dynamic difficulty adjustment
(DDA, which adapts during play to performance or to the player's affective
state), and letting the player choose the level
([[sources/caroux-pujol-2023-meta-analysis-design-choices|Caroux & Pujol 2023]],
pp. 11–12).

In choice-based IF, challenge is mostly not dexterity. It is deduction
(reading the situation well enough to choose well), resource pressure,
withheld information, and the cost of a wrong choice. The concept travels,
but its levers change [S].

Challenge is also one of MDA's eight aesthetics, game as obstacle course
([[sources/mda-framework|Hunicke et al. 2004]], p. 2): an experience a piece may
or may not be for, not a property every game must maximise. See
[[concepts/aesthetics-of-play]].

## Origin

Two lines meet here. Flow theory (Csikszentmihalyi), carried into games by
GameFlow, makes a challenge that matches skill a precondition of absorbed
play ([[sources/sweetser-wyeth-2005-gameflow|Sweetser & Wyeth 2005]], p. 3;
see [[concepts/flow]], [[frameworks/gameflow]]). Design practice (MDA, the
"interesting decisions" tradition, level design) treats challenge as one
target among several, produced by dynamics and tuned in play.

## Claims

### Challenge as a designed dynamic

- [P] Challenge is produced by dynamics such as time pressure and opponent
  play ([[sources/mda-framework|Hunicke et al. 2004]], p. 3).
- [P] Where Challenge ranks depends on audience and target: for young
  children exploration and discovery come first; in a stealth game, opponents
  should signal threat while the system still promotes the player's overall
  success, and challenge shades toward submission (pp. 4–5).
- [P] A player who sees no clear win condition, or believes they cannot win,
  loses interest (p. 3). Runaway leaders kill both tension and agency for the
  rest (p. 3). See [[concepts/feedback-loops]].
- [P] An interesting decision has consequences that matter, enough foresight
  to reason with, and no dominant option; too many options cause analysis
  paralysis ([[sources/interesting-decisions-debate|Compton 2019]]). Opaque
  systems take the fun from the player (Johnson 2009, lesson 4). See
  [[concepts/interesting-decisions]].
- [P] Teach, test, twist: introduce an idea safely, then ask for it, then
  vary it without prompting ([[sources/level-design-book|Level Design Book]],
  Pacing).
- [P] Teach skills just before they are needed, through play, and do not
  punish the same failure over and over
  ([[sources/desurvire-2004-hep-heuristics|Desurvire et al. 2004]], p. 1511).

### Failure as content

- [P] Make failure, even death, entertaining rather than punitive
  ([[sources/choice-of-games-design-articles|Fabulich 2011c]]).
- [P] Fallen London's players deliberately sought failure states such as
  imprisonment or madness, which suggests well-written setbacks are wanted,
  not merely tolerated
  ([[sources/failbetter-kennedy-qbn-resource-narrative|Failbetter 2010a]]).

### Challenge-skill fit

- [T] Flow needs a challenge balanced against skill, rising as skill grows
  ([[sources/sweetser-wyeth-2005-gameflow|Sweetser & Wyeth 2005]], p. 3).
- [T] Expert review cannot judge whether a game fits different skill levels;
  that needs players observed in play (p. 22).
- [E] Tetris reliably induces flow by providing individually tailored optimal
  challenge (Moller et al. 2010, as cited in
  [[sources/lu-2026-narrative-and-sdt|Lu & Moller 2026]], p. 503).
- [S] Players high in need for cognition may find complex narratives
  competence-satisfying, and low-NFC players may prefer simpler structures
  (Lu & Moller 2026, p. 504). Narrative complexity is a challenge setting too.
- [T] Gamified systems can tailor goals, feedback and challenge to the user's
  ability, which are conditions for flow
  ([[sources/knaving-bjork-designing-for-fun|Knaving & Björk 2013]], p. 132).
- [E] Challenge and control are the two game-side factors in the immersion
  questionnaire's five-factor structure
  ([[sources/jennett-2008-immersion|Jennett et al. 2008]], pp. 26–27).
- [P] In an attention game each challenge can be tuned singly. Kotake
  shelved a *Platform 8* anomaly that joined darkness to the chasing man as
  too hard, and kept one deliberately obscure one that stalled some
  streamers for about an hour and split an informal poll; he counts it a
  success ([[sources/automaton-2024-kotake-platform-8-interview|AUTOMATON 2024]], "The anomalies that were shelved"). The poll was a
  self-selected social-media vote.

### Too hard, too long, and the triumph of effort

- [E] Of three escape rooms graded easy, normal and hard, the hard room scored
  lowest on competence (2.58 of 5) and positive affect and highest on negative
  affect ([[sources/chiu-2022-real-life-escape-room|Chiu 2022]], p. 218).
  Theme and difficulty were confounded.
- [E] In educational rooms that no team finished, students were frustrated,
  fell back on trial and error and were the most critical; the studies call
  playtesting to set a realistic time crucial
  ([[sources/veldkamp-2020-escape-education|Veldkamp et al. 2020]], thesis
  p. 51).
- [P] "Real time is bad drama": tune timed events for dramatic timing, so most
  players barely make it, a few have time to spare and few fail, rather than
  running them on a strict clock
  ([[sources/gilbert-1989-why-adventure-games-suck|Gilbert 1989]], § "Real
  time is bad drama").
- [P] Difficulty is not tedium: making a room longer with more counting,
  hunting or darkness adds tedium, not challenge; put the difficulty in the
  insight ([[sources/elumir-2018-2019-escape-room-puzzle-design|Elumir 2019]]).
  See [[concepts/annoyance-and-friction]].
- [E] (qualitative) Fiero, the triumph of beating a hard obstacle, needs
  effort but not prior anger: players raise their arms when they have worked
  for it ([[sources/lazzaro-2004-why-we-play-games|Lazzaro 2004]], p. 6). See
  [[frameworks/lazzaro-four-keys]].

### Difficulty and enjoyment: the meta-analysis

- [E] Difficulty is the most-studied in-game content factor in the enjoyment
  literature: 17 of 70 reviewed articles (37 in the in-game contents group)
  ([[sources/caroux-pujol-2023-meta-analysis-design-choices|Caroux & Pujol 2023]],
  p. 11).
- [M] **High vs low difficulty level: no pooled effect on enjoyment.**
  *g* = −0.12, 95% CI [−1.13, 0.89], k = 4, *p* = .82, I² = 91% (p. 16). The
  interval is wide: the data cannot rule out a moderate effect in either
  direction, and the studies disagree in direction (p. 17).
- [M] **DDA vs non-adaptive difficulty: no pooled effect on enjoyment.**
  *g* = 0.19 [−0.52, 0.89], k = 3, *p* = .60, I² = 81% (p. 16).
- [E] **Player choice of difficulty** was studied (Cuthbert et al. 2019;
  Smeddinck et al. 2016) but **not pooled** (p. 12). The paper has no effect
  size for it, so it is neither supported nor refuted here.
- [S] The seven difficulty articles that fed the pooled rows (starred in the
  appendix, p. 42) are, by title, a mixed set: view, input device and track
  width in a driving game; an unfair game and cheating; MCTS-driven DDA; flow
  in a driving simulator; player performance and satisfaction; how to present
  difficulty choices; and a first-person-shooter study whose title says that
  being *enjoyably* challenged is the key (Corcos 2018). Which article fed
  which row cannot be recovered from the paper (source page). "High vs low
  difficulty" pools very different manipulations, and at least one pooled
  study framed its question as fit rather than level.
- [S] Our reading: if enjoyment peaks where challenge fits the player (an
  inverted U, as flow theory implies), a pooled linear "high vs low" contrast
  across games and skill groups should sit near zero with very high
  heterogeneity, which is exactly what row 1 shows. The null refutes "harder
  is more fun" and "easier is more fun" as context-free rules. It does not
  refute challenge-fit, which predicts effects that depend on the player.
- [T] Enjoyment can be felt in a game that is not very challenging; flow
  cannot (Caroux & Pujol 2023, p. 3).

### An inverted U elsewhere

- [E] In a haunted-house field study, enjoyment had an inverted-U relation to
  fear, highest at moderate fear, with individuals differing
  ([[sources/andersen-2020-playing-with-fear|Andersen et al. 2020]], Results).
  This is intensity, not difficulty, but it is the same shape the
  challenge-fit reading predicts [S].

### Mastery and its cost

- [T] [P] Fear is sharpest on first contact; once a pattern such as a boss
  fight is mastered, its suspense vanishes
  ([[sources/perron-2012-silent-hill-terror-engine|Perron 2012]], p. 99).
- [T] [S] Removing agency outright risks frustration; cosmic horror is better
  served by verbs of powerlessness than by unwinnable fights
  ([[sources/haahr-2023-lovecraftian-horror-story-driven-games|Haahr 2023]],
  pp. 280–281), and by separating narrative defeat from gameplay victory
  (p. 283).

### Measuring challenge

- [E] The GEQ's challenge subscale is weak: one challenge item loaded with
  tension and negative affect, and reliabilities were low
  ([[sources/law-2018-geq-systematic-review|Law et al. 2018]], pp. 6, 8).
  An independent sample merged negative affect, tension and challenge into
  one factor ([[sources/johnson-2018-pens-geq-validation|Johnson et al. 2018]],
  p. 19). Self-reported "challenge" behaves like negativity.
- [E] LLM agents played Wordle and Slay the Spire worse than average humans,
  but their per-challenge performance tracked human difficulty closely
  (r = 0.87 for Slay the Spire Act 1 bosses, against 0.74 for a rule-based AI
  of similar strength); an optimising solver tracked it worse
  ([[sources/xiao-yang-2024-llm-difficulty-testers|Xiao & Yang 2024]], pp. 5, 10).
- [E] Comparing strong and weak AI players separates designed games from
  random ones; skill differentiation is a proxy for depth in skill games
  ([[sources/nielsen-2015-rapp|Nielsen et al. 2015]], pp. 8–11).

## Contradictions

> [!contradiction] "Harder is more fun" (lore) vs pooled evidence
> Practitioner and player lore treats raising (or lowering) difficulty, and
> adaptive difficulty, as reliable ways to make a game more enjoyable. The
> pooled evidence supports neither: *g* = −0.12 (I² = 91%) and *g* = 0.19
> (I² = 81%)
> ([[sources/caroux-pujol-2023-meta-analysis-design-choices|Caroux & Pujol 2023]],
> p. 16). Individual primary studies in the review frame difficulty as
> mattering (by title: Schmierbach et al. 2014 on difficulty, competence,
> flow and enjoyment, not pooled; Corcos 2018 on being enjoyably challenged,
> pooled; pp. 11, 27, 36, 42; neither read here).
> Single significant studies and pooled nulls disagree; the heterogeneity is
> the reconciliation.

> [!contradiction] Is challenge central to enjoyment?
> GameFlow makes the challenge-skill match a precondition of enjoyment
> ([[sources/sweetser-wyeth-2005-gameflow|Sweetser & Wyeth 2005]], p. 3).
> Caroux & Pujol separate enjoyment from flow precisely because enjoyment can
> occur without much challenge (p. 3), and MDA treats Challenge as one
> optional aesthetic among eight, with Submission (play as pastime) a
> legitimate target ([[sources/mda-framework|Hunicke et al. 2004]], p. 2). For
> choice-based IF, the second view fits: many pieces aim at Narrative and
> Discovery with little challenge [S].

> [!contradiction] Mastery as reward vs mastery as the end of fear
> Competence-oriented accounts treat growing mastery as the satisfaction
> (see [[concepts/competence-and-mastery]]). Horror theory treats it as the
> thing that kills suspense (Perron 2012, p. 99). A weird game may need to
> keep the player from mastering its threats while still letting them master
> something [S].

> [!question] What is challenge in a text game?
> Almost all the evidence above comes from action, driving, shooter and
> strategy games. How deduction, information withholding and resource
> pressure in choice-based IF trade off against enjoyment is untested in the
> vault's sources.

> [!studio] Earned vs hidden endings
> Under random play, the pitch's promised ending was reached in only 2–9% of
> runs and a careless ending dominated; the spec calls this a property to
> watch, not a verdict ([[studio/d0-baseline-findings]] §2). Whether a rare
> ending is *earned* (a fair challenge) or *hidden* (an illegible one) is the
> challenge question for IF. The designer brief's requirement to declare what
> earns each ending (C2 item 8, [[studio/studio-mode-architecture]]) is what
> lets the two be told apart. Xiao & Yang support using the house to *rank*
> difficulty across beats, not to predict absolute human rates; the source
> page's studio callout notes this is untested for IF.

## Related

[[concepts/flow]] · [[concepts/competence-and-mastery]] ·
[[concepts/fun]] · [[concepts/aesthetics-of-play]] ·
[[concepts/interesting-decisions]] · [[concepts/feedback-loops]] ·
[[concepts/pacing-and-intensity]] · [[concepts/feedback-and-legibility]] ·
[[concepts/autonomy-support]] · [[concepts/suspense]] ·
[[concepts/cosmic-horror]] · [[concepts/llm-playtesters]] ·
[[frameworks/gameflow]] · [[frameworks/mda]] · [[frameworks/gavel-metrics]]

## Use

### Author side

- Decide first whether Challenge is one of the piece's aims at all, and how
  high it ranks. Many narrative pieces need only enough resistance to make a
  choice weigh something.
- Set demand against the intended player and the moment in the arc, never as
  a global harder-or-easier setting. Plan where the piece presses and where it
  rests.
- Before a choice that tests judgement, give the player enough to reason
  with; make the cost of a wrong choice legible afterwards, so failure teaches.
- Introduce each recurring test safely, then ask for it, then vary it.
- Write failure as somewhere worth being: setbacks with their own scenes and
  ways onward, not walls.
- Make hard things hard to see, never long to do; cut padding before raising
  difficulty.
- Tune any deadline so that most players barely make it, and test until they
  do.
- If you use adaptive difficulty or a difficulty menu, say what it is for
  (access, pacing, recovery after failure), not that it will make the game
  more enjoyable.
- In horror and weird work, let the player master their tools but not the
  threat; keep encounters varied so the first contact keeps its force.

### Instrument side

- When testing a change of difficulty, vary player skill or persona as a
  factor and report per group: averages across skill levels will cancel
  opposite effects, as in the meta-analysis.
- Use simulated players to rank beats or choices by difficulty and compare
  the ranking with the brief's intended curve; do not report their success
  rates as predictions of human success rates.
- Read the ending distribution under random, first-option and informed play
  together: an ending reached only by informed play is earned; one reached by
  no walker is hidden.
- Measure the outcome gap between careful and careless walkers as a proxy for
  depth, but only for briefs that declare Challenge as a target.
- Do not trust a self-reported "challenge" score as separate from frustration;
  in validated data the two collapse into one factor.
- Track retry and quit points around each hard beat; repeated failure at one
  spot with no new information gained is a legibility fault, not a challenge.
- Watch for bursts of trial and error: they mark a challenge nobody is
  beating by thought (Veldkamp et al. 2020).
