---
title: AI as a gameplay component
type: concept
status: draft
domains: [mechanics, systems, llm-authorship, narrative]
feeds: [handbook, instruments]
evidence: mixed
tags: [game-ai, npc, companion, runtime-llm, game-master, mda]
sources: ["[[sources/mda-framework]]", "[[sources/gallotta-2024-llms-and-games-survey]]", "[[sources/sun-2025-drama-llama]]", "[[sources/ma-2026-ncp-bench]]", "[[sources/huang-2026-narra-gym]]"]
created: 2026-10-08
updated: 2026-10-08
---

# AI as a gameplay component

## Definition

Agent behaviour inside a game (an opponent, a companion, an NPC, a drama
manager, a live LLM narrator) treated as a component like any other: its worth
lies only in the dynamics and the experience it produces in play, not in how
clever it is in isolation. This is distinct from AI *outside* the game (as
designer, assistant or tester), which the rest of this cluster covers.

## Origin

MDA's closing argument ([[sources/mda-framework|Hunicke et al. 2004]],
pp. 4–5); the 2024 survey's split between LLM roles inside and outside a game's
runtime ([[sources/gallotta-2024-llms-and-games-survey|Gallotta et al. 2024]], p. 2).

## Claims

- [T] AI components are tempting to idealise as black boxes portable across
  projects, but no game component can be evaluated apart from its effect on
  system behaviour and player experience
  ([[sources/mda-framework|Hunicke et al. 2004]], p. 4).
- [T] There are no "AI mechanics" as such: an agent's apparent intelligence or
  coherence comes from its logic interacting with the gameplay logic (same,
  p. 5).
- [P] In MDA's babysitter example, changing the aesthetic target (discovery for
  young children; narrative and challenge for older players; fantasy and
  near-submission for a stealth game) required new navigation, reasoning and
  coordination behaviour, not just new content (same, pp. 4–5). The first pass
  specifies the baby's behaviour by the emotions it should show (surprise, fear,
  anticipation) rather than by skill (p. 4).
- [T] LLMs can sit inside a game as player, NPC, game master or a mechanic in
  their own right ([[sources/gallotta-2024-llms-and-games-survey|Gallotta et al. 2024]], p. 2).
- [T] Fully runtime LLM narration lowers authoring cost but tends toward
  homogeneous content and weak authorial control
  ([[sources/sun-2025-drama-llama|Sun et al. 2025]], p. 2).
- [E] LLM narrators under free-form player action fail to keep a story's
  commitments over long horizons ([[sources/ma-2026-ncp-bench|Ma et al. 2026]], pp. 1, 3),
  and fluent live story partners collapse for particular users while scoring
  well on average ([[sources/huang-2026-narra-gym|Huang et al. 2026]], pp. 1, 9).

## Contradictions

> [!contradiction] Live AI versus authored content
> Runtime LLM components promise responsiveness and pay for it in consistency
> and control (Ma et al.; Sun et al.). Hand-authored behaviour is controllable
> and finite. Drama Llama sits between, with authored conditions and generated
> scenes, and its authors found the firing felt unreliable (Sun et al., p. 4).
> See [[concepts/drama-management]].

> [!studio] The studio sidesteps runtime AI
> Studio mode compiles to fixed ink: no model runs inside the shipped game
> ([[studio/studio-mode-architecture]], Part B). LLMs appear as players (house,
> consultants who "play") and as authors, not as components. The concept
> still governs any companion or antagonist the Author designs in ink: its
> behaviour is authored state and text, judged by what the player feels when it
> acts.

## Related

[[concepts/character-and-companions]] · [[concepts/emergent-dynamics]] ·
[[concepts/drama-management]] · [[concepts/consistency-and-state-errors]] ·
[[concepts/aesthetics-of-play]] · [[frameworks/mda]] · [[lit/hunicke-robin]]

## Use

### Author side

- Specify each companion, antagonist or NPC by the feeling its actions should
  produce in the player (dread, trust, anticipation, relief), then derive what
  it does.
- When tone or audience changes, re-derive the agent's behaviour, not only its
  lines.
- Judge an agent by the moments it creates in play, not by how capable it is.
- If a live model is part of the game, give it the world's state explicitly
  and keep the story's commitments outside it, where authored conditions can
  hold them.

### Instrument side

- Measure agent behaviour by its effect on play: house reactions at the beats
  where the agent acts, against the feeling the brief declared for it.
- For any runtime model component: commitment survival under adversarial play,
  and per-persona minimum as well as mean.
