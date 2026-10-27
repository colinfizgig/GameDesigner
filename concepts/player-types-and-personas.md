---
title: Player types and personas
type: concept
status: draft
domains: [motivation, playtesting, evaluation]
feeds: [handbook, instruments]
evidence: mixed
tags: [typologies, motivation-profiles, play-personas, procedural-personas, audience, house-panel]
sources: ["[[sources/mda-framework]]", "[[sources/yee-2005-motivations-mmorpgs]]", "[[sources/hamari-tuunanen-2014-player-types]]", "[[sources/holmgard-2019-procedural-personas]]", "[[sources/quantic-foundry-2015-gamer-motivation-model]]", "[[sources/bartle-1996-hearts-clubs-diamonds-spades]]", "[[sources/knaving-bjork-designing-for-fun]]", "[[sources/li-2026-meeplelm]]"]
created: 2026-10-08
updated: 2026-10-08
---

# Player types and personas

## Definition

Ways of representing the range of players a game serves. Four forms recur:

- **Typologies**: categories of player (Bartle's four, BrainHex's seven).
- **Motivation profiles**: continuous scores on several motivations at once
  (Yee; Quantic Foundry's twelve).
- **Play personas**: archetypes inferred from what real players did (behaviour
  data).
- **Procedural personas**: agents that enact an archetype, by a designer-written
  utility (Holmgård et al.) or a written disposition (an LLM persona).

The first two describe audiences; the last two are tools for testing. The
models themselves are on [[frameworks/bartle-and-player-typologies]]; LLM
simulation of personas is on [[concepts/persona-simulation]].

## Origin

Bartle's MUD essay (1996), its factor-analytic tests by Yee (2005 onward), the
critical synthesis of Hamari and Tuunanen (2014), and the move from play
personas (Canossa and Drachen) to procedural personas
([[sources/holmgard-2019-procedural-personas|Holmgård et al. 2019]]).

## Claims

- [T] A game's mix of aesthetics explains why different games appeal to
  different players, or to the same player at different times
  ([[sources/mda-framework|Hunicke et al. 2004]], pp. 2–3).
- [P] Retargeting a design at a new audience changes its aesthetic priorities,
  then its dynamics, mechanics and AI (same, pp. 4–5).
- [E] Motivations co-occur rather than exclude one another: achievement, social
  and immersion components barely correlate (r < .10), so one player can score
  high on all three ([[sources/yee-2005-motivations-mmorpgs|Yee 2005]], p. 5).
- [E] Exploration splits in two: understanding how the system works (with
  achievement) and discovering what the world holds (with immersion) (same,
  p. 5).
- [E] Story and fantasy form a distinct motivation cluster, separate from
  discovery and design (commercial model, unpublished psychometrics)
  ([[sources/quantic-foundry-2015-gamer-motivation-model|Quantic Foundry 2015]]).
- [T] Player types are abstractions of abstractions and should be measured as
  scales, not used as boxes
  ([[sources/hamari-tuunanen-2014-player-types|Hamari & Tuunanen 2014]], pp. 38, 44–45).
- [M] The typology literature has no dimension for sensory or aesthetic
  enjoyment or for playfulness (same, p. 47).
- [S] Designing for known types may breed those types (same, pp. 48–49).
- [T] Play personas describe what players did; procedural personas enact what
  players might do ([[sources/holmgard-2019-procedural-personas|Holmgård et al. 2019]], p. 2).
- [E] Personas with different priorities found different levels best and worst:
  content quality is persona-relative (same, p. 9). Their behaviour was not
  validated against humans (p. 10).
- [T] In shared spaces, what one kind of player enjoys can drive another away;
  changing what is rewarded changes who stays
  ([[sources/bartle-1996-hearts-clubs-diamonds-spades|Bartle 1996]], "Dynamics").
- [T] Players unwilling to engage with a game layer experience it as clutter;
  opt-in layers protect them
  ([[sources/knaving-bjork-designing-for-fun|Knaving & Björk 2013]], p. 133).
- [E] Personas derived bottom-up from clustered player reviews yielded five
  stable board-game player types ([[sources/li-2026-meeplelm|Li et al. 2026a]], p. 5).

## Contradictions

> [!contradiction] Boxes or scales
> Common use treats Bartle's types as exclusive; Yee's data show independent,
> combinable motivations that reshuffle Bartle's categories (pp. 3–5); Hamari
> and Tuunanen answer that Bartle's axes were always scales and the rigidity is a
> usage error (p. 38). See [[frameworks/bartle-and-player-typologies]].

> [!contradiction] Fixed personas versus self-fulfilling typologies
> Testing needs fixed, pre-registered personas so results compare across
> versions (Holmgård et al.). A fixed panel the Author is tuned against is
> exactly Hamari and Tuunanen's self-fulfilling typology, and a Goodhart risk.
> Hold personas fixed within a measurement, vary them between measurement
> cycles, and keep them out of the Author's sight.

> [!contradiction] MDA's audiences
> MDA's worked example assigns audiences by age and gender stereotype; treat
> that as dated framing, not guidance (Hunicke et al., pp. 4–5).

> [!studio] Panel composition is a sampling decision ([[studio/lessons-from-the-witness-loop]], §2)
> In the workshop, an all-mirth panel floored every tragedy; adding attested
> tragedy appetites separated the grave plays; one persona never clapped in
> about 20 showings and served as a control voter. The studio's starting house
> list is motive-based (see every door; play for one character; play to win;
> tired skimmer; against the author) ([[studio/studio-mode-architecture]], E3).
> The open question is how to keep approval *earnable* for each declared
> aesthetic ([[studio/open-decisions-and-next-steps]], §B.5).

## Related

[[frameworks/bartle-and-player-typologies]] · [[concepts/persona-simulation]] ·
[[concepts/llm-playtesters]] · [[concepts/playtesting]] ·
[[concepts/aesthetics-of-play]] · [[concepts/intrinsic-motivation]] ·
[[concepts/social-play]] · [[frameworks/mda]] · [[frameworks/pens-and-sdt-in-games]]

## Use

### Author side

- State who the game is for and what they come for, in terms of appetites
  (mastery, completion, discovery of how things work, discovery of what the
  world holds, story and fantasy, company, self-expression, sensory pleasure).
- Picture concretely how players with different appetites, and different
  amounts of patience, will move through it. Make sure each appetite the game
  claims to serve has something worth staying for, and know which parts are
  for whom and which parts cost whom.
- Expect most players to want several things at once, in different measure.
- When the audience changes, re-derive what the game should make players feel,
  then rebuild from there rather than reskinning.

### Instrument side

- Define house personas as written, fixed, pre-registered priority profiles on
  continuous motivations, not one-word types; label them as our
  operationalisation.
- Report a persona × scene table, not a pooled score.
- Keep a "runner" persona (straight to the end) as a floor; include one persona
  whose draw is aesthetic or sensory; include a control voter.
- For each declared aesthetic, check that at least one persona can be pleased
  by it (earnable approval).
- Vary the panel between measurement cycles so the Author cannot overfit;
  validate against human traces when any exist.
