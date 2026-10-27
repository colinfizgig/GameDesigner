---
title: "MDA: A Formal Approach to Game Design and Game Research (Hunicke, LeBlanc & Zubek, 2004)"
type: source
status: draft
domains: [mechanics, systems, aesthetics, process, evaluation]
evidence: theoretical
tags: [mda, aesthetics, dynamics, mechanics, feedback-loops, tuning, game-ai, practitioner-framework]
sources: []
citation: "Hunicke, R., LeBlanc, M., & Zubek, R. (2004). MDA: A formal approach to game design and game research. In Proceedings of the AAAI Workshop on Challenges in Game AI (pp. 1–5). AAAI Press."
doi: ""
url: ""
raw_artifact: [raw/papers/mda-framework.pdf, raw/text/mda-framework.txt]
license: "unknown; private study copy"
created: 2026-10-08
updated: 2026-10-08
---

# MDA: A Formal Approach to Game Design and Game Research

**Citation.** Hunicke, R., LeBlanc, M., & Zubek, R. (2004). MDA: A formal approach to game design and game research. In *Proceedings of the AAAI Workshop on Challenges in Game AI* (pp. 1–5). AAAI Press.

> Venue note: the PDF carries no venue or page line. The venue is taken from Deterding et al. (2011, ref. 36) and common citation practice; verify against the AAAI technical report if it matters. **Page numbers below are PDF pages 1–5** (the paper prints no folios).

## Summary

MDA splits a game into three causally linked lenses: **Mechanics** (the rules and components, as data and algorithms), **Dynamics** (how those mechanics behave at run time when acted on by players and by each other) and **Aesthetics** (the emotional responses the system is meant to evoke in the player). The designer works M → D → A; the player meets the game the other way round, A → D → M, feeling the tone first and only later reaching the rules. The paper offers an eight-term aesthetic vocabulary to replace the vague word "fun", shows how aesthetic, dynamic and mechanical "models" can be used to diagnose problems (its running example is Monopoly's runaway-leader feedback loop and how to fix it), treats tuning as iterative refinement guided by those models, and closes with a three-pass worked example in which changing the target audience and aesthetic goals of a hide-and-seek "babysitter" game cascades into different dynamics, mechanics and AI requirements. Its central stance is that a game is an artifact whose content is its behaviour, so components (AI included) cannot be judged apart from the system and the experience they produce. The paper is short, practitioner-derived (the GDC Game Design and Tuning Workshop, 2001–2004) and argued by example rather than by study.

## Key claims

1. [T] Games differ from other entertainment products because their consumption is relatively unpredictable: the sequence of events and the outcome are unknown when the product ships (Hunicke et al., 2004, p. 2).
2. [T] Mechanics, dynamics and aesthetics are separate but causally linked lenses or views; the designer reasons from mechanics up to aesthetics, while the player meets aesthetics first, then observable dynamics, and only eventually operable mechanics (p. 2). Holding both perspectives shows how small changes cascade across layers and encourages experience-driven rather than feature-driven design (p. 2).
3. [T] Games are better understood as artifacts than as media: "the content of a game is its behavior" (Hunicke et al., 2004, p. 2), not the media it emits.
4. [P] "Fun" should be replaced by a more directed vocabulary, offered as an open (not exhaustive) list of eight aesthetics: Sensation (sense-pleasure), Fantasy (make-believe), Narrative (drama), Challenge (obstacle course), Fellowship (social framework), Discovery (uncharted territory), Expression (self-discovery), Submission (pastime) (p. 2). Each game pursues several of these in different proportions (e.g. Charades leans on Fellowship over Challenge), which explains why different games appeal to different players, or to one player at different times (pp. 2–3).
5. [P] Aesthetic goals imply required dynamics: competitive aesthetics need adversaries who all want to win and clear feedback about who is winning; a player who cannot see a win condition, or believes they cannot win, disengages (p. 3).
6. [P] Specific dynamics produce specific aesthetics: time pressure and opponent play make Challenge; shared team information and goals hard to achieve alone foster Fellowship; systems for building, earning and customising foster Expression; rising tension, release and denouement produce dramatic tension (p. 3).
7. [T] Dynamic models predict play: a probability model of two six-sided dice predicts how long Monopoly takes; feedback-system models (thermostat as negative feedback; Monopoly's rich-get-richer loop as positive feedback) show how states propagate. In Monopoly the widening gap leaves only one or a few players invested, and dramatic tension and agency are lost (p. 3).
8. [P] Fixes operate at the mechanic layer in service of an aesthetic goal: subsidies for trailing players, taxes on leaders, or time-pressure mechanics that shorten the game; departing from realism is acceptable because reality is not always fun (pp. 3–4). Card-game mechanics (shuffling, trick-taking, betting) give rise to dynamics such as bluffing; shooter mechanics give rise to camping and sniping (p. 4).
9. [P] Tuning is iterative refinement of values (penalties, rates, thresholds) by playtesting, and the aesthetic vocabulary lets designers state goals and measure progress; a fix that demands complex calculation can defeat the player's ability to track their standing and so undercut investment (p. 4).
10. [T] There are no "AI mechanics" as such: agent intelligence or coherence comes from the interaction of AI logic with gameplay logic, and a change in aesthetic target (exploration for young children; narrative and challenge for older players; fantasy and near-submission challenge for a stealth game) can require entirely new navigation, reasoning and coordination systems (pp. 4–5).

## Methods and limits

- **Method:** a position paper distilled from a long-running GDC workshop; argued through worked examples (Charades, Quake, The Sims, Final Fantasy, Monopoly, a babysitter tag game). No empirical study, no player data. Evidence on this page is therefore [T] or [P].
- **Date and genre bias:** 2004; examples skew toward digital action games and classic board games. Narrative and choice-based games appear only as the "Narrative" aesthetic and as plot "levels" in the babysitter example.
- **Internal looseness:** "mechanics" is defined twice, once as components at the level of data and algorithms (p. 2) and once as actions, behaviours and control mechanisms afforded to the player (p. 3). The eight aesthetics are explicitly non-exhaustive and are glossed in a few words each; the paper gives no method for assigning them.
- **Known critiques (from elsewhere, to check when those sources are ingested):** the framework is often read as too mechanics-first for narrative and expressive work, and the aesthetics list has no empirical grounding. Neither critique appears in this paper.

## What this gives the Game Author

- **Start from named aesthetic targets, ranked.** Before proposing features, name the two to four aesthetics the piece serves, in priority order, then derive the dynamics that would produce them, then scope the smallest set of mechanics that yields those dynamics. For choice-based IF the usual leads are Narrative, Fantasy, Discovery and Expression; Challenge is optional; Submission (a pastime, a comfortable rhythm) is a legitimate target, not a failure.
- **Write from both ends.** The player arrives through tone and learns the rules last. In IF, that means the state model (variables, flags, checks) must surface as observable consequences the player can read back to their choices; otherwise the mechanic layer exists only for the author.
- **Treat dramatic tension as a dynamic, not as prose.** Rising tension, release and denouement come from how the system moves (resource pressure, clocks, narrowing options), so design the curve in the rules as well as in the text.
- **Map feedback loops in any accumulating system.** For card and board games, find where advantage compounds and decide whether a runaway leader serves the aesthetic; if it does not, add a counter-pressure (catch-up, cost on leaders, a clock). For IF with stats or relationship scores, check whether early choices snowball into paths where later choices no longer matter.
- **Model the randomness.** Use distributions (dice, deck composition, draw odds) to predict game length and pacing before playtesting.
- **Keep the fix legible.** A balancing rule the player cannot track erodes their sense of where they stand; prefer corrections the player can see and reason about.
- **Fidelity is negotiable.** When modelling a real practice or a weird premise, depart from realism where realism kills the target aesthetic, and say so.
- **NPCs and AI agents have no value in vacuo.** Design companion and antagonist behaviour from the aesthetic target down (what should the player feel when this agent acts?), and expect a change of audience or tone to require new agent behaviour, not just new text.

## Instrument implications

Kept separate from the guidance above (Goodhart wall). Measurement ideas only.

- **Intended-versus-experienced aesthetics:** record the designer's ranked aesthetic targets before play, collect player (or simulated-player) reports against the same eight terms after play, and measure the gap.
- **Log-based dynamics:** in mechanical games, trace the leader-to-last gap across turns, comeback frequency and game-length distribution, and compare them with the dice or deck model's prediction. In IF, trace how quickly the set of reachable endings collapses after early choices.
- **Legibility probes:** at checkpoints, ask whether the player can state their standing or the likely effect of a choice; failures indicate a mechanic the player cannot track.
- **Cascade checks:** after a single mechanic change, re-measure several aesthetics, not just the targeted one, since MDA predicts cross-layer effects.
- Noise: the eight aesthetics are coarse and overlapping; self-report against them will be noisy and order-sensitive.

## Feeds

- [[frameworks/mda]]
- [[concepts/aesthetics-of-play]]
- [[concepts/designer-and-player-perspectives]]
- [[concepts/games-as-artifacts]]
- [[concepts/emergent-dynamics]]
- [[concepts/feedback-loops]]
- [[concepts/feedback-and-legibility]]
- [[concepts/pacing-and-intensity]]
- [[concepts/challenge-and-difficulty]]
- [[concepts/social-play]]
- [[concepts/fun]]
- [[concepts/iterative-design]]
- [[concepts/design-process-and-approaches]]
- [[concepts/agency]]
- [[concepts/player-types-and-personas]]
- [[concepts/ai-as-gameplay-component]]
- [[lit/hunicke-robin]] · [[lit/leblanc-marc]]
- Cited by [[sources/deterding-2011-defining-gamification]] as a "game model" level element and for the designer/player split.
