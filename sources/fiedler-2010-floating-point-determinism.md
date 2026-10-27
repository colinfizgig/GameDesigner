---
title: "Fiedler (2010): Floating point determinism"
type: source
status: draft
domains: [systems, mechanics]
evidence: practitioner
tags: [physics, determinism, replay, lockstep, floating-point, simulation, reproducibility]
sources: []
citation: "Fiedler, G. (2010, February 24). Floating point determinism. Gaffer On Games. https://gafferongames.com/post/floating_point_determinism/"
url: https://gafferongames.com/post/floating_point_determinism/
raw_artifact: raw/web/fiedler-2010-floating-point-determinism.md
license: (c) Glenn Fiedler
created: 2026-10-08
updated: 2026-10-08
---

# Fiedler (2010): Floating point determinism

**Citation.** Practitioner blog post with collected replies from other
engine programmers. Cited to the post.

## Summary

Can a physics simulation produce exactly the same result twice, so that
networked games can send only inputs and replays can be stored as inputs?
Fiedler's answer: yes on one machine with one build, if you control the
floating-point environment; across machines, compilers and CPUs it is hard,
and replays stored as inputs may not survive.

## Key claims

1. **The same inputs can give different physics results** across compilers,
   CPU architectures, optimisation settings and maths libraries. [P]
2. **Determinism on one machine is achievable** with a fixed floating-point
   environment and care around external calls. [P]
3. **Input-recorded replays can break across CPU architectures** (a
   contributor's point). [P]
4. **Solvers whose iteration counts depend on CPU speed will drift.** [P]
5. **Prove exact replay on one machine first; detect desyncs early.** [P]

## Methods and limits

- 2010; engines and WebAssembly builds have changed. Jolt (the vault's target
  engine) has its own determinism options, not covered here.

## What this gives the Game Author

- A hole verified by a shot solver is only verified on the build and platform
  it ran on; tolerate small drift with generous cups and forgiving slopes, and
  re-verify after engine changes.
- Ghost replays and shared "trick shots" need deterministic physics, or need
  to store positions rather than inputs.

## Feeds

- [[concepts/physics-puzzles-and-emergence]] (primary)
- [[concepts/golf-game-design]]
