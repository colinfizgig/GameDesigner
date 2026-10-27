---
title: Hint systems
type: concept
status: draft
domains: [structure, playtesting, motivation, evaluation]
feeds: [handbook, instruments]
evidence: mixed
tags: [hints, gamemaster, graduated-hints, difficulty-modes, stuck-detection, escape-rooms, frustration]
sources: ["[[sources/nicholson-2015-peeking-behind-the-locked-door]]", "[[sources/nicholson-2016-ask-why]]", "[[sources/santamaria-lopez-pernas-2024-hint-strategies]]", "[[sources/wiemker-elumir-clare-2015-escape-room-games]]", "[[sources/veldkamp-2020-escape-education]]", "[[sources/elumir-2018-2019-escape-room-puzzle-design]]"]
created: 2026-10-08
updated: 2026-10-26
---

# Hint systems

## Definition

The means by which a puzzle game helps a stuck player: who decides when help
comes (the player, a watcher, the system), what form it takes (a nudge, a
pointer, a solution), what it costs, and how it is delivered in the world. In
escape rooms a human gamemaster does this; a solo digital game must design it.

## Origin

Escape-room practice as surveyed by Nicholson
([[sources/nicholson-2015-peeking-behind-the-locked-door|Nicholson 2015]],
pp. 22, 25–26), and log studies of educational escape rooms
([[sources/santamaria-lopez-pernas-2024-hint-strategies|Santamaría Urbieta &
López-Pernas 2024]]).

## Claims

**Policies in the field**
- [E] 82% of escape-room facilities help teams when stuck; policies split
  between player-requested hints (42%), a fixed allowance of usually 2–3
  (23%), gamemaster-initiated help only (23%) and none (3%); some charge time
  or leaderboard eligibility per hint
  ([[sources/nicholson-2015-peeking-behind-the-locked-door|Nicholson 2015]],
  p. 22).
- [E] Outliers include automatic timed hints, check-ins every ten minutes, a
  30-minute wait before hints, and hints traded for found items
  (Nicholson 2015, p. 22).
- [P] A practitioner catalogue of policies adds hints **earned** by solving
  and hints **bought**, beside fixed, unlimited, penalised, gamemaster-guided
  and none; hint policy is named as the main lever on a room's difficulty
  ([[sources/wiemker-elumir-clare-2015-escape-room-games|Wiemker et al. 2015]],
  § "Hints").

**Timing and asking**
- [P] A poorly timed hint robs a player on the cusp of a breakthrough; the
  helper must judge when to leave players alone (Nicholson 2015, p. 22).
- [P] Many players who may ask do not, and leave frustrated (Nicholson 2015,
  p. 22).
- [E] In logged educational rooms, hint use was low (about 0.02–0.40 per
  puzzle) ([[sources/santamaria-lopez-pernas-2024-hint-strategies|Santamaría
  Urbieta & López-Pernas 2024]], Results).
- [E] Hint requests went with more failed attempts, and a hint was often
  followed by another wrong answer (Santamaría Urbieta & López-Pernas 2024,
  Results).
- [E] In educational rooms, students reported frustration and lost ownership
  when staff guided them too early, and frustration again when no guidance
  came when needed; staff in the room did not visibly reduce immersion
  ([[sources/veldkamp-2020-escape-education|Veldkamp et al. 2020]], thesis
  p. 47).

**Design**
- [P] Graduated hints from subtle to explicit, tied to the theme, released by
  progress rather than by clock, adaptive, prompting reflection, easy to reach
  (Santamaría Urbieta & López-Pernas 2024, Discussion; untested
  recommendations).
- [P] Hint policy can define difficulty modes (casual, standard, hardcore),
  and players should be able to switch to an easier mode mid-game
  (Nicholson 2015, pp. 25–26).
- [P] The hint channel should fit the world: a radio to the gamemaster breaks a
  medieval dungeon ([[sources/nicholson-2016-ask-why|Nicholson 2016]],
  p. 10).
- [P] A-ha shortcuts and slower procedural routes reduce the need for hints at
  insight points (Nicholson 2016, p. 13). See [[concepts/aha-and-insight]].
- [P] Clear feedback on right and wrong actions reduces the need for hints
  ([[sources/elumir-2018-2019-escape-room-puzzle-design|Elumir 2018]],
  r. 9–10). See [[concepts/feedback-and-legibility]].
- [P] A hint is out-of-game help and never required; a clue is in-game
  information the player needs to pass. Keeping the two apart keeps every
  puzzle solvable without help (Elumir 2019, terms).

> [!contradiction] Wait or step in?
> The same survey page warns both that early hints steal breakthroughs and that
> players who could ask often suffer instead
> ([[sources/nicholson-2015-peeking-behind-the-locked-door|Nicholson 2015]],
> p. 22). The log study adds that by the time players ask they are often
> already flailing, and the hint does not always rescue them
> ([[sources/santamaria-lopez-pernas-2024-hint-strategies|Santamaría Urbieta
> & López-Pernas 2024]]). A second, independent body of studies reports both
> failures from the players' side: help too early cost ownership, help that
> never came cost patience
> ([[sources/veldkamp-2020-escape-education|Veldkamp et al. 2020]], thesis
> p. 47). The tension is real: help must be early enough to prevent quitting
> and late enough to leave the solve to the player.

> [!question] Help as a player choice or a system judgement?
> Escape rooms mostly rely on a watching human. A game can read signals (time
> idle near one problem, repeated failed attempts, wandering away) but none of
> the vault's sources tests which signals predict a player who wants help.

## Related

[[concepts/aha-and-insight]] · [[concepts/escape-room-design]] ·
[[concepts/puzzle-design]] · [[concepts/challenge-and-difficulty]] ·
[[concepts/quit-points-and-drop-off]] · [[concepts/autonomy-support]] ·
[[concepts/annoyance-and-friction]]

## Use

### Author side

- Build a ladder of help for every puzzle: where to look, what to notice, what
  to do, in that order.
- Deliver help through something the world would plausibly hold: a note, a
  voice, a sign, an object that changes.
- Let the player choose how much help they want, and let them change their mind
  during play.
- Offer the first rung when the player shows signs of being stuck; keep quiet
  when they are visibly closing in.
- Make each rung move the player's thinking forward rather than hand over the
  answer.
- Prefer designing a second route through a hard puzzle to relying on hints at
  all.

### Instrument side

- Stall detection: time idle near one problem, repeated failed attempts, and
  departure from the area; record which precede quits.
- Hint outcome per rung: solved soon after, failed again, or asked again.
- Players who stall long and never ask, as a share of all stalls.
- Solve rate with and without help, per puzzle.
- When help came relative to the player's last real progress; help given
  during progress and help absent through a long stall are both failure
  signals (after Veldkamp et al. 2020).
