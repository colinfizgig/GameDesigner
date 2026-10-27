---
title: Acknowledgement-versus-branching probe (the per-authored-choice score)
type: instrument-candidate
status: proposed
grounding: ["[[sources/fendt-2012-illusion-of-agency]]", "[[concepts/false-choice]]", "[[concepts/meaningful-choice]]", "[[concepts/state-tracking]]", "[[sources/mawhorter-choice-poetics]]", "[[sources/choice-of-games-design-articles]]", "[[sources/ashwell-2015-standard-patterns]]", "[[sources/stang-2019-this-action-will-have-consequences]]"]
addresses: "G1 withheld choice quality because per-situation rates were incomparable (16 to 19,000 situations per game); open decision B2 asks how to define a choice that 'matters'; the existing false-choice detector collapses acknowledged and silent convergence"
instrument_page: "[[instruments/walker-metrics]]"
milestone: G1 remainder ($0 re-walk); G3 (counterfactual item)
created: 2026-10-08
updated: 2026-10-08
---

# Acknowledgement-versus-branching probe

## The gap

Choice quality is the one G1 number not reported. The detector flags options
reaching identical state *and* text within k steps; its per-situation rates
were weighted by memory-state count and could not be compared between games
([[studio/d0-baseline-findings]] §§2, 6). The planned fix is to score each
**authored** choice, and B2 asks what "matters" should mean
([[studio/open-decisions-and-next-steps]]). The literature's one controlled
test predicts that the obvious single definitions will disagree: a
well-acknowledged convergent choice has different text and no lasting state
delta, and players rate it close to a real branch on most items, but not on
the counterfactual.

## The proposal

**Classify, don't threshold.** For each authored choice (knot + choice index;
each counted once), from the walks already banked:

| Class | Test on the walk |
|---|---|
| **silent** | options lead to the same next text and the same state |
| **acknowledged** | the next text differs (within k passages), state converges, nothing later reads the difference |
| **called back** | some option writes state (a variable, or a visit count) that later text reads, while the structure merges |
| **branching** | options lead to different knot sets or different reachable endings |

Report **four counts per game** and their distribution across games, not one
rate. Alongside, report the three continuous definitions (state delta,
reachable-set delta, text difference within k) so B2 can be settled on data.

Two additions:

- **Callback latency**: for called-back choices, passages from the choice to the
  first text that reads it. Fendt's branching condition differed from its
  linear ones in having later callbacks; latency is the variable that study
  could not separate.
- **Counterfactual item** (G3 and E5): after a run, for the 3–5 most
  significant authored choices on that path, ask whether the story would have
  gone differently had the other option been taken. Compare the answer with
  the choice's class. This is the one self-report item that separated
  branching from acknowledgement.

The choice ledger (D5, state delta per choice) feeds the classifier once built.
The class definitions never reach the designer or pen.

## Grounding

- [E] Branching beat a minimal-feedback linear version on every story-level
  agency item; an acknowledging linear version matched branching on most items
  but not on the belief that the story would have differed (p ≈ .03), and
  marginally on control (p ≈ .08)
  ([[sources/fendt-2012-illusion-of-agency|Fendt et al. 2012]], pp. 9–10).
- [E] Acknowledgement alone beat silence on only one item (p. 10).
- [S] Only the branching version had later callbacks, so "branched" and
  "remembered" are confounded ([[concepts/state-tracking]]): hence called back
  as its own class, and callback latency.
- [P] Fake (no state stored) versus flavour (stored, no effect on success)
  choices ([[sources/choice-of-games-design-articles|Hill 2017a]]); false versus
  blind choices ([[sources/mawhorter-choice-poetics|Mawhorter et al. 2014]],
  pp. 4–5). The four classes map onto both vocabularies
  ([[concepts/false-choice]]).
- [P] Branch-and-bottleneck keeps choices alive only if state carries through
  the merge ([[sources/ashwell-2015-standard-patterns|Ashwell 2015]]).
- [T] Stang's target is consequence promised and not delivered
  ([[sources/stang-2019-this-action-will-have-consequences|Stang 2019]]): pair
  the class with the promise ledger's consequence-signal audit.

## Cost

$0: a re-walk of banked G1 games and a classifier over the trace. Text
difference needs a normalised comparison (strip whitespace and tags) and a
fixed k, written down before scoring (the spec's detector uses a k; reuse
its value if one is set in `walk.js`). The counterfactual item adds one debrief question to
the house and to Colin's E5 notes.

## Noise risk

- **Bounded walks**: on games that hit the state cap, some choices are never
  reached and some callbacks never observed; report the reached share and
  treat "silent" on a partially walked choice as a lower bound on its class.
- **k matters**: acknowledgement two passages later counts or not depending
  on k. Fix k before scoring and report sensitivity at k ± 1.
- **Text difference is not meaning**: a one-word variation counts as
  acknowledged. A later judge pass can grade *how* a choice is answered; the
  walker class only says *whether*.
- **Satisfaction by subtraction**: collapsing choices removes silent ones.
  Report choice count and size kept beside the four counts.

## What result would be informative

- **On d0:** the share of silent choices in a bare frontier game is the first
  number in the studio that touches meaningful choice directly. If most d0
  choices are acknowledged but few are called back, the bare model answers
  choices and forgets them, which is a precise target for a state-model fold.
- **For B2:** if the three continuous definitions rank games the same way, pick
  the cheapest; if they disagree (as Fendt predicts for acknowledged choices),
  keep the four-class report as the standard.
- **With the counterfactual item:** if house or Colin answers "it would have
  differed" as often for acknowledged as for branching choices, the illusion
  holds for that player kind; if analytical personas (sees every door) split
  them and others do not, that tests Mawhorter's untested prediction that the
  illusion breaks under exploratory play.
