---
title: "Desurvire, Caplan & Toth (2004): Heuristic Evaluation for Playability (HEP)"
type: source
status: draft
domains: [evaluation, playtesting, narrative]
evidence: mixed
tags: [heuristics, hep, play, playability, think-aloud, expert-review, user-testing]
sources: []
citation: "Desurvire, H., Caplan, M., & Toth, J. A. (2004). Using heuristics to evaluate the playability of games. In CHI '04 Extended Abstracts on Human Factors in Computing Systems (pp. 1509–1512). ACM. https://doi.org/10.1145/985921.986102"
doi: 10.1145/985921.986102
url: https://hci.rwth-aachen.de/materials/conferences/CHI2004/2p1509.pdf
raw_artifact: raw/web/desurvire-2004-hep-heuristics.md
license: copyright held by the authors; private study
created: 2026-10-08
updated: 2026-10-08
---

# Desurvire, Caplan & Toth (2004): HEP

**Citation.** Desurvire, Caplan & Toth (2004), CHI '04 EA, pp. 1509–1512. Page numbers are printed pages.

## Summary

HEP adapts Nielsen-style usability heuristics to games, with 43 heuristics in four categories: game play, game story, mechanics and usability. The authors tried it on an early Flash mock-up of a new game. A playability expert ran HEP; then four players each did a two-hour session thinking aloud, answering probes and filling in a debrief questionnaire. HEP found more issues overall. User testing found fewer, more specific ones (terminology, characters, wording) and some that only watching play could reveal. The two methods overlapped a great deal. The authors conclude that heuristics suit early, general checks and should be combined with user studies, which remain the benchmark.

## Key claims

1. **Games differ from productivity software.** Usability aims at easy to learn and master; games aim at easy to learn, hard to master, and include story and play as well as interface (p. 1509). [T]
2. **Four categories.** Game play (16), game story (8), mechanics (7), usability (12) (p. 1511, Table 1). [T]
3. **Story heuristics included.** E.g. story discovered through play, a world that seems to go on without the player, characters the player is interested in, fairness of outcomes (p. 1511). [P]
4. **Method.** Expert HEP pass, then four think-aloud sessions with probes, debrief and questionnaire; issues coded positive or negative and given a severity (p. 1510). [E, small]
5. **HEP finds more, users find specifics.** HEP produced more issues; user tests found interface-specific issues and some only visible in play (p. 1510). [E]
6. **Stage matters.** Story and usability heuristics worked well on a mock-up; play and mechanics heuristics less so because those parts were not built (p. 1510). [E]
7. **Combine methods.** Heuristics for early, general problems; user studies as benchmark (pp. 1509, 1512). [P]

## Methods and limits

- One prototype, one evaluator, four players. Face validity only.
- The successor PLAY heuristics (Desurvire & Wiberg 2009, LNCS) were derived by having 54 gamers rate high- and low-ranked games on 116 candidate heuristics (from a search abstract; full text not opened).
- Pinelle, Wong & Stach (2008, CHI) built 10 usability heuristics from reviews of 108 games (abstract only; not filed).

## What this gives the Game Author

- Make the first action obvious and reward it at once.
- Teach skills just before they are needed, and through play.
- Let the player discover the story by playing, not only by being told.
- Make the world remember the player: changes they cause should stay visible if they come back.
- Do not punish the same failure over and over.
- Vary activity and pace so the player does not tire.

## Instrument implications

(Kept separate from the guidance above.)
- HEP-style lists are good for a *structural* judge pass on early drafts (goals, first action, feedback, save/restart, consistency), and poor for pacing and fun, which need play.
- The HEP vs user-test comparison is a model for our setup: a heuristic judge and the house should overlap but each should find things the other misses. If they agree completely, one is redundant; if they never agree, one is noise.
- Severity coding by consequence ("could the player continue?") maps naturally to quit-point reports.

## Feeds

- [[frameworks/play-and-hep-heuristics]] (primary)
- [[concepts/playtesting]], [[concepts/feedback-and-legibility]], [[concepts/environmental-storytelling]]
- [[lit/desurvire-heather]]
