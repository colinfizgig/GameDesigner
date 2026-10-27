---
title: "Mage: Multi-Axis Evaluation of LLM-Generated Executable Game Scenes Beyond Compile-Pass Rate"
type: web-pointer
authors: [Hugh Xuechen Liu, Kıvanç Tatar]
year: 2026
venue: "arXiv:2605.07342 (cs.LG; v1 8 May 2026). Preprint."
url: https://arxiv.org/abs/2605.07342
accessed: 2026-10-08
license: CC BY 4.0
---

# Pointer: MAGE (Liu & Tatar, 2026)

Pointer note only. Page numbers refer to the arXiv v1 PDF (19 pp).

## Our notes
- 858 generation attempts; four open-weight LLMs (7B-30B); 26 hand-made Unity "goal pattern" concepts; output is a single C# file that builds a playable scene at runtime (pp. 1-2, 13).
- Four axes: compile success, runtime success, structural fidelity, mechanism adherence (F1 against ground-truth win paths) (p. 2).
- Direct natural-language-to-C#: highest runtime pass (43% mean, up to 80% for the strongest model) but mechanism F1 ≈ 0.12, "indistinguishable from a no-trace baseline" (p. 2).
- Conditioning on a structural intermediate representation (IR): runtime pass drops to 14% but mechanism F1 rises to 0.82-1.00 (p. 2).
- Behaviour-only vs full-scene IR: no difference (McNemar p = 1.0): more input detail stopped helping (pp. 1-2).
- Diagnosis: without an IR the model writes small, locally consistent, empty programs that satisfy the parser (p. 8).
- Caveat we noticed: the 0.12 floor partly reflects a scoring convention (3 of 26 patterns have empty win paths, scored F1 = 1) (p. 7). The direction of the finding holds; the exact floor is an artifact.
- Limitation stated: runtime success = scene starts and exits cleanly, not that a player can win (p. 9).
