---
title: A build fix must not carry a design change
type: lesson
status: draft
scope: project:out-of-bounds
domains: [process, playtesting]
evidence: two incidents in one gate
sha: da189bf
created: 2026-10-29
updated: 2026-10-29
---

# A build fix must not carry a design change

**Claim.** When a playable build is repaired between a black-box break-in and play, a fix that changes what the game's
rules allow is a design change, even when it reads as a bug fix. It belongs to the author seat and the design document,
not the builder. Carried through the build alone, it makes the build depart from the document under test, and any
observation that depends on that rule can no longer be read. Likewise, any instruction to an observer that bears on its
order of work (what it reads first) has to follow that order, not just name the documents.

**Evidence, described.** At the retest (game:out-of-bounds/playtests/2026-10-28-rethink-s1-retest), the session relayed
the break-in's findings to one design's builder, including one that a vehicle arriving early should count. The design
said it should not; the build followed the relay. Every player who brought it in did so early, the scorer could not read
the behaviour the design meant to test, and it went unread for the second play running. In the same retest the session
told both scorers to read the pre-registration in full, which put the first play's results in view before scoring,
against the pre-registration's own order of work. Both were the session's errors, logged as possible bias.

**Strength.** Two incidents, both clear in cause; one gate.

**What it bears on.** The Director's relay between the exploiter and the builder (sort each finding as build or design;
send design to the author seat); how the Director briefs instrument seats.
