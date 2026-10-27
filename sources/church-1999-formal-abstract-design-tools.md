---
title: "Church (1999): Formal Abstract Design Tools"
type: source
status: draft
domains: [choice, mechanics, narrative, process]
evidence: practitioner
tags: [fadt, intention, perceivable-consequence, story, design-vocabulary, looking-glass, mario-64]
sources: []
citation: "Church, D. (1999, July 16). Formal abstract design tools. Game Developer. https://www.gamedeveloper.com/design/formal-abstract-design-tools"
url: https://www.gamedeveloper.com/design/formal-abstract-design-tools
raw_artifact: raw/web/church-1999-formal-abstract-design-tools.md
license: not stated (concepts only)
created: 2026-10-08
updated: 2026-10-08
---

# Church (1999): Formal Abstract Design Tools

**Citation.** Church, D. (1999). Formal abstract design tools. *Game Developer* magazine; web reprint at gamedeveloper.com.

> [!note] Locators
> The web reprint has no page numbers; claims cite section headings.

## Summary

A founding essay of game-design vocabulary. Church, a designer from Looking Glass Studios, argues that design has no shared language, so discoveries stay trapped in single genres. He proposes "formal abstract design tools" (FADTs): named, genre-independent concepts a designer can reach for deliberately. He offers three: **intention** (players forming their own implementable plans from their reading of the situation), **perceivable consequence** (the world reacting clearly enough that players see the result of what they did and why), and **story** (the binding narrative thread, designer-led or player-led). His central observation is that tools can conflict: strong designer-driven story tends to suppress intention and consequence, and some games resolve this by giving each tool its own mode of play.

## Key claims

1. **Design needs a vocabulary.** Without shared, precise terms, designers cannot analyse beyond "fun / not fun" or move lessons across genres (How Do We Talk About Games?; A Language Without Borders). [P]
2. **Intention: the player's own plan.** Good play lets the player make a plan of their own devising in response to the current situation and carry it out (Mario 64 Game Play). [P]
3. **Perceivable consequence: a legible reaction.** The world must respond clearly to the player's action, so the player can see what happened and why (Mario 64 Game Play). [P]
4. **Consistency enables both.** In Mario 64, consistent controls and physics and several visible goals let players form plans, and failures make sense, so players learn rather than feel cheated (Mario 64 Game Play). [P]
5. **Story is a tool too.** The narrative thread can be authored or arise from play (sports games), and it drives the player toward completion (Same Tools, Different Games). [P]
6. **Story and intention pull against each other.** The more the designer dictates events, the less room for player plans and visible consequences; classic adventure games trade intention for story (Using Multiple Tools: Cooperation, Conflict, Confusion). [P]
7. **Separate the tools by mode to keep both.** JRPGs run story in exploration and cutscenes and intention-plus-consequence in combat, so neither compromises the other (Concrete Cases of Multiple Tool Use). [P]
8. **Tools serve a vision.** They are for analysis and deliberate use, not ingredients to mix for their own sake (Ahhh, So What?). [P]

## Methods and limits

- Practitioner argument by example from late-1990s games. No data.
- Only three tools are worked out; Church invites the field to add more. Later frameworks (MDA, Björk and Holopainen patterns) took up the call.
- Written for real-time 3D action games. Applying "perceivable consequence" to choice-based text needs translation: consequence is shown in prose, often after a delay.

## What this gives the Game Author

- **Give the player something to plan with.** Before a significant choice, make sure the player knows enough about the situation (stakes, likely reactions, their own standing) to form an intention, not just guess.
- **Show the consequence where the player can see it.** After a choice, let the text register the effect, near-term and in terms the player can trace back to what they chose.
- **Decide where story leads and where the player leads.** Mark scenes where the plot is fixed (story tool) and scenes where the player's plan drives events (intention tool); do not blur the two by pretending a fixed scene is open.
- **Keep the world's rules consistent.** If a trait, relationship or resource behaved one way earlier, it should behave the same way later, so the player can reason forward.

## Instrument implications

(Kept separate from the guidance above.)
- **Pre-choice legibility:** can a reader, from the text before a choice, state what each option is likely to do? Compare predictions with outcomes (a prospective/retrospective check like Mawhorter et al.'s).
- **Consequence visibility latency:** number of passages between a choice and the first text that reflects it.
- **Rule consistency audit:** for each variable, check that tests of it point the same way across the work.
- **Story/intention map:** label each scene as authored-fixed or player-driven, and check the proportion against the brief.

## Feeds

- [[frameworks/formal-abstract-design-tools]] (primary)
- [[concepts/player-intention]]
- [[concepts/feedback-and-legibility]] (perceivable consequence)
- [[concepts/meaningful-choice]], [[concepts/ludonarrative-fit]] (story vs intention tension)
- [[lit/church-doug]]
