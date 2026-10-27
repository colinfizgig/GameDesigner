---
title: Overview — what the vault says about building a better Game Author
type: synthesis
status: draft
domains: [process, llm-authorship, choice, narrative, evaluation]
tags: [thesis, overview]
sources: ["[[studio/d0-baseline-findings]]", "[[concepts/compile-vs-correctness]]", "[[concepts/planning-before-prose]]", "[[concepts/homogenisation-and-house-style]]", "[[concepts/meaningful-choice]]", "[[concepts/false-choice]]", "[[concepts/fun]]", "[[concepts/llm-playtesters]]", "[[concepts/judge-reliability]]", "[[concepts/held-open-ambiguity]]"]
created: 2026-10-08
updated: 2026-10-08
---

# Overview: the evolving thesis

*The founding synthesis (2026-10-08): 9 seed papers, 67 web sources, the studio
at `c05c6eb`. Revise it on every ingest that moves a claim.*

## The thesis in one paragraph

A frontier model can already write a game that compiles. What it does not
reliably write is a game that **plays**: one whose structure was chosen for this
pitch, whose choices change something the player can perceive, whose promises
land, and whose open questions stay open. The literature and the studio's own
numbers agree that the gap is closed by **process and grounding, not by asking
for quality**. The process is to plan the structure before the prose, declare
state and promises and audit them live, test by playing, and revise inside the
project's own memory. The grounding is craft knowledge that knows which of its
beliefs are findings and which are lore. And the Author must never see how it is
measured.

## Six findings the vault is built around

1. **Compiling is the first rung, not the goal.** A runtime pass anti-correlates
   with mechanism correctness, and a behaviour-level plan restores correctness
   ([[concepts/compile-vs-correctness]], [[concepts/planning-before-prose]]).
   ScriptDoctor: 80% of games compile, 5% are fully solvable. Studio: 18 of 18
   local games rescued to compile, 16 of 18 still fail the graph gate
   ([[studio/d0-baseline-findings]]). → [[handbook/process-and-iteration]],
   [[outputs/folds/f001-structure-from-the-pitch|fold f001]].
2. **House style is the default, and "be creative" does not move it.** Models
   converge. Naming and changing one specific element does move them
   ([[concepts/homogenisation-and-house-style]]). The studio's "every game is a
   hub" finding fits this, but may be partly an artefact of an all-wayfinding
   pitch set and the classifier's order. → [[handbook/the-design-brief]]; see
   [[outputs/instrument-candidates/ic002-pitch-set-diversity-and-order-free-shape-classifier|instrument candidate ic002]].
3. **A choice matters when the player can form an intention, sees a
   consequence, and the option says something about who chooses.** Whether
   every choice must *branch* is a genuine disagreement. Acknowledging a choice
   in later text recovers much of the felt agency of real branching, but the one
   direct test is confounded ([[concepts/meaningful-choice]],
   [[concepts/false-choice]], [[concepts/agency]]). →
   [[handbook/choices-that-matter]].
4. **Much design lore is unproven, and some of it is pooled null.** The only
   meta-analysis we hold found no enjoyment effect for difficulty level, adaptive
   difficulty, VR, motion controls or avatar choice. Music was the one
   significant effect. It never pooled narrative, rewards or feedback, so its
   silence there is not a null ([[concepts/fun]],
   [[concepts/challenge-and-difficulty]]). → [[handbook/motivation-and-play]].
5. **Story is strongest when the rules carry it.** Narrative game mechanics,
   dilemmas built from state pressure, and ludonarrative fit by design
   ([[concepts/narrative-game-mechanics]], [[concepts/systemic-dilemmas]],
   [[concepts/ludonarrative-fit]]). Reviews forgive a weak story but reward
   story that is bound to play ([[concepts/game-reviews-as-design-data]]). →
   [[handbook/mechanics-that-tell]].
6. **The weird needs declared ambiguity, and frontier models want to explain.**
   Over-resolution and over-explanation are documented model tendencies
   ([[concepts/over-resolution]], [[concepts/over-explanation]]). The genre's
   craft is a held question, knowledge as hazard, and dread with forewarning
   ([[concepts/held-open-ambiguity]],
   [[concepts/the-fantastic-and-hesitation]]). Almost all of it is theory, not
   tested on players. → [[handbook/the-weird]].

## How the parts fit

```
your direction ─► the direction loop ─► design brief ─► map ─► unit briefs ─► pen ─► gates
      ▲              (handbook)          (handbook)                               │
      │                                                                           ▼
 projects/<slug>/ ◄── report back: changed / why / declined / needs deciding ◄── play it
 (memory: brief, direction log, decisions, uptake)                        (walkers, house, you)
                                                                                   │
 instruments/ (never shown to the Author) ◄────────────────────────────────────────┘
 outputs/folds/ ──► Colin carries one fold at a time into the repo ──► measured ──► Outcome
```

## Where the instruments are weakest

The house (LLM persona players) is validated only for ranking difficulty in
strategy games, and general models are weakest on exactly the experience-driven
players an IF house consists of ([[concepts/llm-playtesters]]). LLM judges
agree with people on picking the better of two stories, but not on naming craft
qualities ([[concepts/judge-reliability]]). Your own cold play sessions remain
the calibration standard (studio rule 13).

## Open questions this vault should answer next

See [[synthesis/research-agenda]]. In short: a direct test of acknowledgement
vs branching; whether an LLM house can track IF quit points at all; what counts
as "resolving" a held-open question; and how a designer decides a game is
finished.
