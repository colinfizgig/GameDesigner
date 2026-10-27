---
title: Game heuristics (HEP, PLAY)
type: framework
status: draft
domains: [evaluation, playtesting]
feeds: [handbook, instruments]
evidence: mixed
tags: [heuristic-evaluation, hep, play-heuristics, expert-review, playability, usability]
sources: ["[[sources/desurvire-2004-hep-heuristics]]", "[[sources/sweetser-wyeth-2005-gameflow]]"]
created: 2026-10-08
updated: 2026-10-08
---

# Game heuristics (HEP, PLAY)

**What it is.** Checklists of design principles that an expert applies to a
prototype to find playability problems without players, adapted from
Nielsen-style usability heuristics. **HEP** (Heuristic Evaluation for
Playability; Desurvire, Caplan & Toth, 2004) has 43 heuristics in four
categories ([[sources/desurvire-2004-hep-heuristics|Desurvire et al. 2004]],
p. 1511; [[lit/desurvire-heather]]). **PLAY** (Desurvire & Wiberg, 2009) is
its refinement. GameFlow is itself a heuristic set organised by flow
([[frameworks/gameflow]]).

## Parts

HEP's four categories (Desurvire et al., p. 1511, Table 1):

1. **Game play** (16 heuristics).
2. **Game story** (8), for example that the story is discovered through play
   and the world seems to go on without the player.
3. **Mechanics** (7).
4. **Usability** (12).

PLAY was derived by having 54 gamers rate high- and low-ranked games against
116 candidate heuristics (search abstract only; full text not opened, so not
graded). Pinelle et al. (2008) built ten usability heuristics from reviews of
108 games (abstract only).

## What it is for

Early, cheap checks on a prototype before player testing, especially for
interface and story clarity.

## Claims and evidence

- [T] Productivity software aims at easy to learn and master; games aim at easy
  to learn, hard to master, and add story and play, so heuristics must extend
  to them ([[sources/desurvire-2004-hep-heuristics|Desurvire et al. 2004]], p. 1509).
- [E] On an early mock-up, HEP found more issues than four think-aloud sessions;
  users found more specific interface issues and some visible only in play;
  the overlap was large (p. 1510).
- [E] Story and usability heuristics were most productive on the mock-up; play
  and mechanics heuristics needed a more built game (p. 1510).
- [P] Heuristics suit early, general checks; user studies remain the benchmark
  (pp. 1509, 1512).
- [T] GameFlow organises heuristics around flow's elements
  ([[sources/sweetser-wyeth-2005-gameflow|Sweetser & Wyeth 2005]], p. 1).

## Critiques

> [!contradiction] Face validity only
> Heuristic sets are validated mainly by face validity and small comparisons:
> one prototype, one evaluator and four players for HEP; two games and one
> reviewer for GameFlow. They overlap heavily with one another, and none of the
> sources read has a predictive-validity study.

> [!studio] Studio use
> A heuristic judge pass suits the structural side of early drafts (goal
> clarity, first action, feedback, restart, consistency), which is the D-gate
> and E4 per-choice territory ([[studio/studio-mode-architecture]], D, E4). The
> HEP-versus-users comparison is the model for relating a judge to the house:
> they should overlap, and each should find something the other misses.

## Concepts

[[concepts/playtesting]] · [[concepts/feedback-and-legibility]] ·
[[concepts/environmental-storytelling]] · [[concepts/judge-reliability]] ·
[[frameworks/gameflow]]

## Use

### Author side

- Make the first action obvious and reward it at once.
- Teach a skill just before it is needed, through play.
- Let the story be found by playing, not only by being told.
- Let the world remember the player: changes they cause stay visible when they
  return.
- Do not punish the same failure over and over; vary pace and activity.

### Instrument side

- Heuristic judge pass on early drafts, limited to structure and clarity.
- Measure its overlap with house findings: some overlap expected; complete
  overlap means one is redundant; none means one is noise.
- Code severity by consequence (could the player continue?), which maps onto
  quit-point reports.
