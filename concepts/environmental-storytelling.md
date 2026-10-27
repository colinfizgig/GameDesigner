---
title: Environmental storytelling
type: concept
status: draft
domains: [narrative, structure, aesthetics, weird]
feeds: [handbook, instruments]
evidence: mixed
tags: [environmental-storytelling, narrative-architecture, spatial-stories, evocative-space, enacted-story, embedded-narrative, micronarrative, traces, fog]
sources: ["[[sources/jenkins-2004-narrative-architecture]]", "[[sources/dubbelman-2016-narrative-game-mechanics]]", "[[sources/aarseth-2012-narrative-theory-of-games]]", "[[sources/perron-2012-silent-hill-terror-engine]]", "[[sources/krzywinska-2002-hands-on-horror]]", "[[sources/haahr-2023-lovecraftian-horror-story-driven-games]]", "[[sources/wiemker-elumir-clare-2015-escape-room-games]]", "[[sources/chiu-2022-real-life-escape-room]]"]
created: 2026-10-08
updated: 2026-10-26
---

# Environmental storytelling

**Definition.** Carrying story through designed space and its contents. Jenkins
names four ways: spaces that *evoke* stories the player already knows; spaces in
which the player *enacts* story events; spaces that hold *embedded* traces for
the player to reconstruct; and worlds rich enough for stories to *emerge*. In
choice-based IF the "space" is the described world plus the passage graph:
setting description, objects named in it, and the order in which places can be
reached.

## Origin

Jenkins's "Game design as narrative architecture" (2004), a peace offering in the
ludology–narratology debate. Dubbelman (2016) reports that "environmental
storytelling" rose to prominence once that debate settled.

## Claims

- [T] Games inherit the tradition of spatial stories (quests, odysseys, travel
  tales), in which world-making and movement count for more than tight plotting.
  The designer is a narrative architect, shaping a geography whose obstacles and
  affordances move the player on
  ([[sources/jenkins-2004-narrative-architecture|Jenkins 2004]], Spatial Stories
  and Environmental Storytelling).
- [T] Four modes: evocative spaces, enacted stories, embedded narratives,
  emergent narratives ([[sources/jenkins-2004-narrative-architecture|Jenkins 2004]],
  section headings).
- [T] Short, emotionally dense set-pieces (micronarratives) can carry feeling
  without overall plot coherence
  ([[sources/jenkins-2004-narrative-architecture|Jenkins 2004]], Enacting Stories).
- [T] Embedded traces turn the world into a memory palace: the player assembles
  what happened from the order in which they discover it
  ([[sources/jenkins-2004-narrative-architecture|Jenkins 2004]], Embedded
  Narratives).
- [T] Environmental storytelling does not interrupt interaction as cutscenes do,
  and it is one of the most important narrative devices for games built on
  exploration. But the mechanics decide what the player can do in that
  environment, and that decides which stories they experience
  ([[sources/dubbelman-2016-narrative-game-mechanics|Dubbelman 2016]], p. 41).
- [T] A game's space divides into ludic space (the arena of play) and
  extra-ludic space (non-playable scenery). In corridor games most space is
  extra-ludic ([[sources/aarseth-2012-narrative-theory-of-games|Aarseth 2012]], p. 3).
- [T] World topology (single room, corridor, labyrinth, hub, open landscape)
  describes player agency, not narrativity; nothing is inherently narrative about
  topological variation
  ([[sources/aarseth-2012-narrative-theory-of-games|Aarseth 2012]], pp. 3–5).
- [T] Unclear limits of perception (fog, darkness) keep the player expecting
  something awful; *Silent Hill*'s fog began as a hardware workaround and became
  the core aesthetic ([[sources/perron-2012-silent-hill-terror-engine|Perron 2012]],
  p. 27).
- [T] Free-look exploration of detailed, shadowy space produces apprehension
  through nearness to what might lurk; fixed camera angles withhold sight and
  feel enclosed ([[sources/krzywinska-2002-hands-on-horror|Krzywinska 2002]],
  pp. 15–16).
- [T] Environmental storytelling is one of the story-first mechanics Haahr lists
  for keeping cosmic horror's powerlessness without frustrating the player
  ([[sources/haahr-2023-lovecraftian-horror-story-driven-games|Haahr 2023]],
  pp. 280–281).
- [P] In escape rooms, every puzzle should carry the theme; puzzles cut off
  from the themed experience lack context and are not engaged with
  meaningfully
  ([[sources/wiemker-elumir-clare-2015-escape-room-games|Wiemker et al. 2015]],
  § "Escape Room Themes and Immersion"). See [[concepts/escape-room-design]].
- [E] (qualitative) Escape-room players named a story heard before entering
  and decor matched to that story among the pleasures of a room
  ([[sources/chiu-2022-real-life-escape-room|Chiu 2022]], pp. 219–220).
  Small, one-venue study, but the only player evidence here that themed
  surroundings are themselves enjoyed.

## Variants and contradictions

> [!contradiction] Is spatial story narrative?
> **Dubbelman:** environmental storytelling is among the most important
> narrative devices, though mechanics outrank it (p. 41). **Aarseth:** Jenkins's
> spatial and embedded narrative are narrativism (p. 3), and world topology
> measures player agency rather than narrative (pp. 4–5). **Jenkins** himself
> grants that not every game is a story. See [[concepts/narrativity-of-play]].

> [!studio] Wayfinding premises and the hub
> At d0 every walkable game read as a hub / Open Map, whatever the pitch, and all
> three dev pitches were "lost, find the way home" premises
> ([[studio/d0-baseline-findings]] §2). Jenkins's account of games as spatial,
> quest-shaped stories suggests one reason [S]: a navigation premise invites a
> geography, and a geography invites a hub. A pitch set with non-spatial
> premises would separate the model's habit from the premise's pull.

## Related

[[concepts/embedded-vs-emergent-narrative]] · [[concepts/narrative-game-mechanics]] ·
[[concepts/dread-and-withholding]] · [[concepts/the-eerie-and-the-weird]] ·
[[concepts/held-open-ambiguity]] · [[concepts/over-explanation]] ·
[[frameworks/level-design-book]] · [[frameworks/ashwell-choice-patterns]] ·
[[frameworks/ludo-narrative-variable-model]] · [[lit/jenkins-henry]]

## Use

### Author side

- Decide which of the four modes each scene leans on (evoked, enacted,
  embedded, emergent) and write to that mode.
- Put history into described places as traces (objects, damage, letters,
  absences) and let the player assemble it in whatever order they find it.
  Write each trace so it reads correctly whatever came before.
- Borrow a story the player already knows when it saves exposition or sets up
  a twist.
- Build a few short, vivid set-pieces that hold feeling on their own, so a
  converging structure still has moments people remember.
- Make the player's options act on what the description shows; scenery the
  player can never touch tells less.
- In dread-led work, leave the edges of what is described unspecified: what
  lies beyond the lantern's reach stays undescribed.
- Lay places out so their arrangement itself says something.
- Tie every puzzle and mechanism to the place's story, and match each surface
  to it, so looking closely is itself rewarding.

### Instrument side

- **Backstory reconstruction.** After a run, ask a player or reader to
  reconstruct the embedded history; score against the authored history and
  check that different discovery orders give the same reconstruction.
- **Mode tagging.** Tag scenes by mode and compare the mix with the brief.
- **Micronarrative recall.** Ask which moments players remember; designed
  set-pieces should dominate.
