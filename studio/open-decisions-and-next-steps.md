---
title: Open decisions and next steps (questions for this vault)
type: studio
status: draft
domains: [process, structure, choice, narrative, evaluation, playtesting, weird, llm-authorship]
tags: [decisions, milestones, research-agenda, G2, fold-candidates]
sources: []
raw_artifact: ["raw/studio/game-designer-studio@c05c6eb.md"]
repo_sha: c05c6eb
repo_branch: game-designer
created: 2026-10-08
updated: 2026-10-08
---

# Open decisions and next steps

Studio spec Part J lists decisions *taken*, *standing* and *still open*. The
milestones (Part H, L6) say what comes next. This page restates both as
**questions this vault's research can help answer**, so that study here
turns into fold candidates (`outputs/folds/`) and instrument candidates
(`outputs/instrument-candidates/`), which Colin carries across by hand.

Concept and framework links point to pages that may not exist yet. They are
the vault's research agenda.

## Where the repo stands (c05c6eb)

**Taken (2026-10-06):**
1. Ink first (Twee export later, G8).
2. The designer is a spec, not a character.
3. `claude-sonnet-5-5` on the frontier seats.
4. Twins and natives join as consultants.

**Standing:**
5. Branch discipline. Drift flows from `literary-twin` to `game-designer`;
   twin folds are made only on `literary-twin`.

**Built:** G0, and the G1 baseline. See [[studio/studio-mode-architecture]]
and [[studio/d0-baseline-findings]].

**Next:**
- *G1 remainder:* the per-authored-choice score.
- *G2:* designer `d1` + pen + per-unit loop + state and choice ledgers, on
  one ~15-knot game.

---

## A. Still-open decisions in Part J

### J6. Which consultant first?

*Recommendation:* Shakespeare first, as the control; then Evelyn. Elias and
Clara come in at C3w.

The vault can answer: **which craft transfers measurably to games, and how
would we predict it?** L4 requires a pre-registered prediction per
consultant. Shakespeare's is that the gap between declared and felt
intensity flattens; Evelyn's is fewer lock-and-key failures. Each needs a
concept page that says *why* that transfer should happen.

Pages to research:
- [[concepts/pacing-and-intensity]]: the dramatist's act structure, rest
  beats, set pieces.
- [[concepts/gating-and-lock-and-key]] and
  [[concepts/critical-path]]: the garden's walks, prospect and
  refuge, the gated reveal.
- [[concepts/prospect-refuge]]
- [[concepts/promise-and-payoff]]

> [!question] For C3w
> What would a pre-registered prediction for **Elias** be? Fewer
> ambiguity-ledger violations? Higher felt intensity in withheld beats?
> And for **Clara**: better Open Map wayfinding scores? See
> [[studio/weird-tales-consultants]].

### J7. Which pitches?

The dev set should lean weird, and Colin's own Narratives-site stories are
natural dev pitches. The held-out set must come from someone, or something,
that never sees a fold.

The vault can answer:
- **What makes a pitch set representative?** The three G1 dev pitches are
  all "lost, find the way home" wayfinding premises, and every d0 game came
  out hub / Open Map. A good set should span premises whose *natural*
  structure differs: a Gauntlet, a Branch-and-Bottleneck drama, a
  Sorting-Hat character piece, a Loop-and-Grow mystery, a Quest.
  - Research: [[frameworks/ashwell-choice-patterns]],
    [[concepts/branching-structure]],
    [[concepts/expressive-range]] (Smith & Whitehead 2010, for
    measuring a set's spread).
- **Which weird-genre premises test the ambiguity ledger hardest?** Look for
  premises with a held-open question that a pen will want to explain.
  - Research: [[concepts/the-fantastic-and-hesitation]],
    [[lit/weird-fiction-craft]].
- **Who writes held-out pitches?**
  - *A human who never sees folds?* Then the vault must not hand that
    person design vocabulary from `handbook/`.
  - *A pitch generator?* Then that is generated text (exemplar wall), and
    it must be frozen before the first fold.

### J8. New weird-genre twins (Conan Doyle, Blackwood, Lovecraft, Burroughs)

*Recommendation:* build none until C1 and C4 show that consultation moves a
number at all.

The vault can answer: **what would each bring, in design terms, if
consultation does pay?**
- **Conan Doyle**: fair-play clue design as lock-and-key gating;
  [[concepts/fair-play-mystery-design]].
- **Blackwood**: landscape as antagonist, which is level design;
  [[concepts/environmental-storytelling]].
- **Burroughs**: *Jetan* (1922) is a candidate public-domain G7 test game
  needing no twin; [[concepts/abstract-game-design]].

## B. Decisions implied by the spec but not yet named

These are decisions G2 can't avoid. The vault should take positions on them,
each grounded in literature:

1. **What is the pen's target representation?** Raw ink, or a structured
   storylet or JSON table that code renders to ink?
   - *The evidence so far.* Local models can't write ink bare. Compile
     repair fixes syntax but not play. Whole-game replies cost up to 128K
     tokens.
   - *Research.* [[concepts/storylets-and-qbn]] (Short's
     quality-based narrative), [[concepts/branching-structure]].
   - *Fold candidate.* "The pen writes units as content + prerequisites +
     effects."
2. **How should a choice be scored?** G1 withheld choice quality because
   per-situation rates were incomparable. The proposal is to score each
   *authored* choice: does it ever matter?
   - *The vault can define "matters".* A different state delta? A different
     reachable set? Different text within k steps? A perceivable
     consequence?
   - *Research.* [[concepts/meaningful-choice]], [[concepts/false-choice]],
     [[frameworks/ashwell-choice-patterns]] (choice *types*: flavour,
     branching, state-setting, timed), Meier's interesting decisions, and
     Church's intention-forming.
   - *Wall.* This feeds the **instrument** side. The author-side wording of
     "write choices that matter" must be compiled separately (Goodhart
     wall).
3. **Should the designer declare a structure pattern, and how is "distance
   from the pattern" measured?**
   - *The problem.* `graph.js` reads shape by first-match, and its first
     rule (cycle + hub) fires on most games.
   - *Research.* [[frameworks/ashwell-choice-patterns]],
     [[frameworks/level-design-book]] (Level Design Book: corridor,
     hub-and-spoke, loopback, string of pearls).
   - *Instrument candidate.* A per-pattern feature profile (branching
     factor, re-merge rate, state carried through bottlenecks) instead of
     a single label.
4. **Pacing plan: how should an intensity curve for IF be specified and
   audited?**
   - *Research.* [[concepts/pacing-and-intensity]] (beats, rest,
     teach–test–twist), [[frameworks/gameflow]] (as headings only).
   - *Workshop precedent.* Tone is priced at conception, and endings drift
     dark under a problem frame. Should the brief carry a **declared
     tone and final beat**, guarded like the workshop's ending-guard?
     ([[concepts/endings-and-closure]])
5. **Which house personas, and how is approval kept earnable?**
   - *Workshop precedent.* An all-mirth panel floored every tragedy.
   - *The studio's starting list* (spec E3) is motive-based: see every door,
     play for one character, play to win, tired skimmer, against the author.
   - *Research.* [[concepts/player-types-and-personas]] (Bartle as
     reductive but useful; SDT/PENS), [[frameworks/mda]] (personas keyed to
     the declared aesthetics), [[concepts/playtesting]] (blind
     protocol; suggestions are symptoms).
   - *Wall.* Instrument side only. Personas never reach `handbook/`.
6. **Repair-note content: what feedback form should the loop give the pen?**
   - *Next layer.* Hand the model compiler warnings and the walker's hard
     failures.
   - *Workshop precedent.* Direction + figure + band + technique.
   - *Research.* [[concepts/feedback-for-revision]], and what the design
     literature says about iteration.
7. **Ambiguity ledger: what counts as "resolving" a held-open question?**
   - *The problem.* A judge pass needs a definition the pen never sees.
   - *Research.* [[concepts/the-fantastic-and-hesitation]],
     [[concepts/held-open-ambiguity]].
   - *The world adds a mode decision.* Weird menace means an explained
     ending; the weird tale means held open. The brief must declare which
     ([[studio/weird-tales-consultants]]).
8. **Ludonarrative fit: do the rewarded choices say what the theme says?**
   - This is part of E4's whole-game rubric.
   - *Research.* [[concepts/ludonarrative-fit]] (Hocking),
     [[concepts/procedural-rhetoric]].

## C. The milestone path, with what the vault should have ready

| Milestone | Repo deliverable | What the vault should have ready by then |
|---|---|---|
| G1 remainder | per-authored-choice score (re-walk, $0) | instrument candidate: a definition of "a choice that matters" ([[concepts/meaningful-choice]], [[concepts/false-choice]]) |
| **G2** | designer `d1` + pen + per-unit loop + state and choice ledgers; ~15 knots | **`d1` grounding**: compiled `handbook/` pages on the design brief (pillars, aesthetics, pattern choice, state model, core loop, pacing plan, gating); **fold candidates** f001…, one per brief element, each with `predicts:`. Also the ink craft rules G0 found (sticky hub choices; every knot terminates) |
| G3 | the house + per-choice and whole-game judges | instrument candidates: persona motives keyed to aesthetics; a blind playtest protocol; per-choice rubric concepts (Church, Meier, the meaningful-choice criteria) **in instrument wording only** |
| G4 | frozen held-out pitches; headline pairwise; noise floor | a pitch-set design note (span of natural structures; weird-leaning) |
| G5 | reading pass → v2 | revision-brief guidance for the Author (from the workshop: fresh over re-lay, guard the ending, ask what plays last) |
| G6 | the `d2…` ratchet | a queue of grounded folds, one at a time, with outcomes recorded against repo SHAs |
| C1–C5, C3w | consultants, ablation | per-consultant prediction pages; translation-frame notes in each consultant's own world |
| G7 *(opt.)* | rules DSL + GAVEL | [[concepts/abstract-game-design]], [[concepts/balance-and-dominant-strategies]], [[frameworks/gavel-metrics]] |
| G8 *(opt.)* | Twee export; Colin plays on the Narratives site | `projects/<slug>/` folders ready to log his sessions (rule 13) |

## D. Questions for Colin, to file as `decision` entries when answered

- Does the Author's brief carry a **declared tone and final beat**, guarded
  as the workshop's ending-guard was?
- Should the vault prepare a **schema-first pen** (storylets rendered to ink
  by code) as a G2 fold candidate, given the local-model and budget
  results?
- Who writes the **held-out pitches**?
- Should the package inconsistencies in Elias and Clara be fixed *before*
  C3w, as declared folds on `literary-twin` with `ho-` probes before and
  after? ([[studio/weird-tales-consultants]])
- Is a chat-able designer persona wanted (C1 allows one as a thin package
  that only *consults* outputs)?

See also: [[studio/workshop-direction-process]],
[[studio/integrity-rules-for-the-author]],
[[studio/lessons-from-the-witness-loop]].
