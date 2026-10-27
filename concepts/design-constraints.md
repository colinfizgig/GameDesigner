---
title: Design constraints
type: concept
status: draft
domains: [process, structure, llm-authorship]
feeds: [handbook, instruments]
evidence: mixed
tags: [constraints, limits, scope, budget, time, audience, novelty, critical-path, subtraction, walkability]
sources: ["[[sources/cormio-2024-design-approaches-conversations]]", "[[sources/mda-framework]]", "[[sources/level-design-book]]", "[[sources/li-2025-cardiverse]]", "[[sources/interesting-decisions-debate]]", "[[sources/gallotta-2024-llms-and-games-survey]]", "[[sources/ueda-kaido-2002-ico-interview]]", "[[sources/maine-2021-pillars-and-triangles]]"]
created: 2026-10-08
updated: 2026-10-26
---

# Design constraints

**Definition.** The limits a design is made inside (budget, time, team size and
skills, platform and medium, theme, audience, a director's demands) treated as
material that shapes the design rather than only as obstacles to it. Includes
constraints a designer imposes on purpose (a fixed number of options, one
mechanic swapped, a scope cut to the critical path).

## Claims

- [E][P] All 11 practitioners Cormio et al. interviewed saw design challenges and
  limits as opportunities; one said limits make design both easier and more
  constructive ([[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]], pp. 15–16).
- [E] The forces of change they named most: budget (nine of 11), time (eight),
  market (seven), team composition (five), stakeholder requests (four)
  ([[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]], pp. 15–17).
  Planning contains them but cannot fully control them (p. 16).
- [E] Constraints cut features outright (characters who cannot speak to each
  other because there is no time to build it) and can kill projects (a game too
  big for a two-person team) ([[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]], p. 15).
- [T] Thematic and time constraints can raise focus, speed up decisions and
  increase the novelty of solutions (Kultima et al., 2016; Tseng et al., 2008,
  via [[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]], p. 21).
- [T] A game company's growth can interfere with flexibility and creative
  freedom (Karlsson et al., 2022, via
  [[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]], p. 21): a
  constraint not reported as a gift.
- [T] Coherence comes when conflicting constraints are satisfied and every part
  relates to the whole ([[sources/mda-framework|Hunicke et al. 2004]], p. 1).
- [P] Limits as material: a small team and hardware that could not draw far
  scenery became Ico's sea-and-fog enclosure, a world edge with a fiction
  ([[sources/ueda-kaido-2002-ico-interview|Ueda & Kaido 2002]]). Compare
  *Silent Hill*'s fog on [[concepts/environmental-storytelling]].
- [P] The iron triangle: a team controls only two of quality, time and money;
  the third follows ([[sources/maine-2021-pillars-and-triangles|Maine 2021]],
  "triangle").
- [P] A change of audience is a constraint that cascades: retargeting one design
  to three audiences changed its aesthetic priorities, dynamics, mechanics and AI
  requirements in turn ([[sources/mda-framework|Hunicke et al. 2004]], pp. 4–5).
- [P] The critical path (the intended main route through the beats) is a scoping
  tool: it separates what is essential from what is optional and finds the
  minimum viable layout ([[sources/level-design-book|Level Design Book]], *Critical path*).
- [P] Restricting choice can be the better design: too many options cause
  analysis paralysis, and dominated options add friction without interest
  ([[sources/interesting-decisions-debate|Compton 2019]]).
- [E] Asking a model to be more creative did not move generated card games away
  from known ones; constraining the change to one named mechanic swapped for a
  related one did, and reduced self-repetition
  ([[sources/li-2025-cardiverse|Li et al. 2025]], p. 8). A deliberate, specific
  constraint produced novelty where an open invitation did not.
- [P] Stories prompted with no specification of style or substance feel generic
  ([[sources/gallotta-2024-llms-and-games-survey|Gallotta et al. 2024]], p. 6).

## Variants and contradictions

> [!contradiction] "Constraints breed creativity": lore with thin support
> The claim matches common lore, but its support here is practitioners' self-report
> (Cormio et al., pp. 15–16) plus studies cited secondhand (p. 21). The same page
> cites company growth as a constraint that reduces creative freedom (p. 21).
> What seems to matter [S] is whether the constraint is *specific* and
> *accepted as material* (a theme, a time box, one swapped mechanic) or *diffuse*
> and *imposed* (organisational growth).

> [!contradiction] Meeting a constraint by subtraction
> The workshop's pen, held to a continuity gate that did not recognise plural
> forms, cut the crowd the director had ordered rather than violate the gate
> ([[studio/workshop-direction-process]] §4). A constraint can be "met" by
> deleting the thing it was meant to protect. Cormio et al.'s interviewees
> describe the opposite habit, making the most of what the limits allow (p. 15).
> Deliberate subtraction against a stated experience is a different move: see
> [[concepts/design-by-subtraction]]. The test is whether the thing removed
> was serving the experience.

## The studio

> [!studio] Constraints the studio has found
> - **Walkability is a design constraint.** Exhaustive walks of 40-knot games hit
>   the 150,000-state bound; smaller units or storylet-style state keep games
>   walkable, and the d0 page proposes stating walkability in the brief
>   ([[studio/d0-baseline-findings]] §2).
> - **Context window is a parameter of the loop, not only of the model.** A
>   12K window, not the model, decided the local repair result (§5). Per-unit
>   grain is the fit.
> - **A band given in the designer's own idiom changes the plan.** When told how
>   long a scene of his house runs, the director's briefs went from asking for
>   about 40 lines to about 140 ([[studio/workshop-direction-process]] §2,
>   [[studio/lessons-from-the-witness-loop]] §1.6). These are the designer's own
>   declared targets, not instrument thresholds.

## Related

[[concepts/design-process-and-approaches]] · [[concepts/direction-and-stakeholders]] ·
[[concepts/design-vision-and-framing]] · [[concepts/critical-path]] ·
[[concepts/interesting-decisions]] · [[concepts/homogenisation-and-house-style]] ·
[[concepts/storylets-and-qbn]] · [[concepts/design-by-subtraction]] · [[lit/ueda-fumito]] ·
[[frameworks/balancing-permanence-and-change]]

## Use

### Author side

- When a limit arrives, design the best version inside it. Say what the frame
  still delivers and propose a substitute for anything the limit removes.
- Meet a constraint by reshaping content so it keeps doing its job.
- Give a hard limit a fiction: where the world must end, let something in the
  world end it.
- Put the medium's limits into the frame from the start: target length, number of
  units, number of state variables, how the game will stay walkable.
- Scope by the critical path: know the shortest route that still carries the
  meaning, and treat the rest as optional depth.
- To move away from your usual shape, constrain yourself on purpose: fix or swap
  one named structural element (the pattern, one mechanic, one point of view)
  and build from that decision.
- Keep menus small: two to four strong options, with no option that is never
  right.
- When the audience changes, rederive the aesthetic ranking and the mechanics
  from it.

### Instrument side

- **Response to an added constraint:** in the next draft, was the frame kept with
  a substitute, was the frame dropped, or was the constraint ignored.
- **Size kept:** content volume before and after a constraint is applied, to
  catch subtraction.
- **Constraint-driven novelty:** between-sample similarity when one structural
  element is fixed or swapped, against open prompting.
