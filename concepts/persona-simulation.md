---
title: Persona simulation
type: concept
status: draft
domains: [playtesting, evaluation, llm-authorship]
feeds: [instruments]
evidence: empirical
tags: [llm-personas, house, persona-specific-feedback, collapse-cases, adversarial-persona, data-derived-personas]
sources: ["[[sources/li-2026-meeplelm]]", "[[sources/li-2026-autobg]]", "[[sources/huang-2026-narra-gym]]", "[[sources/holmgard-2019-procedural-personas]]", "[[sources/xiao-yang-2024-llm-difficulty-testers]]", "[[sources/ma-2026-ncp-bench]]", "[[sources/kim-2025-correlated-errors-llms]]"]
created: 2026-10-08
updated: 2026-10-26
---

# Persona simulation

## Definition

Using a model to stand in for distinct kinds of player or user, so that
feedback is specific to what each wants rather than an averaged judgement.
Personas can be **hand-written** (a designer's hypothesis about players),
**data-derived** (clustered from reviews or behaviour), or **scripted users**
that drive an interactive system in a set way.

The general question of agent playtesters' validity is on
[[concepts/llm-playtesters]]; how to represent players at all is on
[[concepts/player-types-and-personas]].

## Origin

Procedural personas in automated playtesting
([[sources/holmgard-2019-procedural-personas|Holmgård et al. 2019]]); LLM
persona critics for board games ([[sources/li-2026-meeplelm|Li et al. 2026a]],
[[sources/li-2026-autobg|Li et al. 2026b]];
[[lit/li-zizhen-and-zhang-kaipeng-board-game-ai]]); scripted user personas in
interactive-narrative benchmarks ([[sources/huang-2026-narra-gym|Huang et al. 2026]]).

## Claims

- [T] One averaged critique is generic and unactionable; the same mechanic can
  delight one kind of player and frustrate another
  ([[sources/li-2026-meeplelm|Li et al. 2026a]], p. 2).
- [E] Personas discovered from clustered reviews and refined by experts (five
  types), with reasoning structured rules → dynamics → feelings, predicted
  community reception better than frontier models and were preferred 70% of
  the time for usefulness (same, pp. 1, 5, 7).
- [E] General models simulated the systems-minded persona reasonably but failed
  on experience-driven personas (same, p. 43).
- [E] Persona feedback felt generic when mechanics were unusual (6 of 30
  designers) ([[sources/li-2026-autobg|Li et al. 2026b]], p. 8).
- [E] Eight scripted user personas exposed model-specific collapses that means
  hid ([[sources/huang-2026-narra-gym|Huang et al. 2026]], p. 9).
- [P] Persona libraries should be widened from empirical user studies (same,
  p. 19, stated limit).
- [E] Utility-defined personas played in distinct, competent styles and read
  the same levels differently
  ([[sources/holmgard-2019-procedural-personas|Holmgård et al. 2019]], p. 9).
- [P] Reasoning prompts and a player's (not an optimiser's) knowledge make
  simulated players more human-like in difficulty
  ([[sources/xiao-yang-2024-llm-difficulty-testers|Xiao & Yang 2024]], pp. 10–11).
- [E] An adversarial player trying to break the story is an effective stress
  test of narrative commitments ([[sources/ma-2026-ncp-bench|Ma et al. 2026]], pp. 1, 3).
- [T] To count as a separate judge, a persona needs a different *information*
  base, not only a different voice; personas that share one model share its
  errors ([[sources/kim-2025-correlated-errors-llms|Kim et al. 2025]], Sec. 3.2;
  [[concepts/independence-of-judges]]).
- [S] A persona starts each run with no memory of the game, so it is "fresh" in
  the narrow sense of [[concepts/fresh-testers]]. Because personas share priors
  with each other and with the author's model family, that freshness covers
  first-contact *behaviour* (where it stalls, what it misreads), not whether a
  stranger would care.

## Contradictions

> [!contradiction] Hand-written versus data-derived personas
> MeepleLM and AutoBG derive personas from scraped reviews; the studio writes
> them by hand (repo rule 4 takes the idea only). Hand-written personas have no
> empirical grounding of their own; data-derived ones carry a self-selected
> review population's biases. Neither has been validated on IF.

> [!contradiction] The house is mostly the persona kind models simulate worst
> MeepleLM's general models do well on systems-minded players and badly on
> experience-driven ones (p. 43). An IF house is mostly experience-driven
> (the reader there for one character, the tired skimmer, the one who wants to
> be unsettled). And persona feedback goes generic exactly where a design is
> most original (AutoBG, p. 8). The house is likely to be least reliable where
> the Author most needs it.

> [!studio] The house and the witness loop ([[studio/studio-mode-architecture]], E3; [[studio/lessons-from-the-witness-loop]], §2)
> E3's house plays the compiled game turn by turn and reports behaviour, with
> an "against the author" persona that matches NCP-Bench's adversarial player.
> The workshop adds: a house persona told what the game is about is not
> playing blind, so briefings must not smuggle in the design under test; and
> one showing is not a measurement.

## Related

[[concepts/llm-playtesters]] · [[concepts/player-types-and-personas]] ·
[[concepts/judge-reliability]] · [[concepts/independence-of-judges]] ·
[[concepts/fresh-testers]] · [[concepts/playtesting]] ·
[[concepts/quit-points-and-drop-off]] · [[frameworks/mda]] ·
[[frameworks/bartle-and-player-typologies]]

## Use

### Author side

None directly; persona definitions are instrument material and never reach
the handbook. The craft neighbour is on [[concepts/player-types-and-personas]]:
know which players each branch or mechanic is for and whom it costs.

### Instrument side

- Collect and report reactions per persona; never average them away; report
  per-persona minimum with the mean.
- Treat persona reactions to novel mechanics or unusual structures as
  low-confidence and route them to human sessions.
- Include an adversarial "break the story" persona.
- Vary what each persona knows or attends to, not only its voice, and log the
  model behind each one.
- Brief personas as players: no designer view, no statement of what the game is
  about beyond what a player would see.
- Test whether each persona's behaviour is consistent with its written
  definition before reading its reactions as data.
