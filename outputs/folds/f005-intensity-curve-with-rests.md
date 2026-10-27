---
title: "f005: The pacing plan as a declared intensity curve, with rest beats placed on purpose"
type: fold
status: proposed
target: designer
grounding: ["[[concepts/pacing-and-intensity]]", "[[concepts/over-resolution]]", "[[concepts/planning-before-prose]]", "[[frameworks/level-design-book]]", "[[sources/level-design-book]]", "[[sources/mda-framework]]", "[[sources/gerrig-bernardo-1994-readers-as-problem-solvers]]", "[[sources/andersen-2020-playing-with-fear]]", "[[sources/huang-2026-narra-gym]]", "[[sources/aarseth-2012-narrative-theory-of-games]]"]
predicts: "Pacing ledger: gap between declared and house-felt intensity per beat narrows (G3). House quit depth up; quit points no longer cluster in unbroken high-intensity runs. Stop-rule instrument: house quit depth."
domains: [structure, narrative, aesthetics]
tags: [fold, G3, pacing-plan, intensity-curve, rest-beats, set-pieces, teach-test-twist]
created: 2026-10-08
updated: 2026-10-08
---

# f005: The pacing plan as a declared intensity curve, with rest beats placed on purpose

## The change

*Only this section is carried into the designer spec.*

**Plan the rise and fall before the scenes, and give the quiet beats work to
do.**

- Before briefing units, write the beat sheet: one line per beat, saying
  what it introduces, what it causes and what the player learns, with an
  intended intensity on the brief's 0–5 scale.
- Open quietly. Alternate pressure and rest. Give each rest beat a job: a
  breath after a set piece, a callback, a small kindness, a place to take
  stock of what has changed.
- Name the set pieces and space them. Shape the finale to feel inevitable
  rather than loudest.
- Let a tension stand across several beats before it is released, and let
  relief be something the player's route has paid for.
- Carry intensity in state as well as in prose: a clock, a store running
  down, a companion drifting away, ways out the player can see closing.
- Plan where the player has full control, where it narrows and where it is
  taken, and let the contrast do work. Hand control back after it is taken.
- Introduce each recurring kind of choice in three steps: a safe first use,
  a use that bites, then a variation the player was not warned of.
- Where routes differ, read the curve along each main route, not only along
  the spine.
- Treat the curve as a draft. When banked units play differently from the
  plan, revise the curve and note why.

## Grounding

- [[concepts/pacing-and-intensity]] and [[frameworks/level-design-book]]
  - [P] Beats, beat sheets and intensity graphs; start quiet, alternate,
    rest on purpose, name set pieces, do not end at maximum; teach, test,
    twist ([[sources/level-design-book|Level Design Book]], Pacing). Concepts
    only; CC BY-NC-SA text never enters the spec.
  - [P] Plans go stale, and the played game must win (same, Against pacing).
    This is the last line of the change.
  - [P] Dramatic tension is a dynamic of rising tension, release and
    denouement; time pressure restores lost tension
    ([[sources/mda-framework|Hunicke et al. 2004]], pp. 3–4).
  - [E] Narrowing the visible ways out raised readers' suspense
    ([[sources/gerrig-bernardo-1994-readers-as-problem-solvers|Gerrig & Bernardo 1994]],
    abstract only).
  - [E] Enjoyment peaked at moderate fear, not the most fear (haunted-house
    field study, N = 110, jump scares only)
    ([[sources/andersen-2020-playing-with-fear|Andersen et al. 2020]]).
  - [T] High-agency games constrict events briefly so narration lands, then
    hand control back
    ([[sources/aarseth-2012-narrative-theory-of-games|Aarseth 2012]], p. 4).
- [[concepts/over-resolution]]: [E] in an audit of 65 LLM-run interactive
  narratives, a recurring collapse was rushing to consolation before it was
  earned, and human raters rewarded human-tempo pacing
  ([[sources/huang-2026-narra-gym|Huang et al. 2026]], pp. 10, 18). Outside
  games; the transfer is plausible, unmeasured.
- [[concepts/planning-before-prose]]: the beat sheet is a behaviour-level
  plan of order and pressure.

> [!contradiction] Alternate or sustain
> The Level Design Book says alternate; Perron's reading of *Silent Hill*
> favours continuous dread with rare shocks
> ([[concepts/pacing-and-intensity]]). The change's "give rest beats work"
> allows a dread piece to rest at a raised floor. If a weird pitch's house
> report shows rests read as slack, that is evidence for the other side.

## Prediction

**When.** Needs the house (G3): felt intensity and quit points are house
outputs. Apply after f001–f003, at G6 on the dev set.

- **Pacing ledger (primary):** per-beat gap between the designer's declared
  intensity and the house's felt intensity narrows against the previous
  version.
- **House quit depth (stop-rule):** up. Quit points cluster less in runs of
  three or more consecutive beats declared at 4–5.
- **House felt-intensity trace:** the opening sits low; the finale is not the
  single highest beat; rest beats are reported as distinct from their
  neighbours.
- **No regression** on false-choice rate or per-choice rubric.

**Failure:** house quit depth inside the noise floor *and* the
declared-versus-felt gap unchanged; or quit depth regressing beyond the
floor (rest beats read as slack).

## Risks

- **Consultant confound.** Studio L4 pre-registers that Shakespeare's
  consults will flatten the declared-versus-felt gap. If this fold is in the
  spec when the panel ablation runs, the ablation measures Shakespeare on top
  of it. Either apply this fold before C4 and say so in the ablation's
  pre-registration, or hold it until after C4.
- **House validity.** Felt intensity is reported by LLM personas; they rank
  difficulty in agreement with humans but play worse
  ([[concepts/llm-playtesters]]). Two to three showings averaged; one is not
  a measurement.
- **Filler.** Rest beats can add words without work. Watch words per knot and
  the tired-skimmer persona's quit point.
- **Self-rating drift.** The designer rates its own banked units; it may rate
  toward the plan. The house's felt rating is the check.
- **Wall check.** The 0–5 scale and the beat sheet are the brief's own
  fields (C2 item 9), not instrument wording. No persona or threshold is
  named in the change.

## Outcome

