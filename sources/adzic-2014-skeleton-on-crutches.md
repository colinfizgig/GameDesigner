---
title: "Adzic (2014): Forget the walking skeleton, put it on crutches"
type: source
status: draft
domains: [process, playtesting]
evidence: practitioner
tags: [walking-skeleton, skeleton-on-crutches, user-facing-first, stubs, early-validation, software-process]
sources: []
citation: "Adzic, G. (2014, June 9). Forget the walking skeleton - put it on crutches [Blog post]. https://gojko.net/2014/06/09/forget-the-walking-skeleton-put-it-on-crutches/"
url: https://gojko.net/2014/06/09/forget-the-walking-skeleton-put-it-on-crutches/
raw_artifact: raw/web/adzic-2014-skeleton-on-crutches.md
license: not stated; private study
created: 2026-10-26
updated: 2026-10-26
---

# Adzic (2014): the skeleton on crutches

**Citation.** Adzic (2014), blog post (revised later in *Fifty Quick Ideas to
Improve Your User Stories*). No internal sections cited.

## Summary

Adzic quotes Cockburn's definition of the walking skeleton and then pushes it
further. A walking skeleton proves the architecture, but users still get nothing
until every component is wired. His "skeleton on crutches" puts the part the
user touches in front of real users first, held up by crude or borrowed
back-ends, and then replaces those crutches one at a time while the user-facing
part stays stable. The gain is learning from real use within hours or days,
which a mock-up cannot give.

## Key claims

1. **The walking skeleton validates architecture, not value;** users wait for
   the wiring. [P]
2. **Front first, on stand-ins.** Ship the user-facing part on a simple or
   third-party back-end, then swap the back-end piece by piece. [P]
3. **Real use beats mock-ups** for learning what people value. [P]
4. Credits Dan North's "dancing skeleton" (an interface for experimenting on the
   target architecture). [P]

## Methods and limits

- Business software anecdotes; no games; no data.

## What this gives the Game Author

- In a game's skeleton, the stand-ins should sit behind what the player touches,
  not in front of it: the verbs and the moment-to-moment play must be real
  enough to judge, while regions, content and systems behind them can be crude.
- Put the skeleton in front of a player as soon as the player-facing part works;
  replace stand-ins one at a time and keep it playable.

## Feeds

- [[concepts/walking-skeleton]] (primary)
- [[sources/cockburn-2004-walking-skeleton]]
