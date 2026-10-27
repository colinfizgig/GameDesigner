---
title: Generate-and-test
type: concept
status: draft
domains: [llm-authorship, evaluation, process, mechanics]
feeds: [handbook, instruments]
evidence: empirical
tags: [execution-loop, repair-loop, fitness-cascade, simulated-play, critic-gating, repair-ledger]
sources: ["[[sources/todd-2024-gavel]]", "[[sources/earle-2025-scriptdoctor]]", "[[sources/li-2025-cardiverse]]", "[[sources/li-2026-autobg]]", "[[sources/jiang-2026-opengame]]", "[[sources/chen-2023-gamegpt]]", "[[sources/browne-2012-ludi-evolutionary-game-design]]", "[[sources/nielsen-2015-rapp]]", "[[sources/smith-whitehead-2010-expressive-range]]", "[[sources/hu-2024-scenecraft]]", "[[sources/yang-2024-holodeck]]"]
created: 2026-10-08
updated: 2026-10-26
---

# Generate-and-test

## Definition

An authoring loop in which a generator proposes an artifact, the artifact is
**executed or played by code**, and the results (errors, solver or walker
outcomes, playout statistics) go back to the generator for repair or to a
selector for choice. Quality comes from the test, not from the generator's
opinion of its own work. The hard part is almost always the tester.

## Origin

Evolutionary game design (LUDI, [[lit/browne-cameron]]) and search-based
procedural generation ([[lit/togelius-julian]]) established the pattern before
LLMs; GAVEL, ScriptDoctor and Cardiverse put an LLM in the generator seat.

## Claims

### Testing by play

- [T] A game's nature emerges only in play, so fitness must come from
  self-play ([[sources/browne-2012-ludi-evolutionary-game-design|Browne 2012]], p. 6;
  [[sources/nielsen-2015-rapp|Nielsen et al. 2015]], p. 1).
- [E] Cheap structural filters (does it finish, is it fair, is it a sensible
  length) do most of the work: game length alone rejected over 95% of LUDI's
  evolved games, with few false positives
  ([[sources/browne-2012-ludi-evolutionary-game-design|Browne 2012]], pp. 6–7).
- [E] Only 17 of 57 plausible aesthetic measures predicted human rankings (same,
  p. 6): the expensive tests need calibration before trust.
- [E] Skill differentiation between strong and weak agents separates designed
  games from random ones; a do-nothing agent rarely succeeds in designed games
  ([[sources/nielsen-2015-rapp|Nielsen et al. 2015]], pp. 8–11).

### LLMs in the loop

- [E] GAVEL runs checks in cost order (compile, playable, cheap random-play
  filters, then expensive MCTS playouts), which keeps board-game search
  tractable ([[sources/todd-2024-gavel|Todd et al. 2024]], p. 6).
- [E] ScriptDoctor returns compiler errors and warnings, then a breadth-first
  solver's verdict on each level, to the LLM; human-written example games in
  the prompt were the strongest single lever
  ([[sources/earle-2025-scriptdoctor|Earle et al. 2025]], pp. 2–4).
- [E] Simulated play logs judged against the written rules catch code that does
  not match its description ([[sources/li-2025-cardiverse|Li et al. 2025]], pp. 8–9).
- [E] Critic-gated revision with a stopping rule converged fast: a third of
  rulebooks passed first time, the rest took about 1.3 rounds on average
  ([[sources/li-2026-autobg|Li et al. 2026b]], p. 7).
- [E] A debugging protocol that accumulates verified fixes lets an agent stop
  rediscovering the same integration bugs
  ([[sources/jiang-2026-opengame|Jiang et al. 2026]], p. 2).
- [P] GameGPT proposes candidate generation plus testing in a virtual
  environment but reports no measurements
  ([[sources/chen-2023-gamegpt|Chen et al. 2023]], p. 6).
- [E] The selector shapes what survives: one of Launchpad's critics collapsed the
  generator's range, the other kept it
  ([[sources/smith-whitehead-2010-expressive-range|Smith & Whitehead 2010]], p. 6).
- [E] **3D scenes, tested by looking.** SceneCraft renders each Blender build and
  has a vision-language critic compare the render with the description, then
  revises both the scene code and the numeric checks. In its ablation the
  constraint score fell from 88.9 (full system) to 64.5 without the fix library,
  and to 26.1 with the visual loop removed as well, the largest single step
  ([[sources/hu-2024-scenecraft|Hu et al. 2024]], Sec. 2.3, Table 1; rows read as
  cumulative). Small benchmark (20 held-out queries).
- [E] **3D scenes, tested by construction.** Holodeck never looks: a solver
  enforces hard constraints (no collision, in bounds) and relaxes soft ones, so
  the layout is valid by construction
  ([[sources/yang-2024-holodeck|Yang et al. 2024]], App. A.5). The price is that
  objects that do not fit are silently dropped (same); see
  [[concepts/compile-vs-correctness]].

## Contradictions

> [!contradiction] Test by reading or test by play
> AutoBG's loop is gated by a critic reading rules text and never by play
> ([[sources/li-2026-autobg|Li et al. 2026b]], p. 9, stated limit). GAVEL,
> ScriptDoctor, LUDI and the studio gate on execution. AutoBG's critic was also
> trained by the same group on similar data, so "flaw-free" is self-assessed.
> Text-critic loops can certify designs that strand players; see
> [[concepts/compile-vs-correctness]].

> [!contradiction] Skill gap as a quality proxy
> RAPP treats a large strong–weak gap as a sign of design
> ([[sources/nielsen-2015-rapp|Nielsen et al. 2015]], p. 2). [S] For
> mood-driven or low-stakes narrative a small gap may be intended, so the proxy
> needs a per-project expectation set in advance (our reading, noted as a limit
> on the source page; see [[concepts/meaningful-choice]]).

> [!studio] The studio's loop, so far ([[studio/d0-baseline-findings]], §4)
> The compile-repair experiment is generate-and-test with the cheapest tester:
> repair note `r0.1` carries **compiler errors only**, with offending lines
> quoted. It rescued every local game's syntax (18 of 18 within five rounds,
> size kept) and none of their play (16 of 18 still fail the graph gate). The
> d0 page's next layer is ScriptDoctor's solver rung: hand back the warnings
> *and* the walker's hard failures ("dead end at X", "unreachable Y"). Its
> second lesson matches the workshop's on feedback form: exact, located,
> mechanical feedback converges
> ([[studio/lessons-from-the-witness-loop]]). The window result (Qwen's 12K
> context stopped 7 of 9 repairs) makes context size a parameter of the loop.

## Related

[[concepts/compile-vs-correctness]] · [[concepts/expressive-range]] ·
[[concepts/llm-playtesters]] · [[concepts/agentic-design-pipelines]] ·
[[concepts/iterative-design]] · [[concepts/playtesting]] ·
[[concepts/meaningful-choice]] · [[concepts/false-choice]] ·
[[concepts/render-and-inspect]] ·
[[frameworks/gavel-metrics]]

## Use

### Author side

- Treat each draft as a hypothesis that play will test, and say in advance what
  you expect play to show.
- When feedback names a specific failure (a dead end, an unreachable room, a
  variable that is never read), fix it where it starts rather than rewriting
  around it, and keep what already works.
- In skill-based designs, make attentive play do clearly better than careless
  play, keep outcomes uncertain long enough to matter, and leave the player who
  is behind a real chance.
- In choice-based fiction, let a player who has paid attention steer better than
  one choosing at random.

### Instrument side

- Cascade the gates in cost order: `validateDraft` → compile → graph gate →
  random walkers → exhaustive walk → house → judges.
- Return **structured, located** failures (errors and warnings, dead ends,
  unreachable knots, unread variables) to the repair seat.
- Keep a **repair ledger** (failure class → verified fix) and carry it into the
  next repair note.
- Walker-outcome gap between random, first-option and informed walkers as a
  choice-consequence probe; run-length distributions as a cheap flaw filter
  (very short runs flag dead ends, unbounded ones flag loops).
- Calibrate every new metric against house or human judgement before trusting
  it; Browne's 17 of 57 is the base rate to expect.
- Report size kept and the number of rounds; watch whether selection narrows
  range.
