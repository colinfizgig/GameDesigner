---
title: "NARRA-Gym for Evaluating Interactive Narrative Agents"
type: web-pointer
authors: [Yue Huang, Yuchen Ma, Jiayi Ye, Wenjie Wang, Zipeng Ling, Xingjian Hu, Yuexing Hao, Zichen Chen, Zhangchen Xu, Yunhong He, Zhengqing Yuan, Yujun Zhou, Kehan Guo, Chaoran Chen, Toby Jia-Jun Li, Stefan Feuerriegel, Xiangliang Zhang]
year: 2026
venue: "arXiv:2605.08503 (cs.CL; v1 8 May 2026). Preprint."
url: https://arxiv.org/abs/2605.08503
accessed: 2026-10-08
license: CC BY 4.0
---

# Pointer: NARRA-Gym (Huang et al., 2026)

Pointer note only. Page numbers refer to the arXiv v1 PDF (34 pp).

## Our notes
- Environment: a sparse emotional seed → a full interactive story episode; logs construction, memory updates, planning, pacing interventions, artifact synthesis (p. 1).
- Not authored IF: the model *is* the runtime (an adaptive story partner for one user), so it measures live narration, not designed games.
- Nine frontier LLMs × eight simulated user personas (varying emotional situation, attachment style, resistance) = 72 episodes, each scored by three judge models on an 11-dimension rubric (p. 8).
- Human study: 12 participants entered their own experiences, rated 3-8 anonymised outputs in blind groups; ratings turned into within-group ranks and aggregated by Plackett-Luce (p. 8).
- Judges vs humans: agree at the top, disagree in the middle; borderline systems shouldn't be picked on judge scores alone. Humans reward pacing at human tempo, prose that invites continuation, emotional turns that feel earned (p. 10).
- Judge calibration differs by a near-constant offset (one judge harsh, one generous), which is mostly intercept, not ranking disagreement (p. 26).
- Failure mode from a manual audit of 65 narratives: grammatical, scene-consistent episodes that stop tracking what the user resists; "over-solutioning" (rushing to consolation or uplift, turning a feeling into a task) (pp. 10, 18).
- High mean ≠ robust: some models have strong episodes and collapse cases side by side (p. 9).
