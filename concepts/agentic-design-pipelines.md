---
title: Agentic and multi-agent design pipelines
type: concept
status: draft
domains: [llm-authorship, process, evaluation]
feeds: [handbook, instruments]
evidence: mixed
tags: [multi-agent, roles, seats, templates, debug-protocol, redundancy, what-was-validated]
sources: ["[[sources/chen-2023-gamegpt]]", "[[sources/jiang-2026-opengame]]", "[[sources/li-2026-autobg]]", "[[sources/earle-2025-scriptdoctor]]", "[[sources/gallotta-2024-llms-and-games-survey]]", "[[sources/hu-2024-scenecraft]]", "[[sources/panickssery-2024-llm-self-preference]]", "[[sources/kim-2025-correlated-errors-llms]]"]
created: 2026-10-08
updated: 2026-10-29
---

# Agentic and multi-agent design pipelines

## Definition

Systems that split game creation across several LLM roles (planner, writer,
reviewer, coder, tester, critic, persona), with tools and feedback loops
between them. The studio's seats (designer, pen, instruments, house, judge,
consultants) are one such pipeline. The useful question to ask of any of them
is **what it validated**: build, features present, rules text, or play.

## Origin

Multi-agent software frameworks (MetaGPT, ChatDev) applied to games from 2023
([[sources/chen-2023-gamegpt|Chen et al. 2023]]); agentic coding for whole
games ([[sources/jiang-2026-opengame|Jiang et al. 2026]]); design assistants with
critic and persona modules ([[sources/li-2026-autobg|Li et al. 2026b]]).

## Claims

- [P] GameGPT pairs executor roles with reviewer roles, splits long scripts into
  short snippets, and names redundancy (unneeded tasks and code) as a failure
  distinct from hallucination; it reports no evaluation
  ([[sources/chen-2023-gamegpt|Chen et al. 2023]], pp. 1, 3, 6).
- [E] OpenGame's project skeletons and accumulating debug protocol stabilise
  multi-file game builds; its benchmark measures build health, visual usability
  and intent alignment only
  ([[sources/jiang-2026-opengame|Jiang et al. 2026]], pp. 2, 7).
- [E] A four-module board-game assistant (ideation dialogue, writer, MDA critic,
  persona) beat a frontier model on its own critic and persona metrics; nothing
  was played ([[sources/li-2026-autobg|Li et al. 2026b]], pp. 2, 7, 9).
- [E] ScriptDoctor adds a brainstorming agent and a solver to the
  generate–compile loop; the solver, not the brainstormer, is what tells
  playable from unplayable
  ([[sources/earle-2025-scriptdoctor|Earle et al. 2025]], pp. 2–3).
- [E] SceneCraft, a Blender scene builder, runs two loops: an inner one
  (render, critique by a vision-language model, revise) and an outer one that
  merges fixes that keep recurring into a reusable library. It improved later
  scenes without fine-tuning ([[sources/hu-2024-scenecraft|Hu et al. 2024]],
  Sec. 2.4, Table 1). The outer loop parallels OpenGame's accumulating debug
  protocol ([[sources/jiang-2026-opengame|Jiang et al. 2026]], p. 2).
- [T] The designer role (outside the game's runtime) is the one the 2024 survey
  found had seen least success beyond suggestion
  ([[sources/gallotta-2024-llms-and-games-survey|Gallotta et al. 2024]], pp. 2, 9).

## Contradictions

> [!studio] What pipelines check ([[studio/studio-mode-architecture]], Part A)
> The spec's reading is that GDD-generating and agentic pipelines check
> structure or build, never whether the design is good. Verified against the
> sources: GameGPT reports not even build rates; OpenGame measures build,
> visuals and requested features; AutoBG reads rules text and plays nothing.
> The studio's claim is the missing layer: executable play (walkers, house)
> scored on instruments the designer never sees.

> [!contradiction] Templates: stability or a fixed shape
> OpenGame's skeletons stabilise structure (p. 2). G1's d0 already behaves as
> if it had one template, hub / Open Map ([[studio/d0-baseline-findings]], §2;
> with the caveats on [[concepts/homogenisation-and-house-style]]). A template
> library makes the shape explicit and choosable; a single template makes it a
> house style.

> [!contradiction] Who looks at the render?
> SceneCraft's critic is a separate call, but from the same model family as the
> builder (Hu et al. 2024, Sec. 2.3). Self-preference
> ([[sources/panickssery-2024-llm-self-preference|Panickssery et al. 2024]]) and
> correlated errors ([[sources/kim-2025-correlated-errors-llms|Kim et al. 2025]])
> predict that a same-model critic misses what the builder missed. The paper
> does not test a critic from a different model, so the size of the loss is
> unknown. See [[concepts/independence-of-judges]].

> [!studio] Direction and execution are separate capabilities
> In the witness loop a director writing his own scene broke his own design law
> within about 900 characters; the transfer is to keep the designer and pen
> seats split even when one model could fill both
> ([[studio/lessons-from-the-witness-loop]], §7).

> [!studio] **The executor's self-report** ([[field-reports/out-of-bounds-2026-10-29-revision-claims-need-a-second-reader]]).
> [P]. At Out of Bounds, author seats answering a critique reported more fixed
> than a separate reader confirmed, and a narrow pass changed things it was not
> asked to. The reviewer role checks the report as well as the work: what was
> claimed, and what else moved.

> [!studio] **No design through the repair channel** ([[field-reports/out-of-bounds-2026-10-29-build-fixes-must-not-carry-design]]).
> [P]. At an Out of Bounds gate a break-in finding that changed a rule was
> relayed straight to the builder; the build then departed from the document
> under test and the behaviour went unread. The same split as above, from the
> other side: a fix that changes what the rules allow goes to the author seat.

## Related

[[concepts/generate-and-test]] · [[concepts/compile-vs-correctness]] ·
[[concepts/judge-reliability]] · [[concepts/human-ai-co-design]] ·
[[concepts/persona-simulation]] · [[concepts/game-design-document]] ·
[[concepts/render-and-inspect]] · [[concepts/independence-of-judges]]

## Use

### Author side

- Cut anything that does nothing for play: a unit, a variable, a passage or a
  task that no route needs.
- Keep the designing and the writing as separate passes: decide what a unit
  must do before writing it, and judge the written unit against that decision.
- When working from a skeleton, choose the skeleton from the pitch, not from
  the last project.

### Instrument side

- Of any pipeline paper, ask what was validated: build, features present, rules
  text, or play; grade its evidence accordingly.
- Redundancy check: unused knots, unread variables, duplicate passages.
- Per seat, log what it actually received (after truncation) and what it
  returned.
- Log which model fills each building and critic seat; where a critic shares the
  builder's model, mark its verdicts as non-independent.
