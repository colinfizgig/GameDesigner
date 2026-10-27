# Out of Bounds (working title)

An abstract escape/adventure game grown from two A-Frame parents —
**Above Par-adowski** (physical VR mini golf) and **The Escape Artist**
(point-and-click escape room) — using Lev Manovich's *Soft Cinema* as the
organising idea: a database of game atoms, a director that assembles each
run by authored rules, and a montage of in-world frames.

Private. Parent assets belong to Paradowski Creative — do not publish.

## The core idea

**The ball is your hand.** You can only touch the world by sending the ball
to it. Golf systems become escape/adventure systems:

| Golf | Becomes |
|---|---|
| Cup | Receiver — any slot the ball can be sent into |
| Golf bag | Inventory — balls are items, clubs are tools/verbs |
| Strokes / par | Action budget, narrator reacts |
| Teleport-to-ball | Travel — you go where your ball goes |
| Out of bounds | The goal: escaping is going out of bounds |

## Run

```
npx http-server -p 8095 -c-1 .
```

Open http://localhost:8095 (add `?nolock` to keep the cursor visible —
also how automated tests drive input).

Desktop: WASD + drag to look, click near the ball to step up, mouse aims,
right mouse / Shift sights the line, left-drag or hold Space to swing.

## Room Zero (the authored spine)

1. Room Zero is a paper sketch. Its cup is only drawn; the gate is shut.
   A painting standing at the west bumper shows a live view of a memory.
2. Putt the ball into the painting — you follow it into the memory: one of
   Above Par's holes (its real collider geometry), also a sketch.
3. Sink the memory's hole: colour floods it, you're carried back.
4. Colour floods Room Zero from the painting; the cup is real now.
5. Sink it, the gate drops; putt the ball out of bounds to leave.

## Art by state

Three abstract sets built headless in Blender from the parents' real
geometry (`blender/abstract.py`, `build_A/B/C.py`; run with
`blender -b --factory-startup --python blender/build_A.py -- EEVEE`):

- **A · Paper Strata** — the unrestored world: parent forms sliced into
  stacked card. Room Zero starts dressed in it.
- **B · Noguchi Playscape** — the restored world: the same forms as soft
  playground sculpture in Above Par's colours. The colour flood morphs A
  into B (`ob-skin` before/after sets share `ob-paper`'s ink front).
  Only the room is restored — the world beyond stays paper.
- **C · Shard Memory** — memories: Escape Artist's objects drifting apart
  around the Above Par hole, dissolving as the memory's colour returns.

## The reel (Soft Cinema)

`src/ob-reel.js` cuts each run from a seed (`?seed=1234`, shown on the
start and end screens): which Above Par hole the memory is (1, 2, 3, 7, 8),
the palette colour returns in, and which narrator phrases answer each
moment. The narrator is The Escape Artist's painter, re-cut:
`tools/cut-fragments.mjs` splits every recording into caption-sized
phrases, snapping cuts to real silences (ffmpeg silencedetect), into
`data/fragments.json` (149 of 166 cut cleanly; only clean ones are used).
Cues can splice phrases from different takes into one line.

Debug params: `?hole=N` forces the memory, `?start=memory` begins inside
it, `?nolock` keeps the cursor.

## Code

Plain classic scripts, no build step. Everything is namespaced `ob-`.

- `src/ob-reel.js` — the seeded director (plain global `obReel`)
- `src/ob-ball.js` — the one ball: spawn, stroke counting, respawn, swallow,
  `ob-touch` events
- `src/ob-stroke.js` — desktop putting (from Above Par's `desktop-golf`,
  free aim) + follow cam + carry-to-ball travel + ground follow
- `src/ob-receiver.js` — `ob-receiver` (cup → emits to targets) and
  `ob-exit` (escape zone)
- `src/ob-paper.js` — paper sketch → colour flood material (per room)
- `src/ob-world.js` — `ob-room`, `ob-world` (travel/fades), `ob-memory`
  (builds a memory from an Above Par hole), `ob-portal` (painting with a
  live render-target view)
- `src/ob-narrator.js` — plays re-cut phrases with captions (Web Audio)
- `src/ob-spine.js` — Room Zero's story logic
- `src/ob-game.js` — overlays, HUD, hints, toasts
- `assets/models/ap/` — Above Par hole colliders; `assets/audio/narrator/`
  — Escape Artist narrator takes (both Paradowski's — private)
- `vendor/physx/` — pinned PhysX pair from Above Par (c-frame/physx 0.1.x
  glue + 0.1.3 wasm). Never upgrade one of the three files alone.

A-Frame 1.7.0 + this PhysX build verified working (spike, 2026-10-02).

## Kinematic club rules (inherited from Above Par)

Enable the club body while the head hovers in the air; slew aim, never
snap; only move the club once its body is removed; ghost it while the ball
rolls; defer every physics add/remove by a tick.
