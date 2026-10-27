---
title: Narrative game mechanics
type: concept
status: draft
domains: [narrative, mechanics, choice, systems]
feeds: [handbook, instruments]
evidence: theoretical
tags: [narrative-game-mechanics, mechanics-as-verbs, story-events, cognitive-narratology, resource-narrative, systemic-story, characters-vs-mechanics]
sources: ["[[sources/dubbelman-2016-narrative-game-mechanics]]", "[[sources/aarseth-2012-narrative-theory-of-games]]", "[[sources/lu-2026-narrative-and-sdt]]", "[[sources/mda-framework]]", "[[sources/failbetter-kennedy-qbn-resource-narrative]]", "[[sources/perron-2012-silent-hill-terror-engine]]", "[[sources/haahr-2023-lovecraftian-horror-story-driven-games]]", "[[sources/church-1999-formal-abstract-design-tools]]", "[[sources/bond-2009-reviews-inform-design]]"]
created: 2026-10-08
updated: 2026-10-08
---

# Narrative game mechanics

**Definition.** Mechanics (the verbs open to the player *and* to non-player
characters) together with the rules and state changes around them, chosen and
tuned so that acting with them produces the story events a piece needs. The
story is carried by what agents do and what changes as a result, not only by
narration, cutscenes or dialogue hung around a generic play loop. In
choice-based IF the mechanics are the options offered, the state each option
writes, the conditions each later passage reads, and the rules by which NPCs
act on that state.

## Origin

- **Dubbelman (2016)** names and develops the idea. He joins cognitive
  narratology (Ryan: a story is a mental construct the player builds in real
  time) to Sicart's and Järvinen's formal account of mechanics as methods any
  agent can invoke on the game state. See [[frameworks/mechanics-as-verbs]]
  for his working formula.
- **MDA (2004)** had already placed dramatic tension at the level of
  *dynamics*: something the running system produces, not something the
  writing adds ([[frameworks/mda]]).
- **Kennedy (2017)** reaches the same place from practice with *resource
  narrative*: story events should seem to grow out of the state of a few
  scarce, themed resources ([[concepts/resource-narrative]]).
- **Horror scholarship** (Perron 2012, Haahr 2023) supplies the strongest
  genre case: fear that is made by what the player does, and verbs chosen
  to enact a genre's meaning.

## Claims

### What mechanics do for story

- [P] In Dubbelman's teaching experience, narrative-design students start
  from familiar genre mechanics and then attach story through other devices,
  which limits which story events can happen at all; he calls mechanics "one
  of the most powerful narrative devices" designers have
  ([[sources/dubbelman-2016-narrative-game-mechanics|Dubbelman 2016]], p. 39).
- [T] Environmental storytelling informs the player, but mechanics set what
  the player can and cannot do in that environment, and that, more than
  anything else, decides which stories the player experiences
  ([[sources/dubbelman-2016-narrative-game-mechanics|Dubbelman 2016]], p. 41).
- [T] Definition: narrative game mechanics invite agents, the player included,
  to perform actions that support the player's construction of engaging
  stories and fictional worlds in their embodied mind
  ([[sources/dubbelman-2016-narrative-game-mechanics|Dubbelman 2016]], pp. 43, 49).
- [T] They never work alone. Dubbelman says they always operate in tandem
  with scripts, cutscenes, dialogue, environmental storytelling, character
  design, audio and music
  ([[sources/dubbelman-2016-narrative-game-mechanics|Dubbelman 2016]], p. 43).
- [T] Mechanics raise the *chance* of story events; they do not guarantee
  them. The designer influences characters' behaviour but cannot dictate it as
  a novelist does, because the direction of a story depends mainly on what its
  characters do
  ([[sources/dubbelman-2016-narrative-game-mechanics|Dubbelman 2016]], pp. 43, 49).
- [P] Dramatic tension (rising tension, release, denouement) is a dynamic
  that the system produces
  ([[sources/mda-framework|Hunicke et al. 2004]], p. 3). MDA's worked example
  also shows the separated alternative: narrative added as levels, each
  presenting a new piece of story with related tasks
  ([[sources/mda-framework|Hunicke et al. 2004]], p. 4).
- [T] *Gameplay emotions* arise from the player's own actions and the world's
  answers to them, as distinct from emotions about the fiction or the artefact.
  They rest on control: the available actions are how the player starts,
  keeps up or changes a relationship with a hostile place
  ([[sources/perron-2012-silent-hill-terror-engine|Perron 2012]], pp. 95–98).

### How a story event is built

- [T] One story event usually needs a cluster of mechanics, rules and level
  features. In *Left 4 Dead 2* the event "a survivor is cut off from the
  group" comes from scarce resources placed off the main path, low-visibility
  maze-like levels, an incapacitate state, and special enemies that drag one
  survivor away
  ([[sources/dubbelman-2016-narrative-game-mechanics|Dubbelman 2016]], pp. 45–46).
- [T] Familiar verbs placed in a new context can do characterization: *Left
  Behind* reuses throwing and shooting in a window-smashing contest and a
  water-pistol fight
  ([[sources/dubbelman-2016-narrative-game-mechanics|Dubbelman 2016]], pp. 46–47).
  See [[concepts/mechanic-recontextualization]].
- [T] Unconventional verbs (inspect, stamp) combined with an income rule, a
  time rule, family needs and regulations that tighten each day produce moral
  dilemmas and several possible protagonist stories. In *Papers, Please*
  state changes come first from mechanics and rules and only second from
  scripts
  ([[sources/dubbelman-2016-narrative-game-mechanics|Dubbelman 2016]], pp. 47–48).
  See [[concepts/systemic-dilemmas]].
- [P] Resources that run with the grain of the story (scarce, reproducible,
  fungible) let events follow from resource states
  ([[sources/failbetter-kennedy-qbn-resource-narrative|Kennedy 2017]]).
- [T] Genre meaning can be carried by verbs. For cosmic horror, Haahr
  collects mechanics of danger and powerlessness (listening at doors,
  a radio that announces what it cannot show) and proposes making the
  pursuit of knowledge the cause of the bad ending
  ([[sources/haahr-2023-lovecraftian-horror-story-driven-games|Haahr 2023]], pp. 280–281, 284).

### Where on the kernel/satellite scale

- [S] Our cross-reading: *Left 4 Dead 2* and *Left Behind* use mechanics at
  the *satellite* level (the destination is fixed, the events on the way vary),
  which Aarseth calls dynamic satellites or "playable story". *Papers, Please*
  reaches the *kernel* level, since different protagonist stories and endings
  follow from play
  ([[sources/aarseth-2012-narrative-theory-of-games|Aarseth 2012]], p. 4 ×
  [[sources/dubbelman-2016-narrative-game-mechanics|Dubbelman 2016]], pp. 45–48).
  See [[concepts/kernels-and-satellites]].
- [S] Lu & Moller map Hon's "story through gameplay" mode, where the player's
  input on the story is invited without feeling directed, to autonomy
  support. They flag the mapping as untested
  ([[sources/lu-2026-narrative-and-sdt|Lu & Moller 2026]], p. 505).
- [E] Reviewers file "story tied to gameplay" under cohesion, which ranked
  among the top positive categories in a small grounded-theory study of 2009
  reviews ([[sources/bond-2009-reviews-inform-design|Bond & Beale 2009]],
  pp. 420–421). Weak evidence (25 coded reviews, unsaturated).

## Variants and contradictions

> [!contradiction] Characters first or mechanics first?
> **Aarseth (2012):** reading his own profile chart, the agent/character
> dimension is the most important one for storytelling, so the most effective
> ludo-narrative investment is rich, deep, round characters. Character
> richness is where authorship keeps positive power, while player control of
> objects and characters limits it
> ([[sources/aarseth-2012-narrative-theory-of-games|Aarseth 2012]], p. 4).
> **Dubbelman (2016):** mechanics, more than any other device, decide which
> stories the player experiences
> ([[sources/dubbelman-2016-narrative-game-mechanics|Dubbelman 2016]], p. 41).
> **Partial bridges.** Dubbelman also says a story's direction depends mainly on
> what its characters do (p. 43), gives NPCs mechanics of their own (p. 42),
> and his *Left Behind* case uses mechanics *for* characterization
> (pp. 46–47). Lu & Moller side with characters on motivational grounds
> (deep agents support relatedness) [S]
> ([[sources/lu-2026-narrative-and-sdt|Lu & Moller 2026]], pp. 506–507).
> **What remains:** where the designer's first effort goes. Neither side has
> player data: Aarseth reads his ranking off a chart he drew; Dubbelman argues
> from teaching and three close plays. Keep the disagreement open. See also
> [[concepts/character-and-companions]].

> [!contradiction] Story carried by play, or delivered around it?
> MDA's "levels, each with a new piece of story"
> ([[sources/mda-framework|Hunicke et al. 2004]], p. 4) and Hon's "story as
> reward", which Lu & Moller map to competence [S]
> ([[sources/lu-2026-narrative-and-sdt|Lu & Moller 2026]], p. 505), treat
> story placed between tasks as a sound way to add narrative. Dubbelman argues
> against making it the default
> ([[sources/dubbelman-2016-narrative-game-mechanics|Dubbelman 2016]], pp. 39, 47).
> Church's middle path: keep both by giving story and player intention
> separate modes, as JRPGs do with exploration and combat
> ([[sources/church-1999-formal-abstract-design-tools|Church 1999]], Concrete
> Cases).

> [!question] Do players retell what the mechanics made?
> Dubbelman's account predicts that players' retold stories follow state
> changes the mechanics produced more than scripted lines. His paper does not
> test this (no user data; p. 44).

> [!studio] Where this meets the studio
> - The unit brief asks for "what each choice changes in state"
>   ([[studio/studio-mode-architecture]], C2). That is Dubbelman's formula
>   without the agent and the condition.
> - The D5 state ledger's *written-never-read* variable is a choice that does
>   no narrative work.
> - At G1 choice quality was **not reported**: the per-situation rates could
>   not be compared between games. The planned per-authored-choice score is
>   the first number that would say whether choices do narrative work
>   ([[studio/d0-baseline-findings]] §2).

## Related

[[frameworks/mechanics-as-verbs]] · [[concepts/ludonarrative-fit]] ·
[[concepts/mechanic-recontextualization]] · [[concepts/systemic-dilemmas]] ·
[[concepts/resource-narrative]] · [[concepts/embedded-vs-emergent-narrative]] ·
[[concepts/environmental-storytelling]] · [[concepts/kernels-and-satellites]] ·
[[concepts/character-and-companions]] · [[concepts/pacing-and-intensity]] ·
[[concepts/state-tracking]] · [[concepts/cosmic-horror]] · [[frameworks/mda]] ·
[[lit/dubbelman-teun]] · [[lit/aarseth-espen]]

## Use

### Author side

- Before any prose, list the story events the piece needs (a separation, a
  betrayal, mercy under pressure). Then design the options and NPC rules
  that would make each event likely.
- Write every choice in the unit brief as: who can do what, by which option,
  changing which state, if which condition holds. Write NPC rules the same
  way ("if her trust falls below two, she takes the boat alone").
- Choose your verbs from the wanted experience, not from a genre template.
  In IF the verbs are the kinds of choice you keep offering: trust, give,
  conceal, spend, look, refuse.
- Put several pressures behind any event you want to emerge (a scarce
  resource, a clock, a vulnerable state, an NPC rule that isolates). Keep a
  planned beat in reserve for when it does not fire.
- Pick tracked values whose gain and loss *is* the theme, and let scenes
  arise from their highs and lows.
- Decide, scene by scene, whether story is carried by play or delivered
  around it. Integrate where you can, and separate on purpose where you
  cannot.
- In horror and weird work, offer verbs of exposure and powerlessness
  (listen, look closer, hide, hold the door, deny) and let the act of
  investigating carry the fear.

### Instrument side

- **Event incidence.** For each target event named in the brief, count how
  often it occurs across many walker runs and on which state paths. Planned
  events should fire almost every time; emergent ones often but not always.
- **State-delta census.** Share of authored choices with a nonzero state
  change, and share of those writes that some later passage reads.
- **Retelling probe.** After play, ask for the story in the player's words
  and code each recalled event as state-driven or scripted.
- **Story-type spread.** Classify end states into the brief's named
  protagonist types; collapse onto one type suggests a dominant strategy.
