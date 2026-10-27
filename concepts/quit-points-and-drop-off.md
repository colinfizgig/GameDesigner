---
title: Quit points and drop-off
type: concept
status: draft
domains: [playtesting, evaluation, structure]
feeds: [handbook, instruments]
evidence: mixed
tags: [survival-analysis, hazard, telemetry, retention, strand, run-length]
sources: ["[[sources/bauckhage-2012-player-interest-lifetimes]]", "[[sources/ambinder-2009-valve-playtesting]]", "[[sources/desurvire-2004-hep-heuristics]]", "[[sources/browne-2012-ludi-evolutionary-game-design]]", "[[sources/ryan-rigby-przybylski-2006-motivational-pull]]"]
created: 2026-10-08
updated: 2026-10-08
---

# Quit points and drop-off

## Definition

Where and when players stop playing. **Drop-off** is the overall decay of the
playing population over time or content; a **quit point** is a specific place
where the chance of stopping jumps. A quit point can be voluntary (bored,
frustrated, confused, finished caring) or structural (the game strands the
player at a dead end or in a loop with no way on).

## Origin

Game analytics and survival analysis of telemetry ([[lit/drachen-anders]];
[[sources/bauckhage-2012-player-interest-lifetimes|Bauckhage et al. 2012]]), and
usability coding of negative play experiences
([[sources/desurvire-2004-hep-heuristics|Desurvire et al. 2004]]).

## Claims

- [E] Total playing time across five commercial games and more than 250,000
  players fits a Weibull distribution, and early play predicts when players
  stop (abstract only)
  ([[sources/bauckhage-2012-player-interest-lifetimes|Bauckhage et al. 2012]]).
- [P] Aggregate statistics hide extremes and invite illusory patterns
  ([[sources/ambinder-2009-valve-playtesting|Ambinder 2009]], s. 35).
- [E] HEP's user sessions coded negative experiences as boredom, frustration or
  wanting to quit, and rated severity by whether the player could continue
  ([[sources/desurvire-2004-hep-heuristics|Desurvire et al. 2004]], p. 1510).
- [E] Game length alone rejected over 95% of LUDI's evolved games (trivial,
  indecisive or unwinnable) with few false positives
  ([[sources/browne-2012-ludi-evolutionary-game-design|Browne 2012]], pp. 6–7):
  run-length distributions are a cheap structural flaw detector.
- [E] Need satisfaction predicts preference for future play, the closest
  questionnaire proxy for not quitting
  ([[sources/ryan-rigby-przybylski-2006-motivational-pull|Ryan et al. 2006]], pp. 351–361).
- [S] If drop-off follows a decaying-hazard curve, most of those who leave do so
  early, and a strong late section cannot rescue a weak opening (our reading of
  Bauckhage et al.'s abstract; the shape parameter was not read).

## Contradictions

> [!contradiction] When versus why
> Telemetry tells *when* players stop but not why (Bauckhage et al.; Ambinder);
> persona reports tell *why* but are unvalidated
> ([[concepts/llm-playtesters]]). No source here links the two on the same
> content.

> [!studio] Structural quit points in d0 ([[studio/d0-baseline-findings]], §2)
> The walker already finds the structural kind: one `lost-links` game strands
> 95% of random runs at a dead end six choices in; one `dead-letter` game
> strands 11% deep in a hub loop. Under naive play the pitch's promised ending
> (getting home) is rare (2–9%) and a "lost" or "left behind" ending dominates:
> a property to watch, since an earned ending *should* be rarer than a careless
> one, provided the brief declares what earns it. The house's quit point (E3)
> will add the voluntary kind ([[studio/studio-mode-architecture]], E3).

## Related

[[concepts/playtesting]] · [[concepts/llm-playtesters]] ·
[[concepts/pacing-and-intensity]] · [[concepts/player-experience-measurement]] ·
[[concepts/compile-vs-correctness]] · [[concepts/critical-path]] ·
[[concepts/annoyance-and-friction]]

## Use

### Author side

- Make the opening earn the next stretch: within the first few choices, give the
  player a reason to want to see what follows.
- End each scene with something unresolved enough to pull the player into the
  next.
- Place rest beats on purpose, so relief does not read as the story running out.
- Make every route lead somewhere: no passage should leave the player with
  nothing to do and nowhere to go.
- Decide what earns each ending, so a rare ending is rare because it is earned,
  not because it is hidden.

### Instrument side

- Treat house runs as survival data: plot the share still playing at each scene
  or choice and look for **hazard spikes** (chance of quitting here, given the
  player got here), not raw counts.
- Fix the number of runs and the noise floor in advance; small houses give noisy
  curves.
- Log early-session signals (hesitation, short replies, skipped text) as
  leading indicators.
- Walker run-length distributions: very short runs flag dead ends; unbounded
  runs flag loops.
- Code each quit by reason (stalled, confused, nothing to care about, nothing
  new) and by whether the player could have continued.
