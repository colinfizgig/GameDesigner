---
title: Studio mode architecture (the Game Author's spec, as drafted)
type: studio
status: draft
domains: [process, structure, choice, narrative, evaluation, playtesting, llm-authorship]
tags: [studio-mode, seats, design-brief, gates, ledgers, instruments, ratchet, milestones]
sources: ["[[sources/mda-framework]]"]
raw_artifact: ["raw/studio/game-designer-studio@c05c6eb.md"]
repo_sha: c05c6eb
repo_branch: game-designer
repo_doc: docs/experiments/game-designer-studio.md
created: 2026-10-08
updated: 2026-10-08
---

# Studio mode architecture

**What studio mode is.** It is the repo's spec for a *generic* game designer
(the Game Author), built on the workshop's architecture
([[studio/workshop-direction-process]]). The spec's status at `c05c6eb` reads
"DRAFT, decisions 1–4 taken (2026-10-06)". In practice G0 is built, a G1
baseline has been measured, and the designer itself is **not built yet**.

## Part A: the thesis, and why play replaces fidelity

The workshop could measure *fidelity* because there was a real man to be
faithful to. A generic designer has no corpus, so the claim moves to
**quality**. Quality is measurable for games in a way it is not for plays,
because **a game can be executed**: compiled, walked exhaustively, and played
by simulated players.

- **Thesis.** A director/pen pipeline with gates, a live ledger and a playing
  house makes measurably better interactive games than the same frontier
  model given the pitch and a plain prompt. "Measurably" means on held-out
  pitches, with a noise floor, and on instruments the designer never sees.
- **Supporting evidence.** MAGE (2026) found build pass rate
  *anti-correlated* with mechanism correctness. This is the `validateDraft`
  lesson at scale.

## Part B: the medium (decision 1)

- **First target: choice-based IF in ink.** inkjs (MIT) compiles and runs
  headless in Node.
- **Second target, optional (G7):** small abstract or card games in a JS
  rules DSL, scored with GAVEL-style playout metrics.
- **Not a target:** prose-only GDDs. They can only be judged, never played.

## Part C: the seats

| Seat | Who | Job | Model |
|---|---|---|---|
| **Designer** | a **ratcheted spec** (`d0`, `d1`, …), *not* a character package | vets the pitch; writes the design brief; plans structure; briefs each unit; notes on drafts; consults the twins; reads the playtest report and revises | `claude-sonnet-5-5` (Sonnet 5 fallback) |
| **Pen** | not a persona | writes the ink for one unit to its brief | `claude-sonnet-5-5` |
| **Consultants** | twins and Weird Tales natives, in character via `/api/chat`, unchanged | answer the designer's asks in their own world's terms; play; react to the house | local `gemma4:26b` |
| **Instruments** | never a persona | gates, ledgers, bot walkers | deterministic + local |
| **House** | hand-written player types | *play* the compiled game through the ink runtime; report behaviour only | local, 2–3 showings averaged |
| **Judge** | not a persona | per-choice and whole-game rubrics; blind pairwise against baseline | Opus 5, at version boundaries only |

**C1. Why the designer is a spec, not a character.**

- *What the twin machinery is for.* It holds a person steady: anchor, psyche,
  register, temporal boundary. A psyche invented for a designer would be
  decoration that outranks the prompt (rule 8).
- *The precedent* is the scrivener: a non-persona seat with a ratcheted
  spec, kept fold by fold only when a bench improves.
- *It keeps rule 17 trivially true.* Studio code lives in new files only.
- *If a chat-able persona is ever wanted*, it is a thin `kind: "original"`
  package that *consults* studio outputs and never feeds the measured spec.

**C3. What the pen is told:** the unit brief, the design brief, adjacent
accepted units, the variable table, and ink syntax rules. It never sees the
judge rubric or the house personas.

## C2: the design brief (the designer's first artefact)

The brief is condensed from the consensus GDD outline (Part I), keeping only
what an IF game uses:

1. **Pitch vetting.** If the pitch is an existing work, the run stops. An
   adaptation needs a public-domain `--source`.
2. **High concept**: a one-line pitch, the player fantasy, the audience, and
   a target length.
3. **Design pillars (≤3)**, each a sentence the designer can say yes or no
   against.
4. **Target aesthetics.** One to three of MDA's eight
   ([[sources/mda-framework]]), *declared as promises* that the ledger
   audits.
5. **Structure pattern**, named from Ashwell's eight: Time Cave, Gauntlet,
   Branch-and-Bottleneck, Quest, Open Map, Sorting Hat, Floating Modules,
   Loop-and-Grow ([[frameworks/ashwell-choice-patterns]]). Declared, so the
   graph gate can check it.
6. **State model**: the variables or qualities, what writes each and what
   reads each. This is the storylet discipline of content, prerequisites
   and effects ([[concepts/storylets-and-qbn]]).
7. **Core loop in two sentences.** A hard check, taken from
   openagenticgame's one-question gate.
8. **Endings**: how many, and what earns each.
9. **Pacing plan** (Level Design Book, *Pacing*):
   - a beat sheet, and an **intensity graph** giving each beat an intended
     intensity from 0 to 5;
   - rest beats placed on purpose and set pieces named;
   - skill and knowledge beats that follow teach–test–twist
     ([[concepts/pacing-and-intensity]]).
10. **Gating** (Level Design Book, *Gates*): which beats are gated, whether
    hard or soft, and by which key. Every key must be reachable before its
    lock ([[concepts/gating-and-lock-and-key]]).

The designer also produces **unit briefs**, one per knot or storylet. Each
covers who and where, what the player wants, the choices offered and **what
each choice changes in state**, which promise the unit serves, and a target
length. It also writes **notes on drafts** (is the choice real, is the
consequence perceivable, does the beat serve its pillar) and **revision
briefs** after playtests.

## Part D: the gates (per draft, before the designer sees it)

Hard gates send the pen back with spans marked. Advisory gates get one
dedicated redraft and never block.

| Gate | Type | What it checks |
|---|---|---|
| **D0** `validateDraft` | first, hard | non-empty, a minimum length, at least one choice or divert; also truncation checks (unbalanced `{}` or `[]`, a last line that neither diverts nor offers a choice). Every later gate passes vacuously on nothing |
| **D1** compile | hard | inkjs errors and warnings. Weaker than it looks (see [[studio/d0-baseline-findings]]) |
| **D2** continuity | hard | names, variables and facts match the brief and the banked units. The workshop's stemmed matching is *copied*, not imported |
| **D3** plagiarism | hard | any 8-gram shared with an adaptation source or a public-domain reference corpus |
| **D4** graph | hard on errors, advisory on shape | *hard*: a dead end that isn't an ending, or an unreachable knot. *Advisory*: distance from the declared Ashwell pattern. **A declared Branch-and-Bottleneck that carries no state through its bottlenecks is hard** |

### D5: the ledgers, live across the whole build

- **Promise ledger**: the workshop mechanism, extended to the target
  aesthetics. For example, a game promising *discovery* whose Act II has
  offered no discovery beat gets the question: where does it land, or do
  you strike it? ([[concepts/promise-and-payoff]])
- **State ledger**: every variable written by some unit and read by a later
  one. *Written-never-read* is a choice that silently doesn't matter.
  *Read-never-written* is unreachable content.
- **Choice ledger**: the state delta each choice causes. It feeds the
  false-choice detector ([[concepts/meaningful-choice]]).
- **Pacing ledger**: the declared intensity graph against what was banked.
  The designer rates each unit and the house reports intensity as *felt*.
- **Lock-and-key ledger**: a lock with no reachable key is hard; a key with
  no lock is a broken promise.
- **Ambiguity ledger** (weird pitches, L2b): no path resolves a held-open
  question except at an ending the brief permits. A resolution anywhere else
  is a hard fail.

## Part E: the instruments

| | Instrument | Measures | Status at c05c6eb |
|---|---|---|---|
| **E1** | **Bot walkers** | *Exhaustive explorer* (bounded): reachable knots and endings, ending distribution, shortest and longest path. *Random walker* ×N: playthrough length, choices, endings under naive play. **False-choice rate**: options reaching identical state *and* text within k steps. **Agency**: share of choice points with more than one option. **State utilisation** | explorer, random walker, agency and state utilisation **built** (`walk.js`, `state.js`). A false-choice detector exists, but **choice quality is not reported**: per-situation rates were incomparable (16 to 19,000 situations per game). Next step: score each *authored* choice |
| **E2** | Playout metrics (G7) | GAVEL: balance, decisiveness, completion, agency, coverage, strategic depth (floored harmonic mean); Browne's drama and lead change; RAPP skill gap | not built |
| **E3** | **The house** | persona players (see every door; play for one character; play to win; tired skimmer; against the author) play turn by turn and keep a behavioural log. **Quit point** is the strongest signal; felt intensity per beat. Blind protocol: observe first, debrief second; a player's *suggestion* is a symptom, never the fix | not built |
| **E4** | Judges | **per-choice rubric** (Church's intention; Meier's no-dominant-option tradeoff; distinct options, perceivable consequence, expressive of character); **whole-game rubric** (each declared aesthetic delivered, ludonarrative fit, GameFlow headings rewritten); **blind pairwise against `d0`** | not built |
| **E5** | Human sessions | Colin plays each version cold, as a player who wants something, and files verdicts by hand (rule 13) | not started |

The rubric's concepts live on the instrument side of this vault
(`instruments/`). They must never be compiled into `handbook/`: the Goodhart
wall, CLAUDE.md §2.

## Part F: the claim, the baseline and the ratchet

1. **Baseline `d0`**: the same frontier model as the designer, given the pitch
   and "write a complete ink game". It is measured identically. Its prompt
   (`d0.js`, version `d0.1`) is deliberately bare and **never tuned toward
   the instruments**. The single formal request, tagging each ending, is
   there only so the walker can name endings.
2. **Pipeline `dN`**: the full studio.
3. **Pitch sets**: a *development* set, and a *held-out* set frozen **before
   the first fold** and never shown to a human while folding.
4. **Designer folds**: one fold, then measure. Each fold is grounded in a
   *design-literature concept* (cited in the commit), never in a judge's
   phrasing. This is where the vault's `outputs/folds/` feed in.
5. **Noise floor before any before/after claim** (rule 31): replay the
   unchanged version on the held-out set once more.
6. **Stop rule, stated in advance.** A fold must beat the noise floor on at
   least one of {false-choice rate, house quit depth, per-choice rubric,
   pairwise against baseline}, with no regression on the others.

**Reading passes** work as in the workshop: findings go to the designer *in
the run's own conversation*, the pen rewrites only the named units, and
versions sit side by side (`game-v1.ink`, `game-v2.ink`).

## Part G: the integrity rules

1. Generated games never become exemplars.
2. Copyright: concepts and names only. Open sources are listed (Schreiber CC
   BY, *Creating Games* CC BY 4.0, GAVEL, OpenGame-Bench, the artsybarrels
   template; Level Design Book CC BY-NC-SA, used as concepts only).
3. The designer never sees the instruments' wording.
4. Every output carries a provenance header.
5. Output goes in gitignored `data/studio/`, and `studio-guard.mjs` checks it.
6. Report what the run says.

These are expanded in [[studio/integrity-rules-for-the-author]].

## Part H and L6: milestones, and which are done

| M | Deliverable | Gate | Status |
|---|---|---|---|
| **G0** | inkjs headless compile, run and choose; `validateDraft` + compile gate; `data/studio/` layout, provenance, guard | a 5-knot file compiles and is walked exhaustively; an empty draft is rejected before the compiler | **DONE** (2026-10-06; 23 checks pass) |
| **G1** | bot walkers + graph gate; baseline `d0` on 3 dev pitches | walker stats for `d0`, whatever they say | **Substantially done**: walker stats reported for Sonnet `d0` plus local arms and a compile-repair side experiment. Per-authored-choice quality still owed |
| G2 | designer `d1` + pen + per-unit loop + state and choice ledgers; one ~15-knot game | compiles, zero dead ends, every variable read, promise ledger live | not started (next) |
| G3 | the house (2–3 showings) + per-choice and whole-game judges | house report on `d0` and `d1`, test-retest on one | not started |
| G4 | freeze the held-out pitches; pairwise `d0` against `d1`; noise floor | the headline number, inside or outside the floor | not started |
| G5 | reading pass → v2 | v2 against v1 on every instrument | not started |
| G6 | designer ratchet `d2…` on dev, measured on held-out | stop rule F6 | not started |
| G7 *(opt.)* | mechanical games: rules DSL + GAVEL | same claim, second medium | not started |
| G8 *(opt.)* | Twee/SugarCube export; human sessions on Colin's Narratives site | Colin plays it | not started |
| C1 | translator + consult step; Shakespeare on one dev game; uptake ledger | consult turns in register; every suggestion has an uptake verdict | not started |
| C2 | "he plays": ink runtime → period-framed turns | a twin completes a playthrough in character | not started |
| C3 | Evelyn, Pepys and Wilde groundings verified | groundings found, or the twin is dropped | not started |
| C3w | Elias and Clara: world-framed translator, ending detection, ambiguity ledger live | `ho-` probes before and after, no drift; no held-open question resolved off-ending | not started |
| C4 | panel ablation on held-out, predictions pre-registered | numbers reported whatever they say | not started |
| C5 | battery on every consulted twin | no closed class reopens | not started |

The C-milestones sit **between G3 and G6**, because the house must exist
first.

**Code at c05c6eb.**
- `server/lib/studio/`: `ink.js`, `validate.js`, `walk.js`, `state.js`,
  `graph.js`, `analyse.js`, `files.js`, `d0.js`, `frontier.js`, `local.js`.
  `frontier.js` reads `stop_reason`, sends no refusal fallback, and keeps
  adaptive thinking. `local.js` warms the model and reports `done_reason`.
- `scripts/`: `studio-g0.mjs`, `studio-g1-check.mjs`, `studio-d0.mjs`,
  `studio-repair.mjs` (repair note `r0.1`), `studio-repair-rescore.mjs`,
  `studio-guard.mjs`.
- Fixtures: `scripts/studio-fixtures/` (`choices`, `dangling`, `dead-end`,
  `lighthouse`, `orphan`).
- Dev pitches: `scripts/studio/pitches/dev/` (`dead-letter-office`,
  `lost-links`, `mirror-halls`).

## Part L in brief: the consultants

- **Purpose.** Twins and the Weird Tales natives join as consultants (the
  reason for the branch). Studio mode asks whether their craft *transfers*.
- **The rule.** A consultant is a pure consumer of `/api/chat`: nothing
  written back, nothing under `characters/` touched.
- **Bootstrapping tiers.**
  - Tier 1: a translator recasts each ask in the consultant's world, from a
    *wanting role*.
  - Tier 2: harness capabilities: he plays, he reads the house rendered in
    his terms, and he remembers by resuming his consult conversation.
  - Tier 3: genuine pre-boundary knowledge folded on `literary-twin` only.
  - Tier 3o: for the originals, genuine public-domain period material only.
  - Tier 4: modern tuition. *Not recommended*: it breaks the temporal
    boundary and turns the twin into a costume.
- **Measurement.** Ablation (with and without the panel, pre-registered per
  consultant), dramaturgy-in-register, the battery after, and an **uptake
  ledger**.

See [[studio/weird-tales-consultants]].

## Cost and budgets (Part H)

- The estimate is comparable to the workshop arc ($35–40). The frontier
  spend is the designer and the pen; walkers are free; the house runs local;
  judges run only at version boundaries.
- Rule 29 floors: ≥12,000 `max_tokens` for the designer and pen, ≥6,000 for
  small-JSON judges.
- A *whole game in one reply* needed up to 128K (G1).

See also: [[studio/d0-baseline-findings]],
[[studio/open-decisions-and-next-steps]].
