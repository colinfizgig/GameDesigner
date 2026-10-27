---
title: "Cameron Browne"
type: lit
status: stub
domains: [mechanics, evaluation, llm-authorship]
evidence: empirical
tags: [ludi, evolutionary-game-design, aesthetic-measures, yavalath]
sources: ["[[sources/browne-2012-ludi-evolutionary-game-design]]"]
citation: "Browne, C. (2012). Evolutionary game design: Automated game design comes of age. SIGEVOlution, 6(2), 3–15. https://doi.org/10.1145/2597453.2597454"
doi: 10.1145/2597453.2597454
raw_artifact: raw/web/browne-2012-ludi-evolutionary-game-design.md
created: 2026-10-08
updated: 2026-10-08
---

# Cameron Browne

## Who

Game AI researcher, author of LUDI, a system that evolved board games and judged
them by self-play ([[sources/browne-2012-ludi-evolutionary-game-design|Browne 2012]];
Browne & Maire 2010, abstract only).

## Contribution

- **Rules alone do not reveal quality**: fitness must come from play (p. 6) [T].
  See [[concepts/generate-and-test]].
- **Aesthetic measures from game traces**, such as drama (how often the eventual
  winner came back from behind); 17 of 57 criteria tracked human rankings of 79
  games (p. 6) [E].
- **Cheap filters first**: completion, balance and length; length alone screened
  out over 95% of evolved games (pp. 6–7) [E].
- **Yavalath**, ranked fourth by LUDI and second by human testers, and later
  published (p. 7) [E].

> [!studio] The studio's planned playout metrics (E2) include Browne's drama and
> lead change, beside GAVEL's ([[studio/studio-mode-architecture]], Part E; not
> built at `c05c6eb`). See [[lit/togelius-julian]].

## For the Game Author

- In a mechanical game, a result decided early, a game that never ends, or one
  side favoured fails before anything else matters.
- Keep the trailing player's chances real; comebacks keep both sides invested.
