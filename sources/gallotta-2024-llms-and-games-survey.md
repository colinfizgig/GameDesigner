---
title: "Gallotta et al. (2024): Large language models and games, a survey and roadmap"
type: source
status: draft
domains: [llm-authorship, process, narrative, evaluation]
evidence: mixed
tags: [survey, roles-of-llms, design-assistant, co-creativity]
sources: []
citation: "Gallotta, R., Todd, G., Zammit, M., Earle, S., Liapis, A., Togelius, J., & Yannakakis, G. N. (2024). Large language models and games: A survey and roadmap. IEEE Transactions on Games. https://doi.org/10.48550/arXiv.2402.18659"
url: https://arxiv.org/abs/2402.18659
doi: 10.48550/arXiv.2402.18659
raw_artifact: raw/web/gallotta-2024-llms-and-games-survey.md
license: "arXiv non-exclusive distribution"
created: 2026-10-08
updated: 2026-10-08
---

# Gallotta et al. (2024): LLMs and games survey

## Summary
The standard map of LLM uses in games as of 2024, from the Malta and NYU game-AI groups. It sorts LLM work by role, inside the game's runtime (player, NPC, game master, mechanic) and outside it (designer, design assistant, analyst, commentator), and sets out open problems: hallucination, limited memory, evaluation, and ethical and legal concerns. For the Game Author, its value is the **designer / design-assistant distinction** and its sober reading that, in 2024, LLMs were useful idea-starters but not yet colleagues.

## Key claims
1. [T] LLMs can take roles inside a game (player, NPC, game master, mechanic) or outside it (designer, design assistant, analyst, reteller) (p. 2).
2. [T] Most AI design-assistant tools autocomplete a designer's in-progress work or offer many suggestions; an LLM colleague to bounce ideas off was beyond the state of the art (p. 9).
3. [T] In co-creation the designer stays responsible for curating and adapting output and for deciding when the work is finished (p. 9).
4. [E] (cited study) Players found LLM-suggested game features less compelling than human-designed ones, though designers valued them as a fresh perspective (p. 9).
5. [P] Stories prompted with no specification of style or substance tend to feel generic (p. 6).
6. [T] LLM narration must track game state and events; supplying the current environment state reduces hallucination (p. 4).
7. [P] Hallucinated detail can be a creative asset (plausible colour) or a defect (wrong facts) (p. 7).

## Methods and limits
Narrative survey, written top-down from the authors' expertise; 2024 snapshot (pre-reasoning-model era). Claims about other work are second-hand: cite the primary papers where possible.

## What this gives the Game Author
Specificity is the cure for genericness: the more concretely the brief fixes style, substance and constraints, the less default the output. And the designer (Colin) owns curation and the decision that a piece is done; the Author's job is to offer the next useful step, not to close the work.

## Instrument implications
Little direct. The role typology helps keep instruments honest about *which* role is being measured (author of a fixed game vs runtime narrator: NARRA-Gym measures the latter).

> [!studio] Spec Part I lists this survey. Verified as IEEE ToG 2024. The spec's director/pen arrangement sits in the "designer" role (outside runtime), the role the survey says had seen least success beyond suggestion.

## Concepts
[[concepts/human-ai-co-design]] · [[concepts/homogenisation-and-house-style]] · [[concepts/consistency-and-state-errors]] · [[lit/togelius-julian]] · [[lit/yannakakis-liapis-and-malta-institute-of-digital-games]]
