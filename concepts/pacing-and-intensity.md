---
title: Pacing and intensity
type: concept
status: draft
domains: [structure, narrative, aesthetics, weird, process]
feeds: [handbook, instruments]
evidence: mixed
tags: [pacing, intensity-graph, beat-sheet, teach-test-twist, tension-and-release, suspense, dread, fear-sweet-spot, forewarning, option-narrowing, agency-mechanics, words-between-choices]
sources: ["[[sources/level-design-book]]", "[[sources/mda-framework]]", "[[sources/dubbelman-2016-narrative-game-mechanics]]", "[[sources/aarseth-2012-narrative-theory-of-games]]", "[[sources/caroux-pujol-2023-meta-analysis-design-choices]]", "[[sources/choice-of-games-design-articles]]", "[[sources/inkle-ingold-choice-and-ink]]", "[[sources/andersen-2020-playing-with-fear]]", "[[sources/perron-2012-silent-hill-terror-engine]]", "[[sources/krzywinska-2002-hands-on-horror]]", "[[sources/habel-kooyman-2014-agency-mechanics]]", "[[sources/gerrig-bernardo-1994-readers-as-problem-solvers]]", "[[sources/klimmt-2009-suspense-video-game-enjoyment]]", "[[sources/delatorre-2018-uncertainty-in-suspense]]", "[[sources/jennett-2008-immersion]]", "[[sources/huang-2026-narra-gym]]", "[[sources/couture-2020-pyta-the-longing]]"]
created: 2026-10-08
updated: 2026-10-17
---

# Pacing and intensity

**Definition.** The order and rhythm of a piece's beats, and the rise and fall
of how hard each beat presses on the player (tension, threat, time pressure,
demand). Pacing covers *what comes when* (which beat introduces what, which
causes which, what the player knows by then) as well as *how intense* each beat
is. In choice-based IF a beat is usually a scene or knot. Intensity is carried
by stakes, by how many ways out the options leave, by resource pressure and
clocks, by what the prose forewarns or withholds, and by how much text stands
between one choice and the next.

## Origin

- **Level design practice.** The Level Design Book's *Pacing* chapter gives the
  working toolkit: beats, beat sheets, intensity graphs, teach-test-twist, and
  a warning against trusting the plan too far. Our notes record that the book
  credits intensity graphs to studio practice at Valve, thatgamecompany and
  Naughty Dog ([[frameworks/level-design-book]]).
- **MDA (2004)** frames dramatic tension as a *dynamic* (rising tension,
  release, denouement) and shows mechanics that restore lost tension.
- **Horror scholarship** (Perron 2012; Krzywinska 2002; Habel & Kooyman 2014)
  supplies dread, forewarning and the rhythm of control and its loss.
- **Suspense psychology** (Gerrig & Bernardo 1994; Klimmt et al. 2009;
  Delatorre et al. 2018; Andersen et al. 2020) supplies the few empirical
  results.
- **IF practice** (Choice of Games; Ingold) supplies text-specific rhythm:
  words between choices and screen-sized passages.

## Claims

### 1. Beats, the beat sheet and the intensity graph (Level Design Book)

- [P] Pacing has five concerns: scope, hierarchy, causality, information and
  intensity ([[sources/level-design-book|Level Design Book]], Pacing: What is
  pacing?).
- [P] The beat is the unit. Beats are arranged with musical-style variation
  (pulse, accent, rest, motif, syncopation); set pieces are costly, memorable
  beats to be placed with care
  ([[sources/level-design-book|Level Design Book]], Pacing: Beats and
  variation; Set pieces).
- [P] The planning tools are beat sheets, flowcharts and **intensity graphs**:
  each beat is given an intended intensity and the sequence is read as a curve
  ([[sources/level-design-book|Level Design Book]], Pacing: tools).
- [P] Two workflows: plan the sequence first, or build a "pile of beats",
  test them in isolation and arrange the strongest afterwards (*Portal*'s
  chambers) ([[sources/level-design-book|Level Design Book]], Pacing: Pile of
  beats).
- [P] **Teach, test, twist.** Introduce an idea safely, ask the player to repeat
  it with support, then vary it without prompting
  ([[sources/level-design-book|Level Design Book]], Pacing: Teach, test,
  twist). See [[concepts/mechanic-recontextualization]].
- [P] **Shape advice.** Start quiet. Alternate intensity, because sustained
  high intensity numbs. Do not end at maximum: a finale should feel
  inevitable rather than loudest
  ([[sources/level-design-book|Level Design Book]], Pacing advice).
- [P] **Against pacing.** Pacing documents help a team align early, but plans
  go stale, and the built and playtested game must win over the planned one
  ([[sources/level-design-book|Level Design Book]], Against pacing).

### 2. Tension as a dynamic of the system

- [P] Dramatic tension comes from dynamics that encourage rising tension, a
  release and a denouement ([[sources/mda-framework|Hunicke et al. 2004]], p. 3).
- [P] When a long game loses tension (Monopoly's runaway leader), time-pressure
  mechanics can restore it: resources depleted by a constant tax, doubled
  payouts that separate players quickly, or forced distribution of cheap
  properties ([[sources/mda-framework|Hunicke et al. 2004]], p. 4).
- [T] In a "survive together" story, tension rises when one character is
  isolated. Scarcity, low visibility, an incapacitate state and enemies that
  drag one survivor away all raise the odds of isolation
  ([[sources/dubbelman-2016-narrative-game-mechanics|Dubbelman 2016]], pp. 45–46).
- [T] High-agency games can briefly constrict events (rails, a closed room) so
  that authored narration lands, then hand control back
  ([[sources/aarseth-2012-narrative-theory-of-games|Aarseth 2012]], p. 4).
- [T] Horror games build a rhythm of control and its loss. Switching between
  the two heightens anticipation, and loss is felt more sharply because control
  existed ([[sources/krzywinska-2002-hands-on-horror|Krzywinska 2002]],
  pp. 13, 20–22).
- [T] "Agency mechanics": the deliberate raising and lowering of how much
  control the player has, treated as a design element in its own right
  ([[sources/habel-kooyman-2014-agency-mechanics|Habel & Kooyman 2014]],
  abstract only).
- [P] A way of playing that asks nothing can lower pressure across a whole
  game. Pyta kept simply waiting a fully valid way through *The Longing*, on
  purpose, to take pressure off the player ([[sources/couture-2020-pyta-the-longing|Couture 2020]], n.p.).

### 3. Suspense, dread and the shape of fear

- [E] Narrowing the hero's *visible* escape routes raised readers' suspense,
  while their estimates of the odds of escape barely moved (seven experiments)
  ([[sources/gerrig-bernardo-1994-readers-as-problem-solvers|Gerrig & Bernardo 1994]],
  abstract only).
- [E] A high-suspense version of a shooter level was enjoyed more than a
  low-suspense one (N = 63, between subjects)
  ([[sources/klimmt-2009-suspense-video-game-enjoyment|Klimmt et al. 2009]],
  abstract only).
- [E] Suspense ratings were *higher* on an immediate re-reading of a threat
  story, and telling readers the ending in advance did not abolish suspense.
  The authors treat uncertainty as an optional modulator of a suspense driven
  by anticipation. With the ending unknown, fuller novelistic prose produced
  more suspense than terse prose
  ([[sources/delatorre-2018-uncertainty-in-suspense|Delatorre et al. 2018]],
  Results; Discussion). One story, one session, self-report.
- [E] In a haunted-house field study (N = 110; 18 lost to heart-rate signal
  artefacts), enjoyment had an
  inverted-U relation to fear: highest at moderate fear. Fear tracked large
  heart-rate swings; enjoyment tracked small ones in an inverted U
  ([[sources/andersen-2020-playing-with-fear|Andersen et al. 2020]], Results).
  The scares were fixed jump scares at three points, not slow dread.
- [T] *Silent Hill* keeps the player in continuous dread rather than relying
  on sudden appearances, which sets it apart from *Resident Evil*'s
  shock-led design ([[sources/perron-2012-silent-hill-terror-engine|Perron 2012]],
  p. 29). See [[concepts/dread-and-withholding]].
- [T][P] Fear is sharpest on first contact. Once a threat pattern is mastered,
  its suspense is gone ([[sources/perron-2012-silent-hill-terror-engine|Perron 2012]],
  p. 99).
- [E, secondhand] Film viewers forewarned of a frightening scene reported more
  fright, not less, with arousal building before the event (Cantor, Ziemke &
  Sparks 1984). *Silent Hill*'s radio, whose static announces unseen monsters,
  is a designed forewarning device
  ([[sources/perron-2012-silent-hill-terror-engine|Perron 2012]], pp. 116–117).
- [E] Raising the pace of play raised state anxiety and negative affect
  ([[sources/jennett-2008-immersion|Jennett et al. 2008]], pp. 32–33).

### 4. Rhythm in text

- [P] In stat-driven interactive novels, offer some interaction every 100–200
  words, even a choice that only asks how the protagonist feels
  ([[sources/choice-of-games-design-articles|Fabulich 2011c]]). The figure is
  specific to that format.
- [P] Keep a passage to about a screen and treat dialogue as an exchange of
  short turns ([[sources/inkle-ingold-choice-and-ink|Behar 2026, interviewing Ingold]]).

### 5. What the evidence does not show

- [E] Suspense level and a time limit on tasks were each studied for their
  effect on enjoyment, but neither was pooled in the meta-analysis, so there is
  no meta-analytic effect size either way
  ([[sources/caroux-pujol-2023-meta-analysis-design-choices|Caroux & Pujol 2023]], p. 12).
- [T] The authors expect player experience to vary across levels, modes and
  moments, so a single post-session measure may miss it
  ([[sources/caroux-pujol-2023-meta-analysis-design-choices|Caroux & Pujol 2023]], pp. 19–20).

## Variants and contradictions

> [!contradiction] Alternate, or sustain?
> **Level Design Book:** alternate intensity and rest, because sustained high
> intensity numbs. **Perron:** the *Silent Hill* ideal is continuous dread with
> sparse shocks (p. 29). **Andersen et al.:** enjoyment peaks at moderate fear
> and rides small fluctuations, which fits both readings but was measured on
> jump scares only. **Our reconciliation [S]:** dread is a raised floor of
> low-to-moderate intensity carrying small ripples, and alternation still
> applies at the scale of the peaks. Neither source tests this.

> [!contradiction] Does suspense need uncertainty?
> Ortony, Clore & Collins make uncertainty necessary; Zillmann lets suspense
> grow as a bad outcome becomes near-certain (both via
> [[sources/delatorre-2018-uncertainty-in-suspense|Delatorre et al. 2018]],
> Introduction). Gerrig explains suspense under known outcomes through
> moment-by-moment immersion, and shows that the size of the visible solution
> space matters more than the odds. Delatorre et al. treat uncertainty as a
> separable modulator. All four accept that suspense outlives knowing the
> outcome in some form. The design consequence: suspense and held-open
> ambiguity are separate dials ([[concepts/suspense]],
> [[concepts/held-open-ambiguity]]).

> [!contradiction] Plan the curve, or trust the build?
> The intensity graph is a plan; the same book warns that plans go stale and
> the playtested game must win. Caroux & Pujol add that a single end-of-session
> measure may miss the curve altogether (pp. 19–20). A pacing plan is a
> hypothesis, not a specification.

> [!contradiction] Dense interaction or fuller prose?
> Choice of Games' 100–200 words and Ingold's screen-sized passages favour
> short text between choices. Delatorre et al.'s single study found fuller
> prose raised suspense when the ending was unknown. These are different
> formats and one study; treat text length as a pacing lever with two
> directions, not a fixed rule.

> [!question] Same move, two purposes
> Narrowing the options is how Aarseth's rails land narration (p. 4) and how
> Gerrig's suspense rises. It is also how a choice turns false. A beat that
> happens whatever the player does can make a force beyond their control felt
> ([[sources/krzywinska-2002-hands-on-horror|Krzywinska 2002]], p. 17), but
> our guess is that, overused, such beats read as false choice [S]. Where is
> the line? See [[concepts/false-choice]].

> [!studio] The pacing plan and the pacing ledger
> - Brief item 9 asks for a beat sheet and an **intensity graph rating each beat
>   0–5**, rest beats placed on purpose, set pieces named, and teach-test-twist
>   for skill and knowledge beats ([[studio/studio-mode-architecture]], C2).
>   That is the Level Design Book toolkit carried into IF.
> - The D5 **pacing ledger** compares the declared graph with what was banked;
>   the designer rates each unit and the house reports intensity as *felt* (E3).
>   Given "against pacing", the useful reading is drift between plan and play,
>   not obedience to the plan.
> - The house's strongest signal is the **quit point**. Pacing failures should
>   show up as hazard spikes at particular beats
>   ([[concepts/quit-points-and-drop-off]]).
> - Releasing tension too soon is a known habit of model-written interactive
>   stories: an audit of 65 LLM-run episodes found a recurring rush to
>   consolation before it was earned, and human raters rewarded human-tempo
>   pacing that rubric anchors captured poorly [E]
>   ([[sources/huang-2026-narra-gym|Huang et al. 2026]], pp. 10, 18). See
>   [[concepts/over-resolution]].

## Related

[[frameworks/level-design-book]] · [[concepts/suspense]] ·
[[concepts/dread-and-withholding]] · [[concepts/monster-reveal]] ·
[[concepts/held-open-ambiguity]] · [[concepts/cosmic-horror]] ·
[[concepts/agency]] · [[concepts/challenge-and-difficulty]] ·
[[concepts/flow]] · [[concepts/audio-and-music]] ·
[[concepts/critical-path]] · [[concepts/gating-and-lock-and-key]] ·
[[concepts/mechanic-recontextualization]] · [[concepts/narrative-game-mechanics]] ·
[[concepts/over-resolution]] · [[concepts/quit-points-and-drop-off]] ·
[[frameworks/mda]] · [[lit/yang-robert]] · [[lit/perron-bernard]] ·
[[lit/krzywinska-tanya]] · [[lit/gerrig-richard]] · [[lit/clasen-mathias]]

## Use

### Author side

- Draft a beat sheet before prose. Give each scene an intended intensity and
  name its job: what it introduces, what it causes, what the player learns.
- Open quietly. Alternate pressure and rest, and place the rests on purpose.
  Name the set pieces and space them. Let the finale feel inevitable rather
  than loudest.
- Introduce each recurring kind of choice in three steps: a safe first use, a
  use that bites, then a variation the player has not been warned about.
- Build tension into state as well as prose: a clock, a shrinking store, a
  companion drifting away, a narrowing set of options.
- For suspense, show the player the ways out, then close them where they can
  see it happen.
- For dread, keep a low, steady unease with small ripples, and spend shocks
  rarely. Aim at moderate fear, not the most fear.
- Forewarn without showing: a sound, a trace, a change in the prose's rhythm.
  Protect first encounters, and vary threats so that none can be mastered.
- Plan where the player has full control, where it narrows, and where it is
  taken, and let the contrast do work. When a kernel must land, narrow the
  options to expressive ones for a beat and record that in the unit brief.
- Let a tension stand across several beats before it is released.
- Keep passages short between choices in most scenes, and let the prose open
  out where atmosphere is the point.
- Treat the plan as a draft. When built scenes play differently from the
  graph, revise the graph.

### Instrument side

- **Intensity trace.** Plot the designer's intended intensity per beat against
  the house's felt intensity per beat; check the opening, the alternation, the
  share of maximum-intensity beats and the finale's shape.
- **Sample often.** Collect experience ratings at several points in a run,
  not only at the end.
- **Option-narrowing trace.** Count viable options across a threat sequence,
  and rate suspense, likelihood of escape and uncertainty as separate items.
- **Forewarning audit.** For each threat encounter, check for an earlier
  signal; count unsignalled shocks separately from deliberate ones.
- **Repetition decay.** Flag the third and later repeats of a threat pattern.
- **Control-contrast trace.** Tag beats as player-controlled, constrained or
  taken over; look for rhythm rather than monotony.
- **Text rhythm.** Words between choices and scene-length distribution per
  run.
- **Release latency.** Beats between the raising of a tension and its release.
- **Quit hazard by beat**, and a re-test with walkers who already know the
  endings, since suspense can survive spoilers.
