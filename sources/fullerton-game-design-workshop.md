---
title: "Fullerton, Game Design Workshop: the playcentric process, prototyping and playtesting (parts read)"
type: source
status: draft
domains: [process, playtesting, evaluation, mechanics]
evidence: practitioner
tags: [playcentric, player-experience-goals, physical-prototype, paper-prototype, iterative-cycle, recruiting-testers, confidants, target-audience, session-script, textbook, partial-read]
sources: []
citation: "Fullerton, T. (2024). Game design workshop: A playcentric approach to creating innovative games (5th ed.). CRC Press. Excerpt read: Fullerton, T. (2024, April 18). Book excerpt: Game Design Workshop, 5th edition. Game Developer. https://www.gamedeveloper.com/design/book-excerpt-game-design-workshop. Also read: Fullerton, T., with Swain, C., & Hoffman, S. S. (2008). Game design workshop (2nd ed.), front matter and pp. 1-10. Morgan Kaufmann."
url: https://www.gamedeveloper.com/design/book-excerpt-game-design-workshop
raw_artifact: raw/web/fullerton-game-design-workshop.md
license: all rights reserved; excerpt and publisher samples read for private study
created: 2026-10-26
updated: 2026-10-26
---

# Fullerton, *Game Design Workshop* (parts read)

**Citation.** Fullerton (2024, 5th ed.), via the publisher's excerpt on Game
Developer (Chapter 1 sections; cited "5e excerpt" with the section heading);
Fullerton with Swain & Hoffman (2008, 2nd ed.), publisher sample pages: table of
contents and pp. 1-10 (cited "2e, p. N"). Chapter 9 (Playtesting) itself was
**not read**; its procedure is known here through a university lecture deck that
credits the book (TU Munich Computer Games Laboratory, 2018 and 2022 decks;
cited "TUM s. N"). The vault's earlier knowledge of Fullerton was second-hand
via [[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]].

## Summary

The book's "playcentric" approach puts players in the process from first idea
to release. A designer starts by writing player experience goals (what players
should feel and do, not what features the game has), builds a rough physical
prototype of the core mechanics straight after brainstorming, plays it with
friends, and tests every later stage with players, judging each result against
the goals. Production should not start until the goals and the core mechanic
are understood, because software gets harder to change once production begins.
Playtesting proceeds outward: the designer alone, then confidants, then
strangers from the target audience, matched to how finished the prototype is.
Sessions follow a script in which the facilitator explains nothing, watches,
takes notes, and asks questions afterwards.

## Key claims

1. **Players from the start.** The playcentric approach keeps the player
   experience in mind and tests with target players through every phase (5e
   excerpt, "A Playcentric Design Process"; 2e, p. 10). [P]
2. **Experience goals before features.** Set goals for the situations and
   feelings players should have during brainstorming; design features after and
   playtest them against the goals (5e excerpt, "Setting Player Experience
   Goals"). [P]
3. **Paper first.** Right after brainstorming, build a physical prototype of
   the core mechanics (paper, cards, even acting it out) and refine it with
   friends before any code or art (5e excerpt, "Prototyping and Playtesting");
   one sentence of the excerpt states that "ideas should be prototyped and
   playtested early" (same section). [P]
4. **Late testing is the common failure.** Industry often tests core mechanics
   late, when flaws are costly; many designers bring testers in only at the end,
   too late to change essentials (5e excerpt, same section; 2e, p. 3). [P]
5. **Fix the core before production.** Do not enter production until the goals
   and core mechanic are well understood; software becomes harder to change once
   production starts (5e excerpt, same section). [P]
6. **An eight-step loop against the goals.** Goals; idea; prototype (physical,
   digital, storyboard or animatic); playtest; evaluate against goals;
   prioritise and change; retest; repeat until met, from concept to QA (5e
   excerpt, "Iteration"). [T]
7. **The designer loses the newcomer's view.** At the start the designer sees
   the game much as a new player would; months of tweaking erode that, so
   outside testers restore it (2e, pp. 2-3). [P]
8. **Testers widen as the prototype firms up.** Self for foundations; self and
   confidants for structure; target-audience strangers for formal details and
   refinement; strangers are the most objective (TUM s. 7, 9, secondary). [P]
9. **Session discipline.** A scripted session (intro, warm-up, play, discussion,
   wrap-up); don't explain rules or vision, don't teach or answer, help only if
   the tester is completely stuck; tell testers the game is under test, not them;
   ask for thinking aloud; one-on-one is best, groups bring group dynamics; ask
   targeted, non-leading questions, and not too many (TUM s. 10-17,
   secondary). [P]
10. **What to ask afterwards.** First impression and how it changed; what
    frustrated; where it dragged; what was missing; whether the objective was
    clear; the most important decision made; loopholes found (TUM s. 19-20,
    secondary; matches the book's own Ch. 9-11 headings, 2e ToC). [P]

## Methods and limits

- A textbook built on the USC game design curriculum: practitioner and teaching
  knowledge, not studies. Claims are [P]/[T].
- Partial read. The playtesting chapter's specifics come via one lecture deck
  that credits the 3rd edition; the wording, any "testing for fun versus
  usability" split, and the recruiting details should be checked against the
  book before they are leaned on. The 2e table of contents confirms the chapter
  topics: recruiting, conducting a session, methods, the play matrix, taking
  notes, basic usability techniques, data gathering, test control situations
  (Ch. 9), then functional/complete/balanced (Ch. 10) and fun/accessibility
  (Ch. 11).
- Editions differ (2004 to 2024); the 5e excerpt and the 2e sample agree on the
  core process.

## What this gives the Game Author

- Write the player experience goals before any feature, and test every
  prototype against them, not against the feature list.
- Make the first playable thing out of paper or cards, about the core mechanic
  only, within days of the idea.
- Hold production until the core mechanic plays well on its own.
- Widen the circle of testers as the prototype firms up: yourself, then people
  close to the project, then strangers who match the audience.
- In a session, explain nothing the game must explain itself; watch, take notes,
  ask open questions afterwards.

## Instrument implications

(Kept separate from the guidance above.)
- A playtest without a written experience goal to test against has nothing to
  evaluate; record the goal with every session.
- The tester-by-stage matrix is a check that can be logged: which kind of tester
  saw which stage of prototype.
- Post-play questions should be fixed in advance and non-leading; the same set
  across sessions makes them comparable.

## Feeds

- [[lit/fullerton-tracy]] (upgrade from second-hand; additions in
  `_staging/research-A.md`)
- [[concepts/prototyping]] (primary), [[concepts/playtesting]],
  [[concepts/iterative-design]], [[concepts/design-process-and-approaches]],
  [[concepts/fresh-testers]], [[concepts/core-toy-first]]
