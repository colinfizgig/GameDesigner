---
title: "N: The nugget (between S0 and S1)"
type: stage
stage: N
status: draft
lead: lead-designer
support: ["puzzle-smith"]
consult: ["wells", "dudeney", "mackenzie", "lovecraft", "blackwood", "howard", "wright-editor"]
inputs: ["brief.md", "standing.md", "harvest.md", "design/W-accepted.md"]
output: "design/N-v{n}.md"
required_sections: ["The nugget", "The four questions", "Why the mechanics are the story", "The proof unit", "The first five minutes", "The shape of the whole", "What it rules out", "The play check", "Open forks"]
min_solutions: 3
solutions_scope: first
created: 2026-10-10
updated: 2026-10-29
---

# N: The nugget

**Purpose.** Settle the one idea that everything else hangs on, before any
design doc is written. Colin's rule, from Out of Bounds: *"We need to settle on
the nugget before we can flesh it out."* A design doc built on a Why that
doesn't click wastes every page after it.

A nugget is **one sentence** that answers four things at once:
- why this kind of place exists;
- why the game's core action is the way through it;
- why it looks the way it does;
- what "home" or the goal is.

## Procedure
1. **Start from the workshop.** Where a pitch workshop has run (stage W), its
   accepted counter-pitch, with Colin's riffs, is the starting point; sharpen it
   rather than brainstorming afresh.
   **Brainstorm wide** when the nugget is open and no workshop has run: 6–8 one-line candidates, grouped
   by who or what made the place. Colin reacts; the Author builds on what he
   picks. His own idea, once offered, leads.
2. **Sharpen** it into the one sentence. Test it aloud: can it be said to
   someone who has seen none of the documents?
3. **Prove it with one unit.** The puzzle-smith designs a single unit (a room,
   scene, hole or encounter) in which the nugget's story *is* the puzzle: at least three solutions, each
   of which is a piece of the story. If the proof unit needs the story explained
   beside it, the nugget isn't carrying the mechanics yet. Where the workshop
   ran, start from the accepted counter-pitch's cheapest test: it is the first
   shape of the proof unit.
4. **Put it in front of play (the Director's paper gate).** Before the verdict,
   the proof unit and the first five minutes are played on cards, on paper or as
   text by cold players; where the core verb is physical, a toy check in a
   greybox. The Director writes beforehand what a player should do and
   understand, and the doc answers with what the play showed.
5. **Check** (`author.py check design/N-v1.md --stage N`), then the critic, then
   Colin's verdict with a rating. Only an accepted nugget goes on to S1.

## Template (H2 headings, in order; about 1,800–3,000 words in all)
- **The nugget**: the one sentence, then a paragraph, then the title.
- **The four questions**: place, action, look, home. Each in two or three lines.
- **Why the mechanics are the story**: a table mapping each core mechanic (the
  verbs, the tools, the scoring or record, the failure rule) to its
  reason in the story.
- **The proof unit**: `### Unit <id>: <name>`, the place, an ASCII sketch,
  `#### Solutions` (at least 3), a `deps` block, what the player learns of the
  story by playing it, and what a first-time player would say happened.
- **The first five minutes**: beat by beat.
- **The shape of the whole**: the arc in half a page: the regions or acts, where
  the twist or reveal sits, the ending, and anything after the ending.
- **What it rules out**: the things this nugget means the game will *not* be.
- **The play check**: what the Director said a player should do and understand,
  what the cold players did, and what changed because of it.
- **Open forks**: numbered choices for Colin, with the Author's lean.

## Gate
`check` passes, the paper gate has run, the critic's observations are answered,
the record is closed (no pending responses or uptake rows), and Colin accepts:
`author.py verdict <slug> N vN accept --rating N`. Then S1 builds on
`design/N-accepted.md`.
