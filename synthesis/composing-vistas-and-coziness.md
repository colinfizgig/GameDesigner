---
title: Composing a world for vistas, sightlines and coziness (research, 2026-10-20)
type: synthesis
status: draft
domains: [aesthetics, structure, process]
feeds: [handbook]
evidence: mixed
tags: [world-building, level-design, vistas, sightlines, wayfinding, landmarks, cozy, prospect-refuge, compression-and-release]
scope: design
sources: []
created: 2026-10-20
updated: 2026-10-28
supersedes: ["[[synthesis/archive/desert-world-building-2026-10-20]]"]
---

# Composing a world for vistas, sightlines and coziness

*How this was made:* gathered by a research agent (web search and fetch) on 2026-10-20 for a game's world-building pass, and filed by the session, lightly edited. Several primary talks sit behind GDC Vault and were not viewed; claims resting on write-ups say so. Anything marked [unverified] is general knowledge or inference the agent could not confirm from a fetched source. No source text is reproduced beyond short phrases.

*Split on 2026-10-28.* This was part 1 of a wider page. The rest (desert-town siting, real desert landforms, procedural landforms in Blender, stylized desert art direction) concerns one game's world and tools, and moved to game:out-of-bounds/research/synthesis/desert-landforms-and-art-direction. The whole original is kept at [[synthesis/archive/desert-world-building-2026-10-20]].

> [!question] Sources not yet ingested
> None of the sources below has a `sources/` page yet. The strongest candidates for a proper ingest are:
> - the Level Design Book's composition, prospect–refuge and wayfinding pages;
> - the Lost Garden write-up of the Project Horseshoe 2017 coziness report;
> - Bellard's GDC 2019 talk (via its write-up).
>
> *Update 2026-10-28:* the coziness report is now [[sources/short-2018-project-horseshoe-coziness]], and the Level Design Book's prospect–refuge page is claim 14 of [[sources/level-design-book]]. The coziness strand below is taken further in [[synthesis/cozy-games-for-world-and-design-2026-10-28]], [[concepts/cozy-space]] and [[concepts/prospect-refuge]], where the 2016 review it mentions is ingested as [[sources/dosen-ostwald-2016-prospect-refuge-evidence]].

## 1. Composing a world for vistas, sightlines and coziness

**Breath of the Wild, CEDEC 2017 (Fujibayashi and Yonezu), as reported.** Grade: [P], second-hand.
- **Triangles.** Triangular hills offer a choice between going over and going around. They hide what lies behind them and draw the eye to their tips, so rewards sit on peaks.
- **Three sizes.** Large triangles act as landmarks. Medium ones screen landmarks and routes. Small ones set the beat of moment-to-moment travel.
- **Rectangles** hide things completely, where triangles reveal them gradually.
- **Staged reveals.** Towers are revealed in stages.
- **Attractions.** A spread of attractions of different size and purpose broke up early playtests, in which players bunched onto the same routes.
- **Reading at distance.** Landmarks read at range through light, smoke and silhouette. Usually only one or two towers are in frame at once.
- **Numbers.** The talk was never published in full, and the figures in the coverage are inconsistent.
- Sources: [Gigazine](https://gigazine.net/gsc_news/en/20171004-breath-of-the-wild-design-secret), [80.lv](https://80.lv/articles/the-design-secrets-of-breath-of-the-wild/), [GMTK](https://gmtk.substack.com/p/how-nintendo-solved-zeldas-open-world), [Zelda Universe](https://zeldauniverse.net/2017/10/09/a-deep-dive-into-nintendos-development-of-breath-of-the-wild/).

**Weenies (Scott Rogers' 2009 Disneyland talk, from slide notes).** Grade: [P].
- **What a weenie is:** a big landmark pulling toward a goal. At a hub, several weenies appear and offer a choice.
- **Altitude** changes add drama, and switchbacks turn the view.
- **The way on** should be the brightest thing on screen.
- **Even plain streets** need seats, nooks and orientation.
- **Narrow spaces** add tension; wide ones invite exploration.
- Source: [craphound notes](https://craphound.com/disneylandleveldesign.txt).
- **Main Street's forced perspective:** upper floors at roughly 5/8 and 1/2 scale. Fan-sourced, so treat it as approximate: [Duchess of Disneyland](https://duchessofdisneyland.com/tips-trivia/forced-perspective/).

**The Level Design Book, a sceptical counterweight.** Grade: [P].
- **Composition** ([page](https://book.leveldesignbook.com/process/blockout/massing/composition)):
  - Spatial composition (masses seen from many places) matters more than shot composition.
  - Hierarchy comes from contrast in height, density, orientation and shape.
  - A landmark must help orientation, not just decorate.
  - Terms: a *sightline* is an empty line of sight between areas, a *vista* is a deep overview ahead, and an *approach* is the path that leads to a vista.
  - It argues that leading lines are mostly a screenshot effect.
- **Prospect–refuge** ([page](https://book.leveldesignbook.com/process/blockout/massing/prospect-refuge)):
  - It treats Appleton (1975) as shaky science, citing a 2016 meta-analysis that supported prospect and not refuge.
  - It prefers "sightline/vista" and "enclosure/cover" as working terms.
- **Wayfinding** ([page](https://book.leveldesignbook.com/process/blockout/wayfinding.md)):
  - Start with subtle aids and strengthen them only where playtests show players missing the way.
  - Players look where they move and rarely look up.
  - Heavy signposting feels artificial.

> [!contradiction] Leading lines and prospect–refuge
> **Bellard** (Rockstar North, GDC 2019, "Environment Design as Spatial Cinematography", via [80.lv](https://80.lv/articles/the-gdc-talk-about-visual-development-in-games); [Vault](https://gdcvault.com/play/1025736/Environment-Design-as-Spatial-Cinematography)) argues for shot composition:
> - layer foreground, midground and background for parallax;
> - repeat elements at different sizes to read distance;
> - saliency steers the eye, and affordances steer the feet;
> - "space creates time" through rhythm.
>
> The Level Design Book doubts that leading lines guide the eye. A pacing thesis listed by SMU Guildhall ([listing](https://scholar.smu.edu/guildhall_leveldesign_etds/11)) uses prospect for raised pace and refuge for lowered pace. Both are practitioner-grade or thesis-grade.

**Compression and release** [T]: a narrow or dark approach makes the open space beyond feel larger ([architecture](https://en.wikipedia.org/wiki/Compression_and_expansion); [Piaskiewicz](https://www.gamedeveloper.com/design/composition-in-level-design) on vistas as paintings walked between).

**Shipped games.** Grade: [P].
- **Firewatch** ([Thumbsticks](https://www.thumbsticks.com/gdc-2015-the-art-of-firewatch), [80.lv](https://80.lv/articles/creating-the-world-of-firewatch)):
  - realism through stylization;
  - scale set by feel;
  - story objects given extra detail as signposts.
- **Journey:** a single distant goal. Its "always visible" policy is widely repeated but [unverified].
- **Outer Wilds** ([Mobius](https://www.mobiusdigitalgames.com/blog/from-design-to-art-with-love)):
  - no markers, so arrivals must read on sight;
  - art and design worked together from the greybox.
- **Sable** ([Game Developer](https://www.gamedeveloper.com/marketing/how-shedworks-refined-the-art-of-sable-in-pursuit-of-readability)): the dunes are a "sea", and the locations are islands with breathing room between them.
- **Lynch, *The Image of the City*:** paths, edges, districts, nodes and landmarks. A road is a path to a driver and an edge to a walker ([summary](https://en.wikipedia.org/wiki/The_Image_of_the_City)).

**Coziness.** Grade: [P], a group report.
- **The report:** Project Horseshoe 2017, via [Lost Garden](https://lostgarden.com/2018/01/24/cozy-games/).
- **The three pillars:** safety, abundance and softness.
- **Spatial cues:**
  - nooks and partial enclosure;
  - partly hidden horizons;
  - human scale;
  - warm light from a visible source;
  - harshness kept beyond a threshold, like a storm seen through a window;
  - lived-in clutter.
- **Pattern Language** (Alexander), via secondary summaries [T]:
  - outdoor spaces need partial enclosure (pattern 106);
  - life gathers at a square's edges (pattern 124).

> [!contradiction] Cozy hides the horizon; vistas open it
> Coziness wants partly hidden horizons, and the vista brief wants open ones. The resolution is to alternate them (compression and release), not to choose.

**Takeaways we can build:**
1. **A landmark ladder.** One primary landmark visible from most walkable ground, then three to five secondary silhouettes. Keep one or two in frame from any ordinary spot, and measure it with a visibility pass.
2. **Occluders at three scales.** A large one (a hill, a butte, a tower), a medium one that screens a landmark until a chosen point, and small ones that set a beat every 20–40 m. These spacings are our own, to be tuned.
3. **Staged reveals at every beautiful moment:** first a glimpse, then the view hidden, then the full view from a framed spot.
4. **Compression to release.** Route at least two approaches through narrow, shaded passages that open onto bright, wide views.
5. **Three or four elevation tiers,** each framing the one below. A climb should turn the view.
6. **Light as the path.** At dusk the intended way should be the brightest thing in the scene.
7. **Cozy rooms along the edges:** two or three sides enclosed, one side open to a view, with seats and awnings.

## Gaps

- The primary GDC talks were not viewed, and the Breath of the Wild numbers are second-hand.
- The occluder spacings and the tier counts in the takeaways are ours, to be tuned.
- The Disney scale figures are fan-sourced.
- The Level Design Book and Bellard disagree on leading lines (see the callout above).
