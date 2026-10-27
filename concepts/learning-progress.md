---
title: Learning progress
type: concept
status: draft
domains: [motivation, structure, mechanics, evaluation]
feeds: [handbook, instruments]
evidence: mixed
tags: [learning-progress, compression-progress, curiosity, boredom, intrinsic-motivation, self-organised-curriculum, unlearnable, noise, task-choice, effectance, difficulty]
sources: ["[[sources/oudeyer-kaplan-2007-typology-intrinsic-motivation]]", "[[sources/oudeyer-2018-computational-theories-curiosity]]", "[[sources/gottlieb-oudeyer-2018-active-sampling-curiosity]]", "[[sources/schmidhuber-2010-formal-theory-creativity-fun]]", "[[sources/ten-2021-humans-monitor-learning-progress]]", "[[sources/lomas-2013-optimizing-challenge-educational-game]]", "[[sources/lomas-2017-is-difficulty-overrated]]", "[[sources/loewenstein-1994-psychology-of-curiosity]]", "[[sources/koster-2003-theory-of-fun]]"]
created: 2026-10-27
updated: 2026-10-27
---

# Learning progress

## Definition

The idea that what holds attention is not how much one knows, nor how wrong
one's guesses are, but **how fast one's guesses are getting better**. An
activity is interesting while the learner's predictions or skill on it are
improving; it goes dull when they stop improving, either because it is
mastered or because there is nothing in it that can be learned. In
Schmidhuber's version the improvement is *compression progress*: the observer
finds a regularity that lets it describe what it has seen more briefly.
Boredom, on this account, is the signal that the slope has gone flat.

## Origin

Developmental robotics and machine learning. Schmidhuber built agents rewarded
for improvement in their own world model from 1991
([[sources/schmidhuber-2010-formal-theory-creativity-fun|Schmidhuber 2010]],
s. III-B). Oudeyer and Kaplan named and mapped the learning-progress family
([[sources/oudeyer-kaplan-2007-typology-intrinsic-motivation|Oudeyer & Kaplan
2007]]) and proposed it as a hypothesis about human curiosity
([[sources/oudeyer-2018-computational-theories-curiosity|Oudeyer 2018]], s. 4).
Gottlieb's lab took it to human behaviour
([[sources/ten-2021-humans-monitor-learning-progress|Ten et al. 2021]]). In
game design the same intuition is Koster's: fun is learning, and a mastered
pattern bores ([[sources/koster-2003-theory-of-fun|Koster 2003]], s. ~6–17).

## Claims

### The mechanism (theory)

- [T] Rewarding raw prediction error draws a learner to what it can never
  predict (noise, randomness, hidden causes) and stalls learning; rewarding the
  *fall* in error avoids this
  ([[sources/oudeyer-kaplan-2007-typology-intrinsic-motivation|Oudeyer & Kaplan
  2007]], s. "Knowledge-based models";
  [[sources/schmidhuber-2010-formal-theory-creativity-fun|Schmidhuber 2010]],
  s. III-A).
- [T] The fully predictable and the purely random are boring for the same
  reason: neither allows further progress (Schmidhuber 2010, s. IV-A).
- [T] Progress must be measured within one kind of situation; comparing errors
  across unlike situations is meaningless (Oudeyer & Kaplan 2007,
  s. "Learning progress motivation").
- [T] Seeking progress finds the edge of competence without a hand-set
  "optimal difficulty": the learner leaves both the mastered and the hopeless
  (Oudeyer & Kaplan 2007, Discussion;
  [[sources/oudeyer-2018-computational-theories-curiosity|Oudeyer 2018]], s. 5).
- [E] (robots) A progress-seeking robot passes through ordered stages, simple
  to complex, that nobody scripted, with individual variation between runs
  (Oudeyer 2018, s. 5; Oudeyer & Kaplan 2007, Discussion).
- [T] Interest is relative to what the observer already knows; there is no
  ideal ratio of order to novelty in the object itself (Schmidhuber 2010,
  s. IV-E).
- [T] Intrinsic reward runs out where nothing more can be learned (Schmidhuber
  2010, s. VII).
- [S] Short-timescale attention may run on novelty and surprise, longer choices
  of activity on learning progress (Oudeyer 2018, s. 6).

### In people (evidence)

- [E] In free choice among learning tasks (N = 382), a model combining
  **percent correct** and **learning progress** best explained what people
  chose; percent correct pushed them off easy tasks, learning progress kept
  them off an unlearnable one
  ([[sources/ten-2021-humans-monitor-learning-progress|Ten et al. 2021]],
  Results).
- [E] Players whose choices tracked learning progress mastered all three
  learnable tasks about twice as often as those tracking percent correct (64%
  vs 35%) (Ten et al. 2021, Results).
- [E] Left to play freely, without being told to learn, the group as a whole
  leaned toward the **easiest** task; only those who mastered everything
  challenged themselves like the instructed group (Ten et al. 2021, Results).
- [E] (cited, not read) Infants attend more to learnable than unlearnable
  patterns and prefer intermediate complexity; adults choosing freely moved up
  in difficulty (Gerken et al. 2011; Kidd et al. 2012; Baranes et al. 2014; as
  cited in Oudeyer 2018, s. 4).
- [T] A neural signal for learning progress, distinct from novelty or surprise,
  had not been demonstrated as of 2013
  ([[sources/gottlieb-oudeyer-2018-active-sampling-curiosity|Gottlieb et al.
  2013, companion]], as summarised).

### Success versus progress (evidence from games)

- [E] In an educational game with 10,478 and then 69,642 randomly assigned
  sessions, the easier the variant, the longer children played; the easiest,
  most played variants produced the *slowest* learning
  ([[sources/lomas-2013-optimizing-challenge-educational-game|Lomas et al.
  2013]], pp. 91–95).
- [E] When difficulty was assigned blind, the easiest levels were most
  motivating; moderate difficulty won only when players chose it
  ([[sources/lomas-2017-is-difficulty-overrated|Lomas et al. 2017]],
  abstract).
- [E] Variety held players on a harder item set, and moderate novelty beat too
  much or too little (Lomas et al. 2013, p. 94; Lomas et al. 2017, abstract).

## Variants and contradictions

- **Compression progress** (Schmidhuber): progress as bits saved by a better
  model. **Learning progress** (Oudeyer): progress as falling prediction error
  per region, or rising competence on a goal. Schmidhuber treats the second as
  a special case of the first (Schmidhuber 2010, s. V-A).
- **Information gap** ([[sources/loewenstein-1994-psychology-of-curiosity|Loewenstein
  1994]]): curiosity as the pull of a specific, salient unanswered question. It
  explains the moment-to-moment hook; learning progress explains which
  activity one stays with. They fit together if gaps are the units and progress
  is the rate at which they close [S].

> [!contradiction] Being right or getting better?
> The learning-progress account says interest follows the *rate of
> improvement*, and the vault's synthesis builds on it ("the pleasure is not in
> being right but in getting better at being right";
> [[synthesis/prediction-puzzles-and-story-2026-10-27]], s. 1). The game data
> say success itself holds players: engagement rose with success rate and was
> highest where learning was slowest
> ([[sources/lomas-2013-optimizing-challenge-educational-game|Lomas et al.
> 2013]], pp. 92–95). Ten et al. find two separate signals, being right and
> getting better, with uncorrelated weights
> ([[sources/ten-2021-humans-monitor-learning-progress|Ten et al. 2021]]).
> Reconciliation [S]: being right keeps a player at the table; getting better
> is what moves them to the next rung and keeps the strongest players. A design
> that runs on progress alone overestimates how much players want to climb.

> [!contradiction] Do people seek the edge of their competence?
> Theory and robots: a progress-seeker settles just beyond its skill (Oudeyer
> 2018, s. 5), and one cited adult study agrees (Baranes et al. 2014, as cited).
> Ten et al. (2021) find that free players lean to the easiest task unless they
> go on to master everything, and Lomas et al. (2013; 2017) find that assigned
> easy content holds players longest. The edge is sought by some players, under
> some conditions (choice, instruction, expertise), not by default.

> [!question] The fade in a puzzle series
> Learning progress predicts that a new board solved with old techniques gives
> no progress and fades. Yet Lomas's players kept playing the easy variant
> longest. Does the fade hit only players who have climbed, while others are
> content to repeat mastered success? A daily-puzzle habit suggests both groups
> exist.

## Related

[[concepts/curiosity]] · [[concepts/rule-ladders]] · [[concepts/fun]] ·
[[concepts/flow]] · [[concepts/competence-and-mastery]] ·
[[concepts/challenge-and-difficulty]] · [[concepts/intrinsic-motivation]] ·
[[concepts/aha-and-insight]] · [[concepts/knowledge-based-progression]] ·
[[concepts/time-loops]] · [[concepts/practice-and-deliberate-mastery]]

## Use

### Author side

- Give every stretch something the player has not yet grasped but can; when a
  stretch teaches nothing new, change what it asks rather than making it
  bigger.
- Keep randomness out of anything presented as learnable; a player who tries
  hard on an unlearnable stretch is the player most let down.
- Let players see themselves improving: show what they can now do that they
  could not before.
- Do not count on players climbing for its own sake. Make most moves succeed,
  offer the harder rung as a visible choice, and give a reason to take it.
- Expect different players to take different routes up the same ladder, and
  let the easy rung stay open to those who want to stay on it.
- When a repeated structure is meant to stay interesting, plan what each
  repetition teaches that the last did not.

### Instrument side

- Log, per player, success rate on each kind of task over time; the slope per
  kind of task is a proxy for progress, the level is a proxy for competence.
  Report both, since they predict different things.
- In a free-choice build, record which kind of task players choose next and
  test whether recent improvement on a kind predicts staying with it.
- Mark the point where success on a kind of task plateaus, and measure how long
  play continues after it; continued play after the plateau separates players
  held by success from players held by progress.
- Include a deliberately unlearnable variant in tests and record who lingers on
  it; lingering signals a player mistaking noise for pattern.
- Measure engagement and learning separately; the most played variant may teach
  least (Lomas et al. 2013).
