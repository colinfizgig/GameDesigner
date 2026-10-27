---
title: Feedback loops
type: concept
status: draft
domains: [systems, mechanics, structure, evaluation]
feeds: [handbook, instruments]
evidence: mixed
tags: [feedback-loops, runaway-leader, catch-up, snowball, comeback, drama, game-length, balance, card-games, board-games, systemic-pressure]
sources: ["[[sources/mda-framework]]", "[[sources/browne-2012-ludi-evolutionary-game-design]]", "[[sources/todd-2024-gavel]]", "[[sources/nielsen-2015-rapp]]", "[[sources/dubbelman-2016-narrative-game-mechanics]]", "[[sources/knaving-bjork-designing-for-fun]]", "[[sources/cormio-2024-design-approaches-conversations]]"]
created: 2026-10-08
updated: 2026-10-08
---

# Feedback loops

**Definition.** A structure in a game's rules where the result of a change in
state feeds back into the next change. A **reinforcing** (positive) loop amplifies
differences: the leader gains the means to lead further, the strong deck draws
into more strength, the wealthy player taxes the poor. A **balancing** (negative)
loop damps them: trailing players get help, leaders pay costs, the thermostat
switches off when the room is warm. Loops are the main thing that shapes how the
gap between players, or between the player and the game, changes over a session,
and so they shape tension, pacing, game length and whether late choices still
matter.

Not to be confused with [[concepts/feedback-and-legibility]], which is about the
*information* a game gives the player about their standing and the effect of
their actions. The two meet: a loop the player cannot see is a loop they cannot
plan around.

**Origin.** MDA treats feedback systems as one of its "dynamic models", drawing a
thermostat and Monopoly's money flow as examples
([[sources/mda-framework|Hunicke et al. 2004]], p. 3). The *positive/negative* labels
are standard systems vocabulary, not MDA's words [T, our gloss]. The fuller
formal treatment in game design (Dormans's Machinations, 2012) is not ingested;
the vault knows it only as a citation in
[[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]] (p. 19).

## Claims

### The runaway leader

- [T] Feedback-system models show how particular states or changes affect the
  overall state of play. In Monopoly, as leaders grow richer they can penalise
  the others ever more effectively while the poor grow poorer; as the gap widens,
  only a few players, sometimes one, stay really invested, and dramatic tension
  and agency are lost ([[sources/mda-framework|Hunicke et al. 2004]], p. 3).
- [P] Two families of fix, both at the mechanics layer
  ([[sources/mda-framework|Hunicke et al. 2004]], pp. 3–4):
  - **damp the loop**: subsidies for lagging players and taxes on leaders,
    applied at natural checkpoints (passing Go, leaving jail, owning monopolies
    above a value threshold), to keep trailing players within reach;
  - **end it sooner**: time-pressure rules such as a constant-rate tax on
    holdings, doubled payouts on monopolies (so players separate quickly), or
    randomly dealing out low-value properties. Note that doubling payouts
    *sharpens* the reinforcing loop on purpose, to shorten the game.
- [P] Departing from realism to fix a loop is acceptable because reality is not
  always fun, though it costs the game's fidelity to what it models
  ([[sources/mda-framework|Hunicke et al. 2004]], p. 3).
- [P] Corrective rules have a legibility cost: a tax that needs complex
  calculation makes it hard for players to track cash and standing, which erodes
  their investment ([[sources/mda-framework|Hunicke et al. 2004]], p. 4).

### Modelling before play

- [P] Probability models predict loop-driven properties before playtesting: the
  2d6 distribution predicts how long it takes to circle the Monopoly board, and so
  how board-size or layout changes will lengthen or shorten the game
  ([[sources/mda-framework|Hunicke et al. 2004]], pp. 3–4).

### What automated evaluation of board games found

- [E] LUDI computed aesthetic measures from self-play traces. One, *drama*, is how
  often the eventual winner had been behind and came back. Seventeen of 57
  measures correlated strongly with human rankings of 79 existing games
  ([[sources/browne-2012-ludi-evolutionary-game-design|Browne 2012]], p. 6).
- [E] Cheap filters did most of the work: games that do not finish, favour one
  side, or run too short or too long fail first; length alone rejected over 95%
  of evolved games with few false positives
  ([[sources/browne-2012-ludi-evolutionary-game-design|Browne 2012]], pp. 6–7). Length
  is largely a loop property: games with only balancing loops stall, games with
  strong early reinforcing loops end trivially [S, our reading].
- [T] GAVEL's fitness combines balance, decisiveness, completion, agency,
  coverage and strategic depth by harmonic mean, so a game that fails badly on one
  axis cannot hide behind the others ([[sources/todd-2024-gavel|Todd et al. 2024]], p. 6).
- [E] In well-designed games, stronger players beat weaker ones by a clear
  margin, and an agent that does nothing almost never wins or scores
  ([[sources/nielsen-2015-rapp|Nielsen et al. 2015]], pp. 8–11). A loop strong enough to
  hand the win to whoever got lucky early would shrink that margin [S].

### Loops in narrative systems

- [T] In *Papers, Please*, an income rule, a time rule, a family that needs
  money and rules that grow stricter each day form an accumulating pressure:
  honest play gets harder each day, and the dilemmas (bribes, separated families)
  come from the system first and scripts second
  ([[sources/dubbelman-2016-narrative-game-mechanics|Dubbelman 2016]], pp. 47–48). This
  is a reinforcing loop used for drama ([[concepts/systemic-dilemmas]]).
- [S] In choice-based IF, a stat or relationship score that unlocks the options
  that raise it further is a reinforcing loop; early choices can compound until
  later choices no longer change the outcome. This is the narrative form of the
  runaway leader (suggested in [[sources/mda-framework]]'s guidance; not tested
  by any source).

### Score as a loop the player closes

- [S] Any score is a simplified model of what the design values, and players will
  optimise what is counted, sometimes against what was meant
  ([[sources/knaving-bjork-designing-for-fun|Knaving & Björk 2013]], p. 132). Once a player
  learns what pays, play feeds the counter and the counter steers play: a loop
  through the player ([[concepts/proxy-scoring-and-gaming-the-system]]).

## Variants and contradictions

> [!contradiction] Runaway as flaw, or as the way a game ends
> MDA treats Monopoly's widening gap as the loss of tension and agency (p. 3), yet
> its own time-pressure fixes deliberately sharpen differentiation to end the
> game sooner (p. 4). LUDI rewards comebacks (drama) but also rejects games that
> never resolve (Browne, 2012, pp. 6–7), and GAVEL scores decisiveness alongside
> balance (Todd et al., 2024, p. 6). The loop is neither good nor bad; the design
> question is *when* it should start to bite. Our reading [S]: balancing loops
> early and in the middle, a reinforcing loop or a clock near the end, so the
> leader becomes certain late.

> [!contradiction] Correction against legibility
> Catch-up rules damp the runaway but, if complex, hide each player's standing
> (MDA, p. 4). Knaving and Björk show the reverse risk: a simple, legible count is
> legible *because* it simplifies, and players optimise the simplification
> (p. 132). Clear standing and faithful modelling pull against each other.

> [!contradiction] Fidelity
> MDA licenses departing from reality to fix a loop (p. 3); Knaving and Björk
> treat simplification as a hazard when the real activity is the point (p. 132).
> A card or board game that models a real practice, or a weird premise with its
> own internal logic, feels both pulls.

> [!question] Research gap
> The vault has no primary source on loop design for card and board games
> (Machinations; catch-up mechanisms; deck-building engines and deck thinning;
> "take-that" targeting of leaders). Claims about those patterns would currently
> be lore [S]. Worth ingesting before G7.

## The studio

> [!studio] G7 and the playout instruments
> Studio mode's optional second medium (G7) is small abstract or card games in a
> JS rules DSL, scored with GAVEL-style playout metrics and with Browne's drama
> and lead-change measures and the RAPP skill gap ([[studio/studio-mode-architecture]]
> Parts B, E2). Those instruments read loop behaviour directly; this page is the
> design side they would measure. A public-domain candidate test game, *Jetan*
> (1922), is noted in [[studio/open-decisions-and-next-steps]] §A.

> [!studio] A loop in the process itself [S]
> The workshop found that a revision charge framed as a list of problems produced
> gravity, and that memory under a problem frame lowered tone with each re-lay
> ([[studio/workshop-direction-process]] §4). Read as a reinforcing loop between
> critique and tone; the fix was to break the loop with a fresh commission written
> as wants.

## Related

[[concepts/emergent-dynamics]] · [[concepts/feedback-and-legibility]] ·
[[concepts/pacing-and-intensity]] · [[concepts/agency]] ·
[[concepts/challenge-and-difficulty]] · [[concepts/systemic-dilemmas]] ·
[[concepts/proxy-scoring-and-gaming-the-system]] · [[concepts/resource-narrative]] ·
[[concepts/iterative-design]] · [[frameworks/mda]] · [[frameworks/gavel-metrics]]

## Use

### Author side

- For every quantity that accumulates (cards in hand, resources, board position,
  score, a stat, a relationship), trace what having more of it buys. If having
  more gets you more, you have built a reinforcing loop; if it costs you or helps
  your opponents, a balancing one. Draw the loops before tuning anything.
- Decide from the target aesthetics when each loop should bite. For a long
  contest with a decisive end, keep the middle balanced and let a reinforcing loop
  or a clock take over near the end, so the leader becomes certain late.
- Give the trailing player real routes back: a catch-up that costs the leader, a
  comeback card, a rule that lets players target whoever leads, an event that
  resets part of the board. Make those routes visible from the start.
- Keep corrective rules simple enough that every player can see their standing
  at a glance.
- When balancing loops would let a game drag, add a clock: depleting supply,
  escalating stakes, a fixed number of rounds.
- Model before testing. Use dice odds, deck composition and draw probabilities to
  predict length and swing, then check the prediction in play.
- In IF, treat stats and relationship scores as loops. Check whether an early
  lead closes off later choices, and decide whether that compounding is the story
  the piece wants to tell.
- When the piece wants a dilemma, build accumulating pressure: a recurring task,
  dependants who need a resource, and rules that tighten over time.

### Instrument side

- **Gap over time:** leader-to-last gap per turn across many playouts.
- **Lead changes and drama:** count of lead changes per game; share of games won
  by a player who was behind at some point (Browne's drama).
- **Point of no return:** the turn after which the eventual winner's lead is
  never lost, as a fraction of game length.
- **Length distribution** against the probability model's prediction; flag games
  that stall or end trivially.
- **Skill gap:** outcome difference between informed, random and do-nothing
  agents (RAPP); a strong early reinforcing loop driven by luck will shrink it.
- **IF analogue:** how fast the set of reachable endings collapses after early
  choices; spread of end-state protagonist types across runs (collapse onto one
  suggests a dominant strategy).
