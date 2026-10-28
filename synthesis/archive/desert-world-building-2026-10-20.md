---
title: Desert world-building — vistas, landforms, procedural mesas and stylized art direction (research, 2026-10-20)
type: synthesis
status: superseded
domains: [aesthetics, structure, process, playtesting]
feeds: [handbook]
evidence: mixed
tags: [world-building, level-design, vistas, sightlines, cozy, desert, geomorphology, blender, procedural, low-poly, art-direction, out-of-bounds]
sources: []
created: 2026-10-20
updated: 2026-10-28
superseded_by: "[[synthesis/composing-vistas-and-coziness]]"
---

# Desert world-building: research for Out of Bounds (2026-10-20)

*How this was made:* gathered by a research agent (web search and fetch) for Out of Bounds' world-building pass, 2026-10-20, and filed by the session, lightly edited. Several primary talks sit behind GDC Vault and were not viewed; claims resting on write-ups say so. Anything marked [unverified] is general knowledge or inference the agent could not confirm from a fetched source. No source text is reproduced beyond short phrases.

Gathered to ground the town-in-3D lenses (game:out-of-bounds/conceptions/town-3d/comparison) and the `desert_landforms` tool (greybox `blender/desert_landforms/`). Four parts:
1. composing for vistas and coziness;
2. real desert landforms;
3. procedural low-poly landforms in Blender;
4. stylized desert art direction.

Each part ends with takeaways we can build.

> [!question] Sources not yet ingested
> None of the sources below has a `sources/` page yet. The strongest candidates for a proper ingest are:
> - the Level Design Book's composition, prospect–refuge and wayfinding pages;
> - the Lost Garden write-up of the Project Horseshoe 2017 coziness report;
> - Bellard's GDC 2019 talk (via its write-up);
> - the NPS geology pages (hoodoos, alcoves, desert varnish);
> - the Blender 5.2 glTF manual.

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

**Desert-town siting.** Grade: [P/T].
- **Railroad towns** were sited at water, about ten miles apart for steam stops ([Chambless](https://en.wikipedia.org/wiki/Chambless,_California), [Legends of America](https://www.legendsofamerica.com/allentown-arizona/)).
- **Towns on alluvial fans** carry flood risk, and roads cross the upper fans ([Schick](https://iahs.info/uploads/dms/10831.183-189-245-Schick.pdf), [USGS Death Valley](https://pubs.usgs.gov/of/1979/0991/report.pdf)).
- **A town on a bench above a wash,** crossed by a dip or a small bridge: plausible, but [unverified].

**Takeaways we can build:**
1. **A landmark ladder.** One primary landmark visible from most walkable ground, then three to five secondary silhouettes. Keep one or two in frame from any ordinary spot, and measure it with a visibility pass.
2. **Occluders at three scales.** A large one (the butte), a medium one that screens a landmark until a chosen point, and small ones that set a beat every 20–40 m. These spacings are our own, to be tuned.
3. **Staged reveals at every beautiful moment:** first a glimpse, then the view hidden, then the full view from a framed spot.
4. **Compression to release.** Route at least two approaches through narrow, shaded passages that open onto bright, wide views.
5. **Three or four elevation tiers,** each framing the one below. A climb should turn the view.
6. **Light as the path.** At dusk the intended way should be the brightest thing in the scene.
7. **Cozy rooms along the edges:** two or three sides enclosed, one side open to a view, with seats and awnings.
8. **Siting realism:** the town on a gentle bench above a wash with cut banks; road and rail along the contour; a dip or culvert where the wash crosses; the playa as the lowest, flattest plane.

## 2. Real desert landforms

- **Mesa, butte, spire.** A mesa is wider than it is tall, a butte about as wide as it is tall, and a spire narrower still. The rule of thumb varies by source ([Butte](https://en.wikipedia.org/wiki/Butte), [National Geographic](https://education.nationalgeographic.org/resource/butte)). [E/T]
- **Monument Valley** ([Monument Valley](https://en.wikipedia.org/wiki/Monument_Valley), [Sentinel Mesa](https://en.wikipedia.org/wiki/Sentinel_Mesa)). [E]
  - The buttes stand up to about 300 m.
  - A slope-forming shale lies under a cliff-forming sandstone, with a caprock above.
  - The soft beds erode faster, so the hard ones stand.
  - Red comes from iron oxide, and blue-grey streaks from manganese.
- **Hoodoos at Bryce** ([NPS](https://www.nps.gov/brca/learn/nature/hoodoos.htm)). [E]
  - The plateau rim erodes into fins, then windows, then spires.
  - Frost wedging on many nights a year drives it.
  - A hard cap sits over softer mudstone.
- **Arches** form from fins of cracked sandstone ([NPS Arches](https://npshistory.com/publications/arch/brochures/1991.pdf)). [E]
- **Alcoves** ([NPS Navajo NM](https://www.nps.gov/articles/nps-geodiversity-atlas-navajo-national-monument-arizona.htm), [NPS Mesa Verde](https://www.nps.gov/meve/learn/nature/seeps-springs-alcoves.htm)). [E]
  - They form where porous sandstone sits on a less permeable bed.
  - Water seeps out in a line along the wall, undermines it, and slabs fall away in arcs.
  - The seeps can carry hanging gardens.
- **Cuesta, homoclinal ridge, hogback** ([Cuesta](https://en.wikipedia.org/wiki/Cuesta)). [T]
  - The form depends on how steeply the beds dip: roughly 10–25° makes a cuesta, 25–45° a homoclinal ridge, and over 45° a hogback.
  - The thresholds are approximate.
- **Talus** ([Scree](https://en.wikipedia.org/wiki/Scree), [Francou & Manté](https://horizon.documentation.ird.fr/exl-doc/pleins_textes/divers19-08/010048761.pdf)). [E]
  - Aprons are concave.
  - They are steepest near the cliff, about at the angle of repose (30–35°), and gentler toward the toe.
- **Alluvial fans** ([Alluvial fan](https://en.wikipedia.org/wiki/Alluvial_fan), [Iran fan study](https://jphgr.ut.ac.ir/article_88127_en.html), [USGS Mojave](https://pubs.usgs.gov/of/2004/1007/fans.html), [LibreTexts](https://geo.libretexts.org/Bookshelves/Geology/Geology_of_California/13%3A_Mojave_and_Colorado_Deserts/13.06%3A_Erosional_Desert_Land_Forms)). [E]
  - Real fans are gentle: about 2–3° in one arid study.
  - Fans that merge make a bajada.
  - Playa margins slope under 1°.
- **Desert varnish** ([NPS](https://www.nps.gov/articles/desertvarnish.htm), [Capitol Reef](https://www.nps.gov/places/scenic-drive-stop-5.htm)). [E]
  - It is a clay coat bound by manganese and iron oxides.
  - It forms along runoff streaks down cliff faces, starting at notches in the rim.
- **A Colorado Plateau run of beds, as a palette** ([Wingate](https://en.wikipedia.org/wiki/Wingate_Sandstone), [USGS PP 132-A](https://www.nps.gov/parkhistory/online_books/geology/publications/pp/132-A/sec2h.htm)). [E] for the formations; our hex picks are unverified against photographs.
  - Buff domes at the top.
  - Red ledges.
  - An orange-to-red-brown sheer cliff with vertical joints.
  - A purplish, varicoloured badland slope.
  - Chocolate thin beds.
  - The rhythm that matters: **cliff-former over slope-former, repeated.**

**Takeaways we can build** (several are in the tool already):
1. **One generator, three presets.** Use the ratio of top width to cliff height to set the kind: mesa above about 1, butte about 0.5–1, spire below 0.5.
2. **A layer-stack recipe:**
   - a thin, hard, slightly overhanging cap;
   - a near-vertical cliff-former, with joints;
   - a slope-former;
   - a concave talus apron.
3. **A concave talus:** about 33° under the cliff, flattening toward about 8–14° at the toe. Boulders get smaller with distance from the cliff.
4. **An erosion grammar:**
   - notches in the rim;
   - varnish streaks under the notches;
   - alcoves above a slope-former;
   - jointed columns;
   - detached pillars just off the face.
5. **Life-cycle variants.** For variety: plateau to mesa, butte, spire and rubble; fin to window to hoodoo.
6. **Gentle ground:**
   - benches and fans at 1–4°;
   - the playa under 0.5° and truly flat;
   - wash cut banks 0.5–2 m high.
7. **Palette bands.** Five to seven discrete colours from the strata table. Varnish is a darker, desaturated mix of the band.

## 3. Procedural low-poly landforms in Blender

**What exists:**
- **A.N.T. Landscape** ([extension](https://extensions.blender.org/add-ons/antlandscape/), [manual](https://docs.blender.org/manual/en/4.1/addons/add_mesh/ant_landscape.html), [commit log](https://lists.blender.org/pipermail/bf-extensions-cvs/2017-May/006449.html)).
  - A heightfield tool, now an extension.
  - It has strata modes, including a "quantize mix" that blends stepped heights with the original surface.
  - It cannot make overhangs.
- **Gaea** (commercial; [Stratify](https://docs.quadspinner.com/Reference/Erosion/Stratify.html), [FractalTerraces](https://docs.quadspinner.com/Reference/Profile/FractalTerraces.html)) distinguishes three kinds of stepping:
  - even global terraces;
  - multi-octave terraces;
  - broken, plate-offset strata.
- **Rock and cliff generators:**
  - the classic GPL Rock Generator ([wiki](https://wiki.blender.jp/Extensions:2.6/Py/Scripts/Add_Mesh/Rock_Generator));
  - a free stylized rock generator ([itch](https://5by4.itch.io/stylized-rock-generator));
  - 3D Tudor's paid Stylized Cliff Generator ([market](https://superhivemarket.com/products/stylized-cliff-generator-geometry-nodes-grass)), whose controls include terrace size and ledge reach;
  - Kenan Proffitt's curve-to-cliff tutorial ([BlenderNation](https://www.blendernation.com/2024/04/06/geo-nodes-tutorial-how-to-make-cliff-formations-in-blender/));
  - a geometry-nodes rock tutorial ([BlenderNation](https://www.blendernation.com/2023/01/03/geometry-nodes-generating-rocks/)).
  - Their internals are on video only, so their node chains are unverified.

**glTF facts, verified in the Blender 5.2 manual** ([scene_gltf2](https://docs.blender.org/manual/en/5.2/addons/scene_gltf2.html)):
- **Vertex colour:**
  - The default mode exports a colour attribute only when the material uses it.
  - Other modes export the active attribute, a named attribute, or none.
- **Custom attributes** export only if their name starts with an underscore.
- **Instancing:**
  - GPU instancing (EXT_mesh_gpu_instancing) needs shared mesh data and no material variation.
  - Geometry-nodes instance export is experimental.
- **Flat shading** splits vertices: about three per triangle on fully faceted meshes.
- **Compression:** Draco and Meshopt are both available.

**A technique worth imitating:**
- **Footprint, rings, bridge** for mesas and buttes:
  - a noisy outline;
  - a ring per band, each inset by its own amount and jittered independently;
  - vertical joints on the cliff bands;
  - a filled cap.
- **Heightfield "quantize mix"** for benches and the playa edge, with multi-octave steps and plate offsets.
- **A concave talus skirt** with boulders weighted toward the cliff foot.
- **Rock variants:** a low icosphere, displaced, squashed, cut flat by a few planes, then decimated to 20–80 triangles.
- **Strata in a colour attribute,** by height plus a low-frequency wobble, with varnish darkening below notches.
- **Budget targets** (our own, unsourced):
  - a hero butte, 1.5–4k triangles;
  - a far mesa, 300–1k;
  - rocks, 20–80 each, instanced.

## 4. Stylized desert art direction

- **Firewatch:**
  - bold, saturated colour in distinct depth layers;
  - flat forms with strong silhouettes;
  - the sky drives the scene's colour, with fog for depth;
  - a colour script keyed to the story's beats.
- **Journey** ([GamesBeat](https://gamesbeat.com/?p=100124), [Game Informer](https://gameinformer.com/b/features/archive/2013/04/11/matt-nava-interview)):
  - colour steers emotion;
  - a deliberately saturated palette;
  - the sand technique is in Edwards' GDC 2013 talk ([Vault](https://gdcvault.com/play/1017742/Sand-Rendering-in)), not viewed.
- **Sable:**
  - flat shading forced depth to come from lighting, fog and line;
  - **distance fog was the biggest single gain in readability**;
  - outlines fade with distance;
  - fog is tuned per biome;
  - moonlight shadow keeps the night readable.
- **Ed Mell** ([Saturday Evening Post](https://www.saturdayeveningpost.com/2022/04/desert-magic-the-work-of-ed-mell/), [Tacoma Art Museum](https://www.tacomaartmuseum.org/tamblog-object-of-the-week-rain-and-runoff/), [True West](https://truewestmagazine.com/article/finding-inspiration-in-the-clouds)):
  - mesas and storm clouds as angular, faceted planes, a natural reference for flat-shaded low poly;
  - hard edges and sharp sky contrast.
- **Maynard Dixon** ([BYU MOA](https://moastore.byu.edu/product/mesas-in-shadow/), [Tucson Weekly](https://community.tucsonweekly.com/tw/12-03-98/review1.htm), [CDC EID essay](https://wwwnc.cdc.gov/eid/article/23/2/ac-2302)):
  - low horizons with big simplified clouds;
  - a warm golden foreground against cool distant mesas;
  - in one painting, a single midground mesa caught in light while the far ones sit in shade.
- **Atmospheric perspective** (Gurney, *Color and Light*, via a secondary summary): distant things go cooler, less saturated and nearer the sky's value.

**Why it reads as cozy and real:**
- **Real** comes from correct structure: layering, believable slopes and scale, consistent light.
- **Cozy** comes from simplification and warmth:
  - few, large shapes;
  - three or four value groups;
  - warm near, cool far;
  - human-scale light sources against a vast, cooling sky at dusk;
  - enclosure close at hand.

**Takeaways we can build:**
1. **Three or four value planes:**
   - a warm, saturated near;
   - the lit butte as the strongest red-orange;
   - a cooler, lighter far;
   - the sky lightest at the horizon.
   - Fog colour matched to the horizon at each hour.
2. **The spotlit midground** (Dixon): place landforms so one midground butte is lit while the far ones are in shade at the key moments.
3. **Sky gradients as data:** one table per hour drives the sky, the fog and the hemisphere light together, keyed to the day's beats.
4. **Angular faceted clouds** on a far shell (Mell).
5. **Faceting by distance:** bigger facets far off, finer near the player. Detail is densest at story objects.
6. **Dusk as the cozy hour:** warm windows as the brightest values against a blue-violet land.
7. **The palette lock:** all terrain colours come from the strata table, plus two or three period accents (a teal, a red, a cream). This pairing is our proposal.

## Gaps

- The primary GDC talks were not viewed, and the Breath of the Wild numbers are second-hand.
- Several tutorial internals exist only on video.
- The hex values, triangle budgets and the bench-above-a-wash siting pattern are ours.
- The Disney scale figures are fan-sourced.
- The Level Design Book and Bellard disagree on leading lines (see the callout above).
