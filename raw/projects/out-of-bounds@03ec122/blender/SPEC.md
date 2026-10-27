# Greybox spec: the Margins in 3D

This is the contract between the Blender greybox and the game. The scripts in this folder build one `.blend` per hole, plus a master `world.blend` that links them. Each hole also exports one `.glb` to `assets/greybox/`, and the game builds all gameplay from the markers inside those GLBs.

The story source is `narrative/BIBLE.md` plus `narrative/src/passages/*.twee`. Marker ids and state names below match the Twine variables.

## Files

```
blender/greybox/
  gb.py             library: materials, primitives, greens, markers, save/export
  layout.py         where each hole sits in the world (single source of truth)
  holes/hNN_*.py    one builder per hole: ID, FILE, def build(gb) -> collection ID
  build_holes.py    builds every hole (or some: -- h05 h09) -> blend/<FILE>.blend + assets/greybox/<FILE>.glb
  build_world.py    world.blend: links each hole's collection as an instance at its
                    layout transform; builds the Flats ground; writes assets/greybox/layout.json
blend/*.blend       generated, one per hole (swap these for hero art later)
blend/world.blend   generated master file
```

Hero-art swap: replace `blend/h05_drivein.blend` (keep the collection name `H05` and the markers) and re-export. Nothing else changes.

## Units and axes

- Metres. Blender is Z-up; the glTF export makes it Y-up.
- **North is Blender +Y**, which becomes A-Frame **-Z**.
- Each hole is authored around its own origin. The **tee is near (0, 0, 0)**, and players start at `MK.stand`.
- The ball is 55 mm across (radius 0.0275) and the cup is 139 mm across (radius 0.0695).
- Greens are human-scale: 1.2 to 3 m wide and 4 to 14 m long, with 0.15 m concrete bumpers.
- Set pieces (the boot, the dinosaur, the screen) are true scale or bigger, and are mostly scenery.

## Materials (flat greybox palette, exported as glTF base colours)

| key | use | colour |
|---|---|---|
| `turf` | putting surfaces | #3f7a52 |
| `concrete` | bumpers and kerbs | #b9b2a6 |
| `grey` | set-piece massing | #8d8a84 |
| `greyd` | darker massing | #5c5a56 |
| `dust` | Flats ground | #d8c9a6 |
| `paint` | painted light (safe) floor decals | #f2e3b6 (emissive 0.25) |
| `dark` | real dark (Janitor) volumes and floors | #0b0d0e |
| `accent` | interactables and targets (so a player can find them) | #f0693f |
| `portal` | painted-portal frames | #c2593a |
| `glass` | vitrines and screens | #9fc4c9 (alpha 0.35) |
| `sky` | sky-island rock | #a4553a |
| `fern` | chasm vegetation | #2f5d3a |
| `chrome` | diner, saucer | #c8d0d4 (metal 0.8) |

## Object conventions (custom properties exported as glTF extras)

Every gameplay object carries a string custom property **`ob`**, which gives its kind, plus kind-specific properties. Names are free-form but must be unique within the hole. Use `HNN_` prefixes, because names are global after linking.

| `ob` | object | properties | game behaviour |
|---|---|---|---|
| `col` | mesh | `mat` = `floor`/`wall`/`soft`/`slime` (default `floor`); for slime, `kick` (m/s up, default 4.2) and `keep` (share of its run kept, 0.9) | static triangle-mesh collider, and visible. Every walkable or puttable surface needs `ob=col`. Meshes without `ob` are scenery only. |
| `colhide` | mesh | `mat` | an invisible collider (an invisible wall or simplified collision) |
| `stand` | empty | `id` (optional) | where the player stands on arrival (looking along local +Y, which is north) |
| `tee` | empty | — | the ball's spawn or respawn point for the hole |
| `target` | empty (sphere display) | `id`, `r` (catch radius, m), `maxv` (optional max speed m/s to count), `keep` (`1` = swallow the ball and return it to `tee`) | emits `target:<id>` when the ball comes within `r` |
| `portal` | empty (plane display, size 1) | `id`, `link` (partner id), `w`, `h`, `walk` (`1` = can step through), `hidden` (`1` = one-way exit, not drawn), `when` (state expression; the portal works only while it is true) | a painted see-through portal (ob-window). Its face points along **local -Y**, which becomes A-Frame +Z. |
| `dark` | empty | `id`, `link` (partner id), `r` (mouth radius), `when` | a ball-only dark hole. The ball enters within `r` and exits the partner along the partner's local -Y, keeping its speed. |
| `item` | mesh | `id` (item name, e.g. `wedge`), `when` | click to pick up and set `$has_<id>` |
| `use` | mesh | `id` (action name), `when` | click to trigger hole logic (`use:<id>`) |
| `light` | empty (circle display) | `id`, `r` | a painted-light pool, safe from the Janitor |
| `darkzone` | mesh (box) | `id`, `when` | real dark: the Janitor can reach you or the ball here; drawn as a black volume |
| `story` | empty (sphere display) | `passage`, `r`, `once` (`1`) | shows that Twine passage as a caption when the player comes within `r` |
| `show` | any | `when` (state expression) | shown (and colliding, if it is also `col`) only while `when` is true |
| `speaker` | empty | `id` | Lyle's voice comes from here (positional captions) |
| `jump` | empty | `to` (layout id), `when` | a travel link: an arrow sign you click to go to another `stand` (only H16's stairs now; the course replaced the drive-in hub's signposts) |
| `flag` | mesh (the pin flag's cloth) | `hole` | the hole's tall pin flag; the game colours it: open (red), not reachable yet (grey), done (white) |
| `ladder` | empty at the ladder's foot (rails and rungs as children) | `link` (the portal at the top) or `stand` (a stand id in the same hole) | click it, or walk into its foot facing it, and you climb up its front (local -Y) and go through `link` at the top, or step off onto `stand` (a higher tier). The Cupboard's ladder goes up to `hatch` and out of the manhole. |
| `swing` | empty at the deck's rest pose (the bottom of its arc), its parts as children | `len` (m below its pivots), `amp` (degrees each way), `period` (s), `axis` (`x`/`y`, local), `phase` (0..1), `motion` (`swing` or `sway`) | a hanging deck that swings without tipping (a parallel swing). Its children with a custom property `mat` (`floor`, `wall`; no `ob`) become kinematic box colliders that ride with it; the ball rides it (turf drags toward the deck's speed). The game draws its four cables. A ball left resting on a `swing` is shrugged off (stroke and distance); on a `sway` it can rest. Putting from a swaying tier, the stance follows the ball. |
| `lostbelow` | empty | — | a ball at rest below this height in the hole is played again from where it was struck (tiered holes) |
| `clue` | empty (with its mark as children) | `passage`, `sense` (`plain`, `faint`: fades in within ~3 m, `lantern`: only seen while carrying the lantern) | a trace left by an earlier slipper; click to read the passage, which goes on the scorecard |

**State expressions** use Twine variable names without `$`, the operators `and`, `or` and `not`, and `solved(5)`. For example: `bridgeDown`, `not projectorFocused`, `solved(3)`, `has_cell and not has_fuel`, `solved.length >= 18`. The game also keeps `visited_H12` (you've been to that hole), `notes`, `cluesFound` and `hint_H05` (hint level).

**Course furniture (gb.py):**
- `gb.teesign(name, n, title, par, loc, yaw)`: the putt-putt tee sign, reading "HOLE n · TITLE · PAR p". Each hole builder puts one by its stand, from `layout.COURSE`.
- `gb.wayportal(name, id, link, label, loc, rot)`: a walk-through painting standing on the floor with a label board above it (ON TO 11, BACK TO 10, ROTUNDA).
- `gb.flag(...)`, `gb.clue(...)`: as above. `gb.text(...)`: words as a mesh.
- `gb.merge_scenery(prefix)`: joins plain scenery into one mesh per material (the Flats and the Lost Land).

**Tiered-hole features (gb.py):** slopes settle into flat bowls (so the ball isn't always sitting at the back edge), debris lips and lichen kickers lift it, hanging decks carry it.
- `gb.dish(name, w, l, loc, centre, r0, r1, depth, aspect)`: a green with a bowl pressed into it, flat for r0, easing up (cosine) to the rim at r1. A slope steeper than about 3° beats stimp-15 turf, so the ball comes to rest in the middle.
- `gb.kicker(name, w, l, h, loc, rot)`: a curved debris lip (z = h (y/l)²); a ball leaves it airborne at about atan(2h/l).
- `gb.slime(name, w, l, loc, rot, kick, keep)`: alien lichen, 4 mm proud of the green: kicks a ball that rolls onto it up `kick` m/s, keeping `keep` of its run (ob-jolt; each pad rests 0.35 s between kicks).
- `gb.swing(name, loc, len, amp, period, axis, phase, kind)`: a hanging deck (above); add its parts with `parent=` and `mat=`.
- `gb.ladder(name, loc, height, rot, link | stand)`: a climbable ladder.

## The course

The holes are played in number order, like any putt-putt course. **Forward is always open**: every hole has a way on to the next one, and item locks are finish conditions inside holes, not gates on getting there. You come back to finish a hole once you have what it needs.

- **The front nine** ring the Flats (`layout.RING`), each facing outward with its front on a concrete course path (built by flats.py from `layout.FRONT`). Hole 8 is up in the sky: on the path is its tee sign and an easel with a painted-sky canvas (`FLATS_sky8` ↔ `H08_down`). Hole 9's doors (`solved(9)`) are the one hard lock: the turn into the back nine.
- **Hole 18** sits in the middle of the ring under the veil: a dome of real dark (`FLATS_veilDome`) and an invisible wall (`FLATS_veilWall`), both `when: not beamLit`. A spur of path runs to it, ending at `FLATS_from17` (the painting that comes out from hole 17).
- **The back nine** are museum wings strewn across the Lost Land (lostland.py): each on a perch you can't walk to. They're chained in order by `prev`/`next` paintings (`H10_next` ↔ `H11_prev` … `H17_next` ↔ `FLATS_from17`); each has a `lobby` (or `in`) painting to the rotunda's numbered door.
- **The rotunda** (MU) is the shortcut lobby: doors `d10`..`d17`. Door 10 is always open; each other door opens once you've visited that wing (`visited_H11` …).
- **Shortcuts** kept from the story: the bridge's sky (H03 → H08), the drive-in screen (H05 → H15, once the endgame's shown), motel Room 9 (H04 → H17, once the hour's set), the boot's heel (H06 → H10's lever).
- **Walking** keeps to the ground: you can't walk through walls or off drops of more than 2.5 m, and can't blink (T) up or down more than 2.5 m except through a painting. Walking into a painting steps you through it.

## The ball and the shadow (src/margins/ob-shadow.js)

The ball lives in your pocket between holes. Every hole needs at least one `tee` marker: on arriving, you click within 2.4 m of a tee to set the ball down (no automatic ball-to-tee). Solving the hole (`g.solve`) brings the ball back to your hand once it settles; a hole that keeps the ball calls `g.pocket()` (R66's mouth). A ball that comes to rest outside its hole's bounds, or falls below them, is lost: the hole's `lost` rule, or else stroke and distance (back where the shot was played, plus one).

**The shadow rule.** The Margins' light is painted, and so is your shadow (it falls toward the sun). A ball in play is held to its lie by your shadow, so you can only lift it (P, within 2.6 m, at rest) where the shadow can come loose:
- when you leave: walking or travelling out of the hole with the ball in play lifts it automatically;
- in real dark, inside a `darkzone`;
- when a stray or the Janitor is within 16 m;
- before the first stroke (it's only sitting on the tee: no shadow is left).

Lifting mid-hole leaves your shadow lying on the green with its feet on the exact lie (stored in world-root space, so it survives a rebase), laid along flat ground. You go shadowless, and with one shadow you can hold only one paused hole. Go back and click near it to put the ball back exactly (strokes and exposure restored). At another tee you're offered a whistle: the shadow comes home and that hole starts over.

**Exposure and strays.** While the ball is in play it hums (WebAudio), and exposure builds at one level per 70 s plus 0.18 per stroke. Strays (dog shadows with no dog, the Janitor's hounds) circle the ball at 36 m at level 1, 15 m at level 2 and 8 m at level 3. At level 3 one comes in for a resting ball when you're more than 5 m from it, giving you a wide berth, and noses the ball off its lie. Walk within 3.5 m of a stray and it bolts (exposure −1, and it stays away for 20 s).

A left-behind shadow is visited 25 s after you leave it (at once if you hid from a stray), then every 60 s. The stray sniffs it for 6 s and scratches it (shown as marks on the decal). Three scratches bring the Janitor's shadow, which sweeps the lie away: that hole resets and your shadow comes back. Being within 4.5 m and not hiding makes a visiting stray bolt.

Exposure and strays never run on Route 66 or in pockets. In hunt holes the Janitor (ob-hunt) is the danger instead. All the tuning numbers live in `OB_SHADOW`. Passages: `Shadow_*`, `Clue_Shadow_Log` (not placed yet), and `Hint_Shadow_1/2`, which Lyle plays on H when the rule is what's in your way.

## Layout (world positions: A-Frame metres, y up; layout.py is the source of truth)

The world is a chain of valleys and pockets, kilometres apart. Each region has an **anchor** (layout.json `anchor`). The game floats its origin: entering a region with a different anchor moves the whole world root (`#ob-world`), every physics body, the player and the ball so that region sits at the origin (`ob-margins.rebase`). A 55 mm ball never rolls kilometres from the origin. Static colliders are stored relative to their own centre, so they keep full precision wherever they were built.

- **Valley 1, the Salt Lake** (anchor 0; regions flats, sky, nineteenth): a 4096 m terrain square. A great white salt lake runs down the middle (an ellipse 2.6 × 0.84 km, dead flat). Stepped shore terraces rise to mesa benches, then ranges 150–440 m high with sheer painted faces, a notch at the east end for the pass, and giant buttes 2.3–3.4 km out in the haze.
  - Holes 1–6 run east along the south shore; the motel stands out on the salt, half sunk. Holes 7–9 come back west along the north shore, and some face each other across the lake.
  - Hole fronts are in `layout.VALLEY`. Each hole faces away from the lake unless given a yaw. Ground heights are measured off the terrain by the valley build (`blend/valley1_heights.json`).
  - Hole 18 is out on the salt under its dome; the sky islands hang 30 m over the lake.
- **Route 66** at x −9000, **the Cupboard** at (−9000, 4000), **the Lost Land** at x +9000. Each is its own anchor.

## Runtime terrain (src/margins/ob-terrain.js)

Kilometres of ground are built in the game, not in Blender. The valley build (`holes/flats.py`) shapes a `terrain.Field` (4 m cells), fits the course to it (pads, the trail cut and filled), and exports `assets/greybox/valley1.bin` (uint16 heights) plus `.json` (placement, scale, lake).
- The game cuts it into 64-cell chunks whose detail follows distance (every cell within 380 m, then every 2nd, 4th, 8th, 16th), with skirts hiding the seams.
- Paint is per face (salt, dust and sand bands, rock and red-rock strata).
- Chunks within 260 m get full-detail colliders.
- Blender keeps a coarse preview of it (collection `FLATS_preview`, not exported).

## Terrain (terrain.py)

A numpy heightfield, built inside the headless Blender build, shaped round the course: `Field(size, res, seed)`, `add(fn)` (any height function), `terrace(step, sharp, tilt, mask)` (cut-looking steps), `erode()` (thermal slumping), then the course: `pad(corners, height)` levels each hole's footprint (`layout.FOOTPRINT`) a little under its floors, `path(pts, heights)` cuts and fills the path. Course first, land second: pads and paths are locked and always win. `mesh()` builds flat-shaded triangle chunks (each `ob=col`, so walking and the ball both use them), material per face by slope and height.

A base heightmap from an external tool (Hesiod, ProceduralTerrains, wgen...) can be added the same way as any other height function, and the course fitted on top.

## The Caligari kit (caligari.py)

For scenery only (never warp a putting surface):
- **Deformers** on finished objects, in world space: `lean`, `taper`, `twist`, `bend`, or any `deform(objs, fn)`.
- **Painted things:** `shadow` (a black painted shadow, falling toward the sun), `shards` (leaning rock blades).
- **Portal props** (any opening can be a way somewhere): `door` (in a stub of broken wall, leaf swung open, half sunk), `cabinet` (doors flung open, its back the portal), `window`, `manhole` (a floor canvas: walk onto it and fall through), `pipe` (walk-through, or a ball-only dark hole). Each takes `scale` (go giant), `sink` (half bury it) and `tilt`.

## The look (painted desert)

References: Samurai Jack / Primal backgrounds, stylised desert games, surreal film deserts. Two halves:
- **In the game (src/margins/ob-look.js):** every material is relit by a stylised shader: warm key, cool purple shadow, sky fill from above and sand bounce from below, a soft painted terminator, world-space painterly grain and streaks down cliff faces. Real cast shadows come from the sun in a box that follows the player. A gradient sky (teal zenith, peach horizon, sun glow, crescent moons) and haze the colour of the horizon. Palettes per region (`OB_PALETTES`: flats, route66, lost, pocket), and a soft vignette.
- **In Blender:** the warm palette (gb.PAL: sand, rust and deep-red rock, a white salt flat, cactus greens) and desert.py: `monolith` (Samurai Jack blocks: irregular prisms stacked in chunks, tapering, leaning), `saguaro`, `barrel`, `prickly`, `yucca`, `joshua`, `scrub`, `slabs` (flat red rocks), `poles` (telephone poles and sagging wires along a path), `old_car`. The Flats use them: hoodoo clusters on the rim, giant buttes beyond it in the haze, plants and rocks on the terraces (kept off the path, pads and salt flat), poles along the course path.

Keep colour in the palette, not in lighting: flat colours plus the look shader give the painted feel.

## Pocket dimensions

Places inside things, out of sight at x -900 and beyond (`region: pocket`):
- **CUP, the Cupboard** (pocket_cupboard.py): inside hole 3's giant cabinet. Everything is cupboard-sized for someone mouse-sized: giant jars, soup can, matchbox, spoon. The camcorder kid's hideout (1994). Portals `out` (↔ `H03_cupboard`) and `hatch` (a ceiling canvas ↔ `FLATS_manhole`, the manhole on the path between holes 2 and 3). `story` CUP_Arrive; `clue` Clue_H03_Cupboard (a crayon map of the course).

## Holes

Each entry gives the green, the set piece, the markers (ids), and the logic the engine runs. "Caption" means a `story` marker showing that passage.

### SLIP: Route 66, 1957 (`R66`)
- **Set piece:** a bright concrete course strip, a 12 m fiberglass brontosaurus (massing: capsule body, long neck and tail, legs), three family figures (capsules) walking toward a plaster exit-cave mouth, and a ticket shack.
- **Green:** 1.4 × 7 m running up to the dinosaur's open mouth.
- **Markers:**
  - `R66_stand`, `R66_tee`;
  - target `mouth` (r 0.25, keep 1): the course keeps your ball;
  - `story` Slip_Course at the stand, Slip_Hole18 near the mouth;
  - `use` `cave` (the cave mouth: walk in, then fade to H01).
- **Logic:** the ball into `mouth` shows caption Slip_Hole18. Then `use:cave` shows Slip_Cave, fades, and starts you inside H01.

### H01: The Belly
- **Interior:** the hollow of a toppled fiberglass dinosaur, lying on its side, about 3 m wide and 10 m long.
  - A ribbed shell (arches every 0.8 m).
  - The neck end is packed with sand (a wall).
  - The tail narrows into a tube that rises about 0.6 m over its last 3 m.
- **Green:** a 2.2 × 7 m floor inside.
  - Rib bumpers (`wall`) jut 0.3 m from both sides at 1.6 m intervals.
  - The tail mouth is offset 0.6 m to the left, behind a rib, so a straight putt from the tee hits the rib, and a bank off the opposite rib enters the tube.
- **Markers:**
  - `H01_stand` and `H01_tee` at the neck end;
  - target `tail` at the top of the tail tube (r 0.12);
  - item `scorecard` between two ribs;
  - `show` `hatch` (a side panel, `when: not solved(1)`, also `col`);
  - `speaker` `post` outside, beside the hatch;
  - `story` H01_Arrive (at the stand) and H01_Voice (outside the hatch, r 2);
  - the tee sign outside the hatch, where the course path starts;
  - `clue` Clue_H01 (chalk on the rib you bank off).
- **Logic:**
  - `target:tail` → solved 1, caption H01_Putt_Bank, then H01_Solved, and the hatch falls away.
  - `item:scorecard` → caption H01_Card.

### H02: Comet Gasoline, Sliced
- **Set piece:** five 2 m-deep slabs of a filling-station box (6 m wide, 3.5 m tall), each offset 0.3 m sideways and stepping down 0.12 m toward the south.
  - A canopy, two pumps (one with an `INTERCOM` grille), and a tire stack (stacked tori, about 1 m tall).
- **Green:** the forecourt, 3 × 8 m. The office slice is at the far (north) end, and its doorway is offset 1.2 m from the tee line.
  - The half cash register (a box with a 1 m flank) stands as a bumper near the forecourt's east kerb.
  - A straight putt hits the slab wall. The bank off the register goes through the 1 m doorway to the map rack.
  - The flank is cut for a rolling ball, which leaves a bumper about 10° steeper than a mirror bounce (h02_station.py `AIM`). Solver-checked: aim 25.5–28.5° right of the rack at 5–7.5 m/s.
- **Markers:**
  - `H02_stand`, `H02_tee`;
  - target `maprack` (r 0.45: the rack's width);
  - `use` `pump` (the white pump);
  - `dark` `tires` (the top of the tire stack, r 0.18, `link: H08_tireout`);
  - `speaker` `intercom`;
  - `story` H02_Arrive;
  - a wet-sheen decal (`paint`-coloured stroke), scenery only;
  - the tee sign by the stand (the old signpost to the drive-in is gone: the course path replaced it).
- **Logic:**
  - `target:maprack` → has_roadmap, solved 2, caption H02_Solved.
  - `use:pump` → if `has_cell and not has_fuel`: has_fuel, caption H02_Pump. Otherwise a caption saying it needs power.

### H03: The Buried Bridge (par 5, a climb)
- **Set piece:** a great suspension bridge, warped, snapped and sunk. An 18 m roadway (walkable, railed) comes up out of the dirt at y 32 and climbs steeply to a 72 m tower at y 78 (Golden Gate legs with Brooklyn's pointed Gothic arches in its struts; the tower leans 4°, wrings 7° and narrows as it rises), passes it and droops and snaps in the air. Main cables come down from the saddles over the hole to two anchorage blocks half sunk behind the tee; the far cables hang off the broken end. The far half lies on the horizon, fallen across a ridge (flats.py `far_bridge`, the same line ~200 m out).
- **The climb:** pieces of the roadway that broke off and still hang from the cables, each higher than the last (local z is height above the hole's ground):

  | tier | y | top z | what it is | how the ball gets up |
  |---|---|---|---|---|
  | **A** | −1 to 4 | 1.45 → 1.23 | the tee slab, 2.5° fall; rubble steps lead up to it | — |
  | **B** | 4.4 to 10.6 | 1.98 | still; a bowl (`dish` cone, r1 2.4, 15 cm deep) settles whatever lands; at the far end a funnel of kerbs leads to the drain pipe's mouth | A's lip is lichen (`slime`, kick 5.0 m/s, keeps all its run): tee shots of 2.4–7 m/s fly up 0.75 m and over the 0.4 m gap and settle in B's bowl; slower ones drop into the gap |
  | **C** | 12 to 17 | 3.40 | sways ±11 cm (`swing` motion sway, len 7, amp 0.9°, 7.5 s); the ball rests on it and the stance follows it | out of B's bowl, 4–12° toward the pipe side at 3.8–4.3 m/s, into the mouth (dark `pipeIn`, r 0.14): out of `pipeOut` at C's south end, heading north at the same speed (harder, and it runs off C's far end) |
  | **S** | 17.05 to 20.95 | 3.34 at rest | a deck swinging sideways across the gap (`swing`, len 8, amp 18°, 7 s, ±2.5 m) | putt off C's end (2.5–3.5 m/s) as S comes under it, about 1.5–2 s and 5–5.5 s into each swing; it rides across and rolls off onto D. A ball left resting on S is shrugged off |
  | **D** | 21 to 27.4 | 3.30 rim | broad (8 m): a wide bowl in its near half (aspect 2.1, r1 1.8, 18 cm deep) catches the ball wherever S drops it; a 3 m flat run to the crack (so a fast ball's bounces die before it); the plank and its chalked slot at the far rim | — |
  | **E** | 27.65 to 31 | 3.39 | the top, across a 0.25 m crack, its edge 9 cm proud (a skipping ball can't clear it) | the plank's lip launches it over: out of D's bowl at 5.5–8 m/s; without the plank nothing gets across |

  A ball resting on the dirt below the tiers (below `lostBelow`, z 0.9) is played again from where it was struck. On foot: ladders up the west side of B, C, D and E (stands `B`..`E`); the carry after a stroke takes you up with the ball anyway.
- **Markers:**
  - `H03_stand` at the foot of the steps, `H03_tee` on slab A, the tee sign;
  - `col mat=slime` `H03_slimeA` on A's lip; `dish` greens on B and D; `swing` `H03_tierC` (sway) and `H03_swing`;
  - dark `pipeIn` ↔ `pipeOut` (the drain pipe);
  - item `wedge` (on D); `use` `wedgeslot` (D's far rim); `show` `ramp` (the lip, `when: wedgePlaced`, `col`);
  - target `gapfall` (r 0.8, on the dirt under the crack), target `top` (r 0.22, on E 0.75 m past the crack); kerbs `H03_funnel0/1` into the pipe;
  - portal `sky` (`link: H08_in`, `when: solved(3)`) at the end of E, against the risen roadway;
  - `ladder`s `H03_ladderB`..`E` (`stand` B..E); `lostbelow` `H03_lostBelow`;
  - portal prop `toMotel`: a red maintenance door half sunk in front of the east anchorage (↔ `H04_fromBridge`, labelled NO 4);
  - portal prop `cupboard`: a kitchen cabinet 6 m tall, half sunk to the west (↔ `CUP_out`);
  - `story` H03_Arrive.
- **Logic:**
  - `slime:H03_slimeA` → caption H03_Slime (once). `dark:pipeIn` → caption H03_Pipe (once).
  - `item:wedge` → has_wedge. `use:wedgeslot` → if has_wedge: wedgePlaced (otherwise a note).
  - `target:gapfall` → stroke and distance (and, with no plank laid, caption H03_Putt_Hard and a note).
  - `target:top` → solved 3, caption H03_Solved. The sky portal opens.

### H04: Vacancy Motor Court
- **Set piece:**
  - A two-storey horseshoe of motel rooms (1–9 below, 11–19 above, every door numbered), a balcony walk along the upper fronts with stairs at the south end of each side wing; the east wing's upper floor leans out over the courtyard.
  - A dry kidney pool sunk a level (0.9 m) below the courtyard, steps down on its south side.
  - The VACANCY sign is 26 m tall, leaning 9° out over the desert (the V dark): you see the motel from across the Flats.
  - It stands on a mesa far out (14 m), the course path climbing to it.
  - Off to one side, at local (0, 40, 0), the bowling-lane room: the 1 m lane cascades down three tiers (1.40, 1.00, 0.62 m) to a clawfoot tub; the room narrows and its ceiling stoops toward the tub (forced perspective). A firm putt (about 4.5 m/s) runs down both drops into the tub.
  - Room 4's interior, at local (20, 40, 0): a motel-room box with a camp (bedrolls, a coffee pot, a lantern).
- **Markers:**
  - `H04_stand`, `H04_tee` (in the courtyard);
  - portal `door2` (w 1, h 2.1, walk 1, `link: H04_lanein`), the bowling lane's start-end window `lanein` (`link: H04_door2`);
  - `tee` is also used for the lane: `H04_laneTee` (an empty with `ob=tee` and `id: lane`);
  - `dark` `tubdrain` (r 0.12, in the tub, `link: H04_ceiling4`);
  - `dark` `ceiling4` (in Room 4's ceiling, facing down);
  - target `coffeepot` (r 0.15, in Room 4);
  - portal `door4` (`link: H04_room4in`, `when: solved(4)`, walk 1) with its partner `room4in`;
  - item `lantern` (`when: solved(4)`);
  - portal prop `fromBridge`: a red door half sunk by the arrival (↔ `H03_toMotel`, labelled NO 3);
  - `story` H04_Room7 at Room 7's door;
  - a CAUTION WET FLOOR sign mesh (scenery) inside Room 7's door alcove;
  - portal `room9` (w 1, h 2.1, walk 1, `link: H17_in`, `when: hourSet`);
  - `story` H04_Arrive;
  - the tee sign by the stand (the old signpost to the drive-in is gone: the course path replaced it).
- **Logic:**
  - `target:coffeepot` → solved 4, caption H04_Camp. The door to Room 4 opens, and the lantern can be taken.
  - `item:lantern` → has_lantern, caption H04_Solved.

### H05: The Starlite Drive-In (hub)
- **Set piece:**
  - A 14 × 7 m screen on posts, with portal `screen` set into its face.
  - Rows of speaker posts.
  - A concrete projection booth with a window and a ball-height film slot, a box office kiosk, and a gravel lot.
- **Green:** a 1.4 × 5 m concrete apron up to the booth's slot.
- **Markers:**
  - `H05_stand`, `H05_tee`;
  - target `slot` (r 0.12, keep 1: the ball is passed back out);
  - `use` `boxoffice`;
  - `use` `booth` (pass the lens through);
  - portal `screen` (w 12, h 6, walk 1, `link: H15_in`, `when: projectorFocused and endgameShown`);
  - `speaker` `posts`;
  - `story` H05_Arrive;
  - `use` `lyle` (the booth door: the Lyle bargain, `when: knowsLyle and not lyleFree`);
  - the tee sign by the stand; `clue` Clue_H05 (scratched on the box office).
- **Logic:**
  - `target:slot` → trust 1, caption H05_PayPutt.
  - `use:boxoffice` → if has_reel_wings: has_ticket, solved 5, caption H05_Ticket. Otherwise caption H05_BoxOffice.
  - `use:booth` → if has_lens: projectorFocused, knowsLyle, caption H05_Focus. Then, if has_reel_endgame: endgameShown, caption H05_Endgame.
  - `use:lyle` → the bargain menu (give your ball / give his ball / not yet).

### H06: The Big Boot
- **Set piece:** a two-storey cowboy boot (shaft, foot and heel massing), a chrome spur wheel, and a dry riverbed channel running away south.
- **Green:** 1.6 × 6 m, from the tee to the heel. The heel mouth is at green level.
- **Markers:**
  - `H06_stand`, `H06_tee`;
  - `dark` `heel` (r 0.14, `link: H10_toe`);
  - `tee` `river` (an empty with `ob=tee`, `id: river`, at the riverbed's end: where a soft putt comes back);
  - `story` H06_Arrive;
  - the tee sign by the stand (the old signpost to the drive-in is gone: the course path replaced it).
- **Logic:**
  - Passing through `dark:heel` sets knowsBootTwin, solved 6, and caption H06_Solved.
  - A ball lost in the chasm after going through the heel respawns at `H06_river`, with caption H06_Putt_Soft.

### H07: The Upside-Down Diner
- **Interior:** a railcar diner lying on its roof (about 4 × 14 m). The ceiling is the floor, with checker turf, and the stools hang from above.
  - The counter is a quarter-pipe ramp (a curved `col` surface) rising 0.8 m to the pass-through window ledge.
  - An upside-down jukebox, and a kitchen door.
- **Markers:**
  - `H07_stand`, `H07_tee`;
  - target `bell` (r 0.15, on the pass-through ledge);
  - portal `kitchen` (w 1, h 2, walk 0, `link: H10_kitchenview`, `when: solved(7)`): a view only;
  - item `napkin` (`when: solved(7)`);
  - `use` `jukebox`;
  - `story` H07_Arrive;
  - the tee sign by the stand (the old signpost to the drive-in is gone: the course path replaced it).
- **Logic:**
  - `target:bell` → solved 7, caption H07_View.
  - `item:napkin` → has_napkin, caption H07_Solved.
  - `use:jukebox` → if has_coin: songPlayed, caption H07_Jukebox.

### H08: The Sky Islands (placed about 30 m up)
- **Set piece:** three floating mesas.
  - **The entry mesa:** 6 m wide, with portal `in` (the partner of H03_sky).
  - **The plane mesa:** a crashed biplane (boxes for fuselage and wings) hanging over the edge, with its fuselage split at the wing root above the cargo hatch.
  - **The tire ledge.**
- **Sky canvases** link the mesas (portal pairs `a1`/`a2`, plus `drop`/`dropsky`). The `dropsky` partner is hung face-down about 3 m above the plane's upper wing, so a ball putted into `drop` falls onto the wing, rolls into the split, and lands in the hatch.
- **Markers:**
  - `H08_stand`, `H08_tee` (on the plane mesa);
  - portals `in`, `a1`, `a2`, `drop`, `dropsky`;
  - target `hatch` (r 0.25);
  - `dark` `tireout` (on the tire ledge, facing up: the exit for H02_tires);
  - portal `down` (on the entry mesa, `link: FLATS_sky8`): the way up from hole 8's easel on the course path;
  - `clue` Clue_H08 (the pilot's chalk, faint);
  - `story` H08_Arrive.
- **Logic:**
  - `target:hatch` → has_reel_wings, solved 8, caption H08_Solved (drift +1, once).
  - A ball falling off any island respawns out of `tireout`.

### H09: The Museum Steps
- **Set piece:** a classical facade (six columns, a pediment) with no building behind it.
  - Five marble steps at 0.45 m each (too tall to putt), and a top landing 4 × 3 m.
  - A donation box on a 0.15 m plinth, with its slot facing south.
  - A placard on a stand at the foot, and a CAUTION sign mesh on the top step.
- **Markers:**
  - `H09_stand` (at the foot), `H09_tee` (on the landing);
  - `use` `wedgeslot` (beside the box);
  - `show` `ramp` (`when: wedgeLaidMuseum`, `col`);
  - target `donation` (r 0.12);
  - `use` `placard`;
  - portal `doors` (w 2.4, h 3.4, walk 1, `link: MU_in`, `when: solved(9)`);
  - `story` H09_Arrive;
  - the tee sign by the stand (the old signpost to the drive-in is gone: the course path replaced it).
- **Logic:**
  - `use:placard` → sawOwnPlacard, caption H09_Placard.
  - `use:wedgeslot` → if has_wedge: wedgeLaidMuseum.
  - `target:donation` → if has_ticket and has_lantern: solved 9, caption H09_Solved. Otherwise caption H09_Look (what you still need).

### MU: The Rotunda (the back-nine hub, its own file)
- **Set piece:** a round white hall, 16 m across and 12 m tall, with a dome.
  - Nine doorways round the wall at 40° steps: `in` (OUT) and the numbered doors 10–17, each holding a portal under a numbered brass plaque.
  - A painted floor (`paint`), freshly mopped.
- **Markers:**
  - `MU_stand`;
  - portal `in` (`link: H09_doors`);
  - portals `d10` (`link: H10_in`), `d11` (`H11_lobby`), `d12` (`H12_in`), `d13` (`H13_in`), `d14` (`H14_in`), `d15` (`H15_lobby`), `d16` (`H16_in`), `d17` (`H17_lobby`), each w 2.4, h 3, walk 1, `when: visited_H1n` (door 10 always open);
  - `story` Museum_Course.

### H10: The Chasm (H11 sits in the same place)
- **Set piece:** two basalt ledges (each about 8 × 6 m) facing each other across a 12 m gap.
  - The chasm walls drop about 40 m to a river plane, with giant fern cones.
  - The far ledge holds the twin boot (a smaller boot massing, toe pointing at the lever about 1.2 m away), a red lever (a box on a pivot), and the mother dinosaur (big ellipsoids) curled beside the lever.
  - A rope bridge: `bridgeUp` hangs against the far wall (`show`, `when: not bridgeDown`), and `bridgeDown` spans the gap (`show`, `when: bridgeDown`, `col`).
  - A path climbs from the far ledge to the H11 saucer.
- **Markers:**
  - `H10_stand` (on the near ledge);
  - portal `in` (the diorama frame, `link: MU_nat`);
  - `dark` `toe` (in the twin boot's toe, facing the lever: the exit for H06_heel);
  - target `lever` (r 0.2);
  - portal `kitchenview`: the partner of H07_kitchen, hung high over the chasm and looking down (`hidden 1`, so it can't be seen from here);
  - `colhide` `noCross` (an invisible wall on the near end of the bridge, `show`, `when: bridgeDown and not songPlayed`);
  - portal `next` on the near ledge (`link: H11_prev`); the saucer's mesa has no path (the old cut is filled with rock);
  - `story` H10_Arrive (sets sawLever), and H10_FarLedge on the far ledge (solves 10).
- **Logic:**
  - `target:lever` → if songPlayed: bridgeDown, caption H10_Lever. Otherwise caption: the mother dinosaur's tail holds it fast.
  - Reaching the far ledge → solved 10.

### H11: The Saucer (next to H10's far ledge)
- **Set piece:** a 10 m disc half buried at 20°, with an open hatch.
  - Inside: three seated tall figures (capsules with mirror-disc faces).
  - Three gyroscope rings (torus massing) round a socket.
- **Green:** a 1.2 × 5 m interior floor ending at the rings. Each ring has a blocker collider unless it is aligned.
- **Markers:**
  - `H11_stand`, `H11_tee`;
  - `use` `ring1`, `ring2`, `ring3` (click to turn each a quarter);
  - `show` `block1`, `block2`, `block3` (`colhide`, `when: not ringsAligned`, one per ring);
  - target `socket` (r 0.15);
  - `use` `return` (the socket: give the cell back, `when: has_cell and has_fuel`);
  - portals `prev` (`link: H10_next`), `next` (`link: H12_prev`), `lobby` (`link: MU_d11`) on the terrace;
  - `clue` Clue_H11 (the spiritualist's ring turns, lantern);
  - `story` H11_Arrive (sets metSurveyors), and H11_Talk.
- **Logic:**
  - The rings are aligned when ring1 = 2, ring2 = 1 and ring3 = 3 quarters (the visuals rotate). That sets ringsAligned.
  - `target:socket` → has_cell, solved 11, caption H11_Solved.
  - `use:return` → has_cell false, cellReturned, caption H11_Return.

### H12: The Long Corridor
- **Set piece:** a mall corridor 4 m wide and 30 m long, with terrazzo (turf-coloured green strip) down the middle.
  - Storefront boxes, planters, and a security desk at the start.
  - A wishing fountain (a ring basin with a drain) 4 m before the end, offset 1 m east.
  - At the far end, a cinema front with a vent.
- **The loop:** portal `loopEnd` (w 4, h 3.5, walk 1, hidden 0, `link: H12_loopStart`, `when: not solved(12)`) spans the corridor's far end, and its partner `loopStart` is at the start, facing back down the corridor. Walking or putting past the end brings you out at the start, so the corridor looks endless.
- **Markers:**
  - `H12_stand`, `H12_tee`;
  - portal `in` (the revolving door, `link: MU_mod`);
  - planter bumpers;
  - target `drain` (r 0.12, in the fountain);
  - item `coin` (`when: solved(12)`);
  - target `vent` (r 0.12, `when: solved(12)`);
  - `use` `log`;
  - `story` H12_Arrive.
- **Logic:**
  - `target:drain` → solved 12. The loop portal stops working, and caption H12_Putt_Fountain shows.
  - `item:coin` → has_coin, caption H12_Coins.
  - `target:vent` → has_reel_endgame, caption H12_Cinema.
  - Passing through the loop three times → drift +1 (once), caption H12_Walk.

### H13: The Galleries (hunt 1)
- **Set piece:** a 6 × 30 m hall of glass vitrines (glass boxes on plinths) holding earlier slippers (capsule figures). Some plinths are bare and clean.
  - Spotlight pools (`light`) alternate with stretches of real dark (`darkzone` floor slabs).
  - The case holding the lens is at the far end, with a keyhole at floor height.
- **Green:** the ball path runs pool to pool along the hall floor.
- **Markers:**
  - `H13_stand`, `H13_tee`;
  - portal `in` (`link: MU_gal`);
  - `light` `p1` to `p5`;
  - `darkzone` `d1` to `d4`;
  - target `keyhole` (r 0.1);
  - an empty `janitorPath` with child empties `jp1` to `jp6`: the shadow's patrol route;
  - `story` H13_Arrive (sets janitorSeen).
- **Logic:**
  - This is a hunt (see Hunts).
  - `target:keyhole` → has_lens, solved 13, caption H13_Hunt_Key, then H13_Solved.

### H14: The Clock Garden
- **Set piece:** dead trees (cylinders) hung with soft clocks (flattened discs).
  - The great clock is a 4 m disc draped over an oak, its lower edge melted into a curling ramp (a curved `col` surface) up to the winding hole.
  - A gate of crossed clock hands with a keyhole.
- **Markers:**
  - `H14_stand`, `H14_tee`;
  - portal `in` (`link: MU_hor`);
  - `use` `gate` (needs has_windkey);
  - `show` `rampFirm` (`col`, `when: gateWound`);
  - `show` `rampSoft` (`when: not gateWound`, scenery only: the ball sinks);
  - target `winding` (r 0.12, maxv 1.4);
  - `use` `setwatch` (`when: solved(14) and not watchSet`);
  - `story` H14_Arrive (drift +1, once).
- **Logic:**
  - `use:gate` → if has_windkey: gateWound.
  - `target:winding` → hourSet, solved 14, caption H14_Solved.
  - `use:setwatch` → watchSet, watchDrift 0, caption H14_SetWatch.

### H15: The Endgame Plain (hunt 2)
- **Set piece:** an 8 × 8 board of 1.5 m squares. Cream squares are `col floor`; black squares are `col floor` and also each a `darkzone`.
  - Giant pieces (lathe-like stacks of cylinders), with a leaning black rook in the middle ranks and the white king at the far rank holding a key (an accent box).
- **Markers:**
  - `H15_stand`, `H15_tee` (on cream);
  - portal `in` (`link: H05_screen`);
  - target `rookbase` (r 0.3);
  - `show` `rookStanding` (`col`, `when: not rookDown`), `rookFallen` (`col`, `when: rookDown`): a long ramp from the middle ranks to the king;
  - target `king` (r 0.25, `when: rookDown`);
  - an empty `sweep` (the rank line the shadow advances along);
  - `story` H15_Arrive (drift +1, once).
  - portals `prev`, `next`, `lobby` on the platform; `clue` Clue_H15 (lantern).
  - The pieces (and the rook's base target) only appear `when: endgameShown`: until the reel's been shown, the board is bare.
- **Logic:**
  - This is a hunt (once `endgameShown`): the sweep line advances one rank per stroke.
  - `target:rookbase` → rookDown.
  - `target:king` → has_windkey, solved 15, caption H15_Solved, then a portal back to H05.

### H16: The Lighthouse in the Dust
- **Set piece:** a salt-flat seabed, with a lighthouse tower (a 3 m-wide cylinder, 18 m tall).
  - The keeper's room at its foot, with a rain particle stand-in (thin vertical cylinders) and a camcorder.
  - The lamp room up top: a rotating turntable (`col`) with the ignition cup.
  - A fuel tank.
  - The beam: `beamDark` (a black cone, `when: not beamLit`) and `beamLit` (a cream cone, `when: beamLit`).
- **Markers:**
  - `H16_stand` (the foot) and `H16_lampstand` (an empty with `ob=stand`, `id: lamp`, in the lamp room);
  - `H16_tee` (in the lamp room);
  - portal `in` (`link: MU_mar`);
  - `use` `tank` (needs has_fuel);
  - `use` `camcorder` (drift +1, once);
  - `jump` `to: H16:lamp` (the stairs) and the reverse;
  - target `ignition` (r 0.12, `when: tankFull`), set on the turntable: its mesh is named `H16_turntable` and rotates at 6 rpm;
  - `story` H16_Arrive.
- **Logic:**
  - `use:tank` → tankFull.
  - `target:ignition` → beamLit, solved 16, caption H16_Solved.

### H17: The Catalogue (hunt 3)
- **Set piece:** a 20 m wall of card drawers (a grid of small boxes) with drawer `H` at shoulder height.
  - A brass-trimmed gutter along the bottom row, as a `col` rail ramp up to drawer H.
  - A swinging bulb (a pendulum `light` pool that moves left and right).
  - A mop bucket in the doorway.
  - At the far end, Specimen No. 1 under a dome on a velvet stand, at the end of a wet aisle (`col soft`: lower friction).
- **Markers:**
  - `H17_stand`, `H17_tee`;
  - portal `in` (`link: H04_room9`);
  - `light` `bulb` (animated by the game);
  - `darkzone` `aisleDark` (the half the bulb leaves);
  - target `drawerH` (r 0.15);
  - target `dome` (r 0.2, `when: solved(17)`);
  - `drawerH_lock`: a brass bar across drawer H's mouth (`col`, `when: not hourSet`), and drawer H's target `when: hourSet`: the catalogue is time-locked until the hour is set;
  - portals `lobby`, `prev`, `next` (`link: FLATS_from17`) on the east wall; `clue` Clue_H17 (lantern);
  - `story` H17_Arrive.
- **Logic:**
  - This is a hunt (once `hourSet`).
  - `target:drawerH` → if the bulb is lighting it: has_placard, janitorNear 0, solved 17, caption H17_Solved. If not: near +1, caption H17_Rush.
  - `target:dome` → has_lyleball, caption H17_Exhibit1.

### H18: The Putt-a-Saurus, Again (hunt 4, on the Flats, east)
- **Set piece:** the R66 course again, but wrong: a darker green, the brontosaurus, the family's station wagon (box massing), Burma-Shave sign boards, and the exit-cave mouth at the far end.
  - A wall of real dark rings it (`darkzone` `veil`, `when: not beamLit`).
  - The lighthouse beam sweeps the course: a `light` `beam` pool that moves along the green, driven by the game.
- **Green:** 1.4 × 14 m, running under the dinosaur and past its mouth to the cave.
- **Markers:**
  - `H18_stand`, `H18_tee`;
  - `light` `beam`;
  - target `cave` (r 0.3);
  - `story` H18_Arrive; the tee sign; `clue` Clue_H18.
  - The veil's dome and wall belong to flats.py (see The course).
- **Logic:**
  - This is a hunt: the ball must come to rest in the beam.
  - `target:cave` → solved 18, caption H18_Walk, then on to H19.

### H19: The Nineteenth Hole: the exit cave (attached to H18's cave mouth)
- **Set piece:** a bending plaster tunnel, a brass sign, a scorecard slot, a ball-return chute, and the iris of light: a ring of shutter panels that close over about 20 s.
- **Markers:**
  - `H19_stand`, `H19_tee`;
  - `use` `scorecard`;
  - target `chute` (r 0.1, maxv 3);
  - the iris panels, as `show` objects driven by the game;
  - `story` H19_Arrive.
- **Logic:**
  - `use:scorecard` → if 18 holes are solved: run the window check (drift ≤ 3 starts the iris closing). Otherwise caption: the card comes back.
  - If lyleFree, Lyle's ball goes first (scripted).
  - The ball into `chute` before the iris closes → the home ending, chosen by drift and lyleFree.
  - The iris closing first → End_StrandedTime if there was drift, End_LostBall if it was the putt.

## Hunts (the Janitor)

- The shadow is a flat, dark, stooped silhouette that moves along its path, or advances rank by rank on H15.
- `janitorNear` rises by 1, with a caption from that hole's `Hunt_*` or `Run`/`Dim` passage, when either of these is true:
  - the ball comes to rest in a `darkzone`, or outside every `light` pool, while the shadow is within 6 m;
  - the player stands outside every `light` pool while the shadow is within 3 m.

  The ball then returns to the last pool it rested in.
- At 3 → End_Swept.
- Holding the painted lantern keeps a 1.2 m safe circle round the player, but not round the ball.
