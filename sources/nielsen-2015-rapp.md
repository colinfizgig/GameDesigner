---
title: "Nielsen et al. (2015): Relative Algorithm Performance Profiles (RAPP)"
type: source
status: draft
domains: [evaluation, systems]
evidence: empirical
tags: [rapp, skill-differentiation, depth, gvg-ai, vgdl, simulation, automated-evaluation]
sources: []
citation: "Nielsen, T. S., Barros, G. A. B., Togelius, J., & Nelson, M. J. (2015). General video game evaluation using relative algorithm performance profiles. In A. M. Mora & G. Squillero (Eds.), Applications of Evolutionary Computation (pp. 369–380). Springer. https://doi.org/10.1007/978-3-319-16549-3_30"
doi: 10.1007/978-3-319-16549-3_30
url: https://www.kmjn.org/publications/GVGprofiles_Evostar15.pdf
raw_artifact: raw/web/nielsen-2015-rapp.md
license: Springer copyright; author copy; private study
created: 2026-10-08
updated: 2026-10-08
---

# Nielsen et al. (2015): RAPP

**Citation.** Nielsen, Barros, Togelius & Nelson (2015), EvoApplications, pp. 369–380. Page numbers are PDF pages (1–12) of the author copy. Editors are from memory; verify.

## Summary

To generate whole games automatically, a fitness function has to tell good games from bad ones. The authors propose the Relative Algorithm Performance Profile (RAPP): play each game with several AI controllers of known, differing strength and compare how they do. The underlying idea is skill differentiation. In a good game, better players get better outcomes, and a game that ignores skill is unlikely to be good. Seven controllers, ranging from doing nothing and acting randomly up to MCTS and a new "Explorer" agent, played 18 human-designed, 146 mutated and 65 randomly generated VGDL arcade games. The strong–weak gap was clear on the designed games, small on the random ones, and in between on the mutated ones. A secondary signal also appeared: in designed games, doing nothing almost never wins or scores.

## Key claims

1. **Fitness needs play.** A game's quality cannot be read off its rules; evaluation must include playing it (p. 1). [T]
2. **Skill differentiation as a quality proxy.** Better algorithms should outperform worse ones by more on well-designed games (p. 2). [T]
3. **Supported.** Clear strong–weak gap on human-designed games, little on random games (pp. 8–11). [E]
4. **Mutants keep some design.** Mutated games fall between, keeping traits of their parent design (p. 11). [E]
5. **Do-nothing test.** In designed games the DoNothing agent very rarely wins or scores; where it does well, design is suspect (p. 11). [E]
6. **Preliminary.** Framed as groundwork for a game fitness function (p. 2). [T]

## Methods and limits

- Assumes hand-designed games are better than random ones; no human quality ratings.
- 800-tick limit per play; small arcade games only.
- Skill differentiation is one quality among many: some good games are deliberately low-skill, and narrative games may want low skill gaps.

## What this gives the Game Author

- In a game of skill, thoughtful play should do clearly better than careless play. If careless or idle play does as well, the choices are not doing work.
- In choice-based fiction, the same idea applies to attention: a reader who engages with what the story has shown should be able to steer it better than one who picks at random. Reward attention.

## Instrument implications

(Kept separate from the guidance above.)
- A direct walker metric for compiled games: run a random walker, a "first option" walker, and one or more informed walkers (or LLM players with different instructions), and compare outcomes on any measurable goal (endings reached, resources kept, characters saved). A small gap means choices are not consequential in a learnable way.
- The do-nothing / always-first-option baseline is a cheap false-choice detector: if it reaches the same ending distribution as informed play, choices may be cosmetic.
- For deliberately low-stakes, mood-driven IF, a small gap is not a defect; the metric needs a per-project expectation set in advance.

## Feeds

- [[concepts/meaningful-choice]], [[concepts/false-choice]], [[concepts/challenge-and-difficulty]]
- [[concepts/generate-and-test]]
- [[lit/togelius-julian]]
