---
title: "Li et al. (2026): MeepleLM, a virtual playtester for diverse subjective experience"
type: source
status: draft
domains: [playtesting, evaluation, motivation, llm-authorship]
evidence: empirical
tags: [persona-simulation, board-games, mda, positivity-bias, virtual-playtester]
sources: []
citation: "Li, Z., Li, C., Wang, Y., Feng, Y., Sun, J., Ai, J., Zhang, F., Sun, M., Huang, Y., & Zhang, K. (2026). MeepleLM: A virtual playtester simulating diverse subjective experiences. Proceedings of ACL 2026. arXiv:2601.07251"
url: https://arxiv.org/abs/2601.07251
doi: 10.48550/arXiv.2601.07251
raw_artifact: raw/web/li-2026-meeplelm.md
license: "arXiv non-exclusive distribution"
created: 2026-10-08
updated: 2026-10-08
---

# Li et al. (2026): MeepleLM

## Summary
MeepleLM fine-tunes a small model to critique board-game rulebooks as different kinds of players would. Its personas are discovered from clustered player reviews, refined by experts into five types, and its training traces reason from rules through dynamics to felt experience (MDA). Against frontier general models it better predicts how player communities rate games and gives critiques users preferred. Two side-findings matter most for us: **general models used as judges show a positivity bias** (they cluster on safe high scores and miss strong negative reactions), and they do well only for the persona whose judgements can be reasoned from the rules.

## Key claims
1. [T] One averaged critique is generic and unactionable; the same mechanic can delight one player type and frustrate another, so feedback should be persona-specific (p. 2).
2. [E] Personas derived bottom-up (cluster reviews, LLM profiling, expert refinement) yielded five stable types (p. 5).
3. [E] MeepleLM outperformed GPT-5.1 and Gemini-3-Pro on community-alignment metrics and critique quality, and was preferred 70% of the time in a user study of usefulness (p. 1; Table 2, p. 7).
4. [E] On games with polarised reception, general models collapse to safe high scores and fail to reproduce negative feedback (positivity bias) (p. 7).
5. [E] General models track the systems-minded persona reasonably but fail on experience-driven personas (p. 43).
6. [T] MDA-structured reasoning (rules → dynamics → feelings) bridges the gap between static rules and experience (p. 1).
7. [P] Stated limits: text-only rules (board games are multimodal) (p. 9).

## Methods and limits
Board games; critiques inferred from rulebooks without play; ground truth is online community reviews (a self-selected population); scraped reviews (studio rule 4: the vault and studio take the idea only). The persona model is a reader of rules, not a player of the game.

## What this gives the Game Author
Design for named kinds of players, and expect a choice that pleases one to cost another. The Author can state, per major mechanic or branch, which kind of player it is for, rather than aiming at an average player.

## Instrument implications
- The house's hand-written personas are justified by MeepleLM's core claim (persona-specific beats averaged), though MeepleLM derives its personas from data and the studio cannot.
- **Judge positivity bias**: a general-model judge will under-report strong negative reactions. Prefer pairwise comparisons, behavioural signals (quit points) and forced-choice items over 1-10 scores.
- Check the house separately per persona: general models may simulate the systems-minded player well and the experience-driven one badly.

> [!studio] Spec E3 notes MeepleLM and AutoBG build personas from scraped reviews and takes the idea only. Verified. The positivity-bias finding is new support for the spec's choice of **quit point** as the house's strongest signal: behaviour resists the polite-score collapse.

## Concepts
[[concepts/persona-simulation]] · [[concepts/llm-playtesters]] · [[concepts/judge-reliability]] · [[frameworks/mda]] · [[concepts/player-types-and-personas]] · [[lit/li-zizhen-and-zhang-kaipeng-board-game-ai]]
