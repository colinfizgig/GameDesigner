---
title: Rename and split "agency" (option count, consequence, felt)
type: instrument-candidate
status: proposed
grounding: ["[[concepts/agency]]", "[[concepts/meaningful-choice]]", "[[concepts/false-choice]]", "[[sources/fendt-2012-illusion-of-agency]]", "[[sources/todd-2024-gavel]]", "[[sources/nielsen-2015-rapp]]", "[[sources/mawhorter-choice-poetics]]", "[[frameworks/pens-and-sdt-in-games]]"]
addresses: "E1 reports a structural option count under the name 'agency', which smuggles an experiential meaning into a number that cannot carry it"
instrument_page: "[[instruments/walker-metrics]]"
milestone: G1 remainder (rename now); G3 (felt measure)
created: 2026-10-08
updated: 2026-10-08
---

# Rename and split "agency"

## The gap

E1's "agency" is the share of choice points with more than one option, after
GAVEL; the G0 fixture scored 0.805 ([[studio/d0-baseline-findings]] §1). A game
can score 1.0 while every option converges silently. The word, though, is the
field's name for an *experience* (Murray's satisfying power to act and see
results), and the vault already counts at least five senses of it
([[concepts/agency]]). Once a fold's prediction says "agency rises", nobody
can tell which sense moved. The F6 stop rule does not list "agency", but any
report that does invites the reading that the Author made play feel more
agentic when it only added options.

## The proposal

Report three measures under three names, side by side, never merged:

| Name | What it is | Seat | Status |
|---|---|---|---|
| **option availability** | share of runtime choice points (after conditions) with more than one option | walker | rename of the built metric |
| **consequence** | per authored choice, the four-way class (silent, acknowledged, called back, branching) and the oracle-minus-random outcome gap | walker | [[outputs/instrument-candidates/ic005-acknowledgement-vs-branching-probe]], [[outputs/instrument-candidates/ic003-baseline-walker-skill-gap]] |
| **felt agency** | the counterfactual question (would the story have gone differently?) asked on its own, plus, for humans, need-satisfaction autonomy items | house debrief (unvalidated); E5 | G3 / E5 |

- Keep `agency` as a deprecated alias key in the walker's JSON output for one
  version, so old numbers stay readable, then drop it.
- **Disagreement is the finding.** A well-acknowledged linear piece should score
  high on felt agency and near zero on consequence, by design; a heavily
  branching piece with blind choices may score the reverse. Report the pair.

## Grounding

- [T] Agency is not influence: agency needs framing that lets the player
  predict; influence can exist without foresight
  ([[sources/mawhorter-choice-poetics|Mawhorter et al. 2014]], p. 6).
- [E] Acknowledgement kept most self-reported agency relative to real branching,
  but not the belief that the story would have differed (p ≈ .03)
  ([[sources/fendt-2012-illusion-of-agency|Fendt et al. 2012]], pp. 9–10): self-
  report and divergence measure different things.
- [T] GAVEL's agency is a legal-move count used as a cheap filter (under half
  fails) ([[sources/todd-2024-gavel|Todd et al. 2024]], p. 6): a precondition
  check, as its authors use it.
- [T] Informed-beats-random play detects only real divergence
  ([[sources/nielsen-2015-rapp|Nielsen et al. 2015]], p. 2).
- [T][S] SDT autonomy is endorsement, not option count; PENS autonomy items
  measure the felt sense ([[frameworks/pens-and-sdt-in-games]]).

## Cost

Rename: minutes, $0. Consequence measures: see ic003 and ic005 ($0 re-walk).
Felt measure: one debrief item in the house (G3) and one question per
significant choice in Colin's E5 notes.

## Noise risk

None for the rename itself. Breaking comparability with G0/G1 numbers is the
only cost, handled by the alias. The felt measure inherits the house's
unvalidated self-report ([[instruments/experience-constructs]]).

## What result would be informative

- Any fold or consultant prediction written against "agency" can now name
  which sense it predicts; a fold that raises option availability while
  consequence stays flat is visible as such.
- On d0 games: if option availability is high and consequence low, the bare
  model writes choices that look like forks and are not, which is the
  false-choice question asked properly.
