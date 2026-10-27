---
title: "Schultz, Dayan & Montague (1997): A neural substrate of prediction and reward"
type: source
status: draft
domains: [motivation, mechanics, evaluation]
feeds: [handbook, instruments]
evidence: empirical
tags: [reward-prediction-error, dopamine, temporal-difference-learning, conditioning, blocking, expectation, surprise, neuroscience]
sources: []
citation: "Schultz, W., Dayan, P., & Montague, P. R. (1997). A neural substrate of prediction and reward. Science, 275(5306), 1593–1599. https://doi.org/10.1126/science.275.5306.1593"
doi: 10.1126/science.275.5306.1593
url: https://www.gatsby.ucl.ac.uk/~dayan/papers/sdm97.html
raw_artifact: raw/web/schultz-1997-neural-substrate-prediction-reward.md
license: "In copyright (AAAS). Read from a course-hosted PDF for private study."
created: 2026-10-27
updated: 2026-10-27
---

# Schultz, Dayan & Montague (1997): reward as a prediction error

**Read:** full text (journal pp. 1593–1599), cited by page.

## Summary

A short review in *Science* that joined two lines of work. One is Schultz's
recordings of single dopamine neurons in the midbrain of monkeys learning
simple cue-then-juice tasks. The other is temporal-difference (TD) learning, a
machine-learning method for learning to predict future reward. The neurons do
not simply fire for reward. They fire for reward that is *better than
predicted*, stay silent for reward that arrives as predicted, and dip when a
predicted reward fails to arrive, at the moment it was due. As learning
proceeds, the burst migrates from the reward back to the earliest cue that
reliably predicts it. The TD error, the difference between what was expected
and what came, matches this pattern over training, and the same signal could
both teach predictions and steer choices. This is the founding paper of the
"reward prediction error" (RPE) account.

## Key claims

1. [E] An unpredicted juice reward makes most dopamine neurons burst; after
   training, the predicting cue makes them burst and the reward itself does
   not (p. 1594, Fig. 1). (Monkey single-unit data, reviewed from earlier
   Schultz-lab papers.)
2. [E] When a predicted reward is withheld, firing drops below baseline at the
   time the reward should have come, so the expectation carries a time as well
   as an amount (p. 1594).
3. [T] The neurons code an error in the prediction of reward: positive if better
   than predicted, none if as predicted, negative if worse (p. 1594).
4. [T] Learning is driven by prediction error. A cue that adds nothing to an
   already complete prediction is not learned (blocking) (p. 1593).
5. [T] A TD model reproduces the neurons over training, including the
   migration of the burst to the earliest reliable cue (pp. 1595–1596,
   Figs. 2–3).
6. [T] The same error signal can choose actions: keep doing what turns out
   better than expected, stop doing what turns out worse (pp. 1596–1597).
7. [E] Novel stimuli also trigger bursts, which fade over a few repetitions
   (p. 1594).
8. [E] Aversive events largely do not produce these bursts; how disappointment
   or punishment is handled downstream is left open (pp. 1594, 1597).

## Methods and limits

- A review with a model, not a new experiment. The data are monkeys, simple
  Pavlovian and instrumental tasks, juice rewards.
- No human data apart from a mention of card-choice modelling (p. 1597). The
  synthesis's phrase "animal and human imaging" goes beyond this paper; human
  imaging of prediction errors exists but is not in the vault.
- It does **not** test graded probability or uncertainty. That is Fiorillo et
  al. ([[sources/fiorillo-2003-reward-probability-uncertainty]]).
- The neural RPE account has since been extended and contested (salience,
  novelty and value accounts of dopamine). None of that literature is
  ingested here.
- Phasic dopamine is a learning signal, not proven to be the felt pleasure.
  Linking it to player enjoyment is an inference.

## What this gives the Game Author

- **A thing fully expected stops paying.** Once a player can predict a reward,
  its arrival carries no news. A loop that pays the same, on the same cue,
  goes quiet; the pull moves to whatever comes earliest and predicts what
  follows.
- **The payoff moves to the earliest reliable sign.** Players come to care
  about the tell, the cue that promises the treat, as much as the treat. Design
  the tells.
- **An expected thing that fails to arrive is felt.** A withheld beat the player
  was counting on registers as a loss at the moment it was due. Use the dip on
  purpose, and do not spend it by accident.
- **Information that adds nothing is not learned.** A clue that repeats what the
  player already predicts teaches nothing; each clue should change a
  prediction.

## Feeds

- [[concepts/prediction-and-surprise]] (primary)
- [[concepts/rewards-and-reinforcement]]
- [[concepts/aha-and-insight]] (background for insight-and-reward claims)
- [[concepts/curiosity]], [[concepts/fun]] (background)
