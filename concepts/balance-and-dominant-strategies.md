---
title: Balance and dominant strategies
type: concept
status: draft
domains: [mechanics, systems, choice, evaluation, playtesting]
feeds: [handbook, instruments]
evidence: mixed
tags: [balance, dominant-strategy, degenerate-strategy, dominated-option, intransitivity, rock-paper-scissors, cost-curves, counters, exploits, cheese, tuning, playtesting, exploiter, fairness, first-player-advantage]
scope: design
sources: ["[[sources/costikyan-2013-uncertainty-in-games]]", "[[sources/juul-2002-emergence-and-progression]]", "[[sources/koster-2003-theory-of-fun]]", "[[sources/interesting-decisions-debate]]", "[[sources/cormio-2024-design-approaches-conversations]]", "[[sources/choice-of-games-design-articles]]", "[[sources/mawhorter-choice-poetics]]", "[[sources/iten-meaningful-choices]]", "[[sources/browne-2012-ludi-evolutionary-game-design]]", "[[sources/todd-2024-gavel]]", "[[sources/nielsen-2015-rapp]]", "[[sources/mda-framework]]", "[[sources/pope-2012-2013-papers-please-devlog]]", "[[sources/sigman-2005-paper-prototyping]]", "[[sources/fullerton-game-design-workshop]]", "[[sources/ambinder-2009-valve-playtesting]]", "[[sources/xiao-yang-2024-llm-difficulty-testers]]", "[[sources/smith-2001-future-of-game-design]]", "[[sources/valve-2007-portal-developer-commentary]]", "[[sources/knaving-bjork-designing-for-fun]]", "[[sources/stang-2019-this-action-will-have-consequences]]", "[[sources/dubbelman-2016-narrative-game-mechanics]]"]
created: 2026-10-28
updated: 2026-10-28
---

# Balance and dominant strategies

## Definition

**Balance** has two senses that are worth keeping apart:

- **between sides**: no seat, faction or turn order is favoured, so a result
  reflects play rather than where one sat;
- **among options**: no strategy, unit, card, route or choice is the best one
  in every situation, so the player has to read the situation to choose.

A **dominant strategy** is at least as good as every alternative whatever
happens; its mirror is a **dominated option**, one that is never the best
choice. A **degenerate** strategy (a practitioner term, associated with Sirlin
and not ingested) is a dominant one that also flattens play: once found, it is
all anyone does. **Intransitivity** is the classic cure: A beats B, B beats C,
C beats A, as in rock–paper–scissors, so every option has a case and none wins
everywhere. **Cost curves** (a term from Schreiber's balance writing, not
ingested) price each option's benefit against what it costs, so options can
be compared and tuned on one scale. The definitions in this paragraph are our
gloss of standard design and game-theory vocabulary [T].

Balance is found and fixed mostly by play: playtests, simulated self-play, and
deliberate attempts to break the game.

## Origin

Game theory gives *dominance*; design practice gives the rest. In the vault
the idea arrives through Meier's "no obviously best option" (secondhand,
[[sources/interesting-decisions-debate|Compton 2019]]), Björk and Holopainen's
rock–paper–scissors pattern (secondhand,
[[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]],
p. 4), MDA's tuning of Monopoly
([[sources/mda-framework|Hunicke et al. 2004]], pp. 3–4) and the automated
game-design line, which filters games that favour one side
([[sources/browne-2012-ludi-evolutionary-game-design|Browne 2012]];
[[sources/todd-2024-gavel|Todd et al. 2024]]). The main craft texts on balance
are not ingested (see the question below).

## Claims

### Why dominance matters

- [T] Even in open systems players follow the game's contract and seek the
  best strategy, so sessions fall into patterns; if the best strategy is dull,
  the game is dull ([[sources/juul-2002-emergence-and-progression|Juul 2002]],
  p. 327).
- [P] Given an optimal path, players take it over the intended play, and play
  becomes predictable and stale
  ([[sources/koster-2003-theory-of-fun|Koster 2003]], s. ~25–29).
- [P] An interesting decision has no obviously best option; dominated options
  add friction without interest and should be cut
  ([[sources/interesting-decisions-debate|Compton 2019]]).
- [T] The rock–paper–scissors pattern is marked by the absence of a winning
  strategy and by the tension that creates (Björk and Holopainen, via
  [[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]],
  p. 4).
- [P] In stat-driven fiction, opposed pairs of stats keep options viable so
  that no single strategy dominates
  ([[sources/choice-of-games-design-articles|Fabulich 2011b]]).
- [T] A dominated option can be found by analysis before play: under each
  modelled player goal, label what each option advances or threatens; an option
  with no positive label under any goal is dominated
  ([[sources/mawhorter-choice-poetics|Mawhorter et al. 2018]], pp. 1–2; the
  detection use is the source page's reading).

### Balance between sides, and over a game

- [E] A game that favours one side fails LUDI's cheap filters before anything
  else is measured, along with games that never finish or run too short or long
  ([[sources/browne-2012-ludi-evolutionary-game-design|Browne 2012]], pp. 6–7).
- [T] GAVEL scores balance alongside decisiveness, completion, agency, coverage
  and depth, combined by harmonic mean so that one failed axis cannot hide
  behind the rest ([[sources/todd-2024-gavel|Todd et al. 2024]], p. 6).
- [E] In designed games an agent that does nothing almost never wins or scores;
  where it does, the design is suspect
  ([[sources/nielsen-2015-rapp|Nielsen et al. 2015]], p. 11).
- [T] A reinforcing loop unbalances a game over time: Monopoly's leader can
  punish the others ever more effectively until tension and agency are gone
  ([[sources/mda-framework|Hunicke et al. 2004]], p. 3). [P] Fixes are
  subsidies, taxes and clocks, and each fix carries a legibility cost (pp. 3–4).
  See [[concepts/feedback-loops]].
- [P] Pope tuned *Papers, Please*'s economy with a simulator so the average
  player stayed under steady pressure, placed a relief event where the curve
  fell below zero, and used play-style bots to test pacing and balance
  ([[sources/pope-2012-2013-papers-please-devlog|Pope 2012–2013]], #535, #620).
- [P] Symmetric starts with perfect information make players adopt the same
  strategy and the right move obvious; Costikyan's own prototype of this kind
  was dull ([[sources/costikyan-2013-uncertainty-in-games|Costikyan 2013]],
  p. 106). A random or secret spread of starting assets breaks the symmetry
  without tilting the game, so players value resources differently and cannot
  read each other's standing at a glance (pp. 84–85).
- [P] Asymmetry deepens analysis: when a commodity is worth more to one player
  than another, or factions have different units, each must model what the
  others want; factions that differ only in look add nothing (Costikyan 2013,
  pp. 89–90).

### Finding imbalance

- [P] A paper prototype tests balance while the project is still easy to
  change, and exposes holes in the rules, including dominant strategies
  ([[sources/sigman-2005-paper-prototyping|Sigman 2005]], benefits section).
- [P] Fullerton gives balance its own chapter, beside functional and complete
  (2e table of contents, Ch. 10), and the post-session questions include what
  loopholes the tester found
  ([[sources/fullerton-game-design-workshop|Fullerton]], via TUM s. 19–20,
  secondary).
- [P] When tuning, double or halve a value rather than nudging it, to explore
  the space quickly (Meier, via
  [[sources/interesting-decisions-debate|Johnson 2009]], lesson 1).
- [P] Finer-grained systems widen the possibility space and the room for
  exploits; exploits that break levels have to be closed
  ([[sources/smith-2001-future-of-game-design|Smith 2001]], I, III).
- [P] Telling a simulated player about exploit strategies biases its estimate
  of difficulty; give it typical strategies only
  ([[sources/xiao-yang-2024-llm-difficulty-testers|Xiao & Yang 2024]], p. 11).
  Our reading [S]: exploit-hunting and typical play are different jobs and
  belong to different seats.
- [S] In narrative systems, if the end states of many runs collapse onto one
  protagonist type, the system probably has a dominant strategy (the
  instrument reading on the
  [[sources/dubbelman-2016-narrative-game-mechanics|Dubbelman 2016]] source
  page; untested).

### When an exploit is a feature

- [T] Gaming a rule system is not necessarily malicious; bending rules is
  itself an intrinsic pleasure of play
  ([[sources/knaving-bjork-designing-for-fun|Knaving & Björk 2013]], p. 133).
- [P] Valve kept a tester-found skip in *Portal* as a "ninja" solution and moved
  few-portal solutions into optional challenge maps
  ([[sources/valve-2007-portal-developer-commentary|Valve 2007]], TC13, TC14).

### Balance and meaning

- [T] When the good and bad options of a moral choice pay out about the same,
  the choice becomes economic rather than ethical
  ([[sources/stang-2019-this-action-will-have-consequences|Stang 2019]], "A man
  chooses, a slave obeys").
- [E] The choices players remember as meaningful often set one kind of value
  against another (moral against strategic or emotional)
  ([[sources/iten-meaningful-choices|Iten et al. 2017]], abstract): a way to keep
  options live without making them equal on one scale.

## Variants and contradictions

> [!contradiction] Close the exploit, or keep it?
> Smith says exploits that break levels must be bulletproofed (2001, I, III).
> Valve kept a tester-found skip as a named trick (2007, TC14), and Knaving and
> Björk count rule-bending among the pleasures of play (2013, p. 133). The
> difference is in what the exploit does to the target experience: one that
> bypasses what the game is for is a flaw; one that rewards understanding is a
> feature. See [[concepts/proxy-scoring-and-gaming-the-system]],
> [[concepts/physics-puzzles-and-emergence]].

> [!contradiction] Balance can empty a choice
> Compton and Fabulich want no option to dominate (Compton 2019; Fabulich
> 2011b). Stang shows the cost of the usual remedy: equal payoffs turn a moral
> choice into bookkeeping (2019). Iten et al.'s finding suggests the way
> through: balance options *across* kinds of value, not *on* one scale.

> [!contradiction] Is playtesting for balance?
> MDA tunes by playtesting "until it is balanced" (Hunicke et al. 2004, p. 4),
> and Sigman puts balance first among what paper tests. Valve's slides say a
> playtest is for fun, explicitly not balancing
> ([[sources/ambinder-2009-valve-playtesting|Ambinder 2009]], s. 6). Partly
> scale: Valve moves balance to telemetry and design experiments. The live
> question is which instrument answers it, and the automated line answers with
> self-play.

> [!contradiction] Balanced, or decisive?
> A perfectly balanced contest can stall. GAVEL scores decisiveness beside
> balance (Todd et al. 2024, p. 6), and MDA's own time-pressure fixes sharpen
> the leader's advantage on purpose to end the game (p. 4). Balance at the start
> and in the middle, decisiveness at the end [S]; see [[concepts/feedback-loops]].

> [!contradiction] Fair start, flat game
> Balance between sides is usually sought through symmetry, as in the seat
> checks under Use. Costikyan finds symmetry with perfect information dull, and
> breaks it on purpose with secret or random assets
> ([[sources/costikyan-2013-uncertainty-in-games|Costikyan 2013]], pp. 84–85,
> 106). Both hold if the asymmetry is in *what* each player has and wants, while
> the *odds* of each seat stay even [S]. See [[concepts/uncertainty]].

> [!question] Ingest candidates
> The page names the field's balance authors without having read them:
> - Sirlin, *Playing to Win* (2006) and his writing and talks on balancing
>   competitive multiplayer games (degenerate strategies, counters);
> - Schreiber, *Game Balance Concepts* (2010 online course) and Schreiber and
>   Romero, *Game Balance* (2021), for cost curves and transitive and
>   intransitive balance; the course's licence needs checking, as the vault's
>   CC BY note concerns *Game Design Concepts*;
> - Adams and Dormans, *Game Mechanics: Advanced Game Design* (2012), for
>   Machinations and the economy view of balance;
> - Elias, Garfield and Gutschera, *Characteristics of Games* (2012);
> - Björk and Holopainen, *Patterns in Game Design* (2005), for the primary
>   rock–paper–scissors and catch-up patterns.
> Until one of these is in, claims about cost curves and counter design are
> lore [S].

## The studio

> [!studio] The exploiter, and testing order
> The Author Studio runs an instrument-side exploiter, black box and white box,
> to find cheese, loopholes and soft-locks in a playable build. On Out of
> Bounds it found a soft-lock and eight routes the design never meant, and said
> nothing about feel; the retrospective's lesson is that it should run before a
> panel, not beside it, so that the panel is not spent on a broken route
> ([[synthesis/out-of-bounds-process-retrospective]]). This is the vault's only
> field evidence on exploit-hunting.

> [!studio] G7 playouts
> For the optional mechanical medium, balance, decisiveness and the RAPP skill
> gap are planned playout measures ([[studio/studio-mode-architecture]], E2;
> [[frameworks/gavel-metrics]]). Not built.

## Related

[[concepts/interesting-decisions]] · [[concepts/feedback-loops]] ·
[[concepts/emergent-dynamics]] · [[concepts/abstract-game-design]] ·
[[concepts/meaningful-choice]] · [[concepts/false-choice]] ·
[[concepts/choice-poetics]] · [[concepts/systemic-dilemmas]] ·
[[concepts/proxy-scoring-and-gaming-the-system]] ·
[[concepts/multiple-solutions-and-systemic-design]] ·
[[concepts/physics-puzzles-and-emergence]] · [[concepts/challenge-and-difficulty]] ·
[[concepts/playtesting]] · [[concepts/iterative-design]] ·
[[concepts/llm-playtesters]] · [[frameworks/game-design-patterns-bjork]] ·
[[frameworks/gavel-metrics]] · [[frameworks/mda]] · [[lit/meier-sid]]

## Use

### Author side

- For every option (a card, a unit, a route, a stat to build), name the
  situation where it is the right pick. An option with no such situation
  should be cut or rewritten.
- Give each strong option something that answers it. Prefer circles of
  answers, where each option is weak to another, to a ladder where one sits on
  top.
- Price options against each other: when one does more, make it cost more,
  arrive later or close something off.
- Play the game as the player who only wants to win. Find the line that player
  would take every time, and ask whether it is also the most interesting way
  to play. If it is not, change the rules until it is.
- Play it again as the player who wants to break it: do things early, late,
  twice, out of order, from the wrong place. Decide for each break whether it
  stays as a trick to discover or goes.
- Give players different hands, goals or secret assets from the start, so the
  same thing is worth more to one than another, while keeping each seat's
  chances even.
- Check the seats: whoever moves first or chooses first should not win more
  often for that reason alone. Where it helps, give the second seat something
  in return.
- Tune boldly. Double or halve a value, see what moves, then settle.
- In a story with tracked values, set values in opposed pairs, and set moral
  options against other kinds of gain, not against equal payouts.
- Keep a written list of the strategies you and others have found, and what
  each was meant to do.

### Instrument side

- **Seat and order fairness:** win rate by seat and by turn order over many
  playouts.
- **Dominated-option search:** under several modelled player goals, options
  that are never better than an alternative.
- **Matchup table:** outcomes for each pairing of strategies, units or
  openings; look for one row that wins every column, and for cycles.
- **Strategy census:** recurring strategies in play logs and their share of
  wins; a single strategy taking most wins across player types is the warning.
- **Skill and idle baselines:** search, random and do-nothing agents; an idle
  agent that wins means the rules reward nothing.
- **Exploit runs:** a separate exploiter seat, black box then white box, run
  before any panel; each finding reproduced by exact steps and tagged as kept
  or closed after the author decides.
- **Typical-play estimates** from seats that were never told the exploits.
- **IF analogue:** spread of end states over many runs; collapse onto one
  outcome type across differently motivated players.
