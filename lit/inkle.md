---
title: "inkle (studio)"
type: lit
status: stub
domains: [structure, choice, narrative]
evidence: practitioner
tags: [ink, studio, weave, state-tracking]
sources: ["[[sources/inkle-ingold-choice-and-ink]]"]
citation: "inkle. (n.d.). Writing with ink [Documentation]. GitHub. https://github.com/inkle/ink/blob/master/Documentation/WritingWithInk.md"
url: https://github.com/inkle/ink/blob/master/Documentation/WritingWithInk.md
raw_artifact: raw/web/inkle-ingold-choice-and-ink.md
created: 2026-10-08
updated: 2026-10-08
---

# inkle

## Who

The studio behind ink, the scripting language the Game Author writes in, and
behind *80 Days*, *Heaven's Vault*, *Sorcery!* and *Overboard!*
([[sources/inkle-ingold-choice-and-ink|inkle/Ingold]], summary). Its narrative
designer [[lit/ingold-jon|Jon Ingold]] has his own page.

## Contribution

The ink documentation encodes the studio's practice in syntax [P]:

- **Weave and gathers**: local branching always falls back to a gather, so every
  path rejoins and stays testable by eye (Part 2). See
  [[concepts/branching-structure]].
- **Visit counts**: every knot and stitch is a remembered fact the story can
  test (Part 1). See [[concepts/state-tracking]].
- **Once-only, sticky and fallback choices** (Parts 1–2), and **LISTs** for
  compact multi-valued state (Part 5).
- **Order-independent writing** for the open structure of *Sorcery!* (GDC 2017
  session abstract only) [P]. See [[concepts/storylets-and-qbn]].

> [!studio] The studio's walker found a real bug on its first run in hand-written
> ink: once-only choices at a hub ran out after a few laps and stranded the
> player; sticky choices fix it. The d0 notes call this the classic ink mistake
> ([[studio/d0-baseline-findings]] §1, repo `c05c6eb`).

## In the vault

- [[sources/inkle-ingold-choice-and-ink]] (only source)

## For the Game Author

- Branch in weave and merge at gathers; save divergent knots for the few choices
  that earn them.
- Test a read count before inventing a flag, and make choices at re-enterable
  hubs sticky.
