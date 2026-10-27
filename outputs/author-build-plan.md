---
title: The Game Author — build plan (hand-off for the game-designer branch)
type: synthesis
status: draft
domains: [process, llm-authorship, evaluation]
tags: [author, build-plan, hand-off, d1, ratchet, twins]
sources: ["[[studio/studio-mode-architecture]]", "[[studio/d0-baseline-findings]]", "[[studio/open-decisions-and-next-steps]]", "[[outputs/folds/README]]", "[[outputs/instrument-candidates/ic002-pitch-set-diversity-and-order-free-shape-classifier]]"]
repo_sha_read: c05c6eb
created: 2026-10-08
updated: 2026-10-08
---

# The Game Author: build plan

A hand-off for the Ships of Thespis repo, `game-designer` branch, read at
`c05c6eb`. **The vault does not write to the repo.** Colin carries this across,
or opens a session in the repo that works from it under the repo's own
`CLAUDE.md`.

## 1. What the Author is (decided 2026-10-08)

**The Author is a ratcheted designer spec**, `d1 → d2 → …`, and it is ratcheted
on **game quality**. **Historical game-designer twins** join it as consultants,
and they are ratcheted on **fidelity**, as Shakespeare and Wilde are. These are
two different ratchets:

| | The Author (designer spec) | A consultant twin (e.g. Wells) |
|---|---|---|
| Improves | the quality of the games it designs | how faithfully it is that person |
| Measured by | walkers, the house, judges and Colin's cold sessions, against `d0` on held-out pitches, with a noise floor | the witness battery, against a held-out record |
| Changed by | folds compiled from the vault's handbook, one at a time (repo rules 10, 11, 31) | twin spec folds on `literary-twin` (rules 1–3, 7–11) |
| Lives in | `server/lib/studio/` (rule 17: touches nothing shared) | `characters/<id>/`, built on `literary-twin`, merged in (rule 16) |

The Author has no persona. A psyche invented for it would be decoration that
outranks the craft (rule 8; studio C1). If Colin later wants a designer to chat
with, it is a thin `kind: "original"` package that **consults** the studio and
never feeds back into the measured spec.

**What exists now:** the vault (the Author's grounding and memory), the
`handbook/` (12 pages, the material folds are compiled from), seven fold
candidates, nine instrument candidates, and a by-hand **Author v0** (a session
that follows the handbook and the direction loop), used on Out of Bounds.
**What doesn't exist:** the measured Author. In the repo, G0 and the G1 `d0`
baseline are done; `d1` is not built.

## 2. The stages

### Stage 1: finish G1 and the prerequisites (mostly $0)
1. **Per-authored-choice score**, so choice quality can be reported:
   [[outputs/instrument-candidates/ic005-acknowledgement-vs-branching-probe]].
   It re-walks the banked d0 games.
2. **An order-independent shape classifier and a check on pitch diversity**
   ([[outputs/instrument-candidates/ic002-pitch-set-diversity-and-order-free-shape-classifier]]).
   Re-score the 8 walkable d0 games. Does the house style hold up?
3. **Baseline walkers** (first option, random, informed, oracle):
   [[outputs/instrument-candidates/ic003-baseline-walker-skill-gap]].
4. **Base ink rules for the pen** (not a fold): every knot ends in a divert, a
   choice or an ending, and hub choices are sticky (G0's lessons).
5. **Pitch sets** (decision J7):
   - **Dev set, about 6 pitches**, spanning premises whose natural structure
     differs: one each for gauntlet, branch-and-bottleneck drama, sorting hat,
     loop and grow, and quest, plus the three existing wayfinding pitches. Lean
     weird. Colin's Narratives stories are good candidates.
   - **Held-out set, about 6 pitches**, written by someone, or something, that
     never sees a fold or the handbook, and frozen (hashed) before stage 3.
     *Colin decides who writes them.*

### Stage 2: build `d1-bare` (G2)
- **Designer seat** on `claude-sonnet-5-5` (rule 29 budgets: at least 12–16K
  max_tokens). Its spec is **the bare brief list** in Appendix A: the fields
  only, with no craft manner. Every piece of craft enters later as a fold, so
  each one's effect can be credited to it.
- **Pen seat**, with the base ink rules (stage 1.4), the unit brief, adjacent
  units and the variable table. It never sees instruments (studio G3).
- **The per-unit loop:** gates D0–D4, the state and choice ledgers, and the
  promise ledger live.
- **The direction harness** (not craft, so not a fold): Colin's directions are
  passed in verbatim and logged; revisions resume the run's own conversation
  (rule 21); suggestions get an uptake verdict.
- **Gate:** one ~15-knot game end to end that compiles, has zero dead ends and
  reads every variable.

### Stage 3: measure `d1-bare` against `d0` (part of G4)
Run on the dev set, with the instruments that exist: compile and gate pass,
walkers, false-choice per authored choice, state use, and declared vs built
shape. **Replay `d1-bare` once more for the noise floor** (rule 31). This number
is the baseline every fold is judged against.

### Stage 4: the ratchet, `d2…` (G6), one fold at a time
Follow the order in [[outputs/folds/README]]: f001 structure from the pitch;
f002 state written and read; f003 each choice's job and state delta; then, once
the house and judges exist, f004–f006; f007 at C3w. For each fold:
- commit it as a staged patch;
- freeze the probe pitches;
- run, and replay for the floor;
- record the outcome in the vault's fold file, with the repo SHA.

The stop rule is studio F6.

**A new fold idea from Out of Bounds (status: idea):** "a brief isn't finished
until one unit has been played through on paper, with its alternatives, before
any theme work". Its grounding: [[concepts/planning-before-prose]],
[[concepts/core-toy-first]], [[concepts/puzzle-dependency-charts]]. The
motivation came from Colin's human session (round 1 failed as play), which is
allowed under rule 13, but the grounding must come from the literature (rule
11). It will be drafted as f008 when stage 4 reaches it.

### Stage 5: the house and the judges (G3), before f004
- **Personas** with fixed written priorities (Holmgård), behaviour-only reports,
  2–3 showings: [[instruments/the-house]].
- **Judges** blind and pairwise, with length controlled: [[instruments/judges]].
- **Calibration against Colin's cold sessions**
  ([[outputs/instrument-candidates/ic007-judge-and-house-calibration-against-colin]])
  **before** any house or judge number is used to accept a fold. The vault's
  evidence says LLM players are validated only for ranking difficulty, and are
  weakest on exactly the experience-driven players IF depends on
  ([[concepts/llm-playtesters]]).

### Stage 6: the first game-designer twin (on `literary-twin`; C1–C5)
The first twin is chosen from [[outputs/twin-candidates/README]], which checks
each candidate's public-domain corpus.
- **Recommended first: H. G. Wells**, vantage late spring 1914. He has a vast
  public-domain corpus. *Little Wars* is effectively a playtest diary, and
  *Floor Games* adds marble runs. *The Door in the Wall* is the period's portal.
  He is also the ancestor of the 1950s sci-fi lore. His war journalism of
  1914–16 makes a held-out record shaped like Wilde's. Use only early printings:
  the Atlantic Edition (1924–27) has revised texts.
- **Second: H. E. Dudeney**, vantage end of 1917. His later *Strand* puzzles
  (1918–30) are held out, so the benchmark can test whether his puzzle-setting
  craft transfers, not just his biography. His conversational voice is thin.
- **Blocked:** Sam Loyd (his son's work can't yet be separated from his) and
  Elizabeth Magie (too little in her own words).

It is built like Wilde:
1. the corpus and witness pile;
2. the vantage date and temporal boundary;
3. the held-out record;
4. the battery;
5. the fidelity ratchet.

It then consults the Author through the **tier 1 translation** (each ask put in
the twin's own world) and **tier 2 "he plays"** (studio L3). It never gets modern
tuition (tier 4). Before the ablation, pre-register what the twin should improve
(studio L4). After consulting, run the battery to check it is still itself.

### Track P (optional, parallel): instruments for 3D puzzle games
To let the ratchet measure the kind of game Out of Bounds is:
- painted-portal transit in the OutOfBounds shot solver (the first build item
  in all three round-2 conceptions);
- a **puzzle dependency checker** (every hole has at least N verified routes,
  and every key comes before its lock);
- a **route census** (routes found per tester).

Until this exists, the measured Author ratchets on ink, and Out of Bounds
benefits by hand.

## 3. How the vault supports each stage
- **Compile:** turn a fold's "The change" into spec text (strip links and
  frontmatter; check the walls with `tools/lint.py`).
- **Studio-sync** after each milestone: snapshot the repo docs and update
  `studio/`. Any finding that confirms or contradicts a concept page gets a
  `[!studio]` callout.
- **Outcomes:** each measured fold's result goes into its `outputs/folds/` file
  with the SHA. A failed fold is a finding (rule 14).
- **Out of Bounds** continues as a project under the by-hand Author v0. Its
  direction log is human-session evidence for later folds.

## 4. Decisions for Colin
1. **Who writes the held-out pitches?** A person who never sees the handbook, or
   a frozen generator (then the exemplar wall applies)?
2. **Which repo session builds stages 1–2,** and on what budget? The spec's
   estimate for the workshop-sized arc was about $35–40.
3. **The pen's target representation:** raw ink, or storylets that code renders
   to ink (open decision B1)?
4. **Track P now or later?**
5. **The first twin**, once the candidate check lands.

---

## Appendix A: `d1-bare`, the designer spec (draft)

*Fields only: no craft manner, no instrument wording. Each craft practice
enters later as a fold.*

> You are the designer of a choice-based interactive fiction written in ink.
> You receive a pitch and directions from the director, and you return a design
> and notes. For each game, produce:
>
> 1. **Pitch check:** whether the pitch is an existing work, and its source if
>    it adapts one.
> 2. **High concept:** a one-line pitch, the player fantasy, the audience, a
>    length target.
> 3. **Pillars:** up to three.
> 4. **Target aesthetics:** one to three.
> 5. **Structure pattern:** one, by name.
> 6. **State model:** each variable, what sets it, and what reads it.
> 7. **Core loop:** two sentences.
> 8. **Endings:** how many, and what earns each.
> 9. **Pacing plan:** a beat sheet, with an intensity of 0–5 for each beat.
> 10. **Gating:** which beats are gated, and by what.
> 11. **Held-open questions** (if any): each one, and which endings may
>     settle it.
> 12. **Unit briefs:** for each knot, who and where, what the player wants,
>     the choices offered and what each changes in state, which promise it
>     serves, and a target length.
>
> When the director gives a direction, say what you will change. When a draft
> comes back, give notes on it. When findings come back, write revision briefs
> for the units to change.

This is the studio spec's C2 list, condensed. Each element of
[[handbook/the-design-brief]] beyond these bare fields (choose the pattern
against your habit, the state that survives merges, the teach–test–twist
pacing, and so on) is a candidate fold, not part of `d1`.
