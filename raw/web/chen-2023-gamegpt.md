---
title: "GameGPT: Multi-agent Collaborative Framework for Game Development"
type: web-pointer
authors: [Dake Chen, Haoyang Zhang, Hanbin Wang, Yunhao Huo, Yuzhao Li, Junjie Wang]
year: 2023
venue: "arXiv:2310.08067 (cs.AI; v1 12 Oct 2023, v2 7 Sep 2025). Preprint; no venue stated."
url: https://arxiv.org/abs/2310.08067
accessed: 2026-10-08
license: CC BY 4.0
---

# Pointer: GameGPT (Chen et al., 2023)

Pointer note only. Page numbers refer to the arXiv PDF as served on 2026-10-08 (8 pp incl. references).

## Our notes
- Multi-agent pipeline (game development manager, reviewers, engineers, testing engineer) producing Lua game scripts for an in-house engine (pp. 3-7).
- Names "redundancy" (unnecessary, uninformative tasks or code) as a failure alongside hallucination (pp. 1, 3).
- Remedies: "dual collaboration" (LLMs + small expert models; executor + reviewer roles), in-house annotated code-snippet lexicons for instruction tuning, decoupling long scripts into short snippets, generating K candidates and testing them in a virtual environment (pp. 3, 6).
- Testing engineer reports tracebacks from execution (p. 7).
- **No quantitative evaluation, no baselines, no human study** in the version read: the paper ends after the method description. Claims of effectiveness are asserted, not measured.
- Confirms spec Part A: GDD/agent pipelines check that output builds, not whether the design is good.
