---
title: What the rethink is built on (research pass, 26 October 2026)
type: synthesis
status: draft
domains: [process, playtesting, evaluation, motivation, llm-authorship]
tags: [rethink, out-of-bounds, director, stance, research-pass, f008]
sources: ["[[sources/medlock-2002-rite-method]]", "[[sources/fullerton-game-design-workshop]]", "[[sources/sigman-2005-paper-prototyping]]", "[[sources/cockburn-2004-walking-skeleton]]", "[[sources/weinbaum-2015-eastshade-tissue-testing]]", "[[sources/van-dongen-2018-finding-enough-playtesters]]", "[[sources/birdwell-1999-valve-cabal]]", "[[sources/macklin-sharp-2016-design-values]]", "[[sources/schell-2008-art-of-game-design-lenses]]", "[[sources/juul-2005-half-real]]", "[[sources/tolkien-1947-on-fairy-stories]]", "[[sources/ueda-kaido-2005-making-of-the-colossi]]", "[[sources/lorenz-2011-social-influence-wisdom-of-crowds]]", "[[sources/kim-2025-correlated-errors-llms]]", "[[sources/panickssery-2024-llm-self-preference]]", "[[sources/kahneman-sibony-sunstein-2021-noise]]", "[[sources/hu-2024-scenecraft]]", "[[sources/yang-2024-holodeck]]", "[[sources/kao-2024-juicy-feedback-motivation]]", "[[sources/chiu-2022-real-life-escape-room]]", "[[sources/koster-2003-theory-of-fun]]", "[[sources/lazzaro-2004-why-we-play-games]]", "[[sources/elumir-2018-2019-escape-room-puzzle-design]]", "[[sources/gilbert-1989-why-adventure-games-suck]]"]
created: 2026-10-26
updated: 2026-10-26
---

# What the rethink is built on

Colin asked for the research gaps of the first ratchet ([[outputs/folds/f008-harvest-batch]]) to be filled "so we
can build the rethink with it as well". Four readers ingested 38 sources on 26 October, in four groups:
- process and playtesting;
- taste, values and worlds;
- judges and scene checks;
- escape rooms and fun.

They also wrote 10 new concept pages. This page gathers what that changes for phase 5, the rethink of Out of
Bounds. The claims are graded on their source and concept pages; here they are summarised, with the grade kept
where it matters.

## 1. Testing whether the idea is playable and fun

This is the test-first protocol Colin set ("the point is whether the original idea is playable and fun"), now with
sources behind each step:

1. **Write the goals before building.** Write the experience goals, and a must-do list of what any player must grasp
   in the first minutes ([[sources/fullerton-game-design-workshop]] [P]; [[sources/medlock-2002-rite-method]] [P]).
2. **Split rules from feel.** The rules side is tested on paper or cards. The feel side (walking, handling, timing)
   needs a small digital toy, because paper cannot test real-time feel ([[sources/sigman-2005-paper-prototyping]]
   [P]; [[concepts/prototyping]]). For Out of Bounds the split is clean:
   - the day's helping order and its knowledge are rules;
   - walking the town and handling its things are feel.

   The greybox already exists for the second.
3. **Climb the ladder: self, then confidants, then strangers** (Fullerton [P]). Colin's own sessions are director
   sessions, not cold ones.
4. **Spend fresh players one at a time.** Say nothing, and log where they stop, what they try, and whether they can
   say what they are trying to do. A fresh player is used up after one session
   ([[concepts/fresh-testers]]; [[sources/weinbaum-2015-eastshade-tissue-testing]],
   [[sources/van-dongen-2018-finding-enough-playtesters]] [P]). Valve reused about half its testers
   ([[sources/birdwell-1999-valve-cabal]] [P]), so freshness is a choice made per question.
5. **Fix between players only what you can explain and repair,** and check each fix on the next fresh player
   (RITE [P]). Stop after a set number of clean runs, fixed in advance.
6. **Ask "playable?" and "fun?" separately, from separate evidence.**
   - *Playable* is usability: can they do the must-do list?
   - *Fun* is what they do: do they choose to keep going, and do the intended feelings occur?

   Curiosity, not reported enjoyment, predicted continuing play in the largest study read
   ([[sources/kao-2024-juicy-feedback-motivation]] [E], N = 1,699). In a commercial escape room, most teams failed
   and still rated their pleasure highest of all measures ([[sources/chiu-2022-real-life-escape-room]] [E]).

   *Did they want another go?* is therefore the fun question. It is already in the S4 spec.

> [!contradiction] One change at a time against fix after every player
> RITE changes the game after a single player when the cause is clear (Medlock et al., 2002) [P]. The studio's repo
> rule is one fold, then measure. They govern different tracks. RITE is for revising a *game* between testers; the
> fold rule is for changing the *Author's spec* and crediting the change. The rethink uses RITE on the game; the
> ratchet keeps one fold at a time.

## 2. The rethink as a procedure

Macklin & Sharp's design-values exercise gives the rethink a procedure ([[sources/macklin-sharp-2016-design-values]]
[P]; [[concepts/design-values-and-lenses]]):
1. Infer the game's current values across their areas: experience, theme, point of view, challenge, decision-making,
   skill, context, emotions.
2. Change some of them on purpose (their exercise changes three).
3. Redesign until every part fits the new values.

Each old part is carried, adapted or dropped by fit. This is the project's `harvest.md`.

**Run it twice, once under each stance.** Out of Bounds would be rethought once under
[[authoring/stances/stoic-eerie]] and once under [[authoring/stances/puzzlebox-delight]], giving two conceptions.
They are then put to the same paper gate and fresh players, not compared by how much the seats agree on them (§3).
The stances act like Schell's lenses: portable, question-led, never rules
([[sources/schell-2008-art-of-game-design-lenses]] [P]).

**Subtraction is the test for what stays.** Team Ico cut whatever did not serve the stated experience, cut by
overlap, and refused conveniences that undid a central idea; the effort saved went into what remained
([[concepts/design-by-subtraction]]; [[sources/ueda-kaido-2005-making-of-the-colossi]] [P]). Ueda's own caveat
applies: they may have cut too much.

**"One law everywhere" has a limit.** Tolkien's argument is that a made world is believed because its laws hold
([[sources/tolkien-1947-on-fairy-stories]] [T]). Juul's is that players accept unexplained respawns by filing them
as rules ([[sources/juul-2005-half-real]] [T]). So the law binds what the player reads as world, not conventions
(saves, menus, fades) ([[concepts/world-consistency-and-secondary-belief]]). Some help can live in the conventions,
which resolves the old trade between the law and ease of play. stoic-eerie leaning 2 already has this scope clause.

## 3. Reading the seats (for the Director)

- **Keep seats blind.** In Lorenz et al. (2011) [E], seeing others' answers made groups converge without getting
  more accurate, and their confidence rose anyway. Read the dissenting seat first, and don't weight seats by how sure
  they sound ([[concepts/independence-of-judges]]).
- **Same-model seats share their errors.** When two models are both wrong, they choose the same wrong answer far
  above chance ([[sources/kim-2025-correlated-errors-llms]] [E]). Three copies of one model are close to one judge:
  aggregating cancels their disagreements, not their shared mistakes. The Director's rule "agreement on structure is
  evidence, on taste an open question for Colin" stands, and is now grounded.
- **No judge grades its own model's work unmarked.** Models recognise and favour their own text
  ([[sources/panickssery-2024-llm-self-preference]] [E]). Strip authorship before the critic reads, show pairs in
  both orders, and use a different model where one is available.
- **The clerk's toolkit** ([[sources/kahneman-sibony-sunstein-2021-noise]] [T], read second-hand):
  - run a seat twice on the same input to see its noise;
  - give information in sequence;
  - score the separate parts before forming an overall view;
  - aggregate by median or rank.

## 4. What escape rooms and fun suggest for Out of Bounds

These are suggestions for the puzzlebox-delight run of the rethink. Each is phrased as a question it puts to the
current game:
- Is the town a box of things to open and work, with every lock shown before its key? Today most of a repeated day is
  old commands, and 2 to 5 of 87 to 104 are new ([[synthesis/out-of-bounds-process-retrospective]]).
- Does each loop of the day teach a new pattern? A fully learned day is a finished one
  ([[sources/koster-2003-theory-of-fun]] [T]).
- Do the small questions close while the big one stays held? A world that never resolves reads as noise (Koster); a
  supply of answerable questions feeds curiosity ([[concepts/curiosity]]).
- Is handling quiet and success loud, scaled to the deed? Feedback kept for success raised competence and curiosity;
  feedback on everything lowered them (Kao et al., 2024 [E]; [[concepts/game-feel-and-juice]]). This sits well with
  an eerie, quiet world.
- Is the hard part the insight, never the doing? Searching and carrying out should be short and safe
  ([[sources/elumir-2018-2019-escape-room-puzzle-design]] [P]; [[sources/gilbert-1989-why-adventure-games-suck]]
  [P]).
- Is the pride of having helped someone counted as a kind of fun in itself?
  ([[sources/lazzaro-2004-why-we-play-games]] [P]).

## 5. Checking 3D scenes by eye (for the technical designer)

- **Don't trust coordinates a language model types.** Holodeck's typed placements ranked level with random ones;
  placements stated as relations and placed by a solver ranked best ([[sources/yang-2024-holodeck]] [E]).
- **Render and look, then fix both the scene and the checks.** In SceneCraft's ablation, removing the visual loop was
  the largest single drop (88.9 for the full system, 64.5 without the library, 26.1 without the loop as well, 5.6
  for the baseline) ([[sources/hu-2024-scenecraft]] [E]; [[concepts/render-and-inspect]]).
- **A clean geometry check can hide gaps.** Count what was placed against what was asked for.
- **Look from the player's camera:** at the spawn point, along each approach, and at each decision point. Neither
  paper does this; it is our extension [S]. It matches the look list in [[authoring/engines/out-of-bounds]].

## 6. Changes this suggests, one fold at a time (not applied)

The f008 batch is closed; these are candidates for the folds that follow it, each to be measured on its own:
- **Director: the fresh-player economy.** A stopping rule fixed in advance, fresh players spent one at a time, and
  RITE's fix-when-clear rule for games.
- **Director: seats.** Blind seats; read the dissenting seat first; a cross-model critic with authorship stripped;
  one seat run twice to see its noise.
- **Stance format:** a *convention clause* on each leaning, saying what it treats as convention and leaves alone
  (from Juul and Hogenbirk, via reader B).
- **Technical designer:** placements as relations, not coordinates; count placed against requested; render and
  inspect from the player's camera.

## 7. Gaps still open

- Fullerton's playtesting chapters in full.
- An empirical study of the plausibility illusion (Slater, 2009).
- Verga et al. (2024) on juries of different models.
- Salganik et al. (2006) on social influence on taste.
- Hicks et al. (2019) and Kao (2020) in full.
- Escape-room studies at scale.
- Any study of game feel in slow, first-person exploration play.
- Any check of vision-model readings of game screenshots against players.

Each reader's staging file lists its gaps in full.
