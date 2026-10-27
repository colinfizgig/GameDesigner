---
title: "Grabarczyk & Walther (2022): Ludo-narrative dissonance revisited"
type: source
status: draft
domains: [narrative, mechanics, choice]
evidence: theoretical
tags: [ludonarrative-dissonance, hocking, bioshock, manhunt, stanley-parable, cognitive-dissonance, narrator-proxies]
sources: []
citation: "Grabarczyk, P., & Walther, B. K. (2022). A game of twisted shouting: Ludo-narrative dissonance revisited. Eludamos: Journal for Computer Game Culture, 13(1), 7–27. https://doi.org/10.7557/23.6506"
doi: 10.7557/23.6506
url: https://septentrio.uit.no/index.php/eludamos/article/download/6506/7162/27937
raw_artifact: raw/web/grabarczyk-walther-2022-ludonarrative-dissonance-revisited.md
license: CC BY 4.0
created: 2026-10-08
updated: 2026-10-08
---

# Grabarczyk & Walther (2022): Ludo-narrative dissonance revisited

**Citation.** Grabarczyk, P., & Walther, B. K. (2022). A game of twisted shouting: Ludo-narrative dissonance revisited. *Eludamos, 13*(1), 7–27.

> [!note] Page numbers and Hocking
> Cited by printed journal page (7–27). Hocking's 2007 blog post, the origin of the term, could not be opened (dead host; archive not fetchable). His argument appears here only through this article's summary (p. 9).

## Summary

A theory article that re-examines ludonarrative dissonance (LND), the clash between what a game's rules make the player do and what its story says. It restates Hocking's 2007 *BioShock* critique: the mechanics reward self-interest while the plot asks the player to help another, and the contradiction breaks the player's immersion. The authors then argue that the standard treatment of LND as a design bug is too narrow. They trace two causes (rules that contradict the story, and play that the story did not anticipate), review three developer remedies (total responsiveness, total control, or in-world "narrator proxies" that paper over the gap), and conclude that LND can be used deliberately, as a poetic device that makes players reflect, with *Manhunt* and *The Stanley Parable* as cases.

## Key claims

1. **Hocking's original point (as summarised).** *BioShock* endorses self-interest through play and selflessness through story; the conflict between what the player may do and why they are asked to do it pulls the player out (p. 9). [T, secondhand]
2. **Three readings of "dissonance".** Musical (no harmony), spatial (a gap that is both flaw and opening), conceptual (the player's account of their actions contradicts the narrated account) (pp. 9–10). [T]
3. **Players resolve it like cognitive dissonance.** Faced with the contradiction, players feel pressure to rationalise and repair the overall story (pp. 10–11). [T]
4. **Two causes.** The game forces or forbids actions in ways that contradict the narrative; or it permits transgressive play the narrative did not foresee, as players have done since parser games (p. 11). [T]
5. **Treating LND only as a bug narrows design.** It pushes designers toward the two easy exits, downplaying narrative or making it strictly linear (pp. 11–12). [T]
6. **Three remedies.** Fully responsive worlds (too much "life"), no player control (too much "story"), or masking through in-world narrator proxies such as phone calls, inner monologue and waypoints (pp. 14–15). [T]
7. **Masking cannot remove the root cause.** As long as the player identifies with one avatar, they must reconcile all its actions as one person's (p. 15). [T]
8. **LND as a poetic device.** Rather than eliminate the tension, designers can stage it, letting the clash between play and fiction carry meaning (pp. 18–20, Manhunt case; p. 20, Conclusion). [T]

## Methods and limits

- Conceptual analysis plus a case study; no player data. The authors concede the third remedy is a survey of common practice, not a taxonomy.
- Mostly about action and open-world games. For choice-based IF the "rules vs story" gap shows up as stats or option sets that contradict the character the text describes.

> [!contradiction] Flaw or device
> Hocking (2007, via p. 9) treats the dissonance as damaging to immersion; Grabarczyk & Walther (2022) argue it can be a deliberate poetic device. Kennedy's resource narrative ([[sources/failbetter-kennedy-qbn-resource-narrative]]) is the "fit" side: resources should run with the grain of the story.

## What this gives the Game Author

- **Check that the incentives and the story point the same way, unless you mean them not to.** If a choice is framed as noble, make sure the tracked state does not quietly reward the selfish option; if it does, decide that this is the point.
- **When you want dissonance, stage it.** Let the narrator or a character notice the gap between what the player did and what the protagonist claims; make the contradiction a subject.
- **Watch the options you offer.** Choice-based dissonance often comes from options a character would never take, or from missing options the character obviously would. Let the option set express the character.
- **Remember the avatar is one person.** Across a run, the player must be able to read the protagonist's choices as one coherent life, or the work should make the incoherence matter.

## Instrument implications

(Kept separate from the guidance above.)
- **Incentive-theme alignment:** for each choice framed in moral terms, compare the mechanical rewards of options with the framing; flag cases where the "virtuous" option is strictly worse and nothing in the text acknowledges it.
- **Character-consistency read:** have readers summarise the protagonist from one run's choices and from the narration; mismatches mark dissonance.
- **Acknowledged vs unacknowledged gaps:** distinguish dissonance the text comments on (intended) from dissonance it ignores.

## Feeds

- [[concepts/ludonarrative-fit]] (primary)
- [[concepts/narrative-game-mechanics]]
- [[concepts/player-character-identification]]
- [[concepts/meaningful-choice]]
- [[lit/hocking-clint]], [[lit/grabarczyk-pawel]]
