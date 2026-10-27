---
title: "Short (2016–2019): Beyond branching, small-scale structures, storylets"
type: source
status: draft
domains: [narrative, choice, structure, systems]
evidence: practitioner
tags: [storylets, qbn, salience, waypoint-narrative, small-scale-structure, cyoa, consent, state]
sources: ["[[sources/ashwell-2015-standard-patterns]]"]
citation: "Short, E. (2016, April 12). Beyond branching: Quality-based, salience-based, and waypoint narrative structures. Emily Short's Interactive Storytelling. https://emshort.blog/2016/04/12/beyond-branching-quality-based-and-salience-based-narrative-structures/ ; Short, E. (2016, November 5). Small-scale structures in CYOA. https://emshort.blog/2016/11/05/small-scale-structures-in-cyoa/ ; Short, E. (2019, November 29). Storylets: You want them. https://emshort.blog/2019/11/29/storylets-you-want-them/"
url: https://emshort.blog/2019/11/29/storylets-you-want-them/
raw_artifact: raw/web/short-emily-choice-structures.md
license: not stated (concepts only)
created: 2026-10-08
updated: 2026-10-08
---

# Short (2016–2019): Beyond branching, small-scale structures, storylets

**Citation.** Three posts on *Emily Short's Interactive Storytelling*: "Beyond Branching" (2016a), "Small-Scale Structures in CYOA" (2016b), "Storylets: You Want Them" (2019). Combined here as one body of work.

> [!note] Locators
> Web posts with no page numbers. Claims cite post (year letter) and section heading.

## Summary

Emily Short, a leading IF author and narrative designer, writes the most cited practitioner account of what lies beyond the branching tree. "Beyond Branching" contrasts three state-driven alternatives: quality-based narrative (QBN), salience-based selection and waypoint conversation. "Storylets" then defines the storylet (content, prerequisites, effects) as the common building block and shows that most of Ashwell's structural patterns can be rebuilt from storylets. "Small-Scale Structures" works at the other end of the scale, naming local choice idioms that give a single decision more texture: confirmation steps, track-switching, scored montages, re-enterable conversation hubs. Taken together, the posts give a working designer's vocabulary from the whole-work engine down to the single choice.

## Key claims

1. **Branching scales badly.** Each decision point multiplies content, which drives designers toward other structures (2016a, introduction). [P]
2. **QBN: state gates content.** Numeric qualities decide which storylets are available; the player chooses among what is available, not the order of everything. It is modular and handles non-linear discovery well, but needs a high content threshold before it feels alive, and story progress must be tracked by hand (2016a, Quality-Based Narrative). [P]
3. **Salience: the system picks the best fit.** Content is chosen by how well it matches the current situation (examples: Left 4 Dead, Firewatch, King of Chicago). Easy to author incrementally, responsive and light on consequence tracking, but weak on dramatic arc and hard to test rigorously (2016a, Salience-Based Narrative). [P]
4. **Waypoint narrative heals toward the plot.** An NPC pathfinds a conversation toward trigger topics while the player can pull it off course, so extra content enriches routes rather than multiplying branches (2016a, Waypoint Narrative). [P]
5. **A storylet is content + prerequisites + effects.** Storylets are atomic, robust and recombinable, so content can be added late and threads can interlock (2019, definition). [P]
6. **Storylets subsume most patterns.** Gauntlet, branch and bottleneck, sorting hat, loop and grow and geography-based layouts can all be expressed as storylets; the time cave is the awkward case, since every node needs unique flags (2019, structures section). [P]
7. **Storylets connect to game systems.** Resource gates, skill gates and casual play can feed storylet prerequisites, so narrative pays off how the player performed (2019, video game section). [P]
8. **Local idioms add tension without branching.** Confirmation-required and track-switching choices stretch one binary decision across several beats and let the player waver, which adds weight and simulates inner conflict (2016b, first two structures). [P]
9. **Opt-in makes consequences fair.** When the player has confirmed a risky course several times, a bad outcome reads as their own doing (2016b, Confirmation-required Choice). [P]
10. **Scored montages and re-enterable hubs.** A run of related choices can be tallied into one outcome, and a revisitable conversation node turns exposition into exploration (2016b, Scored Choice; Re-enterable Conversation Node). [P]

## Methods and limits

- Practitioner essays grounded in the author's design work (Versu, Fallen London writing, consulting) and wide play. No player data.
- Experience claims are expert judgement. "Salience" and "waypoint" are her coinages and not widely standardised.

## What this gives the Game Author

- **Choose the engine, not only the shape.** Decide whether a project is branch-first (ink weave and knots), storylet-first (state-gated units) or a hybrid, before outlining.
- **Write storylets as three fields.** For each unit: what it says, when it may appear, what it changes. If a unit has no effect, ask what it is for.
- **Reach the content threshold before judging a storylet design.** A storylet system with too few units feels thin; prototype with enough cards to see recombination.
- **Use local idioms to give single choices weight.** For a grave decision, ask for confirmation across beats, or let the player switch tracks while the cost grows. Tally a montage of small choices into one outcome instead of branching each.
- **Get consent before punishing.** Let the player opt in to danger visibly, more than once, before the story turns against them.
- **Turn exposition into a hub.** Make information a revisitable node of topics, closed by a clear move-on option.

## Instrument implications

(Kept separate from the guidance above.)
- **Storylet coverage and reachability:** for a storylet design, compute which units are reachable from which states, and flag units no reachable state can unlock.
- **Effect-less unit count:** share of units with no state change.
- **Opt-in count before negative outcomes:** for each bad ending or major loss, count the explicit player confirmations on the path to it.
- **Arc shape under salience:** for system-selected content, plot intensity or plot-progress over a run and test whether a dramatic arc survives.

## Feeds

- [[concepts/storylets-and-qbn]] (primary)
- [[concepts/branching-structure]]
- [[concepts/meaningful-choice]], [[concepts/player-intention]]
- [[concepts/choice-idioms-small-scale]] (new: local choice idioms)
- [[frameworks/ashwell-choice-patterns]]
- [[lit/short-emily]]
