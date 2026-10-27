---
title: "f008: The harvest batch — the Director, the stance, and version 2 of the team"
type: fold
status: applied
target: both
batch: true
grounding: ["[[concepts/multiple-solutions-and-systemic-design]]", "[[concepts/design-vision-and-framing]]", "[[concepts/core-toy-first]]", "[[concepts/affordances-and-signposting]]", "[[concepts/held-open-ambiguity]]", "[[concepts/time-loops]]", "[[concepts/homogenisation-and-house-style]]", "[[concepts/human-ai-co-design]]", "[[concepts/playtesting]]", "[[concepts/generate-and-test]]", "[[concepts/iterative-design]]", "[[sources/smith-2001-future-of-game-design]]", "[[sources/cameron-2015-outer-wilds-road-to-igf]]", "[[sources/sexy-brutale-design-interviews]]", "[[sources/ambinder-2009-valve-playtesting]]"]
predicts: "Colin's corrections stop recurring by theme; whole-game laws stop arriving after S1; no ledger is left pending; the critic covers every version; the held-out game reaches acceptance in fewer riff rounds than Out of Bounds did at version 1"
created: 2026-10-26
updated: 2026-10-26
---

# f008: The harvest batch

**A declared batch** (Colin, 2026-10-26: "One batch now then one at a time after that"). This fold bundles everything
learned from Out of Bounds into one step: the team goes from version 1 to version 2, and the Director and the
stance are added. Because the changes go in together, no single one can be credited with what moves; that cost is
accepted and recorded here. From f009 on, one fold at a time.

Built from [[synthesis/out-of-bounds-process-retrospective]] (phase 1) and two grounding passes (phase 2; notes in
`_staging/grounding-C.md` until this fold is accepted). The plan is [[outputs/ratchet-plan-2026-10]].

## The change

| Id | Change | Where | From |
|---|---|---|---|
| B1 | **The Director**, a new author-side skin that runs the team: stage plans, method order, convergence reading, asking Colin, and the ledgers as part of done | `authoring/skins/director.md` | R1-R13 |
| B2 | **Stances**, the Director's design taste as weighted leanings, chosen per project; the first stance is read off Colin's Out of Bounds rulings | `authoring/stances/` | the plan; question A |
| B3 | **The pitch-setter**, a new sealed instrument-side skin that writes held-out pitches | `authoring/skins/pitch-setter.md` | question B |
| B4 | **One world law, written as a ledger** (what animates what, what resets, what survives, who writes and reads each fact); a playtest fix still passes the law; the text and the system agree; every key is reachable before its lock | lead-designer, world-builder, puzzle-smith, writer, technical-designer | C2 + f002 |
| B5 | **Verbs before theme;** each help built on an obstacle to work out; the fiction's verbs carried out in play, and an action offered only at its thing | puzzle-smith, lead-designer, interviewer, technical-designer | C3 |
| B6 | **Held questions declared at S1,** before any cause is proposed for them; show what an act did in the world and leave its meaning to the player | lead-designer, world-builder, writer | C5 + f007 + f004's clause |
| B7 | **A genre convention is a default,** checked against the target experience before it is applied; a shortcut that betrays the target is made hollow; a natural wrong move is a recoverable setup | lead-designer, puzzle-smith | C6 |
| B8 | **Built from the player's knowledge and position** | puzzle-smith, writer, technical-designer | C7 |
| B9 | **Flag a hard feature, never substitute it** (technical-designer loads the direction loop) | technical-designer, lead-designer | C8 |
| B10 | **Load and enforce:** the frame's feeling as a test every element passes (world-builder loads the brief and iteration pages); every placement has an in-world cause (writer loads puzzles and spaces); a look from the player's camera before any 3D hand-off | world-builder, writer, technical-designer | C1, C4, C9 |
| B11 | **The skins made generic.** Out of Bounds's ball, portals, golf and desert vocabulary leave the skins and stage templates for the engine profile and the project brief | all craft skins; N, S1, S2 templates | the status review: "generic is untested" |
| B12 | **Stage changes:** a paper or toy gate before regions; a world-laws section in S1; a skeleton early in S2; a fixed test order per build; a named texture pass; an outside cold human at fixed points; convergence read for structure, taste put as questions | N, S1, S2, S4, riff | R1-R5, R8, R10, R11, R13 |
| B13 | **The critic** names, for each traced observation, the play check that would confirm it | `authoring/skins/critic.md` | R5 (instrument side) |

What stays out of the batch: f001 (merged in principle into B12's world laws and skeleton; it stays a repo fold),
f003 (doesn't bear), f005 (waits for the rethink's answer on the daily repeat), f006 (a low-priority candidate for
a later single fold; its best data point is that the kindness to refuse came from card players, not the Author).

## Grounding

Grades as marked on the vault pages. Most support is practitioner or theory; empirical support is thin and often
out of domain.

**Several pages are partly circular.** The following were written during Out of Bounds:
- [[concepts/time-loops]];
- [[concepts/work-and-routine-as-play]];
- [[handbook/loops-and-clockwork-worlds]];
- the direction loop's practice 10.

Only their outside sources count here.

| Id | Grounding |
|---|---|
| B1 | **The paper gate:** [[sources/cameron-2015-outer-wilds-road-to-igf]] [P], the structure on paper and as text first; [[concepts/playtesting]] [E] (Cormio p. 14), early prototypes check whether an idea is fun at all; [[sources/spector-2000-deus-ex-postmortem]] [P], a proto-mission. **Laws before detail:** [[concepts/design-vision-and-framing]] [E] (8 of 11 fix the whole first); [[sources/smith-2001-future-of-game-design]] [P]; [[sources/sexy-brutale-design-interviews]] [P], late schedule changes as surgery; [[concepts/tunnel-vision]] [E]. **Cheapest checks first:** [[concepts/generate-and-test]] [E]; [[sources/ambinder-2009-valve-playtesting]] [P], playtests are for fun, not bugs. **Independent judgements:** [[concepts/playtesting]] [P], anchoring in group Q&A; [[concepts/homogenisation-and-house-style]] [E], LLM answers overlap far more than people's, so seat agreement is partly a shared prior. **Records:** [[handbook/the-direction-loop]]; [[studio/workshop-direction-process]] (a live promise ledger, landed 11/14 to 18/18; studio record). **A human tests feel:** [[studio/integrity-rules-for-the-author]] rule 13 (studio record). **Asking:** [[concepts/intent-elicitation]]; [[concepts/human-ai-co-design]] [E]. |
| B2 | [[frameworks/mda]] and [[concepts/aesthetics-of-play]] (ranked aesthetics as a compass); [[concepts/design-vision-and-framing]] (pillars as yes or no tests); [[concepts/homogenisation-and-house-style]] [E] (a named element swapped moves output; asking for creativity doesn't), so leanings are concrete; studio rule 8 (absolutes in a psyche outrank the brief), so leanings carry weights and a rank |
| B3 | [[studio/lessons-from-the-witness-loop]] §2 (freeze before the first fold, hash manifest, probes without answers); [[studio/studio-mode-architecture]] Part F3; the pitch-set rules in [[outputs/author-build-plan]] §2.5 |
| B4 | [[concepts/multiple-solutions-and-systemic-design]] [P] (Smith 2001: special cases made the worst moments); [[concepts/designer-and-player-perspectives]] [P] (Church 1999: consistent rules let players plan); [[concepts/ludonarrative-fit]] [T] (Grabarczyk & Walther 2022, p. 11); [[concepts/consistency-and-state-errors]] [E, runtime only]; [[sources/xbox-wire-2021-pearce-forgotten-city]] [P] |
| B5 | [[concepts/core-toy-first]] [T]/[P]; [[frameworks/mechanics-as-verbs]]; [[concepts/narrative-game-mechanics]] [P] (Dubbelman 2016); [[concepts/puzzle-design]] [T] (a puzzle with no choices is a task); [[concepts/affordances-and-signposting]] [T] (a signal without a real affordance is false) |
| B6 | [[concepts/held-open-ambiguity]] [T]; [[concepts/over-explanation]] [P]/[E] (Chakrabarty 2024); [[concepts/lore-delivery]] [P]; the opposing case, [[concepts/the-reveal-and-explained-mode]] [P]/[T], is answered by declaring a mode per question |
| B7 | [[concepts/time-loops]] [P] (redoing as a cost versus redoing as the work: both camps); [[concepts/emergent-dynamics]] [T] (an exploit is a flaw when it betrays the target experience); [[concepts/challenge-and-difficulty]] [P] (failure as content); [[concepts/homogenisation-and-house-style]] [E] (models default to familiar patterns) |
| B8 | [[concepts/affordances-and-signposting]] [T] (design for what players perceive they can do); [[concepts/designer-and-player-perspectives]] [T]/[P]; [[concepts/environmental-storytelling]] [T] |
| B9 | [[concepts/human-ai-co-design]] [E] (AI drifts from a project's evolving goals); [[concepts/direction-and-stakeholders]]; [[concepts/design-constraints]] [E] (reconciled: propose a substitute, never apply one silently) |
| B10 | [[concepts/design-vision-and-framing]] [T]/[E]; [[concepts/escape-room-design]] [P] (ask why every element is here); [[concepts/the-eerie-and-the-weird]] [T]; [[concepts/compile-vs-correctness]] [E] (a draft that runs is not a game that works) |
| B11 | [[concepts/homogenisation-and-house-style]] [E] (a team tuned on one game repeats it); the generic goal in [[outputs/author-build-plan]] |
| B12 | as B1; plus [[sources/ambinder-2009-valve-playtesting]] [P] for observation order; [[concepts/iterative-design]] [E] for whole-project checks |
| B13 | [[concepts/iterative-design]] (contradiction box: a critic loop converged on text with nothing played) [E]; [[concepts/generate-and-test]] [E], test by play, not rereading |

**Gaps, for a research pass** (filled in part on 2026-10-26: 38 sources and 10 concept pages, gathered in [[synthesis/rethink-grounding-2026-10-26]]; the grounding of B1, B2, B4, B6 and B12 is now stronger, nothing found reverses a change, and Juul bounds B4 to what the player reads as world, as expected):
- Fullerton (prototyping, playtesting);
- Schell's lenses;
- Macklin & Sharp's design values, the nearest published analogue to a stance;
- Surowiecki and Lorenz et al. 2011 on independence;
- Kahneman et al., *Noise*;
- the walking skeleton;
- RITE and Kleenex testing;
- Juul, *Half-Real*, which bounds B4: players accept incoherence in abstract conventions;
- Tolkien on inner consistency;
- Ueda's design by subtraction;
- SceneCraft and Holodeck, on LLM agents checking 3D scenes by eye.

## Prediction (pre-registered)

These are the in-session signals. They are read on the rethink of Out of Bounds and on the held-out game. With one
game and no noise floor, read them as a direction, not a finding (repo rule 31).

1. **Recurrence.** Each of the retrospective's nine correction themes is corrected by Colin at most once per game.
   - Out of Bounds at version 1: emptiness 5 times, verbs 6, laws 4.
   - *Failure:* any theme corrected twice in one game.
2. **Laws arrive in S1.** No whole-game law is added after S1's acceptance without S1 being reopened on the record.
   - Out of Bounds: three addenda mid-S2.
   - *Failure:* a law found while detailing a region.
3. **Ledgers.** At each version's close, no direction-log response, uptake row or consult letter is left pending,
   and every verdict carries a rating.
   - Out of Bounds: 45, 41 and several unrated.
   - *Failure:* any pending at close.
4. **Critic coverage.** The critic runs on every version.
   - Out of Bounds: about half.
5. **A human plays.** An outside cold player plays the held-out game at least once before its S2 is accepted.
   - Out of Bounds: never.
6. **Rounds** (weakest, most confounded). The held-out game reaches N acceptance in at most 8 riff rounds and S1 in at
   most 12.
   - Out of Bounds: 16 and 24.

## Risks

- **Weight.** The Director adds process, and process can eat Colin's attention. Its own asking rules have to show
  in fewer questions, not more.
- **A house style.** The first stance is read off one game. Every game could come out like Out of Bounds. This is
  mitigated by contrasting stances, and by the pitch-setter working sealed from the stance.
- **The persona outranks the brief** (studio rule 8). This is mitigated by the stance's form: weights, a rank below
  the brief and direction, no absolutes, no biography.
- **Generic loses craft.** Moving golf and portal detail out of the skins could drop knowledge a 3D golf game
  needs. It goes to the engine profile and the project, not away.
- **Attribution.** Whatever moves can't be credited to one change.
- **The wall.** The Director schedules instruments. It must hold their questions, never their criteria, and it never
  sees the critic's track record or a panel's make-up.

## Outcome

Empty until the rethink and the held-out game have run.
