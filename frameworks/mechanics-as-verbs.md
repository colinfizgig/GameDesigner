---
title: Mechanics as verbs (Sicart and Järvinen, via Dubbelman)
type: framework
status: draft
domains: [mechanics, narrative, choice, systems]
feeds: [handbook, instruments]
evidence: theoretical
tags: [mechanics, verbs, rules, state-change, unit-brief, npc-rules, card-games, sicart, jarvinen, dubbelman]
sources: ["[[sources/dubbelman-2016-narrative-game-mechanics]]", "[[sources/mda-framework]]", "[[sources/deterding-2011-defining-gamification]]", "[[sources/todd-2024-gavel]]"]
created: 2026-10-08
updated: 2026-10-08
---

# Mechanics as verbs

**What it is.** A way of defining game mechanics as *actions available to agents*
(the player and NPCs alike), set inside *rules* that define the space of
possible actions and govern how the game state changes. Dubbelman builds on
Sicart's and Järvinen's definitions and compresses the relation into one
sentence pattern ([[sources/dubbelman-2016-narrative-game-mechanics|Dubbelman 2016]], p. 42):

> *[agent]* can *[action]* by *[input]* and/but will *[state change]* if
> *[condition]*.

His board-game example: the player can aim and fire by rolling a die, and will
hit the target if the roll is a six (p. 42).

## Parts

- [T] **Järvinen:** mechanics guide players into particular behaviour by
  constraining the space of possible plans for reaching goals
  ([[sources/dubbelman-2016-narrative-game-mechanics|Dubbelman 2016]], p. 42).
- [T] **Sicart:** mechanics are methods invoked by agents to interact with the
  game state; any agent can invoke them, AI agents included (p. 42).
- [T] **Mechanics versus rules:** mechanics are the interactions with state;
  rules provide the possibility space and regulate transitions between states.
  Both structure the player's behaviour, and mechanics influence it without
  determining it (p. 42).
- [T] **Verbs:** because mechanics are actions, they are best named by verbs:
  move, shoot, inspect, stamp (p. 42).
- [T] **Analytic lens:** to study a mechanic's narrative work, look at the set of
  available actions (for players and NPCs), their contexts of use and
  restrictions, and the state changes they cause (p. 44).

## How it relates to other definitions

- [T] MDA defines mechanics twice: as components at the level of data and
  algorithms ([[sources/mda-framework|Hunicke et al. 2004]], p. 2), and as the actions,
  behaviours and control mechanisms afforded to the player (p. 3). The verbs
  view is MDA's second definition made precise.
- [T] Deterding et al. separate mechanics and game design patterns (time
  constraint, limited resources, turns) from interface design patterns (badges,
  leaderboards, levels) ([[sources/deterding-2011-defining-gamification|Deterding et al. 2011]], p. 12).
  In verb terms: a badge is not a verb, and adding one gives the player nothing
  new to do.

## What it is for

Making each mechanic's job explicit: who can do it, how, what it changes, and
when. For narrative design, Dubbelman uses it to show how mechanics, more than
any other device, decide which stories a player can have (p. 41;
[[concepts/narrative-game-mechanics]]). For card games, every card is a verb
sentence: who may play it, at what cost, with what effect, under what condition.

## Critiques

- [T] Dubbelman calls the sentence pattern a simplification that does not do
  justice to the dynamic interrelation of mechanics, rules and states (p. 42).
- [T] The analysis stays at single story events, not how events chain into plots
  (p. 43).
- [E] Writing a mechanic down does not make play use it: rules that no playout
  touches are a common failure of generated games
  ([[sources/todd-2024-gavel|Todd et al. 2024]], p. 9). The sentence is a claim about
  play that only play can confirm ([[concepts/games-as-artifacts]]).

## The studio

> [!studio] The sentence is a unit-brief line
> The studio's unit brief asks for the choices offered and what each changes in
> state, and its state ledger flags any variable written but never read (a choice
> that silently does not matter) or read but never written (unreachable content)
> ([[studio/studio-mode-architecture]] C2, D5). Writing every choice and NPC rule
> as a verb sentence makes both checks trivial. The workshop's finding that some
> properties are governed by the brief rather than the pen
> ([[studio/lessons-from-the-witness-loop]] §1.5) predicts that choice quality
> will live in exactly these sentences.

## Concepts

[[concepts/narrative-game-mechanics]] · [[concepts/mechanic-recontextualization]] ·
[[concepts/systemic-dilemmas]] · [[concepts/false-choice]] ·
[[concepts/state-tracking]] · [[concepts/emergent-dynamics]] ·
[[concepts/ai-as-gameplay-component]] · [[concepts/game-design-elements]] ·
[[frameworks/mda]] · [[frameworks/formal-abstract-design-tools]] ·
[[frameworks/game-design-patterns-bjork]] · [[lit/dubbelman-teun]]

## Use

### Author side

- Write each choice in the unit brief as a verb sentence: who can do what, by
  which option, changing which state, under which condition.
- Write NPC behaviour the same way, as rules with conditions: if trust falls below
  a threshold, she takes the boat alone.
- For a card or board game, write every card and action as a verb sentence
  before writing its flavour text.
- Name the story events the piece needs, then find the verbs and rules that make
  each likely. Reach for unusual verbs (inspect, stamp, withhold, forge) when the
  common ones cannot reach the event.
- Give every verb at least one state change that some later rule or text reads.

### Instrument side

- Parse unit briefs: every choice names a state change and a condition; a choice
  with no state change is a candidate false choice
  ([[concepts/false-choice]]).
- State ledger: every written variable is read somewhere, every read variable is
  written somewhere.
- Unused-verb check: verbs and cards declared but never used in any walk or
  playout.
