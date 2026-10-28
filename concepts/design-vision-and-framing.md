---
title: Design vision and framing
type: concept
status: draft
domains: [process, structure, aesthetics, llm-authorship]
feeds: [handbook, instruments]
evidence: mixed
tags: [vision, framing, hook, pillars, cohesion, fixed-vision, promises, ending-guard, house-style, workshop]
sources: ["[[sources/cormio-2024-design-approaches-conversations]]", "[[sources/mda-framework]]", "[[sources/bond-2009-reviews-inform-design]]", "[[sources/church-1999-formal-abstract-design-tools]]", "[[sources/gallotta-2024-llms-and-games-survey]]", "[[sources/anderson-2024-homogenization-creative-ideation]]", "[[sources/li-2025-cardiverse]]", "[[sources/level-design-book]]", "[[sources/maine-2021-pillars-and-triangles]]", "[[sources/macklin-sharp-2016-design-values]]", "[[sources/ueda-kaido-2005-making-of-the-colossi]]", "[[sources/schell-2008-art-of-game-design-lenses]]"]
created: 2026-10-08
updated: 2026-10-28
---

# Design vision and framing

**Definition.** The *vision* is an overarching view of the whole game, set early,
written down, shared by everyone who works on it, and protected while the parts
change. *Framing* (Schön's and Dorst's term, applied to games by Cormio et al.) is
the act of structuring the design problem so that the solution is sought at the
level of the whole experience before any detail is settled. In practice a frame
holds the hook (what a player is being offered), a few pillars, the target
aesthetics, the core systems, the story line, and, for an IF piece, the structure
pattern, tone and final beat.

The vault has no separate `design-pillars` page: pillars are part of the frame
and live here. The studio's design brief caps them at three, each a single
sentence that any proposal can be checked against with a yes or a no
([[studio/studio-mode-architecture]] C2). How practitioners phrase and use
pillars, and their near relatives, design values, is under *Pillars, values
and touchstones* below; the portable, question-shaped cousin is on
[[concepts/design-values-and-lenses]].

**Origin.** Cormio et al.'s "Fixed Vision" category and its reading as problem
framing ([[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]],
pp. 13–14, 20); MDA's aesthetic vocabulary used "like a compass"
([[sources/mda-framework|Hunicke et al. 2004]], p. 3); Larsen's (2018) "vertical before
horizontal", cited by Cormio et al. (p. 20).

## Claims

### Practitioners fix the whole first

- [E] Eight of 11 practitioners start from an overall view and progressively
  define smaller parts; seven of 11 called detail-first work counterproductive
  ([[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]], pp. 13–14, 16).
- [P] One practitioner's start is the *hook*, the thing that sells the game; the
  fundamental systems that embody it come next, smaller parts after
  ([[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]], p. 14).
- [T] The authors read this as problem framing rather than problem solving
  (Schön, Dorst), and as Larsen's priority of "vertical" design (player
  experience, the game as a whole) over "horizontal" design (system detail).
  The elements their interviewees put into the frame (story, main dynamics and
  mechanics, the player's overall experience) resemble Church's design tools,
  Björk's patterns and MDA ([[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]], p. 20).
- [E] Eight of 11 stressed *sharing and preserving* the overall view across the
  team; it stops individual initiative from fragmenting the project
  ([[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]], pp. 17–18).
  Losing it is the mechanism of [[concepts/tunnel-vision]] (p. 17).
- [E] The vision is usually carried by a planning document (the
  [[concepts/game-design-document]]) that guides development
  ([[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]], p. 19).

### Pillars, values and touchstones

- [P] Pillars work best phrased as the *feeling* the game should give, not as
  a feature or genre label: about three, each one active, positive sentence,
  set early (or written late to rescue a drifting project). Every new idea is
  graded as helping, neutral or against them, and they are the main tool for
  cutting under schedule pressure
  ([[sources/maine-2021-pillars-and-triangles|Maine 2021]], "pillars").
- [P] A pillar's "no" means "not this game", not "a bad idea" (Maine 2021).
  Macklin & Sharp give the same rule for design values: a good idea that
  fails the values may belong in another game
  ([[sources/macklin-sharp-2016-design-values|Macklin & Sharp 2016]], p. 1).
- [P] A deliberately off-pillar mechanic can be placed late, once the core
  holds, to unsettle or subvert (Pears 2017, via
  [[sources/maine-2021-pillars-and-triangles|Maine 2021]]).
- [P] *Journey*'s values (loneliness, smallness, awe, a shared response with a
  stranger) held while playtests changed the means: when players competed and
  pushed, the team removed free chat, equalised resources and dropped
  co-operative puzzles (Macklin & Sharp 2016, p. 2). A second source for the
  "fixed vision, changing means" reading (see the callout below).
- [P] Ueda credits holding the design consistent, and returning again and
  again to the original pilot movie, for a result that felt inevitable
  ([[sources/ueda-kaido-2005-making-of-the-colossi|Ueda, Kaido et al. 2005]],
  consistency). A touchstone artefact holds the frame where a document alone
  may not.
- [P] Schell's first lens starts from the experience rather than the game:
  decide the experience, name what is essential to it, and change the game
  when players get a different one
  ([[sources/schell-2008-art-of-game-design-lenses|Schell]], Lens #1,
  excerpt). See [[concepts/design-by-subtraction]].

### Why a frame matters to the product

- [T] Coherence comes when conflicting constraints are satisfied and every part
  relates to the whole ([[sources/mda-framework|Hunicke et al. 2004]], p. 1); the
  aesthetic vocabulary works as a compass for building models of play (p. 3).
- [P] Design tools serve a vision; they are not ends in themselves
  ([[sources/church-1999-formal-abstract-design-tools|Church 1999]], "Ahhh, So What?").
- [E] Reviewers reward cohesion (seamless integration, story tied to gameplay, a
  consistent style) so pervasively that coders found it inside every other
  category; after an ad hoc normalisation it ranks in the top tier
  ([[sources/bond-2009-reviews-inform-design|Bond & Beale 2009]], pp. 420–421; see
  [[concepts/variety-and-cohesion]] for the caveats).

### Why a frame matters to an LLM author

- [P] Stories prompted without any specification of style or substance tend to
  feel generic ([[sources/gallotta-2024-llms-and-games-survey|Gallotta et al. 2024]], p. 6).
- [T] A language model refracts its input through learned patterns, so distinct
  output needs distinct input; the proposed remedy is to draw out an ever more
  specific statement of what the creator wants
  ([[sources/anderson-2024-homogenization-creative-ideation|Anderson et al. 2024]], p. 9; see
  [[concepts/intent-elicitation]]).
- [E] Asking a model to "be more creative" did not move card-game variants away
  from known games; deliberately swapping one named mechanic did
  ([[sources/li-2025-cardiverse|Li et al. 2025]], p. 8). Distinctiveness comes from a
  decision written into the frame, not from an instruction to be original
  ([[concepts/homogenisation-and-house-style]]).

## Variants and contradictions

> [!contradiction] "Fixed vision" and "never a fixed idea", from the same designer
> The practitioner who argues for starting from the hook also says: "You never
> start from a fixed idea" (Cormio et al., 2024, p. 15), meaning that a failing
> solution is simply replaced. The paper's core category resolves it: the
> **vision is fixed and the means are not**
> ([[frameworks/balancing-permanence-and-change]]). *Journey*'s values, held
> through playtests that changed the mechanics, are a second case from a
> different source (Macklin & Sharp 2016, p. 2). This is the most usable rule
> on the page for how the Author should meet a direction.

> [!contradiction] The frame against the built game
> The Level Design Book holds that pacing plans go stale and the playtested game
> must overrule the planned one (*Pacing*, "Against pacing"). Cormio et al.'s
> practitioners protect the vision through development (pp. 13–18). Partial
> reconciliation [S]: what goes stale is the *detailed plan* (beat sheet, layout);
> what is protected is the *frame* (hook, pillars, promises). A frame that is
> contradicted by play is a frame-level change and should be raised as one.

> [!question] How specific should a frame be?
> Anderson et al. and Gallotta et al. argue for more specificity; Cormio et al.'s
> practitioners keep details out of the early frame on purpose (p. 16). Our
> reading [S]: be specific about *what makes this game this game* (the particular
> fear, image, promise, ending) and leave unit detail open.

## The frame in the workshop and the studio

> [!studio] Promises fixed at conception are the frame made auditable
> In the workshop, a utility seat extracts concrete promises from the pitch and
> the director's scenario at conception, and a live ledger audits them scene by
> scene; unlanded promises come back at act boundaries as "where does it land, or
> do you strike it?" ([[studio/workshop-direction-process]] §2, K.2). Before the
> ledger, the tragedy lost its own premise: it staged only 11 of 14 promises while
> every gate passed. With it, 17 of 18 landed, then 18 of 18 (§4). This is
> Cormio et al.'s "preserving the overall view" turned into machinery.

> [!studio] A frame held only in memory decays, even the director's own
> The director drifted from *himself* between scenario and brief: a conceived
> bright finale became a void, and 7 of 23 promises went unlanded. The fix was the
> ending-guard: store the final beat, restate it in the last brief, and ask "what
> plays last?" at every reading ([[studio/workshop-direction-process]] §4,
> [[studio/lessons-from-the-witness-loop]] §1.9). Tone, too, is "priced at
> conception": revision passes moved structure and texture but not tone. So the
> frame should carry tone and the final beat explicitly. Open question on that
> page: which design concepts govern tone at conception for a game.

> [!studio] Without a frame, the model's default shape wins
> Every walkable d0 game came out hub / Open Map, including an 18-hole pitch whose
> natural shape is a string of pearls ([[studio/d0-baseline-findings]] §2). The
> studio brief answers by making the structure pattern a declared part of the
> frame, named from [[frameworks/ashwell-choice-patterns]] and justified against
> the pitch ([[studio/studio-mode-architecture]] C2). Caveat from the d0 page: the
> graph reader's first-match rule and three wayfinding pitches may inflate the
> finding.

> [!studio] Re-conception is written as wants
> The first grave play to earn the tragedy voters came from a fresh commission
> written as wants, not fixes, with the ending left to the director
> ([[studio/workshop-direction-process]] §3). A frame states what the piece is
> for; a list of problems is not a frame.

## Related

[[concepts/design-process-and-approaches]] · [[concepts/direction-and-stakeholders]] ·
[[concepts/variety-and-cohesion]] · [[concepts/tunnel-vision]] ·
[[concepts/game-design-document]] · [[concepts/design-constraints]] ·
[[concepts/aesthetics-of-play]] · [[concepts/intent-elicitation]] ·
[[concepts/homogenisation-and-house-style]] · [[concepts/ludonarrative-fit]] ·
[[concepts/pacing-and-intensity]] · [[frameworks/balancing-permanence-and-change]] ·
[[concepts/design-values-and-lenses]] · [[concepts/design-by-subtraction]] ·
[[frameworks/mda]] · [[frameworks/ashwell-choice-patterns]] ·
[[lit/macklin-and-sharp]] · [[lit/schell-jesse]]

## Use

### Author side

- Write the frame before any part, on one short page: the hook (what a player is
  being offered), up to three pillars each phrased so a proposal can be checked
  yes or no against it, two to four target aesthetics in priority order, the
  structure pattern chosen for this pitch and the reason, the tone, the final
  beat, and what earns each ending.
- Build the frame from this pitch's particulars: its specific fear, place, image
  and promise. Name the obvious shape for the premise, then choose a shape on
  purpose and say why it fits.
- Keep the frame current in one place. When it changes, change the page and note
  who changed it and why.
- Phrase each pillar as a feeling the player should have, so it can judge
  mechanics it does not name; grade each proposal as helping, neutral or
  against, and treat "neutral" as the first thing to cut.
- Before building any unit, say which pillar and which promise it serves.
- Keep a touchstone (the nugget, a pilot scene, an image) and return to it
  when the work drifts.
- Before writing the last unit, restate the final beat and write toward it.
- When a direction arrives, first say whether it touches the frame or only the
  means; absorb means at once, and bring frame changes to Colin as a choice
  between the current frame and the proposed one.
- Keep detail out of the frame. Specific about what makes the game itself, open
  about how each unit gets there.

### Instrument side

- **Frame presence:** does the conception carry each element (hook, pillars,
  aesthetics, pattern, tone, final beat, ending conditions) before the first unit.
- **Frame drift:** vision-level changes between drafts that no direction asked
  for; separate drift from changes Colin requested.
- **Promise landing and striking:** ledger completion, counting struck promises
  separately from landed ones (a ledger can be met by striking).
- **Final-beat match:** the last played page read against the conceived final
  beat.
- **Cohesion signals:** "does not fit" mentions in house reports.
- **Frame specificity:** structural similarity between games from different
  pitches (a frame that does its job should pull them apart).
