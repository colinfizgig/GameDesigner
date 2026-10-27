---
title: "Cockburn (2004): The walking skeleton"
type: source
status: draft
domains: [process]
evidence: practitioner
tags: [walking-skeleton, end-to-end, incremental-development, crystal-clear, software-process, secondhand]
sources: []
citation: "Cockburn, A. (2004). Crystal clear: A human-powered methodology for small teams. Addison-Wesley. (Definition read as quoted in Adzic, G. (2014, June 9), Forget the walking skeleton - put it on crutches, https://gojko.net/2014/06/09/forget-the-walking-skeleton-put-it-on-crutches/; term dated 1996 on https://alistaircockburn.com/Bio)"
url: https://alistaircockburn.com/Bio
raw_artifact: raw/web/cockburn-2004-walking-skeleton.md
license: not stated; private study
created: 2026-10-26
updated: 2026-10-26
---

# Cockburn (2004): The walking skeleton

**Citation.** Cockburn (2004), *Crystal Clear*; **not read**. The definition is
taken from Adzic's (2014) quotation of it, and the date from Cockburn's own bio
page, which lists the term under 1996. Cockburn's wiki page on it could not be
fetched (archive only).

## Summary

A walking skeleton is the first build of a system: a tiny working version that
carries one small function from end to end, through every main component.
It need not have the final architecture, but every main part is connected, so
the whole runs. From then on the architecture and the features grow in
parallel, and the system is never in pieces. Unlike a spike or proof of
concept, it is kept and grown rather than thrown away (a common secondary
gloss, not checked against the book).

## Key claims

1. **End to end before depth.** A tiny implementation performing a small
   end-to-end function (Cockburn 2004, as quoted by Adzic 2014). [P]
2. **Connected, not final.** It links the main components but need not use the
   final architecture (same). [P]
3. **Grows in parallel.** Architecture and function then evolve together (same). [P]
4. **Kept, not thrown away.** Distinguished from a spike, which is discarded
   (secondary sources; unverified). [S]
5. **Early date.** Cockburn dates the idea to 1996 and glosses it as a thinly
   connected, working architecture (bio page). [P]

## Methods and limits

- Software-process lore from business software; no game examples; primary text
  not read. Evidence tag is [P] for the definition, [S] for the unverified
  glosses.
- Its unit of "end to end" is architectural (UI to storage), not experiential
  (start of play to end of play). Translating it to games is our step; see
  [[concepts/walking-skeleton]].

## What this gives the Game Author

- Build the first version of a game as one thin path that runs from start to
  finish through every main part (entry, core loop, a stand-in for each region,
  an ending), with placeholders everywhere, before deepening any one part.
- Keep that path running after every change; grow parts in place rather than
  building them separately and joining them later.

## Feeds

- [[concepts/walking-skeleton]] (primary)
- [[sources/hunt-thomas-2003-tracer-bullets]], [[sources/adzic-2014-skeleton-on-crutches]]
