---
title: "S0: Pitch and elicitation"
type: stage
stage: S0
status: draft
lead: interviewer
support: []
inputs: ["standing.md", "direction-log.md"]
output: "brief.md"
required_sections: ["Play, minute to minute", "The image", "The feeling at the end", "The strangeness", "Players and platform", "Must keep", "Steer toward", "Constraints", "Open questions"]
min_solutions: 0
created: 2026-10-08
updated: 2026-10-27
---

# S0: Pitch and elicitation

**Purpose.** Turn Colin's pitch into a brief that the next stage can design from.
**Ask about play before feeling.** The Out of Bounds round 1 lesson: a brief made
only of images and feelings produced conceptions no one could picture playing.

## Procedure
1. Log the pitch in Colin's own words: `author.py riff <slug> "<pitch>"`.
2. As the **interviewer** skin, ask 5–8 load-bearing questions, in this order:
   - **Play:** what the player does minute to minute; the verbs; one moment they
     would describe to a friend.
   - **Must keep:** what Colin would hate to lose.
   - **The image, the feeling at the end, the kind of strangeness.**
   - **Players and platform:** who plays, on what, and for how long. Is replay
     wanted?
   - **Steer toward:** what he wants more of, phrased as wants.
3. Write `brief.md` with the required sections. Put Colin's answers in his own
   words, then the Author's one-line reading of each.
4. Append Colin's answers to `direction-log.md`.

## Gate
`author.py check <game>/brief.md --stage S0`. Colin confirms the brief
before S1 begins.
