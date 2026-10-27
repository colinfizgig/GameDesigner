---
title: "Floating point determinism"
author: Glenn Fiedler (Gaffer On Games)
year: 2010 (dated 2010-02-24)
url: https://gafferongames.com/post/floating_point_determinism/
accessed: 2026-10-08
license: (c) Glenn Fiedler. Concepts only; nothing reproduced here.
kind: practitioner technical blog post (with collected replies from other engineers)
---

# Pointer: Fiedler (2010), Floating point determinism

Pointer note only. No source text is copied here.

## Our notes

- Context: networking physics by deterministic lockstep (send inputs only), and
  replaying recorded inputs.
- Floating-point results can differ across compilers, CPU architectures,
  optimisation settings, debug vs release, and maths-library implementations;
  physics solvers whose iteration counts depend on CPU speed drift.
- Determinism on one machine and one build is achievable with care (fixed FPU
  precision and rounding, re-asserted after external calls); across machines it
  is hard and costly.
- A contributor notes that input-recorded replays may not play back on a
  different CPU architecture.
- Advice: first make the simulation replay exactly on one machine; detect
  desyncs early.
