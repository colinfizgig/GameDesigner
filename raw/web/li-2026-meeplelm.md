---
title: "MeepleLM: A Virtual Playtester Simulating Diverse Subjective Experiences"
type: web-pointer
authors: [Zizhen Li, Chuanhao Li, Yibin Wang, Yukang Feng, Jianwen Sun, Jiaxin Ai, Fanrui Zhang, Mingzhu Sun, Yifei Huang, Kaipeng Zhang]
year: 2026
venue: "ACL 2026 Main Conference (per arXiv comments). arXiv:2601.07251 (v1 12 Jan 2026 … v5 12 Apr 2026)."
url: https://arxiv.org/abs/2601.07251
accessed: 2026-10-08
license: "arXiv non-exclusive distribution licence (not open). Concepts only. Built on scraped reviews: studio rule 4 means idea only."
---

# Pointer: MeepleLM (Li et al., 2026)

Pointer note only. Page numbers refer to the arXiv v5 PDF (45 pp).

## Our notes
- Data: 1,727 structurally corrected board-game rulebooks + 150K quality-filtered player reviews; reasoning traces framed by MDA (mechanics → dynamics → aesthetics) to link written rules to felt experience (p. 1).
- Personas discovered, not invented: review embeddings clustered (K = 15), profiled by GPT-5.1, refined by experts into **five** personas; reviews then labelled by majority vote of three LLM passes (p. 5).
- Model: Qwen3-8B + LoRA. Beats GPT-5.1 and Gemini-3-Pro on alignment with community ratings and critique quality; 70% preference in a utility user study (p. 1, Table 2 p. 7).
- Generic models show **positivity bias**: on polarised games they cluster predictions on safe high scores and miss the negative tail (p. 7).
- "Logic vs vibe" gap: general models do fine for the systems-minded persona (rules can be reasoned about) and poorly for experience-driven personas (p. 43, appendix H.3).
- Motivation: an averaged single critique is generic and unactionable; one mechanic can delight one persona and frustrate another (p. 2).
