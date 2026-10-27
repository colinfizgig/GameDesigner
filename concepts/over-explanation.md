---
title: Over-explanation
type: concept
status: draft
domains: [narrative, llm-authorship, weird]
feeds: [handbook, instruments]
evidence: mixed
tags: [subtext, scene-and-summary, theme-statement, moralising, length, implication]
sources: ["[[sources/chakrabarty-2024-art-or-artifice]]", "[[sources/fein-2025-litbench]]", "[[sources/fendt-2012-illusion-of-agency]]"]
created: 2026-10-08
updated: 2026-10-08
---

# Over-explanation

## Definition

Stating what a scene should leave implied: spelling out its theme, drawing its
moral, turning subtext into text, summarising what has just been dramatised,
or using more words than the moment needs. It is the prose-level twin of
[[concepts/over-resolution]], which closes feelings too early; over-explanation
closes *meaning* too early.

## Origin

Named by working fiction writers as a craft failure; measured for LLM prose
through the expert-built creativity test of Chakrabarty et al. (2024)
([[frameworks/ttcw]]). No source measures it in games directly.

## Claims

- [P] Expert writers' criteria for good short fiction include a balance between
  dramatised scene and summary, and working on surface and subtext at once
  ([[sources/chakrabarty-2024-art-or-artifice|Chakrabarty et al. 2024]], pp. 6, 8).
- [P] Writers name forced theme statements and moralising conclusions among the
  failures they look for (same, p. 13).
- [E] LLM stories passed 9–30% of the experts' craft tests against 84.7% for
  professional stories, 3–10× fewer, with wide gaps on subtext and scene
  versus exposition (same, p. 2). Caveat: 2023-era models and short literary
  fiction.
- [E] Human preference data for stories favoured the longer story 65% of the
  time until rebalanced, and judges are known to favour length
  ([[sources/fein-2025-litbench|Fein et al. 2025]], pp. 1, 4): length is easily
  mistaken for quality, by people and by models.

## Contradictions

> [!contradiction] Acknowledge the choice versus leave it unsaid
> Interactive fiction asks for the opposite habit at the moment of choice.
> Answering each choice in the text kept felt agency close to true branching on
> most measures ([[sources/fendt-2012-illusion-of-agency|Fendt et al. 2012]],
> p. 10), and perceivable consequence is a core design value
> ([[concepts/feedback-and-legibility]]). The two fit if what is shown is the
> **consequence** (what happened, what changed in the world) and what is left
> unsaid is its **meaning** (what it says about the character, the theme, the
> lesson). Over-explanation is the second, not the first.

> [!contradiction] Evidence gap
> The evidence is from short literary fiction and 2023 models. No source
> measures over-explanation in games or IF. Treat it as a well-grounded craft
> hypothesis for the studio to measure.

> [!studio] G1 game sizes
> Sonnet d0 games ran 5.3K–11.6K words over 28–45 knots
> ([[studio/d0-baseline-findings]], §2). Words per knot is measurable today,
> and a length-controlled pairwise judge is required anyway
> ([[concepts/judge-reliability]]). Whether d0 prose over-explains is not yet
> measured.

## Related

[[concepts/over-resolution]] · [[concepts/dread-and-withholding]] ·
[[concepts/held-open-ambiguity]] · [[concepts/environmental-storytelling]] ·
[[concepts/feedback-and-legibility]] · [[concepts/the-eerie-and-the-weird]] ·
[[frameworks/ttcw]]

## Use

### Author side

- Dramatise, then stop. Show the moment and trust the player to read it.
- Make the consequence of a choice visible in the world; leave what it means
  to the player.
- Cut sentences that restate what the scene has already shown.
- Let a knot run as long as its moment needs and no longer; a shorter scene
  that lands beats a longer one that explains.
- Carry theme in what characters do and what the world remembers, not in what
  the narration says the story is about.

### Instrument side

- Probe for stated themes, morals and summary sentences that restate a just-
  dramatised beat.
- Scene-to-summary ratio per knot.
- Words per knot against a human-authored reference distribution for the form.
- Length reported and controlled in every pairwise comparison.
