---
title: The house (simulated player panel)
type: instrument
status: draft
domains: [playtesting, evaluation, llm-authorship, motivation]
operationalises: ["[[concepts/llm-playtesters]]", "[[concepts/persona-simulation]]", "[[concepts/player-types-and-personas]]", "[[concepts/quit-points-and-drop-off]]", "[[concepts/pacing-and-intensity]]", "[[concepts/playtesting]]", "[[frameworks/bartle-and-player-typologies]]", "[[concepts/independence-of-judges]]", "[[concepts/fresh-testers]]"]
studio_status: partial
tags: [E3, house, procedural-personas, quit-point, felt-intensity, blind-protocol, showings, noise-floor, relative-instrument, correlated-errors, independent-reports]
sources: ["[[sources/holmgard-2019-procedural-personas]]", "[[sources/xiao-yang-2024-llm-difficulty-testers]]", "[[sources/li-2026-meeplelm]]", "[[sources/li-2026-autobg]]", "[[sources/huang-2026-narra-gym]]", "[[sources/ma-2026-ncp-bench]]", "[[sources/ambinder-2009-valve-playtesting]]", "[[sources/yee-2005-motivations-mmorpgs]]", "[[sources/hamari-tuunanen-2014-player-types]]", "[[sources/desurvire-2004-hep-heuristics]]", "[[sources/kim-2025-correlated-errors-llms]]", "[[sources/lorenz-2011-social-influence-wisdom-of-crowds]]", "[[sources/kahneman-sibony-sunstein-2021-noise]]"]
compiled_from: ["[[concepts/llm-playtesters]]", "[[concepts/persona-simulation]]", "[[concepts/player-types-and-personas]]", "[[concepts/quit-points-and-drop-off]]", "[[concepts/questionnaire-validity]]", "[[concepts/playtesting]]", "[[frameworks/bartle-and-player-typologies]]", "[[studio/lessons-from-the-witness-loop]]", "[[studio/studio-mode-architecture]]", "[[concepts/independence-of-judges]]", "[[concepts/fresh-testers]]", "[[outputs/instrument-candidates/ic010-nugget-test-out-of-bounds]]"]
created: 2026-10-08
updated: 2026-10-29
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
(as an unvalidated report) how intense each beat felt. **How.** LLM persona
players drive the ink runtime turn by turn, seeing only rendered text
and offered choices, and keep one continuous play log. **What it is.** A
**relative instrument**: it ranks versions, beats and choices against each
other. It never forecasts how real players will behave in absolute terms.

**Status.** Specced (E3), not built; G3. Test-retest on one version is the G3
gate. The nearest run so far, six fresh agent players on a text toy
([[outputs/instrument-candidates/ic010-nugget-test-out-of-bounds]]), lends its lessons below.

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
| **What it may know** | a player's knowledge only, fixed **per persona** and per game and delivered in that persona's own packet (§2). Drawn from what a player could meet before play: the title, the title screen, the store blurb, storefront tags, a content note. No two personas' packets hold the same knowledge. Never the brief, the designer's view, the pitch's design or exploit strategies ([[sources/xiao-yang-2024-llm-difficulty-testers|Xiao & Yang 2024]], pp. 10–11) |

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

> [!note] Ruled by Colin, 2026-10-28: separate packets
> The open question was whether seven personas sharing one player's knowledge
> and one model count as seven readers. Ruling: each persona opens only its
> own packet, and the packets differ in what they hold (the table above; §2),
> so the personas differ in what they know as well as in what they want. In
> force from the next house version, before its first run. This removes the
> shared information base, not the shared model: one model's personas still
> share its errors ([[concepts/persona-simulation]];
> [[sources/kim-2025-correlated-errors-llms|Kim et al. 2025]], Sec. 3.2), so
> each persona's model is still logged (Rotation, below) and agreement still
> counts for less than its head count. Varying models is not part of this
> ruling.

**Earnable approval.** For each aesthetic a brief declares, at least one
persona's appetites must be served by it. An all-mirth panel floored every
tragedy in the workshop; adding attested tragedy appetites separated the grave
plays. Keep a declared-aesthetic × persona table per project.

**Rotation.** Personas are fixed within a measurement cycle and varied between
cycles, so the Author cannot fit a fixed panel (a self-fulfilling typology and
a Goodhart risk: [[concepts/player-types-and-personas]]). Numbers are never
compared across house versions. **Log each persona's model on every showing**
and in every table: one model's personas are nearer one reader asked several
times than several readers (Kim et al.: knowledge questions; for play, [S]).
Separate seats with authorship stripped do recover some independence within
one family (one game, agent seats, [P]); that eases this discount, not lifts it.

## 2. Protocol

- **One design question per run**, written before it, beside the Author's
  stated intention per beat or choice ([[concepts/playtesting]]). A run asks
  whether players get through or whether they want to go on, not both; a
  stall says nothing about appeal.
- **Render as a player sees it**: text and choices, nothing else. How state is
  rendered as text strongly affects agent results (Xiao & Yang, pp. 10–11).
  Each persona plays from a clean folder holding only what a player receives,
  never source it could read the answer from (a fix the nugget test needed).
- **The build matches its document.** Each build shown lists every
  departure from the design document under test, logged with the showing.
  A departure the designer did not make is a confound, not a fix: the
  behaviour it touches is reported as unread for that run, never as a
  finding ([[concepts/playtesting]]; one game's gate, [P]).
- **Separate packets** (ruled 2026-10-28). Each persona's folder holds its own
  packet, its persona sheet and its own pre-play knowledge (§1, "What it may
  know"), and nothing else. A persona opens only its own packet and never
  sees another persona's packet, log or report. Packets are fixed and
  versioned with the personas before any showing; each packet's contents are
  logged with every showing, beside the model.
- **Observe first, debrief second.** The play log is filled turn by turn; the
  debrief comes after the session and may not revise the log.
- **One continuous log** is the source of quit point, felt intensity and
  verdict alike. A verdict computed apart from per-scene reactions
  contradicted them in the workshop (a persona laughed in 14 of 15 scenes,
  then reported no wit) ([[studio/lessons-from-the-witness-loop]] §4).
- **Each report filed alone**, before any pooling; no persona sees another's.
  Seeing others' answers narrowed spread and raised confidence, not accuracy [E]
  ([[sources/lorenz-2011-social-influence-wisdom-of-crowds|Lorenz et al. 2011]],
  Fig. 1–2; estimates, so [S] for play; [[sources/kahneman-sibony-sunstein-2021-noise|Kahneman et al. 2021]],
  Ch. 8, [P]). Stated confidence is never a weight. Whoever codes or scores
  the logs is briefed in the order of the work, so no earlier run's results
  are in view before they score (one game's gate, [P]).
- **An empty answer is a true answer** on every item. Asked per scene,
  personas filled every column ("restless" at 98–100%) until that was allowed.
- **A suggestion is a symptom**, never the fix (spec E3; Ambinder's rule that
  what players do outranks what they say,
  [[sources/ambinder-2009-valve-playtesting|Ambinder 2009]], s. 16).
- **Log what each persona actually received.** Context budgets truncate; the
  workshop house saw 38% of one play. Log ink telemetry (knots visited, choice
  counts) beside each log, so a persona's account of where it went can be
  checked against where it went.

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

- **Three showings per version per persona, pooled by the median** (ruled
  2026-10-28; replaces "2–3 showings, averaged"). One showing is not a
  measurement, and neither are two: a 2-versus-2 "regression" in the workshop
  was reversed by two more showings. Per-voter applause moved ±1 on identical
  text, and ±3 in one house version
  ([[studio/lessons-from-the-witness-loop]] §3). A median of three is not
  moved by one wild showing, where a mean follows it
  ([[concepts/independence-of-judges]]). Every showing's record is kept beside
  its median.
- **Pooling by kind of number**, per persona and per beat or item:
  - *scores* (felt intensity, 0–5): the middle of the three values;
  - *yes or no* (would continue, skimmed): the majority of the three;
  - *quit point*: the middle of the three stopping beats, a showing that
    reached an ending counting as later than every beat (so if two of three
    reached an ending, the pooled persona finished);
  - *quit reason* and other coded categories: no median; report the code that
    two or three showings share, otherwise list all three;
  - narrated feelings and free text: never pooled (§3).
- **Tie-break for an even count.** If a showing fails (a crash, truncation
  past the logged limit, a broken packet), run a replacement before any
  results are read, and keep the failed log. If no replacement can be run,
  the median of two is their midpoint (a half step such as 2.5 is allowed), a
  split yes or no is reported as split, not resolved, and the cell is flagged
  "two showings". A single showing is reported but never pooled or compared.
- **Noise floor fixed in advance**: replay the unchanged version and record the
  spread of every reported number. The floor is taken in the unit deltas are
  read in: a second full set of three showings of the unchanged version, and
  the difference between the two sets' medians, with each showing's raw
  spread recorded as well. A delta under the floor is a direction, not
  an effect. The replay gives each persona's occasion noise; the panel on fixed
  cases gives level and pattern noise ([[concepts/independence-of-judges]]).
  Ranking removes level offsets; shared errors survive any pooling.
- **Better instruments cut noise more than more runs do**: the v3 house fed its
  verdict a whole diary instead of five words.

> [!note] Ruled by Colin, 2026-10-28: the median
> The open question was whether showings are pooled by mean or median.
> Ruling: by the median, as the judges concept favours, each showing's record
> kept beside the pool. The rules above are rewritten to match: three
> showings, so the median is a value a showing actually gave, and a
> tie-break for when only two survive. In force from the next house version,
> before its first run. The house has not yet run (Status), so no numbers
> exist under the old rule, and numbers are never compared across house
> versions (§1, Rotation).

## 5. Validity limits (why it is relative only)

| Evidence | What it shows | Consequence for the house |
|---|---|---|
| Xiao & Yang 2024 [E] | LLM agents played worse than humans, yet their per-challenge difficulty correlated with human data (r = 0.87, Slay the Spire Act 1, GPT-4 with reasoning); a rule-based AI of similar strength reached 0.74; random play 0.23 (pp. 1, 5, 10) | validated for **relative difficulty in strategy games**, not for quit points or felt intensity in IF; strength is not human-likeness |
| MeepleLM, Li et al. 2026a [E] | general models simulate a systems-minded player reasonably and **fail on experience-driven players** (p. 43); judges collapse to safe high scores on polarised games (p. 7) | an IF house is mostly experience-driven personas: the kind models simulate worst. Expect a compressed negative tail |
| AutoBG, Li et al. 2026b [E] | persona feedback went generic where mechanics were unusual (6 of 30 designers, p. 8) | the house is likely least reliable where the Author is most original: route novel structures to human sessions |
| NARRA-Gym [E] | averages hide persona-specific collapses (pp. 1, 9) | report minima |
| Holmgård et al. 2019 [E] | personas matched designer intent; no human validation (p. 10) | until calibrated, the house tests whether content serves *hypothesised* players |
| Kim et al. 2025 [E] | across 350+ models, wrong answers coincide far above chance, most within one provider and among the strongest models (Sec. 3.2); knowledge questions | a one-model panel is close to one reader; mixed providers where possible, and agreement counts for less than its head count |
| Nugget test (ic010) | six fresh agent players, three models, all one provider; agents lean toward going on and toward liking | a persona's wish to continue is a weaker signal than a person's; read it against a control or a costless neutral offer |
| Witness loop | ±1 to ±3 swings; demand inflation; channels that never meet | showings, empty answers, one log |

**Trust order until calibrated against Colin's E5 sessions:** reachability and
stall points first (they are close to walker facts); quit points and skips
second; felt intensity and verdicts last. Calibration means the house's
*ranking* of versions or beats tracks his ([[outputs/instrument-candidates/ic007-judge-and-house-calibration-against-colin]]).
Log Colin's exposure per session; first-contact rankings calibrate only
against his first exposures ([[concepts/fresh-testers]]). E5 has not started.

**Fresh, narrowly.** A showing has no memory of earlier ones, so it stands in
for first-contact behaviour (stalls, misreadings), not for whether a stranger
would care: personas share priors with the Author's model family
([[concepts/llm-playtesters]]). That stays with human cold sessions.

**Horror and the weird.** Personas have no arousal; reported fear is
unanchored. A persona's unease at an unanswered question is the intended
effect in a weird brief, not a defect, and must not be scored as one
([[concepts/held-open-ambiguity]], [[concepts/immersion-and-presence]]).

## 6. Cost

Local (`gemma4:26b` or successor), $0 in money, time-bound. Per version:
panel size × showings × game length in turns. The context window is a design
parameter (the Qwen 12K window decided the repair results:
[[studio/d0-baseline-findings]] §5): give each turn the persona sheet, a fixed
summary memory and the recent turns, and log what was cut. Since 2026-10-26
panels also run as Claude Code subagents with a model per seat, all sharing the
harness's system prompt as framing (ic010).

## Concepts operationalised

[[concepts/llm-playtesters]] · [[concepts/persona-simulation]] ·
[[concepts/player-types-and-personas]] · [[concepts/quit-points-and-drop-off]] ·
[[concepts/pacing-and-intensity]] (felt intensity) · [[concepts/playtesting]] ·
[[frameworks/bartle-and-player-typologies]] · [[concepts/independence-of-judges]]
(independent reports, noise) · [[concepts/fresh-testers]] (exposure)
