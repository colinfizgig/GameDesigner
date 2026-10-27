---
title: "Engine profile: Out of Bounds (A-Frame + Jolt, Blender greybox)"
type: meta
engine: out-of-bounds
version: 2
status: draft
source_sha: 03ec122
created: 2026-10-08
updated: 2026-10-26
---

# Engine profile: Out of Bounds

Read from the snapshot `raw/projects/out-of-bounds@03ec122/` (the Blender greybox
`SPEC.md`, `conception.md`) and from game:out-of-bounds/harvest. The game
repo is `D:\03_Work\Private\testGodot\OutOfBounds`, branch `narrative`, and it
is **read-only to the Author**. S3 hand-offs are documents that Colin, or a
session in that repo, builds from.

## The stack
- A-Frame 1.7 (three r173) and Jolt physics (wasm). It runs in the browser, on
  desktop and in WebXR. VR support exists in the portal code but is untested in
  the game.
- Content is built headless in Blender 5.2: **one `.blend` per hole**
  (`blender/greybox/holes/hNN_*.py` → `blend/<FILE>.blend` +
  `assets/greybox/<FILE>.glb`). `layout.py` places the holes in the world.
- Narrative is Twine/SugarCube through NarrativeMCP (`narrative/build.py`). The
  game shows passages as captions, and the `when` expressions use the Twine
  variable names.

## Units and axes
Metres. Blender is Z-up, and the export is Y-up. North is Blender +Y, which is
A-Frame −Z. Each hole is built around its own origin, with the tee near
(0, 0, 0). The ball is 55 mm across and the cup 139 mm.

## The marker contract (glTF extras, custom property `ob`)
An S3 unit spec is written in these terms:

| `ob` | Use in a hand-off |
|---|---|
| `col` / `colhide` | every surface the ball or player touches; `mat` = floor / wall / soft / slime (`kick`, `keep`) |
| `tee`, `stand` | the ball's spawn point; the player's arrival point |
| `target` | a cup or receiver: `id`, `r`, `maxv`, `keep` |
| `portal` | a see-through portal pair: `id`, `link`, `w`, `h`, `walk` (1 = step-through), `hidden`, `when`. The face points along local −Y. |
| `dark` | a ball-only blind hole: `id`, `link`, `r`, `when`. The ball exits along the partner's −Y and keeps its speed. |
| `use`, `item` | click interactions; `$has_<id>` items (round 2 avoids item chains) |
| `story`, `clue`, `speaker` | captions, clues (`sense`: plain / faint / lantern), voice positions |
| `show` | state-gated visibility and collision (`when`) |
| `flag`, `ladder`, `swing`, `lostbelow`, `light`, `darkzone` | as in `SPEC.md` |

**State expressions** (`when`) use Twine variable names, e.g. `solved(3)` or
`has_cell and not has_fuel`.

## Physics limits (constraints of the medium)
- Real turf: a ramp climbs **about 0.35 m at most**. Bigger rises come from
  kicks, portals or moving decks. Turf calibrated to stimp 15.
- A rolling ball leaves a bumper about 10° steeper than a mirror bounce, so cut
  bank flanks for the real ball and check them with the solver.
- Bowl rims launch fast balls. Keep about 3 m of flat run before a gap, and lips
  of at least 9 cm.
- Portals: no recursion (a portal seen through a portal shows a blank board),
  about 45 m of useful view range, and one-sided Jolt triangles (winding
  matters).
- Floating origin across regions: never rebase in the middle of a glide or a
  carry.

## The shot solver (`test/greybox-solver.js`)
It snapshots Jolt, fires a grid of aim × speed, steps exactly as the game does,
carries the ball through **dark holes**, and returns every hit. **Gap:**
painted-portal (`portal`) transit isn't supported yet. Every round-2 conception
names it as the first build item, so an S3 hand-off for portal holes must
include that work, or it must fall back to manual checks.

Each S3 unit gives solver checks as: **must succeed** (route, aim band, speed
band) and **must fail** (cheats).

## Craft specific to this game (moved from the skins, f008, 2026-10-26)
The skins were made generic; what was Out of Bounds's own lives here.
- **Atoms:** the ball (what it triggers, carries, breaks or opens); the portal
  kinds (step-through, ball-only, see-through, switched, one-way), each with its
  momentum and orientation rule; world objects that respond to the ball; the
  player off the ball.
- **Three ways through a hole:** one bypasses an obstacle through a portal, one
  is found only by exploring, one is pure golf. The stroke stays the same; what
  changes is what it means.
- **Links table:** portal pairs, with kind, both ends (position and facing),
  momentum and orientation rule, what each carries (player, ball, view), state
  gate, route.
- **Checks:** shots as aim and speed bands, plus any mover phase; the lost ball
  always comes back.
- **Consultants:** MacKenzie for a hole's several routes.
- **Grounding:** [[concepts/portal-mechanics-and-puzzles]],
  [[concepts/minigolf-hole-design]], and the engine facts in
  game:out-of-bounds/harvest.

## Tools (Colin, 2026-10-26)
Engines and tools are interchangeable, so the brief names none. A-Frame is the
prototyping tool. Godot is open if it offers something better; the original
repository is a Godot project. A move between them is a build decision, made
here, not a design change.

## The greybox as built (to 2026-10-26)
The S2 greybox (`game:out-of-bounds/drafts/greybox/`) runs on A-Frame 1.8
over three r184 (WebGL; WebGPU opt-in), with its own walker and no Jolt. The
day's engine is `day.js`, with its scripted checks. Its README has the history.

**The look list** (walk and screenshot each new or moved piece from the
player's camera before hand-off):
- clear of the road and its shoulders;
- facing the road, signs readable from it;
- sitting on the ground, no float, no buried edge;
- doors open and passable, interiors reachable;
- every interactive thing reachable and in line of sight;
- no walls through roofs, no doubled parts;
- walk time from its neighbours checked against the engine's minutes.

## Build-order convention
Greybox the toy room and unit 1 first. Run the solver, then five cold players,
before building more.
