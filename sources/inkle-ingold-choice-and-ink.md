---
title: "inkle / Ingold: Choice as hook and responsibility; the ink weave"
type: source
status: draft
domains: [narrative, choice, structure, process]
evidence: practitioner
tags: [ink, inkle, weave, gathers, visit-counts, state, choice-philosophy, 80-days, heavens-vault, sorcery]
sources: ["[[sources/ashwell-2015-standard-patterns]]"]
citation: "Gross, P. M. J. (2021, February 18). Should games have meaningful choices? Game Developer. https://www.gamedeveloper.com/design/should-games-have-meaningful-choices- ; Behar, R. (2026, April 1). Inkle's Jon Ingold on the craft of narrative design. Narrative News. https://narrativenews.substack.com/p/inkles-jon-ingold-on-the-craft-of ; inkle. (n.d.). Writing with ink [Documentation]. GitHub. https://github.com/inkle/ink/blob/master/Documentation/WritingWithInk.md"
url: https://github.com/inkle/ink/blob/master/Documentation/WritingWithInk.md
raw_artifact: raw/web/inkle-ingold-choice-and-ink.md
license: "ink docs: MIT (repository licence); press report and interview: not stated"
created: 2026-10-08
updated: 2026-10-08
---

# inkle / Ingold: Choice as hook and responsibility; the ink weave

**Citation.** Gross (2021), reporting Jon Ingold; Behar (2026), interview with Ingold; inkle, *Writing with ink* (official ink documentation, living document).

> [!warning] Secondhand for Ingold's views
> Ingold's choice philosophy here comes through a journalist's report (2021) and an interview (2026), not his own essays. His book *The Game Narrative Kaleidoscope* and GDC talks ("Adventures in Text", 2015; "Narrative Sorcery", 2017; 80 Days post-mortem) were not opened; only abstracts or listings were reached. Treat claims 1–4 as reported practitioner opinion.

## Summary

inkle (80 Days, Heaven's Vault, Sorcery!, Overboard!) is the studio behind ink, the scripting language this vault's Game Author writes in. This source pairs two things. First, Jon Ingold's reported position on choice: choices need not branch the plot to matter; their job is to hook the player and make them feel responsible, and the craft is in how the text responds between fixed entry and exit points. Second, the ink documentation, which encodes inkle's working practice in syntax: weave and gathers for local branching that always re-converges, visit counts that make every passage a remembered fact, once-only and sticky choices, LISTs for compact state, and tunnels and threads for reuse. The language is a design argument: branch often, merge always, remember everything.

## Key claims

1. **Choices hook and assign responsibility.** Ingold's reported view is that a choice's main work is to draw the player in and to make them own the outcome, not to produce a large divergence (Gross, 2021). [P]
2. **One entry, one exit per scene.** inkle scenes are commonly bounded; variation lives in the emotional interplay inside the scene (Gross, 2021). [P]
3. **Hide the machinery.** Ingold dislikes explicit notifications of changed variables, because they break immersion by exposing the designer (Gross, 2021). [P]
4. **No total control.** A story that lets the player do anything has nothing to give back; it should respond with surprise (Gross, 2021). [P]
5. **Respect attention and treat dialogue as exchange.** Keep text to about a screen; trade short turns as in improv; branch organically within known plot constraints; find thematic meaning in revision (Behar, 2026). [P]
6. **Weave cannot leave loose ends.** In a basic weave the flow always falls downward to a gather, so branching dialogue stays testable by eye and every path rejoins (ink docs, Part 2: Weave). [P]
7. **Every knot remembers.** Visit counts turn each knot or stitch into an integer the story can test, so prior experience can gate or colour later text without explicit flags (ink docs, Part 1: Game queries / read counts). [P]
8. **Once-only vs sticky vs fallback choices.** Default choices vanish after use; sticky ones persist; fallback choices fire when nothing else is available and keep loops from dead-ending (ink docs, Part 1: Choices; Part 2). [P]
9. **LISTs contain combinatorial state.** Multi-valued state (who is present, what is known) is held compactly rather than in many booleans (ink docs, Part 5: Advanced State Tracking). [P]
10. **Defensive, order-independent writing for open structures.** For open-world Sorcery!, content was scripted to make sense whatever order the player met it in (GDC 2017 session abstract only; talk not viewed). [P]

## Methods and limits

- Opinion and documentation, not research. The docs are prescriptive about the tool, and their design claims are inkle's.
- Ingold's views are filtered through two writers; wording and emphasis may be theirs.

## What this gives the Game Author

- **Treat a choice's first duty as engagement and ownership.** Before asking "what does this change later?", ask "does this make the player lean in, and will they feel they did it?"
- **Write bounded scenes.** Give each knot a clear way in and out; spend effort on how the text answers each option inside the scene.
- **Acknowledge in the fiction, not in the UI.** Let characters and narration register what the player did; avoid meta-messages about memory.
- **Branch in weave, merge at gathers.** Use nested choices for local texture and always fall back to a gather; save divergent knots for the few choices that earn them.
- **Use read counts before inventing flags.** Test whether a knot was seen before adding a variable.
- **Hold rich state in LISTs.** Track who knows what and who is where as list values.
- **Write order-independent text where the structure is open.** Check that each unit reads correctly whichever of its neighbours came first.

## Instrument implications

(Kept separate from the guidance above.)
- **Acknowledgement rate:** share of choices whose immediate next passage differs by option (the option is answered in the text), separate from whether it branches.
- **Loose-end and dead-end lint:** ink compiler warnings, choices with no fallback in loops, knots with no exit.
- **Read-count reuse:** number of conditionals that test visit counts; an index of how much the text remembers.
- **Order-sensitivity test:** for open structures, permute unit order in simulation and flag continuity errors.

## Feeds

- [[concepts/meaningful-choice]] (choice as hook and responsibility)
- [[concepts/false-choice]] (the illusion debate; Ingold is a "need not branch" voice)
- [[concepts/branching-structure]] (weave, gathers, merges)
- [[concepts/state-tracking]] (new: visit counts, LISTs)
- [[concepts/storylets-and-qbn]] (order-independent units)
- [[lit/ingold-jon]], [[lit/inkle]]
