---
title: "Bond & Beale (2009): What makes a good game? Using reviews to inform design"
type: source
status: draft
domains: [evaluation, process, aesthetics, structure]
evidence: empirical
tags: [grounded-theory, game-reviews, gamespot, heuristics, variety, cohesion, small-n]
sources: []
citation: "Bond, M., & Beale, R. (2009). What makes a good game? Using reviews to inform design. In People and Computers XXIII: Celebrating people and technology. Proceedings of HCI 2009 (pp. 418–422). British Computer Society."
doi: ""   # no DOI printed in the extract; BCS eWiC proceedings may carry one — verify before filling
url: ""
license: "© The Author 2009, published by the British Computer Society (per p. 418)"
raw_artifact:
  - raw/papers/reviews-inform-design.pdf
  - raw/text/reviews-inform-design.txt
created: 2026-10-08
updated: 2026-10-08
---

# Bond & Beale (2009): what reviews reward and punish

**Identity confirmed.** Authors Matthew Bond and Russell Beale (Advanced Interaction
Group, School of Computer Science, University of Birmingham), HCI 2009, British
Computer Society. **Page numbering:** citations use the **printed** proceedings
pages 418–422; extract `[page N]` = printed page 417 + N.

## Summary

A short (5-page) HCI conference paper that applies grounded theory to professional
game reviews to find what earns a game a good or bad review, on the premise that
review scores track sales. The authors first checked that Metacritic scores
correlate only moderately with PlayStation 2 sales (r ≈ 0.33), then chose GameSpot
UK because its reviews have both scores and text. They coded 25 reviews of
particularly good and bad games, stopped short of saturation, and organised the
codes into 13 "good" and 12 "bad" categories (gameplay, environment, storytelling,
user interaction, customisation, social, variety, technical, cohesion,
maintenance, price, franchise, quantity, plus "annoyance" on the bad side only).
They then tallied whether each category was mentioned across 33 further reviews.
Raw mentions put gameplay and environment on top; after dividing by each
category's number of criteria (an adjustment they themselves doubt), the top tier
became **variety, cohesion, social interaction and user interaction**, with **bad
pricing** the most important thing to avoid. Poor storytelling and poor
environment came out as relatively forgivable, and strengths in a top category
seemed to outweigh weaknesses in lower ones. The authors present all of this as
tentative heuristics, not facts.

## Key claims

1. [E] Review score is a reasonable but not strong proxy for commercial success:
   Pearson r = 0.3289 between Metacritic score and PS2 sales (VGChartz). (Bond &
   Beale, 2009, p. 419)
2. [E] Reviews of good and bad games can be coded into 13 positive and 12
   negative categories; most are mirror pairs, but annoyance has no positive
   opposite, and the authors suggest it may be the cumulative effect of many
   small bad criteria. (pp. 419–420)
3. [E] **Cohesion** and **variety** arose because they kept appearing as criteria
   inside every other category, so the coders lifted them out as categories of
   their own. Cohesion covers seamless integration, story tied to gameplay, a
   cohesive story and a consistent style; variety covers non-linearity, choice,
   difference, varied AI and emergent tactics. (pp. 420–421)
4. [E] By raw mention counts across 33 reviews, gameplay (25 positive, 18
   negative) and environment (24, 18) were mentioned most, for good and bad games
   alike. (p. 420, Table 3)
5. [E][S] After normalising each count by the number of criteria in its category,
   the most important positive factors are variety, cohesion, social interaction
   and user interaction; bad pricing is the most important negative. The authors
   question whether the normalisation is valid. (pp. 420–421)
6. [E] Excellence in a top-tier category can outweigh flaws in moderate ones; their
   example is a 2009 first-person shooter whose weak story and environment were
   carried by its variety and cohesion. (p. 421)
7. [E] Poor storytelling and poor environment had relatively little effect on how
   a game was judged. (p. 421)
8. [E][T] Unlike Kiili and Federoff, who rank gameplay first, this study does not.
   The authors give three possible reasons, and think all three play a part:
   gameplay matters less than assumed; their categories differ (variety and
   cohesion were carved out of gameplay); or their findings are wrong. (pp. 418–419,
   421)
9. [T] Bottom-up coding of reviews reached leaf criteria similar to GameFlow's
   top-down ones but different higher-level categories; both found social
   interaction, which classic flow theory lacks; GameFlow ignores price. (p. 418)
10. [S] The authors propose that, with a better weighting, coded categories could
    predict a review score automatically, and invite designers to try to make a
    good game that breaks the ranking. They describe the results as "in no way
    facts" (p. 421). (pp. 421–422)

## Methods and limits

- **Data.** GameSpot UK reviews (accessed Feb 2009), many reviewers; 25 reviews
  for open coding (extremes: particularly good and particularly bad), a smaller
  second sample to strengthen the hierarchy, and 33 "equally varied" reviews for
  the importance tally. Titles, genres, platforms and dates are not listed beyond
  "a wide range" across genres, platforms, prices and eras. One title is named as
  an example. (pp. 419–421)
- **Method weaknesses the authors state.** Categories not saturated, so some may
  be missing; importance is a presence/absence count per review, not weighted by
  score or depth; 33 reviews is too few; the normalisation by criterion count is a
  rough fix; franchise and quantity excluded from ranking. (pp. 420–422)
- **Weaknesses they do not state.**
  - The headline ranking depends on two analyst choices: removing variety and
    cohesion from gameplay, and dividing by criterion count. Without them the
    paper's own raw counts put gameplay and environment first.
  - Normalised values are rounded to 0, 1 and 2, so the ranking is coarse.
  - Table 5 lists lack of customisation in two importance tiers at once.
  - Sampling extremes for coding and mentions for importance measures what
    reviewers *talk about*, not what drives the score.
  - Reviews are 2009 commercial video games, mostly retail and console/PC, with
    multiplayer common. The "social" finding may not transfer to single-player
    interactive fiction, and the price finding is about the market, not design.
  - The authors present starting with no knowledge of flow theory as a strength
    (independent convergence with GameFlow); it also means their category names
    were never checked against existing vocabularies.
- **Evidence grade:** empirical but small-n, unsaturated qualitative coding with
  an ad hoc quantification. Treat rankings as weak; treat the category set as a
  useful vocabulary.

## What this gives the Game Author

- **Coherence is a first-order quality, not a polish pass.** Reviewers reward games
  whose story, systems and style hang together, and the coders found cohesion
  everywhere, inside every other category. The Author should check each new
  element against the whole (compare the fixed vision in
  [[sources/cormio-2024-design-approaches-conversations]]) and prefer cutting a
  good piece that does not belong. For narrative work this is
  [[concepts/ludonarrative-fit]]: story tied to play, not story quality alone.
- **Variety inside coherence.** The two top qualities pull in opposite directions:
  difference, choice, non-linearity, emergent tactics on one side, unity on the
  other. Design variety *within* a unifying frame: vary encounters, choices and
  delivery while holding style and theme constant.
- **Interaction quality carries weight.** Fast feedback and controls the player
  stops noticing were among the most important positive criteria. In choice-based
  IF the equivalent is a choice interface and consequence feedback that are quick
  to read and never get in the way ([[concepts/feedback-and-legibility]]).
- **A weak element can be carried; an annoying one accumulates.** Strength in the
  top qualities covered for weak story or presentation, while annoyance looked
  like the sum of many small faults. When time is short, the Author should spend
  it on coherence, variety and interaction quality, and clear small irritants,
  before polishing prose or set dressing. (Weak evidence; see limits.)
- **Story quality alone is not what is judged.** Colin's work is narrative-first,
  so read this carefully: poor storytelling hurt little *as a separate category*,
  but story tied to gameplay sits inside cohesion, which ranked top. The lesson is
  to integrate story with play, not to neglect it.

## Instrument implications (kept separate)

- **Code house reports the way reviews were coded.** House players' free-text
  reports can be tagged against a fixed category vocabulary (variety, cohesion,
  interaction, story, presentation, technical, annoyance) with a positive and a
  negative pole each, and mention counts tracked per draft.
- **Annoyance as a running tally.** Because annoyance had no positive pole and
  looked cumulative, count discrete irritant mentions per playthrough rather than
  scoring it as one dimension.
- **Mention frequency is not importance.** The paper itself shows how big
  categories dominate raw counts. Any instrument built on mention counts needs a
  control for category breadth, and should be checked against an outcome (the
  house's overall verdict) before weighting.
- **Score prediction as a trap.** The authors' idea of generating a score from
  coded categories is a Goodhart risk if any such weighting leaks to the Author.
  Keep any category weights on the instrument side only.
- Price, maintenance, franchise and multiplayer social are mostly out of scope for
  the studio's instruments.

## Feeds

- [[concepts/game-reviews-as-design-data]] (main), [[concepts/fun]],
  [[concepts/ludonarrative-fit]], [[concepts/feedback-and-legibility]],
  [[concepts/social-play]], [[concepts/meaningful-choice]] (choice sits under
  variety), [[frameworks/gameflow]], [[concepts/flow]]
- New candidates: `concepts/variety-and-cohesion`, `concepts/annoyance-and-friction`
- Pairs with [[sources/cormio-2024-design-approaches-conversations]] (same method,
  designers instead of reviews).
