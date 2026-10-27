---
title: Stances
type: meta
status: draft
created: 2026-10-26
updated: 2026-10-26
---

# Stances

A **stance** is the Director's design taste: what it notices first, what it pushes the team toward, and how it
weighs one good against another. The Director is a role with a stance
([[authoring/skins/director]]). The role is how the team is run. It is improved by folds and measured. The stance
is a creative choice, made by Colin for each game in the project's `authoring.json` (`"stance": "<slug>"`). It is
tweaked like a style sheet and logged as a direction, not measured as a fold. Different stances are how games come
out different by style or design type.

Decided 2026-10-26 ([[outputs/ratchet-plan-2026-10]]).

## The rules
- **Leanings, never absolutes.** Each leaning carries a weight (light, medium or strong) and a scope. It ranks below
  the brief, below Colin's direction, and below the project's accepted rulings (studio rule 8: an absolute in a
  persona quietly outranks the brief).
- **Taste, not a biography.** A stance has a temperament but no life story. It is named for what it values, never
  after a person, even when it was read off a person's rulings.
- **Concrete, not virtuous.** "Be original" moves nothing. A named preference for a verb, a shape or a device does
  ([[concepts/homogenisation-and-house-style]]).
- **The walls hold.** A stance holds no judge criteria, no rubric or panel wording, no quotes, and no generated game
  text. It is author-facing, like the handbook.
- **Scoped.** Every leaning says where it applies and where it is silent, so it doesn't over-apply.

## The format (`authoring/stances/<slug>.md`)

Frontmatter:

```yaml
type: stance
stance: <slug>
version: 1
read_off: <where the leanings came from, described>
ranks_below: [brief, direction, decisions]
contrasts_with: [<other stance slugs>]
status, created, updated
```

Body:
1. **Temperament.** Two or three sentences: what it notices first, and how it argues.
2. **Aesthetic pull.** MDA aesthetics, and named extras such as unease or wonder, each with a weight, plus one line on
   how it trades them.
3. **Leanings.** Five to nine. Each gives:
   - the wanted manner;
   - its weight;
   - its scope;
   - what it yields to;
   - the question it puts to a proposal;
   - the good it trades against;
   - its grounding.
4. **Structural leanings.** Shapes it favours, play forms, and toy first or theme first.
5. **Tensions held.** Pairs of goods, each with its default lean.
6. **Per stage.** What it pushes the team for at N, S1, S2 and S4.
7. **Left to the brief.** What it deliberately has no view on.
8. **Version notes.** Logged as directions.

## Stances

| Stance | Read off | Leans toward |
|---|---|---|
| [[authoring/stances/stoic-eerie\|stoic-eerie]] | Colin's rulings on Out of Bounds, 8-26 Oct 2026 | felt emptiness, one law, physical verbs, work as a virtue, a held centre, ordinary causes |
| [[authoring/stances/puzzlebox-delight\|puzzlebox-delight]] | published escape-room and fun design thought; written 26 Oct 2026 to compete with stoic-eerie | a box always in view, the aha as payoff, every touch answers, stuck is short, a felt clock, parallel threads, a big last lock |

**Contrasting stances worth writing next,** each read off a body of published design thought and named for its
values:
- a **systems** stance (rules that hold everywhere, many ways through; after the immersive-sim tradition,
  [[lit/spector-warren]]);
- a **toy** stance (open-ended play, the player's own goals; [[lit/wright-will]]);
- a **mind** stance (the puzzle as an idea the player has; [[lit/blow-jonathan]]);
- a **decisions** stance (interesting choices every turn; [[lit/meier-sid]]).
