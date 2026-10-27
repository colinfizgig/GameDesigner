---
title: "Hunt & Thomas (2003): Tracer bullets and prototypes"
type: source
status: draft
domains: [process]
evidence: practitioner
tags: [tracer-bullets, prototype, throwaway, end-to-end, feedback, pragmatic-programmer, software-process]
sources: []
citation: "Venners, B. (2003, April 21). Tracer bullets and prototypes: A conversation with Andy Hunt and Dave Thomas, Part VIII. Artima Developer. https://www.artima.com/articles/tracer-bullets-and-prototypes"
url: https://www.artima.com/articles/tracer-bullets-and-prototypes
raw_artifact: raw/web/hunt-thomas-2003-tracer-bullets.md
license: not stated; private study
created: 2026-10-26
updated: 2026-10-26
---

# Hunt & Thomas (2003): Tracer bullets and prototypes

**Citation.** Interview by Venners (2003) with the authors of *The Pragmatic
Programmer* (1999), whose "Tracer Bullets" section (not read) introduced the
term. Short interview; no internal sections.

## Summary

The authors separate two early builds that are often confused. **Tracer
bullets** are a thin line of real code through every layer of the system, built
first and then extended one use case at a time; the system stays integrated,
and users and developers see early how it hangs together. **Prototypes**
explore one question (an interface, an algorithm, whether something is fast
enough), may not touch the real code at all, and are built to be discarded,
like a film-set street front. Tracer bullets suit projects whose target is
uncertain or moving. The point of both is fast feedback while change is cheap.

## Key claims

1. **Thin line through every layer first,** then add one use case at a time,
   keeping the whole integrated. [P]
2. **The skeleton shows how the whole hangs together** before it does much. [P]
3. **Prototypes answer one question and are thrown away;** in Thomas's words,
   "Prototypes are designed to be thrown away." [P]
4. **Use tracer bullets when requirements are uncertain or moving;** heavy
   up-front planning can be cheaper only when requirements are fixed and known. [P]
5. **Feedback is the reason for both;** the faster it comes, the smaller the
   correction needed. [P]

## Methods and limits

- Business and enterprise software; no games. Practitioner opinion.

## What this gives the Game Author

- Keep two kinds of early build apart and name which one is being made: a
  throwaway toy that answers one question (is this verb fun?), and a kept,
  thin, whole-game path that grows (does the whole game hang together?).
- A game's target moves in development, which is the case the authors say
  favours the thin whole-game path.

## Feeds

- [[concepts/walking-skeleton]] (primary), [[concepts/prototyping]]
- [[sources/cockburn-2004-walking-skeleton]]
