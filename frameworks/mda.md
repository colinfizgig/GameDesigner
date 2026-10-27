---
title: MDA (Mechanics, Dynamics, Aesthetics)
type: framework
status: draft
domains: [mechanics, systems, aesthetics, process, evaluation, llm-authorship]
feeds: [handbook, instruments]
evidence: mixed
tags: [mda, mechanics, dynamics, aesthetics, eight-kinds-of-fun, designer-player-perspective, tuning, feedback-loops, game-ai, experience-driven-design]
sources: ["[[sources/mda-framework]]", "[[sources/deterding-2011-defining-gamification]]", "[[sources/knaving-bjork-designing-for-fun]]", "[[sources/abeele-2020-player-experience-inventory]]", "[[sources/li-2026-meeplelm]]", "[[sources/li-2026-autobg]]", "[[sources/caroux-pujol-2023-meta-analysis-design-choices]]", "[[sources/hamari-tuunanen-2014-player-types]]", "[[sources/dubbelman-2016-narrative-game-mechanics]]", "[[sources/church-1999-formal-abstract-design-tools]]"]
created: 2026-10-08
updated: 2026-10-08
---

# MDA (Mechanics, Dynamics, Aesthetics)

MDA is Hunicke, LeBlanc and Zubek's three-lens model of a game, taught at the
GDC Game Design and Tuning Workshop from 2001 to 2004 and written up as a
five-page position paper in 2004
([[sources/mda-framework|Hunicke et al. 2004]], p. 1). It is the most cited
design framework in this vault and the one the studio's design brief already
names ([[studio/studio-mode-architecture]], C2 item 4). Its core move is to
make the player's experience the starting point of design, and to treat
everything else as the means of producing that experience.

## The parts

### Three lenses

| Lens | What it names | MDA's gloss (our words) |
|---|---|---|
| **Mechanics** | the rules and components | data representations and algorithms (p. 2); also the actions, behaviours and controls the player is given (p. 3) |
| **Dynamics** | how the mechanics behave in play | the run-time behaviour of mechanics acting on player input and on each other's outputs, over time (p. 2) |
| **Aesthetics** | what the player feels | the desirable emotional responses evoked in the player by the system (p. 2) |

- [T] The three are separate but causally linked views of one artifact
  ([[sources/mda-framework|Hunicke et al. 2004]], p. 2, after LeBlanc 2004b).
- [T] The designer reaches experience through rules (M → D → A). The player
  meets the game the other way: tone first, then observable behaviour, and
  only eventually the operable rules (A → D → M) (p. 2). See
  [[concepts/designer-and-player-perspectives]].
- [T] Holding both directions at once shows how a small change in one layer
  cascades into the others, and favours experience-driven over feature-driven
  design (p. 2). See [[concepts/design-process-and-approaches]].

### The stance underneath

- [T] What sets games apart from books, films and plays is that their
  consumption is relatively unpredictable: the sequence of events and the
  outcome are unknown when the product ships (p. 2).
- [T] Games are more like artifacts than media: "the content of a game is its
  behavior" ([[sources/mda-framework|Hunicke et al. 2004]], p. 2), not the media
  it streams at the player. See [[concepts/games-as-artifacts]].
- [T] So no component can be judged *in vacuo*, apart from its effect on
  system behaviour and on the player (p. 4). This is argued for AI components
  in particular: there are no "AI mechanics" as such, only AI logic
  interacting with gameplay logic (p. 5). See
  [[concepts/ai-as-gameplay-component]].

### The aesthetic vocabulary

- [P] MDA asks designers to stop saying "fun" and "gameplay" and to use a more
  directed vocabulary, offered as an open list: Sensation, Fantasy, Narrative,
  Challenge, Fellowship, Discovery, Expression, Submission (p. 2). The full
  treatment is on [[concepts/aesthetics-of-play]]; the case against "fun" is on
  [[concepts/fun]].
- [P] Every game pursues several of these in different proportions (Charades
  leans on Fellowship over Challenge; Quake makes Challenge central), which
  explains why games appeal to different players, or to one player at
  different times (pp. 2–3).

### Three kinds of model

- [P] **Aesthetic models** work as a compass: naming the target says which
  dynamics are required. Competitive play needs adversaries who all want to
  win and clear feedback on who is winning; a player who cannot see a win
  condition, or believes they cannot win, loses interest (p. 3).
- [P] **Dynamic models** predict play. Time pressure and opponent play make
  Challenge; shared team information and goals hard to reach alone make
  Fellowship; systems for earning, building and customising make Expression;
  rising tension, release and denouement make dramatic tension (p. 3).
  Probability models (two six-sided dice) predict Monopoly's length, and
  feedback-system models (the thermostat; Monopoly's rich-get-richer loop)
  show how a state propagates (p. 3). See [[concepts/feedback-loops]].
- [P] **Mechanics** are the tuning surface. Card-game mechanics (shuffling,
  trick-taking, betting) give rise to bluffing; shooter mechanics to camping
  and sniping (p. 4). See [[concepts/emergent-dynamics]].

### Tuning

- [P] Tuning is iterative refinement of values (penalties, rates, thresholds)
  through playtesting until the game is balanced; the aesthetic vocabulary
  lets designers state goals, discuss flaws and measure progress, and dynamic
  models locate where a problem comes from (p. 4). See
  [[concepts/iterative-design]].
- [P] A fix can damage the experience it was meant to serve: taxes that need
  complex calculation stop players tracking their standing, and with it their
  investment (p. 4). See [[concepts/feedback-and-legibility]].
- [P] Fidelity to the real thing is negotiable when it costs the target
  aesthetic, because reality is not always fun (p. 3).

### The worked example

- [P] One hide-and-seek "babysitter" design is retargeted three times. For
  young children, exploration and discovery outrank challenge and the
  dynamics serve the baby's emotional reactions; for an older audience, more
  challenge, narrative "levels" and time pressure; for a stealth game,
  fantasy, intrigue and challenge shading into submission, with
  opponents that signal threat while still promoting the player's success
  (pp. 4–5). Each change of aesthetic target cascaded into new dynamics,
  mechanics and AI systems (p. 5).

## What it is for

- **Design ordering.** Name the experience, derive the dynamics that would
  produce it, then scope the fewest mechanics that yield those dynamics
  ([[sources/mda-framework|Hunicke et al. 2004]], p. 5).
- **Diagnosis.** When play goes wrong, ask at which layer: is the target
  wrong, does the system not behave as modelled, or is a value mistuned?
- **Shared vocabulary** across designers, critics and researchers, which is
  the same call Church made five years earlier for "formal abstract design
  tools" ([[sources/church-1999-formal-abstract-design-tools|Church 1999]],
  "How Do We Talk About Games?"; MDA cites Church). See
  [[frameworks/formal-abstract-design-tools]].
- **Machine reasoning about games** (new, see below).

## Evidence status

MDA itself is argued by example, with no data. It is a practitioner and
theory framework, and every claim on the source page is [T] or [P]. Later work
gives it some indirect empirical footing, of three kinds.

- [E] **The layered causal chain.** The Player Experience Inventory separates
  functional consequences of design (ease of control, challenge, progress
  feedback, clarity of goals and rules, audiovisual appeal) from psychosocial
  ones (meaning, immersion, mastery, curiosity, autonomy). Across five studies
  the effect of the functional layer on enjoyment was roughly halved once the
  psychosocial layer was included, which the authors read as support for
  MDA-style models in which design reaches experience through intermediate
  effects ([[sources/abeele-2020-player-experience-inventory|Abeele et al. 2020]],
  p. 10). The reading is interpretive: PXI's two levels are not MDA's
  dynamics, and the data are recall self-report.
- [E] **MDA as a reasoning scaffold for language models.** Training traces
  that reason from rules through dynamics to felt experience helped a small
  model predict how player communities rated board games
  ([[sources/li-2026-meeplelm|Li et al. 2026a]], p. 1), and an MDA-structured
  critic diagnosed rulebook flaws better than a frontier general model
  (6.07 vs 3.92 of 10) ([[sources/li-2026-autobg|Li et al. 2026b]], p. 2).
- [M] **Components in isolation.** The enjoyment meta-analysis found that 12 of
  13 single design factors had no pooled effect, with effects varying in size
  and direction between studies
  ([[sources/caroux-pujol-2023-meta-analysis-design-choices|Caroux & Pujol 2023]],
  pp. 16–17). That is consistent with MDA's claim that a component's worth
  depends on the system and player around it [S: our reading; the paper does
  not cite MDA or test interactions].

## Critiques and tensions

> [!contradiction] A whole-system framework filed as a liftable part
> MDA insists no component can be judged apart from the system (Hunicke et al.
> 2004, p. 4). Deterding et al.'s five-level model of game design elements
> files MDA itself as a "game model" element, a building block that can be
> lifted into non-game design
> ([[sources/deterding-2011-defining-gamification|Deterding et al. 2011]],
> p. 12). The two positions sit badly together: the element view treats as
> portable what MDA says only works in context.

> [!contradiction] Experience-first vs element-first
> MDA orders design from the experience down (pp. 2, 5). Gamification as
> practised, and as Deterding et al. define it, is a strategy of *using
> elements* (points, badges, leaderboards) (Deterding et al. 2011, pp. 10–11).
> Knaving & Björk's critique of reward layers bolted onto an activity is in
> effect an MDA critique: mechanics chosen with no aesthetic target
> ([[sources/knaving-bjork-designing-for-fun|Knaving & Björk 2013]], p. 134).
> See [[concepts/gamification]].

> [!contradiction] Reasoning from rules vs MDA's own premise
> MDA's premise is that dynamics are only known at run time (p. 2) and that
> tuning needs playtesting (p. 4). The LLM systems that use MDA as a scaffold
> reason from rulebook text without play: AutoBG's own limits section says
> nothing was played ([[sources/li-2026-autobg|Li et al. 2026b]], p. 9), and
> MeepleLM is a reader of rules, not a player
> ([[sources/li-2026-meeplelm|Li et al. 2026a]], methods). The studio's G1
> found a game whose text looked complete and stranded 95% of random runs
> ([[studio/d0-baseline-findings]] §2). MDA-shaped reasoning about text is a
> prediction of dynamics, not an observation of them.

- **Two definitions of mechanics.** Data and algorithms (p. 2) against
  actions and controls afforded to the player (p. 3). Deterding et al. cut the
  layers differently again, putting badges and levels at an interface level
  below mechanics (Deterding et al. 2011, p. 12), and Dubbelman's verb-based
  account treats mechanics as methods agents invoke on the game state
  ([[sources/dubbelman-2016-narrative-game-mechanics|Dubbelman 2016]], p. 42;
  see [[frameworks/mechanics-as-verbs]]). Say which sense is meant.
- **The aesthetics list is unvalidated and visibly incomplete.** It is glossed
  in a few words per term, has no method for assigning terms, and MDA's own
  Quake example uses "Competition", which is not one of the eight (p. 2).
  The typology literature, conversely, has no dimension for aesthetic or
  sensory enjoyment at all
  ([[sources/hamari-tuunanen-2014-player-types|Hamari & Tuunanen 2014]],
  p. 47), which is one thing MDA's Sensation does cover.
- **Thin on narrative.** Narrative appears as one aesthetic ("game as drama")
  and as plot delivered in levels in the babysitter example (p. 4). There is
  no account of how story is produced by dynamics beyond the tension curve
  (p. 3) [T]. The narrative cluster's pages
  ([[concepts/narrative-game-mechanics]], [[concepts/ludonarrative-fit]])
  carry that load.
- **No negative aesthetics.** All eight are framed as pleasures. Dread,
  unease and grief, which Colin's weird work aims at, have no term of their
  own [S]. The list is offered as open-ended (p. 2), which licenses adding
  them.
- **Dated audience framing.** The worked example assigns audiences by age and
  gender stereotype (pp. 4–5). Treat it as period framing, not guidance.
- **Realism as licence or hazard.** MDA licenses departing from reality for
  the target experience (p. 3). Knaving & Björk treat a simplified model of a
  real activity as a hazard, because users optimise the simplification
  (Knaving & Björk 2013, p. 132). See
  [[concepts/proxy-scoring-and-gaming-the-system]].

## How MDA reads in ink

This translation is ours [S], built on the source's "What this gives the Game
Author" section.

| MDA layer | In a choice-based ink game | In a card or board game |
|---|---|---|
| Mechanics | variables, LISTs, visit counts, choice conditions, gates, the knot graph | components, card text, turn order, scoring rules |
| Dynamics | trajectories of state across runs: which endings collapse early, which variables snowball, which choices never matter | runaway leaders, comeback rates, game length, emergent strategies |
| Aesthetics | the declared targets, felt by a reader moving through text | the declared targets, felt at the table |

The player's direction (A → D → M) is the one that bites for IF. A reader
meets tone and consequences long before inferring the state model, so state
that never surfaces as a perceivable consequence exists only for the author
([[sources/mda-framework|Hunicke et al. 2004]], p. 2; see
[[concepts/feedback-and-legibility]], [[concepts/state-tracking]]).

> [!studio] Where MDA already sits in the studio
> - **Design brief, item 4.** The designer declares one to three of MDA's
>   eight aesthetics as target aesthetics, declared as promises for the
>   ledger to audit ([[studio/studio-mode-architecture]], C2). The source page's
>   suggestion of two to four is looser; the studio's cap of three is the
>   operative one.
> - **Promise ledger.** Extended to aesthetics: a game promising Discovery
>   whose second act offers no discovery beat is asked where it lands or
>   whether to strike it (Part D5).
> - **Whole-game judge (E4).** Whether each declared aesthetic was delivered
>   is a criterion on the instrument side. Its wording must stay out of the
>   handbook (CLAUDE.md §2).
> - **The house.** Approval must be *earnable* for the declared aesthetics;
>   an all-mirth panel floored every tragedy in the workshop
>   ([[studio/lessons-from-the-witness-loop]] §2).
> - **G1.** The bare baseline chose a hub structure for every pitch
>   ([[studio/d0-baseline-findings]] §2). MDA's order (target first, then
>   dynamics, then structure) is one grounded remedy: a structure should be
>   argued from the aesthetic it serves.

## Concepts

[[concepts/aesthetics-of-play]] · [[concepts/fun]] ·
[[concepts/designer-and-player-perspectives]] ·
[[concepts/games-as-artifacts]] · [[concepts/emergent-dynamics]] ·
[[concepts/feedback-loops]] · [[concepts/feedback-and-legibility]] ·
[[concepts/challenge-and-difficulty]] · [[concepts/social-play]] ·
[[concepts/pacing-and-intensity]] · [[concepts/iterative-design]] ·
[[concepts/design-process-and-approaches]] ·
[[concepts/ai-as-gameplay-component]] · [[concepts/player-types-and-personas]] ·
[[concepts/game-design-elements]]

Related frameworks: [[frameworks/formal-abstract-design-tools]] ·
[[frameworks/mechanics-as-verbs]] · [[frameworks/pens-and-sdt-in-games]] ·
[[frameworks/gameflow]] · [[frameworks/plex-playful-experiences]]

People: [[lit/hunicke-leblanc-zubek]]

## Use

### Author side

- Before naming any feature, write down the few experiences the piece is for,
  ranked. Then work out what would have to happen in play to produce each
  one, and only then choose the smallest set of rules and state that makes
  those things happen.
- Read every draft twice: once from the rules up, and once as a newcomer who
  sees only tone and consequences. Anything the second reading cannot detect
  is not yet doing work for the player.
- When something feels wrong, locate the layer. Change the target, the
  system's behaviour, or a single value, and say which you changed.
- After any change, check the other layers and the other targets, not just
  the one you meant to move.
- Depart from realism wherever realism costs the intended experience, and
  say that you did.
- When the tone or the audience changes, re-derive the behaviour of
  companions and antagonists from the new target instead of rewriting their
  lines.

### Instrument side

- Record the declared aesthetic targets before any play and compare them with
  what players or house personas report afterwards, on the same terms; the
  gap is the measure.
- Trace dynamics from logs and walks (ending collapse after early choices,
  variable snowballing, leader-to-last gaps, game length) and compare them
  with what the brief predicted.
- After a single-change revision, re-measure several aesthetic targets, since
  the framework predicts cross-layer effects.
- Treat any MDA-shaped judgement made from text alone as a forecast of
  dynamics, to be checked against walker and house behaviour.
- Expect self-report against the eight terms to be coarse and noisy: the
  terms overlap, and none has a validated scale.
