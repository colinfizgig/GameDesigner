---
title: Player experience measurement
type: concept
status: draft
domains: [evaluation, playtesting, motivation]
feeds: [instruments]
evidence: empirical
tags: [px, self-report, behavioural-measures, telemetry, physiology, enjoyment, moderators, denominators]
sources: ["[[sources/caroux-pujol-2023-meta-analysis-design-choices]]", "[[sources/ambinder-2009-valve-playtesting]]", "[[sources/jennett-2008-immersion]]", "[[sources/ryan-rigby-przybylski-2006-motivational-pull]]", "[[sources/abeele-2020-player-experience-inventory]]", "[[sources/busselle-bilandzic-2009-narrative-engagement]]", "[[sources/mda-framework]]"]
created: 2026-10-08
updated: 2026-10-08
---

# Player experience measurement

## Definition

How enjoyment, immersion, presence, need satisfaction, narrative engagement and
related player-experience (PX) dimensions are assessed: questionnaires and
scales, behavioural measures, telemetry, and physiological signals. This page
covers the methods and their trade-offs; whether specific scales measure what
they name is on [[concepts/questionnaire-validity]].

## Origin

Games user research and HCI; summarised for enjoyment by the meta-analysis of
Caroux and Pujol (2023) and for practice by Valve's playtesting talk
([[lit/caroux-loic]], [[lit/ambinder-mike]]).

## Claims

### How the field actually measures

- [E] All 70 enjoyment experiments in a systematic review measured enjoyment by
  self-report; 42 (60%) used ad-hoc questionnaires; of the 28 using standardised
  scales, 19 used the IMI Interest/Enjoyment subscale
  ([[sources/caroux-pujol-2023-meta-analysis-design-choices|Caroux & Pujol 2023]], pp. 9–10).
- [E] Some studies used one-item scales; only 3 of 28 used a multidimensional
  enjoyment scale; none measured enjoyment physiologically (same, pp. 20–21).
- [M] Pooled over controlled experiments, only 1 of 13 single design factors
  (music) moved enjoyment significantly, with heterogeneity the norm (same,
  pp. 16–17).
- [S] Ad-hoc and single-item measures add noise that pulls pooled effects
  toward zero; part of that null may be measurement (our reading of the same
  source).

### Methods and their trade-offs

- [P] Observation and think-aloud show what and why but are biased and need
  interpretation; telemetry is objective but loses context, and averages hide
  extremes; surveys allow comparison but lose nuance; physiological measures
  track arousal and attention but are intrusive and costly
  ([[sources/ambinder-2009-valve-playtesting|Ambinder 2009]], s. 16–64).
- [E] Two behavioural proxies for immersion exist in humans: slower return to an
  unrelated task after play, and narrowing eye fixations during play
  ([[sources/jennett-2008-immersion|Jennett et al. 2008]], p. 32).
- [E] Need satisfaction predicted preference for future play, the outcome
  closest to a behaviour
  ([[sources/ryan-rigby-przybylski-2006-motivational-pull|Ryan et al. 2006]], pp. 351–361).
- [E] Functional consequences of design (ease of control, clarity of goals and
  rules, progress feedback) reach enjoyment partly through psychosocial ones
  (mastery, curiosity, autonomy, meaning, immersion)
  ([[sources/abeele-2020-player-experience-inventory|Abeele et al. 2020]], p. 10).
  The functional layer is the more observable.
- [E] Narrative engagement separates into understanding, attentional focus,
  emotional engagement and narrative presence (abstract only)
  ([[sources/busselle-bilandzic-2009-narrative-engagement|Busselle & Bilandzic 2009]]).
- [T] Experience varies across levels, modes and moments, so a single
  post-session measure may miss it
  ([[sources/caroux-pujol-2023-meta-analysis-design-choices|Caroux & Pujol 2023]], p. 19).
- [P] A designer's ranked aesthetic targets can be recorded before play and
  compared with reports against the same terms afterwards (MDA's vocabulary,
  [[sources/mda-framework|Hunicke et al. 2004]], pp. 2, 4).

## Contradictions

> [!contradiction] Self-report versus behaviour
> The literature's claims rest almost entirely on self-report (Caroux & Pujol),
> while practitioners trust behaviour over words (Ambinder, s. 16). For LLM
> personas the gap widens: the human behavioural proxies (Jennett) do not carry
> over, and persona self-report has no validated anchor at all.

> [!contradiction] Pooled versus per-player
> Pooled single-factor effects are small and heterogeneous; the authors expect
> player traits and moment-to-moment content to moderate them (Caroux & Pujol,
> pp. 19–20). A single averaged house score would repeat the field's mistake.

> [!studio] Measurement discipline the studio already practises ([[studio/d0-baseline-findings]], §2, §6)
> - **Denominators.** Situational choice rates were withheld because they were
>   weighted by memory-state counts that ranged from 16 to 19,000 per game:
>   "don't report a number whose denominator differs by three orders of
>   magnitude between games". The planned replacement scores each *authored*
>   choice.
> - **Behaviour first.** E3 makes the quit point the house's strongest signal,
>   with felt intensity per beat second ([[studio/studio-mode-architecture]], E3).
> - **Never across instrument versions.** House and judge numbers are not
>   comparable across instrument changes ([[studio/lessons-from-the-witness-loop]], §2).

## Related

[[concepts/questionnaire-validity]] · [[concepts/playtesting]] ·
[[concepts/llm-playtesters]] · [[concepts/quit-points-and-drop-off]] ·
[[concepts/enjoyment]] · [[concepts/immersion-and-presence]] ·
[[concepts/narrative-transportation]] · [[concepts/flow]] ·
[[frameworks/pens-and-sdt-in-games]] · [[frameworks/gameflow]]

## Use

### Author side

None; this is an instrument concept.

### Instrument side

- Measure several PX dimensions at once, with separate instruments; never infer
  one from another (presence from enjoyment, flow from time loss).
- Sample experience at several points in a playthrough, not only at the end.
- Prefer behaviour (quit point, would-continue, retries, skipped text) to
  scalar feelings; where feelings are asked, include a checkable item (a story
  summary compared with game state).
- Report per persona, with persona traits recorded as moderators; set noise
  floors expecting small effects.
- Record the designer's declared aesthetics before play and compare reports
  against the same terms.
- Check every rate's denominator is comparable across the games being compared.
