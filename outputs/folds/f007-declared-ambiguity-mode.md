---
title: "f007: Declare each held question and its mode, and keep the mechanism dark"
type: fold
status: proposed
target: both
grounding: ["[[concepts/held-open-ambiguity]]", "[[concepts/the-fantastic-and-hesitation]]", "[[concepts/over-resolution]]", "[[concepts/over-explanation]]", "[[concepts/gating-and-lock-and-key]]", "[[sources/todorov-1975-the-fantastic]]", "[[sources/james-1929-some-remarks-on-ghost-stories]]", "[[sources/haahr-2023-lovecraftian-horror-story-driven-games]]", "[[sources/fisher-2016-the-weird-and-the-eerie]]", "[[sources/delatorre-2018-uncertainty-in-suspense]]", "[[sources/huang-2026-narra-gym]]", "[[sources/chakrabarty-2024-art-or-artifice]]"]
predicts: "Ambiguity ledger: off-ending resolutions of declared held questions per game fall on first pass, on weird dev pitches; endings conform to the declared mode. Stop-rule instruments: pairwise vs baseline up on weird pitches; house quit depth not down."
domains: [weird, narrative, structure, llm-authorship]
tags: [fold, C3w, ambiguity-mode, held-open, weird, pen]
created: 2026-10-08
updated: 2026-10-08
---

# f007: Declare each held question and its mode, and keep the mechanism dark

## The change

*Only this section is carried into the specs: the first block into the
designer spec, the second into the pen spec.*

**Designer spec.**

- When the pitch is a weird tale, or turns on a question the piece should
  not settle, name each held question in the brief in one line. Give its
  kind (whether, what, who, how, mind, meaning) and its mode: **explained**
  at the end, **held** throughout, or **real but unknowable**. Say which
  endings, if any, may settle it.
- Build the world concrete and the mechanism dark: specific places, objects,
  people and dates, with the strange thing's workings, origin and cause kept
  in shadow, except at an ending the mode permits.
- For each held question, plan support for each reading on every main route.
  When a unit adds weight to one reading, brief a nearby unit to give the
  other reading something to stand on.
- Make knowing costly rather than impossible. Let digging cost safety,
  sanity, a relationship or a better ending, and let each answer the player
  earns frame a sharper question behind it.
- Name items, places, units and endings so that each fits more than one
  reading.
- Write endings that finish the protagonist's story and the player's last
  act while the held question stays posed: denial, departure, refusal, a
  door closed on purpose.
- Carry tension on what will happen next, and leave what the strange thing
  is alone.

**Pen spec.**

- When a unit brief names a held question and its mode, write the unit so
  the strange thing keeps more than one face: concrete detail, a trace, a
  doubt voiced by someone present, the mechanism left in shadow.

## Grounding

- [[concepts/held-open-ambiguity]] (evidence grade: theory and practitioner
  doctrine; no study measures players' response to an unresolved central
  question in a game)
  - [T] The fantastic exists only while the hesitation lasts
    ([[sources/todorov-1975-the-fantastic|Todorov 1975]], p. 31).
  - [P] Keep the reader slightly in the dark about the supernatural's
    workings at the climax; definite place and plain detail, mechanism in
    shadow ([[sources/james-1929-some-remarks-on-ghost-stories|James 1929]]).
  - [T] The eerie depends on unresolved speculation
    ([[sources/fisher-2016-the-weird-and-the-eerie|Fisher 2016]], page
    unconfirmed).
  - [T] Games reward knowing; cosmic horror treats knowledge as ruinous. The
    pursuit of knowledge fits the genre if it leads toward the dire ending;
    "merciful ignorance" offers a way to end without answering
    ([[sources/haahr-2023-lovecraftian-horror-story-driven-games|Haahr 2023]],
    pp. 277–278, 284).
- [[concepts/the-fantastic-and-hesitation]]: the three modes (explained,
  held, real but unknowable) are our mapping [S] of Todorov's uncanny,
  fantastic and marvellous onto the Weird Tales world, which holds the
  explained and held modes side by side ([[studio/weird-tales-consultants]]).
  Studio L2b says a brief must declare its mode before the ledger can run.
- [[concepts/over-resolution]]: [E] LLM-run interactive narratives
  repeatedly rushed to consolation before it was earned
  ([[sources/huang-2026-narra-gym|Huang et al. 2026]], pp. 10, 18); [P]
  expert writers flag unearned resolutions
  ([[sources/chakrabarty-2024-art-or-artifice|Chakrabarty et al. 2024]],
  p. 13). Adjacent evidence, outside games.
- [E] Suspense survived knowing the outcome, so tension need not spend the
  held question ([[sources/delatorre-2018-uncertainty-in-suspense|Delatorre et al. 2018]];
  one story, N = 68). This is the last designer line.
- [[concepts/gating-and-lock-and-key]]: [T][S] a weird game can invert the
  key: knowledge opens the lock and is also the harm (Haahr 2023, p. 284).

## Prediction

**When.** C3w, when the ambiguity ledger is live. Measurable on dev pitches
only where the brief declares held questions (two of the three current dev
pitches are weird-leaning). Can be applied earlier to the spec, but read
only once the ledger exists.

**Prerequisite.** The ledger's judge is validated against Colin's own calls
on a small labelled set first. LLM assessors of subtle craft did not track
experts in the one study we hold (Chakrabarty et al. 2024, p. 1;
[[concepts/judge-reliability]]).

- **Ambiguity ledger (primary):** off-ending resolutions of declared held
  questions per game, on first pass (before any redraft), fall against the
  previous version.
- **Mode conformance:** each ending's effect on each question matches the
  declared mode.
- **Stop-rule instruments:** pairwise vs baseline up on weird pitches; house
  quit depth not down.
- **Continuity gate (D2):** no rise in hard failures.

**Failure:** off-ending resolutions inside the noise floor; or a rise in
continuity-gate failures (the pen producing contradiction in place of
ambiguity); or house quit depth regressing beyond the floor.

## Risks

- **Vagueness for ambiguity.** A pen told to keep two faces may blur facts or
  let branches contradict each other. The continuity gate is the check; the
  change's "concrete world" line is the guard.
- **Hedged tone everywhere.** Doubt voiced in every scene flattens the piece.
  Watch the per-choice rubric and house felt intensity on weird pitches.
- **Wrong scope.** An explained-mode pitch (the weird-menace pulps) must still
  explain at its permitted ending. Mode conformance checks both directions.
- **House unease.** A persona's discomfort with an open question is the
  intended effect in a weird brief, not a defect. Do not count it as a quit
  reason without reading the log.
- **Consultant confound.** Elias's pre-registered C3w prediction may be fewer
  ledger violations; declare in that pre-registration whether this fold is in
  the spec.
- **Wall check.** The change describes only the wanted manner: it contains no
  example of a resolving passage, no leak catalogue and no definition of
  "resolve" (that stays instrument-side).

## Outcome

