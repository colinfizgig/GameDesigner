---
title: Systems and rules
type: handbook
status: draft
compiled_from: ["[[concepts/feedback-loops]]", "[[concepts/emergent-dynamics]]", "[[concepts/defining-games]]", "[[concepts/games-as-artifacts]]", "[[concepts/designer-and-player-perspectives]]", "[[concepts/challenge-and-difficulty]]", "[[concepts/world-consistency-and-secondary-belief]]", "[[concepts/multiple-solutions-and-systemic-design]]", "[[concepts/ludonarrative-fit]]", "[[concepts/design-by-subtraction]]", "[[concepts/variety-and-cohesion]]", "[[frameworks/gavel-metrics]]", "[[frameworks/game-design-patterns-bjork]]", "[[frameworks/mechanics-as-verbs]]", "[[frameworks/caillois-play-forms]]", "[[studio/studio-mode-architecture]]", "[[sources/juul-2005-half-real]]", "[[sources/hogenbirk-2018-clarifying-incoherence]]", "[[sources/tolkien-1947-on-fairy-stories]]", "[[sources/chiu-2022-real-life-escape-room]]", "[[sources/veldkamp-2020-escape-education]]", "[[concepts/novum-and-cognitive-estrangement]]"]
created: 2026-10-08
updated: 2026-10-28
---

# Systems and rules

This page helps the Author build card, board and other mechanical games
whose rules produce the play the piece is for. It covers loops, endings,
clocks, skill, dominant strategies, emergence, cutting, and the line
between the world's laws and the game's conventions. It applies to the
stats and relationship values of choice-based fiction too.

## Practices

1. **Decide what the thing is.** Say whether the piece is a game, a
   playable story or a toy. If it is a game, keep outcomes variable, let the
   players' effort move them, and give players reasons to care which outcome
   they reach. (theory, composite definitions after Juul:
   [[concepts/defining-games]])

2. **State the core loop in two sentences.** Say what players do again and
   again and what that doing changes. If it will not fit, the design is not
   settled. Derive it from the experience the game is for, then choose the
   fewest mechanics that produce it. (a studio practice, not from the
   literature: [[studio/studio-mode-architecture]]; experience-first ordering
   is MDA's, a practitioner framework: [[concepts/designer-and-player-perspectives]])

3. **Write every mechanic as a verb sentence.** For each card, action and
   opponent rule: who can do it, by what means, at what cost, changing what,
   under what condition, before any flavour text. A badge or tally gives the
   player nothing new to do; a verb does. Reach for unusual verbs when common
   ones cannot reach the situation you want, or bring back a verb players
   already know in a new context, so the same act shows something new while
   the rules stay put. (theory, Dubbelman after Sicart and Järvinen:
   [[frameworks/mechanics-as-verbs]]; recontextualising is theory plus
   practice: [[concepts/variety-and-cohesion]])

4. **Weigh a rule by what it does in play, and cut by overlap.** A game's
   content is the behaviour its rules produce. Make every rule touch at
   least one other rule and get used in ordinary play; cut or rework any
   component that play never reaches. When two cards, rooms or encounters
   are met or solved the same way, they are one unit: keep the stronger, or
   merge two weak ones into one better one before dropping either. Weigh
   each cut against the experience the piece is for, and note why you made
   it so it can be undone. Read every draft by dealing the hands and taking
   the chairs. (theory, borne out by automated design research, where unused
   rules were a common flaw; cutting by overlap is designer testimony from
   Team Ico: [[concepts/games-as-artifacts]], [[concepts/emergent-dynamics]],
   [[concepts/design-by-subtraction]])

5. **Draw the loops before tuning.** For every quantity that accumulates
   (cards, resources, position, points, a stat, a relationship), ask what
   having more of it buys. If more gets you more, the loop reinforces; if it
   costs you or helps your rivals, it balances. In fiction, a stat that
   unlocks options which raise it further can close off later choices;
   decide whether that compounding is the story. Choose quantities whose gain
   and loss is the theme, and check that the line of play the numbers reward
   is one the story honours; where they part, make the parting the subject.
   (a practitioner framework, MDA's dynamic models, with practice and theory
   on fit: [[concepts/feedback-loops]], [[concepts/ludonarrative-fit]])

6. **Time when each loop bites.** A runaway leader drains tension and
   agency from everyone else, but a game that never pulls apart stalls. One
   workable shape keeps the middle balanced and lets a reinforcing loop or a
   clock (a depleting supply, rising stakes, a fixed number of rounds) take
   over late, so the leader becomes certain near the end. Give trailing
   players visible routes back, and keep corrective rules simple enough that
   everyone can read their standing at a glance. (practice; the timing is
   our reading, untested: [[concepts/feedback-loops]])

7. **Make the game resolve, on a dramatic clock.** It should end, end
   within a sensible length, and reach a result. Use dice odds, deck
   composition and draw chances to predict length and swing before playing,
   then check the prediction at the table. Where a deadline ends a round,
   a room or the game, tune it for drama rather than to a strict count:
   most players barely make it, a few have time in hand, and few fail. A
   clock that nobody beats turns play into guessing, so test until the near
   miss is the common case. (evidence from automated design of abstract
   games, where failure to finish or a wrong length was the commonest flaw;
   deadline tuning is Gilbert's practitioner advice, backed by small studies
   of escape rooms no team finished: [[concepts/feedback-loops]],
   [[frameworks/gavel-metrics]], [[concepts/challenge-and-difficulty]])

8. **Let skill matter as much as the piece wants.** In a contest, engaged
   play should beat careless play clearly, a player who does nothing should
   almost never win, and early luck should not settle the result. A
   mood-driven or narrative game may want skill to matter less; say so.
   (evidence from AI play of existing games, plus theory:
   [[frameworks/gavel-metrics]], [[concepts/challenge-and-difficulty]])

9. **Leave no dominant strategy, and make the best line a good one.** Each
   turn should offer more than one real option, every option should be the
   right one somewhere, and the player should have enough foresight to
   reason about consequences that matter. Cyclic relations, where each
   choice beats one and loses to another, create tension by having no
   winner. Too many options stall play. Players settle on whatever works
   best, so check that the most effective way through is also an
   interesting one, and give each route a real cost. When you reach for a
   named pattern, say what you want from it and how it combines with the
   rest; a pattern's effect lives in combination. (common practice among
   designers, with Juul's theory of how players settle; the pattern
   collection itself is known only secondhand:
   [[concepts/challenge-and-difficulty]],
   [[concepts/multiple-solutions-and-systemic-design]],
   [[frameworks/game-design-patterns-bjork]])

10. **Play it from three chairs.** For each mechanic, list the strategies
    it invites, then play as the one who wants to win, the one who wants to
    see everything, and the one who wants to break it. Keep the strategies
    that serve the target experience, price or tune away the rest, and turn
    a few exploits into named tricks. To make a situation likely without
    scripting it, stack several pressures toward it. (practitioner lore with
    MDA's examples: [[concepts/emergent-dynamics]])

11. **Read from both ends.** Walk the design from the rules up, then as a
    first-time player who knows only what the table shows. When a tester
    reports a problem, believe the problem and design the fix yourself.
    (theory plus playtesting practice:
    [[concepts/designer-and-player-perspectives]])

12. **Sort every element into world or convention.** Keep a short ledger of
    the world's laws: what moves, what can be carried, what light, time and
    death do. Anything the player is invited to read as world obeys those
    laws everywhere, with no exceptions, so a player who learned one
    behaviour can reason forward from it. Players file what the fiction
    cannot explain (a respawn, a reshuffle, a save, a turn order) under the
    rules and accept it, so conventions need only agree with themselves.
    Decide for each element which side it sits on, and present it that way.
    When a mechanic needs special handling, give the exception a cause in
    the world or change the rule for everything of its kind. Build
    obstacles from rules that hold everywhere rather than one-off cases only
    this obstacle obeys. The more the world's law is the puzzle (a systemic
    game, a mystery, an eerie place), the less incoherence players will
    forgive, so put helps and comforts into conventions and keep the law
    whole. Strange laws are fine if they hold; prefer fewer marvels that
    hold over many that wobble, and rest them on an exactly observed
    ordinary. In a speculative world, name its one new law in a sentence and
    trace its consequences through work, home, institutions and everyday
    objects, so a player who grasps it can predict what the world will
    hold. (theory, Tolkien's secondary belief, Juul's incoherent worlds,
    Hogenbirk's reading of players as charitable interpreters and Suvin's
    novum, with immersive-sim and Team Ico testimony; the
    world-or-convention reconciliation and the novum as a learnable rule
    are our reading and untested with players:
    [[concepts/world-consistency-and-secondary-belief]],
    [[concepts/novum-and-cognitive-estrangement]],
    [[concepts/multiple-solutions-and-systemic-design]],
    [[concepts/designer-and-player-perspectives]])

13. **Put the difficulty in the seeing, never in the doing.** Teach each
    recurring decision safely, then ask for it, then vary it; do not punish
    the same failure over and over. Make hard things hard to see, not long
    to do: more counting, hunting, waiting or darkness adds tedium, not
    challenge, so cut padding before raising difficulty. Tune challenge to
    the intended players and the moment, not to a global setting, and grade
    the hardest content with care, since overreach can cost players their
    sense of competence and their pleasure together. (common practice; the
    pooled evidence gives no support to harder or easier as a rule, and one
    small escape-room study found the hardest room the least enjoyed:
    [[concepts/challenge-and-difficulty]])

14. **Place each system between toy and contest.** Some systems are to be
    played with, some to be won. Shape what each invites accordingly, and
    leave room for house rules and goals players set themselves. (theory,
    Caillois known only secondhand: [[frameworks/caillois-play-forms]])

## Tensions to hold

- **Runaway as flaw or as ending.** Damping keeps everyone in it; sharpening
  ends the game. The target length and whether the brief wants late
  comebacks decide when the loop bites.
- **Correction or legibility.** Catch-up rules keep games close but can
  hide standing. A game for casual tables leans legible; a game for
  practised players can carry more bookkeeping.
- **Fidelity or play.** Departing from the modelled reality can fix a loop,
  but players optimise any simplification. If the real practice is the
  point, stay closer to it.
- **Consistency or ease.** Holding every rule as world can cost comfort and
  clarity; Team Ico's own lead felt they had removed too much. Moving helps
  into conventions usually resolves it, but where the world is meant to be
  read whole, each convention is a seam.
- **Leanness or variety.** Cutting sharpens a game, and difference is what
  players remember. Cut duplicates, not differences, and stop before the
  player no longer knows what to do.
- **Exploit as harm or pleasure.** An exploit is a flaw when it betrays the
  target experience and a feature when it serves it; decide per exploit.
- **Designed or emergent.** Dynamics can be anticipated in kind and steered
  in frequency, but only play shows them in full. Plan for both, and keep a
  fallback when an emergent event matters.

## Questions to ask the director

- Is this a game, a playable story or a toy? Competitive, cooperative or
  solo, for how many, and how long?
- What is the one experience the game is for, against which every cut is
  judged?
- How much should skill decide, against luck? Are late comebacks wanted?
- Is there a clock, and how often should players fail it?
- Which parts should players read as world and which as plain convention?
  Is the world's law itself the puzzle, and if the world is speculative,
  what is its one new law?
- What should scarcity mean thematically, and how faithful must the model
  of its subject be?
- What are the component limits (cards only, print size, no app)?
- Who can playtest at the table, and how soon?
- Are house rules and discovered tricks welcome, or should the rules close
  loopholes?
