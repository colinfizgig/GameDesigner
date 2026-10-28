---
title: Walker metrics
type: instrument
status: draft
domains: [structure, choice, evaluation, playtesting]
operationalises: ["[[concepts/meaningful-choice]]", "[[concepts/false-choice]]", "[[concepts/agency]]", "[[concepts/state-tracking]]", "[[concepts/gating-and-lock-and-key]]", "[[concepts/quit-points-and-drop-off]]", "[[concepts/compile-vs-correctness]]", "[[concepts/consistency-and-state-errors]]", "[[concepts/critical-path]]"]
studio_status: partial
tags: [E1, bot-walker, reachability, dead-end, strand, false-choice, state-ledger, run-length, survival, hazard, skill-gap, rapp, ludi, omission, manner-of-play]
sources: ["[[sources/nielsen-2015-rapp]]", "[[sources/browne-2012-ludi-evolutionary-game-design]]", "[[sources/todd-2024-gavel]]", "[[sources/fendt-2012-illusion-of-agency]]", "[[sources/bauckhage-2012-player-interest-lifetimes]]", "[[sources/xiao-yang-2024-llm-difficulty-testers]]", "[[sources/ashwell-2015-standard-patterns]]", "[[sources/liu-tatar-2026-mage]]", "[[sources/yang-2024-holodeck]]", "[[sources/weissenberger-2004-postal-2-review]]", "[[sources/rose-2013-stanley-parable-behind-the-scenes]]", "[[sources/pope-2012-2013-papers-please-devlog]]", "[[sources/caroux-pujol-2023-meta-analysis-design-choices]]", "[[sources/smith-whitehead-2010-expressive-range]]"]
compiled_from: ["[[concepts/meaningful-choice]]", "[[concepts/false-choice]]", "[[concepts/agency]]", "[[concepts/state-tracking]]", "[[concepts/gating-and-lock-and-key]]", "[[concepts/quit-points-and-drop-off]]", "[[concepts/compile-vs-correctness]]", "[[concepts/generate-and-test]]", "[[frameworks/gavel-metrics]]", "[[frameworks/ashwell-choice-patterns]]", "[[studio/d0-baseline-findings]]", "[[concepts/ludonarrative-fit]]", "[[concepts/render-and-inspect]]", "[[concepts/expressive-range]]"]
created: 2026-10-08
updated: 2026-10-28
---

# Walker metrics (E1)

> [!warning] Instrument side only
> Nothing on this page (thresholds, metric definitions, walker policies) goes
> into `handbook/` or the designer or pen seat. Repair notes may carry *located
> failures* ("dead end at knot X"); they never carry a metric's definition or
> band (CLAUDE.md §2; studio Part G rule 3).

**What it observes.** The compiled ink game as a machine: what can be reached,
where play gets stuck, which choices change anything, which state is used, and
how long runs last under different ways of choosing. **How.** Deterministic
walkers over the inkjs runtime (exhaustive, random, fixed-policy), plus two
proposed goal-directed walkers. $0 except the optional LLM reader walker. In
the cost-ordered cascade the walkers sit after compile and the graph gate and
before the house and judges ([[concepts/generate-and-test]]).
**Grain.** Structure and consequence, not experience. Walker numbers never
stand alone: pair each with house behaviour ([[instruments/the-house]]),
because structure and experience can point opposite ways
([[studio/lessons-from-the-witness-loop]] §2). (Ink only: spatial builds have
their own ladder, observed by looking from the player's position;
[[concepts/render-and-inspect]].)

## Status at c05c6eb

| Component | Status | Note |
|---|---|---|
| Exhaustive explorer (bounded, 150,000 states, visit counts capped at 3) | **built** | 7 of 8 G1 walks hit the bound: counts are lower bounds |
| Random walker ×N | **built** | found a 95% strand and an 11% strand no compiler reported |
| "Agency" (share of choice points with >1 option) | **built** | a structural count; see the rename candidate |
| State utilisation | **built** | `state.js` |
| False-choice detector (same state *and* text within k steps) | built, **not reported** | per-situation denominators ran 16 to 19,000 |
| Choice ledger, state ledger, lock-and-key ledger | specced (D5), not built | G2 |
| Per-authored-choice four-way classification | candidate | [[outputs/instrument-candidates/ic005-acknowledgement-vs-branching-probe]] |
| Baseline walkers (first-option, informed, oracle) and skill gap | candidate | [[outputs/instrument-candidates/ic003-baseline-walker-skill-gap]] |
| Run-length survival and hazard | candidate | [[outputs/instrument-candidates/ic004-quit-hazard-analysis]] |
| Option availability (renamed from "agency") | candidate | [[outputs/instrument-candidates/ic001-split-agency]] |

## The metrics

### 1. The correctness ladder (report rung by rung)

Non-empty (`validateDraft`) → compiles without errors → compiles without
warnings → starts (a top-level divert exists) → no dead ends → every knot
reachable → every declared variable written and read → every declared ending
reachable → design measures.

- Report each rung's pass count, never one pass rate. Compile pass is nearly
  meaningless on its own: 8/9 Sonnet d0 games compiled, 6/9 passed the graph
  gate, and one compiling game stranded 95% of random runs
  ([[studio/d0-baseline-findings]] §2). In MAGE the build pass rate moved
  against mechanism correctness [E], though part of the size of that inversion
  comes from how empty win paths were scored
  ([[sources/liu-tatar-2026-mage]], pp. 2, 7).
- Every script that counts successes runs `validateDraft` first: an empty reply
  compiles (rule 19's trap, met twice).
- Beside every repair or gate result, report **size kept**, so a fix by
  deletion shows ([[concepts/proxy-scoring-and-gaming-the-system]]).
- **Declared against present.** Diff the source's inventory (knots, endings,
  variables, locks and keys) against what the brief declares. A declared item
  missing from the source is an omission, a different failure from one present
  but never reached, and a clean ladder can hide it: a 3D layout solver kept
  its scenes valid by quietly dropping what would not fit [E]
  ([[concepts/compile-vs-correctness]]).
- Located failures returned to the repair seat are kept in a repair ledger
  (failure class, verified fix) carried into the next repair note.
- A structure-first fold may lower first-pass compile while raising every later
  rung; the concept page asks that any such fold pre-register this as the
  expected price ([[concepts/compile-vs-correctness]]).

### 2. Reachability and walk completeness

- Reachable knots / authored knots; reachable endings / declared endings.
- Always report **exhaustive: yes or no**, states visited, and the visit-count
  cap. A cap of 3 can hide content reached only on a fourth visit; a bounded
  walk's counts are lower limits ([[concepts/state-tracking]]).
- An ending reached by neither the bounded walk nor N random runs is
  *unconfirmed*, not unreachable, until a targeted search (the oracle walker
  below) settles it.

### 3. Strands, dead ends and loops (structural quit points)

Classify every non-ending terminal of a run:

| Terminal | What it is | Typical cause in ink |
|---|---|---|
| **dead end** | the runtime runs out of content with no choice and no divert | knot without a terminating divert (a warning to the compiler) |
| **exhaustion** | choices existed but are all used up | once-only `*` choices at a re-enterable hub |
| **loop** | the run hits the step cap without terminating | a cycle with no exit under that policy |

Report the share of runs ending in each, and **where** (choice depth and
knot). This is the structural half of the quit point; the house adds the
voluntary half ([[concepts/quit-points-and-drop-off]]).

### 4. Ending distribution

Per walker policy: the share of runs reaching each ending. Under random play
the G1 pitches' promised ending was rare (2–9%). Rare is readable only
against the brief's declared conditions for each ending: *earned* (reachable
by attentive play, rare by chance) versus *hidden* (rare under any play). The
baseline walkers below are what separate the two. Where the brief declares
endings open in any order with no steering, read the informed walker's
distribution against that claim: makers who meant not to steer were still
felt to nudge (one interview, [P];
[[sources/rose-2013-stanley-parable-behind-the-scenes|Rose 2013]]). Whether
players *feel* steered is the house's question, not the walker's.

### 5. Choice consequence, per authored choice

- **Denominator: authored choices** (knot plus choice index), each weighted
  once. Never memory states: G1's per-situation rates ran from 16 to 19,000
  situations per game and could not be compared
  ([[studio/d0-baseline-findings]] §6).
- Report several definitions of "matters" side by side, never blended
  ([[concepts/meaningful-choice]]): state delta; reachable-set delta (which
  knots or endings remain reachable); text difference within k steps.
- Classify each authored choice into four counts: **silent** (no text or state
  difference), **acknowledged** (text answers the option, no lasting state),
  **called back** (state written and read later in text, structure merges),
  **branching** (different knots or endings). Fendt et al. found players rate
  acknowledged convergence close to real branching on most agency items, but
  not on the counterfactual belief [E] ([[concepts/false-choice]]). The four
  counts keep that distinction visible. Keep called back apart from branching
  in particular: only Fendt's branching version called back, so part of its
  advantage may be remembering, not branching ([[concepts/state-tracking]],
  [S] reading of the design).
- **Payoff parity.** For choices the brief frames as moral, compare what each
  option pays in state; near-parity is flagged, since the choice's weight must
  then come from elsewhere ([[concepts/false-choice]];
  [[concepts/ludonarrative-fit]]).
- Report the share of authored choices any walk actually reached; an
  unreached choice has no class.

### 6. Option availability (currently "agency")

The share of choice points, as presented at runtime after conditions, with
more than one option. Label it a structural count. A game can score 1.0 while
every option converges silently, so it is a precondition for felt agency, not
a measure of it ([[concepts/agency]]).

### 7. State use (the state ledger, computed)

- Per variable: writes, reads; flag written-never-read (a choice that silently
  does not matter), read-never-written (unreachable content), read before any
  write on some path.
- Single-stat dominance: one variable tested in most conditions.
- **Early lock-in** (thin grounding, [S]): the share of later tests whose
  outcome is already fixed by a stat's value at an early depth, a sign that
  early advantage decides the rest ([[concepts/state-tracking]]).
- Memory index: the count of conditionals on visit counts or flags, per knot.
- **Recaps that track.** For passages that sum up past play, compare their
  text across runs that reached them with different state. A recap identical
  under different histories was written from the script, not the player's
  deeds (one review, [P]; [[concepts/state-tracking]]).
- **Carried through each bottleneck**: variables set before a merge and read
  after it. A declared Branch-and-Bottleneck carrying none is a hard D4 fail
  already ([[frameworks/ashwell-choice-patterns]]).
- Unused components (after GAVEL): declared `VAR`s, `LIST` items and knots
  that no walk touches ([[frameworks/gavel-metrics]]).

### 8. Locks and keys

In walked traces: is each lock met before its key? Locks with no reachable
key (hard); keys never used on any lock (a broken promise); each condition
classed hard, soft or hidden, with the share of runs passing it. Flag soft
gates nobody passes and hidden ones nobody finds
([[concepts/gating-and-lock-and-key]]).

### 9. State–text contradiction audit

Text reached under variable values that contradict it (a character addressed
after their death flag is set). Needs the brief's state model to say which
facts each variable carries; detection is then a walk
([[concepts/consistency-and-state-errors]]). Candidate, after the state ledger
exists.

### 10. Coverage per run, and per manner of play

Share of authored passages one playthrough sees, under each policy. A
Time Cave expects low coverage per run; a Gauntlet high
([[frameworks/ashwell-choice-patterns]]). Read against the declared pattern.

Where the brief allows several manners of play (restraint as well as force,
say), run a fixed-policy walker per manner and count the content and
callbacks only that manner reaches. A manner the game permits but never
answers collapses into the others' route: possible is not answered (one
review, [P]; [[concepts/false-choice]]).

### 11. Run-length distributions, survival and hazard

LUDI's length filter alone rejected over 95% of evolved board games with few
false positives [E] ([[sources/browne-2012-ludi-evolutionary-game-design|Browne 2012]],
pp. 6–7). For ink:

- Per policy, the distribution of choices made before the run terminates,
  split by terminal type (ending, dead end, exhaustion, loop).
- Very short runs flag dead ends; step-cap hits flag loops; a bimodal
  distribution flags a trap that catches a fixed share of players.
- Treat runs as **survival data over choice depth**: S(d) is the share of runs
  still going after d choices; the discrete hazard h(d) is the share of runs
  that terminate at d among those that reached d. Endings and strands are
  competing risks: report the hazard of *stranding* separately from the
  hazard of *ending*. A strand hazard spike at one depth or knot is a
  located structural quit point. See
  [[outputs/instrument-candidates/ic004-quit-hazard-analysis]], which applies
  the same analysis to house runs.

### 12. Baseline walkers and the skill gap (RAPP for IF)

RAPP judged a game by how far strong agents out-play weak ones: a clear gap
on designed games, little on random ones [E]
([[sources/nielsen-2015-rapp|Nielsen et al. 2015]], pp. 8–11). IF has no
"do nothing" move, so the ladder becomes:

| Walker | Chooses by | Stands for |
|---|---|---|
| **first-option** | always the first offered option (and a **last-option** twin to expose position effects) | no attention at all |
| **random** | uniform among offered options | attention without understanding |
| **informed** | a reader that sees only the rendered text and choices and is given the goal a player would know from the pitch's blurb; no graph access | attentive play |
| **oracle** | full graph and state access; searches for the declared target ending | the game's controllability ceiling |

Two gaps, on any declared goal (promised ending reached, a character kept
alive, a resource kept):

- **oracle − random: consequence.** Can choices reach the goal at all, and how
  much do they move it? Near zero means choices do not steer.
- **informed − random: legibility.** Can a reader who attends to the text
  steer? A large consequence gap with a small legibility gap means choices
  matter but blindly (Mawhorter's blind choice; [[concepts/player-intention]]).
- First-option ≈ random ≈ informed on every goal suggests cosmetic choices.
- **Foreclosure points** (oracle by-product, $0): choice points at which some
  option makes a declared ending unreachable. Count them and where they sit;
  a foreclosure with no prior signal is a blind choice at its sharpest. Note
  too where one option forecloses and another keeps the way open: uneven
  reversibility is a feature of the choice worth recording, not a fault (one
  game's devlog, [P]; [[concepts/meaningful-choice]]).

A mood piece may intend a small gap. The expected gap is set **per project, in
the brief's instrument record, before measuring** ([[concepts/meaningful-choice]]),
never inferred after.

## Noise and validity

- **Deterministic metrics have no test-retest noise, but their discovery
  depends on how hard the walker looks.** A harder walker raises failure
  counts; a rising strand rate after a walker upgrade is discovery, not
  regression ([[studio/lessons-from-the-witness-loop]] §2). Never compare
  across walker versions.
- **Random-walker rates are binomial.** Report N and an interval: at
  N = 2,000 a 5% strand rate carries roughly ±1 percentage point (95%).
- **The informed walker is an LLM and is stochastic.** Run it several times,
  report the spread, and fix its prompt and model before the first fold. LLM
  agents' *relative* difficulty tracked humans in Wordle and Slay the Spire
  (r = 0.87 for GPT-4 with reasoning in Slay the Spire Act 1) [E], but no one
  has validated an LLM reader steering IF; and a stronger player is not a more
  human one ([[sources/xiao-yang-2024-llm-difficulty-testers|Xiao & Yang 2024]],
  pp. 5, 10).
- **Most plausible metrics do not track taste.** 17 of LUDI's 57 aesthetic
  measures matched human rankings [E]. Walker metrics are flaw detectors and
  structural descriptors, not quality scores; any new one needs calibration
  against house or human verdicts before it enters a stop rule. Branching
  counts in particular have no enjoyment evidence behind them: only 4 of 70
  enjoyment experiments manipulated narrative, and none were pooled [M]
  ([[sources/caroux-pujol-2023-meta-analysis-design-choices|Caroux & Pujol 2023]],
  pp. 11–12).
- **Ledgers can be met by subtraction.** Deleting a variable clears
  written-never-read; collapsing a choice clears false choice. Size kept,
  choice count and variable count are reported beside every ledger result
  ([[studio/lessons-from-the-witness-loop]] §6).
- **A gate narrows what survives.** Where walker results select or reject
  drafts, compare the spread of structural descriptors (pattern, branching,
  ending count, length) across drafts before and after the gate; one
  selector in a level generator collapsed its range while another kept it [E]
  ([[concepts/expressive-range]]).
- **Walkability is a design constraint**: every variable multiplies the state
  space. Bounded walks on 40-knot games are lower bounds; the per-unit loop
  (G2) is the fix ([[studio/d0-baseline-findings]] §2).

## Concepts operationalised

[[concepts/meaningful-choice]] (consequence definitions, skill gap) ·
[[concepts/false-choice]] (four-way classification, first-option baseline, manner coverage) ·
[[concepts/agency]] (option availability, labelled as structural) ·
[[concepts/state-tracking]] (state ledger, recaps) ·
[[concepts/gating-and-lock-and-key]] (lock order) ·
[[concepts/quit-points-and-drop-off]] (strands, run-length survival) ·
[[concepts/compile-vs-correctness]] (the ladder, declared against present) ·
[[concepts/consistency-and-state-errors]] (contradiction audit) ·
[[concepts/critical-path]] (ending distribution by policy)
