---
title: "Julian Togelius and collaborators"
type: lit
status: draft
domains: [llm-authorship, evaluation, playtesting, mechanics]
evidence: empirical
tags: [game-ai, procedural-content-generation, automated-game-design, simulation-based-evaluation, gavel, rapp, procedural-personas]
sources: ["[[sources/gallotta-2024-llms-and-games-survey]]", "[[sources/todd-2024-gavel]]", "[[sources/earle-2025-scriptdoctor]]", "[[sources/nielsen-2015-rapp]]", "[[sources/holmgard-2019-procedural-personas]]"]
citation: "Todd, G., Padula, A., Stephenson, M., Piette, É., Soemers, D. J. N. J., & Togelius, J. (2024). GAVEL: Generating games via evolution and language models (arXiv:2407.09388). arXiv. https://doi.org/10.48550/arXiv.2407.09388"
url: https://arxiv.org/abs/2407.09388
created: 2026-10-08
updated: 2026-10-08
---

# Julian Togelius and collaborators

Merged from two staging entries (LLM-authorship batch and evaluation batch). The
page also covers his frequent co-authors in the vault, among them G. Todd,
S. Earle, A. Khalifa, C. Holmgård and T. S. Nielsen.

## Who

Game AI researcher. He co-authors five vault sources spanning a decade, from
simulation-based game evaluation (2015) to LLM game generation (2024–2025). The
2024 survey comes from the Malta and NYU game-AI groups
([[sources/gallotta-2024-llms-and-games-survey|Gallotta et al. 2024]], summary;
see [[lit/yannakakis-liapis-and-malta-institute-of-digital-games]]).

## Contribution

The through-line: **judge a game by having agents play it**, and treat
generators, LLMs included, as proposers inside a search loop that play then
filters.

- **Fitness needs play**: a game's quality cannot be read off its rules; RAPP
  uses the gap between strong and weak AI players as a proxy for good design
  ([[sources/nielsen-2015-rapp|Nielsen et al. 2015]], pp. 1–2, 8–11) [E]. In
  designed games, doing nothing almost never wins (p. 11) [E]. See
  [[concepts/generate-and-test]].
- **Procedural personas**: agents with designer-written utilities that enact one
  play style each; levels read differently per persona
  ([[sources/holmgard-2019-procedural-personas|Holmgård et al. 2019]], p. 9) [E].
  See [[concepts/persona-simulation]], [[concepts/llm-playtesters]].
- **GAVEL**: a code LLM as mutation operator in a quality-diversity search over
  Ludii board games, scored by a cascade of executable checks and playouts
  ([[sources/todd-2024-gavel|Todd et al. 2024]], pp. 6–7) [E]. Its metrics are
  [[frameworks/gavel-metrics]]; agency is the share of turns with more than one
  legal move (p. 6) [T]. See [[concepts/agency]], [[concepts/expressive-range]].
- **ScriptDoctor**: an LLM writes PuzzleScript games, repaired by compiler
  feedback and a solver; most compile, few have every level solvable
  ([[sources/earle-2025-scriptdoctor|Earle et al. 2025]], p. 3, Table I) [E]. See
  [[concepts/compile-vs-correctness]].
- **The map**: LLM roles inside and outside games; in 2024 LLMs were idea
  starters, not colleagues, and the designer keeps curation and the call on when
  work is done ([[sources/gallotta-2024-llms-and-games-survey|Gallotta et al. 2024]],
  pp. 2, 9) [T]. See [[concepts/human-ai-co-design]].

> [!contradiction] Metrics are not interest
> GAVEL's own authors say passing the metrics is far from enough to show a game is
> interesting, and expert playtesters filtered the outputs
> ([[sources/todd-2024-gavel|Todd et al. 2024]], p. 9). Procedural personas have
> not been checked against human players
> ([[sources/holmgard-2019-procedural-personas|Holmgård et al. 2019]], p. 10).
> And a small strong–weak gap, a warning sign in RAPP, may be intended in
> mood-driven narrative where skill is not the point.

> [!studio] At repo `c05c6eb` the studio's bot walkers (E1) report an agency
> measure (share of choice points with more than one option), and the planned
> playout metrics (E2) are GAVEL's, with RAPP's skill gap
> ([[studio/studio-mode-architecture]], Part E). The d0 compile results match
> ScriptDoctor's gap between compiling and playable
> ([[studio/d0-baseline-findings]] §7).

## In the vault

[[sources/gallotta-2024-llms-and-games-survey]] · [[sources/todd-2024-gavel]] ·
[[sources/earle-2025-scriptdoctor]] · [[sources/nielsen-2015-rapp]] ·
[[sources/holmgard-2019-procedural-personas]]

## For the Game Author

- Every rule, item or variable you add should be used by play.
- Treat "it compiles" as the start of checking, not the end.
- Imagine concretely how players with different aims would move through a piece,
  and decide which parts are for whom.
