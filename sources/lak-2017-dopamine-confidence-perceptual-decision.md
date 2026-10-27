---
title: "Lak et al. (2017): Midbrain dopamine neurons signal belief in choice accuracy during a perceptual decision"
type: source
status: stub
domains: [motivation, mechanics, choice]
feeds: [handbook, instruments]
evidence: empirical
tags: [reward-prediction-error, confidence, decision, dopamine, belief-state]
sources: []
citation: "Lak, A., Nomoto, K., Keramati, M., Sakagami, M., & Kepecs, A. (2017). Midbrain dopamine neurons signal belief in choice accuracy during a perceptual decision. Current Biology, 27(6), 821–832. https://doi.org/10.1016/j.cub.2017.02.026"
doi: 10.1016/j.cub.2017.02.026
url: https://pmc.ncbi.nlm.nih.gov/articles/PMC5819757
raw_artifact: raw/web/lak-2017-dopamine-confidence-perceptual-decision.md
license: "Author manuscript in PMC; publisher copyright (Elsevier)."
created: 2026-10-27
updated: 2026-10-27
---

# Lak et al. (2017): dopamine tracks how sure the chooser was

**Read:** abstract, plus a tool-extracted summary of the PMC author manuscript
(results and methods). Cited by section. Ingested because it is the closest
animal evidence to the synthesis's "confirmed hunch" row: the subject's own
confidence in its choice, not a cue's probability.

## Summary

Two monkeys made perceptual decisions of graded difficulty while 75 dopamine
neurons were recorded. The authors extended a reinforcement-learning model
with a belief about the ambiguous stimulus, so each choice carries a
confidence: the probability that it is right. The expected value of a choice is
reward size times that confidence, and the feedback error is reward received
minus expected value. Dopamine responses followed this model: soon after the
stimulus, and before the monkey moved, they rose for choices that would turn
out right and fell for those that would turn out wrong, tracking trial-by-trial
accuracy rather than average stimulus value. At feedback, outcome
discrimination was stronger for harder stimuli.

## Key claims

1. [E] Dopamine responses reflected decision confidence trial by trial, not just
   the stimulus's average reward value (Results, "Responses of dopamine
   neurons reflect decision confidence").
2. [E] The confidence-linked signal arose before the observed choice
   (Results, "Confidence-dependent dopamine responses arise prior to observed
   choice").
3. [E] The neurons combined confidence with reward size (Results, "Dopamine
   responses integrate decision confidence and reward size").
4. [T] Feedback error = reward received − (reward size × confidence)
   (Experimental Procedures, Eq. 4). So a correct answer given with low
   confidence produces a larger positive error than one given with high
   confidence.
5. [E] At feedback, outcome responses showed an inverse relation with stimulus
   strength: harder trials, bigger outcome discrimination (Results). This fits
   claim 4; a direct amplitude comparison of low- vs high-confidence correct
   trials was not seen in the part read.

## Methods and limits

- Two animals, one perceptual task, juice reward. Confidence is a model
  quantity inferred from stimulus difficulty and behaviour, not reported.
- Partial read; claim 5 is our reading of the model plus the reported result.

## What this gives the Game Author

- **The verdict on a shaky call is the bigger jolt.** A player who commits on a
  hunch and is proved right gets more news from the verdict than one who was
  already sure. A player who was sure gets little from being right and a great
  deal from being wrong.
- **The feeling starts before the verdict.** Confidence colours the moment of
  commitment itself, so the act of committing is already part of the payoff.

## Feeds

- [[concepts/prediction-and-surprise]] (primary)
- [[concepts/rewards-and-reinforcement]]
