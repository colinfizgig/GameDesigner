---
title: "Dubbelman (2016): Narrative Game Mechanics"
type: source
status: draft
domains: [narrative, mechanics, choice, systems]
evidence: theoretical
tags: [narrative-game-mechanics, cognitive-narratology, mechanics-as-verbs, case-study, moral-dilemma, characterization]
sources: []
citation: "Dubbelman, T. (2016). Narrative game mechanics. In F. Nack & A. S. Gordon (Eds.), Interactive storytelling: 9th International Conference on Interactive Digital Storytelling, ICIDS 2016 (Lecture Notes in Computer Science, Vol. 10045, pp. 39–50). Springer. https://doi.org/10.1007/978-3-319-48279-8_4"
doi: 10.1007/978-3-319-48279-8_4
citation_note: "Year, venue, pages and DOI VERIFIED 2026-10-08 against the Crossref record for 10.1007/978-3-319-48279-8_4 (Dubbelman, 'Narrative Game Mechanics', Interactive Storytelling, LNCS, pp. 39-50, 2016). Editors not checked."
raw_artifact: ["raw/papers/narrative-game-mechanics-dubbelman.pdf", "raw/text/narrative-game-mechanics-dubbelman.txt"]
license: unknown (author manuscript of a Springer LNCS chapter; private study only)
created: 2026-10-08
updated: 2026-10-08
---

# Dubbelman (2016): Narrative Game Mechanics

**Citation.** Dubbelman, T. (2016). Narrative game mechanics. In F. Nack & A. S. Gordon (Eds.), *Interactive storytelling: ICIDS 2016* (LNCS 10045, pp. 39–50). Springer. https://doi.org/10.1007/978-3-319-48279-8_4. *(Year, venue, pages and DOI verified against Crossref; see `citation_note`.)*

> [!note] Page numbers
> Citations use the **printed page numbers 39–50**, which appear in the extract (PDF p. 1 = p. 39, so printed = PDF + 38).

## Summary

A design-education paper from HKU Utrecht. It argues that game mechanics are among the strongest narrative devices a designer has, and that narrative designers waste them by adopting genre mechanics and then hanging story on cutscenes, dialogue and environmental storytelling. Dubbelman drops the classical definition of narrative as *recounting* past events, which games fit poorly, and adopts Marie-Laure Ryan's cognitive view: a story is a mental construct the player builds in real time, intellectual and visceral at once, in response to a text. On that view, mechanics and rules that produce events also produce narrative. Following Sicart and Järvinen, mechanics are verbs available to agents (player *and* NPCs), and rules are the possibility space and state transitions around them. He defines **narrative game mechanics** as mechanics that invite agents, the player included, to act in ways that help the player build engaging stories and fictional worlds in their embodied mind. Three close-play cases illustrate three kinds of story event: tension through spatial conflict (*Left 4 Dead 2*), empathy through characterization (*The Last of Us: Left Behind*), and moral dilemmas through player choice (*Papers, Please*).

## Key claims

1. **Mechanics are an under-used narrative device.** In his teaching experience, student designers pick familiar genre mechanics first and build narrative around them with other devices. That limits which story events can happen at all (p. 39). In his words, mechanics are "one of the most powerful narrative devices" designers have (Dubbelman, 2016, p. 39). [P]
2. **Narrative as real-time mental construct.** Classical narratology treats narrative as recounting by a narrator, which games do not do. Cognitive narratology (Ryan, Herman, Bordwell) locates story in the interpreter's mind, built during the experience itself, with both cognitive and affective content (pp. 40–41). [T]
3. **Mechanics determine the stories players can have.** Environmental storytelling informs the player, but mechanics set what the player can and cannot do in the environment. Dubbelman argues this, more than any other device, decides which stories get experienced (p. 41). [T]
4. **Mechanics are verbs; rules are the possibility space.** Mechanics are methods any agent can invoke, NPCs included. Rules frame the space and govern transitions between states. He gives a working formula: *[agent] can [action] by [input] and/but will [state change] if [condition]* (p. 42). [T]
5. **Definition.** Narrative game mechanics invite game agents, including the player, to perform actions that support the construction of engaging stories and fictional worlds in the player's embodied mind (p. 43; restated p. 49). [T]
6. **Influence, not determination.** Mechanics and rules raise the *chance* that particular story events unfold. The designer influences characters' behaviour but cannot dictate it as a novelist can (pp. 43, 49). [T]
7. **A story event needs a cluster of mechanics and rules.** In *Left 4 Dead 2* the "survivor cut off from the group" event comes from many parts working together: resource scarcity, items placed off the main path, low-visibility maze-like levels, the incapacitate mechanic, and special infected (Smoker, Charger) that drag one survivor away (pp. 45–46). [T]
8. **Recontextualizing core verbs for characterization.** *Left Behind* reuses its combat verbs (throwing, shooting) in playful contexts, such as a window-smashing contest and a water-pistol fight, to show the two girls' personalities and friendship. It needs few cutscenes because the verbs stay the same and only the context changes (pp. 46–47). [T]
9. **Planned vs emergent structure.** *Left 4 Dead 2* is mainly emergent: which events happen, and where, follows from play. *Left Behind* is mainly planned: authors fix the events and mechanics make the player enact them (p. 46). [T]
10. **Unconventional mechanics yield uncommon stories.** In *Papers, Please*, inspection-and-stamp verbs combine with an income rule, a time rule, family needs and rules that grow stricter each day. Together they generate moral dilemmas and divergent story types (law-abiding citizen, Good Samaritan, corrupt officer, desperate father), driven mainly by the system and only secondarily by scripts (pp. 47–48). [T]

## Methods and limits

- **Method:** theoretical synthesis (cognitive narratology plus formal mechanics theory), then qualitative object analysis of three commercial games. He played each repeatedly, mapped input/output patterns, varied play styles, and checked against developer and player comments online (p. 44).
- **Limits (several stated by the author, p. 44):** one analyst's playthroughs; the games are black boxes, so mechanics may be missed; protostories beyond those he experienced are not covered; no user data, developer interviews or quantitative tests. Analysis stays at the level of single story events, not how events chain into plots (p. 43). Three AAA/indie action and sim titles from 2009–2014, with no choice-based IF. "Engaging" is left undefined on purpose, with a nod to cultural variation (p. 43). The definition has trouble discriminating: almost any mechanic in a game with characters and a world could qualify.

## What this gives the Game Author

- **Write unit briefs in Dubbelman's verb formula.** For each choice: *who* can *do what* by *which option* and will *change which state* if *which condition holds*. This matches the Author's unit-brief discipline and makes the narrative work of each choice explicit. Include NPC moves too: an NPC's "verb" is a rule such as "if trust falls below 2, she takes the boat alone."
- **Choose verbs from the wanted experience, not from a genre template.** Before any text, name the story events the piece needs (separation, betrayal, mercy under pressure). Then ask which player and NPC verbs, and which state rules, would make those events *likely*.
- **Engineer probability, not certainty.** For an emergent-leaning design, cluster several pressures that push toward the target event: scarcity variables, time or turn limits, a vulnerability state, an NPC rule that isolates. Record in the brief which levers make it likely, and keep a planned fallback beat for the promise ledger if it never fires.
- **Reuse a verb in a new context to characterize.** Once players know a choice-type (who to trust, what to give up, what to tell), restage it in a low-stakes, playful scene so the same act reveals character instead of strategy. The cost is small and the payoff is relational.
- **Build dilemmas from state pressure, not only from scripted moral set-pieces.** Following *Papers, Please*: a recurring task, a resource that dependants need, rules that tighten over time, and individual cases that set the rules against compassion. In ink this is a day-loop with ledger variables. The dilemma then *arrives* from the player's own accumulated state.
- **Decide planned vs emergent per segment.** Planned segments use mechanics to have the player enact fixed beats. Emergent segments let state produce the beats. Mark which is which in the brief.
- **Let the possible "story types" be readable.** When a system can produce several distinct protagonists (lawful, merciful, corrupt, desperate), make sure the state model can actually reach each, and that the text names the type the player is becoming.

## Instrument implications

(Kept separate from the guidance above.)
- **Event incidence across runs:** for each designed target event, log how often it actually occurs across many playthroughs (real or simulated) and under which state paths. A planned event should fire about every time. An emergent one should fire often but not always.
- **Story-type distribution:** classify end states into the brief's named protagonist types and check how spread out they are. Collapse onto one type suggests the system has a dominant strategy.
- **Verb reuse map:** count each choice-type's appearances across contexts (tense vs playful, strategic vs expressive) as a measure of recontextualization.
- **Systemic-dilemma check:** for dilemma beats, test whether the trade-off is real in the state model (both options cost something the player values) or only in the prose.
- **Player-reported story:** ask players afterwards to retell what happened. Dubbelman's account predicts that retold events will follow mechanic-driven state changes more than scripted lines. (The paper does not test this.)

## Feeds

- [[concepts/narrative-game-mechanics]] (primary)
- [[concepts/embedded-vs-emergent-narrative]] (planned vs emergent structure)
- [[concepts/ludonarrative-fit]]
- [[concepts/narrativity-of-play]] (cognitive definition)
- [[concepts/mechanic-recontextualization]] (new)
- [[concepts/systemic-dilemmas]] (new)
- [[concepts/meaningful-choice]], [[concepts/environmental-storytelling]], [[concepts/character-and-companions]]
- [[frameworks/mechanics-as-verbs]] (new: Sicart/Järvinen formula)
- [[lit/dubbelman-teun]], [[lit/ryan-marie-laure]]
