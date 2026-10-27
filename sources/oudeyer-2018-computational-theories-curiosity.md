---
title: "Oudeyer (2018): Computational theories of curiosity-driven learning"
type: source
status: draft
domains: [motivation, structure]
evidence: mixed
tags: [curiosity, learning-progress, self-organised-curriculum, developmental-robotics, novelty, unlearnable, goldilocks]
sources: ["[[sources/oudeyer-kaplan-2007-typology-intrinsic-motivation]]"]
citation: "Oudeyer, P.-Y. (2018). Computational theories of curiosity-driven learning. arXiv:1802.10546 [cs.AI]. In G. Gordon (Ed.), The new science of curiosity. Nova Science Publishers."
url: https://arxiv.org/abs/1802.10546
raw_artifact: raw/web/oudeyer-2018-computational-theories-curiosity.md
license: arXiv non-exclusive distribution licence
created: 2026-10-27
updated: 2026-10-27
---

# Oudeyer (2018): computational theories of curiosity

**Read:** text extracted from the arXiv preprint (v2); sections 4 to 6 closely,
the rest skimmed. Cited by section. Used here as the open companion to the
paywalled [[sources/gottlieb-oudeyer-2018-active-sampling-curiosity|Gottlieb &
Oudeyer (2018)]] review.

## Summary

A review chapter by the originator of the learning-progress hypothesis. It
argues that curiosity is useful because it lets a learner discover skills when
external rewards are rare or misleading, and that it can be modelled either
normatively (Bayesian information gain, free energy) or heuristically. The
heuristic it defends is learning progress: the learner estimates how much it
expects to improve on each competing activity and spends time where expected
progress is highest. Run in robots, this produces an ordered development, from
simple to complex, that nobody programmed: a self-organised curriculum. The
chapter lists behavioural findings it calls compatible with the hypothesis and
closes with why curiosity is hard to study in the lab.

## Key claims

1. [T] Learning-progress hypothesis: curiosity-driven exploration is steered by
   a meta-cognitive estimate of expected progress on competing activities
   (s. 4).
2. [T] Novelty and surprise bonuses do not scale to open environments, where
   many novel or surprising situations are unlearnable, through hidden causes
   or true randomness (s. 5, fn. 4).
3. [T] Learning progress leads a learner to avoid both the trivial and the too
   complex and to focus just beyond its current skill; the stages of
   development emerge from this (s. 5).
4. [E] (robot) The same mechanism yields both regular stage orderings and
   individual differences across runs (s. 5.3).
5. [E] (cited, secondhand) Seventeen-month-olds attend more to learnable than
   unlearnable artificial language patterns (Gerken et al. 2011, as cited,
   s. 4).
6. [E] (cited, secondhand) Infants prefer visual sequences of intermediate
   complexity (Kidd et al. 2012, as cited, s. 4).
7. [E] (cited, secondhand) Adults free to pick task difficulty moved up in
   order and settled just beyond their skill (Baranes et al. 2014, as cited,
   s. 4).
8. [S] Short-timescale attention may run on novelty or surprise, while
   longer-timescale choices of activity may run on learning progress (s. 6).
9. [T] Curiosity is hard to observe in the lab because the lab itself sets
   expectations about what the experimenter wants (s. 6).

## Methods and limits

- A review by an interested party; the human studies are cited, not
  critically reviewed, and none was read here.
- Robot evidence shows what the mechanism *can* produce, not that people use
  it.
- Claim 7 is a free-choice adult result that sits uneasily with the
  free-choice results in [[sources/ten-2021-humans-monitor-learning-progress|Ten
  et al. (2021)]] and [[sources/lomas-2017-is-difficulty-overrated|Lomas et al.
  (2017)]]; see [[concepts/learning-progress]].

## What this gives the Game Author

- Order the game's demands so each stretch sits just past what the player can
  already do; the order can emerge from player choice if the stretches are
  visible.
- Novelty alone is not interest: a new thing that cannot be learned is noise.
- Expect different players to take different routes through the same ladder.

## Feeds

- [[concepts/learning-progress]] (primary)
- [[concepts/rule-ladders]], [[concepts/curiosity]]
