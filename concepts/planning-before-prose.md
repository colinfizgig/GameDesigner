---
title: Planning before prose
type: concept
status: draft
domains: [llm-authorship, structure, process, narrative]
feeds: [handbook, instruments]
evidence: mixed
tags: [structured-intermediate-representation, design-brief, state-model, turning-points, external-graph, schema-first, unit-grain]
sources: ["[[sources/liu-tatar-2026-mage]]", "[[sources/huang-2025-what-if]]", "[[sources/ma-2026-ncp-bench]]", "[[sources/gallotta-2024-llms-and-games-survey]]", "[[sources/cormio-2024-design-approaches-conversations]]", "[[sources/level-design-book]]"]
created: 2026-10-08
updated: 2026-10-08
---

# Planning before prose

## Definition

Committing to an explicit **structural representation** of a game (its units,
the state each choice sets and which later unit reads it, the turning points
every route must answer, what earns each ending) *before*, and separately
from, writing the surface text. Generation is then conditioned on the
structure, and the structure can be checked on its own. This page also holds
the computing term for the same move, a **structured intermediate
representation** (IR): a plan in a form that code can read, check or render.

The opposite is writing the game straight from the pitch, with the structure
left implicit in the prose and re-inferred each time it is needed.

## Origin

Three lines meet here. (1) LLM code generation: MAGE's IR experiment
([[sources/liu-tatar-2026-mage|Liu & Tatar 2026]]). (2) LLM branching narrative:
WHAT-IF's plot-point anchors and external graph
([[sources/huang-2025-what-if|Huang et al. 2025]]) and NCP-Bench's diagnosis of
implicit state ([[sources/ma-2026-ncp-bench|Ma et al. 2026]]). (3) Human design
practice: designers' whole-game-first habit
([[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]]) and
the level designer's beat sheet ([[sources/level-design-book|Level Design Book]]).

## Claims

### A plan restores what direct generation loses

- [E] Conditioning code generation on a behaviour-level structural plan raised
  mechanism F1 from about 0.12 to 0.82–1.00
  ([[sources/liu-tatar-2026-mage|Liu & Tatar 2026]], p. 2).
- [E] The cost: runtime pass fell from 43% to 14%; a plan gives more surface on
  which to make errors (same, p. 2). See [[concepts/compile-vs-correctness]].
- [E] A behaviour-only plan and a full-scene plan were statistically
  indistinguishable on every axis: extra detail had saturated (same, pp. 1–2).
  The plan's value lies in fixing *what changes and what is reached*, not in
  exhaustive specification.

### Anchors keep branching from drifting

- [P] Without structure, alternate storylines either wander far from the source
  or stall in detail; anchoring every alternate on three plot points (inciting
  incident, crisis, climax) kept pacing and character development on track
  ([[sources/huang-2025-what-if|Huang et al. 2025]], p. 4).
- [P] Plain prompting hyper-focuses on the altered decision and turns the rest
  of the story into the small steps of one plan (same, p. 6).
- [P] Holding the whole branching tree in an external graph, read by later
  prompts, kept later generation consistent and doubled as the final IF
  structure (same, p. 1).

### Implicit state drifts

- [T] LLM narrators fail long-horizon consistency because they reconstruct the
  world from the transcript each turn rather than tracking it explicitly;
  errors accumulate ([[sources/ma-2026-ncp-bench|Ma et al. 2026]], p. 9).
- [T] Supplying the current environment state reduces hallucination in LLM
  narration ([[sources/gallotta-2024-llms-and-games-survey|Gallotta et al. 2024]], p. 4).

### Human designers plan the whole first

- [E] 8 of 11 interviewed designers start from an overall view of the game and
  only then define smaller parts; 7 of 11 called detail-first work
  counterproductive
  ([[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]], pp. 13–14, 16).
- [E] 7 of 11 name a planning step whose main output is a design document that
  carries the vision through development (same, pp. 13, 19).
- [P] Beat sheets and intensity graphs plan a level's order and intensity before
  it is built ([[sources/level-design-book|Level Design Book]], Pacing).

## Contradictions

> [!contradiction] Plan first versus plans go stale
> The Level Design Book warns that pacing plans go stale: they align a team
> early, but the built and playtested level must win over the planned one
> ([[sources/level-design-book|Level Design Book]], Pacing, "Against pacing").
> Cormio's designers likewise test each idea immediately after conceiving it
> ([[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]],
> pp. 17–18), and the literature they cite criticises the design document as a
> poor fit for iterative work (p. 19, citing Dormans and Keith). MAGE and
> WHAT-IF say plan first. The two resolve if the plan is a **living map**:
> fixed at the level of vision and structure, revised when play contradicts
> it, and always revised before the prose that depends on it (Cormio's "fix
> the frame, flex the means"; [[frameworks/balancing-permanence-and-change]]).

> [!contradiction] Correctness versus build rate
> Planning helps correctness at a cost in first-pass build rate (MAGE, p. 2).
> No source shows whether the same trade holds for ink; it should be expected
> and pre-registered, not read as failure.

> [!studio] What d0 says about grain ([[studio/d0-baseline-findings]])
> - **Whole-game-in-one-reply is the wrong grain** (§2, implication 3): 36–128K
>   output tokens per reply, truncation, and games too big to walk completely
>   (7 of 8 exhaustive walks hit the 150,000-state bound). The G2 per-unit loop
>   (brief → unit → gates → bank) is a planning-before-prose architecture and
>   also the budget fix.
> - **The local models cannot author ink bare** (§3, §5). The open path the
>   d0 page names is a **schema-first pen**: a structured representation (a
>   JSON storylet table) that code renders to ink. MAGE is the most direct
>   published support for trying it; it is also listed as a question for Colin
>   ([[studio/open-decisions-and-next-steps]], §D).
> - **The design brief is the plan.** Spec C2 asks the designer for a named
>   structure pattern, a state model (what writes and reads each variable),
>   endings and what earns each, a pacing plan, gating, and per-unit briefs
>   that state what each choice changes in state
>   ([[studio/studio-mode-architecture]], C2). The D5 ledgers are WHAT-IF's
>   external graph, kept live.

> [!question] How much plan is enough?
> MAGE found saturation beyond behaviour-level detail. The equivalent question
> for the brief: does a state model plus turning points capture most of the
> gain, with beat-by-beat intensity plans adding little? Testable one brief
> element at a time.

## Related

[[concepts/compile-vs-correctness]] · [[concepts/consistency-and-state-errors]] ·
[[concepts/state-tracking]] · [[concepts/branching-structure]] ·
[[concepts/kernels-and-satellites]] · [[concepts/critical-path]] ·
[[concepts/storylets-and-qbn]] · [[concepts/game-design-document]] ·
[[concepts/design-vision-and-framing]] · [[concepts/iterative-design]] ·
[[concepts/pacing-and-intensity]] · [[frameworks/ashwell-choice-patterns]]

## Use

### Author side

- Draw the map before writing the scenes: the units, the state each choice
  sets and which later unit reads it, the turning points every route has to
  reach in its own way, and what earns each ending.
- Plan at the level of behaviour (what changes, what becomes reachable, what
  the player can and cannot do next). Leave wording and description for the
  writing pass.
- Branch from what the protagonist wants at a decision; a changed want gives
  the new route its own direction.
- Write prose to the map one unit at a time, keeping the map beside you. When
  writing shows the map is wrong, change the map first and then the prose that
  depends on it.
- Keep every fact that later text relies on in the map, not only in the prose.

### Instrument side

- **Plan-versus-build audit**: every planned variable written somewhere and
  read somewhere later; every route reaches each declared turning point; no
  text is reached under a state its path did not set.
- **Declared versus observed structure**: graph distance between the declared
  pattern and the built one.
- **Drift probe**: summarise each route and check it against the premise and
  the map.
- Pre-register that a planning fold may lower first-pass compile rate while
  raising reachability and state use.
- For a schema-first pen, measure the renderer separately from the plan, so a
  rendering bug is not read as a design failure.
