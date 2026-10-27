---
title: Ludonarrative fit (and dissonance)
type: concept
status: draft
domains: [narrative, mechanics, choice, aesthetics]
feeds: [handbook, instruments]
evidence: mixed
tags: [ludonarrative-dissonance, hocking, cohesion, resource-narrative, story-vs-intention, narrator-proxies, decoupled-defeat]
sources: ["[[sources/grabarczyk-walther-2022-ludonarrative-dissonance-revisited]]", "[[sources/dubbelman-2016-narrative-game-mechanics]]", "[[sources/aarseth-2012-narrative-theory-of-games]]", "[[sources/church-1999-formal-abstract-design-tools]]", "[[sources/failbetter-kennedy-qbn-resource-narrative]]", "[[sources/stang-2019-this-action-will-have-consequences]]", "[[sources/bond-2009-reviews-inform-design]]", "[[sources/knaving-bjork-designing-for-fun]]", "[[sources/mda-framework]]", "[[sources/lu-2026-narrative-and-sdt]]", "[[sources/krzywinska-2002-hands-on-horror]]", "[[sources/haahr-2023-lovecraftian-horror-story-driven-games]]", "[[sources/hogenbirk-2018-clarifying-incoherence]]", "[[sources/juul-2005-half-real]]", "[[sources/tolkien-1947-on-fairy-stories]]"]
created: 2026-10-08
updated: 2026-10-26
---

# Ludonarrative fit (and dissonance)

**Definition.** How far what the player does agrees with what the fiction says.
"What the player does" covers the verbs offered, the play the rules reward, and
the state that piles up across a run. "What the fiction says" covers what the
story claims about those acts, about the protagonist who performs them, and
about the world. *Ludonarrative dissonance* (Hocking's term) names the clash.
Fit can be pursued, or the clash can be staged on purpose; both are design
decisions. In choice-based IF the gap usually shows as an option set the
described character would never choose from, tracked rewards that contradict a
choice's moral framing, or a theme the choices never touch.

## Origin

- **Hocking (2007)** coined "ludonarrative dissonance" about *BioShock*. His
  post could not be opened; it is known here only through Grabarczyk & Walther's
  summary ([[lit/hocking-clint]]).
- **Church (1999)** had already named the underlying tension between
  designer-driven story and player intention ([[frameworks/formal-abstract-design-tools]]).
- **Kennedy (2017)** and **Dubbelman (2016)** give the "fit" side from
  practice and theory: resources and mechanics chosen so that play enacts the
  story.
- **Grabarczyk & Walther (2022)** re-examine dissonance and argue it can be a
  device, not only a bug.

## Claims

### Fit as a quality

- [E] In a small grounded-theory study of 2009 reviews, "story related to
  gameplay" and "a cohesive story" were criteria of *cohesion*, which ranked
  among the top positive categories. Poor storytelling, as a separate
  category, mattered relatively little
  ([[sources/bond-2009-reviews-inform-design|Bond & Beale 2009]], pp. 420–421).
  Weak evidence: 25 coded reviews, unsaturated categories, and a ranking that
  depends on the authors' own normalisation.
- [P] Designers who build story around borrowed genre mechanics, carried by
  cutscenes and dialogue, limit the stories they can tell; fit starts with
  choosing mechanics for the intended narrative experience
  ([[sources/dubbelman-2016-narrative-game-mechanics|Dubbelman 2016]], pp. 39, 47).
- [P] Good narrative resources match the story's themes, so that events seem
  to grow out of resource states
  ([[sources/failbetter-kennedy-qbn-resource-narrative|Kennedy 2017]]).
  See [[concepts/resource-narrative]].
- [T] The ludologists' critique asked for the mechanical and the semiotic to be
  combined, and objected to uncritical use of "narrative", not to story in
  games ([[sources/aarseth-2012-narrative-theory-of-games|Aarseth 2012]], p. 2).
- [T] Commercial "games" are crossmedia packages (play interrupted by
  cutscenes, comic pages, text), so fit has to be judged on the composite, not
  on the game layer alone
  ([[sources/aarseth-2012-narrative-theory-of-games|Aarseth 2012]], pp. 1–2).
- [P] A narrative layer that reacts to *how* the user actually runs
  (*Zombies, Run!*) makes the activity itself the play
  ([[sources/knaving-bjork-designing-for-fun|Knaving & Björk 2013]], p. 133).
- [E] (out-of-domain) Smooth transitions between cutscenes and play, and few
  bugs, are listed among production factors that strengthen narrative
  transportation; the evidence base is health communication
  ([[sources/lu-2026-narrative-and-sdt|Lu & Moller 2026]], p. 505).

### Dissonance: what it is and where it comes from

- [T] Hocking's point, as summarised: *BioShock*'s mechanics reward
  self-interest while its plot asks the player to help another, and the
  contradiction pulls the player out
  ([[sources/grabarczyk-walther-2022-ludonarrative-dissonance-revisited|Grabarczyk & Walther 2022]], p. 9).
- [T] Players handle the clash much as they handle cognitive dissonance: they
  feel pressure to rationalise it and repair the overall story
  ([[sources/grabarczyk-walther-2022-ludonarrative-dissonance-revisited|Grabarczyk & Walther 2022]], pp. 10–11).
- [T] Hogenbirk et al. place incoherence in the player's interpretation, not
  in the world: by the principle of charity the player reads the game so that
  it makes the most sense, and files what cannot be made sense of as world
  under the rules; they relate this to ludonarrative dissonance
  ([[sources/hogenbirk-2018-clarifying-incoherence|Hogenbirk et al. 2018]],
  abstract; only the abstract read). On that reading [S], dissonance is a
  failure of charity: the player could not file the clash as a convention, so
  it stayed a clash in the world. This sits close to Grabarczyk & Walther's
  account of players repairing the story.
- [T] Two causes: rules that force or forbid actions in ways the story
  contradicts, and transgressive play the story did not foresee
  ([[sources/grabarczyk-walther-2022-ludonarrative-dissonance-revisited|Grabarczyk & Walther 2022]], p. 11).
- [T] Treating dissonance only as a bug pushes designers to the two easy
  exits: downplay the narrative, or make it strictly linear
  ([[sources/grabarczyk-walther-2022-ludonarrative-dissonance-revisited|Grabarczyk & Walther 2022]], pp. 11–12).
- [T] Three developer remedies: fully responsive worlds, no player control, or
  in-world "narrator proxies" (calls, inner monologue, waypoints) that paper
  over the gap. Masking cannot remove the root cause, because while the player
  identifies with one avatar, all its acts must be reconciled as one person's
  ([[sources/grabarczyk-walther-2022-ludonarrative-dissonance-revisited|Grabarczyk & Walther 2022]], pp. 14–15).
  See [[concepts/player-character-identification]].
- [T] When "good" and "bad" options pay out about the same, a moral choice
  becomes resource management; *BioShock*'s twist then makes the player's
  compliance the theme
  ([[sources/stang-2019-this-action-will-have-consequences|Stang 2019]], "A man
  chooses, a slave obeys").
- [P] The more the designer dictates events, the less room for the player's
  own plans and for visible consequences
  ([[sources/church-1999-formal-abstract-design-tools|Church 1999]], Using
  Multiple Tools).
- [S] Gamification shows the same mechanism outside fiction: when the counted
  model diverges from the real goal, users satisfy the count and betray the
  goal ([[sources/knaving-bjork-designing-for-fun|Knaving & Björk 2013]],
  p. 132). In a game, the score-optimal line of play can likewise be one the
  story does not honour. See [[concepts/proxy-scoring-and-gaming-the-system]].

### Fit by design: horror and the weird

- [T] Horror games alternate control and its loss, and this resonates with
  horror's subject: supernatural forces encroaching on human agency. Cutscenes
  that take control away read as an authorial force at work
  ([[sources/krzywinska-2002-hands-on-horror|Krzywinska 2002]], pp. 13, 16).
- [T] In story games, agency lets the player make sense of the world; in cosmic
  horror the protagonist discovers the world makes no sense. The two arcs are
  inverses
  ([[sources/haahr-2023-lovecraftian-horror-story-driven-games|Haahr 2023]], p. 280).
- [T] Decoupling narrative defeat from gameplay victory lets the player
  complete the game while the character is doomed. It works only if the defeat
  is plainly inevitable
  ([[sources/haahr-2023-lovecraftian-horror-story-driven-games|Haahr 2023]], p. 283).

## Variants and contradictions

> [!contradiction] Flaw or device?
> **Hocking (2007, via Grabarczyk & Walther p. 9):** dissonance damages
> immersion. **Grabarczyk & Walther (2022, pp. 18–20):** it can be staged as a
> poetic device that makes players reflect (*Manhunt*, *The Stanley Parable*).
> Stang's reading of *BioShock*'s twist (the illusion of choice made into the
> subject) sits with the device side. Kennedy and Dubbelman write from the fit
> side and do not discuss deliberate dissonance.

> [!contradiction] Integrate story and play, or separate them by mode?
> Church keeps story and intention apart by mode, as JRPGs do
> ([[sources/church-1999-formal-abstract-design-tools|Church 1999]], Concrete
> Cases). Hon's "story as reward" (via Lu & Moller, p. 505) is the same
> separation, valued for competence [S]. Dubbelman argues against making that
> separation the default (pp. 39, 47), and Bond & Beale's reviewers rewarded
> "seamless integration" under cohesion [E], though on weak evidence.

> [!contradiction] Fit to the fiction vs fidelity to the real thing
> MDA licenses departing from realism where realism kills the target
> experience ([[sources/mda-framework|Hunicke et al. 2004]], pp. 3–4).
> Knaving & Björk treat simplification as a hazard, because the real activity
> is the point ([[sources/knaving-bjork-designing-for-fun|Knaving & Björk 2013]],
> p. 132). For a game modelling a real practice, or a weird premise with its own
> internal logic, fit to the fiction and fidelity to the source can pull apart.

Fit between acts and story is one kind of consistency. Consistency of the
world's own rules, whether a strange law holds everywhere and what players
forgive as convention, has its own page:
[[concepts/world-consistency-and-secondary-belief]] (Tolkien's Secondary
Belief, Juul's incoherent worlds).

> [!contradiction] How much lost control does fit in horror allow?
> Krzywinska treats designed loss of control as central to horror's
> pleasure, felt more sharply because there was control to lose (pp. 13, 20). Haahr treats removing agency as a frustration risk and prefers
> mechanics of powerlessness (pp. 280–281). Both favour modulation over
> removal; they disagree on how far players will go.

> [!studio] Both sides of the wall
> The studio's planned whole-game judge lists ludonarrative fit as a heading
> ([[studio/studio-mode-architecture]], Part E, E4). That makes this a concept
> that feeds both compiled sides. The handbook entry must describe how to make
> play and story agree, in words that share nothing with the judge's heading
> or criteria (CLAUDE.md §2, the Goodhart wall).

## Related

[[concepts/narrative-game-mechanics]] · [[concepts/resource-narrative]] ·
[[concepts/player-character-identification]] · [[concepts/meaningful-choice]] ·
[[concepts/false-choice]] · [[concepts/player-intention]] ·
[[concepts/variety-and-cohesion]] · [[concepts/proxy-scoring-and-gaming-the-system]] ·
[[concepts/cosmic-horror]] · [[concepts/systemic-dilemmas]] ·
[[concepts/world-consistency-and-secondary-belief]] ·
[[frameworks/formal-abstract-design-tools]] · [[lit/hocking-clint]]

## Use

### Author side

- Before writing a scene, say in one line what it is about. Then make its
  options spend, risk or protect that very thing: scarcity scenes spend scarce
  things, trust scenes stake something on a person.
- Choose tracked values whose gain and loss is the theme, so the numbers and
  the story move together.
- When a choice is framed as noble or base, make the state model agree with the
  framing. If it disagrees, decide that the disagreement is the subject, and
  let a character or the narration notice it.
- Let the option set describe the protagonist: offer what they would plausibly
  do, and include the obvious thing they would do.
- Keep the protagonist readable as one life across a run, or make the
  incoherence matter.
- When the fiction has to end in loss, let finishing the game and the story's
  outcome come apart, and signal early that the loss is coming.
- Where you take control away, make the taking part of the meaning.
- Spend effort on joining story to play before polishing story prose.

### Instrument side

- **Theme vs touched variables.** For each scene, compare the theme the brief
  states with the state variables its choices actually write and read.
- **Incentive vs framing.** For each morally framed choice, compare the
  mechanical payoff of each option with its framing; separate gaps the text
  acknowledges from gaps it ignores.
- **Proxy divergence.** Compare the score-optimal or reward-optimal path (by
  search or a simulated optimiser) with the path the design intends.
- **Character consistency.** Have readers describe the protagonist from one
  run's choices and again from its narration; mismatches mark dissonance.
- **Integration mentions.** Code house free-text reports for remarks that
  connect or disconnect story and play.
