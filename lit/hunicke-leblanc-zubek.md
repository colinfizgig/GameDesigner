---
title: "Hunicke, LeBlanc & Zubek (the MDA authors)"
type: lit
status: draft
domains: [aesthetics, mechanics, systems, process]
evidence: theoretical
tags: [mda, gdc-tuning-workshop, aesthetics, framework-authors]
sources: ["[[sources/mda-framework]]", "[[sources/deterding-2011-defining-gamification]]", "[[sources/abeele-2020-player-experience-inventory]]", "[[sources/li-2026-meeplelm]]", "[[sources/li-2026-autobg]]"]
citation: "Hunicke, R., LeBlanc, M., & Zubek, R. (2004). MDA: A formal approach to game design and game research. In Proceedings of the AAAI Workshop on Challenges in Game AI (pp. 1–5). AAAI Press."
raw_artifact: ["raw/papers/mda-framework.pdf", "raw/text/mda-framework.txt"]
license: "unknown; private study copy"
created: 2026-10-08
updated: 2026-10-08
---

# Robin Hunicke, Marc LeBlanc and Robert Zubek

One page for the three authors of MDA, because the vault knows them only through
that paper. [[lit/hunicke-robin]] and [[lit/leblanc-marc]] redirect here; Zubek
has no separate page.

## Who

- The co-authors of the 2004 MDA paper. Its author line gives Northwestern
  addresses for Hunicke and Zubek and an MIT alumni address for LeBlanc
  ([[sources/mda-framework|Hunicke et al. 2004]], p. 1).
- MDA was developed and taught at the GDC Game Design and Tuning Workshop,
  2001–2004, whose materials LeBlanc edited (p. 1 and references) [P]. The
  "lens" framing is credited to a 2004 LeBlanc lecture at Northwestern (p. 2),
  and the paper's worked example (a babysitter hide-and-seek game) comes from
  Hunicke's "AI Babysitter" elective at the 2004 workshop (p. 4) [P].

## Contribution

- **MDA** ([[frameworks/mda]]): mechanics, dynamics and aesthetics as separate,
  causally linked lenses. Designers reason from mechanics up; players meet
  aesthetics first ([[sources/mda-framework|Hunicke et al. 2004]], p. 2) [T].
  See [[concepts/designer-and-player-perspectives]].
- **A vocabulary to replace "fun"**: eight non-exhaustive aesthetics
  (sensation, fantasy, narrative, challenge, fellowship, discovery, expression,
  submission) (p. 2) [P]. See [[concepts/aesthetics-of-play]], [[concepts/fun]].
- **Games as artifacts**: "the content of a game is its behavior"
  ([[sources/mda-framework|Hunicke et al. 2004]], p. 2) [T]. See
  [[concepts/games-as-artifacts]].
- **Dynamic models**: dice distributions and feedback loops predict play;
  Monopoly's runaway leader is the running case (p. 3) [T]. See
  [[concepts/feedback-loops]], [[concepts/emergent-dynamics]].
- **Tuning as iteration** guided by the three models (p. 4) [P]. See
  [[concepts/iterative-design]].
- **No AI in a vacuum**: agent behaviour is judged by the experience it serves,
  and a new aesthetic target can demand new AI systems (pp. 4–5) [T]. See
  [[concepts/ai-as-gameplay-component]].

How the rest of the vault uses them:

- Deterding et al. list MDA as a "game model" level game design element
  ([[sources/deterding-2011-defining-gamification|Deterding et al. 2011]],
  pp. 11–12) [T].
- PXI's finding that functional consequences reach enjoyment partly through
  psychosocial ones is read by its authors as support for MDA-style models
  ([[sources/abeele-2020-player-experience-inventory|Abeele et al. 2020]],
  p. 10) [T, interpretive].
- MDA-structured reasoning (rules, then dynamics, then felt experience) helped
  LLMs critique board-game rulebooks
  ([[sources/li-2026-meeplelm|Li et al. 2026a]], p. 1;
  [[sources/li-2026-autobg|Li et al. 2026b]], p. 2) [E].

> [!contradiction] Whole system or liftable part?
> MDA's stance is that no component can be judged apart from the system and the
> experience it produces ([[sources/mda-framework|Hunicke et al. 2004]],
> pp. 2, 4–5). Deterding et al. treat MDA itself as an element that can be lifted
> into non-game design ([[sources/deterding-2011-defining-gamification|Deterding et al. 2011]],
> p. 12).

> [!studio] The studio's design brief (C2) declares one to three of MDA's eight
> aesthetics as target promises that the ledger tracks
> ([[studio/studio-mode-architecture]], repo `c05c6eb`).

> [!question] Gap
> The usual critiques of MDA (too mechanics-first for narrative work; an
> ungrounded aesthetics list) are not yet in any vault source.

## For the Game Author

- Name and rank the aesthetics a piece serves before proposing features, then
  derive the dynamics and the fewest mechanics that would produce them.
- Treat tension and pacing as behaviour of the system, not only of the prose.
- After any change, expect effects in all three layers and look for them.
