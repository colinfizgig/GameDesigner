---
title: Emergent dynamics
type: concept
status: draft
domains: [systems, mechanics, narrative, evaluation]
feeds: [handbook, instruments]
evidence: mixed
tags: [emergence, dynamics, strategies, exploits, bluffing, forcing-moves, unused-rules, card-games, board-games, story-events]
sources: ["[[sources/mda-framework]]", "[[sources/dubbelman-2016-narrative-game-mechanics]]", "[[sources/browne-2012-ludi-evolutionary-game-design]]", "[[sources/nielsen-2015-rapp]]", "[[sources/todd-2024-gavel]]", "[[sources/li-2025-cardiverse]]", "[[sources/knaving-bjork-designing-for-fun]]", "[[sources/deterding-2011-defining-gamification]]", "[[sources/bond-2009-reviews-inform-design]]", "[[sources/jefferies-2018-shadows-of-doubt-devblog-10]]", "[[sources/potter-2022-shadows-of-doubt-preview]]"]
created: 2026-10-08
updated: 2026-10-17
---

# Emergent dynamics

**Definition.** Patterns of play (strategies, behaviours, recurring situations,
story events) that arise when rules act on each other and on players' choices,
without being written down as rules. Bluffing is not a rule of poker; it emerges
from hidden hands and betting. Emergent dynamics are MDA's middle layer seen from
its unscripted side: the run-time behaviour that the designer shapes only
indirectly, by choosing mechanics.

Related but separate: [[concepts/embedded-vs-emergent-narrative]] (whether the
*story* is authored or arises from play, and whether the latter counts as
narrative at all) and [[concepts/feedback-loops]] (one specific source of
emergent behaviour).

**Origin.** MDA's "dynamics" ([[sources/mda-framework|Hunicke et al. 2004]], pp. 2, 4);
Dubbelman's account of mechanics that make story events likely
([[sources/dubbelman-2016-narrative-game-mechanics|Dubbelman 2016]]); the automated
game-design line, where emergent play is what self-play is run to discover
([[sources/browne-2012-ludi-evolutionary-game-design|Browne 2012]]).

## Claims

### Emergence from rules

- [P] The mechanics of card games (shuffling, trick-taking, betting) give rise to
  dynamics such as bluffing; shooters' weapons and spawn points produce camping
  and sniping; golf's clubs, sand traps and water hazards sometimes produce broken
  or drowned clubs ([[sources/mda-framework|Hunicke et al. 2004]], p. 4).
- [T] Interacting coded subsystems produce complex, dynamic and often
  unpredictable behaviour, so designers must weigh interdependencies before
  changing anything ([[sources/mda-framework|Hunicke et al. 2004]], p. 1).
- [T] There are no "AI mechanics" as such: agent intelligence and coherence come
  from AI logic interacting with gameplay logic
  ([[sources/mda-framework|Hunicke et al. 2004]], p. 5; see
  [[concepts/ai-as-gameplay-component]]).
- [E] A game's nature emerges in play, so LUDI's fitness came from self-play; the
  evolved games turned out to embody known design principles, such as forcing
  moves, that nobody had written into them
  ([[sources/browne-2012-ludi-evolutionary-game-design|Browne 2012]], pp. 6, 7–10). Its
  best-known game, *Yavalath*, gets depth from one simple twist: making a line of
  three loses (p. 7).

### Emergence the designer wants: story events

- [T] Mechanics raise the *probability* of story events; they do not guarantee
  them. The designer influences characters' behaviour but cannot dictate it as a
  novelist can ([[sources/dubbelman-2016-narrative-game-mechanics|Dubbelman 2016]], pp. 43, 49).
- [T] One story event usually needs a cluster of rules working together. In
  *Left 4 Dead 2*, "a survivor cut off from the group" comes from scarce
  resources, items placed off the main path, low-visibility levels, an
  incapacitated state, and special enemies that drag one survivor away
  ([[sources/dubbelman-2016-narrative-game-mechanics|Dubbelman 2016]], pp. 45–46).
- [T] Unconventional verbs plus economic and time rules can produce events rare in
  games: moral dilemmas, and divergent protagonist types (law-abiding,
  merciful, corrupt, desperate) that depend on how the player engages the rules
  ([[sources/dubbelman-2016-narrative-game-mechanics|Dubbelman 2016]], pp. 47–48).
- [P] A mystery's central event can come from routine rules. In *Shadows of
  Doubt* the killer is an ordinary simulated citizen: it picks a victim
  among its acquaintances, waits until they are alone, and takes the weapon
  home, and any citizen could kill any other
  ([[sources/jefferies-2018-shadows-of-doubt-devblog-10|Jefferies 2018]], n.p., murder; [[sources/potter-2022-shadows-of-doubt-preview|Potter 2022]], n.p.).

### Emergence the designer did not want

- [E] A frequent failure in generated board games is rules or components that
  play never uses: written design with no dynamic at all
  ([[sources/todd-2024-gavel|Todd et al. 2024]], p. 9).
- [E] Simulated play logs, compared with the written rules, catch mismatches
  between what a card game says it does and what its code makes happen
  ([[sources/li-2025-cardiverse|Li et al. 2025]], pp. 8–9).
- [E] In well-designed games an agent that does nothing almost never wins or
  scores; where it does, the design is suspect
  ([[sources/nielsen-2015-rapp|Nielsen et al. 2015]], p. 11).
- [S] A simplified scoring model steers players toward whatever it counts, even
  against the intended activity (the hypothetical oversized muffin)
  ([[sources/knaving-bjork-designing-for-fun|Knaving & Björk 2013]], p. 132).

### Emergence players bring

- [T] Exploiting a rule system ("gaming the system") is not necessarily
  malicious: bending rules is itself an intrinsic pleasure of play
  ([[sources/knaving-bjork-designing-for-fun|Knaving & Björk 2013]], p. 133).
- [T] One informal rule or shared goal added by a group can turn a gamified
  application into a game; elements *afford* gameful readings rather than being
  gameful ([[sources/deterding-2011-defining-gamification|Deterding et al. 2011]], p. 11).
- [E] Reviewers count emergent tactics among the marks of *variety*, one of the
  qualities they reward most ([[sources/bond-2009-reviews-inform-design|Bond & Beale 2009]],
  pp. 420–421; [[concepts/variety-and-cohesion]]).

## Variants and contradictions

> [!contradiction] Exploits: harm, pleasure, or neither
> Knaving and Björk hold both that a counted model distorts the behaviour it was
> meant to support (p. 132) and that exploiting rules is an intrinsic pleasure of
> play (p. 133). MDA treats camping and sniping as neutral dynamics to be steered
> by tuning (p. 4). The disagreement is about values, not facts: an exploit is a
> flaw when it betrays the target experience and a feature when it serves it.

> [!contradiction] Can emergence be designed?
> Dubbelman says mechanics only raise the odds of an event (pp. 43, 49); LUDI's
> games show principles nobody wrote (Browne, pp. 7–10). Yet MDA's whole method
> assumes the designer can reason from mechanics to dynamics well enough to tune
> (pp. 3–4). Both hold: dynamics can be anticipated in kind and steered in
> frequency, but only play shows them in full.

> [!question] Emergent story and narrativity
> Whether an emergent sequence of events *is* a story is contested (Aarseth's
> "narrativism" against Dubbelman's cognitive view). See
> [[concepts/embedded-vs-emergent-narrative]] and [[concepts/narrativity-of-play]].

## The studio

> [!studio] What emerged in d0 that nobody wrote
> Under naive random play, the pitch's promised ending was rare (2–9%) and a
> careless ending dominated; one game stranded 95% of random runs six choices in
> ([[studio/d0-baseline-findings]] §2). None of that is in the text of the games;
> it is a dynamic of their structure, visible only by walking them. The studio
> spec frames the ending finding as a property to watch, not a verdict: the Author
> should declare what earns each ending so "rare" can be read as earned or as
> hidden.

> [!studio] Mechanical games
> For the optional G7 medium (abstract and card games), the playout instruments
> are how emergent strategies would be observed: GAVEL's cascade, LUDI's cheap
> filters first, the RAPP skill gap ([[studio/studio-mode-architecture]] E2).

## Related

[[concepts/feedback-loops]] · [[concepts/games-as-artifacts]] ·
[[concepts/embedded-vs-emergent-narrative]] · [[concepts/narrative-game-mechanics]] ·
[[concepts/systemic-dilemmas]] · [[concepts/proxy-scoring-and-gaming-the-system]] ·
[[concepts/play-affordances]] · [[concepts/ai-as-gameplay-component]] ·
[[concepts/variety-and-cohesion]] · [[frameworks/mda]] ·
[[frameworks/mechanics-as-verbs]] · [[frameworks/gavel-metrics]]

## Use

### Author side

- For each mechanic, list the strategies and situations it invites players to
  invent. Play it through from three chairs: the player who wants to win, the
  player who wants to see everything, and the player who wants to break it.
- Keep the emergent strategies that serve the target experience. Price or tune
  away those that do not, and turn a few exploits into named tricks the player
  can discover.
- To make a story event likely without scripting it, stack several pressures
  toward it (scarcity, a vulnerable state, a time limit, an agent whose rule
  pushes toward it), and keep a planned fallback beat in case it never fires.
- Prefer a few rules that act on each other to many that act alone. Check that
  every rule touches at least one other rule and is used in play.
- Look for forcing situations: simple rules whose combination obliges the other
  player to respond.
- Where the piece is about skill or attention, make sure engaged play does
  clearly better than careless play.
- Leave room for the goals players set themselves.

### Instrument side

- **Strategy census:** cluster play logs (human or simulated) for recurring
  strategies the rules do not name; track which survive across versions.
- **Exploit census:** exploits found in playtests, and whether players treat
  them as fun or as breaking the game.
- **Unused-component check:** rules, cards, items, variables or knots never used
  or reached in any playout or walk.
- **Event incidence:** for each designed target event, how often it occurs across
  runs and on which state paths; planned events should be near-certain, emergent
  ones frequent but not certain.
- **Skill and do-nothing baselines:** outcome gaps between informed, random,
  first-option and do-nothing agents.
- **Rules-versus-play consistency:** play logs judged against the written rules
  or the design brief.
