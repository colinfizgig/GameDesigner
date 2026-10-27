---
title: "Can LLM Agents Stick to the Script? A Benchmark for Long-Horizon Consistency in Interactive Narratives"
type: web-pointer
authors: [Yingpeng Ma, Jianhao Yan, Bei Shi, Ka Hou Kam, Runnan Wang, Xuebo Liu, Yulong Chen, Yue Zhang, Derek F. Wong]
year: 2026
venue: "ICML 2026 (per arXiv comments). arXiv:2608.08160 (cs.CL; v1 8 Aug 2026)."
url: https://arxiv.org/abs/2608.08160
accessed: 2026-10-08
license: CC BY 4.0
---

# Pointer: NCP-Bench (Ma et al., 2026)

Pointer note only. Page numbers refer to the arXiv v1 PDF (22 pp).

## Our notes
- "Narrative Commitment Preservation": can an LLM narrator keep facts, mandatory milestones and world rules intact while an adversarial player intervenes freely? (p. 1)
- 100 environments from movie synopses; each has a reference trajectory, commitments and an initial fact ledger, built by an agentic extraction pipeline (pp. 1-3).
- Evaluator checks every narrator turn for fact, commitment and player-input conflicts, then updates the fact ledger (p. 2).
- Best model (GPT-5.2) survives only 42% of runs after 20 turns; survival falls as turns accumulate; fact conflicts are the most frequent failure (40-68% of interactions across models); only isolated runs meet all achievement commitments within 100 turns (pp. 1, 3).
- Diagnosis: no explicit state tracking; world state re-inferred from history each turn, so drift accumulates (p. 9).
- Auditor is itself an LLM; may misjudge ambiguous text (p. 9). Authors see richer criteria (tension, resonance) as next, once logic holds (p. 9).
- Runtime narrator setting, not authored IF, but the failure (implicit state drifts) is the same that ink's explicit VARs prevent.
