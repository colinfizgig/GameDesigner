---
title: "Browne (2012) / Browne & Maire (2010): LUDI and evolutionary game design"
type: source
status: draft
domains: [evaluation, systems, mechanics]
evidence: empirical
tags: [ludi, aesthetic-measures, self-play, drama, game-length, automated-evaluation, yavalath, generate-and-test]
sources: []
citation: "Browne, C. (2012). Evolutionary game design: Automated game design comes of age. SIGEVOlution, 6(2), 3–15. https://doi.org/10.1145/2597453.2597454"
citation_note: "Primary journal paper: Browne, C., & Maire, F. (2010). Evolutionary game design. IEEE Transactions on Computational Intelligence and AI in Games, 2(1), 1–16. https://doi.org/10.1109/TCIAIG.2010.2041928 (abstract read only)."
doi: 10.1145/2597453.2597454
url: https://evolution.sigevo.org/issues/pdf/SIGEVOlution0602.pdf
raw_artifact: raw/web/browne-2012-ludi-evolutionary-game-design.md
license: not stated; private study
created: 2026-10-08
updated: 2026-10-08
---

# Browne (2012): LUDI

**Citation.** Browne (2012), *SIGEVOlution* 6(2), 3–15. Page numbers are the newsletter's printed pages. The 2010 journal paper with Maire is the primary source, but only its abstract was read.

## Summary

LUDI evolved board games in a game description language and judged them by having AI players play them against each other. Fitness was a set of aesthetic measures computed over the game traces. One example is drama: how often the eventual winner had been behind and came back. Of 57 criteria defined, 17 correlated strongly with human players' rankings of 79 existing games. A simple playability filter came first (does the game finish, is it fair to both sides, is it neither too short nor too long). Game length alone rejected over 95% of evolved games with few false positives. In about three weeks LUDI produced roughly 1,379 games; 19 were playable, and one, Yavalath, ranked #4 by the system and #2 by human playtesters, was later published and is well regarded.

## Key claims

1. **Rules alone do not reveal quality.** A game's nature emerges in play, so fitness must come from self-play (p. 6). [T]
2. **Aesthetic measures from traces.** E.g. drama from the lead history across a game (p. 6). [E]
3. **17 of 57 criteria predicted human rankings** on 79 source games (p. 6). [E]
4. **Cheap filters do most of the work.** Completion, balance and length; length screened out over 95% of evolved games, catching trivial, indecisive and unwinnable designs (pp. 6–7). [E]
5. **Fitness tracked playtester ranking** reasonably well for evolved games (p. 7, Fig. 5). [E]
6. **Yavalath** was ranked #4 by LUDI and #2 by human testers (p. 7). [E]
7. **Rediscovered principles.** The evolved games embodied known design principles such as forcing moves (pp. 7–10). [T]

## Methods and limits

- Two-player abstract board games only; AI players of fixed strength.
- The correlation work is in the 2010 paper, not opened; the newsletter summarises it.
- Human ranking came from a small group of playtesters (details in the 2010 paper).

## What this gives the Game Author

- For mechanical games: a game whose outcome is decided early, or that never ends, or that favours one side, fails before anything else matters.
- Comebacks and lead changes keep both players invested; design so that the player behind still has real chances.
- Simple rules that create forcing situations can yield depth (Yavalath's lose-on-three twist).

## Instrument implications

(Kept separate from the guidance above.)
- The bot-walker layer can borrow LUDI's pipeline directly: cheap structural filters first (does every path terminate, can every ending be reached, is any path absurdly short or long), aesthetic measures second.
- Length distributions over walker runs are a strong, cheap flaw detector for IF too: very short runs flag dead ends, unbounded runs flag loops.
- Trace-based aesthetics (e.g. how often the player's situation reverses) are computable on a compiled ink game from state variables.
- Only a minority of plausible aesthetic measures predicted human taste (17/57); any new metric needs calibration against human or house judgments before it is trusted.

## Feeds

- [[concepts/generate-and-test]], [[concepts/expressive-range]]
- [[concepts/uncertainty]], [[concepts/pacing-and-intensity]]
- [[lit/browne-cameron]]
