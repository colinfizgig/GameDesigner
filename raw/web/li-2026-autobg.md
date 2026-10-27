---
title: "AutoBG: A Board Game Design Assistant with Interactive Ideation, Iterative Rulebook Generation, and Individualized Feedback"
type: web-pointer
authors: [Zizhen Li, Chuanhao Li, Yibin Wang, Jianwen Sun, Yukang Feng, Fanrui Zhang, Mingzhu Sun, Yifei Huang, Kaipeng Zhang]
year: 2026
venue: "arXiv:2606.01976 (cs.HC; v1 1 Jun 2026, v2 13 Jun 2026). Preprint."
url: https://arxiv.org/abs/2606.01976
accessed: 2026-10-08
license: "arXiv non-exclusive distribution licence. Concepts only. Built on scraped reviews: idea only (studio rule 4)."
---

# Pointer: AutoBG (Li et al., 2026)

Pointer note only. Page numbers refer to the arXiv v2 PDF. Same group as MeepleLM.

## Our notes
- Four modules: BG-Ideator (guided dialogue turning vague ideas into a structured draft), BG-Realizer (writes the full rulebook), BG-Critic (MDA-grounded flaw diagnosis), BG-Persona (feedback simulated from 150 real player profiles) (pp. 1-2).
- "Verifier-Gated Iteration": Realizer revises until Critic finds no flaw, with a stopping rule (K = 5, T = 3); 32.9% of 207 test games flagged flaw-free at v0, the rest averaged 1.34 rounds (p. 7).
- Data: 2.2K structured rulebooks, 180K filtered reviews (p. 2). BG-Critic diagnostic quality 6.07 vs 3.92 (GPT-5.4) out of 10 (p. 2).
- Flaw taxonomy: eight flaw types across MDA layers, incl. design intent contradicting actual play and generic off-theme flavour text (p. 17).
- User study, 30 participants: reduced blank-page anxiety (19/30), Critic surfaced missed flaws (24/30); concerns: **repetitive surface phrasing across iterations** (8/30) and persona feedback feeling generic for unusual mechanics (6/30) (p. 8).
- Limits they state: no actual gameplay (text analysis of rules only); text-only; personas can't model group dynamics or changing taste (p. 9).
- Watch: Critic and Realizer from the same family; "flaw-free per Critic" is self-graded.
