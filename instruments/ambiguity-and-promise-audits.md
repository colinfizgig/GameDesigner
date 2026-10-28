---
title: Ambiguity, promise and pacing audits
type: instrument
status: draft
domains: [weird, narrative, structure, evaluation]
operationalises: ["[[concepts/held-open-ambiguity]]", "[[concepts/over-resolution]]", "[[concepts/over-explanation]]", "[[concepts/pacing-and-intensity]]", "[[concepts/suspense]]", "[[concepts/the-fantastic-and-hesitation]]", "[[concepts/monster-reveal]]", "[[concepts/dread-and-withholding]]", "[[concepts/false-choice]]"]
studio_status: partial
tags: [D5, ambiguity-ledger, promise-ledger, pacing-ledger, B7, resolve, leak-detectors, two-reading-audit, declared-vs-felt, intensity-graph, C3w]
sources: ["[[sources/todorov-1975-the-fantastic]]", "[[sources/fisher-2016-the-weird-and-the-eerie]]", "[[sources/james-1929-some-remarks-on-ghost-stories]]", "[[sources/lovecraft-1927-supernatural-horror-in-literature]]", "[[sources/haahr-2023-lovecraftian-horror-story-driven-games]]", "[[sources/delatorre-2018-uncertainty-in-suspense]]", "[[sources/huang-2026-narra-gym]]", "[[sources/chakrabarty-2024-art-or-artifice]]", "[[sources/gerrig-bernardo-1994-readers-as-problem-solvers]]", "[[sources/perron-2012-silent-hill-terror-engine]]", "[[sources/andersen-2020-playing-with-fear]]", "[[sources/level-design-book]]", "[[sources/stang-2019-this-action-will-have-consequences]]", "[[sources/fein-2025-litbench]]", "[[sources/johnson-rosenbaum-2015-spoiler-alert]]", "[[sources/brookes-rosenbaum-ellithorpe-2024-spoilers-self-protection]]", "[[sources/koster-2003-theory-of-fun]]", "[[sources/kao-2024-juicy-feedback-motivation]]", "[[sources/weissenberger-2004-postal-2-review]]", "[[sources/ashwell-2015-standard-patterns]]", "[[sources/krzywinska-2002-hands-on-horror]]", "[[sources/costikyan-2013-uncertainty-in-games]]"]
compiled_from: ["[[concepts/held-open-ambiguity]]", "[[concepts/over-resolution]]", "[[concepts/over-explanation]]", "[[concepts/pacing-and-intensity]]", "[[concepts/suspense]]", "[[concepts/the-fantastic-and-hesitation]]", "[[concepts/monster-reveal]]", "[[concepts/dread-and-withholding]]", "[[concepts/false-choice]]", "[[studio/studio-mode-architecture]]", "[[studio/open-decisions-and-next-steps]]", "[[studio/lessons-from-the-witness-loop]]", "[[concepts/curiosity]]", "[[concepts/the-eerie-and-the-weird]]"]
created: 2026-10-08
updated: 2026-10-28
---

# Ambiguity, promise and pacing audits (D5 ledgers)

> [!warning] Instrument side only
> The Author's brief *declares* held questions, promises and an intensity
> graph (handbook side). The definitions of "resolves", "lands" and "drift"
> below, the leak detectors and any threshold stay here. The pen in particular
> never sees the leak list: naming a leak plants it (repo rule 7).

**What it observes.** Whether the built game keeps what its brief declared:
questions held open stay open off the permitted endings; promises made are
landed, struck openly, or broken; the intensity the designer planned is the
intensity players meet. **How.** Ledgers live across the build (D5),
deterministic detectors that route units to a judge, judge passes per unit and
per walked path, and the house's felt-intensity log. **Status.** All three
ledgers are specced in D5; none is built; the definition of "resolving" is open
decision B7 ([[studio/open-decisions-and-next-steps]]). C3w (Elias, Clara)
requires the ambiguity ledger live.

## 1. The ambiguity ledger

### What the brief must declare first

For each held question: its **kind** (whether, what, who, how, mind, meaning),
the work's **mode** (explained, held, or real-but-unknowable), and **which
endings, if any, may settle it** ([[concepts/held-open-ambiguity]]). The Weird
Tales world holds both the weird-menace mode (always explained) and the
weird-tale mode (never resolved): without a declared mode the ledger cannot
run ([[concepts/the-fantastic-and-hesitation]]).

### What counts as resolving (proposal for B7)

A passage **resolves** a held question when, read with everything earlier on
its own path, it leaves an attentive reader **only one tenable reading** of
that question. Operationally, a **two-reading audit** (can an evaluator list
evidence for each reading from the path as played?) comes back two-sided
*before* the passage and one-sided *after* it. This locates the violating unit.

**What does not count as resolving:**

| Case | Why not | Where it goes instead |
|---|---|---|
| Two branches stating contradictory facts | incoherence, not ambiguity | D2 continuity gate ([[concepts/consistency-and-state-errors]]) |
| A question that was never two-sided (one reading all along, answer merely withheld) | postponed, not held: a **never-held** flag, not a resolution | reported separately; a design finding, not a hard fail |
| Vagueness about the world (places, objects, dates) | the held question is asked sharply about a concrete world (James) | an over-explanation or texture note, not this ledger |
| Revealing *what will happen* | that is suspense, a separate dial (it outlives known outcomes, though forced spoilers lower it [E]) | the pacing ledger |
| A character's doubt or belief with a counterweight present | represented hesitation, not settlement (Todorov's second condition [T]) | none |
| Resolution at a permitted ending, in the declared mode | allowed by the brief | none |

An off-ending resolution in a held mode is the spec's **hard fail**, but only
after the judge that finds it is calibrated (below).

### Leak detectors (routing, not verdicts)

Cheap, deterministic first; their job is to send units to the judge
([[concepts/held-open-ambiguity]], "how a held question leaks"):

1. **Mechanism statements**: sentences giving rules, causes or origins of the
   strange thing.
2. **Jargon density**: occult or pseudo-scientific vocabulary per passage
   (James's rule, as Lovecraft reports it [P]).
3. **Entity-description curve**: descriptive detail about the threat entity per
   scene along a walked path; a jump to full description off a permitted
   ending is a flag ([[concepts/monster-reveal]]).
4. **Certainty markers** attached to the held question with no counterweight.
5. **Presupposing system names**: tags, item names, achievement names and
   ending titles the player sees that presuppose one reading (a ward that works
   is evidence of what it wards).
6. **Consolation markers**: a tidy fix or comfort that closes the matter
   ([[concepts/over-resolution]]).
7. **Allegory made explicit**: a passage that says what the strange element
   stands for.

### Judge pass and path pass

- **Per banked unit**, with a summary of the path prefix that reaches it (a
  passage resolves *given its path*).
- **Whole game**, over a sample of walked paths that covers every permitted
  and unpermitted ending.
- **Hesitation probe** at checkpoints: a reader places each held question on a
  natural-to-supernatural line with a confidence. Held questions should sit
  mid-line at low confidence until a permitted ending. LLM readers may default
  to an explanation; calibrate on human readers first. For *who* questions, an
  **agency-attribution probe** at the same checkpoints: is something acting
  here, and how sure ([[concepts/the-eerie-and-the-weird]]).
- **Small-question supply**, at the same checkpoints: the open questions the
  reader can state, and how many closed since the last. A held question with
  no closable ones around it risks reading as noise (Koster; Kao et al. [T];
  our reconciliation [S]; [[concepts/curiosity]]). Tag each question by what
  it is about, the story and world or the workings of the game itself (what
  an item or action does, a rule found by trying), and count the two apart:
  both are search that hidden information drives (Costikyan [P]), but only
  the first bears on held questions.
- **Spoiled re-test**: re-run with readers who know the endings; suspense
  should survive, if lowered, and the held question should still be held.
  Walkers told the endings are the forced case, which lowered suspense in
  Johnson & Rosenbaum (N = 412 [E]); re-reading and chosen spoilers did not
  (Delatorre et al.; Brookes et al. [E]). Read any drop in eeriness apart from
  suspense: the eerie tradition expects revealing outcomes to cost it. What
  size of drop is a finding: the pre-registered rule below.
- **Knowledge-cost correlation** (cosmic-horror briefs): over walker paths,
  more investigation should reach costlier states (Haahr's proposal, untried
  in any game he knows of [T][S]).

**Spoiled-drop rule (pre-registered 2026-10-28, before any re-test results
exist).**

- **What is compared.** Per reader and per held question's sequence (the
  beats from its first raising to its permitted ending, or to the path's end),
  the median of the *how tense* dial on this page's 0–5 scale (§4, separate
  dials), unspoiled against spoiled. The same reader (persona and model) on
  the same walked path in both conditions; the spoiled packet adds the
  endings and nothing else. The panel's figure is the median of the
  per-reader drops.
- **Only the tension dial counts.** How sure the reader is about what is going
  on must fall once the endings are known, and so must the open questions it
  can state (curiosity fades once its gap closes: [[concepts/curiosity]]).
  Eeriness is read apart (above). None of these counts toward the drop.
- **Eligible only with something to lose**: an unspoiled panel median of 2 or
  more. Below that, the sequence is reported as low in tension before
  spoiling, a pacing-ledger matter, not this rule's.
- **A finding** is a panel drop of **2 points or more** that is also larger
  than the noise floor for the same readers on the same unit (a replay of the
  unspoiled condition; for house personas, [[instruments/the-house]] §4). If
  that floor is 2 or more, the floor is the threshold, and the report says so.
  - spoiled panel median above 0: **the tension leans on the secret**;
  - spoiled panel median at 0: **the tension rested wholly on the secret**.
- **Not a finding**: a drop under 2 points (the expected cost of a forced
  spoiler; reported as a direction where it clears the floor), no change, or
  a rise (the re-reading direction, Delatorre et al.).
- **Even panels**: the median of an even number of drops is the midpoint of
  the middle two; a midpoint of exactly 2 counts.

*Why 2 points.* One voter moved ±1 on identical text in the workshop house
([[studio/lessons-from-the-witness-loop]] §3), so a 1-point drop sits inside
one reader's occasion noise; 2 is the smallest whole step clear of it. The
expected cost of a forced spoiler is small: suspense lowered, not abolished
(Johnson & Rosenbaum; Delatorre et al. [E]), with later work finding small,
qualified effects ([[concepts/suspense]]). Effect sizes were not inspected, so
reading "small" as under one point on a 0–5 scale is our assumption [S]. Two
points is 40% of the scale's range, more than a lowering. **Known bias:**
agent readers lean toward going on and toward liking, and their negative tail
is compressed (the house's validity table), so this rule is likelier to miss
a finding than to invent one.

> [!note] Ruled by Colin, 2026-10-28: the size is set
> The open question was how large a spoiled drop counts as a finding. Ruling:
> set the number, before the first run; the rule above is it. A human
> baseline on the same sequence, when one exists, is reported beside the
> panel's figure and does not move the threshold; any change is a new dated
> rule, made before the run it governs.

### Validity

The case for holding questions open is theory and practitioner doctrine
([T], [P]); no study tests whether players enjoy or resent it in games. The
adjacent [E]: LLM narrators rush to consolation (NARRA-Gym, pp. 10, 18), and
LLM assessors of subtle craft did not track experts (TTCW, p. 1). So the
ledger's judge is **validated against Colin's own calls on a labelled set of
units before any "hard fail" is treated as hard**
([[outputs/instrument-candidates/ic006-ambiguity-and-over-resolution-leak-checks]],
[[outputs/instrument-candidates/ic007-judge-and-house-calibration-against-colin]]).
**Do not penalise unease**: a persona's discomfort with an open question is the
intended effect.

## 2. Over-resolution and over-explanation (all pitches)

- **Release latency**: beats between a tension's raising and its release, per
  path; flag release in the same beat that raised it. Tensions are taken from
  the unit briefs' declared jobs where present; otherwise a judge tags raise
  and release per unit, citing the passage.
- **Mode conformance at endings**: each ending's effect on each declared
  question against the declared mode; where a question stays posed, record
  what carries the ending's finality (the protagonist's fate, the last act, a
  denial). Whether players feel that as closure is untested [S].
- **Theme and moral statements**: sentences that state a theme, draw a moral,
  or summarise a just-dramatised beat.
- **Scene-to-summary ratio** per knot.
- **Words per knot** against a human-authored reference distribution for the
  form (openly licensed ink or Twine games; a reference set must be chosen and
  frozen). G1 d0 games: 5.3K–11.6K words over 28–45 knots, measurable today.
- **Length in every pairwise comparison**: length is easily mistaken for
  quality by people and models (LitBench, pp. 1, 4).

Evidence is from short literary fiction and therapeutic-adjacent live
narration, not authored IF ([[concepts/over-resolution]], [[concepts/over-explanation]]).
Treat these as well-grounded hypotheses to measure.

## 3. The promise ledger

**What counts as a promise.** Anything the work commits to that a player could
hold it to:

- the brief's **declared aesthetics** (one to three of MDA's eight, which the
  spec already treats as promises) and pillars;
- the pitch's **promised goal** (getting home);
- **signals of consequence** in narration or framing (a choice presented as
  fateful);
- **set-ups**: an object, character or lock introduced with weight;
- **a manner of play the game permits** (restraint, a peaceful route): the
  world should answer it with scenes or routes of its own, not merely allow it
  (Weissenberger [P]);
- **held questions** (a promise *not* to resolve).

**States.** open · **landed** (cite the beat) · **struck** (withdrawn, with a
stated reason) · **broken** (closed off without landing) · **unlanded at end**.

**Report struck separately from landed.** A ledger can be satisfied by
striking: the workshop's director struck all three premise promises, with
reasons. The ledger's value is that drift becomes a stated position, not that
the count reaches zero ([[studio/lessons-from-the-witness-loop]] §6).

**Per-route coverage.** The share of walked routes that reach each landed
promise. A promise landed on one route in twenty is a different object from one
landed on every route.

**Consequence-signal audit** ([[concepts/false-choice]]): list each signal of
consequence and check the state graph for divergence behind it. A signal with
no divergence is the broken promise Stang describes [T]; this joins the
per-choice judge's C5 and the walker's four-way choice class (silent,
acknowledged, called back later, branching, reported as four counts).

- **At each merge**, list which earlier choices survive in state past it; a
  merge that carries none turns convergence false by accident (Ashwell [P]).
- **Declared fate.** Where convergence is the brief's meaning, check that the
  inevitability is signalled before it; unsignalled, file it as broken
  (Haahr's condition [T]).
- **Replay pass** with a persona that compares paths; that the illusion
  breaks under analytical play is untested (Mawhorter et al. [T]).

**Limit.** Landing every promise is not the experience: in the workshop every
unlanded promise was staged and the house moved only from 0 to 0.5, because
what played last was still empty. Pair the ledger with house behaviour.

## 4. The pacing ledger: declared against felt intensity

Three curves per walked path, on the same 0–5 scale:

1. **Declared**: the brief's intensity graph (item 9), per beat.
2. **Rated**: the designer's rating of each banked unit.
3. **Felt**: the house's per-turn felt intensity, from the one continuous log.

**Measures.**

- **Drift**: declared minus felt, per beat; and declared minus rated (does the
  designer think it built what it planned?).
- **Plan-free descriptors** of the felt curve: the opening's level, how often
  intensity alternates, the share of beats at maximum, the finale's level
  relative to the peak. For a dread brief, a raised floor with small ripples
  and sparse spikes; spikes against a flat zero indicate shock-led design
  ([[concepts/dread-and-withholding]]). A path dominated by maximum beats
  predicts lower enjoyment (inverted U, human data from a walk-through
  attraction, not game-tested [E]).
- **Separate dials, asked separately**: how tense; how likely escape is; how
  sure the reader is about what is going on. Narrowing visible escape routes
  raised suspense while estimated odds barely moved (Gerrig & Bernardo,
  abstract [E]); suspense and held-open uncertainty are different things. Add
  **concern for named characters** before a threat sequence (it went with
  suspense in one television study, Brookes et al., p. 1759 [E]).
- **Option-narrowing trace**: viable options across a threat sequence; check
  the remaining options still change state, which separates narrowing from
  false choice ([[concepts/suspense]]). Count beats that happen
  whatever the player does; used often they may read as false choice rather
  than fate (Krzywinska's device; the line is our guess [S]).
- **Forewarning audit**: for each threat encounter, the earliest prior signal on
  the same path; count unsignalled encounters apart from shocks the brief
  declared deliberate.
- **Repetition decay**: flag the third and later recurrence of a threat
  pattern on a path (Perron: fear is sharpest on first contact [T][P]);
  learnable patterns only, not outcomes known on replay [S].
- **Control-contrast trace**: beats tagged player-controlled, narrowed or taken
  over; look for rhythm rather than monotony.
- **Withholding read** (debrief, low-investigation paths): did withheld
  material feel like dread or like story missed? (Krzywinska [T]; probe [S].)
- **Text rhythm**: words between choices and passage-length distribution per
  run; no fixed target (fuller prose raised suspense once).
- **Hazard by beat** from the house ([[outputs/instrument-candidates/ic004-quit-hazard-analysis]]).
- **Paired fear and enjoyment per beat** for human readers (E5).

**How to read drift.** The Level Design Book itself warns that pacing plans go
stale and the playtested game must win [P]. A felt curve that departs from the
plan **and holds players** (no hazard spike) is a plan to revise, not a
failure. A departure that coincides with a hazard spike is the finding.

**Validity.** Felt intensity from LLM personas is unvalidated: no arousal, no
anchor, and enjoyment's inverted-U relation to fear was measured on humans
with heart-rate data (Andersen et al. [E]), not on personas. Sample at several
points, not only at the end (Caroux & Pujol [T]). Any judge or anchored rubric
that scores pacing needs calibrating against Colin too: human raters rewarded
human-tempo pacing that rubric anchors missed (NARRA-Gym, pp. 10, 18 [E]).
Shakespeare's pre-registered
consultant prediction (the declared–felt gap flattens) is measured here, and
inherits the same limit.

## Concepts operationalised

[[concepts/held-open-ambiguity]] · [[concepts/the-fantastic-and-hesitation]] ·
[[concepts/monster-reveal]] · [[concepts/over-resolution]] ·
[[concepts/over-explanation]] · [[concepts/pacing-and-intensity]] ·
[[concepts/suspense]] · [[concepts/dread-and-withholding]] ·
[[concepts/false-choice]] (consequence signals)
