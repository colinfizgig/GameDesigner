---
title: "A neural substrate of prediction and reward"
author: Wolfram Schultz, Peter Dayan, P. Read Montague
year: 1997
url: https://www.its.caltech.edu/~jkenny/nb250c/papers/Schultz-1997.pdf
doi: 10.1126/science.275.5306.1593
items:
  - title: Dayan's publication page (links a PDF)
    url: https://www.gatsby.ucl.ac.uk/~dayan/papers/sdm97.html
  - title: Publisher record
    url: https://doi.org/10.1126/science.275.5306.1593
accessed: 2026-10-27
license: In copyright (AAAS, Science). Read from a course-hosted PDF for private study. Concepts only.
kind: review article with computational model (neurophysiology)
---

# Pointer: Schultz, Dayan & Montague (1997)

Pointer note only. Full text read (PDF, journal pp. 1593–1599); cited by page.

## Our notes

- Review of single-neuron recordings from midbrain dopamine neurons in alert
  monkeys (the recordings are the Schultz lab's earlier papers, cited, not new
  data here), set beside the temporal-difference (TD) learning algorithm.
- Core pattern (p. 1594, Fig. 1): a reward nobody predicted gives a burst; once
  a cue reliably predicts it, the burst moves to the cue and the reward itself
  gives nothing; if the predicted reward fails to come, firing dips below
  baseline at the exact time it was due.
- Reading: the neurons signal the *error* in a prediction of reward (better than
  expected, as expected, worse than expected), not reward as such (p. 1594).
- TD model: learn to predict the discounted sum of future rewards; the
  moment-to-moment TD error matches the neurons over training (pp. 1595–1596,
  Figs. 2–3). It accounts for blocking (a cue that adds no new prediction is not
  learned, p. 1593) and predicts that the burst moves to the earliest reliable
  cue (p. 1596).
- The same error can steer action choice: move toward what fires "better than
  expected" (pp. 1596–1597).
- Novel stimuli also trigger bursts that fade over a few presentations
  (p. 1594); aversive events largely do not (p. 1594).
- Limits: monkeys, simple conditioning tasks, a scalar teaching signal; the
  paper itself lists open questions on timing, aversive events, attention
  (pp. 1597–1598). No human data beyond a mention of card-choice modelling.
- Not in this paper: graded reward probability or uncertainty. That is Fiorillo
  et al. (2003): see raw/web/fiorillo-2003-reward-probability-uncertainty.md.
