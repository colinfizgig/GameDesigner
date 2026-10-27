---
title: "OpenGame: Open Agentic Coding for Games"
type: web-pointer
authors: [Yilei Jiang, Jinyuan Hu, Qianyin Xiao, Yaozhi Zheng, Ruize Ma, Kaituo Feng, Jiaming Han, Tianshuo Peng, Kaixuan Fan, Manyuan Zhang, Xiangyu Yue]
year: 2026
venue: "arXiv:2604.18394 (cs.SE; v1 20 Apr 2026, v2 15 Sep 2026). 'OpenGame Report-v1'. Preprint."
url: https://arxiv.org/abs/2604.18394
accessed: 2026-10-08
license: "CC BY 4.0 (the paper). Repo licences not checked."
---

# Pointer: OpenGame / OpenGame-Bench (Jiang et al., 2026)

Pointer note only. Page numbers refer to the arXiv v2 PDF (23 pp). Note: the studio spec lists this ID as "OpenGame-Bench"; the ID resolves to the OpenGame paper, of which OpenGame-Bench is one part.

## Our notes
- Agentic framework for end-to-end web game creation (Phaser-style). Failure modes named up front: cross-file inconsistency, broken scene wiring, logical incoherence, misuse of engine abstractions (pp. 1-2).
- "Game Skill" = Template Skill (a growing library of project skeletons) + Debug Skill (a living protocol of verified fixes, updated from build/test/runtime outcomes) (pp. 1-2).
- GameCoder-27B: code model trained with continual pre-training, SFT and execution-grounded RL (p. 2).
- OpenGame-Bench: 150 prompts; headless-browser execution; three scores: Build Health, Visual Usability (frame entropy, motion, plus VLM judge), Intent Alignment (VLM judge's per-requirement verdicts against a requirement list compiled from the prompt) (pp. 2, 7).
- Their own framing: code that compiles may still be unplayable, inert or mechanically incoherent (p. 2).
- Nothing measures design quality, fun or difficulty; "intent alignment" checks that requested features are present.
- Useful idea for us: Debug Skill = an accumulating ledger of verified repairs; our compile-repair note r0.1 could grow the same way (per-error-class fixes).
