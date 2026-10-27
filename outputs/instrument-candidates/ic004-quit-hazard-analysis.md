---
title: Quit-hazard analysis (survival curves for walker and house runs)
type: instrument-candidate
status: proposed
grounding: ["[[concepts/quit-points-and-drop-off]]", "[[sources/bauckhage-2012-player-interest-lifetimes]]", "[[sources/browne-2012-ludi-evolutionary-game-design]]", "[[sources/desurvire-2004-hep-heuristics]]", "[[sources/ambinder-2009-valve-playtesting]]", "[[sources/ryan-rigby-przybylski-2006-motivational-pull]]", "[[concepts/pacing-and-intensity]]", "[[concepts/llm-playtesters]]"]
addresses: "The spec names the house's quit point as its strongest signal but defines no way to aggregate quit points across personas and showings; raw counts mix 'many reached here' with 'many stopped here', and the F6 stop rule's 'house quit depth' is a single number that hides where players stop"
instrument_page: "[[instruments/the-house]]"
milestone: G1 remainder (walker side, $0); G3 (house side)
created: 2026-10-08
updated: 2026-10-08
---

# Quit-hazard analysis

## The gap

Spec E3 calls the quit point the house's strongest signal, and F6 lists
"house quit depth" in the stop rule. Neither says how quits are aggregated.
Mean quit depth is a poor summary: it mixes structural strands with voluntary
stops, hides *where* players stop, and is pulled by the few who finish. Raw
counts per beat confuse a beat many players reach with a beat many players
leave. The walker already finds structural quit points (a 95% strand six
choices in; an 11% strand in a hub loop: [[studio/d0-baseline-findings]] §2)
but reports them as one-off rates.

## The proposal

Treat every run (walker or house) as survival data over **beats** (knots or
unit boundaries on the run's path) or, where paths differ too much, over
**choice depth**.

- **Survival curve** S(b): the share of runs still playing after beat b.
- **Discrete hazard** h(b): runs that stop at b ÷ runs that reached b. A
  **hazard spike** (a beat whose hazard stands clearly above its neighbours) is
  a located quit point.
- **Competing risks.** Reaching an ending is not quitting. Report the hazard of
  *ending*, of *structural stranding* (dead end, exhaustion, loop: walker
  terminal types), and of *voluntary quitting* (house, by coded reason)
  separately.
- **Reason × beat table** for the house: stalled, confused, nothing to care
  about, nothing new, frustrated; plus whether the player could have
  continued (HEP's severity line).
- **Per persona**, then pooled; report the per-persona curve with the most
  early hazard beside the pooled one.
- **Leading indicators** logged before the quit: skimmed passages, shortened
  reasons, first-plausible-option choices by a persona that normally reads.
- **Replace "mean quit depth" in F6** with two pre-registered quantities: the
  pooled survival at a fixed beat (the median beat of the previous version)
  and the largest single-beat hazard. A fold should raise the first without
  creating a new spike.

## Grounding

- [E] Playing time across five commercial games and more than 250,000 players
  fits a Weibull distribution, and early play predicts when players stop
  (abstract only) ([[sources/bauckhage-2012-player-interest-lifetimes|Bauckhage et al. 2012]]).
  Survival analysis is the field's way to read drop-off.
- [S] If drop-off follows a decaying hazard, most leavers leave early and a weak
  opening cannot be rescued late (our reading; shape parameter not read).
- [E] Length alone rejected over 95% of LUDI's evolved games with few false
  positives ([[sources/browne-2012-ludi-evolutionary-game-design|Browne 2012]],
  pp. 6–7): run-length distributions are a cheap flaw detector.
- [E] HEP coded negative experiences as boredom, frustration or wanting to quit,
  and rated severity by whether the player could continue
  ([[sources/desurvire-2004-hep-heuristics|Desurvire et al. 2004]], p. 1510).
- [P] Aggregate statistics hide extremes and invite illusory patterns
  ([[sources/ambinder-2009-valve-playtesting|Ambinder 2009]], s. 35): hence
  per-persona curves.
- [E] Need satisfaction predicted preference for future play, the questionnaire
  proxy for not quitting ([[sources/ryan-rigby-przybylski-2006-motivational-pull|Ryan et al. 2006]]).
- Studio: per-voter applause moved ±1 on identical text; one showing is not a
  measurement ([[studio/lessons-from-the-witness-loop]] §3).

## Cost

Walker side: a few lines over existing random-walker logs, $0, runnable on the
G1 games now. House side: no extra runs; it is an analysis of the logs E3
already produces. The report adds one table and one plot per version.

## Noise risk

**High on the house side.** A panel of 5–7 personas × 2–3 showings gives 10–21
runs per version: a single beat's hazard rests on a handful of runs.
Mitigations: pool beats into acts for the headline; report intervals; fix the
number of runs and replay the unchanged version for a noise floor *before*
comparing versions; never compare across house versions. Beats are not
aligned across branching paths: use the unit or knot as the beat where paths
share units, and choice depth where they do not. Persona quits are an
unvalidated proxy for human quits ([[concepts/llm-playtesters]]).

## What result would be informative

- **Walker side, now:** a strand-hazard spike at one knot in a d0 game is a
  located structural defect, already actionable as a repair note ("dead end at
  X"). Expect the 95% and 11% strands to show as sharp spikes; anything new is
  a discovery.
- **House side:** a voluntary-quit spike that coincides with a pacing-ledger
  drift (declared high, felt flat) or a "nothing new" reason cluster locates a
  pacing failure. A spike on one persona only is a panel finding (that player
  is not served), not a game defect.
- **Calibration:** if Colin's own E5 stopping point falls at or near a house
  spike, the house earns trust on quit points first.
