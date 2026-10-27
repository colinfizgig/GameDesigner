---
title: Compile is not correct
type: concept
status: draft
domains: [evaluation, llm-authorship, structure, mechanics]
feeds: [handbook, instruments]
evidence: empirical
tags: [compile-gate, build-pass, mechanism-adherence, validity-ladder, ink, walker, repair-loop, empty-success]
sources: ["[[sources/liu-tatar-2026-mage]]", "[[sources/earle-2025-scriptdoctor]]", "[[sources/todd-2024-gavel]]", "[[sources/jiang-2026-opengame]]", "[[sources/chen-2023-gamegpt]]", "[[sources/li-2025-cardiverse]]", "[[sources/li-2026-autobg]]", "[[sources/yang-2024-holodeck]]"]
created: 2026-10-08
updated: 2026-10-26
---

# Compile is not correct

## Definition

The gap between an artifact passing its syntactic or build checks and it doing
what the design intends. There are at least three rungs below quality: it
**builds**; it **can be played** from the start to an end; it **does what was
promised** (every declared mechanic used, every promised outcome reachable,
every element earning its place). Design quality sits above all three. In
generated games the gaps between rungs are wide, and the rungs can move in
opposite directions: the cheapest way to build cleanly is often to build
nothing much.

A degenerate case deserves its own name, **empty success**: an output passes a
gate because it is empty or inert (an empty file compiles; a program with an
empty initialiser runs).

## Origin

A measurement lesson from LLM game generation, 2024–2026. GAVEL's fitness
cascade separates the rungs ([[sources/todd-2024-gavel|Todd et al. 2024]]);
ScriptDoctor measures how steeply they fall
([[sources/earle-2025-scriptdoctor|Earle et al. 2025]]); OpenGame states it as
a problem of validating games rather than functions
([[sources/jiang-2026-opengame|Jiang et al. 2026]]); MAGE makes it the headline
([[sources/liu-tatar-2026-mage|Liu & Tatar 2026]]). The studio reached the same
lesson on its own data through `validateDraft` and the G0 harness
([[studio/d0-baseline-findings]]).

## Claims

### Build rate can run against correctness

- [E] Writing Unity C# straight from a natural-language description gave the
  highest runtime pass rate (43% mean, up to 80% for the strongest model) but a
  mechanism score (F1 about 0.12) no better than a no-trace baseline
  ([[sources/liu-tatar-2026-mage|Liu & Tatar 2026]], pp. 1–2).
- [E] Conditioning the same models on a behaviour-level structural plan cut the
  runtime pass rate to 14% while raising mechanism F1 to 0.82–1.00
  ([[sources/liu-tatar-2026-mage|Liu & Tatar 2026]], p. 2). See
  [[concepts/planning-before-prose]].
- [E] Unconditioned models write small, locally consistent, behaviourally empty
  programs (empty initialisers, one-object scenes) that satisfy the compiler
  ([[sources/liu-tatar-2026-mage|Liu & Tatar 2026]], p. 8).
- [T] A compile pass measures conformance to a language and API surface, not
  function; mechanism adherence has to be a first-class metric
  ([[sources/liu-tatar-2026-mage|Liu & Tatar 2026]], pp. 8–9). Caveat: the
  0.12 floor is partly shaped by a scoring convention for empty win paths
  (p. 7), so the size of the inversion is softer than the headline.

### The ladder falls steeply

- [E] GPT-4o with few-shot examples and chain of thought: 80% of PuzzleScript
  games compiled, 55% had at least one solvable level, 5% had every level
  solvable. Without examples, 30% compiled and none had a solvable level
  ([[sources/earle-2025-scriptdoctor|Earle et al. 2025]], p. 3).
- [E] GAVEL scores compile failure, unplayability and failure of cheap
  random-play filters as separate, graded penalties before any expensive
  playout is spent ([[sources/todd-2024-gavel|Todd et al. 2024]], p. 6).
- [E] A frequent generated-game failure is rules or components that play never
  uses ([[sources/todd-2024-gavel|Todd et al. 2024]], p. 9).
- [T] Compiled game code can still be unplayable, inert or mechanically
  incoherent; static unit tests are a poor fit for games
  ([[sources/jiang-2026-opengame|Jiang et al. 2026]], p. 2).
- [P] GameGPT names redundancy (unneeded tasks and code) as a failure separate
  from hallucination, and itself reports no measured results at all
  ([[sources/chen-2023-gamegpt|Chen et al. 2023]], pp. 1, 3).

### Play catches what reading misses

- [E] Simulating play and checking the log against the written rules catches
  code that does not do what its description says
  ([[sources/li-2025-cardiverse|Li et al. 2025]], pp. 8–9).
- [E] AutoBG's critic-gated revision certifies rulebooks as flaw-free by
  reading them; nothing is played
  ([[sources/li-2026-autobg|Li et al. 2026b]], pp. 2, 7, 9).

## Variants

What "correct" means changes with the medium: solvable levels (PuzzleScript),
mechanism F1 (Unity scenes), playable and balanced under playouts (Ludii board
games), and for ink: starts, no dead ends, every knot reachable, every variable
both written and read, every promised ending reachable.

**Spatial work** has its own ladder: the scene **builds**; it is
**geometrically valid** (no collisions, nothing out of bounds); it **reads as
intended from where the player stands**. The last rung needs someone to look
from the player's position ([[concepts/render-and-inspect]]) [S].

**Silent omission** is a 3D form of empty success. Holodeck's solver keeps
scenes collision-free by dropping any object that cannot be placed under its
hard constraints ([[sources/yang-2024-holodeck|Yang et al. 2024]], App. A.5)
[E]. A clean geometric pass can mean something is missing, so a valid scene has
to be checked against its list of what was asked for.

## Contradictions

> [!contradiction] "State of the art" versus design quality
> OpenGame reports state-of-the-art results on build health, visual usability
> and intent alignment ([[sources/jiang-2026-opengame|Jiang et al. 2026]],
> pp. 2, 7–8). None of the three measures design quality, and MAGE shows build
> metrics can move against correctness
> ([[sources/liu-tatar-2026-mage|Liu & Tatar 2026]], pp. 1–2). In this
> literature, "success" usually means *builds and contains the requested
> features*.

> [!contradiction] Rules-text critics versus play
> AutoBG gates revision on a critic that reads rules text
> ([[sources/li-2026-autobg|Li et al. 2026b]], p. 7). GAVEL, ScriptDoctor,
> Cardiverse and the studio gate on execution. G1 holds a game that reads as
> complete (all 18 promised holes written as knots) and strands 95% of random
> runs ([[studio/d0-baseline-findings]], §2): a reading critic has no way to
> see that.

> [!studio] Confirmed three times on d0 data ([[studio/d0-baseline-findings]])
> - **G0, hand-written fixture.** An empty ink file compiles. An orphaned knot
>   compiles silently. A loose end is only a *warning*, and dead-ends at
>   runtime (§1).
> - **G1, Sonnet d0.** 8/9 compile; 6/9 pass the graph gate. One compiling
>   `lost-links` game strands 95% of random runs at a dead end six choices in,
>   with 11 of 36 knots reachable (§2).
> - **Gemma compile-repair.** Both arms go from 0/9 to 9/9 compiling within
>   five rounds with size kept at about 100%, yet 16 of 18 rescued games fail
>   the graph gate, nearly all on dead ends the compiler reports only as
>   warnings (§4).
> - **Qwen.** The one game that compiled bare never starts: no top-level
>   divert, so every knot is unreachable (§5).
> - **Empty success, in the instruments.** The repair loop counted an empty
>   reply as a rescue, because an empty reply compiles. With `validateDraft`
>   run first, Qwen's rescues fell from 8 to 5 (§6). No paper we read names
>   this trap; it is the studio's addition to the literature.
>
> These are the IF counterparts of ScriptDoctor's 80% → 5% and MAGE's
> inversion. The d0 summary draws the same line: the walker, not the compiler,
> is the first honest instrument (§7).

> [!question] Will a planning step trade compile rate for correctness in ink?
> MAGE's structural plan cut runtime pass while restoring mechanism. If a
> structure-first fold does the same to ink, a first-pass compile drop is the
> expected price, not a failure. Pre-register it.

## Related

[[concepts/generate-and-test]] · [[concepts/planning-before-prose]] ·
[[concepts/agentic-design-pipelines]] · [[concepts/consistency-and-state-errors]] ·
[[concepts/state-tracking]] · [[concepts/gating-and-lock-and-key]] ·
[[concepts/critical-path]] · [[concepts/expressive-range]] ·
[[concepts/render-and-inspect]] ·
[[frameworks/gavel-metrics]] · [[lit/togelius-julian]]

## Use

### Author side

- Before writing a line, decide what each variable, item, lock and branch is
  for, and where play reaches it and uses it.
- Give every knot a way out: a divert, a choice, or a declared ending. At any
  hub the player comes back to, keep the choices available on every return so
  the hub never runs dry.
- Cut what play never touches. A variable nobody reads, or a room nobody can
  reach, is a promise the game does not keep.
- Write in the grain of the language: model unfamiliar constructs on forms
  you know work (the language's own documentation, hand-written examples).
- Treat "it runs" as the point where design checking begins.
- In a 3D scene, treat "no collisions" the same way: then look at it from where
  the player stands, and check that everything asked for is still there.

### Instrument side

- Report the ladder rung by rung, never one pass rate: non-empty
  (`validateDraft`) → compiles without errors → compiles without warnings →
  starts → no dead ends → every knot reachable → every declared variable
  written and read → every promised ending reachable → design measures.
- Every new script that counts successes runs `validateDraft` first, because an
  empty reply compiles.
- Report **size kept** beside every repair rescue, so a "fix" by deletion is
  visible.
- Return compiler warnings and the walker's hard failures (dead end at X,
  unreachable Y) to the repair seat as located failures.
- Redundancy probe: knots, variables or passages that no path needs.
- Pre-register that a structural-planning fold may lower first-pass compile
  rate while raising every later rung.
- For spatial builds, report the three rungs separately (builds, geometrically
  valid, reads from the player camera) and diff the placed objects against the
  requested ones, so silent omission shows.
