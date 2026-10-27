---
title: "Lorenz et al. (2011): How social influence can undermine the wisdom of crowd effect"
type: source
status: draft
domains: [evaluation, process]
evidence: empirical
tags: [wisdom-of-crowds, social-influence, herding, independence, confidence, aggregation, geometric-mean, director]
sources: []
citation: "Lorenz, J., Rauhut, H., Schweitzer, F., & Helbing, D. (2011). How social influence can undermine the wisdom of crowd effect. Proceedings of the National Academy of Sciences, 108(22), 9020-9025. https://doi.org/10.1073/pnas.1008636108"
doi: 10.1073/pnas.1008636108
url: https://pmc.ncbi.nlm.nih.gov/articles/PMC3107299/
raw_artifact: raw/web/lorenz-2011-social-influence-wisdom-of-crowds.md
license: PNAS open access option; private study
created: 2026-10-26
updated: 2026-10-26
---

# Lorenz et al. (2011): social influence and the wisdom of crowds

**Citation.** Lorenz, Rauhut, Schweitzer & Helbing (2011), *PNAS* 108(22), 9020–9025.
Locators are sections and figures; the abstract is on p. 9020.

## Summary

A controlled test of Surowiecki's independence condition. Groups of twelve answered
factual estimation questions over five rounds, either alone, seeing the group mean, or
seeing everyone's answers. Seeing others made the group converge: its spread shrank,
but its collective answer did not get meaningfully better, the true value slid toward
the edge of the group's range, and members grew more confident. Mild information,
with no pressure and pay only for individual accuracy, was enough. For a Director
reading several AI seats, it is the cleanest evidence that agreement reached by seeing
each other is not evidence of being right, and that it inflates confidence.

## Key claims

1. **Independent groups were wise**: the pooled first-round estimate, taken on a log scale
   (geometric mean), beat the typical individual in about 77% of cases; the plain mean did
   so in only about 21%, because answers were skewed (Results, Aggregation; Table 1). [E]
2. **Social influence effect**: under either kind of information, diversity fell sharply
   with no significant gain in collective accuracy (Fig. 1). [E]
3. **Range reduction effect**: the truth moved from the middle toward the periphery of the
   group's answers, so the consensus band became a worse guide (Fig. 2; indicator about
   one unit lower than control). [E]
4. **Confidence effect**: self-rated confidence rose under information though accuracy
   did not (Fig. 2B). [E]
5. Seeing only the **aggregate** narrowed the range more than seeing every answer
   (Fig. 2B regression). [E]
6. Undermining is weaker on easy questions and for confident members (Discussion, SI). [E]
7. Herding is probably **stronger on questions with no correct answer**, and feedback
   makes herding hard to tell from wisdom (Discussion). [S]
8. Collective error equals average individual error minus diversity (the diversity
   prediction theorem; Materials and Methods): lost diversity is lost accuracy unless
   individuals improve. [T]

## Methods and limits

- 144 ETH students, 12 groups of 12, six questions, five rounds; lab setting.
- Factual estimation with a true answer; nothing about taste, design or creative work.
- Groups were human; the paper does not address agents sharing priors.
- Effects measured on log-transformed, right-skewed numbers; the choice of aggregate
  mattered as much as the treatment.

## What this gives the Game Author

- Blind first, compare after: a seat that sees another seat's take converges on it and
  becomes surer without becoming better.
- The take at the edge may hold the information. When seats have converged, the outlier
  deserves a reading before it is outvoted.
- How you pool matters: on skewed judgements a median or log-scale pool beats an average.
- On matters with no correct answer (taste), the paper expects herding to be worse, not
  better.

## Feeds

- [[concepts/independence-of-judges]] (primary)
- [[concepts/playtesting]] (the anchoring rule from [[sources/ambinder-2009-valve-playtesting]]), [[concepts/llm-playtesters]], [[concepts/judge-reliability]]
- Background: [[sources/surowiecki-2004-wisdom-of-crowds]]
