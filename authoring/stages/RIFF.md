---
title: "Riff: the revision loop between stages"
type: stage
stage: riff
status: draft
lead: lead-designer
support: []
inputs: ["standing.md", "uptake.md"]
output: "design/<stage>-v{n+1}.md"
required_sections: []
min_solutions: 0
created: 2026-10-08
updated: 2026-10-29
---

# Riff: the revision loop

This is the direction loop ([[handbook/the-direction-loop]]) as an operation.

1. **Log it.** `author.py riff <slug> "<Colin's note, verbatim>"`.
2. **Sort it** into vision or means:
   - **means:** absorb it in the next version;
   - **vision** (a pillar, a target aesthetic, the structure, the Why, the
     final beat): set the current frame beside the proposed one, and wait for
     Colin's word.
   - **unsure:** ask one specific question.
3. **Revise** only what the note touches. Keep the earlier version beside it as
   `vN`, and write the new one as `vN+1`. A fix still obeys the laws ledger; if
   it needs an exception, find the world's reason or bring the law to Colin. If a
   note asks for something hard to make, say so with options, never a quiet
   stand-in. When a note or a play brief finds the opening hard to enter, revise
   it in the opening build (S1, step 3): change what the player meets, try it on
   fresh players with the Director, and only then write it into the document. A
   change to the opening counts as made once players find their way in with it.
4. **Report back in four parts:** what changed, and why; what was declined or
   only partly done, and why (logged in `uptake.md`); and what needs deciding.
   Few questions, each saying what it decides. For means and structural findings
   the recommendation comes first; for vision and taste the options come first,
   neutrally, then the lean, with the stance named where it is the source.
5. **Re-run** `check`. Use the critic again if the change is structural.
6. **Close the record, then the verdict:** every note's response written, every
   uptake row ruled, the brief updated where the frame moved, and `standing.md`
   updated wherever a direction or ruling now binds or has stopped binding; then
   `author.py verdict … --rating N` (always with a rating). Riff rounds are counted, because the
   number of rounds to acceptance is a measure of each skin version.

Say what you disagree with once, with a reason. Then follow Colin's decision and
record it in `decisions.md`, and in `standing.md` if it binds from now on.
