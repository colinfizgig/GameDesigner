---
title: Abstract game design
type: concept
status: draft
domains: [mechanics, systems, evaluation, llm-authorship]
feeds: [handbook, instruments]
evidence: mixed
tags: [abstract-games, board-games, card-games, abstract-strategy, elegance, emergence, depth, complexity, forcing-moves, evolutionary-design, generated-rules, ludi, gavel, yavalath, jetan]
scope: design
sources: ["[[sources/juul-2002-emergence-and-progression]]", "[[sources/juul-2005-half-real]]", "[[sources/browne-2012-ludi-evolutionary-game-design]]", "[[sources/todd-2024-gavel]]", "[[sources/nielsen-2015-rapp]]", "[[sources/li-2025-cardiverse]]", "[[sources/li-2026-autobg]]", "[[sources/li-2026-meeplelm]]", "[[sources/earle-2025-scriptdoctor]]", "[[sources/koster-2003-theory-of-fun]]", "[[sources/smith-2001-future-of-game-design]]", "[[sources/stuart-2007-sudoku-creation-and-grading]]", "[[sources/mda-framework]]", "[[sources/sigman-2005-paper-prototyping]]", "[[sources/dubbelman-2016-narrative-game-mechanics]]"]
created: 2026-10-28
updated: 2026-10-28
---

# Abstract game design

## Definition

Designing games whose interest lives almost wholly in their rules: abstract
strategy board games, most card games, and small mechanical games where a
theme, if any, is a light coat over the system. Juul places *abstract* games
at one end of a spectrum of fiction, with no world to speak of, running through
incoherent worlds to detailed, coherent ones
([[sources/juul-2005-half-real|Juul 2005]], ch. 4). The design questions are
mostly about structure:

- **Emergence from few rules.** How a small rule set combines into situations
  the rules never list.
- **Depth against complexity.** Depth is how much there is to get better at;
  complexity is how much there is to learn. Good abstract design buys the
  first without paying much of the second.
- **Elegance.** Our working gloss [S]: a high ratio of depth to rule weight.
  The vault holds no primary source that defines it (see the question below).
- **Generated rule sets.** Rules written or evolved by a program and judged by
  play, which is the vault's main evidence base for this kind of game.

Balance between sides and among strategies has its own page,
[[concepts/balance-and-dominant-strategies]]; the loops that shape a game's
arc are on [[concepts/feedback-loops]].

## Origin

Juul's split between games of **emergence** and games of **progression**
([[sources/juul-2002-emergence-and-progression|Juul 2002]]); the automated
game-design line, from LUDI's evolved board games
([[sources/browne-2012-ludi-evolutionary-game-design|Browne 2012]]) through
RAPP's skill profiles ([[sources/nielsen-2015-rapp|Nielsen et al. 2015]]) to
GAVEL's language-model mutation of Ludii games
([[sources/todd-2024-gavel|Todd et al. 2024]]) and LLM card-game prototyping
([[sources/li-2025-cardiverse|Li et al. 2025]]). The craft literature of
abstract games (Browne's other books, Ludii's documentation, the hobby's essays
on elegance) is not ingested.

## Claims

### Emergence from few rules

- [T] In games of emergence, a few rules combine into variation the player must
  find strategies for; this is the typical structure of board, card and
  strategy games ([[sources/juul-2002-emergence-and-progression|Juul 2002]],
  p. 323).
- [T] Emergence comes in grades: plain rule interaction, the combinatorial
  space of states, and emergent strategies that cannot be read straight off the
  rules (same, p. 326). Such games get strategy guides (rules of thumb) rather
  than walkthroughs (lists of moves) (pp. 324, 328).
- [P] Rules that hold everywhere give consistency, create emergence and save
  content work, against per-case rules that cap the space
  ([[sources/smith-2001-future-of-game-design|Smith 2001]], III, IV).
- [E] LUDI's evolved games turned out to embody known principles, such as
  forcing moves, that nobody wrote into them
  ([[sources/browne-2012-ludi-evolutionary-game-design|Browne 2012]], pp. 7–10).
  Its best-known game, *Yavalath*, gets its depth from one twist on a
  line-making game: a line of three loses (p. 7).
- [P] Long-lived games refresh their own puzzles through competition, large
  possibility spaces and emergence; a game whose pattern is mastered goes stale
  ([[sources/koster-2003-theory-of-fun|Koster 2003]], s. ~25–35).

### Depth against complexity

- [T] Skill differentiation is a proxy for quality: in a well-designed game,
  better players get better outcomes by a clear margin
  ([[sources/nielsen-2015-rapp|Nielsen et al. 2015]], p. 2). [E] The strong–weak
  gap was clear on designed arcade games and small on random ones (pp. 8–11).
- [T] GAVEL measures strategic depth as how much a search player beats a random
  one, and agency as the share of turns on which the mover has more than one
  legal move ([[sources/todd-2024-gavel|Todd et al. 2024]], p. 6).
- [E] A frequent failure in generated board games is rules or components that
  play never uses (same, p. 9): complexity that buys no depth.
- [P] In logic puzzles, difficulty does not follow the number of givens; it
  follows how few openings there are at each stage and which technique finds
  one ([[sources/stuart-2007-sudoku-creation-and-grading|Stuart 2007]], pp. 2,
  4). Our reading [S]: depth sits in the reasoning a position demands, not in
  the count of pieces, cards or rules. See [[concepts/rule-ladders]].
- [P] Every corrective rule has a legibility cost; a rule that needs
  calculation can stop players seeing where they stand
  ([[sources/mda-framework|Hunicke et al. 2004]], p. 4).

### Abstraction and fiction

- [T] Players get better at a game partly by learning to ignore what does not
  matter to it, which in many games includes the fiction
  ([[sources/juul-2005-half-real|Juul 2005]], ch. 4).
- [P] Players see through a fictional act to the mechanic it is
  ([[sources/koster-2003-theory-of-fun|Koster 2003]], s. ~22–23).
- [T] Where fiction cannot explain an event, players put it down to the rules,
  without complaint ([[sources/juul-2005-half-real|Juul 2005]], ch. 4). An
  abstract game asks nothing of the fiction, so it has no such seams to hide
  [S].

### Generated and evolved rule sets

- [T] Rules alone do not reveal a game's quality; fitness has to come from play
  ([[sources/browne-2012-ludi-evolutionary-game-design|Browne 2012]], p. 6;
  [[sources/nielsen-2015-rapp|Nielsen et al. 2015]], p. 1).
- [E] Of 57 aesthetic measures computed from self-play, 17 correlated strongly
  with human rankings of 79 existing games; cheap filters (does it finish, does
  it favour one side, is it too short or long) did most of the work, and length
  alone rejected over 95% of evolved games
  ([[sources/browne-2012-ludi-evolutionary-game-design|Browne 2012]], pp. 6–7).
  About 1,379 games yielded 19 playable ones (summary).
- [E] GAVEL produced 185 novel variants in one run, 62 of them in regions of
  rule-space no existing Ludii game covered
  ([[sources/todd-2024-gavel|Todd et al. 2024]], p. 7). [P] Its authors say
  passing the metrics is far from enough; expert players filtered the results
  (p. 9).
- [E] Mutated games keep traits of their parent design and fall between
  designed and random games on skill differentiation
  ([[sources/nielsen-2015-rapp|Nielsen et al. 2015]], p. 11).
- [E] Sampled repeatedly from a fixed prompt, an LLM's card-game variants were
  the most similar to one another of all methods tried; asking for more
  creativity did not help, while swapping one named mechanic for a sibling did
  ([[sources/li-2025-cardiverse|Li et al. 2025]], p. 8).
- [E] Simulated play logs judged against the written rules catch mismatches
  between what a card game says and what its code does (same, pp. 8–9).
- [E] Compiling is not playing: with the best setting, 80% of LLM-written
  PuzzleScript games compiled and 5% had every level solvable
  ([[sources/earle-2025-scriptdoctor|Earle et al. 2025]], p. 3).
- [E] A rules-text critic loop converged fast on board-game rulebooks, but
  nothing was played ([[sources/li-2026-autobg|Li et al. 2026b]], pp. 7, 9),
  and general models simulate the systems-minded player far better than the
  experience-driven one ([[sources/li-2026-meeplelm|Li et al. 2026a]], p. 43).

### Making them by hand

- [P] Paper carries rules logic, balance and whether the core is fun; put the
  rules on cards and a board and play them before building anything
  ([[sources/sigman-2005-paper-prototyping|Sigman 2005]], benefits and closing
  sections). Abstract games are the case where paper *is* the medium [S].

## Variants and contradictions

> [!contradiction] Can a game's quality be computed?
> LUDI's measures ranked *Yavalath* fourth and humans ranked it second
> (Browne 2012, p. 7), which suggests self-play can find good games. But only
> 17 of 57 plausible measures tracked taste (p. 6), and GAVEL's authors say
> their metrics are far from enough and relied on expert play (Todd et al.
> 2024, p. 9). Both hold: computed measures are strong *filters* for broken
> games and weak *judges* of good ones.

> [!contradiction] Few rules: rich, or soon solved?
> Juul and LUDI credit small rule sets with emergent strategy (Juul 2002,
> p. 326; Browne 2012, p. 7). Juul also warns that players converge on the best
> strategy they can find, and if it is dull the game is dull (p. 327); Koster
> says players optimise towards predictability, which ends the fun (s. ~25–29).
> A small rule set is elegant only if its best play stays hard to find. That is
> a property of play, not of the rulebook.

> [!contradiction] Iterate on rules text, or on play?
> AutoBG revises rulebooks against a critic that never plays (Li et al. 2026b,
> pp. 7, 9). LUDI, GAVEL, RAPP and ScriptDoctor all score by play, and
> ScriptDoctor's gap between compiling and solvable (p. 3) shows what a
> text-only loop misses.

> [!contradiction] Does abstraction cost meaning?
> Juul finds that the meaning of a large game often rides on its scripted
> progression, not on its emergent systems (2002, p. 328). Dubbelman holds that
> rules can make story events likely
> ([[sources/dubbelman-2016-narrative-game-mechanics|Dubbelman 2016]],
> pp. 43–48). For a fully abstract game the question is moot; for a themed card
> game it decides whether the theme is in the rules or only on the cards.

> [!question] Ingest candidates
> The page's craft side rests on Juul, Koster and the automated-design papers.
> Missing: Browne and Maire's full 2010 paper (only its abstract has been read);
> Browne's books on evolutionary game design and on connection games, and any
> paper of his on elegance (titles and venues to verify); the Ludii system
> papers (Piette et al.); Thompson's essay defining abstract games (*The Games
> Journal*, c. 2000; to verify); Schreiber's *Game Design Concepts* (CC BY);
> and *Jetan* from Burroughs's *The Chessmen of Mars* (1922, public domain) as a
> worked test case.

## The studio

> [!studio] G7, the optional second medium
> Studio mode's G7 is small abstract or card games written in a JS rules DSL and
> scored with GAVEL's playout set (balance, decisiveness, completion, agency,
> coverage, strategic depth) plus Browne's drama and lead change and the RAPP
> skill gap ([[studio/studio-mode-architecture]], E2; not built). The
> candidate public-domain test game is *Jetan*
> ([[studio/open-decisions-and-next-steps]] §A, J8). This page is the design
> side those instruments would observe.

## Related

[[concepts/emergent-dynamics]] · [[concepts/balance-and-dominant-strategies]] ·
[[concepts/feedback-loops]] · [[concepts/interesting-decisions]] ·
[[concepts/generate-and-test]] · [[concepts/expressive-range]] ·
[[concepts/compile-vs-correctness]] · [[concepts/rule-ladders]] ·
[[concepts/design-by-subtraction]] · [[concepts/homogenisation-and-house-style]] ·
[[concepts/prototyping]] · [[concepts/defining-games]] ·
[[frameworks/gavel-metrics]] · [[frameworks/mda]] ·
[[frameworks/game-design-patterns-bjork]] · [[lit/browne-cameron]] ·
[[lit/togelius-julian]] · [[lit/juul-jesper]]

## Use

### Author side

- Start from one core action and one way to win. Add a rule only when play
  shows the game needs it, and remove any rule play never calls on.
- Look for the twist: one small rule that turns a familiar structure against
  itself, so the obvious move becomes dangerous.
- Prefer rules that apply everywhere to rules that apply in one case. Every
  exception is something the player must hold in their head.
- Aim for positions that force a reply. A game where every move can be ignored
  has no tension.
- Ask, for each rule, what it lets a skilled player do that a new one cannot.
  If the answer is nothing, it adds weight without depth.
- Keep standing readable from the board. A player should see who is ahead
  without a calculation.
- When varying a known game, change one named mechanic on purpose, and say
  which, rather than reaching for novelty in general.
- Put it on paper and play it, against yourself and then against others, from
  the first day. Write down the strategies you find; if the best one is dull,
  change the rules, not the advice.
- If there is a theme, let it explain the rules rather than decorate them, or
  let the game be openly abstract.

### Instrument side

- **Cheap filters first, in cost order:** does it run; do games end; is either
  side favoured; is length within a sane range. Most broken rule sets fail here.
- **Skill separation:** outcomes for search, heuristic, random and do-nothing
  agents; a narrow spread suggests little depth, and a winning do-nothing agent
  suggests a broken design.
- **Agency per turn:** share of turns with more than one legal move.
- **Coverage and unused rules:** which rules, cards, pieces and board regions
  play never touches.
- **Lead history:** lead changes and comebacks per game, and the point after
  which the winner is settled.
- **Novelty by structure:** compare variants by the mechanics and behaviour
  they produce, not by rules-text similarity; measure how alike a batch of
  generated variants is.
- **Rules-versus-play consistency:** replay logs against the written rules.
- Treat every computed aesthetic measure as uncalibrated until it has been
  compared with human verdicts on the same games.
