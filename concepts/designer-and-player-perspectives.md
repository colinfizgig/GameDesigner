---
title: Designer and player perspectives
type: concept
status: draft
domains: [mechanics, systems, aesthetics, playtesting, process]
feeds: [handbook, instruments]
evidence: mixed
tags: [mda, designer-view, player-view, legibility, intention, rule-inference, playtesting]
sources: ["[[sources/mda-framework]]", "[[sources/deterding-2011-defining-gamification]]", "[[sources/church-1999-formal-abstract-design-tools]]", "[[sources/cormio-2024-design-approaches-conversations]]", "[[sources/ambinder-2009-valve-playtesting]]", "[[sources/level-design-book]]", "[[sources/li-2026-meeplelm]]", "[[sources/li-2026-autobg]]", "[[sources/xiao-yang-2024-llm-difficulty-testers]]"]
created: 2026-10-08
updated: 2026-10-08
---

# Designer and player perspectives

**Definition.** The designer and the player travel through the same game in
opposite directions. The designer works from rules up: mechanics produce
dynamics, which produce an experience (M → D → A). The player works from
experience down: they meet the tone first, then the behaviour they can observe,
and only eventually the rules they can operate (A → D → M). Much design failure
lives in the gap: a rule that is clear on the designer's map and invisible from
the player's chair.

**Origin.** MDA ([[sources/mda-framework|Hunicke et al. 2004]], p. 2), taken up by
Deterding et al. for gamification and by recent LLM work that reasons "rules →
dynamics → feelings".

## Claims

- [T] The two perspectives run in opposite directions through the same three
  layers; holding both shows how small changes in one layer cascade into the
  others, and the player's view encourages experience-driven rather than
  feature-driven design ([[sources/mda-framework|Hunicke et al. 2004]], p. 2).
- [T] Iterative analysis lets the designer work both ways: analyse the result to
  refine the implementation, and analyse the implementation to refine the result
  ([[sources/mda-framework|Hunicke et al. 2004]], p. 1).
- [T] How game elements are perceived depends on role; players infer mechanics
  from what they experience ([[sources/deterding-2011-defining-gamification|Deterding et al. 2011]], p. 11).
  Whether an artifact is a game or a gamified application can only be settled by
  appeal to designers' intentions or users' enactments (p. 14).
- [P] Players form their own plans (intention) when the world reacts clearly to
  what they do (perceivable consequence) and its rules stay consistent, so that
  failures make sense and players learn rather than feel cheated
  ([[sources/church-1999-formal-abstract-design-tools|Church 1999]], "Mario 64 Game Play").
  This is how the player side reaches the rules: by reading consequences.
- [E][P] Practitioners playtest a finished mechanic to see whether players
  understand it and do what the designer intended
  ([[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]], p. 14).
- [P] Players, not designers, know best what is fun; what they do matters more
  than what they say ([[sources/ambinder-2009-valve-playtesting|Ambinder 2009]], s. 8, 16).
  Testers' diagnoses of a problem are usually right even when their proposed
  fixes are not ([[sources/level-design-book|Level Design Book]], *Playtesting*).
- [E] Reasoning from rules through dynamics to felt experience (MDA-structured)
  improved a model's ability to predict how player communities receive board
  games ([[sources/li-2026-meeplelm|Li et al. 2026a]], p. 1). But general models
  simulated the systems-minded player reasonably and failed on experience-driven
  players (p. 43): reasoning from the designer's side reaches the player's
  experience only part of the way.
- [T] A flaw class in AutoBG's taxonomy is stated design intent contradicting
  actual play ([[sources/li-2026-autobg|Li et al. 2026b]], p. 17).
- [P] A simulated playtester should be given a player's knowledge only, not the
  designer's or an optimiser's ([[sources/xiao-yang-2024-llm-difficulty-testers|Xiao & Yang 2024]], p. 11).

## Variants and contradictions

> [!contradiction] Players know best, or players' fixes are wrong?
> Valve's line is that players, not designers, know what is best (Ambinder,
> 2009, s. 8). The Level Design Book says testers' diagnoses are right and their
> fixes usually wrong (*Playtesting*), and the studio treats a house player's
> suggestion as a symptom, never the fix ([[studio/studio-mode-architecture]] E3).
> Reconciled [S]: the player side owns the *problem*; the designer side owns the
> *solution*.

## The studio

> [!studio] The seats hold the two perspectives apart
> The Author holds the designer's map; the house plays with a player's knowledge
> only, through the ink runtime, and reports behaviour
> ([[studio/studio-mode-architecture]] Parts C, E3). The d0 finding that the
> pitch's promised ending is rare under naive play (2–9%) is a gap between the two
> views: the designer's graph contains the route, the player's walk seldom finds
> it ([[studio/d0-baseline-findings]] §2). The spec asks the Author to *declare*
> what earns each ending so that "rare" can be read as earned rather than hidden.

## Related

[[frameworks/mda]] · [[concepts/feedback-and-legibility]] ·
[[concepts/player-intention]] · [[concepts/games-as-artifacts]] ·
[[concepts/playtesting]] · [[concepts/llm-playtesters]] ·
[[concepts/persona-simulation]] · [[frameworks/formal-abstract-design-tools]]

## Use

### Author side

- Walk every design twice: once from the rules up, once as a first-time player
  who knows only what the screen has shown.
- For each state variable, write down where the player will see it act, and make
  that moment come soon after the choice that set it.
- Before each significant choice, give the player enough of the situation
  (stakes, likely reactions, their own standing) to form a plan.
- Keep the world's rules consistent, so that a player who learned one behaviour
  can reason forward from it.
- When a player reports a problem, believe the problem and design the fix
  yourself.
- When declaring what earns an ending, check that a player could find that route
  from the text alone.

### Instrument side

- **Rule inference:** after play, ask players (or simulated players) to state the
  rules as they understood them; compare with the real ones.
- **Intention match:** compare play with the Author's pre-stated expectation per
  mechanic or choice.
- **Earned or hidden:** for rare endings, check whether the route to them is
  signalled in the text a player sees.
- **Perspective control:** simulated players get only the player-visible state.
