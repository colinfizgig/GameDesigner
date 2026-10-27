---
title: "Fendt et al. (2012): Achieving the illusion of agency"
type: source
status: draft
domains: [choice, narrative, evaluation]
evidence: empirical
tags: [agency, illusion-of-choice, acknowledgement, branching, experiment, likert, murray]
sources: []
citation: "Fendt, M. W., Harrison, B., Ware, S. G., Cardona-Rivera, R. E., & Roberts, D. L. (2012). Achieving the illusion of agency. In D. Oyarzun, F. Peinado, R. M. Young, A. Elizalde, & G. Méndez (Eds.), Interactive storytelling: ICIDS 2012 (pp. 114–125). Springer."
citation_note: "Page range 114–125 and venue corroborated by the reference list in Mawhorter et al. (2014). Editors and LNCS volume (7648) are from memory; verify."
url: https://www.cs.uky.edu/~sgware/reading/papers/fendt2012achieving.pdf
raw_artifact: raw/web/fendt-2012-illusion-of-agency.md
license: not stated (author copy; private study)
created: 2026-10-08
updated: 2026-10-08
---

# Fendt et al. (2012): Achieving the illusion of agency

**Citation.** Fendt, Harrison, Ware, Cardona-Rivera & Roberts (2012), ICIDS 2012, pp. 114–125.

> [!note] Page numbers
> Cited by PDF page (1–12) of the author copy; printed page = PDF page + 113.

## Summary

An early controlled test of the "illusion of choice". The authors wrote a short text adventure with six two-way decisions and ran three versions online: a branching version (two real branch points, with later callbacks), a linear version where every choice gets its own immediate acknowledgement in the text, and a linear version with a generic, minimal response. Players then rated their sense of agency on Likert items built from Murray's definition. The branching version beat the minimal-feedback version on every story-level item. Against the acknowledging linear version, branching won on only one item: whether the story *would have been different* had they chosen otherwise. The authors read this as moderate support for replacing much branching with acknowledgement, while conceding that players still sensed the difference in counterfactual impact.

## Key claims

1. **Authoring burden motivates the question.** Branching multiplies content most players never see; the study asks whether acknowledgement can stand in for divergence (p. 1). [E]
2. **Design.** Three versions of one story, six binary choices; non-branching versions cut from the most-played branch to control content; between-subjects online study (pp. 3–4, 7–8). [E]
3. **Measures.** Five-point Likert items on meaningfulness, importance to progression, seeing results, counterfactual difference and control, story-level and per-choice (p. 5). [E]
4. **Branching beats silence.** Branching scored higher than minimal-feedback linear on all story-level items (p. 9, Table 2). [E]
5. **Acknowledgement closes most of the gap.** Branching vs acknowledging-linear: no significant difference on most items (p. 10). [E]
6. **But not the counterfactual.** Players in the branching version felt more strongly that a different choice would have changed the story (p ≈ .03), and marginally more in control (p ≈ .08) (pp. 9–10). [E]
7. **Acknowledgement alone did not clearly beat silence.** Acknowledging-linear exceeded minimal-feedback on only one item (importance to progression), so the second hypothesis failed (p. 10). [E]
8. **Stakes and distinctness drive felt agency.** Choices that seemed riskier, moral, or that offered visibly different paths drew more agency in every version; "two means to the same end" drew less (p. 10). [E, exploratory]
9. **Framing primes belief in consequence.** Calling it a choose-your-own-adventure likely led players to assume their choices mattered (p. 11, stated limitation). [S]

## Methods and limits

- Snowball online sample (52 / 54 / 44 analysed; men over-represented in the linear conditions); a short, light fantasy story; six choices; self-report only.
- Many pairwise tests without correction; effects are modest.
- Only immediate acknowledgement was tested in the linear version; delayed callbacks existed only in the branching version, which confounds "branching" with "remembered later".
- 2012 study; it predates the wider "meaningful choice" literature, but later work (Iten et al. 2017/2018) points the same way on stakes.

## What this gives the Game Author

- **Always answer the choice in the text.** Even a choice that leads to the same next scene should get its own immediate, specific response.
- **Spend real divergence where players will feel the counterfactual.** Players can tell when nothing would have been different; reserve true branches for choices where that matters most.
- **Call back to choices later.** Remembering a choice in a later scene was part of what the branching version had; use read counts and variables to echo earlier choices.
- **Make options distinct in kind.** Two routes to the same end feel like little agency; give options different stakes, values or risks.
- **Mind the genre promise.** If the work presents itself as consequential, players will assume consequence; keep that promise where it counts.

## Instrument implications

(Kept separate from the guidance above.)
- **Counterfactual item:** the cleanest discriminating question in this study was whether the player believes a different choice would have changed the story; it is a candidate playtest item.
- **Acknowledgement vs divergence coding:** classify each choice as silent, acknowledged, callback-later, or branching; relate the mix to player reports.
- **Stakes rating:** have readers rate each choice's perceived stakes; test whether high-stakes choices are the ones that branch.

## Feeds

- [[concepts/false-choice]] (primary: illusion of choice evidence)
- [[concepts/agency]], [[concepts/meaningful-choice]]
- [[concepts/feedback-and-legibility]] (acknowledgement)
- [[concepts/branching-structure]] (delayed callbacks)
- [[lit/cardona-rivera-rogelio]]
