---
title: "f004: Answer every choice in the text, and recall it later where branching is not wanted"
type: fold
status: proposed
target: both
grounding: ["[[concepts/false-choice]]", "[[concepts/meaningful-choice]]", "[[concepts/state-tracking]]", "[[concepts/over-explanation]]", "[[concepts/kernels-and-satellites]]", "[[sources/fendt-2012-illusion-of-agency]]", "[[sources/mawhorter-choice-poetics]]", "[[sources/choice-of-games-design-articles]]", "[[sources/inkle-ingold-choice-and-ink]]", "[[sources/stang-2019-this-action-will-have-consequences]]"]
predicts: "Per-choice rubric up and house quit depth up (G3). False-choice rate falls, but by construction; that fall alone does not count. A $0 count of convergent choices that are answered and later recalled rises."
domains: [choice, narrative]
tags: [fold, G3, acknowledgement, callbacks, convergence, pen]
created: 2026-10-08
updated: 2026-10-08
---

# f004: Answer every choice in the text, and recall it later where branching is not wanted

## The change

*Only this section is carried into the specs: the first block into the
designer spec, the second into the pen spec.*

**Designer spec.**

- In each unit brief, for every choice whose options lead to the same next
  scene, say how the scene answers each option in its own lines. Where it
  costs little, name a later unit that recalls the choice and the state it
  reads to do so.
- Let a choice's framing match what it does: where a fork is real, let the
  framing show the stakes; where options rejoin, frame the choice as a matter
  of manner, feeling or approach.
- Where the piece is about constraint or fate, let the rejoin carry that
  meaning, and make the inevitability legible early.

**Pen spec.**

- Answer the option the player picked in the lines that follow it,
  specifically and in the fiction's own voice, even when every option leads
  to the same next scene.
- Show what the choice did in the world: who reacts, what moves, what is now
  different. Leave what it means to the player.
- Where the unit brief names a recall, make the later scene remember the
  earlier choice through state (a visit, a stored value) with a line or a
  beat that differs by what was chosen.

## Grounding

- [[concepts/false-choice]] and [[sources/fendt-2012-illusion-of-agency]]
  - [E] A linear story that answered each choice in its own text did not
    differ significantly from a branching version on most agency items
    (Fendt et al. 2012, pp. 9–10).
  - [E] Branching still won on the belief that a different choice would have
    changed the story (p ≈ .03), and marginally on control (p ≈ .08)
    (same, pp. 9–10). Hence the change keeps real forks for f003's kernel
    choices rather than replacing them.
  - [E] Acknowledgement alone beat silence on only one item (same, p. 10).
    The study's later callbacks existed only in the branching version, so
    "remembered later" is confounded with "branched" (source page reading,
    [S]). This is why the change adds the recall line.
  - Limits: one short light-fantasy story, six binary choices, self-report,
    uncorrected tests.
- [[concepts/meaningful-choice]]: [S, our reading] every camp in the
  must-every-choice-branch debate agrees that a choice is answered in the
  text, and that a signalled consequence must be delivered
  ([[sources/stang-2019-this-action-will-have-consequences|Stang 2019]];
  [[sources/choice-of-games-design-articles|Hill 2017a]]).
- [P] Choices need not branch to matter; they hook the player and assign
  responsibility inside bounded scenes (Ingold, via
  [[sources/inkle-ingold-choice-and-ink|Gross 2021]]).
- [T] Convergence can carry theme (fate, being lost) under linear play
  ([[sources/mawhorter-choice-poetics|Mawhorter et al. 2014]], pp. 3–5).
- [[concepts/over-explanation]]: [S] the reconciliation that answering a
  choice means showing its consequence, and leaving its meaning unsaid.
- [[concepts/state-tracking]]: [P] call back to earlier choices; visit counts
  make recall cheap in ink.

## Prediction

**When.** Its proper instruments arrive at G3 (house, per-choice judge).
Apply after f003.

- **Per-choice rubric (primary, G3):** up on convergent choices.
- **House quit depth (G3):** up, or at least no regression.
- **$0 count (instrument candidate):** classify each authored choice as
  silent, answered, recalled later, or branching (the four-way coding on
  [[concepts/false-choice]]). The answered and recalled shares rise.
- **False-choice rate:** will fall, because E1 counts options as false only
  when state *and* text are identical within k steps, and this fold changes
  the text. **Pre-registered: that fall does not count toward the stop rule
  for this fold.**
- **Pairwise vs baseline (G4/G6):** length-controlled only.

**Failure:** per-choice rubric and house quit depth both inside the noise
floor (a falling false-choice rate with no movement elsewhere means the fold
moved the detector, not the game; reject it); or the count of kernel choices
honoured (f003's explorer check) falling, which would mean answers are
standing in for forks.

## Risks

- **Moving the detector.** The main risk, covered above. This fold must never
  be credited on false-choice rate alone.
- **Length.** More lines per option raise word count. Judges favour length
  ([[concepts/judge-reliability]]; [[sources/fein-2025-litbench|Fein et al. 2025]], pp. 1, 4), so every pairwise
  comparison must control for it. Watch words per knot.
- **Over-explanation.** A pen told to answer every choice may start telling
  the player what the choice meant. The "leave what it means" line is the
  guard; watch for a rise in summary and theme-stating sentences.
- **Fewer forks.** The designer may let answers replace real divergence. The
  counterfactual is the one thing answers did not buy in Fendt et al.
- **Two specs, one fold.** It is one idea carried into two seats, measured as
  one step. Do not split it across two version bumps.
- **Wall check.** No detector definition, k-step window or rubric wording in
  the change; no example of an unanswered choice is given.

## Outcome

