---
title: "General Video Game Evaluation Using Relative Algorithm Performance Profiles"
author: Thorbjørn S. Nielsen, Gabriella A. B. Barros, Julian Togelius, Mark J. Nelson
year: 2015
venue: Applications of Evolutionary Computation (EvoApplications 2015), LNCS, Springer, pp. 369–380
doi: 10.1007/978-3-319-16549-3_30
url: https://www.kmjn.org/publications/GVGprofiles_Evostar15.pdf
accessed: 2026-10-08
license: Springer copyright; author-hosted copy; private study only
kind: academic paper (simulation-based game evaluation)
---

# Pointer: Nielsen et al. (2015), RAPP

Pointer note only. Author PDF opened, text extracted and read (12 pages). No source text copied here.

## Our notes

- Relative Algorithm Performance Profile (RAPP): play a game with several AI controllers of different strength and compare their outcomes.
- Hypothesis: good games have high skill differentiation, so the gap between strong and weak controllers should be larger on well-designed games.
- GVG-AI / VGDL: 18 human-designed games, 146 mutated versions, 65 randomly generated games; seven controllers from DoNothing and Random up to MCTS and a new "Explorer".
- Result: clear gap between smart and dumb controllers on human-designed games; small gap on random games; mutated games in between.
- Side signal: a do-nothing agent almost never wins or scores in designed games, so a game where doing nothing works is suspect.
- Limits: preliminary; assumes hand-designed games are better; short time budget per game (800 ticks); arcade games only.
