---
title: "ic010: the nugget test (Out of Bounds), pre-registered"
type: instrument-candidate
status: proposed
domains: [playtesting, evaluation, llm-authorship]
operationalises: ["[[concepts/fresh-testers]]", "[[concepts/curiosity]]", "[[concepts/fun]]", "[[concepts/independence-of-judges]]", "[[frameworks/rite-method]]"]
created: 2026-10-26
updated: 2026-10-26
---

# ic010: the nugget test, pre-registered

**Instrument side. Never loaded into an author seat.** This page fixes, before any result exists, how step 0 of
the rethink (game:out-of-bounds/rethink/plan) is read. Written 26 October 2026, before the toy or the
pitches exist. Once a result is in, the rule is not changed for that result; a change applies to the next run, with
its reason logged.

## Part A: the cold read

- **Material:**
  - the nugget restated as one plain paragraph by the pitch-setter (given only the nugget sentence);
  - six control pitches in the same register, also by the pitch-setter. They are varied by its grid and are not
    from the sealed held-out set.

  The material is stored in `held-out/controls-00/`.
- **Readers:** six fresh agents, each a separate run with no other context. Two of each model (Opus, Sonnet, Haiku),
  with three plain player sketches (likes exploring strange worlds; likes puzzles; plays for story), crossed with
  model. Pitch order is shuffled per reader, with the seed logged.
- **Each reader:**
  1. ranks the seven pitches by which they would most want to play;
  2. says, for each, what they think they would be doing in its first ten minutes;
  3. gives one sentence on what would make them stop.
- **Measures:**
  - *Legible:* the reader's first-ten-minutes account of the nugget names both (a) living the same day again and
    (b) helping its people. The analyst scores this blind to which pitch is the nugget, from a shuffled list of all
    seven accounts.
  - *Appeal:* the nugget's median rank of 7.
- **Readings:**
  - **Pass:** legible for at least 4 of 6, and median rank ≤ 3.5.
  - **Fail:** legible for at most 2 of 6, or median rank ≥ 5.5.
  - **Unclear:** anything between.

## Part B: the nugget toy

- **Players:** six fresh agents, two per model, with the same three sketches crossed with model. None has seen the
  pitches or any project file. Each plays the toy through its command line, with the player-facing intro only.
- **Session:**
  - Up to five in-game days.
  - After each day from day 2, the player is asked, in a neutral form: *you may play another day or stop here;
    either is fine, and stopping ends the session.* No reward is attached to either.
  - At the end of each day the player writes a short log: what they tried, what they learned that they did not
    know that morning, and who they would help next and why.
- **Measures (scored by the playtest-analyst from logs and transcripts, blind to which model played):**
  - *Playable:*
    - by the end of day 2, the player can say unprompted what they are trying to do, and that the order of
      helping matters;
    - the chain is completed by day 5.
  - *Want another day:* the player continues after day 3.
  - *Learns each pass:* the log names something new on each of days 2, 3 and 4 they played.
  - *Care:* in at least one log the player gives a reason to help someone that is about that person, not only
    about getting out.
- **Readings:**
  - **Holds:**
    - playable (goal stated by day 2) for at least 4 of 6, and the chain completed by at least 3 of 6;
    - continue after day 3 for at least 4 of 6;
    - learns each pass for at least 4 of 6;
    - care for at least 3 of 6.
  - **Toy fails:** playable for at most 2 of 6, or continue for at most 2 of 6, or learns each pass for at most 2
    of 6.
  - **Only the loop fails:** playable holds and care holds, but learns each pass or continue is at most 2 of 6 from
    day 3 on (the first pass works and the repeat does not).
  - **Unclear:** anything else. Retest only the unclear measure, with a new panel of six.

**Clarification (added 26 October, after the first of six Part B results arrived, before the analyst scored any).**
The rule did not say how to score a player who completes the chain before day 4. Such a player:
- counts as *continue after day 3*, since they chose every day they played and the session ended by finishing, not
  stopping;
- counts as *learns each pass* if the log names something new on each of the days 2 to 4 they played.

The one result in hand finished on day 3, so this reading helps it. That is noted here as a bias. It was the only
reading that does not score finishing as quitting.

## The decision (read together)

| Cold read | Toy | Decision |
|---|---|---|
| pass | holds | **The nugget holds.** The runs start at S1. |
| any | toy fails | **Reconceive the nugget.** The runs start at N. |
| pass or unclear | only the loop fails | **Reconceive the loop.** Keep the premise. |
| fail | holds | **The idea plays but doesn't sell.** Keep the core and rework how it is put (the pitch and first ten minutes); runs start at S1 with that as a held question. |
| unclear | holds | The nugget holds, and the cold read is retested once with new readers. |
| any | unclear | Retest the unclear toy measure first. |

## Known noise
- **Agents lean toward going on and toward liking things.** The continue question is neutral and costless, and
  appeal is a rank among controls, not a rating. Even so, continuing is a weaker signal from an agent than from a
  person.
- **Same-provider models share errors** ([[sources/kim-2025-correlated-errors-llms]]). Three models are mixed, but
  all are Claude. Agreement here is weaker evidence than its count suggests.
- **Six per panel is small.** The thresholds are wide, and the unclear band is deliberately large.
- **The toy is a translation.** A text toy tests the rules side, not the feel of walking a town. A pass says the
  idea's logic plays; it says nothing about the 3D feel, which the greybox covers separately.
- **The builder.** The toy is built by author seats who know the project. Its intro is checked by the analyst for
  leaks (hints at the order) before the panel runs.

## What it operationalises
The playable/fun split and fresh players ([[concepts/fresh-testers]], [[frameworks/rite-method]]). Curiosity and
learning per pass as the fun signal ([[concepts/curiosity]], [[sources/koster-2003-theory-of-fun]],
[[sources/kao-2024-juicy-feedback-motivation]]). Blind, mixed-model seats ([[concepts/independence-of-judges]]).
