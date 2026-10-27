# Out of Bounds — Story Bible

*A putt-putt escape through the world between worlds.*

Status: **first full draft, playable, replayable.** 153 passages and about 17,000 words: the slip, 18 holes, the Nineteenth, seven endings and an Endings gallery that persists across playthroughs. It is built through NarrativeMCP with a world bible, 21 locations, the portal graph, 37 variables and 6 bottlenecks.

## Build and play

```
C:\Python313\python.exe narrative\build.py
```

The build replays `src/world.json` and `src/passages/*.twee` through the NarrativeMCP server (it uses the server's `mcp_bridge`), validates them, and writes:

- **`out-of-bounds.twee`**: the SugarCube 2 / Twee 3 source. In Twine 2, use *Library → Import*.
- **`out-of-bounds.html`**: the playable game, published with the SugarCube 2.37.3 format from the Twine app (`vendor/`). The server's own `save_html` is a Yarn player and can't run SugarCube macros, so it isn't used.
- **`out-of-bounds.bundle.json`**: the world bible, location graph and narrative, for game tooling.
- **`build-report.json`**: the results of `validate_story`, `validate_spatial` and `audit_context_blindness`, plus stats.

**Tests:** `test/walkthrough.js` clicks through the published HTML, using only links that are actually on screen. There is one route per ending: `bothHome`, `home`, `later`, `strandedLate`, `strandedPutt`, `voice` and `swept`. There is also `retry`, which gets stranded by time and then recovers in the same run. All of them pass. Run one per fresh session:

```js
const t = await import("./test/walkthrough.js"); await t.run("bothHome")
```

**Known audit noise:**
- The context-blindness audit reports "dead branches" in hubs it reaches by revisiting, and in SugarCube system passages (`StoryCaption`, `Widgets`).
- It reports SugarCube built-ins (`visited()`, `not`, `_temp` variables) as undeclared.
- It reports names in passages that set their own reveal flag first (`H05_Focus`, `H11_Arrive`), or that only a gated link reaches (`Lyle_Free`).

None of these are real problems. The walkthrough tests are the source of truth for solvability.

---

## Premise

**July 1957, Route 66, Arizona.** The Hale family's road trip stops at the **Putt-a-Saurus**, a roadside course under a forty-foot fiberglass brontosaurus. On hole 18, the dinosaur swallows your ball for keeps, as every last hole does. You walk out through the exit cave slightly after your family ahead of you, and you come out somewhere else.

**The Margins** are where things go when they fall out of their own reality. Mostly that means places, pieces of places, and objects:
- a filling station cut like a loaf;
- a truss bridge diving into the dirt;
- a museum with no building behind its facade;
- a drive-in that still shows something.

Now and then a person falls in too. Each person who slipped through called the place something different.

**The scorecard** you find in hole 1 lists eighteen holes, written in a hand that isn't yours. Below the last line someone has written **19: Pay here. Exit cave closes at** and then a time that keeps changing.

**The way home is the way you came:** the exit cave. It opens only while the Margins' clocks line up with home time, and you can see that window on your watch. Inside, you pay your ball at the ball-return and make **one putt** to send it through the closing curtain of light before you follow it. Arrive too late or with no ball, or miss the putt, and the cave closes with you on the wrong side.

## Rules of the world (show these, never state them)

1. **The ball is heavy with the real.** It hums, it glows faintly, and it opens what is shut. Things here want it: the portals, the voice in the speakers, the Surveyors' archive. The Janitor wants it gone.
2. **Two kinds of hole:**
   - **Painted holes** (paintings, screens, framed doors) show where they lead. A person can step through.
   - **Dark holes** (a boot heel, a tailpipe, a mail slot, a drain) are blind both ways and fit only the ball. *The ball scouts, and you follow when you can.* You find a dark hole's other end by finding its twin.
3. **Painted light is safe; real dark is not.** Shadows here are painted on and often fall the wrong way. Where the paint runs out, the dark is real, and the dark is the Janitor's body.
4. **Every place keeps its own time.** Clocks melt, drain upward or stop. Your borrowed wristwatch is the only honest clock. How far it drifts decides *whether* the exit cave is still open, and *when* you come out.
5. **Things that don't belong get cleaned up.** Bare, clean patches in the dust show where something used to be. A wet sheen drying on the ground means the Janitor has passed through.
6. **The Nineteenth Hole keeps your ball.** That's the price, as at every course.

## Cast

| Who | What | Notes |
|---|---|---|
| **You** | 15, sunburned, Dad's too-big watch, a rental putter, one lime-green ball | You name yourself at the start (default "Robin"). |
| **The voice in the speakers** → **Lyle Doss** | He runs the Starlite Drive-In and talks through any loudspeaker: speaker posts, the gas-pump intercom, the jukebox, a transistor radio. | He is warm, funny and lonely, and he wants your ball. He slipped on the Putt-a-Saurus's opening day in **1930**, when miniature golf was a national craze. He was the owner's son. He nearly paid the exit cave in 1930, but the Janitor came, his ball rolled into the dark, and the Surveyors saved it as **Specimen No. 1**. Without a ball he can't leave. You learn his name only after the projector is focused. |
| **The Janitor** (the Hunter) | Never seen whole. It is a long, stooped shadow with a push broom that moves across painted ground **on its own**, and it arrives before anything that could cast it. Where the dark is real, the dark *is* it. | It cleans up whatever doesn't belong, and you don't belong. It never speaks; it hums an old song off-key. Its signs are keys jangling at hip height, a mop bucket's squeak, a wet sheen drying on the dust, yellow **CAUTION WET FLOOR** signs, and bare, clean patches where things used to be. Painted light holds it off; real dark is where it walks. |
| **The Surveyors** | Three tall, slender figures in pale pressure suits with smooth mirrored faces, like a 1950s B-movie poster gone quiet. They move in unison and glow faintly when afraid. | They are aliens who slipped through like everyone else and are running from the Janitor too. They built the museum as an **archive**, to catalogue and preserve everything before it is cleaned away, and they type placards and catalogue cards. Yours is already waiting. They are wary allies, frightened, meticulous, and kind in a way that would keep you safe in a glass case forever. They speak only in light and pictograms. Their saucer (hole 11) is damaged, and its spare power cell is the one thing they can lend. |
| **People who slipped through earlier** (traces only) | a 1920s barnstorming pilot (logbook); a Dust Bowl family (the camp in Room 4, the painted lantern); a 1980s mall guard (patrol log); a 1990s kid (camcorder tapes); a Victorian spiritualist (planchette notes) | Lore and graded hints. Several are preserved, alive and asleep, in the Surveyors' galleries (hole 13). |
| **The Hale family** | Dad (Kodak Brownie), Mom (cat-eye sunglasses), June (8, melting Dreamsicle), a '54 Ford Country Squire | **Only you slipped.** The family exists in voices, a scratched wish, and an empty car that is somehow here. |
| **Dinosaurs** | Real and natural, *Land of the Lost* style, living in the chasm | Dangerous, not evil. The song B-7 puts them to sleep. Even they go quiet when the keys jangle. |

## Structure

- **Act I, The Slip:** Route 66 and hole 1 (the tutorial). It ends when the voice first speaks.
- **Act II, The Flats (holes 2–9):** the front nine, open around the drive-in hub, in any order.
  - Every hole can be solved with what the Flats hold.
  - Four holes leave **something unfinished** that only the back nine can supply.
  - The back nine can be **seen** from here but not reached: the chasm through the diner's kitchen door, blurry previews on the drive-in screen, the museum's pulsing light.
  - The Janitor is evidence only: wet sheen drying, keys, a mop bucket, wet-floor signs, clean patches, and a shadow that once, at the edge of your eye, moves on its own.
- **Act III, The Collection (holes 10–18):** the museum (the Surveyors' archive) is the back-nine hub, and its wings open onto the outside world.
  - Items flow back to the Flats: coin → jukebox, cell → pump, lens → projector, hour → Room 9.
  - Four holes are **Janitor hunts**: 13, 15, 17 and 18. Painted light is safe. Hold still when its shadow passes, and never let your ball roll into the real dark.
  - It ends at the exit cave, the Nineteenth.

## The eighteen holes

Portal kinds: 🖼 painted (step through), ⚫ dark (ball only). **Needs** and **gives** are the dependency chain.

| # | Hole | Par | The putt (puzzle in golf terms) | Portals | Needs | Gives | Story beat | Janitor |
|---|---|---|---|---|---|---|---|---|
| 1 | **The Belly**: inside a toppled fiberglass dinosaur, where you come to after the exit cave | 2 | Bank off a rib and up the narrowing tail tube. The ball's hum splits the hatch seam. | ⚫ the tail | none | **scorecard** | Your family's voices, just ahead in the cave, fade into a speaker hum. The scorecard is in a stranger's hand. | none |
| 2 | **Comet Gasoline, Sliced**: a station cut into five offset slabs | 3 | Line the putt through the gaps between slabs to reach the office slice's map rack. *Later:* the dead pump. | ⚫ tire stack | none · *later: power cell* | **road map** (its roads pair the dark holes) · *later:* **fuel** | The voice first speaks through the pump intercom: "Mind the shadows that come first." | a wet sheen drying in the oil |
| 3 | **The Buried Bridge**: a truss bridge diving into the ground at 40° | 3 | Putt up the deck as a ramp, jumping the gap where a plank is missing. The span ends in sky. | 🖼 the span to the sky islands | none | **wedge** (the loose plank, a portable ramp) · the route to hole 8 | The first look at the whole Margins from above, with clean bare patches scattered across it like bite marks. | none |
| 4 | **Vacancy Motor Court**: nine rooms, each door opening on somewhere else | 3 | The rooms chain: putt through Room 2's door into Room 6's bathtub, and so on, to reach the Okie camp in Room 4. *Later:* Room 9 opens only at a certain hour. | 🖼 room doors | none · *later: the garden hour* | **painted lantern** (safe light) · *later:* **Room 9 → hole 17** | The Dust Bowl family's camp and a letter to a son who never came. | a CAUTION WET FLOOR sign in Room 7, and an empty bed made perfectly |
| 5 | **The Starlite Drive-In**: the hub | 2 | Putt the ball through the booth's film slot to "pay". He gives it back the first time. Trade him the WINGS reel for a ticket. *Later:* lens → focus. | ⚫ film slot · 🖼 the screen | **WINGS reel** · *later: lens + ENDGAME reel* | **ticket** · *later:* the screen becomes walkable (→ hole 15) and the home movie (→ **Lyle's name**) | Trust: he could keep your ball, and he doesn't, yet. | none (he keeps the lot lit) |
| 6 | **The Big Boot**: a two-storey cowboy boot | 2 | Putt into the worn heel and the ball vanishes. It comes rolling back down the dry riverbed minutes later, warm and smelling of ferns. | ⚫ the heel ↔ the twin boot at the chasm | none | **knows the boot twin** | You learn that dark holes have twins. | keys jangling, far off, and a mop bucket's squeak |
| 7 | **The Upside-Down Diner**: a railcar diner on its roof | 3 | Walk on the ceiling and bank through the pass-through: the order bell rings and the kitchen door swings open onto the chasm far below. *Later:* a coin in the jukebox. | 🖼 kitchen door (view only) | none · *later: coin* | **napkin "B-7 puts them to sleep"** · a view of hole 10 · *later:* **B-7 plays on every speaker** | The cook's note on the ticket spike. Pie that tastes of nothing. | none |
| 8 | **The Sky Islands**: floating mesas | 4 | Sky canvases link island to island. Drop the ball down onto the biplane's wing and bank it into the cargo hatch. | 🖼 sky canvases | the bridge (hole 3) | **WINGS OVER NOWHERE reel** · the pilot's logbook | The barnstormer's last entry: "Missed the cave by a minute. Kept the ball. It won't let me keep it long." | a shadow on the clouds, moving against the wind |
| 9 | **The Museum Steps**: a facade standing alone in the desert | 3 | The steps are too steep: lay the wedge, putt up to the donation-box slot, and the ball trips the latch inside. Hold the lantern at the dark threshold. | ⚫ donation slot | **ticket + wedge + lantern** | **the museum opens → Act III** | The Surveyors' placard on the stand: *"VISITOR WITH PUTTER, 1957 · To be preserved."* | **evidence peaks:** a wet-floor sign on the top step, still dripping |
| 10 | **The Chasm**: a canyon too deep for the Flats, with sleeping dinosaurs | 4 | The rope bridge is drawn up on the far side. The only way to the lever is the boot: putt into the heel at hole 6 and the ball shoots out of the twin boot into the lever. To cross, you need B-7 playing. | ⚫ boot twin · 🖼 natural-history wing | **knows the boot twin + B-7 playing** | **bridge down** → hole 11 | Land of the Lost: stepping between sleeping giants. | a clean, bare stripe through the ferns where something was |
| 11 | **The Saucer**: half buried at an angle | 3 | Gyroscope rings act as loops, and the ball's path depends on the order you spin them. Solving it shows the Surveyors you can help, and they lend the spare cell. | ⚫ the cell socket | bridge down | **power cell** (lent) · the pictogram log of the Janitor's rounds · *later:* **give the cell back** after the pump has run (the Surveyors fly home, and the home endings get a silver coda) | **You meet the Surveyors**, hiding in their seats and glowing with fear. | none (they keep the lights on) |
| 12 | **The Long Corridor**: a dying mall that's longer than it is | 4 | Putts loop back from behind you. Break the loop through the wishing fountain's drain. The dead cinema's projection room is behind a vent. | ⚫ fountain drain · vent | none | **coin** (a nickel scratched *"I wish Robin comes back — June, 1957"*) · **ENDGAME reel** · the guard's log | **June's wish.** Time moves differently. | the guard's log: "Mopping starts at closing. Closing is always." |
| 13 | **The Galleries**: the Surveyors' archive | 4 | Thread the ball between vitrines along pools of painted light, through a display case's keyhole, to tip the lens off its plinth. Never let the ball roll into the dark. | ⚫ keyhole | **lantern** | **lens** | Earlier slippers preserved, alive and asleep. Bare plinths where exhibits were cleaned away. **The Janitor's shadow, seen moving on its own.** | **HUNT 1** |
| 14 | **The Clock Garden**: dead trees hung with melting clocks | 3 | The drooping faces are soft ramps. Putt into the great clock's winding hole to set the hour. Choose whether to set your own watch too. | ⚫ winding hole | **winding key** | **the hour set** (→ Room 9) · *optional:* **watch reset** (fixes drift and keeps the exit window open) | Time is the cost of everything. | none |
| 15 | **The Endgame Plain**: a checkerboard to the horizon | 5 | Turn-based: every putt is a move. The Janitor's shadow sweeps the board one rank at a time, and painted squares are safe. Knock over pieces to tilt the board and reach the white king's key. | 🖼 the drive-in screen (ENDGAME) | **lens + ENDGAME reel** | **winding key** | A game you didn't agree to. | **HUNT 2** |
| 16 | **The Lighthouse in the Dust**: on a dried seabed | 3 | Fill the tank, then putt the ball into the lamp's ignition cup to turn the beam of darkness to light. | ⚫ ignition cup | **fuel** | **beam lit** (painted light across the dark flats → hole 18) | The 1990s kid's camcorder tapes in the rain room. One frame shows the shadow with no one casting it. | the beam drives it back |
| 17 | **The Catalogue**: the Surveyors' archive office, through Room 9 | 4 | The Janitor finds things by their cards. Under a swinging bulb, bank the ball along the drawer fronts to pop drawer H, and pull your card before the mop reaches the doorway. *Optional:* the velvet stand with Specimen No. 1. | 🖼 Room 9 door | **the hour set** | **your catalogue card** (the Janitor loses your trail: `janitorNear` resets) · *optional:* **Lyle's 1930 ball** | Your glass case, prepared and your size. The Surveyors meant well. | **HUNT 3** |
| 18 | **The Putt-a-Saurus, Again**: the course you left, rebuilt wrong | 5 | Play hole 18 under the moving lighthouse beam, from one pool of painted light to the next. The exit cave breathes at the far end. | 🖼 the exit cave | **beam lit** | the way to 19 | Your family's car is here, empty, the engine ticking. The radio plays B-7. | **HUNT 4, the finale** |
| 19 | **The Nineteenth Hole: the Exit Cave** | — | Turn in your scorecard and pay your ball at the return. Then make **one putt**: through the closing curtain of light, the ball first, then you. | ⚫ the ball-return · 🖼 the light | **holes 1–18 solved** · inside the **watch window** · **a ball** | **an ending** | ALL BALLS ARE KEPT. June calls your name, just ahead. | the cave mouth behind you darkens |

Total par: 60.

## Dependency chart

```mermaid
flowchart LR
  %% the museum rotunda is the back-nine hub (location museum_rotunda)
  subgraph FRONT["Front nine - The Flats"]
    H1[1 Belly] -->|scorecard| H5
    H3[3 Bridge] -->|route| H8[8 Sky Islands]
    H3 -->|wedge| H9
    H8 -->|WINGS reel| H5[5 Drive-In]
    H5 -->|ticket| H9
    H4[4 Motel] -->|lantern| H9[9 Museum Steps]
    H6[6 Boot] -->|boot twin| H10
    H7[7 Diner] -->|napkin B-7| H7J
    H2[2 Station]
  end
  H9 ==>|museum opens| BACK
  subgraph BACK["Back nine - The Collection"]
    H12[12 Mall] -->|coin| H7J[7 Jukebox: B-7 plays]
    H7J -->|dinosaurs sleep| H10[10 Chasm]
    H10 -->|bridge down| H11[11 Saucer]
    H11 -->|power cell| H2P[2 Pump]
    H2P -->|fuel| H16[16 Lighthouse]
    H4 -->|lantern| H13[13 Galleries]
    H13 -->|lens| H5F[5 Projector focus]
    H12 -->|ENDGAME reel| H5F
    H5F -->|screen| H15[15 Endgame]
    H15 -->|winding key| H14[14 Clock Garden]
    H14 -->|hour| H4R[4 Room 9]
    H4R --> H17[17 Catalogue]
    H16 -->|beam| H18[18 Again]
  end
  H17 -.->|Lyle's ball, optional| H19
  H18 --> H19((19 Exit Cave))
```

There are no cycles. The front nine never needs the back nine to *open* the museum. Every back-nine item returns to a front-nine leftover, which is the "a later hole solves an earlier one" feel.

## Endings

| Ending | Condition | What happens |
|---|---|---|
| **Home: the same afternoon** | inside the window · putt made · `watchSet` or `watchDrift` ≤ 1 | You come out of the exit cave a few steps behind your family, as if you'd only lagged. June turns round, sticky with Dreamsicle: "Where's your ball?" Your watch is right. |
| **Home: years later** | inside the window · putt made · `watchDrift` 2–3 | You come out of the cave into the same parking lot, but the course is a ruin and the brontosaurus has faded pink. Taped inside the cave mouth is a letter in your mother's handwriting, dated 1983. |
| **Both home** (the true ending) | your ball and Lyle's 1930 ball · inside the window · both putts made | Lyle goes through first, an old man stepping into 1957, toward his father's ticket shack. His father, older still, looks up from the cooler. You don't see the rest. Your family is just ahead. |
| **The voice in the speakers** | give Lyle your ball, without his own | He goes home and you stay. Some time later a speaker post crackles and a new kid with a putter looks up. You hear yourself say: "Mind the shadows that come first." (The loop.) |
| **Stranded, for now** (recoverable) | outside the window (`watchDrift` ≥ 4) | The light is cool and hard as glass. Lyle calls you back: the cave opens again when the clocks line up, so remember the pilot's garden. **You keep playing:** set your watch at the clock garden and return. It counts as an ending found either way. |
| **Lost ball** | the one putt missed (edge or soft) | The iris closes on your ball and not on you. ALL BALLS ARE KEPT. Final. |
| **Swept** | `janitorNear` reaches 3 during a hunt | The last passage is a clean, bare patch on a gallery floor, and a yellow sign: CAUTION WET FLOOR. |

### Replay: an escape room you solve more than once

The goal is to **find all seven endings**. Failing should teach you how to get the next one.

- **Memory across playthroughs** uses SugarCube's `memorize`/`recall` (stored in the browser):
  - `$past` holds the endings found so far;
  - `$runs` counts how many times you've walked into the exit cave;
  - each ending passage records itself with `<<ending "id">>`.
- **The Endings gallery** (sidebar menu, endings, and the start screen) shows each found ending by title. Unfound ones show only a clue: *"Home is a place and a time."*, *"The edges close first."*, *"Every booth needs a projectionist."*, *"Somebody has been waiting even longer than you."*
- **The Margins remember you.** Later runs change in small ways:
  - **The start screen** says "You have been here before".
  - **The exit cave:** after a time ending, you check the watch first.
  - **Lyle** sounds like a man who has watched this picture before.
  - **The pilot's log:** *Set your watch* is now underlined "in a hand that looks a little like yours".
  - **The galleries:** after Swept, your ankle goes cold before anything touches it, and the old lesson surfaces: stay in the light, and don't dim it.
  - **The clock garden:** it reminds you what happens if you leave the watch wrong.
  - **The final putt:** after Lost ball, you remember which part of the light closed first.
- **Test:** `test/walkthrough.js` route `retry` gets stranded by time, sets the watch in the same run, and goes home. Clearing only `sessionStorage` between runs keeps the memory, for collector testing.
- **Next:** make the final putt harder once it has been play-tested.

## Twine conventions

- **Format:** SugarCube 2, Twee 3. The source is in `src/passages/`, one file per hole; `build.py` compiles it through NarrativeMCP.
- **Passage names:** `H07_Arrive`, `H07_Look_*`, `H07_Putt_*`, `H07_Solved`, plus `Lore_*`, `Hunt_*` and `End_*`. Each `H##_Putt_*` choice is one shot through one portal, which maps directly to geometry for the game.
- **Tags:** `hole-07`, `portal-painted`, `portal-dark`, `item`, `lore`, `hunter`, `bottleneck`, `ending`, `start`.
- **State:** declared in `StoryInit` and mirrored in `src/world.json`.
  - items: `$has_*`;
  - `$ball`, `$watchDrift`, `$janitorNear`, `$trust`;
  - `$solved`, the scorecard.
- **Sidebar (`StoryCaption`):** the watch, where the ball is, the scorecard, and the inventory.

## Hand-off to the game

For each hole, the passages give:
- **the set piece**, for Blender;
- **every portal** and whether it's painted or dark;
- **the intended putt line or lines**, plus wrong-but-interesting lines (each `Putt_*` passage);
- **the items in and out;**
- **the hunt rules:** where the painted-light pools are, where the dark is, and how the Janitor's shadow moves.

`out-of-bounds.bundle.json` carries the world bible and location graph for tooling. The server's greybox and layout tools (`set_location_layout`, `set_building`, `auto_layout`) can rough out hole layouts later.
