---
title: Fresh testers (Kleenex testing)
type: concept
status: draft
domains: [playtesting, process, evaluation]
feeds: [handbook, instruments]
evidence: practitioner
tags: [kleenex-testing, tissue-testing, first-time-player, cold-play, tester-contamination, recruiting, tester-ladder, onboarding]
sources: ["[[sources/weinbaum-2015-eastshade-tissue-testing]]", "[[sources/van-dongen-2018-finding-enough-playtesters]]", "[[sources/fullerton-game-design-workshop]]", "[[sources/medlock-2002-rite-method]]", "[[sources/birdwell-1999-valve-cabal]]", "[[sources/ambinder-2009-valve-playtesting]]"]
created: 2026-10-26
updated: 2026-10-26
---

# Fresh testers (Kleenex testing)

## Definition

A **fresh tester** is someone who has never seen the game, used for one session
and then not used again for questions about first contact. Industry slang calls
this "Kleenex" or "tissue" testing: like a tissue, the tester is used once,
because nobody can meet a game for the first time twice. Fresh testers answer
the questions that people who know the game no longer can: is the goal clear,
does the opening teach, can a newcomer read the interface, is the start too
hard, where does a stranger get lost or stop caring.

The idea has two halves that the sources keep together: **freshness** (no
prior exposure) and **distance** (no stake in the designer's feelings). A
friend who has never played is fresh but not distant; a returning stranger is
distant but no longer fresh.

## Origin

Practitioner slang; **no coiner found** (trace in
`raw/web/kleenex-testing-term-trace.md`). The earliest dated uses found are
from 2013: Tynan Sylvester's *Designing Games* (Ch. 11, "Planning and
Iteration") uses "kleenex" playtesters, as a university assignment set on that
chapter shows, and a 2013 course deck built on Jesse Schell's playtesting
chapter lists "tissue" (one-time, non-friend) testers. By 2015 an indie
developer calls "kleenex test" the common phrase
([[sources/weinbaum-2015-eastshade-tissue-testing|Weinbaum 2015]]). The
attribution most often repeated online is to Will Wright, via his MasterClass
lesson on playtesting; that is evidence he *uses* the term, not that he coined
it. Valve's published playtesting accounts do not use it (see below).

## Claims

### Why fresh

- [P] A first encounter cannot be repeated; this is the stated reason for the
  name and for single use
  ([[sources/weinbaum-2015-eastshade-tissue-testing|Weinbaum 2015]]).
- [P] Makers cannot judge clarity, because they know every quest and menu
  (same); the designer's own view starts out close to a new player's and
  degrades with months of familiarity
  ([[sources/fullerton-game-design-workshop|Fullerton]], 2e pp. 2-3).
- [P] Returning testers cannot judge a tutorial, since they already know the
  mechanics, and practice makes them poor judges of difficulty for newcomers; a
  fixed panel also narrows the range of opinion
  ([[sources/van-dongen-2018-finding-enough-playtesters|van Dongen 2018]]).
- [P] Strangers from the target audience are the most objective testers, and
  come last in the order self, confidants, strangers
  ([[sources/fullerton-game-design-workshop|Fullerton]], via TUM s. 7, 9).

### How they are used

- [P] Say nothing: no explanation, no steering; watch where they get lost
  ([[sources/weinbaum-2015-eastshade-tissue-testing|Weinbaum 2015]];
  [[sources/fullerton-game-design-workshop|Fullerton]], via TUM s. 10-11;
  [[sources/birdwell-1999-valve-cabal|Birdwell 1999]], "Pearls Before Swine").
- [P] Spend them sparingly and at chosen points: one or two per round every few
  months for a solo developer (Weinbaum 2015); about six per round every few
  weeks, 120 over one game, for a small studio (van Dongen 2018).
- [P] Match the fresh tester to the stage: strangers belong to the later
  prototype stages, when formal details and refinement are being tested;
  earlier, rougher stages go to the designer and confidants (Fullerton, via TUM
  s. 9).
- [P] In RITE, each fix to a problem is checked on the *next* new participant;
  fresh participants are the instrument that verifies a change
  ([[sources/medlock-2002-rite-method|Medlock et al. 2002]], pp. 2-4).
- [P] In person beats remote for early cold sessions; remote needs a more
  polished build (Weinbaum 2015).

### What they cannot tell you

- [P] A one-time tester sees only the opening; leaning only on them risks a game
  with a good beginning that grows dull (2013 Schell-based course deck, "tissue
  testers"; see the trace).
- [P] Valve's Half-Life testing, the model for much later practice, used repeat
  players in about half of 200+ sessions
  ([[sources/birdwell-1999-valve-cabal|Birdwell 1999]]).

## Variants and contradictions

> [!contradiction] Fresh versus returning testers
> Weinbaum (2015) and van Dongen (2018) treat repeat testers as contaminated
> for first-contact questions. Birdwell (1999) reports Valve used repeat
> players for about half its sessions, and the Schell-based deck warns that
> fresh-only testing over-tunes the opening. Resolution [S]: the two answer
> different questions. Fresh testers answer onboarding, clarity and first-hour
> appeal; returning testers answer depth, mastery, mid-game pacing and whether
> the game stays interesting. Name which question a session asks, then pick the
> tester.

> [!contradiction] When to spend strangers
> Fullerton's ladder holds strangers back until the later stages (via TUM s. 9).
> RITE and the "find the fun early" habit put fresh outside players in front of
> early builds (Medlock et al. 2002; [[concepts/core-toy-first]]). Partly a
> matter of what is tested: a rough paper core can be read by confidants, while
> a question like "does a stranger understand this at all" needs a stranger
> whenever it is asked.

> [!question] Evidence base
> All support is practitioner testimony. No study found measures how much a
> tester's prior exposure changes what they report, or how many fresh testers
> a first-contact question needs (RITE's binomial reasoning is the nearest
> thing: [[sources/medlock-2002-rite-method|Medlock et al. 2002]], p. 4).

> [!studio] Cold play in the studio
> The studio plan already has Colin play each version cold and file verdicts by
> hand ([[studio/studio-mode-architecture]], E5). He can be cold only once per
> version; a second human who has never seen the project is the only way to get
> a second cold reading. LLM personas start each run without memory, so they
> are "fresh" in the narrow sense, but they share priors and are not distant in
> Fullerton's sense [S] ([[concepts/llm-playtesters]],
> [[concepts/persona-simulation]]).

## Related

[[concepts/playtesting]] · [[concepts/iterative-design]] ·
[[concepts/prototyping]] · [[concepts/quit-points-and-drop-off]] ·
[[concepts/affordances-and-signposting]] · [[concepts/challenge-and-difficulty]] ·
[[concepts/llm-playtesters]] · [[lit/wright-will]]

## Use

### Author side

- Keep a reserve of people who have never seen the game, and decide in advance
  at which points to spend them; each can be cold only once.
- Put to a fresh player only the questions a newcomer alone can answer: is the
  goal clear, does the opening teach, where do they get lost, where do they stop
  caring.
- Give the fresh player nothing but the game; anything that must be said aloud is
  something the game still has to show.
- Ask depth and pacing questions of returning players, and say which kind of
  tester each session used.
- After changing something a fresh player stumbled on, check the change on the
  next fresh player, not on the one who reported it.

### Instrument side

- Log tester exposure per session (never seen it / seen an earlier version /
  regular) beside every result; do not pool them.
- First-contact measures (time to first meaningful action, whether the goal was
  stated correctly unprompted, where the first stop occurred) are only valid
  from first exposures.
- Count fresh testers as a budget: planned spend points, spent, remaining.
- For a fix, record how many later fresh participants passed the point cleanly
  (RITE's verification count).
