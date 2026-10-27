---
title: "The 'interesting decisions' debate: Meier via Johnson (2009), Pierce (2011), Compton (2019)"
type: source
status: stub
domains: [choice, mechanics, systems]
evidence: practitioner
tags: [interesting-decisions, sid-meier, bateman, dominant-strategy, analysis-paralysis, consequence, predictability]
sources: []
citation: "Johnson, S. (2009, May 5). Analysis: Sid Meier's key design lessons. Game Developer. https://www.gamedeveloper.com/game-platforms/analysis-sid-meier-s-key-design-lessons ; Pierce, S. (2011, September 25). All games are about choices. Game Developer. https://www.gamedeveloper.com/design/all-games-are-about-choices ; Compton, C. (2019, November 18). Designing interesting decisions in games (and when not to). Game Developer. https://www.gamedeveloper.com/design/designing-interesting-decisions-in-games-and-when-not-to-"
url: https://www.gamedeveloper.com/design/designing-interesting-decisions-in-games-and-when-not-to-
raw_artifact: raw/web/interesting-decisions-debate.md
license: not stated (concepts only)
created: 2026-10-08
updated: 2026-10-08
---

# The "interesting decisions" debate (secondary accounts)

**Citation.** Johnson (2009), Pierce (2011), Compton (2019), all on Game Developer (formerly Gamasutra).

> [!warning] Secondhand for Meier and Bateman
> Sid Meier's GDC 2012 talk "Interesting Decisions" and Chris Bateman's critique were not opened. Their positions are known here only through these three articles. Keep this page at `stub` until a primary is read (Meier's talk on GDC Vault; Bateman's post on Only a Game / ihobo; or Meier's 2020 memoir).

## Summary

Sid Meier's maxim that a game is a series of interesting decisions is the most quoted line in game design, and a contested one. Soren Johnson's 2009 distillation of Meier's lessons ties meaningful choice to two conditions: consequence, and the player's understanding of the system (hidden rules take the fun away from the player). Chris Bateman's objection, reported by Shay Pierce, is that whole genres (rhythm-action) contain no decisions in the usual sense; Pierce's reply widens "decision" to fast, partly unconscious micro-choices, making all challenge-based play decision-making at different time scales. Caleb Compton's 2019 piece gives a usable checklist (consequence, predictability, no dominant option) and adds when *not* to offer choices. For the Author, this is the games-in-general backdrop to the IF-specific sources on choice.

## Key claims

1. **The player should have the fun.** Meaningful choice needs consequence *and* comprehension; opaque systems rob the player of agency (Johnson, 2009, lesson 4). [P]
2. **Make bold changes when tuning.** Double or halve a value rather than nudging it, to explore the design space quickly (Johnson, 2009, lesson 1). [P]
3. **Competing modes can undermine each other.** Two strong but separate activities can distract from each other (*Covert Action*) (Johnson, 2009, lesson 2). [P]
4. **Bateman's objection: not every game is decisions.** Rhythm-action games are offered as counterexamples (Pierce, 2011, reporting Bateman). [P, secondhand]
5. **Reply: decisions run at many time scales.** Strategic choices and reflexive micro-choices share a structure; challenge-based games all test decision-making (Pierce, 2011). [P]
6. **An interesting decision has three marks.** Its consequences matter, the player can foresee outcomes well enough to reason, and no option is obviously best (Compton, 2019). [P]
7. **Sometimes don't offer the choice.** Too many options cause analysis paralysis and lower satisfaction; dominated options add friction without interest (Compton, 2019). [P]

## Methods and limits

- Three opinion pieces; two report others' views. No data.
- Mostly about strategy and action games; transfer to narrative choice is by analogy.

> [!contradiction] Must every choice have consequences?
> Compton (2019) and Johnson's Meier (2009) make consequence a condition of an interesting decision; Ingold ([[sources/inkle-ingold-choice-and-ink]]) and Choice of Games' fake/flavor choices ([[sources/choice-of-games-design-articles]]) value choices for engagement and expression without consequence. The two camps partly talk past each other: one is about strategic decisions, the other about narrative expression.

## What this gives the Game Author

- **For strategic choices, check the three marks.** Consequence that matters, enough foresight to reason, no dominant option.
- **Let the player see the rules they are choosing under.** If a stat or relationship decides an outcome, make its role legible enough to plan around.
- **Keep the menu small.** Two to four strong options beat many weak ones.
- **Remove dominated options.** If an option is never right, cut or rewrite it.
- **Not every choice is strategic.** Label which choices are decisions to be reasoned about and which are expressions; hold each to its own standard.

## Instrument implications

(Kept separate from the guidance above.)
- **Dominated-option detection:** in simulation, find options never better than an alternative under any modelled goal.
- **Option count distribution:** options per choice; flag menus beyond what the brief allows.
- **Predictability probe:** pre-choice prediction vs actual outcome (shared with choice poetics).

## Feeds

- [[concepts/interesting-decisions]] (primary)
- [[concepts/meaningful-choice]]
- [[concepts/feedback-and-legibility]]
- [[lit/meier-sid]], [[lit/bateman-chris]]
