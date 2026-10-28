---
title: Structure and state
type: handbook
status: draft
compiled_from: ["[[concepts/branching-structure]]", "[[concepts/storylets-and-qbn]]", "[[concepts/resource-narrative]]", "[[concepts/state-tracking]]", "[[concepts/gating-and-lock-and-key]]", "[[concepts/critical-path]]", "[[concepts/drama-management]]", "[[concepts/consistency-and-state-errors]]", "[[frameworks/ashwell-choice-patterns]]", "[[frameworks/level-design-book]]"]
created: 2026-10-08
updated: 2026-10-28
---

# Structure and state

This page helps the Author choose a whole-work shape and plan the state that carries choices through it. It covers patterns, storylets, gating, the spine, and the ink habits that keep a structure from stranding the player.

## Practices

1. **Choose the shape before the scenes, and argue it from the pitch.** Name the dominant pattern from Ashwell's eight (time cave, gauntlet, branch and bottleneck, quest, open map, sorting hat, floating modules, loop and grow) and any secondary one. Name the shape you would reach for by habit, and choose against it when the pitch asks for something else. Match shape to feeling: time cave for possibility and replay, gauntlet for peril, branch and bottleneck for a character who changes, quest or open map for exploration, loop and grow for routine and slow revelation, with a fictional reason for the repetition. Estimate passage counts before committing. (a practitioner taxonomy, no player data: [[frameworks/ashwell-choice-patterns]], [[concepts/branching-structure]])

2. **Decide branch-first, storylet-first or hybrid.** A pitch about pressure that builds or relationships that shift often suits a pool of state-gated units better than a map of places. Write each unit as three things: what it says, when it may appear, what it changes. Run a few sequenced arcs through the pool so it has a spine, retire finished threads with state, and write each unit to read correctly whatever came before. Expect a pool to feel thin until it is fairly large. (practitioner experience: [[concepts/storylets-and-qbn]], [[concepts/drama-management]])

3. **Let structure re-converge and state remember.** Branching at every choice doubles the content each time; the working answer is delayed branching, where early choices write state and later scenes read it and diverge. At every merge, list the variables that must survive it and the scenes that will read them. A bottleneck that carries no state erases every choice before it. Where a route does split, branch on what the protagonist wants, so the new route has its own direction, and give each real fork enough weight on the page that the player sees it is one. (common practice; branching on wants from one study of generated stories, fork visibility from one interview: [[concepts/branching-structure]], [[frameworks/ashwell-choice-patterns]])

4. **Plan state before prose: written, then later read.** List each variable, its kind (progress, trait, value, relationship, resource, knowledge), the scenes that write it and the scenes that read it, and keep the list current while drafting. Every variable you write should be read somewhere later, or the choice that wrote it silently does nothing; every condition you test should be set on every route that reaches the test. Use ink's visit counts before inventing a flag. Add a variable only when its payoff is planned, since each one multiplies the states you must play through to trust the piece. (practitioner craft: [[concepts/state-tracking]])

5. **Turn every fact later text depends on into declared state.** Who is alive, what is held, which door is open, what the player has learned: set it where it happens, and have later text read it instead of assuming it. When a passage can be reached from several directions, read it once as if arriving by each. Use one name for each person and place throughout, and rename everywhere at once. Keep a written list of the promises the story makes and where each pays off on every route. Build any recap, summary or narration of the player's deeds from what the state records, so it tells the story this player made. (well supported for live machine narration, which drifts without explicit state; our inference for fixed text, with one critic's report of a shipped game: [[concepts/consistency-and-state-errors]], [[concepts/state-tracking]])

6. **Make the central tensions into tracked values.** Prefer opposed pairs, and let each act both move and test them. Keep spendable resources apart from progress and traits; choose resources whose scarcity is the theme, and keep them scarce enough that spending one is a decision. Let scenes arise from high and low states, not only from plot position, so resource and relationship states produce the story's turns. Where a choice is moral, keep the resource payoff from quietly settling it unless that is the piece's point. Tune scarcity by running the economy through many plays before writing around it: aim to keep a typical player just short, and place relief where the curve would otherwise fall through. (practitioner craft; tuning from one designer's devlog: [[concepts/state-tracking]], [[concepts/resource-narrative]], [[concepts/drama-management]])

7. **Show the lock before the key, and make every key reachable before its lock.** Let the player meet the sealed door or the wary guard first, and recall the obstacle when the means appears. Trace each route that arrives at a lock and make sure its key lies on that route. Mix strictness: some conditions every route meets, some most players meet, some only the curious find. Reward return with a shortcut or a changed welcome, and close finished storylines with state so they stay closed. (level-design practice: [[concepts/gating-and-lock-and-key]], [[frameworks/level-design-book]])

8. **Name the spine.** The critical path is the shortest route that still carries the meaning: the turning points every run reaches, or a declared alternative to each. Fix the turning points before the routes between them, hang optional depth off the spine, and state what earns each ending. Make the promised ending reachable by a player who plays for it. When the player leaves the spine, answer in stages (notice, lure, guide, give way) so that straying makes content rather than failure. Make sure the events the spine needs happen on every route with a ladder of fallback triggers, and offer fresh leads when the player has stalled. (practitioner craft, plus one study of generated branching stories; straying and fallbacks from a critical reading and two developer accounts: [[concepts/critical-path]], [[concepts/drama-management]], [[concepts/branching-structure]])

9. **In ink, build hubs that cannot run dry.** Branch locally in weave and gather back; give each scene a clear way in and out; end every knot in a divert, a choice or an ending. Once-only choices at a hub the player re-enters are used up after a few visits and strand the player there. Make hub choices sticky, or add a fallback choice, and always offer a clear way to move on. (ink's documented behaviour and practitioner craft: [[concepts/branching-structure]], [[concepts/choice-idioms-small-scale]])

10. **Write every condition as exact state.** The same situation should always open the same content; vagueness in a condition becomes unpredictability in play. (practitioner experience and one small authoring study: [[concepts/drama-management]], [[concepts/storylets-and-qbn]])

## Tensions to hold

**Show the numbers or hide them?** Choice of Games shows stats so players can plan; Ingold dislikes notices of changed variables because they expose the designer. Both show consequence in the fiction. A brief built on strategic choices leans visible; a mood or character piece leans hidden.

**Spine first or space first?** The critical path scopes a work, yet the same book warns that path-first design can feel artificial. Usually fix the turning points and leave the routes open; for a pitch about wandering, build the space and find the route inside it.

**Does curiosity pay or cost?** Level design treats finding the key as the reward; weird and cosmic-horror work can make knowledge the harm. The genre and target feeling in the brief decide.

**Patterns as aids, not laws.** Real works mix patterns at different scales, and a typology overused feels artificial. Name a pattern to choose deliberately, then let the pitch bend it.

## Questions to ask the director

- Which structural pattern fits his idea of the piece, and would the habitual shape be acceptable here?
- What target length, which sets how many units the shape can afford?
- Visible stats or hidden state?
- Which facts and promises must hold on every route, and which endings are fixed?
- In this piece, does curiosity reward the player or cost them?
