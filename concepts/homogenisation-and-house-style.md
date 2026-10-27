---
title: Homogenisation and house style
type: concept
status: draft
domains: [llm-authorship, structure, process, evaluation]
feeds: [handbook, instruments]
evidence: empirical
tags: [homogenisation, house-style, convergence, cliche, structure-choice, cross-model, d0-hub, correlated-errors, monoculture, design-values]
sources: ["[[sources/anderson-2024-homogenization-creative-ideation]]", "[[sources/wenger-kenett-2025-creative-homogeneity]]", "[[sources/li-2025-cardiverse]]", "[[sources/sun-2025-drama-llama]]", "[[sources/li-2026-autobg]]", "[[sources/gallotta-2024-llms-and-games-survey]]", "[[sources/smith-whitehead-2010-expressive-range]]", "[[sources/jiang-2026-opengame]]", "[[sources/kim-2025-correlated-errors-llms]]", "[[sources/macklin-sharp-2016-design-values]]"]
created: 2026-10-08
updated: 2026-10-26
---

# Homogenisation and house style

## Definition

**Homogenisation** is the tendency of LLM output to converge on a narrow band
of ideas, mechanics, structures and phrasings: within one model across prompts
and samples, and across different models. A **house style** is that
convergence seen in one system's body of work, recognisable whatever the brief.
The defining test is *pitch-independence*: a shape that would be right for some
pitches becomes a house style when it appears for all of them.

It shows at several grains, and the literature has measured only some:

| Grain | Measured in | Evidence |
|---|---|---|
| ideas | Anderson et al. 2024 | [E] |
| short creative answers, across models | Wenger & Kenett 2025 | [E] |
| mechanics (card games) | Li et al. 2025 | [E] |
| phrasing across revisions | Li et al. 2026b | [E] |
| cliché noticed by authors | Sun et al. 2025 | [E] |
| errors on knowledge questions, across models | Kim et al. 2025 | [E] |
| **game structure (shape)** | studio G1 only | [E], n = 8, see caveat |

## Origin

Creativity-support research named the effect for ideation (Anderson, Shah and
Kreminski, 2024) and extended it across model families (Wenger and Kenett,
2025). Game-generation work found the same at the level of mechanics
(Cardiverse). The method for seeing a generator's habits is older:
expressive-range analysis (Smith and Whitehead, 2010; see
[[concepts/expressive-range]]).

## Claims

### Convergence is real and group-level

- [E] Across 36 users, ideas made with ChatGPT were less distinct from one
  another than ideas made with the Oblique Strategies card deck, though each
  user's own set was equally varied with either tool
  ([[sources/anderson-2024-homogenization-creative-ideation|Anderson et al. 2024]], p. 1).
  Homogenisation is a *between-outputs* property: it cannot be seen inside one
  piece of work.
- [E] The same users produced more ideas, in more detail, and felt less
  responsible for them (same, p. 1).
- [E] Responses of different LLMs to creativity tests resemble each other far
  more than humans' responses resemble each other's, controlling for format
  ([[sources/wenger-kenett-2025-creative-homogeneity|Wenger & Kenett 2025]], pp. 1, 5).
- [E] Models from the same family are only slightly more alike than models
  from different families, so switching model is not a reliable route to
  variety (same, p. 12).
- [E] Convergence extends to **errors**. Across more than 350 models, wrong
  answers coincide far above chance, and the most capable models converge most,
  across providers too ([[sources/kim-2025-correlated-errors-llms|Kim et al. 2025]],
  Sec. 3.2). This is the error-side twin of idea homogenisation, and it means a
  panel of differently named models buys less independence than its variety of
  names suggests. (Knowledge questions, not creative work.)
- [E] **Monoculture.** When many screeners share one model, or resemble one
  another, the same candidates are excluded everywhere (same, Sec. 5). Our
  reading [S]: a structural analogue of a house style that rejects the same
  unusual design every time it is judged.

### In games specifically

- [E] Sampling a fixed prompt repeatedly gave card-game variants more similar
  to one another than any other method tested
  ([[sources/li-2025-cardiverse|Li et al. 2025]], p. 8).
- [E] Meta-prompts asking for more creativity did not significantly move
  variants away from known games (same, p. 8).
- [E] Swapping one named mechanic for a related one (via a mechanics graph)
  lowered similarity to known games for the most derivative variants and
  reduced self-repetition (same, p. 8).
- [E] Three of six experienced IF authors found an LLM storylet system's output
  clichéd while praising its coherence
  ([[sources/sun-2025-drama-llama|Sun et al. 2025]], p. 4).
- [T] Fully runtime LLM narration tends toward homogeneous content (same, p. 2).
- [E] Designers using an LLM board-game assistant complained of repetitive
  phrasing across iterations (8 of 30)
  ([[sources/li-2026-autobg|Li et al. 2026b]], p. 8).
- [P] Stories prompted with no specification of style or substance tend to
  feel generic
  ([[sources/gallotta-2024-llms-and-games-survey|Gallotta et al. 2024]], p. 6).

### Why

- [T] A model refracts its input through learned patterns; distinct output needs
  input distinctive enough to separate one request from another
  ([[sources/anderson-2024-homogenization-creative-ideation|Anderson et al. 2024]], p. 9).
- [E] A small, late implementation detail can produce a strong, unintended bias
  in everything a generator makes, visible only when the outputs are plotted
  together ([[sources/smith-whitehead-2010-expressive-range|Smith & Whitehead 2010]], p. 4).
- [T] Templates stabilise structure and also fix a shape: OpenGame's project
  skeletons narrow the generation search space
  ([[sources/jiang-2026-opengame|Jiang et al. 2026]], p. 2).

## Contradictions and cautions

> [!contradiction] Asking for variety versus changing a named element
> Cardiverse finds that "be more creative" prompting does not move output
> ([[sources/li-2025-cardiverse|Li et al. 2025]], p. 8). A fold that simply
> tells the Author to vary its structures risks the same null. Cardiverse
> (swap one named mechanic) and Anderson (draw out more specific intent) both
> point instead at a **deliberate change to a named structural element** or a
> **more particular brief**. See [[concepts/intent-elicitation]].

> [!question] A stance as a deliberate constraint
> [S] A named design stance (a small set of declared design values held for a
> project) is a deliberate, specific constraint of the kind Cardiverse found
> does move output, unlike asking for creativity. Macklin and Sharp's exercise
> of changing three of a game's values and redesigning
> ([[sources/macklin-sharp-2016-design-values|Macklin & Sharp 2016]], p. 4) [P]
> is a ready-made way to force divergence. Testable: run the same brief under
> two stances and measure the difference between samples. See
> [[concepts/design-values-and-lenses]].

> [!contradiction] Convergence is not automatically a fault
> A hub can be the right shape for a wayfinding pitch. The finding is not
> "hubs are bad" but "the shape did not move when the pitch did". The test
> needs pitches whose natural shapes differ.

> [!studio] Confirmed, and extended, by G1 ([[studio/d0-baseline-findings]], §2)
> Sonnet d0 produced hub / Open Map structure for **all 8 walkable games**,
> including `lost-links`, an 18-hole course whose natural shape is a string of
> pearls (or a Gauntlet with optional loops). The literature documents
> convergence of ideas, mechanics and phrasing; G1 adds **structural**
> convergence of game shape, which no paper we found measured. The d0 page
> reads it as the strongest argument for the brief's requirement to declare a
> structure pattern by name and justify it against the pitch
> ([[frameworks/ashwell-choice-patterns]], [[concepts/branching-structure]]).
>
> Phrase-level house style showed up too: the full-scan guard "failed" on a
> stock descriptive phrase that Gemma output shares with 16 untouched
> character scenario files, and that also opens a `world.json` entry in both
> Weird Tales consultant packages (§4). A scan cannot tell a leak from a
> cliché both sides always had; the guard was rescoped to changed files.

> [!warning] How much of the d0 hub style is real? (caveat, [S])
> Two artefacts could inflate the finding, and the d0 page flags both (§2):
> 1. **The pitch set.** All three dev pitches (`dead-letter-office`,
>    `lost-links`, `mirror-halls`) are "lost, find the way home" navigation
>    premises, which invite a hub. The witness loop already warned that probe
>    drafters drift toward easy targets and that pitch writers should be
>    checked for sameness ([[studio/lessons-from-the-witness-loop]], §2).
> 2. **The classifier order in `graph.js`.** The graph reader tests
>    `cyclic && hubs` *first*: any game with a cycle and one unit of
>    in-degree ≥ 3 and out-degree ≥ 3 reads as Open Map before any other
>    pattern is tried. A Gauntlet with one busy junction could be labelled a
>    hub.
>
> And n = 8 from one model and one prompt. A non-spatial pitch set, plus a
> reader that scores the *distance to each pattern* rather than taking the
> first match, would test it. Until then, treat "pitch-independent hub house
> style" as probable but unproven.

> [!question] Do the local models share the default?
> Wenger and Kenett predict they will. Gemma and Qwen games mostly fail the
> gate, so the comparison cannot be made yet.

## Related

[[concepts/expressive-range]] · [[concepts/intent-elicitation]] ·
[[concepts/human-ai-co-design]] · [[concepts/branching-structure]] ·
[[concepts/storylets-and-qbn]] · [[concepts/design-vision-and-framing]] ·
[[concepts/variety-and-cohesion]] · [[concepts/independence-of-judges]] ·
[[concepts/design-values-and-lenses]] · [[frameworks/ashwell-choice-patterns]] ·
[[lit/kreminski-max-and-collaborators]]

## Use

### Author side

- Treat the first shape that comes to mind as the common one. Name it, then
  work out the shape from the pitch's particulars (its promise, its pacing, its
  place, how its story moves through time) and say why the chosen shape fits
  this pitch better, or why the first instinct was right after all.
- Get variety by changing one named element on purpose (a pattern, a
  mechanic, where the story's pressure comes from), not by resolving to be
  original.
- When a project declares its design values, let them decide between options,
  so the work leans where those values point rather than toward the common
  default.
- Draw distinctiveness from the brief: the director's pillars, the specific
  fear, the one image only this game has. The more particular the input, the
  less generic the work.
- Prefer the project's own vocabulary to stock phrasing. When a phrase arrives
  too easily, ask whether it belongs to this world or to every world.

### Instrument side

- **Between-pitch similarity** per spec version: structure class, graph
  statistics, prose n-gram or embedding overlap across games from different
  pitches. **Within-pitch similarity** across samples of one pitch.
- **Cross-model overlay**: plot Sonnet, Gemma and Qwen on the same axes; do not
  treat them as independent samples of design space.
- Classify structure by **distance to every pattern**, not first match, so the
  house-style signal is not an artefact of classifier order.
- A pitch set that spans natural shapes (non-spatial, time-driven, pressure-
  driven) before any house-style claim is repeated.
- **Stock-phrase probe** against a commons list, separating *leak* from
  *shared cliché*; phrasing overlap across revisions of one game.
- Check that gates and judges do not themselves narrow the range (see
  [[concepts/expressive-range]]).
- **Stance contrast:** the same brief under two declared stances; report the
  between-sample difference against the within-stance spread.
