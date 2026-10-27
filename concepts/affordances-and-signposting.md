---
title: Affordances and signposting
type: concept
status: draft
domains: [mechanics, aesthetics, structure]
feeds: [handbook, instruments]
evidence: mixed
tags: [affordances, perceived-affordances, signposting, readability, feedback, teach-test-twist, wordless-teaching, consistency, genre-memory]
sources: ["[[sources/cardona-rivera-young-2013-cognitivist-affordances]]", "[[sources/smith-2001-future-of-game-design]]", "[[sources/nutt-2012-hayashida-mario-level-design]]", "[[sources/level-design-book]]", "[[sources/nicholson-2016-ask-why]]", "[[sources/nicholson-2015-peeking-behind-the-locked-door]]", "[[sources/nutt-2011-blow-designing-the-witness]]", "[[sources/automaton-2024-kotake-platform-8-interview]]"]
created: 2026-10-08
updated: 2026-10-26
---

# Affordances and signposting

## Definition

An **affordance** is an action the game makes possible. **Signposting** is the
design of what the player perceives: making real possibilities visible, keeping
false ones from looking real, and pointing attention to what matters, ideally
without words. Teaching a mechanic through a sequence of play (teach, test,
twist) is signposting stretched over time. Distinct from
[[concepts/play-affordances]], which is about inviting open, exploratory play.

## Origin

Gibson's ecological psychology and Norman's design writing, recast for games by
Cardona-Rivera & Young
([[sources/cardona-rivera-young-2013-cognitivist-affordances|Cardona-Rivera &
Young 2013]]). Teaching through structure: Nintendo
([[sources/nutt-2012-hayashida-mario-level-design|Nutt 2012]]) and the Level
Design Book ([[sources/level-design-book|Level Design Book]], Pacing).

## Claims

**Real, perceived, signalled**
- [T] Designers should design first for what players perceive they can do
  ([[sources/cardona-rivera-young-2013-cognitivist-affordances|Cardona-Rivera &
  Young 2013]], p. 3).
- [T] Three things to manage: real affordances, perceived affordances, and the
  feedback that advertises the real ones (p. 4).
- [T] Perceived affordances come from the game so far and from genre memory
  (p. 4).
- [T] A real affordance without a signal is hidden; a signal without a real
  affordance is false (pp. 4–5).
- [T] Signals about what is possible target attention (lighting); signals about
  what is worth doing target problem solving (p. 4).
- [T] Players read signals as cooperative speech: a well-timed message implies
  relevance (pp. 6–7).

**Teaching without words**
- [P] Real-world-like, consistent behaviour teaches itself; players apply their
  everyday sense of how things work
  ([[sources/smith-2001-future-of-game-design|Smith 2001]], III, VI).
- [P] Hidden systems need readable signs of their state (Thief's light gem)
  (Smith 2001, III).
- [P] One idea per level in four beats: learn, harder use, twist, mastery
  ([[sources/nutt-2012-hayashida-mario-level-design|Nutt 2012]]).
- [P] Teach, test, twist: introduce safely, ask again with support, vary
  without prompting ([[sources/level-design-book|Level Design Book]],
  Pacing).
- [P] Show the lock before the key, and remind the player of the lock when the
  key appears ([[sources/level-design-book|Level Design Book]], Gates).
- [P] A sign in the world can be the fairness fix. Kotake added warnings in
  *Platform 8* where an anomaly would otherwise punish without notice, and
  others where players found no way to act; some players finished without
  reading any ([[sources/automaton-2024-kotake-platform-8-interview|AUTOMATON 2024]], "The anomalies that were shelved").

**Noise**
- [E] [P] Players treat every object as meaningful, so set dressing becomes
  false signposting
  ([[sources/nicholson-2015-peeking-behind-the-locked-door|Nicholson 2015]],
  p. 24); exposition that does not bear on a puzzle can read as a red herring
  ([[sources/nicholson-2016-ask-why|Nicholson 2016]], p. 13).
- [P] A planted object can be deliberately raised to importance; the change
  should be shown clearly (Nicholson 2016, p. 14).

> [!contradiction] Signal more, or trust the player?
> Cardona-Rivera & Young, after Norman, hold that designers owe enough feedback
> for players to perceive real affordances
> ([[sources/cardona-rivera-young-2013-cognitivist-affordances|Cardona-Rivera &
> Young 2013]], p. 4). Blow treats the player as intelligent and keeps the key
> in their understanding
> ([[sources/nutt-2011-blow-designing-the-witness|Nutt 2011]]), a stance
> associated with withholding explicit signals. The two meet if the signal is
> the structure itself (a sequence that teaches) rather than an overlay.

## Related

[[concepts/feedback-and-legibility]] · [[concepts/play-affordances]] ·
[[concepts/puzzle-design]] · [[concepts/gating-and-lock-and-key]] ·
[[concepts/multiple-solutions-and-systemic-design]] ·
[[concepts/mechanic-recontextualization]] · [[concepts/over-explanation]] ·
[[concepts/render-and-inspect]] · [[frameworks/level-design-book]] ·
[[lit/cardona-rivera-rogelio]]

## Use

### Author side

- Decide what the player should believe is possible at each point, then make
  the world show exactly that.
- Let objects behave the way the player's everyday sense expects; when the
  world breaks a habit, show the break plainly the first time.
- Give every hidden state a visible sign.
- Teach each new idea in a safe, isolated first use; test it with a little
  pressure; then turn it.
- Show the obstacle before the means, and recall the obstacle when the means
  appears.
- Keep set dressing visibly inert, or give it a reason to be touched.
- Separate signals that say "you can" from signals that say "you should".
- When an overlooked object becomes important, mark the moment.

### Instrument side

- Hidden-affordance audit: real actions with no signal, and the share of
  players who find each.
- False-affordance audit: signalled actions that do nothing, and attempts on
  them.
- First-use success: share of players who perform a new mechanic correctly in
  its teaching beat without help.
- Attempts on unsupported actions, by location (breakdowns).
- Player-camera look: render each signpost from where the player will stand
  when it matters, and check it can be seen and read from there
  ([[concepts/render-and-inspect]]) [S].
