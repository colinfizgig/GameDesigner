---
title: "LLMs May Not Be Human-Level Players, But They Can Be Testers: Measuring Game Difficulty with LLM Agents"
type: web-pointer
authors: [Chang Xiao, Brenda Z. Yang]
year: 2024
venue: "arXiv:2410.02829 (cs.AI; v1 1 Oct 2024). Preprint."
url: https://arxiv.org/abs/2410.02829
accessed: 2026-10-08
license: CC BY 4.0
---

# Pointer: Xiao & Yang (2024), LLM difficulty testers

Pointer note only. Page numbers refer to the arXiv v1 PDF (13 pp).

## Our notes
- Framework: LLM agent plays a game from a text rendering of state, rules and (optionally) strategy notes; prompting zero-shot or CoT (pp. 3-4).
- Wordle: 529 puzzles; Pearson correlation between each agent's guess count and human average guesses (p. 5). An optimising Wordle solver played best but did *not* track human difficulty significantly (p. 5).
- Slay the Spire bosses: remaining HP vs human win rate. Act 1 r: random 0.23, GPT-3.5 ZS 0.47 / CoT 0.51, GPT-4 ZS 0.66 / CoT 0.87, rule-based expert AI 0.74; the rule-based AI played about as well as GPT-4 CoT but tracked human difficulty less well (p. 10, Table 2).
- Guidelines (p. 10-11): text representation matters; compensate cautiously for LLM weakness; use LLMs for **relative** difficulty across challenges, not absolute win rates; stronger models + CoT correlate better; use typical strategies, not exploits; calibrate with small human pilots.
- Two games, both mechanical strategy games; nothing on narrative or choice quality.
