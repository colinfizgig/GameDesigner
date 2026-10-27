---
title: "Schmidhuber (2010): Formal theory of creativity, fun, and intrinsic motivation (1990–2010)"
type: source
status: draft
domains: [motivation, aesthetics, llm-authorship]
evidence: theoretical
tags: [compression-progress, learning-progress, fun, boredom, noise, humour, aesthetics, intrinsic-reward]
sources: []
citation: "Schmidhuber, J. (2010). Formal theory of creativity, fun, and intrinsic motivation (1990–2010). IEEE Transactions on Autonomous Mental Development, 2(3), 230–247. https://doi.org/10.1109/TAMD.2010.2056368"
url: https://people.idsia.ch/~juergen/ieeecreative.pdf
doi: 10.1109/TAMD.2010.2056368
raw_artifact: raw/web/schmidhuber-2010-formal-theory-creativity-fun.md
license: In copyright (IEEE); author-hosted preprint; private study
created: 2026-10-27
updated: 2026-10-27
---

# Schmidhuber (2010): compression progress

**Read:** text extracted from the author's preprint. Sections I, III-A, IV-A,
IV-E, V-A, VI and VII read; the formal section II skimmed. Cited by section,
because the preprint's pages are not the journal's.

## Summary

A retrospective of twenty years of "artificial curiosity" agents and a general
claim about fun. An agent keeps a model that predicts or compresses its whole
history of actions and observations. Its intrinsic reward is the *improvement*
of that model: the number of bits saved as it finds a regularity it did not
know but could learn. A separate learner picks actions that are expected to
yield such improvement. Data that are already fully predictable and data that
are pure noise are equally boring, because neither lets the model improve.
Schmidhuber applies the principle informally to humour, music, art and science.
He rejects the older aesthetic idea of an ideal ratio of order to complexity:
what is interesting depends on what this observer already knows.

## Key claims

1. [T] Intrinsic reward is compression progress, the first derivative of how
   well the observer's model compresses its history (s. I, items 1–4).
2. [T] The fully predictable and the purely random are both boring; only data
   with a still unknown but learnable regularity are interesting (s. IV-A).
3. [T] Rewarding raw prediction error (his 1990 design) draws the agent to noise
   and to whatever the predictor cannot model; rewarding expected improvement
   (1991) fixes this (s. III-A, III-B).
4. [T] There is no objective ideal ratio of order to complexity; interest is
   relative to the observer's prior knowledge and learning ability (s. IV-E).
5. [S] Humour is a punch line that first breaks a prediction and then lets the
   listener compress the whole joke better; surprise that stays random is no
   fun (s. VI).
6. [S] A melody heard twenty times is too predictable, one in wholly unfamiliar
   tonality is noise; the rewarding one is familiar enough to reveal a new
   learnable pattern quickly, and it too will bore in time (s. VI).
7. [T] Intrinsic reward runs out where nothing more can be learned (s. VII).
8. [T] Oudeyer & Kaplan's typology splits what are special cases of one
   principle (prediction or compression improvement) (s. V-A).

## Methods and limits

- Formal theory plus a review of the author's own machine implementations. The
  claims about people (humour, art, science) are illustrations, not tests.
- "Compression progress" is defined for a model whose bits can be counted; for
  a human player it is a metaphor unless an instrument stands in for it.
- The author argues for priority and generality throughout; read the critique
  of others' typologies in that light.

## What this gives the Game Author

- The repeat bores and the random bores, for the same reason: neither teaches.
  Each new stretch must hold a regularity the player has not yet grasped but
  can.
- A twist or a joke pays when the surprise is followed by a re-reading that
  makes everything fit better; surprise that never resolves pays nothing.
- What counts as new depends on what the player already knows, so the ladder
  must be written against a model of the player, not of the content.

## Feeds

- [[concepts/learning-progress]] (primary)
- [[concepts/fun]], [[concepts/curiosity]], [[concepts/rule-ladders]]
