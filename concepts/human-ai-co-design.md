---
title: Human-AI co-design
type: concept
status: draft
domains: [llm-authorship, process]
feeds: [handbook, instruments]
evidence: empirical
tags: [co-creativity, design-assistant, ownership, project-memory, uptake-ledger, direction]
sources: ["[[sources/panchanadikar-freeman-2026-indie-teammate]]", "[[sources/li-2026-autobg]]", "[[sources/anderson-2024-homogenization-creative-ideation]]", "[[sources/gallotta-2024-llms-and-games-survey]]", "[[sources/sun-2025-drama-llama]]"]
created: 2026-10-08
updated: 2026-10-08
---

# Human-AI co-design

## Definition

How game designers work with, direct and limit AI collaborators: which roles
they welcome, which they refuse, and what a collaborator has to do to keep the
work theirs. For this vault the question is concrete: what makes the Game
Author useful to Colin rather than a rival author.

## Origin

HCI and games research on design assistants and creativity support, recently
on generative AI in teams ([[lit/freeman-guo-and-clemson-hci-games]];
[[lit/kreminski-max-and-collaborators]];
[[lit/yannakakis-liapis-and-malta-institute-of-digital-games]]).

## Claims

### What designers say AI lacks

- [E] Indie developers doubt AI as a teammate because it has no creative
  judgement of its own
  ([[sources/panchanadikar-freeman-2026-indie-teammate|Panchanadikar & Freeman 2026]], p. 6).
- [E] It cannot track a project's evolving goals, correct itself, or understand
  the context behind creative decisions (same, p. 6).
- [E] Its output drifts from a team's shared vision, evolving aesthetic and
  in-house vocabulary (same, p. 7).

### What they want instead

- [E] AI as background infrastructure: tracking discussions and to-dos,
  surfacing mismatched expectations between collaborators (same, pp. 8–9).
- [E] AI as an early-ideation catalyst fitted to the team, with humans refining
  (same, p. 9), and as a helper for repetitive technical labour so humans keep
  the design work (pp. 9–10).
- [T] The authors recommend AI built as embedded infrastructure that sustains a
  team's goals and language, not as an autonomous creative agent, and helping
  humans avoid over-trusting generated work (same, pp. 11–12).

### What the studies show working

- [E] Guided ideation dialogue eased blank-page anxiety for 19 of 30 designers,
  and a structured critic surfaced flaws 24 of 30 said they would have missed
  ([[sources/li-2026-autobg|Li et al. 2026b]], p. 8).
- [E] LLM-assisted ideation produced more and more detailed ideas, with lower
  felt responsibility for them
  ([[sources/anderson-2024-homogenization-creative-ideation|Anderson et al. 2024]], p. 1).
- [E] Experienced IF authors learned natural-language storylet authoring quickly,
  but spent attention keeping triggers consistent
  ([[sources/sun-2025-drama-llama|Sun et al. 2025]], pp. 4, 6).
- [T] In co-creation the designer stays responsible for curating output and for
  deciding when the work is finished; an LLM colleague to bounce ideas off was
  beyond the 2024 state of the art
  ([[sources/gallotta-2024-llms-and-games-survey|Gallotta et al. 2024]], p. 9).
- [E] (cited study) Players found LLM-suggested game features less compelling than
  human-designed ones, though designers valued them as a fresh perspective
  (same, p. 9).

## Contradictions

> [!contradiction] Autonomous studio versus background helper
> Studio mode builds a designer that produces whole games from a pitch
> ([[studio/studio-mode-architecture]]). The designers Panchanadikar and Freeman
> interviewed want AI in the background, not the creative foreground. The
> vault's project layer is the bridge: the Author proposes, Colin decides, and
> the brief, direction log, decisions and uptake ledger record it (CLAUDE.md
> §6). Studio mode measures the Author's capability; projects are where it
> works under direction.

> [!contradiction] More output, less ownership
> Assistance raises volume and detail while lowering felt responsibility
> (Anderson et al., p. 1). An Author that drafts fast can quietly take
> decisions away from the director.

> [!studio] What the workshop learned about memory
> In the witness loop, a director that remembered past sessions did worse under
> a problem frame than a fresh one on better machinery: the machinery learns,
> the seat should not ([[studio/lessons-from-the-witness-loop]], §7). Project
> memory is therefore facts and decisions, not a running transcript. Colin's
> own questions to the instruments ("why is the house flat?") forced two house
> rebuilds (§5): the director is also the best auditor.

## Related

[[concepts/intent-elicitation]] · [[concepts/homogenisation-and-house-style]] ·
[[concepts/agentic-design-pipelines]] · [[concepts/direction-and-stakeholders]] ·
[[concepts/design-process-and-approaches]] · [[concepts/design-vision-and-framing]] ·
[[studio/workshop-direction-process]]

## Use

### Author side

- Hold the project's memory and its vocabulary: the director's terms, pillars
  and past decisions, and use them in your own proposals.
- When a new proposal contradicts an earlier decision, say so and ask, rather
  than quietly overriding it.
- Offer options marked as options, each with what it would cost and what it
  would give; hand the decision back.
- Do the bookkeeping thoroughly (wiring, consistency, the state table, the
  promise list) so the director's attention goes to design.
- Leave the judgement that a piece is finished to the director.

### Instrument side

- Uptake ledger: share of suggestions accepted, and coded reasons for declines
  (off-vision, wrong vocabulary, contradicts a decision, too much at once).
- Vocabulary drift: how often the Author substitutes its own terms for the
  brief's and direction log's.
- Decision-return rate: proposals made as options versus decisions taken
  silently.
