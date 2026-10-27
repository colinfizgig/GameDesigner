---
title: "Evolutionary Game Design: Automated Game Design Comes of Age"
author: Cameron Browne
year: 2012
venue: SIGEVOlution 6(2), 3–15 (ACM SIGEVO newsletter; Humies 2012 gold-medal write-up)
doi: 10.1145/2597453.2597454
url: https://evolution.sigevo.org/issues/pdf/SIGEVOlution0602.pdf
accessed: 2026-10-08
license: not stated (freely hosted newsletter issue); private study only
kind: practitioner-research summary of the LUDI system
related: Browne, C., & Maire, F. (2010). Evolutionary game design. IEEE Trans. on Computational Intelligence and AI in Games 2(1), 1–16. doi:10.1109/TCIAIG.2010.2041928 (abstract read via Maastricht CRIS; full text not opened, the QUT copy is a direct download)
---

# Pointer: Browne (2012) on LUDI, plus Browne & Maire (2010)

Pointer note only. The newsletter issue PDF was opened and the Browne article read. The 2010 journal paper: abstract only. No source text copied here.

## Our notes

- LUDI: games written in a game description language, evolved by crossover and mutation, then filtered (well-formed? too slow? drawish? inbred?) and scored by self-play between AI players.
- Fitness = aesthetic measures over play traces, e.g. drama (how often the eventual winner came back from a losing position), read off a lead plot.
- 57 aesthetic criteria defined; 17 correlated strongly with human player rankings on 79 source games.
- Playability filter on completion, balance (no side or colour unduly favoured) and game length; length alone screened out over 95% of evolved games with few false positives (catches trivial, indecisive and unwinnable games).
- About 1,379 evolved games in three weeks; 19 passed the filter; Yavalath was ranked #4 by the system and #2 by human playtesters, later commercially published.
- Browne argues the evolved games rediscovered known design principles (e.g. forcing moves).
