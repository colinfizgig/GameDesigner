---
title: LLM and agent playtesters
type: concept
status: draft
domains: [playtesting, evaluation, llm-authorship]
feeds: [instruments]
evidence: empirical
tags: [simulated-players, house, walker, procedural-personas, difficulty-ranking, calibration, relative-instrument]
sources: ["[[sources/xiao-yang-2024-llm-difficulty-testers]]", "[[sources/holmgard-2019-procedural-personas]]", "[[sources/nielsen-2015-rapp]]", "[[sources/browne-2012-ludi-evolutionary-game-design]]", "[[sources/earle-2025-scriptdoctor]]", "[[sources/huang-2026-narra-gym]]", "[[sources/ambinder-2009-valve-playtesting]]", "[[sources/li-2026-meeplelm]]", "[[sources/kim-2025-correlated-errors-llms]]", "[[sources/lorenz-2011-social-influence-wisdom-of-crowds]]"]
created: 2026-10-08
updated: 2026-10-26
---

# LLM and agent playtesters

## Definition

Automated players that play a game, in place of or before human testers, to
estimate what a human playtest would reveal: whether it can be finished, how
hard each part is, where players stall or quit, how it feels. They form a
spectrum by how they choose moves:

| Kind | Chooses by | Example | Answers |
|---|---|---|---|
| exhaustive / search solver | enumeration or search | BFS (ScriptDoctor), MCTS (GAVEL), the studio's exhaustive walker | can it be finished; what is reachable |
| random or fixed-policy walker | chance or a rule ("first option") | studio random walker; RAPP's DoNothing | what naive play meets |
| skill-graded agents | algorithms of known strength | RAPP | does skill matter |
| procedural persona | a designer-written utility | Holmgård et al. | which content suits which priority |
| LLM player / persona | language-model reasoning over a text rendering | Xiao & Yang; the studio's house (E3) | difficulty, quit points, felt pacing |

This page is about their **validity as instruments**. How to simulate distinct
kinds of player is on [[concepts/persona-simulation]]; the human practice they
stand in for is on [[concepts/playtesting]].

## Origin

Simulation-based evaluation grew out of automated game design (LUDI, RAPP,
procedural personas: [[lit/browne-cameron]], [[lit/togelius-julian]]). LLM
players arrived 2023–2024 ([[sources/xiao-yang-2024-llm-difficulty-testers|Xiao & Yang 2024]]).
Holmgård et al. place agent testing as a new point on a spectrum that runs
from designer imagination through playtests and betas to live analytics
([[sources/holmgard-2019-procedural-personas|Holmgård et al. 2019]], p. 1).

## Claims

### What has been validated, and against what

- [E] LLM agents played Wordle and Slay the Spire worse than average humans, but
  their per-challenge difficulty correlated strongly with human data; in Slay
  the Spire Act 1, GPT-4 with chain of thought reached r = 0.87 against human
  win rates ([[sources/xiao-yang-2024-llm-difficulty-testers|Xiao & Yang 2024]], pp. 1, 10).
- [E] **Strength is not human-likeness.** An optimising Wordle solver played best
  but tracked human difficulty worst; a rule-based Slay the Spire AI of similar
  strength to GPT-4 reached only r = 0.74; random play 0.23 (same, pp. 5, 10).
- [E] Larger models and reasoning prompts raised agreement with human
  difficulty (same, p. 10).
- [E] Of 57 plausible self-play aesthetic measures, 17 correlated with human
  rankings of board games ([[sources/browne-2012-ludi-evolutionary-game-design|Browne 2012]], p. 6).
  Most measures one would think of did not track taste.
- [E] Agents of graded strength separate designed arcade games from random ones:
  the strong–weak gap is clear on designed games and small on random ones
  ([[sources/nielsen-2015-rapp|Nielsen et al. 2015]], pp. 8–11).
- [E] Utility-driven MCTS personas played in distinct styles, and which level
  was best or worst depended on the persona
  ([[sources/holmgard-2019-procedural-personas|Holmgård et al. 2019]], p. 9).
  Their behaviour was checked against designer intent, **not against human
  players** (p. 10).
- [E] Search solvers establish solvability cheaply where the action space is
  small ([[sources/earle-2025-scriptdoctor|Earle et al. 2025]], p. 2).

### How they fail

- [E] Fluent interactive narrators collapse for particular simulated users while
  scoring well on average; a high mean hides collapse cases
  ([[sources/huang-2026-narra-gym|Huang et al. 2026]], pp. 1, 9).
- [E] General models simulate a systems-minded player reasonably well but fail
  on experience-driven players ([[sources/li-2026-meeplelm|Li et al. 2026a]], p. 43).
- [P] How game state is rendered as text strongly affects results; giving an
  agent exploit strategies biases its difficulty estimates
  ([[sources/xiao-yang-2024-llm-difficulty-testers|Xiao & Yang 2024]], pp. 10–11).
- [P] The human method closest to a reporting agent is observation plus
  think-aloud, whose known weaknesses are artificial play and unreliable
  self-explanation ([[sources/ambinder-2009-valve-playtesting|Ambinder 2009]], s. 16–20).
- [E] Models that are wrong tend to be wrong the same way, most of all within one
  provider or architecture ([[sources/kim-2025-correlated-errors-llms|Kim et al. 2025]],
  Sec. 3.2). A panel of personas run on one model is therefore closer to one
  tester read several times than to several testers. The study measured
  knowledge questions; carrying it to play is [S].
- [E] People who see each other's answers converge and grow more confident
  without growing more accurate
  ([[sources/lorenz-2011-social-influence-wisdom-of-crowds|Lorenz et al. 2011]],
  Fig. 1–2). Personas that read one another's reports before giving their own
  would lose the little independence they have.
- [S] A persona run starts with no memory of the game, so it is "fresh" in the
  narrow sense of [[concepts/fresh-testers]]. But personas share priors and have
  no distance from the author's model family, so they can stand in for
  first-contact *behaviour* checks only with that caveat. Whether a stranger
  cares still needs a human cold session.

### How to use them

- [P] Use LLM testers for **relative** difficulty and the shape of a curve, not
  absolute win rates; calibrate with a small amount of human data
  ([[sources/xiao-yang-2024-llm-difficulty-testers|Xiao & Yang 2024]], p. 11).
- [T] The useful output of persona testing is a persona × content table, not one
  averaged score ([[sources/holmgard-2019-procedural-personas|Holmgård et al. 2019]], p. 9).

## Contradictions

> [!contradiction] Validated for difficulty in strategy games, assumed for felt experience in IF
> Every validation above is of **difficulty or skill** in mechanical games
> (Xiao & Yang; RAPP; LUDI), or of agreement with designer intent
> (Holmgård). No source we found validates LLM personas' **quit points** or
> **felt intensity** against human players of choice-based IF. MeepleLM's
> finding that general models fail exactly on experience-driven players
> (p. 43) points the wrong way for a house whose players are mostly reading
> for story and mood. The house in IF is an assumption awaiting calibration.

> [!contradiction] Behaviour versus report
> Telemetry-style traces (where an agent stopped, what it tried) are
> checkable; an agent's narrated feelings are not. Ambinder's rule for humans,
> that what people do outranks what they say (s. 16), applies with more force
> to agents whose self-report has no validated anchor.

> [!studio] The playtesters the studio has, and the one it plans
> ([[studio/studio-mode-architecture]], E1, E3; [[studio/d0-baseline-findings]])
> - **Built: bot walkers (E1).** An exhaustive explorer and a random walker,
>   with no LLM in them. On its first run the walker found a real bug in
>   hand-written ink: once-only choices at a hub run out and strand the player
>   (d0 §1). On d0 games it found a 95% strand and an 11% strand that no
>   compiler reported (d0 §2). Limits: 7 of 8 exhaustive walks hit the
>   150,000-state bound, so its counts are lower bounds.
> - **Planned: the house (E3).** Persona players that play turn by turn, keep
>   a behavioural log, and report a quit point (the strongest signal) and felt
>   intensity per beat, under a blind protocol. The spec cites Xiao & Yang for
>   the relative-instrument framing; the source page confirms the citation
>   holds **for difficulty in strategy games only**.
> - **Grounding for the blind protocol.** The house's rule of collecting each
>   report before any comparison now has controlled evidence (Lorenz et al.
>   2011) [E], beyond Ambinder's practitioner advice [P]. Personas' agreement on
>   felt intensity is the weakest kind of agreement: there is no correct answer
>   to check it against, and the personas share priors (Kim et al. 2025;
>   [[concepts/independence-of-judges]]).
> - **Workshop lessons for the house** ([[studio/lessons-from-the-witness-loop]]):
>   per-voter applause moved ±1 on identical text and ±3 in one version, so
>   **one showing is not a measurement, and neither are two** (§3); asked per
>   scene, personas fill every column until "an empty list is a true answer" is
>   allowed (§4); a verdict computed apart from the per-scene log contradicted
>   it, so quit point, intensity and verdict must come from one continuous
>   play log (§4); structure and experience can point opposite ways, so walker
>   numbers never stand alone (§2).

> [!question] What would count as calibration?
> E5 sessions (Colin plays each version cold). If the house's ranking of
> versions or beats tracks his, it earns its keep as a relative instrument. No
> human scoring exists yet.

## Related

[[concepts/persona-simulation]] · [[concepts/playtesting]] ·
[[concepts/player-types-and-personas]] · [[concepts/quit-points-and-drop-off]] ·
[[concepts/judge-reliability]] · [[concepts/independence-of-judges]] ·
[[concepts/fresh-testers]] · [[concepts/generate-and-test]] ·
[[concepts/player-experience-measurement]] · [[concepts/challenge-and-difficulty]] ·
[[concepts/pacing-and-intensity]] · [[frameworks/gavel-metrics]]

## Use

### Author side

Little directly; this is an instrument concept. The craft habit that makes
any playtest, simulated or human, informative: before play, write down what
you expect a player to do and feel at each beat (where it is hard, where it
rests, where the pressure peaks), so play has something definite to agree or
disagree with.

### Instrument side

- Use the house **relatively**: rank versions, beats and choices; never report a
  persona's experience as a forecast of real players' absolute behaviour.
- Render the game to personas as a player sees it (text and choices only). Give
  them a player's knowledge, typical strategies and reasoning prompts; never the
  designer's view, the brief, or exploit strategies.
- Weight behaviour (quit point, retries, what was skipped) above narrated
  feelings; compute quit point, felt intensity and verdict from one continuous
  log.
- Report per-persona minimum beside the mean, and a persona × beat table.
- Fix persona definitions, showings per version (2–3 minimum) and a noise floor
  in advance; never compare numbers across house versions.
- Calibrate against Colin's E5 sessions before trusting the house on felt
  experience; until then, trust it on reachability and stall points first.
- Pair every walker statistic with house behaviour; neither stands alone.
- Treat agreement among personas run on one model as one reading, not several;
  log the model behind each persona.
