---
title: Ambiguity, promise and pacing audits
type: instrument
status: draft
domains: [weird, narrative, structure, evaluation]
operationalises: ["[[concepts/held-open-ambiguity]]", "[[concepts/over-resolution]]", "[[concepts/over-explanation]]", "[[concepts/pacing-and-intensity]]", "[[concepts/suspense]]", "[[concepts/the-fantastic-and-hesitation]]", "[[concepts/monster-reveal]]", "[[concepts/dread-and-withholding]]", "[[concepts/false-choice]]"]
studio_status: partial
tags: [D5, ambiguity-ledger, promise-ledger, pacing-ledger, B7, resolve, leak-detectors, two-reading-audit, declared-vs-felt, intensity-graph, C3w]
sources: ["[[sources/todorov-1975-the-fantastic]]", "[[sources/fisher-2016-the-weird-and-the-eerie]]", "[[sources/james-1929-some-remarks-on-ghost-stories]]", "[[sources/lovecraft-1927-supernatural-horror-in-literature]]", "[[sources/haahr-2023-lovecraftian-horror-story-driven-games]]", "[[sources/delatorre-2018-uncertainty-in-suspense]]", "[[sources/huang-2026-narra-gym]]", "[[sources/chakrabarty-2024-art-or-artifice]]", "[[sources/gerrig-bernardo-1994-readers-as-problem-solvers]]", "[[sources/perron-2012-silent-hill-terror-engine]]", "[[sources/andersen-2020-playing-with-fear]]", "[[sources/level-design-book]]", "[[sources/stang-2019-this-action-will-have-consequences]]", "[[sources/fein-2025-litbench]]"]
compiled_from: ["[[concepts/held-open-ambiguity]]", "[[concepts/over-resolution]]", "[[concepts/over-explanation]]", "[[concepts/pacing-and-intensity]]", "[[concepts/suspense]]", "[[concepts/the-fantastic-and-hesitation]]", "[[concepts/monster-reveal]]", "[[concepts/dread-and-withholding]]", "[[concepts/false-choice]]", "[[studio/studio-mode-architecture]]", "[[studio/open-decisions-and-next-steps]]", "[[studio/lessons-from-the-witness-loop]]"]
created: 2026-10-08
updated: 2026-10-08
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
| Revealing *what will happen* | that is suspense, a separate dial (Delatorre et al.: suspense survives known outcomes [E]) | the pacing ledger |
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
  to an explanation; calibrate on human readers first.
- **Spoiled re-test**: re-run with readers who know the endings; suspense
  should survive, and the held question should still be held.
- **Knowledge-cost correlation** (cosmic-horror briefs): over walker paths,
  more investigation should reach costlier states (Haahr's proposal [T][S]).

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
  question against the declared mode.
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
per-choice judge's C5 and the walker's four-way choice class.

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
  ([[concepts/dread-and-withholding]]).
- **Separate dials, asked separately**: how tense; how likely escape is; how
  sure the reader is about what is going on. Narrowing visible escape routes
  raised suspense while estimated odds barely moved (Gerrig & Bernardo,
  abstract [E]); suspense and held-open uncertainty are different things.
- **Option-narrowing trace**: viable options across a threat sequence; check
  the remaining options still change state, which separates narrowing from
  false choice ([[concepts/suspense]]).
- **Forewarning audit**: for each threat encounter, the earliest prior signal on
  the same path; count unsignalled encounters apart from shocks the brief
  declared deliberate.
- **Repetition decay**: flag the third and later recurrence of a threat
  pattern on a path (Perron: fear is sharpest on first contact [T][P]).
- **Control-contrast trace**: beats tagged player-controlled, narrowed or taken
  over; look for rhythm rather than monotony.
- **Text rhythm**: words between choices and passage-length distribution per
  run.
- **Hazard by beat** from the house ([[outputs/instrument-candidates/ic004-quit-hazard-analysis]]).

**How to read drift.** The Level Design Book itself warns that pacing plans go
stale and the playtested game must win [P]. A felt curve that departs from the
plan **and holds players** (no hazard spike) is a plan to revise, not a
failure. A departure that coincides with a hazard spike is the finding.

**Validity.** Felt intensity from LLM personas is unvalidated: no arousal, no
anchor, and enjoyment's inverted-U relation to fear was measured on humans
with heart-rate data (Andersen et al. [E]), not on personas. Sample at several
points, not only at the end (Caroux & Pujol [T]). Shakespeare's pre-registered
consultant prediction (the declared–felt gap flattens) is measured here, and
inherits the same limit.

## Concepts operationalised

[[concepts/held-open-ambiguity]] · [[concepts/the-fantastic-and-hesitation]] ·
[[concepts/monster-reveal]] · [[concepts/over-resolution]] ·
[[concepts/over-explanation]] · [[concepts/pacing-and-intensity]] ·
[[concepts/suspense]] · [[concepts/dread-and-withholding]] ·
[[concepts/false-choice]] (consequence signals)
