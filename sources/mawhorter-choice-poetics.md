---
title: "Mawhorter et al. (2014, 2018): Choice poetics"
type: source
status: draft
domains: [choice, narrative, evaluation, llm-authorship]
evidence: theoretical
tags: [choice-poetics, choice-structure, choice-idioms, modes-of-engagement, agency, influence, regret, dilemma, false-choice, prospective-retrospective]
sources: []
citation: "Mawhorter, P., Mateas, M., Wardrip-Fruin, N., & Jhala, A. (2014). Towards a theory of choice poetics. In Proceedings of the 9th International Conference on the Foundations of Digital Games (FDG 2014). Society for the Advancement of the Science of Digital Games. ; Mawhorter, P., Zegura, C., Gray, A., Jhala, A., Mateas, M., & Wardrip-Fruin, N. (2018). Choice poetics by example. Arts, 7(3), 47. https://doi.org/10.3390/arts7030047"
citation_note: "2014 venue confirmed from search metadata and the paper itself. 2018: the author PDF read is the accepted manuscript with a placeholder header ('Arts 2018, 7, 1'); volume/issue/article number 7(3), 47 and the DOI are from memory and could not be confirmed (publisher page returned 403). Verify before promoting."
url: https://cs.wellesley.edu/~pmwh/research/papers/towards-choice-poetics-fdg-2014.pdf
raw_artifact: raw/web/mawhorter-choice-poetics.md
license: "2014 not stated; 2018 MDPI open access (licence not confirmed on publisher page)"
created: 2026-10-08
updated: 2026-10-08
---

# Mawhorter et al. (2014, 2018): Choice poetics

**Citation.** Mawhorter, Mateas, Wardrip-Fruin & Jhala (2014), *Towards a theory of choice poetics*, FDG 2014; Mawhorter, Zegura, Gray, Jhala, Mateas & Wardrip-Fruin (2018), *Choice poetics by example*, *Arts*. See `citation_note`.

> [!note] Page numbers
> 2014: PDF pages 1–8 (no printed numbers). 2018: the manuscript's "N of 16" numbering.

## Summary

Choice poetics is a formalist theory of how a narrative choice affects the person making it, developed at UC Santa Cruz partly so that a computer could generate choices with intended effects. The 2014 paper defines a choice structure as **framing** (what precedes the options), **options** and **outcomes**, and sets out three research lines: the player's **modes of engagement** (avatar, role, power, exploratory, analytical, critical play), recurring **choice idioms** (dilemma, false choice, blind choice, flavor choice, delayed effect, dead-end, puzzle choice, unchoice), and **dimensions of experience** that choices shape (agency, influence, autonomy, identification, transportation, absorption, responsibility, regret). The 2018 paper turns this into a four-step hand method (goal, likelihood, prospective and retrospective analysis) and applies it to *Undertale* and *Papers, Please*, showing how outcome uncertainty can turn a dilemma into a push toward complicity.

## Key claims

1. **A choice is framing + options + outcomes.** Framing and option text together create expectations; outcomes are what is then shown (2014, p. 1). [T]
2. **Effect depends on mode of engagement.** The same choice lands differently for avatar, role, power, exploratory, analytical or critical play, and for diegetic vs extra-diegetic motives; an illusion of choice may hold for linear, uncritical play and break under exploratory or analytical play (2014, pp. 3–4). [T]
3. **Choice idioms are micro-theories.** Named patterns (dilemma, false choice, blind choice, flavor choice, delayed effect, dead-end, puzzle choice, unchoice) each tend to produce a typical effect (2014, pp. 4–5). [T]
4. **False and blind choices can be thematic tools.** A choice whose options converge can express a protagonist's lack of control; a blind choice can express being lost. They are not only cost-saving tricks (2014, p. 5). [T]
5. **Delayed effects say what matters.** A choice whose consequences surface late can feel more important in hindsight, and is a focus for regret, though critics often advise against them because they can frustrate (2014, p. 5). [T]
6. **Agency is not influence.** Agency needs informed control: framing that lets the player predict outcomes. Influence is the raw power to change outcomes, which can exist without foresight. Genre conventions let games fake influence (2014, p. 6). [T]
7. **Responsibility and regret are choice-specific emotions.** Regret needs a known alternative; showing what the other branch held can sharpen it (2014, pp. 6–7). [T]
8. **Practical upshot (their own summary).** For role-play, make choices internal (character actions and attitudes rather than stats), use hard-from-the-character's-view dilemmas, and let outcomes depend on the player's constructed persona (2014, p. 7). [T]
9. **Four-step analysis.** Model player goals; list outcomes each option suggests and their likelihood; label prospective impressions (advances/hinders for likely outcomes, enables/threatens for uncertain ones); then label retrospective impressions after actual outcomes and compare (2018, pp. 1–2). [T]
10. **Same choice, different players.** *Undertale*'s fight/spare choice pushes a power-player model toward fighting and a story-player model toward sparing; adding a sacrifice to an option can deepen attachment to it (2018, pp. 5–9). [T]
11. **Uncertainty manufactures complicity.** In *Papers, Please*, doubt about an applicant's honesty removes the "advances" from approving while leaving denial unhindered, so a true moral dilemma becomes a lopsided choice; withholding later outcomes keeps the unease alive (2018, pp. 10–13). [T]
12. **Explicit assumptions make analysis testable.** Because player goals are stated, disagreements can be traced and alternative models run (2018, pp. 11, 13). [T]

## Methods and limits

- Theory plus worked close readings by the authors; no player data in either paper. The 2018 conclusions match earlier critics' readings, which they take as a sanity check, not as validation.
- Focus on explicit, discrete, protagonist-action choices; continuous and implicit choices are set aside (2014, pp. 1–2, 4).
- Player models are idealised; real players mix modes.

## What this gives the Game Author

- **Write every choice as framing, options, outcomes.** Draft the framing as deliberately as the options: it is what lets the player form expectations.
- **Name the idiom you intend.** Dilemma, flavor, delayed effect, blind, false, unchoice: decide which you are writing and what feeling it is for.
- **Use convergence on purpose.** When options lead to the same place, let that convergence say something (helplessness, fate), or make the difference live in how the text answers.
- **Design for more than one kind of player.** For key choices, ask how a player chasing power, one role-playing a character, and one exploring would each read it; make sure each option serves some goal.
- **Control uncertainty as a dial.** Clarity yields agency; withheld information can create unease, complicity or regret. Choose which, per choice.
- **Seed regret deliberately.** If regret is the goal, let the player later glimpse what the other option would have led to.

## Instrument implications

(Kept separate from the guidance above.)
- **Prospective/retrospective gap:** for each choice, have readers (human or model) predict outcomes per option from framing alone, then compare with actual outcomes. Large gaps mark blind or surprising choices, intended or not.
- **Option × goal label tables:** under two or more explicit player models, label each option advances/hinders/enables/threatens; a column with no positive labels in any model is a dominated option.
- **Idiom census:** tag choices by idiom and compare the distribution with the brief's intent.
- **Mode sensitivity:** run simulated players with different goal sets and check whether choices separate them as designed.

## Feeds

- [[concepts/choice-poetics]] (primary)
- [[concepts/meaningful-choice]], [[concepts/false-choice]], [[concepts/agency]]
- [[concepts/player-intention]] (informed control)
- [[concepts/player-types-and-personas]] (modes of engagement)
- [[concepts/llm-playtesters]] (the method was built for generation and simulated analysis)
- [[lit/mawhorter-peter]], [[lit/wardrip-fruin-noah]], [[lit/mateas-michael]]
