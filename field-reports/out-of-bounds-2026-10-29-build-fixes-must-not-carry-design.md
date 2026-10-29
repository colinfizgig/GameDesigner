---
title: "Field report: a build fix must not carry a design change (Out of Bounds)"
type: field-report
status: draft
domains: [process, playtesting]
evidence: practitioner
scope: design
sources: ["raw/games/out-of-bounds/2026-10-29-build-fixes-must-not-carry-design@da189bf.md"]
created: 2026-10-29
updated: 2026-10-29
---

# Field report: a build fix must not carry a design change

**Game:** game:out-of-bounds/lessons/2026-10-29-build-fixes-must-not-carry-design, at da189bf. Snapshot:
`raw/games/out-of-bounds/2026-10-29-build-fixes-must-not-carry-design@da189bf.md`.

## The lesson

A fix that changes what a game's rules allow is a design change even when it reads as a bug fix. Between a black-box
break-in and play it belongs to the author seat and the document, not the builder; carried by the build alone, it makes
the build depart from the document under test, and the behaviour it touches can no longer be read. Likewise, a
briefing to an observer must follow the observer's order of work, not just name what it may read.

## Evidence and grade

[P]. Two incidents at one gate (game:out-of-bounds/playtests/2026-10-28-rethink-s1-retest), both the Director's
(the session's) errors and logged as possible bias: a relayed break-in finding made an early vehicle count against the
design, so every player who used it did so early and the behaviour went unread for the second play running; and both
scorers were told to read the pre-registration in full, which put the first play's results in view before scoring.

## What it confirms or contradicts

- **Confirms** [[concepts/agentic-design-pipelines]]' studio callout (direction and execution are separate
  capabilities) from the other side: an executor seat should not receive design decisions through a repair channel.
- **Bears on** [[concepts/playtesting]]: a build that departs from its document must list every departure, and a
  departure the designer did not make is a confound, not a fix.
- **Bears on** the Director's role (`authoring/skins/director.md`): the relay between exploiter and builder is the
  Director's, and sorting each finding as build or design is part of it. A fold candidate; none drafted (Colin, 29
  October).
