---
title: State tracking
type: concept
status: draft
domains: [structure, choice, systems, llm-authorship]
feeds: [handbook, instruments]
evidence: mixed
tags: [state, variables, stats, visit-counts, read-counts, lists, qualities, callbacks, ledger]
sources: ["[[sources/ashwell-2015-standard-patterns]]", "[[sources/choice-of-games-design-articles]]", "[[sources/inkle-ingold-choice-and-ink]]", "[[sources/failbetter-kennedy-qbn-resource-narrative]]", "[[sources/fendt-2012-illusion-of-agency]]", "[[sources/ma-2026-ncp-bench]]", "[[sources/mda-framework]]", "[[sources/weissenberger-2004-postal-2-review]]"]
created: 2026-10-08
updated: 2026-10-17
---

# State tracking

## Definition

Recording what the player chose and experienced (flags, numeric stats, visit
counts, lists of who is present or what is known) so that later text can
respond to it. It is the general answer to combinatorial explosion: the
structure re-converges and the state remembers. In ink, every knot already
remembers how often it was visited, so a great deal of state comes free.

Kinds of state worth keeping apart (after Fabulich 2011b and Kennedy 2017):
**progress** (where the story is), **traits** (who the protagonist is),
**morality** (which values they have acted on), **relationships and
reputations** (how others see them), **resources** (what can be spent), and
**knowledge** (what they have learned).

## Claims

- [P] State tracking is what keeps choices significant in structures that
  re-merge ([[sources/ashwell-2015-standard-patterns|Ashwell 2015]], across
  patterns; Branch and Bottleneck).
- [P] Stats should embody the story's core conflicts; every chapter should
  both change and test them, because the game becomes about its stats
  ([[sources/choice-of-games-design-articles|Fabulich 2011a]]).
- [P] Mix stat kinds (personality, several moral virtues rather than one
  good/evil axis, relationships, resources) and use opposed pairs so no single
  strategy dominates ([[sources/choice-of-games-design-articles|Fabulich 2011b]]).
- [P] Visit counts make every knot a testable fact, so prior experience can
  gate or colour later text without an explicit flag; LISTs hold multi-valued
  state compactly ([[sources/inkle-ingold-choice-and-ink|inkle, Writing with ink]],
  Parts 1, 5).
- [P] Treating every variable as the same kind of "quality" hid differences
  designers and players kept needing to draw
  ([[sources/failbetter-kennedy-qbn-resource-narrative|Kennedy 2017]]).
- [E] In Fendt et al.'s experiment, only the branching version called back to
  earlier choices in later scenes; the linear versions answered immediately or
  not at all. The design therefore cannot separate "branched" from
  "remembered", and the branching advantage on the counterfactual item may be
  partly a remembering advantage
  ([[sources/fendt-2012-illusion-of-agency|Fendt et al. 2012]], pp. 3–4, 10;
  the confound is the source page's reading [S]).
- [E] LLM narrators that keep no explicit state contradict established facts
  in 40–68% of interactions under adversarial play
  ([[sources/ma-2026-ncp-bench|Ma et al. 2026]], p. 3).
- [T] The cause is implicit state: the world is re-inferred from the
  transcript every turn, and errors accumulate
  ([[sources/ma-2026-ncp-bench|Ma et al. 2026]], p. 9). Compiled ink avoids
  the runtime half of this problem; the authoring half (prose that assumes a
  state its path did not set) remains. See
  [[concepts/consistency-and-state-errors]].
- [P] Accumulating systems can snowball: Monopoly's positive feedback leaves
  trailing players without agency
  ([[sources/mda-framework|Hunicke et al. 2004]], p. 3). Stats in IF can do
  the same when early advantages decide every later test [S].
- [P] A recap written in advance cannot track the player. *Postal 2*'s
  morning newspaper summed up the day before, but told the same story
  whatever the critic had done: the record ran from the script, not from the
  player's deeds ([[sources/weissenberger-2004-postal-2-review|Weissenberger 2004]], n.p.).

> [!contradiction] Show the state, or hide it?
> Ingold dislikes explicit notifications of changed variables, because they
> expose the designer and break immersion (reported in
> [[sources/inkle-ingold-choice-and-ink|Gross 2021]]). Stat-driven Choice of
> Games titles show stats openly and use them to make choices intentional
> ([[sources/choice-of-games-design-articles|Slitt 2016]]). Visible and
> hidden state are both live options; they buy different things (legibility
> for planning vs immersion). Both camps want consequence shown *in the
> fiction*; they differ on whether the numbers are shown too.

> [!studio] State as a ledger, and state as a cost
> The studio's D5 state ledger tracks every variable written by one unit and
> read by a later one. Written-never-read is a choice that silently does not
> matter; read-never-written is unreachable content
> ([[studio/studio-mode-architecture]], Part D). The brief's state model
> (C2 item 6) names what writes and what reads each variable.
>
> State is also what makes games hard to walk. G0's five-knot fixture had
> more than 20,000 states before normalisation and 569 after capping visit
> counts at three; seven of eight G1 games hit the 150,000-state walk bound
> ([[studio/d0-baseline-findings]] §§1–2). Every variable multiplies the
> space the walker must cover. Walkability is a design constraint worth
> stating in the brief.

## Related

[[concepts/branching-structure]] · [[concepts/storylets-and-qbn]] ·
[[concepts/resource-narrative]] · [[concepts/gating-and-lock-and-key]] ·
[[concepts/meaningful-choice]] · [[concepts/false-choice]] ·
[[concepts/consistency-and-state-errors]] · [[concepts/planning-before-prose]] ·
[[concepts/feedback-loops]] · [[frameworks/ashwell-choice-patterns]]

## Use

### Author side

- Before writing, list the variables the piece needs, what each is for, which
  scenes write it and which read it. Keep the list current while writing.
- Keep kinds of state separate and named for their role: progress, trait,
  value, relationship, resource, knowledge.
- Use visit counts before inventing a flag.
- Make the story's central tensions into tracked values, ideally as opposed
  pairs, and let each act both move them and test them.
- Turn every fact later text depends on (who is dead, what is held, which
  door is open) into declared state, set where it happens.
- Call back to earlier choices in later scenes; remembering is part of what
  makes a choice feel real.
- Decide per project whether the player sees the numbers, and show the
  consequence in the fiction either way.
- Add a variable only when its payoff is planned; each one also makes the
  game harder to test.

### Instrument side

- Count writes and reads per variable; flag variables never read, tests
  before any write, and a single stat dominating most checks.
- Walk the graph and flag text reached under variable values that contradict
  it.
- Report the state-space size and whether the walk was exhaustive or
  bounded; treat bounded counts as lower limits.
- Count conditionals that test visit counts, as an index of how much the
  text remembers.
