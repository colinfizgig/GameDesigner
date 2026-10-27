---
title: Prediction and surprise
type: concept
status: draft
domains: [motivation, mechanics, aesthetics, narrative, structure]
feeds: [handbook, instruments]
evidence: mixed
tags: [prediction, surprise, reward-prediction-error, dopamine, predictive-processing, dark-room-problem, uncertainty, reducible-uncertainty, confidence, hunch, curiosity, memory]
sources: ["[[sources/schultz-1997-neural-substrate-prediction-reward]]", "[[sources/fiorillo-2003-reward-probability-uncertainty]]", "[[sources/lak-2017-dopamine-confidence-perceptual-decision]]", "[[sources/clark-2013-whatever-next-predictive-brains]]", "[[sources/friston-thornton-clark-2012-dark-room-problem]]", "[[sources/kang-2009-wick-in-the-candle-curiosity]]", "[[sources/gruber-2014-curiosity-hippocampus-dopamine]]", "[[sources/danek-wiley-2020-insight-memory-advantage]]", "[[sources/tik-2018-ultra-high-field-fmri-aha]]", "[[sources/kao-2024-juicy-feedback-motivation]]", "[[sources/koster-2003-theory-of-fun]]"]
created: 2026-10-27
updated: 2026-10-27
---

# Prediction and surprise

## Definition

The idea that players (and readers) are always predicting, and that what moves
them is the gap between what they predicted and what happened. Two scientific
strands carry it:

- **Reward prediction error (RPE).** The brain's reward-learning signal fires
  for outcomes that are *better or worse than expected*, not for reward as
  such. A fully predicted reward carries no news.
- **Predictive processing.** A broader claim: perception, action and attention
  all work to reduce the error between the brain's predictions and its input.

Two distinctions matter for design:

- **Reducible vs irreducible uncertainty.** Uncertainty you can learn your way
  out of (a puzzle, a person's pattern, a rule) versus uncertainty that stays
  however much you learn (a fair die, noise).
- **Surprise at the verdict vs uncertainty before it.** How much an outcome
  tells you once it arrives is not the same thing as how open the question
  felt while you waited. They peak at different odds (see Claims).

The pleasure of *getting better* at predicting belongs to
[[concepts/learning-progress]] and [[concepts/curiosity]]; the moment of seeing
belongs to [[concepts/aha-and-insight]]. This page holds the prediction
machinery underneath them.

## Origin

- RPE: Schultz's recordings of monkey dopamine neurons joined to
  temporal-difference learning from machine learning
  ([[sources/schultz-1997-neural-substrate-prediction-reward|Schultz, Dayan &
  Montague 1997]]); graded probability and uncertainty in
  [[sources/fiorillo-2003-reward-probability-uncertainty|Fiorillo et al.
  2003]]; the chooser's own confidence in
  [[sources/lak-2017-dopamine-confidence-perceptual-decision|Lak et al. 2017]].
- Predictive processing: Friston's free-energy principle and Clark's synthesis
  ([[sources/clark-2013-whatever-next-predictive-brains|Clark 2013]]); the
  dark-room problem
  ([[sources/friston-thornton-clark-2012-dark-room-problem|Friston, Thornton &
  Clark 2012]]).
- Curiosity as anticipated reward:
  [[sources/kang-2009-wick-in-the-candle-curiosity|Kang et al. 2009]];
  [[sources/gruber-2014-curiosity-hippocampus-dopamine|Gruber et al. 2014]].
- Design side: Koster's pattern account of fun
  ([[sources/koster-2003-theory-of-fun|Koster 2003]]).

## Claims

### Reward is a prediction error

- [E] An unpredicted reward makes dopamine neurons burst; once a cue predicts
  it, the burst moves to the cue and the reward itself gives nothing; a
  predicted reward that fails to arrive produces a dip at the moment it was due
  ([[sources/schultz-1997-neural-substrate-prediction-reward|Schultz et al.
  1997]], p. 1594). Monkeys, simple conditioning.
- [T] The signal codes better than expected, as expected, worse than expected;
  a temporal-difference model reproduces it over training (Schultz et al. 1997,
  pp. 1594–1596).
- [T] A cue that adds nothing to an existing prediction is not learned
  (blocking) (Schultz et al. 1997, p. 1593).
- [E] Novel stimuli also produce bursts that fade with repetition (Schultz et
  al. 1997, p. 1594).

### How sure should the player be? What the evidence supports

The synthesis claims that a confirmed hunch held with middling confidence
"pays most". The evidence splits that claim in two.

- [E] **The verdict on a win is biggest when the win was least expected.** The
  phasic response to reward varies monotonically with probability
  ([[sources/fiorillo-2003-reward-probability-uncertainty|Fiorillo et al.
  2003]], abstract); in a decision task the feedback error is reward minus
  confidence-weighted expectation, so a correct low-confidence choice gives the
  larger positive error
  ([[sources/lak-2017-dopamine-confidence-perceptual-decision|Lak et al.
  2017]], Eq. 4 and Results). Animal data. On this measure a middling hunch
  confirmed pays *less* than a long shot confirmed, and more than a sure thing.
- [E] **The wait is most charged at even odds.** A separate, sustained dopamine
  signal between cue and outcome tracks uncertainty and peaks at p = 0.5
  (Fiorillo et al. 2003, abstract). In people, curiosity about a trivia answer
  is an inverted U over confidence, peaking near 50%
  ([[sources/kang-2009-wick-in-the-candle-curiosity|Kang et al. 2009]],
  p. 966; N = 19).
- [T] [S] **Averaged over many bets, middling odds give the most good news.**
  Under the linear RPE model, a win at probability p gives a positive error of
  (1 − p) and happens with probability p, so the expected positive surprise per
  attempt is p(1 − p), largest at even odds. The expected *negative* surprise is
  the same size, so the net is zero once expectations are calibrated. This is
  our arithmetic from the model, not a finding; it also matches the fact that a
  binary verdict carries most information at even odds.
- [E] **Felt certainty at the moment of solution helps memory.** Correctness,
  certainty and the Aha! each predicted later recall of one's own solution; a
  confident wrong answer was remembered better too
  ([[sources/danek-wiley-2020-insight-memory-advantage|Danek & Wiley 2020]],
  pp. 5–6, 9, 14–15). This is certainty *after* the click, not confidence in a
  hunch beforehand.
- [E] **Being wrong, when curious, is when learning lands.** Answers that
  overturned a guess drew memory-related activity scaled by curiosity, and were
  better recalled weeks later (Kang et al. 2009, pp. 966–969).

So what the evidence supports [S]: middling confidence maximises *wanting to
know* and the information each verdict carries; it is not where a single win
pays most. A design that keeps players around even odds keeps them curious and
learning, and gives a steady stream of good and bad news in equal measure.

### Predictive processing and the dark room

- [T] The brain minimises prediction error across a hierarchy; attention is the
  weighting of errors by expected reliability
  ([[sources/clark-2013-whatever-next-predictive-brains|Clark 2013]],
  abstract; §1–2).
- [T] The dark-room problem: a pure error-minimiser should seek the most
  predictable place and stay there (Clark 2013, §3.2;
  [[sources/friston-thornton-clark-2012-dark-room-problem|Friston, Thornton &
  Clark 2012]], pp. 1–2).
- [T] The authors' answer is **priors**: surprise is relative to the creature's
  model, and creatures shaped by a changing world expect change, motion and
  exploration, so a dark room surprises them (Friston et al. 2012, pp. 2–3;
  Clark 2013, §3.2).
- [T] Clark concedes the framework by itself says little about curiosity, play
  or the explore–exploit balance (Clark 2013, §3.2–3.3).
- [T] A fixed "sweet spot" of optimal surprise does not escape the problem; it
  becomes a "musical room" the agent should never leave (Clark 2013, §R4.1).
  [S] Our reading: what escapes the room is change in the rate of learning, not
  a set level of novelty; see [[concepts/learning-progress]].
- [T] Later active-inference work adds an explicit value for actions that
  resolve uncertainty, "epistemic value", taken until no more information can
  be gained, after which exploitation takes over (Friston et al. 2015,
  *Cognitive Neuroscience* 6, 187–214; abstract seen only, no source page).
- [T] Some predictive-processing philosophers tie felt valence to the *rate* of
  error reduction: things feel good when error is falling faster than expected
  (Kiverstein, Miller & Rietveld 2019, *Synthese* 196, 2847–2869; abstract seen
  only, no source page).

### Reducible and irreducible uncertainty

- [T] Curiosity is fed by uncertainty the player can reduce by acting; once a
  truly random outcome's range is known there is nothing left to learn
  ([[sources/kao-2024-juicy-feedback-motivation|Kao et al. 2024]], p. 12).
- [T] Epistemic value runs out when no information remains (Friston et al. 2015,
  abstract). [S] A solved pattern, or a die whose odds are known, offers none.
- [P] Noise that never resolves frustrates; a mastered pattern bores
  ([[sources/koster-2003-theory-of-fun|Koster 2003]], s. ~6–8).

### Curiosity opens a learning window

- [E] Curiosity at the question goes with reward-anticipation activity
  (caudate) and people pay tokens or time to satisfy it (Kang et al. 2009,
  pp. 966, 970).
- [E] While curious, people also learn unrelated material better: faces shown
  during the wait for a high-curiosity answer were recognised slightly better,
  and this tracked midbrain and hippocampal activity
  ([[sources/gruber-2014-curiosity-hippocampus-dopamine|Gruber et al. 2014]],
  Results). Small, partly marginal effect.

## Variants and contradictions

> [!contradiction] Does a confirmed middling hunch pay most?
> The synthesis's puzzle-loop table says reward tracks outcome against
> expectation, "so a confirmed hunch you were only fairly sure of pays most"
> ([[synthesis/prediction-puzzles-and-story-2026-10-27]], §1). The RPE
> evidence says the verdict on a win is largest when the win was *least*
> expected (Fiorillo et al. 2003; Lak et al. 2017). What peaks at middling
> confidence is curiosity (Kang et al. 2009), the uncertainty signal during the
> wait (Fiorillo et al. 2003), and, by our arithmetic, the expected positive
> surprise per attempt. The rule "aim for middling confidence" survives, but
> for a different reason: it maximises wanting and information, not the size
> of one payoff.

> [!contradiction] What answers the dark room?
> The synthesis says "the usual answer is that we seek reducible uncertainty"
> (§1). The papers it points to answer with priors: creatures that expect a
> changing world find stillness surprising (Friston et al. 2012, pp. 2–3; Clark
> 2013, §3.2). The reducible-uncertainty answer belongs to later
> active-inference work (epistemic value) and to the curiosity and
> learning-progress literature. The synthesis's conclusion holds, but its
> attribution should change.

> [!contradiction] Sweet spot or rate of progress?
> A "best level of surprise" (synthesis rule 5, many design heuristics; the
> commentators Clark answers) would predict that one well-tuned puzzle type
> could hold a player indefinitely. Clark argues any fixed sweet spot is just
> another room (§R4.1), and Koster's fade says the same from practice. The two
> fit together if the target is middling confidence *on new material*: the set
> point must keep moving.

> [!question] Is the dopamine signal the felt pleasure?
> RPE is a learning signal recorded mostly in animals. Human work linking
> momentary happiness to recent prediction errors exists (e.g. Rutledge et al.
> 2014, PNAS) but is not in the vault. Until it is, treat "the player enjoys
> prediction error" as an inference from the learning signal [S].

> [!question] Insight as a prediction error?
> Insight solutions engage the reward circuit (NAcc, VTA)
> ([[sources/tik-2018-ultra-high-field-fmri-aha|Tik et al. 2018]]), but no
> source in the vault frames the Aha! as a prediction error. A sudden jump in
> how well one can predict a problem would fit the RPE logic [S]; untested here.

## Related

[[concepts/curiosity]] · [[concepts/learning-progress]] · [[concepts/fun]] ·
[[concepts/aha-and-insight]] · [[concepts/rewards-and-reinforcement]] ·
[[concepts/suspense]] · [[concepts/held-open-ambiguity]] ·
[[concepts/competence-and-mastery]] · [[concepts/the-reveal-and-explained-mode]]
· [[concepts/mystery-structure-and-clue-economy]] ·
[[concepts/feedback-and-legibility]] · [[concepts/challenge-and-difficulty]]

## Use

### Author side

- Before each verdict (a solve, a reveal, a turn of plot), know what the player
  most likely predicts. Decide whether the moment confirms, beats or overturns
  that prediction, and design it that way on purpose.
- Keep the player half sure about the next question. A question they have a
  guess at, but cannot trust, pulls hardest. Feed a partial answer to sharpen a
  question that is not yet pulling.
- Let the player commit a guess before you reveal. The commitment makes the
  verdict carry news, and an overturned guess is what they remember.
- Treat a long shot that comes good as the big jolt and use it sparingly; treat
  even odds as the engine that keeps play going.
- Once a reward is predictable, it is spent. Move the payoff onto something
  earlier or newer: the tell, the next rule, a better question.
- When a reward the player counts on is withheld, it is felt as a loss at the
  moment it was due. Use withholding as a deliberate beat.
- Make the world change. A still, fully predictable stretch is not rest for a
  player who arrived expecting motion; it reads as wrongness. Use stillness
  only where you want that.
- Keep reducible uncertainty in the questions the player must answer, and put
  irreducible uncertainty (chance, the open future) where the player is not
  asked to own the outcome.
- Put the detail the player must remember later inside a moment when they are
  waiting for an answer they want.
- Let true understanding land as a confident, pleasing click. Plan carefully
  around any clue built to produce a confident wrong conclusion, because that
  conclusion will stick; the moment that overturns it must be as vivid.

### Instrument side

- Before a verdict, ask the player for a guess and a confidence rating (a
  percentage or a short scale). After it, record the verdict and the reaction.
  This allows plotting curiosity, engagement or reported pleasure against
  confidence, and checking which of the curves above holds in this game.
- Distribution of pre-verdict confidence across a level: a pile-up near
  certainty marks a stretch with nothing left to learn; a pile-up near zero
  marks guessing.
- Post-reveal recall probe (later in the session or next session): compare
  memory for answers that confirmed the player's guess with answers that
  overturned it, split by stated curiosity.
- Incidental-memory probe: test recall of a detail shown during an anticipation
  window against one shown outside it.
- Repetition decay: track reported interest, or voluntary continuation, across
  repeated instances of the same reward on the same cue.
- Count verdicts the player could not trace afterwards to anything they saw
  (an irreducible-uncertainty audit of what the player was asked to own).
