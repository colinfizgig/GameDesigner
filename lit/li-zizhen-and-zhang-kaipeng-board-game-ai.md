---
title: "Zizhen Li, Kaipeng Zhang and collaborators (board-game design AI)"
type: lit
status: draft
domains: [llm-authorship, mechanics, evaluation]
evidence: empirical
tags: [board-games, virtual-playtesters, mda, persona-simulation, design-assistant]
sources: ["[[sources/li-2026-meeplelm]]", "[[sources/li-2026-autobg]]"]
citation: "Li, Z., Li, C., Wang, Y., Feng, Y., Sun, J., Ai, J., Zhang, F., Sun, M., Huang, Y., & Zhang, K. (2026). MeepleLM: A virtual playtester simulating diverse subjective experiences. Proceedings of ACL 2026. arXiv:2601.07251"
url: https://arxiv.org/abs/2601.07251
created: 2026-10-08
updated: 2026-10-08
---

# Zizhen Li, Kaipeng Zhang and collaborators

## Who

First and last authors of two 2026 board-game design papers from one group:
MeepleLM (ACL 2026) and AutoBG (preprint). Both learn from scraped rulebooks and
community reviews and reason in MDA's order
([[sources/li-2026-meeplelm|Li et al. 2026a]]; [[sources/li-2026-autobg|Li et al. 2026b]];
citations).

## Contribution

- **Persona-specific critique**: one averaged critique is generic; the same
  mechanic can delight one player type and frustrate another (2026a, p. 2) [T].
  Five personas were derived from clustered reviews (p. 5) [E]. See
  [[concepts/persona-simulation]], [[concepts/player-types-and-personas]].
- **Judge positivity bias**: on polarising games, general models collapse to safe
  high scores and miss negative reactions (2026a, p. 7) [E]. See
  [[concepts/judge-reliability]].
- **MDA-structured reasoning** improved rulebook critique and flaw diagnosis
  (2026a, p. 1; 2026b, p. 2) [E]. See [[frameworks/mda]],
  [[lit/hunicke-leblanc-zubek]].
- **A design-assistant loop**: structured ideation, rulebook writing, critic-gated
  revision; designers liked it but noted repetitive phrasing across iterations
  and generic persona feedback for unusual mechanics (2026b, pp. 7–8) [E]. See
  [[concepts/generate-and-test]], [[concepts/homogenisation-and-house-style]].

> [!contradiction] Rules-readers, not players
> Neither system plays the game; personas read rules, ground truth is a
> self-selected review population, and AutoBG's critic grades a writer from the
> same group (source pages, methods and limits). The studio takes ideas only, not
> the review-derived data (studio rule 4).

## For the Game Author

- Say per major mechanic or branch which kind of player it is for.
- Ask structuring questions before drafting, then revise against specific named
  flaws rather than rewriting wholesale.
- Expect simulated feedback to be weakest where the design is most original.
