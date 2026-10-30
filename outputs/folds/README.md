---
title: Fold candidates (README)
type: meta
status: draft
domains: [process, llm-authorship]
tags: [folds, ratchet, d1, G2, G6]
created: 2026-10-08
updated: 2026-10-29
---

# Fold candidates

## What a fold is

A fold is **one proposed change** to the Game Author's designer spec (or the
pen spec) in the Ships of Thespis studio (`game-designer` branch,
`docs/experiments/game-designer-studio.md`, read at `c05c6eb`). The vault
never writes to the repo. Colin carries a fold across by hand, applies it on
its own, bumps the spec version, and measures it against the previous version
and the bare-prompt `d0` baseline, with a noise floor.

Each file follows CLAUDE.md §5:

- **The change**: the wanted manner, written as it would read in the spec.
  **This is the only part that goes into the spec.** It holds no quotes, no
  instrument or rubric wording, and no examples of unwanted text.
- **Grounding**: the concepts and sources behind it, with evidence grades.
  This goes in the commit message (rule 11), never in the spec.
- **Prediction**: pre-registered. Which studio instrument should move, which
  way, and what counts as failure. It names instruments, so it stays out of
  the spec (studio rule G3).
- **Risks**: what the change could plant, and what it could regress.
- **Outcome**: empty until the repo measures it; then filled in with the repo
  SHA, the version, and the numbers against the noise floor.

Status runs `idea → proposed → accepted → applied → measured`, or
`rejected`. All seven below are `proposed`.

## Recommended order

| # | Fold | Target | Primary instrument | First measurable |
|---|---|---|---|---|
| 1 | [[outputs/folds/f001-structure-from-the-pitch]] | designer | graph gate (first-pass hard failures; declared vs built pattern; spread across pitches) | G2, $0 |
| 2 | [[outputs/folds/f002-state-written-then-read]] | designer | state ledger; state utilisation; lock-and-key ledger | G2, $0 |
| 3 | [[outputs/folds/f003-choice-job-and-delta]] | designer | choice ledger; false-choice rate per authored choice | G2, once the G1-remainder score exists |
| 4 | [[outputs/folds/f004-answer-every-choice]] | both | per-choice rubric; house quit depth (false-choice rate moves by construction and does not count) | G3 |
| 5 | [[outputs/folds/f005-intensity-curve-with-rests]] | designer | pacing ledger (declared vs felt); house quit depth | G3 |
| 6 | [[outputs/folds/f006-dilemmas-from-state-pressure]] | designer | per-choice rubric on dilemma beats; end-state spread | G3, on a pitch with a hard choice |
| 7 | [[outputs/folds/f007-declared-ambiguity-mode]] | both | ambiguity ledger | C3w |

**Why this order.**

1. **Measurability first.** f001–f003 move instruments that exist now (the
   graph gate, `state.js`, the walkers) at $0. f004–f006 need the house and
   the per-choice judge (G3). f007 needs the ambiguity ledger and a judge
   validated against Colin's calls (C3w).
2. **f001 leads** because the strongest structural d0 finding is a
   pitch-independent shape (hub / Open Map in 8 of 8 walkable games), and
   the best-graded evidence in the set (MAGE's behaviour-level plan, [E])
   supports planning the structure before prose. It also gives the later
   folds a map to work on.
3. **Dependencies.** f002's state model gives f003's choices names to write
   to. f003 declares the kernel choices before f004 adds answers, so answers
   cannot quietly stand in for forks. f006 can pull structure toward loops,
   so it comes after f001 has been measured.
4. **Confounds with the consultants.** f005 overlaps Shakespeare's
   pre-registered prediction (the declared-versus-felt gap flattens) and f007
   overlaps Elias's. Whichever is in the spec when the C4 ablation runs must
   be named in that pre-registration.

## Before f001: three prerequisites

- **Build `d1` with the C2 brief fields as a bare list** (pattern named,
  state model, unit briefs with state changes, pacing plan, gating), with no
  craft manner. Then f001 is the step `d1 → d2`, and its effect can be
  credited to it. The alternative, making f001 part of `d1` itself, measures
  it only against `d0`, together with the whole pipeline.
- **Score structure by distance to each pattern**, not first match. The
  graph reader tests cycle-plus-hub first, which may inflate the d0
  house-style finding and would hide f001's effect.
- **Add one non-wayfinding dev pitch** (a drama or a gauntlet; ideally one
  with a hard choice, for f006). All three current dev pitches are "lost,
  find the way home". This is a dev-set change; the held-out set is
  untouched.

**Not drafted as a fold:** the ink craft rules G0 found (end every knot in a
divert, a choice or an ending; keep choices sticky at hubs the player
returns to). They belong in the pen's base ink rules (C3) before `d1` is
measured. As a fold, they would confound the graph-gate number for every
design fold after them.

## Before carrying any fold across

Ask the four questions from [[studio/integrity-rules-for-the-author]]:

1. Does **The change** name an unwanted behaviour (rule 7)?
2. Does it echo any instrument's wording (G3)?
3. Does it cite a generated game as evidence of good practice (G1)?
4. Is its grounding a concept page rather than a held-out miss (rule 1)?

Any "yes" on 1–3, or "no" on 4, blocks it.

## Repo rules that bind every fold

- **Rule 7: write the wanted manner, never quote the unwanted one.** A rule
  that names a behaviour plants it. Shakespeare v1.1 regressed (not-him rate
  21% → 30%) when a prohibition reproduced the very thing it forbade. Every
  "The change" section here describes what the Author does.
- **Rule 10: one fold at a time, then measure.** Bump the version, commit the
  measured version, and never fold and re-measure in one step. f004 and f007
  touch two specs, but each is one idea and one version bump.
- **Rule 11: ground every fold in a citable record, and say which in the
  commit.** In the studio that means a design-literature concept, never a
  judge's phrasing (studio F4). The Grounding section is that record.
- **Rule 31: a before/after claim needs a fold fixed in advance and a noise
  floor.** Commit the fold as a staged patch before the benchmark runs,
  freeze the pitches, and replay the unchanged version for test-retest. A
  delta smaller than the floor is a direction, not a finding. The studio's
  stop rule (F6): a fold must beat the floor on at least one of false-choice
  rate, house quit depth, per-choice rubric or pairwise vs baseline, with no
  regression on the others.

See also: [[studio/d0-baseline-findings]],
[[studio/open-decisions-and-next-steps]],
[[studio/studio-mode-architecture]].

## After the first ratchet (added 2026-10-27)

f008 was a declared batch and is applied. From f009 on, folds go in one at a time. Each is drafted from
[[synthesis/prediction-puzzles-and-story-2026-10-27]], which was grounded by the research pass of 27 October.

| # | Fold | Target | Status | Measured by |
|---|---|---|---|---|
| 9 | [[outputs/folds/f009-rule-ladder]] | the Studio's stages and skins | measured 2026-10-29: partly confirmed | a toy or paper gate played to a fourth pass (ic010 Part B measures) |
| 10 | [[outputs/folds/f010-priors-step]] | the Studio's stages and skins | proposed | [[outputs/instrument-candidates/ic011-call-it-probe]] |
| 11 | [[outputs/folds/f011-people-as-rule-systems]] | the Studio's stages and skins | proposed | ic010 Part B's care measure, per day log |
| 12 | [[outputs/folds/f012-novum-ledger]] | the Studio's stages and skins | idea (waits for a speculative pitch) | the critic's count of late laws; a sameness check |
| 13 | [[outputs/folds/f013-find-the-way-in-by-play]] | the Studio's stages and skins | applied 2026-10-29; ic014 parked (see f014) | a new pre-registration (ic014): ic012's opening measures on Out of Bounds run A, and on a held-out pitch written twice blind, with and without the fold |
| 14 | [[outputs/folds/f014-pitch-workshop]] | a new stage (W) and seat (scout), declared batch | applied 2026-10-29 for the Out of Bounds trial | Colin's judgement of the counter-pitches; whether the workshop names what Out of Bounds later paid for in play |

The suggested order is f009 first, because it answers the nugget toy's main gap and the rethink's paper gates can
measure it. f011 comes next, then f010 once ic011 exists.
