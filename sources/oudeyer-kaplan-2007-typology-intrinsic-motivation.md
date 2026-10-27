---
title: "Oudeyer & Kaplan (2007): What is intrinsic motivation? A typology of computational approaches"
type: source
status: draft
domains: [motivation, llm-authorship]
evidence: theoretical
tags: [intrinsic-motivation, learning-progress, competence-progress, novelty, prediction-error, developmental-robotics, typology, optimal-challenge]
sources: []
citation: "Oudeyer, P.-Y., & Kaplan, F. (2007). What is intrinsic motivation? A typology of computational approaches. Frontiers in Neurorobotics, 1, Article 6. https://doi.org/10.3389/neuro.12.006.2007"
url: https://www.frontiersin.org/articles/10.3389/neuro.12.006.2007/full
doi: 10.3389/neuro.12.006.2007
raw_artifact: raw/web/oudeyer-kaplan-2007-typology-intrinsic-motivation.md
license: Open access (Frontiers); licence text not checked
created: 2026-10-27
updated: 2026-10-27
---

# Oudeyer & Kaplan (2007): a typology of intrinsic motivation

**Read:** the full HTML text through a fetch-and-summarise tool with targeted
questions (about 93% of the page; the tail, mostly references, unread). Cited
by section; no page numbers.

## Summary

A review and design map from developmental robotics. The authors first survey
psychology's accounts of intrinsic motivation (drives, uncertainty reduction,
optimal incongruity, effectance and flow) and find them hard to make
operational. They then sort computational reward schemes into families:
knowledge-based (rewarding a mismatch between experience and expectation),
competence-based (rewarding how well self-set goals are achieved) and
morphological (rewarding properties of the sensorimotor flow itself). The
scheme they favour is **learning progress**: reward the *fall* in prediction
error over time, measured within regions of comparable situations, not the
error itself. Its competence twin rewards a rising rate of success on a goal.
Both steer an agent away from what it has mastered and from what it cannot
learn, without a hand-set "right difficulty".

## Key claims

1. [T] Psychology's definitions of intrinsic motivation are not operational and
   sometimes inconsistent; a typology of mechanisms is more useful than one
   definition (Aims; s. "Intrinsic motivation from the psychologist's point of
   view").
2. [T] Raw prediction error as reward attracts an agent to inherently
   unpredictable things (the leaf in the wind), where it cannot improve
   (s. "Knowledge-based models", predictive novelty vs learning progress).
3. [T] Errors in unlike situations cannot be compared, so progress must be
   measured within regions of similar situations (s. "Learning progress
   motivation").
4. [T] A fixed threshold for "intermediate novelty" or "optimal difficulty" is
   fragile and must be hand-tuned; a progress-based signal finds the edge of
   competence on its own (s. "Competence-based models"; Discussion).
5. [T] Competence progress is the computational reading of flow: a goal is
   valuable while competence on it is rising quickly; mastered and hopeless
   goals both score low (s. "Competence progress").
6. [T] Some schemes still called intrinsic (maximising competence, stability)
   produce little exploration; a robot rewarded for what it already does well
   stands still (s. "Competence-based models"; Discussion).
7. [E] (robot demonstration, not human data) In the Playground Experiment a
   learning-progress robot moved through stages, from body babbling to object
   play, without stage-specific programming (Discussion).

## Methods and limits

- A theory paper with robot illustrations. No human data.
- The typology's categories were later criticised as overlapping
  ([[sources/schmidhuber-2010-formal-theory-creativity-fun|Schmidhuber 2010]],
  s. V-A), who notes the authors meant learning progress as a special case of
  prediction-based models.
- "Region" and "progress" need a model of the learner's own error; for a human
  player that model is the designer's guess.

## What this gives the Game Author

- Interest lives in the *slope*, not the level: a stretch of play holds while
  the player is visibly getting better at it, and stops holding both when it is
  mastered and when it cannot be learned.
- Comparing "how hard" across different kinds of task misleads; judge progress
  within one kind of task at a time.
- Hand-tuned "right difficulty" is brittle; design so that each player finds
  their own rising edge (choice among stretches, optional harder variants).

## Feeds

- [[concepts/learning-progress]] (primary)
- [[concepts/curiosity]], [[concepts/competence-and-mastery]], [[concepts/flow]]
- [[concepts/intrinsic-motivation]]
