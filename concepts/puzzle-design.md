---
title: Puzzle design
type: concept
status: draft
domains: [mechanics, structure, aesthetics]
feeds: [handbook, instruments]
evidence: mixed
tags: [puzzles, right-answer, rules, checkpoints, confident-answer, one-idea, effort-and-inspiration, obfuscation, red-herrings, problems-not-puzzles]
sources: ["[[sources/kim-2008-art-of-puzzles]]", "[[sources/nicholson-2016-ask-why]]", "[[sources/nicholson-2015-peeking-behind-the-locked-door]]", "[[sources/spector-2000-deus-ex-postmortem]]", "[[sources/juul-2002-emergence-and-progression]]", "[[sources/nutt-2011-blow-designing-the-witness]]", "[[sources/nutt-2012-hayashida-mario-level-design]]", "[[sources/baumer-2015-monkey-island-2-puzzle-dependencies]]", "[[sources/danek-2014-phenomenology-of-insight]]", "[[sources/gilbert-1989-why-adventure-games-suck]]", "[[sources/elumir-2018-2019-escape-room-puzzle-design]]", "[[sources/veldkamp-2020-escape-education]]"]
created: 2026-10-08
updated: 2026-10-26
---

# Puzzle design

## Definition

The craft of making problems that are pleasant to solve and whose solution,
once found, is plainly right. A puzzle needs clear rules (what can be done),
a clear goal (what counts as solved), and a gap between the two that the solver
closes by thinking rather than by luck or labour. This page covers the single
puzzle; how puzzles connect is in [[concepts/puzzle-dependency-charts]] and
[[frameworks/nicholson-escape-room-structures]]; how many ways there are
through one is in [[concepts/multiple-solutions-and-systemic-design]].

## Origin

The working definition is Scott Kim's
([[sources/kim-2008-art-of-puzzles|Kim 2008]]). Puzzle craft rules in the
vault come mostly through Nicholson's reading of Selinker & Snyder's
*Puzzlecraft* ([[sources/nicholson-2016-ask-why|Nicholson 2016]],
pp. 12–13), and from adventure-game, immersive-sim and Nintendo practice.

## Claims

**What a puzzle is**
- [P] A puzzle is a problem that is fun to solve and has a right answer, though
  there may be more than one ([[sources/kim-2008-art-of-puzzles|Kim 2008]]).
- [P] Clear rules are what separate a puzzle from an everyday problem; puzzles
  differ from toys (no set goal) and from competitive games (beat someone)
  ([[sources/kim-2008-art-of-puzzles|Kim 2008]]). See
  [[concepts/defining-games]], [[concepts/paidia-and-ludus]].
- [T] A pure progression challenge has its solution written into the design;
  progression games get walkthroughs, emergent ones strategy guides
  ([[sources/juul-2002-emergence-and-progression|Juul 2002]], pp. 324,
  326).
- [T] A puzzle with no choices is a task; it can still be enjoyable if the
  activity is, but it is not a puzzle
  ([[sources/nicholson-2016-ask-why|Nicholson 2016]], p. 12, after
  Selinker & Snyder).

**What makes one good**
- [P] Balance effort and inspiration: too much effort is busywork, too much
  inspiration a guessing game (Nicholson 2016, p. 13, after Selinker &
  Snyder).
- [P] Give long puzzles checkpoints of partial progress, so the solver knows
  they are on the right track (Nicholson 2016, p. 12).
- [P] The solver should be confident of the answer before testing it; answers
  ambiguous enough to need trying combinations give no payoff (Nicholson 2016,
  p. 12). Elumir names the same rule "self-validating answers": the lock
  should confirm, not test guesses
  ([[sources/elumir-2018-2019-escape-room-puzzle-design|Elumir 2018]], r. 4).
- [P] Obstacles should yield to logic, never to reading the designer's mind
  ([[sources/spector-2000-deus-ex-postmortem|Spector 2000]], design
  philosophy).
- [P] Build each level around one idea, and turn it at least once so the player
  sees it anew ([[sources/nutt-2012-hayashida-mario-level-design|Nutt 2012]]).
  See [[concepts/mechanic-recontextualization]].
- [P] Prefer puzzles that express one core idea of a system cleanly over
  combinations of many elements
  ([[sources/nutt-2011-blow-designing-the-witness|ten Bosch 2011, via Nutt
  2011]]).
- [P] Design for what the player is thinking at each moment, including before
  they understand the puzzle (Blow, in
  [[sources/nutt-2011-blow-designing-the-witness|Nutt 2011]]).
- [P] Puzzles can change how the solver perceives something; handling the
  puzzle makes it stick ([[sources/kim-2008-art-of-puzzles|Kim 2008]]).
- [P] Vary the kind of thinking from step to step: collecting, combining,
  using, interacting
  ([[sources/baumer-2015-monkey-island-2-puzzle-dependencies|Bäumer 2015]]).
- [P] Tedium is not difficulty: lengthening a puzzle with more counting,
  hunting or process adds tedium, not challenge (Elumir 2019, "complete").

**Two fairness canons**

Two practitioner rule sets, thirty years apart, from adventure games and from
escape rooms, agree on most points. Each rule is [P].

- *Gilbert (1989)*, from making Monkey Island
  ([[sources/gilbert-1989-why-adventure-games-suck|Gilbert 1989]], by rule
  heading): players quit over arbitrary puzzles, not hard ones; make the end
  goal clear and the first sub-goal obvious; live and learn (a careful player
  need never die or reload to finish); problem before solution; never strand
  the player without an item needed later; make puzzles advance the story;
  reward progress often; solutions make sense in hindsight, and an unlocking
  act relates to what it opens; reward what the player is trying to do; give
  options rather than caging the player in strict sequences. Gilbert later
  disowned parts of it without saying which.
- *Elumir (2018)* ([[sources/elumir-2018-2019-escape-room-puzzle-design|Elumir
  2018]], r. 1–12): be on the player's side (no random punishment, everything
  needed present); clue everything; one answer; self-validating answers;
  visible links between each clue and its puzzle; ahas that follow from common
  sense or are clued; under five minutes for someone who knows the answer;
  unambiguous instructions for long tasks; nothing crucial destroyable;
  feedback on right and wrong actions; keep the patterns you set; your puzzles
  are harder than you think, so test with varied players.
- Where they meet: sense in hindsight (Gilbert) and sensible ahas (Elumir
  r. 6); never strand the player (Gilbert) and no destroyable states (Elumir
  r. 9); reward intent (Gilbert) and be on the player's side (Elumir r. 1).

**False leads**
- [P] Obfuscation inside a puzzle the solver knows matters is fair; a whole
  dead-end puzzle (a red herring) wastes effort and disheartens
  (Nicholson 2016, pp. 13–14).
- [E] Designers split about half and half on red herrings; players treat every
  object as meaningful regardless
  ([[sources/nicholson-2015-peeking-behind-the-locked-door|Nicholson 2015]],
  p. 24).

**Hard to make**
- [E] Proprietors rated balancing puzzle difficulty (47%) and puzzle creation
  (46%) the hardest parts of building a room (Nicholson 2015, p. 24).

> [!contradiction] Puzzles or problems?
> Kim defines the puzzle by its right answer
> ([[sources/kim-2008-art-of-puzzles|Kim 2008]]); Spector's Deus Ex rule
> wants "problems, not puzzles", obstacles with several routes and logic the
> player can reason from
> ([[sources/spector-2000-deus-ex-postmortem|Spector 2000]]). Kim's "may
> be more than one right answer" narrows the gap: both reject guessing; they
> differ on whether the space of answers is authored or arises from systems.
> See [[concepts/multiple-solutions-and-systemic-design]].

> [!contradiction] Red herrings
> Half of escape-room designers use them as challenge
> ([[sources/nicholson-2015-peeking-behind-the-locked-door|Nicholson 2015]],
> p. 24); Nicholson's later essay says few players appreciate them and limits
> false leads to inside a puzzle that matters
> ([[sources/nicholson-2016-ask-why|Nicholson 2016]], pp. 13–14). Elumir
> counts "no red herrings" among the community basics (2018), and teacher-built
> rooms that copied them were judged negatively
> ([[sources/veldkamp-2020-escape-education|Veldkamp et al. 2020]], thesis
> p. 57). See also [[concepts/escape-room-design]].

> [!contradiction] Is death a failure?
> Gilbert's "live and learn" treats needing to die or reload as a design
> fault ([[sources/gilbert-1989-why-adventure-games-suck|Gilbert 1989]],
> § "Live and learn"). Time-loop and roguelike games make failure and
> repetition the method ([[concepts/time-loops]]). Our reconciliation [S]: the
> loop must make each failure informative, so the player learns by it, which
> is what Gilbert's rule protects.

> [!question] Solved, but did it feel like seeing?
> Danek et al. found only ~41% of solutions came with an Aha!
> ([[sources/danek-2014-phenomenology-of-insight|Danek et al. 2014]],
> Results). Is a puzzle that is solved without insight a lesser puzzle, or a
> different, valid one? See [[concepts/aha-and-insight]].

## Related

[[concepts/aha-and-insight]] · [[concepts/multiple-solutions-and-systemic-design]] ·
[[concepts/puzzle-dependency-charts]] · [[concepts/hint-systems]] ·
[[concepts/affordances-and-signposting]] · [[concepts/escape-room-design]] ·
[[concepts/challenge-and-difficulty]] · [[concepts/competence-and-mastery]] ·
[[concepts/mechanic-recontextualization]] · [[frameworks/level-design-book]]

## Use

### Author side

- State the rules and the goal of every puzzle so the player can see both
  before they start.
- Build each puzzle around one idea; give it a safe first showing, a harder
  use, a turn that reframes it, and a moment of mastery.
- Make the answer something the player can check in their head before the
  world confirms it.
- Put checkpoints inside long puzzles so progress is felt along the way.
- Keep false leads inside a puzzle that matters; never build a puzzle that
  leads nowhere.
- Let the solution change how the player sees a thing, not only open a door.
- Change the kind of thinking from one puzzle to the next.
- Let the player meet each obstacle before its answer, and tie each opening to
  the act that opened it.
- Make clear which clue belongs to which puzzle, by place, look or story.
- Keep searching, carrying out and entering short and safe; put the
  difficulty in the seeing. Never let an action destroy what a puzzle needs.
- Picture what the player knows and believes at each step, and design the next
  step against that.

### Instrument side

- Attempts per solve, and how alike consecutive attempts are (near-identical
  retries signal guessing).
- Post-solve certainty: did the player know they had it before the game said so?
- Per puzzle: time to solve, quits, and the share of solves reported as
  insights.
- Idea tagging: which mechanic or idea each puzzle uses; flag puzzles that add
  no new idea and only stack old ones.
- Interactions with non-functional objects, as a count of false trails.
- Time per stage of the player loop (Elumir 2019): stalls at matching clue to
  puzzle and at carrying out a process are faults; stalls at the insight may be
  intended.
