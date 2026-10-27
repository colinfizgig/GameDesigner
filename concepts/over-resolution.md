---
title: Over-resolution (premature consolation)
type: concept
status: draft
domains: [narrative, llm-authorship, weird]
feeds: [handbook, instruments]
evidence: mixed
tags: [earned-turns, consolation, over-solutioning, tension, endings, ambiguity]
sources: ["[[sources/huang-2026-narra-gym]]", "[[sources/chakrabarty-2024-art-or-artifice]]"]
created: 2026-10-08
updated: 2026-10-08
---

# Over-resolution

## Definition

Resolving a tension, grief or dread before it has been earned: rushing to
comfort or uplift, supplying a tidy fix, explaining away a mystery, or turning
a feeling into a task to complete. The work arrives at the right destination
too soon, and the turn feels correct but not earned.

Its prose-level twin is [[concepts/over-explanation]]. Its genre-level
opposite is the held-open uncertainty of weird fiction
([[concepts/held-open-ambiguity]], [[concepts/the-fantastic-and-hesitation]]).

## Origin

Named in an audit of LLM interactive narration as "over-solutioning"
([[sources/huang-2026-narra-gym|Huang et al. 2026]]) and, for fiction, in
expert writers' criteria for endings
([[sources/chakrabarty-2024-art-or-artifice|Chakrabarty et al. 2024]]).

## Claims

- [E] In an audit of 65 interactive narratives, weak episodes stayed grammatical
  and consistent but stopped tracking what the user resisted; a recurring
  collapse was rushing to consolation or uplift, converting a feeling into a
  practical task before it was earned
  ([[sources/huang-2026-narra-gym|Huang et al. 2026]], pp. 10, 18).
- [E] In a blind human ranking, people rewarded emotional turns that felt earned
  and pacing at a human tempo, qualities rubric anchors captured poorly (same,
  p. 10).
- [P] Expert writers flag unearned or abrupt resolutions and unrealistically
  happy endings, and value endings that leave room for interpretation
  ([[sources/chakrabarty-2024-art-or-artifice|Chakrabarty et al. 2024]], p. 13).
- [E] LLM stories passed far fewer of the writers' craft tests, including those
  on earned endings, than professional stories (same, p. 2).

## Contradictions

> [!contradiction] Not every resolution is premature: the genre decides
> The weird tale holds its central question open; the *weird menace* pulps of
> the same 1930s world always ended in a logical explanation. In the Weird
> Tales consultant packages the two rules sit side by side, and a brief in that
> world must declare which mode it is in
> ([[studio/weird-tales-consultants]]). Over-resolution is resolution that
> arrives before it is earned, or in a mode that promised not to resolve; an
> explained ending is correct for a pitch that promised one.

> [!contradiction] Evidence base
> Both sources are outside games: therapeutic-adjacent live narration with
> simulated users (NARRA-Gym) and short literary fiction (TTCW). The
> transfer to authored IF is plausible but unmeasured.

> [!studio] The ambiguity ledger operationalises one form of this
> Spec D5's ambiguity ledger (weird pitches) hard-fails any path that resolves
> a held-open question except at an ending the brief permits
> ([[studio/studio-mode-architecture]], D5). What counts as "resolving" is an
> open decision that needs a definition the pen never sees
> ([[studio/open-decisions-and-next-steps]], §B.7). The house's felt-intensity
> report per beat is the other place it could show.

## Related

[[concepts/over-explanation]] · [[concepts/held-open-ambiguity]] ·
[[concepts/dread-and-withholding]] · [[concepts/the-fantastic-and-hesitation]] ·
[[concepts/suspense]] · [[concepts/pacing-and-intensity]] ·
[[concepts/the-eerie-and-the-weird]] · [[concepts/kernels-and-satellites]]

## Use

### Author side

- Let a tension stand across several beats before offering relief, and let the
  player feel its weight before anyone in the story tries to fix it.
- When a character grieves or fears, stay with the feeling before turning to
  what can be done about it.
- Earn each ending through what the player did; if a route offers comfort, make
  it comfort the player has paid for.
- Declare the work's mode in the brief: if the central question stays open, keep
  it open to the last line; if the pitch promises an explanation, hold it back
  until it can land with full force.
- Track what the player has avoided or refused, and let that shape what comes
  next rather than steering them past it.

### Instrument side

- Count beats between a tension's raising and its release; flag release in the
  same beat that raised it.
- Per weird pitch, ambiguity-ledger check: any resolution of a held-open
  question outside a permitted ending.
- House felt-intensity curve: look for sustained plateaus where the brief's
  pacing plan asks for them, rather than immediate drops.
- Compare declared mode (explained versus held open) with what endings deliver.
