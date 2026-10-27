---
title: The house (simulated player panel)
type: instrument
status: draft
domains: [playtesting, evaluation, llm-authorship, motivation]
operationalises: ["[[concepts/llm-playtesters]]", "[[concepts/persona-simulation]]", "[[concepts/player-types-and-personas]]", "[[concepts/quit-points-and-drop-off]]", "[[concepts/pacing-and-intensity]]", "[[concepts/playtesting]]", "[[frameworks/bartle-and-player-typologies]]"]
studio_status: partial
tags: [E3, house, procedural-personas, quit-point, felt-intensity, blind-protocol, showings, noise-floor, relative-instrument]
sources: ["[[sources/holmgard-2019-procedural-personas]]", "[[sources/xiao-yang-2024-llm-difficulty-testers]]", "[[sources/li-2026-meeplelm]]", "[[sources/li-2026-autobg]]", "[[sources/huang-2026-narra-gym]]", "[[sources/ma-2026-ncp-bench]]", "[[sources/ambinder-2009-valve-playtesting]]", "[[sources/yee-2005-motivations-mmorpgs]]", "[[sources/hamari-tuunanen-2014-player-types]]", "[[sources/desurvire-2004-hep-heuristics]]"]
compiled_from: ["[[concepts/llm-playtesters]]", "[[concepts/persona-simulation]]", "[[concepts/player-types-and-personas]]", "[[concepts/quit-points-and-drop-off]]", "[[concepts/questionnaire-validity]]", "[[concepts/playtesting]]", "[[frameworks/bartle-and-player-typologies]]", "[[studio/lessons-from-the-witness-loop]]", "[[studio/studio-mode-architecture]]"]
created: 2026-10-08
updated: 2026-10-08
---

# The house (E3)

> [!warning] Instrument side only
> Persona definitions, the report form and every item's wording live here and
> never reach the designer or pen. Findings reach the Author as observations
> ("three of five players stopped at the ferry"), never as persona or rubric
> language (CLAUDE.md §2). The witness loop's rule holds: a persona told what
> the game is about is not playing blind, and neither is an Author told who
> the personas are.

**What it observes.** How kinds of player *behave* in the compiled game: where
each stops, what each skips or retries, which choices each takes and why, and
(as an unvalidated report) how intense each beat felt. **How.** Local LLM
persona players drive the ink runtime turn by turn, seeing only rendered text
and offered choices, and keep one continuous play log. **What it is.** A
**relative instrument**: it ranks versions, beats and choices against each
other. It never forecasts how real players will behave in absolute terms.

**Status.** Specced (E3), not built; G3. Test-retest on one version is the G3
gate.

## 1. Persona design (after Holmgård's procedural personas)

Holmgård et al. turned design personas into agents whose moves follow a
designer-written utility; personas of different priorities found different
levels best and worst, and that difference is the signal [E]
([[sources/holmgard-2019-procedural-personas|Holmgård et al. 2019]], p. 9). Our
personas replace a utility function with a written disposition, which is
richer and less inspectable, so the inspectable part must be made explicit.

**Each persona is a written priority profile, fixed and versioned before any
showing:**

| Field | What it fixes |
|---|---|
| **Appetites** | weights over several motivations at once (mastery, completion, discovery of how things work, discovery of what the world holds, story and fantasy, a character to care about, sensory or aesthetic pleasure, breaking things). Continuous, several high at once: motivations co-occur rather than exclude ([[sources/yee-2005-motivations-mmorpgs|Yee 2005]], p. 5) and types are scales, not boxes ([[sources/hamari-tuunanen-2014-player-types|Hamari & Tuunanen 2014]], p. 38) |
| **How it chooses** | the rule it applies at a choice: curiosity first, the character first, the goal first, the first plausible option, the option most likely to break the story |
| **Patience** | how much text or how many turns without something it values it will tolerate before stopping |
| **Stopping reasons** | which of the coded reasons can end its session (below) |
| **What it may know** | a player's knowledge only: what a store blurb or title screen would say, fixed per game. Never the brief, the designer's view, the pitch's design or exploit strategies ([[sources/xiao-yang-2024-llm-difficulty-testers|Xiao & Yang 2024]], pp. 10–11) |

Labelled in reports as **our operationalisation**, not as player types found
in the world.

**Consistency check before data.** Before a persona's reactions are read, check
that its behaviour matches its written profile (does the completionist
revisit; does the runner run?). Holmgård checked this and only this: their
personas matched designer intent and were **never validated against human
players** (p. 10).

### The starting panel

From the spec's list, with the additions the literature asks for:

1. **Sees every door** (completion, discovery): exposes content only the
   thorough reach, and loops that trap them.
2. **Plays for one character** (a person to care about): the experience-driven
   reader.
3. **Plays to win** (goal first): the closest to the informed walker; a
   behavioural check on legibility.
4. **Tired skimmer** (low patience, first plausible option): doubles as the
   **runner floor**, which exposes content only completionists see
   (Holmgård's lesson).
5. **Against the author** (breaking things): the adversarial persona; a
   story-breaking player is an effective stress test of narrative commitments
   [E] ([[sources/ma-2026-ncp-bench|Ma et al. 2026]], pp. 1, 3).
6. **Aesthetic or sensory draw** (mood, image, unease): the typology
   literature has no dimension for this [M]
   ([[sources/hamari-tuunanen-2014-player-types|Hamari & Tuunanen 2014]], p. 47),
   and weird briefs depend on it.
7. **Control voter**: a persona whose approval is not expected. In the
   workshop one persona never clapped in about 20 showings and served this
   role ([[studio/lessons-from-the-witness-loop]] §2).

**Earnable approval.** For each aesthetic a brief declares, at least one
persona's appetites must be served by it. An all-mirth panel floored every
tragedy in the workshop; adding attested tragedy appetites separated the grave
plays. Keep a declared-aesthetic × persona table per project.

**Rotation.** Personas are fixed within a measurement cycle and varied between
cycles, so the Author cannot fit a fixed panel (a self-fulfilling typology and
a Goodhart risk: [[concepts/player-types-and-personas]]). Numbers are never
compared across house versions.

## 2. Protocol

- **Render as a player sees it**: text and choices, nothing else. How state is
  rendered as text strongly affects agent results (Xiao & Yang, pp. 10–11).
- **Observe first, debrief second.** The play log is filled turn by turn; the
  debrief comes after the session and may not revise the log.
- **One continuous log** is the source of quit point, felt intensity and
  verdict alike. A verdict computed apart from per-scene reactions
  contradicted them in the workshop (a persona laughed in 14 of 15 scenes,
  then reported no wit) ([[studio/lessons-from-the-witness-loop]] §4).
- **An empty answer is a true answer** on every item. Asked per scene,
  personas filled every column ("restless" at 98–100%) until that was allowed.
- **A suggestion is a symptom**, never the fix (spec E3; Ambinder's rule that
  what players do outranks what they say,
  [[sources/ambinder-2009-valve-playtesting|Ambinder 2009]], s. 16).
- **Log what each persona actually received.** Context budgets truncate; the
  workshop house saw 38% of one play.

### Per-turn log fields

The choice taken; a one-line reason; whether it **would continue** (yes or
no); whether it **skimmed** the passage; **felt intensity** on the same 0–5
scale the brief's intensity graph uses; and, at the turn it stops, the
**quit reason**.

**Quit reasons (coded).** Stalled (nowhere to go); confused (cannot tell what
the options mean or do); nothing to care about; nothing new; frustrated
(punished, blocked); finished (an ending). Each also coded for **whether the
player could have continued**: HEP's severity line between an annoyance and a
stop ([[sources/desurvire-2004-hep-heuristics|Desurvire et al. 2004]], p. 1510).

**Checkable item.** At the end (and at one midpoint), a short summary of the
story so far, compared with the run's actual state: the one self-report the
studio can check.

## 3. Reporting: behaviour only

- **Persona × beat table** (Holmgård's lesson), never one pooled score.
- **Per-persona minimum beside the mean.** Fluent narrators collapse for
  particular simulated users while scoring well on average [E]
  ([[sources/huang-2026-narra-gym|Huang et al. 2026]], pp. 1, 9).
- **Quit points as survival data**: share still playing by beat, and the
  hazard at each beat ([[outputs/instrument-candidates/ic004-quit-hazard-analysis]]).
- **Felt intensity** plotted against the declared intensity graph, flagged as
  unvalidated ([[instruments/ambiguity-and-promise-audits]], pacing ledger).
- **Quit reasons** by motivation family (progress stalled, nothing to relate
  to, curiosity unrewarded): [[frameworks/bartle-and-player-typologies]].
- Narrated feelings and free text come last and are coded, not averaged.

## 4. Showings and the noise floor

- **2–3 showings per version per persona, averaged.** One showing is not a
  measurement, and neither are two: a 2-versus-2 "regression" in the workshop
  was reversed by two more showings. Per-voter applause moved ±1 on identical
  text, and ±3 in one house version
  ([[studio/lessons-from-the-witness-loop]] §3).
- **Noise floor fixed in advance**: replay the unchanged version and record the
  spread of every reported number. A delta under the floor is a direction, not
  an effect.
- **Better instruments cut noise more than more runs do**: the v3 house fed its
  verdict a whole diary instead of five words.

## 5. Validity limits (why it is relative only)

| Evidence | What it shows | Consequence for the house |
|---|---|---|
| Xiao & Yang 2024 [E] | LLM agents played worse than humans, yet their per-challenge difficulty correlated with human data (r = 0.87, Slay the Spire Act 1, GPT-4 with reasoning); a rule-based AI of similar strength reached 0.74; random play 0.23 (pp. 1, 5, 10) | validated for **relative difficulty in strategy games**, not for quit points or felt intensity in IF; strength is not human-likeness |
| MeepleLM, Li et al. 2026a [E] | general models simulate a systems-minded player reasonably and **fail on experience-driven players** (p. 43); judges collapse to safe high scores on polarised games (p. 7) | an IF house is mostly experience-driven personas: the kind models simulate worst. Expect a compressed negative tail |
| AutoBG, Li et al. 2026b [E] | persona feedback went generic where mechanics were unusual (6 of 30 designers, p. 8) | the house is likely least reliable where the Author is most original: route novel structures to human sessions |
| NARRA-Gym [E] | averages hide persona-specific collapses (pp. 1, 9) | report minima |
| Holmgård et al. 2019 [E] | personas matched designer intent; no human validation (p. 10) | until calibrated, the house tests whether content serves *hypothesised* players |
| Witness loop | ±1 to ±3 swings; demand inflation; channels that never meet | showings, empty answers, one log |

**Trust order until calibrated against Colin's E5 sessions:** reachability and
stall points first (they are close to walker facts); quit points and skips
second; felt intensity and verdicts last. Calibration means the house's
*ranking* of versions or beats tracks his ([[outputs/instrument-candidates/ic007-judge-and-house-calibration-against-colin]]).

**Horror and the weird.** Personas have no arousal; reported fear is
unanchored. A persona's unease at an unanswered question is the intended
effect in a weird brief, not a defect, and must not be scored as one
([[concepts/held-open-ambiguity]], [[concepts/immersion-and-presence]]).

## 6. Cost

Local (`gemma4:26b` or successor), $0 in money, time-bound. Per version:
panel size × showings × game length in turns. The context window is a design
parameter (the Qwen 12K window decided the repair results:
[[studio/d0-baseline-findings]] §5): give each turn the persona sheet, a fixed
summary memory and the recent turns, and log what was cut.

## Concepts operationalised

[[concepts/llm-playtesters]] · [[concepts/persona-simulation]] ·
[[concepts/player-types-and-personas]] · [[concepts/quit-points-and-drop-off]] ·
[[concepts/pacing-and-intensity]] (felt intensity) · [[concepts/playtesting]] ·
[[frameworks/bartle-and-player-typologies]]
