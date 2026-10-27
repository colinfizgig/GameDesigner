# Out of Bounds: conception

How *Out of Bounds* was conceived and built: the design intent, the decisions made and why, the systems and techniques that came out of it, and what's still open. It's written to be read on its own, as a reference for another project.

Repo: `github.com/colinfizgig/out-of-bounds` (private), branch `narrative`. Playable greybox: `play.html`.

---

## 1. The idea

*Out of Bounds* is a hybrid of two earlier projects:
- **Above Par**: real-world mini-golf physics in the browser.
- **The Escape Artist**: escape-room puzzle systems.

The frame is **the Margins**, a place things slip into when they fall out of the world. You putt your way through it: **the ball is how you touch and move through everything.** Each hole is a puzzle you solve by where you send the ball.

**Story** (original; it doesn't borrow from Escape Artist or Above Par):
- **Setting:** a kid playing Route 66 mini golf in 1957 slips through the dinosaur's mouth on hole 18 into the Margins.
- **Lyle:** a guide heard through drive-in speakers.
- **The Janitor:** never seen, only his long stooped shadow with a broom, which "cleans up what doesn't belong".
- **The Surveyors:** keepers of a museum of lost things.
- **Earlier slippers:** they left clues behind, for example a 1994 camcorder kid hid in a kitchen cupboard.
- **The light:** it's *painted*, so shadows fall the wrong way, toward the sun. Real dark is dangerous.

**Art direction:**
- **Styles:** surrealist expressionism (Caligari sets, Dalí, Man Ray), crossed with painted animation backgrounds (*Samurai Jack*, *Primal*) and a stylised desert.
- **Imagery:**
  - roadside Americana half swallowed by desert;
  - a drive-in screen tilted in the sand;
  - a Golden Gate / Brooklyn Bridge warped, snapped and half sunk;
  - a motel half buried in a salt flat under several moons.
- **Treatment:** scale is played with, so ordinary objects become monumental. Any opening can be a portal: doors, cabinets, windows, manholes, pipes, caves, shoes.

---

## 2. The player experience, and the decisions behind it

### A course you can read (escape-room guidance in an open world)
**The problem:** the first build was too open, so players couldn't tell where to go.

**What was decided:**
- **A numbered putt-putt course loop.** Holes are played in order, forward is always open, and you can come back to finish a hole later. Item locks are finish conditions *inside* holes, never gates on reaching the next one.
- **Hole flags,** coloured by state: red open, grey not yet, white done.
- **A scorecard** that logs notes and clues (Tab).
- **Lyle's hints:** H plays the next of three graded hints. The speaker crackles after you've been stuck a while.
- **Clues left by earlier slippers,** hard to decipher, that must be found or *sensed*: plain, faint (fade in up close), or only visible by lantern light.
- **The back nine** are museum wings strewn across a "Land of the Lost", each on a perch you can't walk to. Portals chain them, and a rotunda hub with numbered doors opens as you visit them.

### Scale: a world, not a crater
The user wanted:
- valleys with a great salt lake between ranges;
- holes facing each other across a valley;
- a hike, sometimes a journey of miles, between holes;
- places to stop and take it in.

**Shortcuts are discovered portals.** Knowledge of the land and its lore is what makes repeat play fast. So: **no scorecard fast travel.**

**Three valleys:**
- **1, the Salt Lake:** holes 1–9.
- **2, the Lost Land:** holes 10–14, through a pass.
- **3, a stranger endgame valley:** holes 15–19, with the dark dome, the exit cave, a chessboard plain and a lighthouse.

### The guide is placed in the world
- Drive-in speaker posts jut out of the ground everywhere, beside cars or alone. You hear Lyle at them.
- Later you find a **radio** you tune to channels: hints, music, stranger things.

### The ball is precious: the shadow rule
**The ask:**
- You carry the ball between holes.
- It's dangerous to put it down.
- You can only pick it up mid-hole when leaving or hiding.
- You must put it back exactly where it was.
- There has to be a *natural* metaphysical reason for all this.

**The answer, consistent with the painted light:**
- **Holding the lie:** a ball in play is held to its lie by **your shadow**, which is painted on. In painted light it won't let go.
- **When it comes loose:** only at a hole's edge (walking away), in real dark, or when something frightening is near (hiding).
- **What happens when you lift:** your shadow stays behind, lying with its feet on the exact spot, and you go on **shadowless**.
- **One shadow, one paused hole.** To resume, return to your shadow and the ball goes back exactly. From another tee you can *whistle* it home, and that hole starts over.
- **Predators:** strays (dog shadows with no dog, the Janitor's hounds) sniff and scratch at a left shadow. Three scratches bring the Janitor, who sweeps the lie away.
- **While in play:** the ball hums. Exposure builds with time and strokes, and strays circle closer. At the top level one noses a ball you've wandered away from off its lie. Walk at a stray and it bolts.

### Holes: vertical, jagged, multi-level
**The ask:** tiered holes instead of flat straight ones. **The house style:**
- slopes that settle into **flat bowls** (so the ball isn't always parked at the back edge);
- debris ramps and **kickers**;
- **alien slime/lichen** that kicks the ball up a short way;
- broken deck tiers **hanging and swaying** from cables, with struts and debris bridging them;
- small **ball portals** that lift the ball up a tier.

A **niblick** (chip shot) comes later as a shortcut and for longer shots.

**The user's preference:** swinging pieces are fine to drop if they cause trouble. **Static shots are acceptable.**

---

## 3. Constraints the user set

- **Commits:** only commit or push when asked.
- **Paradowski assets:** keep them private; never publish them.
- **Story sources:** the narrative is original, never sourced from Escape Artist or Above Par.
- **Real putting physics:** a ramp climbs about 0.35 m at most. Bigger rises come from kicks, portals or moving decks, not arcade ramps.
- **One `.blend` per hole,** so any hole can be swapped for hero art later.

---

## 4. Architecture

**Stack:** A-Frame 1.7 (three r173) and Jolt physics (JoltPhysics.js, wasm).

**Content and narrative:**
- Content is built headless in Blender 5.2.
- Narrative is Twine, built through the user's NarrativeMCP: `narrative/build.py` turns `narrative/src/passages/*.twee` into a bundle.
- The game shows passages as captions and can offer choices.

### Blender → game pipeline (`blender/greybox/`)
- **Builders:** `gb.py` is the builder library, and each `holes/*.py` builds one hole into `blend/<stub>.blend` and `assets/greybox/<stub>.glb`.
- **World layout:** `build_world.py` writes `layout.json` (positions, anchors, course table, terrain list).
- **Build commands:**
  - holes: `blender -b --factory-startup --python blender/greybox/build_holes.py -- <names>`
  - world layout: `blender -b --factory-startup --python blender/greybox/build_world.py`
- **Gameplay as glTF extras:** each Blender object's custom property `ob` names its kind. `SPEC.md` is the contract.
  - `col` / `colhide`: colliders, visible or invisible (`mat` = floor, wall, soft, slime);
  - `portal`: a painted see-through portal pair (`link`, `when`);
  - `dark`: a ball-only hole (in one, out of its twin);
  - `target`, `use`, `item`, `story`: hole logic, clicks, pickups, captions;
  - `show` / `when`: state-gated visibility and collision;
  - `stand`, `tee`;
  - `light` / `darkzone`: painted light and real dark, for the hunts;
  - `speaker`, `flag`, `clue`;
  - `ladder`: climb to a portal or to a stand on a higher tier;
  - `swing`: a hanging deck, its children with a `mat` become riding colliders;
  - `lostbelow`: a ball resting below it is replayed from where it was struck.
- **State expressions** (`when`) use Twine variable names: `solved(3)`, `has_cell and not has_fuel`.

### Runtime systems (`src/`, `src/margins/`)

| System | Job |
|---|---|
| `ob-jolt` | Physics: real-world pairs, turf rolling resistance calibrated to a Stimpmeter, slime kicks, movers on a physics clock, and a shared `stepWorld` |
| `ob-margins` | Loads the layout and GLBs, turns markers into the game; floating-origin rebase; dark holes, targets, ladders, swings, lost-ball rules |
| `ob-terrain` | Runtime valley terrain from a heightfield: chunked LOD, painted strata, colliders near the player |
| `ob-look` | The painted-desert look: relit materials, gradient sky with moons, sun shadows, fog, region palettes |
| `ob-course` | Flags, scorecard, notes, clues, hints |
| `ob-shadow` | The ball's life (pocket, play, lifted), the shadow rule, exposure, strays, the Janitor's sweep |
| `ob-hunt` | The Janitor's patrols in hunt holes |
| `ob-stroke` | Walking, teleport, putting stance and swing, carry, climbing |
| `ob-story` / `ob-state` | Captions and choices; story state |
| `test/greybox-solver.js` | Shot solver (below) |

### Key techniques
- **Floating origin.** Regions sit kilometres apart, so everything hangs under one world root. Entering a region with a different anchor shifts the root, the hole bounds, every Jolt body, the player and the ball, keeping the 55 mm ball near the origin.
  - Static colliders are stored relative to their own centre, for precision.
  - **Never rebase in the middle of a glide or carry:** they steer toward fixed points, so wait until they finish.
- **Runtime terrain.** Blender exports a uint16 heightfield plus JSON. The game builds 64-cell chunks:
  - detail steps 1/2/4/8/16 by distance;
  - skirts hide the seams between detail levels;
  - per-face paint: salt lake, sand and dust bands, cliff strata;
  - full-detail colliders within 260 m, dropped beyond 360 m.
- **Real turf.** Rolling deceleration follows Penner's formula, calibrated so a Stimpmeter test reads true (stimp 15 in the greybox). Linear speed and spin are slowed together, and a slow ball stops dead unless the slope beats the nap (about 3°).
- **Movers** (swinging and swaying decks):
  - A parallel swing hangs `len` below its pivots and translates without tipping.
  - Its parts are kinematic boxes driven along a path on a physics clock.
  - Turf drag is computed relative to the deck's speed, and ball "speed" is measured relative to the ground.
  - A ball left resting on a swing is shrugged off.
  - The putting stance follows a ball on a swaying tier.
- **Slime.** On contact, the ball is kicked up `kick` m/s, keeping `keep` of its run. The kick uses the ball's velocity from *before* the contact step, so a pad edge can't steal speed.
- **Shot solver.**
  - **Method:** snapshots Jolt, fires putts over a grid of aim and speed (and swing phases), steps exactly like the game, carries the ball through dark holes, then rewinds.
  - **Targets:** can aim at any point in a hole's Blender coordinates and returns every hit, so you can judge how forgiving a shot is.
  - **Use:** for each hole, verify both that the intended shot works *and* that the cheat doesn't.
- **Putting stance near walls.** The stance stands on whichever side of the ball has room. The camera pulls in toward the ball when a wall is in the way, and turns to keep the ball and putter in view.

---

## 5. Lessons learned (worth carrying to the next project)

- **Physics and real turf**
  - Real turf makes arcade geometry impossible: climbs over about 0.35 m or long curls need more than 8 m/s.
  - A rolling ball leaves a bumper about 10° steeper than a mirror bounce (spin and bumper friction), so cut bank flanks for the real ball and verify with the solver.
  - Bowl rims launch fast balls. Keep about 3 m of flat run before a gap, and make lips at least 9 cm, or a skipping ball clears them.
  - A slab under a dish green must sit *below* the dish, or it covers it.
- **Colliders**
  - Decorative children of a collider become part of it and trip the ball. Keep scenery as siblings, and make pads flush with the green.
  - Jolt mesh triangles are one-sided for contacts, so face winding matters.
- **Testing in the browser**
  - Measure positions only after a rebase settles, or you read stale matrices.
  - Synthetic keypresses don't reach WASD without page focus; set `wasd.keys.KeyW` directly in tests.
- **Tooling**
  - Big inline shell heredocs break on quoting. Write edit scripts to files and run them.
  - Blender's `marker(kind, …)` shadows custom properties named `kind`; that's why the swing's property is called `motion`.
- **Portals**
  - A floor canvas you've just come up out of must not re-arm until you step off it *sideways*. Standing slightly below a raised rim still counts as on it.

---

## 6. Where it stands (2026-10-08)

**Done and pushed:**
- **Setup:** the greybox of all 19 holes plus the Route 66 slip, the narrative, the course guidance, and the painted-desert look.
- **Scale:** the 4 km Salt Lake valley with runtime terrain and a floating origin.
- **The ball:** in your pocket, and the shadow rule with strays.
- **Hole 3** rebuilt as a solver-verified par-5 climb:
  - tee slab → lichen kick → bowl → drain pipe → swaying tier → swinging deck → wide bowl → plank over the crack → top.
- **Hole 2's bank shot** fixed.
- **Fixes:** putting near walls, the manhole round trip, and ladders.

**Left to build:**
1. **Valley 1 proper:**
   - lay out holes 4–9;
   - worn trails and cairns;
   - linked doors and pipes as discovered shortcuts;
   - remove scorecard travel and add a "doors you've found" list;
   - Shift to run at about 9 m/s;
   - shrink the 19.5 MB valley file.
2. **Speaker posts** (hints only within about 6 m of one) and **the radio** with channels.
3. **Valleys 2 and 3,** then **the niblick.**
4. **Loose ends:**
   - tiered features (bowls, kickers, lichen) on the other holes;
   - place the night guard's log clue;
   - refit the motel (hole 4) to its spot on the salt;
   - link the giant lakebed door;
   - re-run the solver across every hole;
   - hands-on playtesting of feel: swing timing, stray and scratch timings, distances between holes.
