---
title: Dimension-separation check for rubrics and house report forms
type: instrument-candidate
status: proposed
grounding: ["[[concepts/questionnaire-validity]]", "[[sources/law-2018-geq-systematic-review]]", "[[sources/johnson-2018-pens-geq-validation]]", "[[sources/jennett-2008-immersion]]", "[[sources/lu-2026-narrative-and-sdt]]", "[[sources/abeele-2020-player-experience-inventory]]", "[[concepts/judge-reliability]]"]
addresses: "E4's rubrics and E3's report form are new multi-dimension questionnaires; the field's most-used experience questionnaire failed to separate its own dimensions, and nothing in the spec checks whether the studio's do"
instrument_page: "[[instruments/experience-constructs]]"
milestone: G3, after the first two versions are scored
created: 2026-10-08
updated: 2026-10-08
---

# Dimension-separation check

## The gap

The per-choice rubric has five or more headings, the whole-game rubric about
seven, and the house logs several per-beat items. Each heading is reported as
if it measured a separate thing. In player-experience research the most-used
questionnaire was adopted for a decade before anyone checked, and its
dimensions did not separate. Nothing in the spec checks whether the studio's
own headings move independently, or whether "felt intensity" and "would
continue" are one signal reported twice.

## The proposal

After the first two scored versions (enough items to correlate):

- **Correlate heading scores across all scored items** (choices, units, games,
  persona-beats), per judge and per house version.
- **Merge any two headings that correlate very highly** (fix the cut, for
  example ρ ≥ 0.8, before looking) into one, renamed; the rubric is versioned
  and earlier numbers are not compared with later ones.
- **Check the headings against length**: a heading that correlates strongly with
  word count is measuring length ([[concepts/judge-reliability]]).
- **Check items meant to agree do agree**: per-scene reactions against the
  final verdict from the same log (the workshop's 14-of-15 laughter with a
  verdict of no wit).
- **Report a heading's spread**: a heading on which nearly every item gets the
  same verdict (the demand-inflation pattern) carries no information and is
  dropped or reworded with "none" made an explicit answer.

## Grounding

- [E] The GEQ's seven-factor structure was not recovered in N = 633: tension
  and negative affect merged, challenge was weak, flow shrank to time loss
  ([[sources/law-2018-geq-systematic-review|Law et al. 2018]], pp. 6–10);
  an independent N = 571 found five factors after removing eight items
  ([[sources/johnson-2018-pens-geq-validation|Johnson et al. 2018]], pp. 18–19).
- [E] Jennett's immersion questionnaire has five factors under a strong general
  factor: sub-scores mostly measure one thing
  ([[sources/jennett-2008-immersion|Jennett et al. 2008]], pp. 26–27).
- [E] In narrative games, transportation, narrative engagement and enjoyment
  barely separate in self-report ([[sources/lu-2026-narrative-and-sdt|Lu & Moller 2026]],
  p. 503).
- [E] Even a well-built scale (PXI) was validated only against other self-report
  ([[sources/abeele-2020-player-experience-inventory|Abeele et al. 2020]], p. 11).
- Studio: demand inflation (restless at 98–100%) and channels that never met
  ([[studio/lessons-from-the-witness-loop]] §4).

## Cost

$0: a correlation table over scores the judges and house already produce. An
hour to write, minutes to run per version.

## Noise risk

Few items early on make correlations unstable; wait for two versions' worth
and report intervals. Correlation across games conflates "these headings are
one construct" with "good games are good on everything" (a halo); check
within-game correlations across units too.

## What result would be informative

- **Headings that merge** shrink the rubric and remove double-counting in the
  stop rule (two correlated headings both "improving" is one effect).
- **A heading tied to length** is retired or length-controlled.
- **Felt intensity and would-continue moving together** would mean the house's
  pacing report adds nothing beyond its quit data; moving apart would mean it
  might.
