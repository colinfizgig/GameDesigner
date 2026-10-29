---
title: Structure and expressive range
type: instrument
status: draft
domains: [structure, evaluation, llm-authorship]
operationalises: ["[[concepts/branching-structure]]", "[[concepts/expressive-range]]", "[[concepts/homogenisation-and-house-style]]", "[[frameworks/ashwell-choice-patterns]]", "[[concepts/state-tracking]]"]
studio_status: partial
tags: [D4, graph-gate, pattern-classifier, declared-vs-realised, expressive-range, house-style, pitch-set, graph-js, stance-contrast, monoculture]
sources: ["[[sources/ashwell-2015-standard-patterns]]", "[[sources/smith-whitehead-2010-expressive-range]]", "[[sources/anderson-2024-homogenization-creative-ideation]]", "[[sources/wenger-kenett-2025-creative-homogeneity]]", "[[sources/li-2025-cardiverse]]", "[[sources/todd-2024-gavel]]", "[[sources/level-design-book]]", "[[sources/aarseth-2012-narrative-theory-of-games]]", "[[sources/kim-2025-correlated-errors-llms]]", "[[sources/jiang-2026-opengame]]", "[[sources/macklin-sharp-2016-design-values]]", "[[sources/huang-2025-what-if]]", "[[sources/rose-2013-stanley-parable-behind-the-scenes]]", "[[sources/lu-2026-narrative-and-sdt]]"]
compiled_from: ["[[concepts/branching-structure]]", "[[concepts/expressive-range]]", "[[concepts/homogenisation-and-house-style]]", "[[frameworks/ashwell-choice-patterns]]", "[[studio/d0-baseline-findings]]", "[[studio/open-decisions-and-next-steps]]", "[[studio/lessons-from-the-witness-loop]]", "[[concepts/independence-of-judges]]"]
created: 2026-10-08
updated: 2026-10-29
---

# Structure and expressive range

> [!warning] Instrument side only
> The Author is asked (handbook side) to *declare* a pattern and justify it
> against the pitch. The pattern prototypes, the distance measure and any
> threshold on it live here and never reach the designer or pen.

**What it observes.** Two things at two grains. *Per game:* the shape the
built graph actually has, and how far it sits from the shape the brief
declared. *Per body of work:* the spread of shapes and other emergent
properties across pitches, samples, spec versions, stances and models, which
is where a house style shows. **How.** Static analysis of the compiled knot graph
(the D4 graph gate's reader, `graph.js`), walker statistics
([[instruments/walker-metrics]]), and expressive-range plots over many
games. $0 per game once games exist; the cost is in generating enough games.

## Status at c05c6eb

| Component | Status |
|---|---|
| D4 hard errors: dead end that is not an ending; unreachable knot | **built** |
| D4 advisory: distance from declared Ashwell pattern | specced; the reader gives a **first-match label**, not a distance |
| D4 hard: declared Branch-and-Bottleneck carrying no state through bottlenecks | specced |
| Order-independent distance to every pattern | candidate: [[outputs/instrument-candidates/ic002-pitch-set-diversity-and-order-free-shape-classifier]] |
| Expressive-range plots per spec version and model | candidate |
| Range before and after each gate | candidate: [[outputs/instrument-candidates/ic009-gate-range-check]] |

## 1. Classifying the realised shape

### The caveat that comes first

G1 found that all 8 walkable Sonnet d0 games read as hub / Open Map,
whatever the pitch, including the 18-hole pitch whose natural shape is a
string of pearls ([[studio/d0-baseline-findings]] §2). Two artefacts could
inflate that finding, and both must be cleared before it is repeated as a
house-style claim:

1. **Classifier order.** `graph.js` tests `cyclic && hubs` **first**. Any game
   with one cycle and one unit of in-degree ≥ 3 and out-degree ≥ 3 is labelled
   Open Map before any other pattern is tried. A Gauntlet with a single busy
   junction, or a Branch-and-Bottleneck whose bottleneck is re-enterable,
   would be labelled a hub. First-match classification reports the first rule
   that fires, not the nearest shape.
2. **The pitch set.** All three dev pitches (`dead-letter-office`,
   `lost-links`, `mirror-halls`) are "lost, find the way home" wayfinding
   premises, which invite a hub. A hub is a defensible answer to them. The
   test of a house style is **pitch-independence**: the shape not moving when
   the pitch's natural shape moves ([[concepts/homogenisation-and-house-style]]).

Add a third: n = 8, one model, one prompt. Until both artefacts are removed,
the finding is *probable but unproven* [S]. (No paper we found measures
convergence of game shape; the literature's evidence is for ideas, mechanics
and phrasing, so this grain rests on the studio's own n = 8.)

### Order-independent classification (proposal)

- **Compute a feature profile on the authored knot graph**, not the
  memory-state graph (the 16-vs-19,000 denominator lesson,
  [[studio/d0-baseline-findings]] §6). Stitches, tunnels and threads are
  resolved by one fixed rule, written down before scoring. Features:
  - branching factor (mean and distribution of out-degree at choice knots);
  - re-merge rate (share of branches that rejoin, and how soon);
  - cycle count and the share of knots on a cycle;
  - hub degree (maximum and count of knots with high in- and out-degree);
  - ending count and ending depth spread;
  - spine share (share of knots every complete path passes through) and,
    where the brief names turning points, the share of complete paths that
    reach each one (unanchored generated routes drift or stall:
    [[sources/huang-2025-what-if|Huang et al. 2025]], pp. 4, 6, [P]);
  - bottleneck count and **variables carried through each bottleneck**
    (set before it, read after it);
  - condition density (share of choices or diverts gated by state), which is
    what separates state-driven patterns from graph-driven ones;
  - **write-to-read balance**: choices that set state against choices or
    diverts that read it, and the **latency**, in passages, from a choice to
    the first place its effect shows ([[concepts/branching-structure]]);
  - coverage per run (from the walker).
- **Write a prototype for each of Ashwell's eight patterns as ranges on those
  features**, in our own terms, and **freeze the prototypes before re-scoring
  any game**. Sketch: a Time Cave is tree-like, rarely re-merges, has many
  endings and low coverage per run; a Gauntlet has a long spine, short side
  branches that die or rejoin fast, and few endings; a Branch-and-Bottleneck
  has periodic merge knots every path passes and carries state through them;
  a Quest has semi-independent clusters joined by a few links; an Open Map has
  cycles and hubs with free traversal; a Sorting Hat splits early into long,
  mostly separate tracks; Floating Modules have little graph structure and
  much state gating; Loop-and-Grow repeats a central cycle whose content grows
  with state. (Neighbouring vocabularies, such as the foldback and broom
  structures known here only secondhand through
  [[sources/lu-2026-narrative-and-sdt|Lu & Moller 2026]], p. 506, or level
  design's string of pearls, can serve as a sanity check on the frozen
  prototypes, not as extra classes.)
- **Report, per game:** distance to every pattern, the nearest, the second
  nearest and the **margin** between them. A small margin is reported as
  *mixed*, not forced into a label. Composite shapes are normal (a linear
  opening, an open middle, a linear close: [[sources/aarseth-2012-narrative-theory-of-games|Aarseth 2012]],
  p. 3), so also classify by act or segment where the brief names acts.

### Declared versus realised

- **Distance from the declared prototype** (advisory, D4), with the
  nearest-pattern report beside it. A large distance is a question for the
  reading pass, not an automatic fail: the Level Design Book's warning that
  plans go stale applies to structure plans too ([[concepts/pacing-and-intensity]]).
- **Hard rules stay hard**: dead ends and unreachable knots, whatever the
  compiler reports (16 of 18 compile-rescued local games still failed the
  graph gate, nearly all on dead ends: [[studio/d0-baseline-findings]] §4),
  and a declared Branch-and-Bottleneck that carries no state through its
  bottlenecks ([[concepts/branching-structure]]).
- What this page does **not** score is whether the designer's justification of
  its pattern is good. That is a judge question ([[instruments/judges]]) and
  unvalidated.

## 2. Expressive range

Smith and Whitehead's method: generate many outputs and plot them on pairs of
emergent properties, so biases a single output cannot show become visible [T]
([[sources/smith-whitehead-2010-expressive-range|Smith & Whitehead 2010]], p. 1).
Their own generator's skew to linear levels came from a small, late
implementation change they would not have noticed without the plot [E] (p. 4).

- **Axes: emergent properties of the built game, not echoes of brief fields**
  (pp. 1, 3). Candidate pairs:
  - nearest pattern (with margin) × branching factor;
  - ending count × length (words, knots);
  - share of authored choices that matter (per definition) × knot count;
  - variables × reads per variable;
  - promised-ending rate under random play × the informed-minus-random gap.
- **Compare as distributions, never means**, per spec version and per model.
- **Overlay models, but do not treat them as independent samples of design
  space**: different LLMs' creative answers overlap far more than different
  humans' do, and same-family models are only slightly more alike than
  cross-family ones [E] ([[sources/wenger-kenett-2025-creative-homogeneity|Wenger & Kenett 2025]],
  pp. 1, 12). Wrong answers also coincide across providers, most among the
  strongest models [E] ([[sources/kim-2025-correlated-errors-llms|Kim et al. 2025]],
  Sec. 3.2; knowledge questions, not design). (The local-model overlay cannot
  be drawn yet: Gemma and Qwen games mostly fail the gate.)
- **Between-pitch versus within-pitch similarity.** Homogenisation is a
  between-outputs property: each user's own set was as varied as before, but
  sets were more alike across users [E] ([[sources/anderson-2024-homogenization-creative-ideation|Anderson et al. 2024]],
  p. 1). Report both: games from different pitches (house style) and samples
  of one pitch (sampling spread). Repeated sampling of one fixed prompt gave
  the most self-similar card-game variants of any method tested [E]
  ([[sources/li-2025-cardiverse|Li et al. 2025]], p. 8).
- **Stance contrast.** Run one brief under two declared design stances and
  report the difference between their samples against the spread within each.
  A request for more creativity did not move Cardiverse's output (p. 8), while
  swapping one named element did; whether a stance acts like the named swap is
  untested [S] ([[sources/macklin-sharp-2016-design-values|Macklin & Sharp 2016]],
  p. 4). Any fold that asks for variety is read against this null.
- **Prose grain**: n-gram or embedding overlap across games, and a
  stock-phrase probe against a commons list that separates a *leak* from a
  *shared cliché*, the distinction the studio's guard had to learn
  ([[studio/d0-baseline-findings]] §4). Phrasing overlap across revisions of
  one game is a separate count.
- **Gates and judges are critics, and critics shape range.** One Launchpad
  critic collapsed the range; another preserved it [E] (Smith & Whitehead,
  p. 6). Plot before and after D4 and each ledger. Where every gate and judge
  runs on one model, they may turn away the same unusual design each time,
  a narrowing no single verdict shows (screening monoculture,
  [[sources/kim-2025-correlated-errors-llms|Kim et al. 2025]], Sec. 5; carried
  to design judging, [S]). Record the model behind each gate and judge
  ([[concepts/independence-of-judges]]). A separate seat with authorship
  stripped recovers some independence on checkable faults even on one model
  (one game, [P]); nothing yet shows it widens what a one-model screen lets through.
- **Templates fix shape as well as steadying it** [T]
  ([[sources/jiang-2026-opengame|Jiang et al. 2026]], p. 2). A change to the
  studio's game template is the kind of quiet implementation change Smith and
  Whitehead caught: record the template version with each game and plot range
  across a template change.

## 3. The pitch set is part of the instrument

A range plot is only as wide as the pitches that feed it. Before any
house-style claim is repeated:

- Tag each pitch, **before generation and by someone who has not seen
  outputs**, with the shape(s) it naturally invites. The set should span
  premises whose natural shapes differ: a time-driven or pressure-driven
  premise, a Gauntlet, a Branch-and-Bottleneck drama, a Sorting-Hat character
  piece, a Loop-and-Grow mystery, a Quest
  ([[studio/open-decisions-and-next-steps]] J7).
- Check the set for sameness: probe drafters drift toward easy targets
  ([[studio/lessons-from-the-witness-loop]] §2), and the dev set already did.
- The held-out set (frozen at G4) gets the same check before freezing.

## Noise and validity

- Classification depends on graph-construction rules (how stitches, tunnels,
  threads and gathers become edges). Fix them once; a rule change is a new
  instrument version, and results are not compared across versions.
- Prototypes tuned *after* seeing results can make any finding appear or
  vanish. Freeze them first; record the version.
- **A graph fork is not always a felt fork.** A branch point players walk past
  unseen is a straight line in play (Stanley Parable testers missed some:
  [[sources/rose-2013-stanley-parable-behind-the-scenes|Rose 2013]], informal,
  [P]). Structural branching factor is an upper bound on branching as played;
  read it beside walker and house traces.
- **A static graph overstates a re-entered hub.** Once-only choices vanish
  after use, so a hub can run dry on a later visit although every edge exists
  in the graph; the walker found this strand, the reader cannot
  ([[studio/d0-baseline-findings]] §1).
- Expressive range is descriptive. It says where output falls, not whether
  any of it is good ([[concepts/expressive-range]]). A hub can be the right
  shape; the signal is a shape that holds still while the pitch moves.
- Text-embedding similarity captures wording as much as play (Cardiverse's own
  limit). Prefer behavioural and structural axes for design claims.

## Concepts operationalised

[[concepts/branching-structure]] · [[frameworks/ashwell-choice-patterns]] ·
[[concepts/expressive-range]] · [[concepts/homogenisation-and-house-style]] ·
[[concepts/state-tracking]] (state carried through bottlenecks)
