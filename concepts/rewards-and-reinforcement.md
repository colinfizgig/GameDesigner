---
title: Rewards and reinforcement
type: concept
status: draft
domains: [motivation, mechanics, gamification, narrative]
feeds: [handbook, instruments]
evidence: mixed
tags: [rewards, reinforcement, extrinsic-motivation, overjustification, points-badges-leaderboards, achievements, story-as-reward, feedback, unlocks, withholding, reward-prediction-error, dopamine, curiosity-as-reward]
sources: ["[[sources/caroux-pujol-2023-meta-analysis-design-choices]]", "[[sources/knaving-bjork-designing-for-fun]]", "[[sources/deterding-2011-defining-gamification]]", "[[sources/mda-framework]]", "[[sources/lu-2026-narrative-and-sdt]]", "[[sources/dubbelman-2016-narrative-game-mechanics]]", "[[sources/stang-2019-this-action-will-have-consequences]]", "[[sources/choice-of-games-design-articles]]", "[[sources/ryan-rigby-przybylski-2006-motivational-pull]]", "[[sources/haahr-2023-lovecraftian-horror-story-driven-games]]", "[[sources/krzywinska-2002-hands-on-horror]]", "[[sources/level-design-book]]", "[[sources/desurvire-2004-hep-heuristics]]", "[[sources/fendt-2012-illusion-of-agency]]", "[[sources/couture-2020-pyta-the-longing]]", "[[sources/schultz-1997-neural-substrate-prediction-reward]]", "[[sources/fiorillo-2003-reward-probability-uncertainty]]", "[[sources/lak-2017-dopamine-confidence-perceptual-decision]]", "[[sources/kang-2009-wick-in-the-candle-curiosity]]", "[[sources/gruber-2014-curiosity-hippocampus-dopamine]]", "[[sources/tik-2018-ultra-high-field-fmri-aha]]"]
created: 2026-10-08
updated: 2026-10-27
---

# Rewards and reinforcement

## Definition

A **reward** is anything the game gives the player for reaching a goal or
taking an action: points, items, unlocks, achievements, access to new places,
story, information, a character's regard. **Reinforcement** is the
behavioural question of whether giving it makes the rewarded behaviour more
likely. Caroux & Pujol's review defines the factor narrowly, as rewards given
when the player reaches a goal, varying in presence, type and variety, and
fit to the player
([[sources/caroux-pujol-2023-meta-analysis-design-choices|Caroux & Pujol 2023]],
p. 13).

Two questions run through every source here and are worth keeping apart:

1. **Does a reward inform or control?** A reward can tell the player how they
   are doing (feedback that supports competence), or become the reason they
   act (an external motive that can displace interest in the activity).
2. **What does the reward teach the player to value?** Players optimise what
   is rewarded, so the reward structure is a statement of what the game
   wants, whether the designer meant it or not.

## Origin

The reward literature in games has three roots in this vault: SDT's work on
extrinsic rewards and intrinsic motivation (cited here secondhand through
Knaving & Björk), the gamification debate over points, badges and
leaderboards (Deterding et al.; Knaving & Björk), and narrative-design
arguments about story as a reward (Hon, via Lu & Moller; Dubbelman; Stang).

## Claims

### What the meta-analysis does and does not say about rewards

- [E] Three reviewed articles manipulated rewards: Johnson et al. (2018),
  Phillips et al. (2018) and Volkmar et al. (2019), covering reward presence
  or absence, type and variety, and adaptation to personality or player type
  ([[sources/caroux-pujol-2023-meta-analysis-design-choices|Caroux & Pujol 2023]],
  p. 13).
- **Rewards were not meta-analysed** (pp. 21–22). The paper gives no effect
  size for them, and its authors say that a factor's absence from the pooled
  analyses does not mean it has no effect (p. 22). The paper cannot be cited
  for or against the claim that rewards raise enjoyment. Its outcome was
  enjoyment only, so it says nothing about rewards and motivation either.
- It also excluded serious games and gamified applications by design (p. 7),
  which is where most of the reward literature lives.
- [E, title only] Leads from the review's reference list, not read here:
  Johnson et al. (2018), whose title reports that greater rewards led to more
  presence, enjoyment and effort; Phillips et al. (2018), on rewards and trait
  reward responsiveness in player motivation; Volkmar et al. (2019), on
  adapting achievements to player types to foster intrinsic motivation
  (reference list, pp. 30, 34, 38). Do not confuse Johnson, Klarkowski et al. (2018) on
  rewards with Johnson, Gardner & Perry (2018), the PENS and GEQ validation
  ([[sources/johnson-2018-pens-geq-validation]]); same first author, different
  papers.

### Reward as prediction error (the learning signal)

- [E] Midbrain dopamine neurons fire for reward that is better than predicted,
  not for reward as such: a predicted reward gives no burst, the burst moves to
  the earliest cue that predicts it, and an omitted reward gives a dip at the
  moment it was due
  ([[sources/schultz-1997-neural-substrate-prediction-reward|Schultz et al.
  1997]], p. 1594). Monkeys, simple conditioning.
- [T] Reinforcement learning is driven by that error; a cue that adds nothing to
  an existing prediction is not learned (Schultz et al. 1997, pp. 1593,
  1595–1596).
- [E] The response to a reward scales with how unlikely it was; a separate slow
  signal tracks uncertainty while waiting, peaking at even odds
  ([[sources/fiorillo-2003-reward-probability-uncertainty|Fiorillo et al.
  2003]], abstract).
- [E] [T] When the chooser's own confidence sets the expectation, a correct
  low-confidence choice yields the larger positive error at feedback
  ([[sources/lak-2017-dopamine-confidence-perceptual-decision|Lak et al.
  2017]], Eq. 4 and Results).
- [S] For design: a reward the player can fully predict carries no news and
  stops teaching. This fits the informational side of the inform/control
  question below: a reward informs only to the extent it was not already
  known. See [[concepts/prediction-and-surprise]].

### Information as reward

- [E] Curiosity about a trivia answer engages reward-anticipation regions
  (caudate), and people spend scarce tokens or waiting time to satisfy it
  ([[sources/kang-2009-wick-in-the-candle-curiosity|Kang et al. 2009]],
  pp. 966, 970).
- [E] Curiosity improves memory for the answers and, slightly, for unrelated
  material met while curious, via midbrain–hippocampus activity
  ([[sources/gruber-2014-curiosity-hippocampus-dopamine|Gruber et al. 2014]],
  Results). Anticipated information acts on memory as anticipated money does
  (Discussion; Kang et al. 2009, p. 971).
- [E] Moments of insight engage the reward circuit (nucleus accumbens, VTA)
  ([[sources/tik-2018-ultra-high-field-fmri-aha|Tik et al. 2018]], §3.2;
  one study). See [[concepts/aha-and-insight]].

### Rewards and intrinsic motivation

- [M, cited] Extrinsic rewards have been shown to undermine intrinsic
  motivation; Knaving & Björk draw on Deci, Koestner & Ryan's (1999)
  meta-analysis of reward experiments
  ([[sources/knaving-bjork-designing-for-fun|Knaving & Björk 2013]], pp. 131,
  133). Graded [M] for the cited finding; the vault has not read the
  meta-analysis itself.
- [T] A gamification layer may be engaged with for its own appeal, but
  relative to the underlying activity it acts as an extrinsic motivator. That
  may be harmless for short-term effort and harmful for lasting behaviour
  change, because users focused on the layer may never take an interest in the
  activity (p. 133).
- [T] The appeal of games rests on people's willingness to play without
  tangible rewards (p. 132).
- [T] Points and badges give immediate feedback and a way to rate an activity
  that is simpler than understanding the activity itself (p. 132).
- [S] A reward layer can overshadow the skill it was meant to build: the
  paper's anecdote of bus drivers penalised for braking who stopped by
  running into the curb (p. 132). Illustration, not data.
- [T] Mandatory actions that serve only the reward layer break focus and can
  interrupt flow (p. 133). See [[concepts/flow]].
- [E] Yee's achievement motive went with worse post-play mood, while need
  satisfaction predicted better outcomes
  ([[sources/ryan-rigby-przybylski-2006-motivational-pull|Ryan et al. 2006]],
  p. 361).

### Rewards as elements

- [T] Badges, leaderboards and levels sit at the most concrete level of game
  design elements, interface design patterns, below mechanics, because many
  interface elements can implement one mechanic
  ([[sources/deterding-2011-defining-gamification|Deterding et al. 2011]],
  p. 12). A badge is not a decision. See [[concepts/game-design-elements]].
- [T] Mass-market gamification uses almost only rule-and-goal (ludus)
  elements (p. 11). See [[concepts/gamification]],
  [[concepts/meta-games-and-achievements]].

### Rewards as dynamics

- [P] Expression comes from systems for purchasing, building or earning items
  and for personalising characters
  ([[sources/mda-framework|Hunicke et al. 2004]], p. 3).
- [P] Rewarding trailing players keeps them in reach of the leaders; tuning
  refines the thresholds for rewards and punishments (pp. 3–4). See
  [[concepts/feedback-loops]].
- [P] Make the first action obvious and reward it at once
  ([[sources/desurvire-2004-hep-heuristics|Desurvire et al. 2004]], p. 1511).
- [P] Shortcuts opened from the far side reward the player's return
  ([[sources/level-design-book|Level Design Book]], Gates).
- [P] The reward for care can be felt time. In *The Longing* reading the
  cave's books returns time to the player, and a decorated home makes the
  Shade happier, which makes its time run faster; Pyta frames both as felt
  time made mechanical, happy hours being the shortest ([[sources/couture-2020-pyta-the-longing|Couture 2020]], n.p.).

### Story and knowledge as rewards

- [S] Story delivered as a reward for completing a task acknowledges
  achievement and signals progress, and so may support competence (Hon's
  "story as reward" mode, mapped by
  [[sources/lu-2026-narrative-and-sdt|Lu & Moller 2026]], p. 505).
- [P] Building narrative around borrowed genre mechanics and carrying it in
  cutscenes and dialogue limits the stories a game can tell; fit comes from
  choosing mechanics for the narrative
  ([[sources/dubbelman-2016-narrative-game-mechanics|Dubbelman 2016]],
  pp. 39, 47).
- [T] Games rarely punish curiosity; they punish failure to progress, by
  withholding narrative from players who do not investigate
  ([[sources/krzywinska-2002-hands-on-horror|Krzywinska 2002]], p. 21).
- [T] [S] The probe-and-learn loop that rewards knowledge clashes with cosmic
  horror only if knowledge leads to success; making the pursuit of knowledge
  the cause of the worse ending keeps the genre intact
  ([[sources/haahr-2023-lovecraftian-horror-story-driven-games|Haahr 2023]],
  p. 284).
- [E] Answering a choice in the text preserves most felt agency; remembering
  it later was part of what branching had over acknowledgement alone
  ([[sources/fendt-2012-illusion-of-agency|Fendt et al. 2012]], pp. 9–10). The
  game noticing the player is a reward in its own right [S].

### Reward balance and the meaning of a choice

- [T] When the "good" and "bad" options of a moral choice pay out about the
  same, the choice becomes economic rather than ethical (*BioShock*)
  ([[sources/stang-2019-this-action-will-have-consequences|Stang 2019]], "A man
  chooses, a slave obeys").
- [P] Make every option tempting; no option should be obviously right
  ([[sources/choice-of-games-design-articles|Fabulich 2011c]]).

## Contradictions

> [!contradiction] Reward as information vs reward as control
> Knaving & Björk treat points and badges as useful immediate feedback (p.
> 132) and, in the same paper, as extrinsic motivators that can crowd out
> interest in the activity (pp. 131, 133). Lu & Moller read story-as-reward as
> competence support (p. 505). The standard SDT resolution, that a reward's
> effect depends on whether it is experienced as informing or controlling
> (cognitive evaluation theory), is not stated by any source in the vault.
> See the question below.

> [!contradiction] Story as reward vs story as the play
> Lu & Moller value story delivered after a task as a competence signal
> (p. 505). Dubbelman argues that narrative carried by cutscenes around
> generic mechanics limits what a game can tell, and that the mechanics should
> produce the story (pp. 39, 47). The two value the same separated structure
> differently. See [[concepts/narrative-game-mechanics]],
> [[concepts/ludonarrative-fit]].

> [!contradiction] Rewarding the right answer
> Lu & Moller propose parable games whose consequences reward intrinsic-goal
> choices and penalise extrinsic ones (p. 508). Dilemma design depends on
> there being no costless right answer (Dubbelman 2016, pp. 47–48, on *Papers,
> Please*). Stang adds that equal payouts strip a moral choice of weight. So
> a reward structure can make a choice a test (parable), a calculation
> (equal payouts), or a dilemma (unequal costs in different currencies). See
> [[concepts/parable-narratives]], [[concepts/systemic-dilemmas]].

> [!contradiction] Does a reward pay more when the player was unsure?
> The synthesis says a confirmed hunch "you were only fairly sure of pays most"
> ([[synthesis/prediction-puzzles-and-story-2026-10-27]], §1). The
> prediction-error evidence says the verdict on a single win is largest when
> the win was least expected
> ([[sources/fiorillo-2003-reward-probability-uncertainty|Fiorillo et al.
> 2003]]; [[sources/lak-2017-dopamine-confidence-perceptual-decision|Lak et al.
> 2017]]). What peaks at middling confidence is curiosity
> ([[sources/kang-2009-wick-in-the-candle-curiosity|Kang et al. 2009]]) and the
> uncertainty signal during the wait. Full discussion in
> [[concepts/prediction-and-surprise]].

> [!contradiction] Rewarding knowledge in weird fiction
> Most games reward investigation (Krzywinska 2002, p. 21). Cosmic horror
> treats knowledge as ruinous (Haahr 2023, pp. 277–278, 284). A weird game
> must decide what finding things out pays, and in what currency.

> [!question] Cognitive evaluation theory (now ingested)
> The Deci, Koestner & Ryan (1999) meta-analysis is now in the vault
> ([[sources/deci-koestner-ryan-1999-rewards-meta-analysis]]). Its boundary
> conditions: expected tangible rewards tied to the task lower later free
> engagement [M]; positive feedback raises it [M]; unexpected rewards do no
> harm [M]; and a reward read as control undermines, while one read as
> competence information supports [T]. Folding these into this page's claims
> is open (noted 2026-10-27).

> [!question] The meta-analysis's silence is not a null
> Rewards were reviewed in 3 articles and not pooled
> ([[sources/caroux-pujol-2023-meta-analysis-design-choices|Caroux & Pujol 2023]],
> pp. 13, 21–22). Do not cite the paper as showing rewards do nothing, nor
> its reference list as showing they work. The three primary studies are the
> research gap to close.

> [!studio] Withholding as the reward currency
> The Weird Tales consultant packages encode a reward structure in which each
> reveal pays something and names a new thing withheld
> ([[studio/weird-tales-consultants]] §4). It is lock-and-key gating applied
> to conversation (§2). For weird briefs this is a ready model of what
> knowledge can pay without resolving a held-open question; see
> [[concepts/held-open-ambiguity]], [[concepts/gating-and-lock-and-key]].
> Any score the studio puts on the Author is itself a reward structure, with
> the same hazard (see [[concepts/proxy-scoring-and-gaming-the-system]]).

## Related

[[concepts/intrinsic-motivation]] · [[concepts/feedback-and-legibility]] ·
[[concepts/competence-and-mastery]] · [[concepts/gamification]] ·
[[concepts/meta-games-and-achievements]] ·
[[concepts/proxy-scoring-and-gaming-the-system]] ·
[[concepts/game-design-elements]] · [[concepts/feedback-loops]] ·
[[concepts/meaningful-choice]] · [[concepts/parable-narratives]] ·
[[concepts/systemic-dilemmas]] · [[concepts/cosmic-horror]] ·
[[concepts/player-types-and-personas]] · [[frameworks/pens-and-sdt-in-games]] ·
[[concepts/prediction-and-surprise]] · [[concepts/aha-and-insight]] ·
[[concepts/curiosity]]

## Use

### Author side

- Make the activity itself worth doing first; add rewards to tell the player
  how they are doing, not to give them a reason to do it.
- Prefer rewards that change the player's situation (a new place, a new
  option, a character's changed regard, a fact that matters) over tallies
  that sit beside the play.
- Before adding any reward, ask what play it teaches, and whether that is the
  play the piece wants. If the most rewarded route through a scene is not the
  route the story honours, change one of them, or make the gap the point.
- Never require an action that serves only a reward layer.
- Let the text notice what the player did, at once and later; that notice is
  often the reward that matters most in choice-based fiction.
- For moral choices, do not let the options pay out the same in the only
  currency the player is tracking; let each cost something different.
- In weird work, decide what finding out pays. Let a revelation open a new
  withheld question rather than close the old one, and let the price of
  knowing rise.
- A reward the player can foresee exactly has stopped paying. Vary what comes,
  or move the payoff onto the sign that announces it, or onto the next thing
  to be learned.
- Treat information as a reward in its own right: an answer the player wanted
  is worth as much as an item, and the wait before it is a good moment to show
  something they will need later.

### Instrument side

- Compare play with and without a reward layer, and measure persistence
  after the layer is removed, to detect crowding-out.
- Compute the reward-optimal path (by search or an optimising walker) and
  compare it with the brief's intended path; divergence predicts players
  optimising against the design.
- For each moral choice, compare the mechanical payoffs of the options;
  near-parity flags a choice whose weight must come from elsewhere.
- Measure enjoyment and motivation separately when testing rewards; the
  existing enjoyment evidence is silent on rewards.
- In weird briefs, correlate depth of investigation with the cost of the
  ending reached across walker paths.
- Predictability audit: for each recurring reward, record whether its timing
  and content can be foreseen from a preceding cue; repeated, fully foreseeable
  rewards are candidates for decay in reported interest.
- Pair each reward event with the player's stated expectation just before it,
  so reactions can be read against expectation rather than against reward
  size alone.
