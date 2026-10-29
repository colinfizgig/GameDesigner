---
title: Judges (per-choice, whole-game, pairwise)
type: instrument
status: draft
domains: [evaluation, llm-authorship, choice, narrative]
operationalises: ["[[concepts/judge-reliability]]", "[[concepts/independence-of-judges]]", "[[concepts/meaningful-choice]]", "[[concepts/interesting-decisions]]", "[[concepts/player-intention]]", "[[concepts/ludonarrative-fit]]", "[[concepts/over-resolution]]", "[[concepts/over-explanation]]", "[[frameworks/ttcw]]", "[[frameworks/gameflow]]", "[[frameworks/play-and-hep-heuristics]]"]
studio_status: partial
tags: [E4, llm-as-judge, rubric, pairwise, blind, length-bias, positivity-bias, leniency, self-preference, order-bias, correlated-errors, noise-audit, calibration, plackett-luce]
sources: ["[[sources/fein-2025-litbench]]", "[[sources/chakrabarty-2024-art-or-artifice]]", "[[sources/huang-2026-narra-gym]]", "[[sources/li-2026-meeplelm]]", "[[sources/sun-2025-drama-llama]]", "[[sources/jiang-2026-opengame]]", "[[sources/sweetser-wyeth-2005-gameflow]]", "[[sources/desurvire-2004-hep-heuristics]]", "[[sources/church-1999-formal-abstract-design-tools]]", "[[sources/interesting-decisions-debate]]", "[[sources/iten-meaningful-choices]]", "[[sources/fendt-2012-illusion-of-agency]]", "[[sources/mawhorter-choice-poetics]]", "[[sources/stang-2019-this-action-will-have-consequences]]", "[[sources/panickssery-2024-llm-self-preference]]", "[[sources/kim-2025-correlated-errors-llms]]", "[[sources/kahneman-sibony-sunstein-2021-noise]]", "[[sources/hogenbirk-2018-clarifying-incoherence]]", "[[sources/haahr-2023-lovecraftian-horror-story-driven-games]]", "[[sources/rose-2013-stanley-parable-behind-the-scenes]]", "[[sources/pope-2012-2013-papers-please-devlog]]"]
compiled_from: ["[[concepts/judge-reliability]]", "[[concepts/meaningful-choice]]", "[[concepts/false-choice]]", "[[concepts/ludonarrative-fit]]", "[[concepts/over-resolution]]", "[[concepts/over-explanation]]", "[[concepts/questionnaire-validity]]", "[[frameworks/ttcw]]", "[[frameworks/gameflow]]", "[[frameworks/play-and-hep-heuristics]]", "[[studio/lessons-from-the-witness-loop]]", "[[concepts/independence-of-judges]]", "[[concepts/world-consistency-and-secondary-belief]]"]
created: 2026-10-08
updated: 2026-10-29
---

# Judges (E4)

> [!warning] Instrument side only, and the most Goodhart-exposed page in the vault
> Every heading below is rubric wording. None of it may appear in
> `handbook/`, a fold, a unit brief, a repair note or a revision brief. The
> craft that sits near these headings is written separately, in craft terms,
> on the concept pages' *Author side* (CLAUDE.md §2; studio Part G rule 3).
> Framework names (TTCW, GameFlow, HEP) are named; their items are not
> reproduced.

**What it observes.** Qualities of a built game that walkers cannot see and the
house reports only loosely: whether choices are well formed, whether the game
delivers what its brief declared, and which of two versions is better.
**How.** A frontier judge (`claude-fable-5-1` from 2026-10-28; Opus 5 before:
see the ruling below) at **version boundaries only**; local judges
inside iteration loops, spot-checked. Three shapes: **blind pairwise against
`d0`** (the headline), a **per-choice rubric**, a **whole-game rubric**; plus
judges used as **gates** (the ambiguity ledger's per-unit pass).

**Status.** Specced (E4), not built; G3. The stop rule (F6) already names the
per-choice rubric; see §5 for a condition on that.

> [!note] Ruled by Colin, 2026-10-28: swap the boundary judge
> The open question was whether the boundary judge sat too close to the pen.
> It did. The author seats run on Claude's Opus and Sonnet line: the studio's
> lead skin and its sub-agents on the session model (`claude-opus-5-5` at the
> ruling), and the measured spec's designer and pen on `claude-sonnet-5-5`
> ([[studio/studio-mode-architecture]], Part C). The judge was Opus 5, the
> same line. §1's self-preference and shared-error rows argue against that.
> (The self-preference evidence is on summaries, not stories.)
>
> **Ruling: the boundary judge is Fable 5.1, model id `claude-fable-5-1`**
> (subagent override `fable`), the available model most distant from the
> author seats. Subagents here run only as `opus`, `sonnet`, `haiku` or
> `fable`. The first two are the author seats' own line. Haiku is the same
> line's smallest member: no farther in lineage, and weaker where a frontier
> judge is required (smaller models flipped more on swapped options, §1).
> Fable is a separately named line, listed by Claude Code as its most capable
> model; that its training differs more from the pen's than Haiku's does is
> our inference from the naming, not a published fact [S].
>
> **Fable is still an Anthropic model.** It shares a vendor and a training
> lineage with every author seat, so shared errors and self-preference are
> reduced, not removed (§1: Kim et al.; Panickssery et al.). No other
> vendor's model can be run as a subagent here; checkable citations (§2)
> remain the main guard.
>
> - **In force from the next judge run.** Verdicts already filed by Opus 5
>   stand as filed: they are not rerun, and are never pooled with or compared
>   against Fable verdicts (§6, never compare across models).
> - **ic007** calibrates the Fable judge against Colin; any Opus 5 agreement
>   figures stay on the record under their own model.
> - **Log the resolved model id**, not the alias, with every verdict. If
>   `fable` comes to resolve to another id, that is a model change under §6.
> - **If any author seat in a run is on Fable**, the boundary judge for that
>   run is the remaining model most distant from every author seat used,
>   chosen and logged before the judge sees anything.

## 1. What the evidence says about judges

| Source | Finding | Grade | Design consequence |
|---|---|---|---|
| LitBench (Fein et al. 2025) | best zero-shot judge agreed with human pairwise story preferences on 73% of pairs; small reward models trained on human pairs reached 78% (pp. 1, 6) | [E] | pairwise holistic preference is the shape judges do best |
| LitBench | raw human preference data favoured the longer story 65% of the time and had to be rebalanced (pp. 1, 4) | [E] | control length in every comparison |
| LitBench | step-by-step reasoning *lowered* a generative judge's narrative accuracy to 72% (p. 6) | [E] | test reasoning prompts; do not assume they help |
| TTCW (Chakrabarty et al. 2024) | LLMs applying expert writers' craft tests did **not** correlate positively with the experts (p. 1) | [E] | named-craft headings are hypotheses until calibrated |
| TTCW | experts agreed only moderately per test (Fleiss κ 0.41), strongly on aggregates (r 0.69) (p. 2) | [E] | the human ceiling per item is low; aggregate across headings |
| NARRA-Gym (Huang et al. 2026) | judges and humans agreed on the best systems and diverged in the middle (p. 10) | [E] | trust judges to separate best from rest; borderline comparisons go to E5 |
| NARRA-Gym | disagreement among three judge models was mostly a constant lenient/harsh offset (p. 26) | [E] | several judges, rank-aggregated; this removes level noise only |
| NARRA-Gym | humans rewarded human-tempo pacing and earned emotional turns, which rubric anchors captured poorly (p. 10) | [E] | pacing and earned turns are weak judge headings |
| MeepleLM (Li et al. 2026a) | general judges collapsed to safe high scores on polarised games and missed negative reactions (p. 7) | [E] | positivity bias: no offset correction restores a missing tail; prefer behaviour |
| Panickssery et al. 2024 | three models each rated their own summaries above others' and human ones lowest; being told a text was its own moved a verdict (Sec. 2.4, 3.5) | [E] | strip authorship; avoid a judge of the pen's family; summaries only, so the transfer to stories is untested |
| Panickssery et al. 2024 | swapping the two options flipped GPT-4's pairwise verdict about a quarter of the time, smaller models' more often (Sec. 2.5) | [E] | the swap check is mandatory, and a sizeable flip rate is the expectation |
| Kim et al. 2025 | wrong models tend to pick the same wrong answer, most of all within one provider or architecture (Sec. 3.2, 4) | [E] | pooling cancels disagreements, not shared mistakes; measured on knowledge questions, not creative work |
| Kahneman et al. 2021 | error is bias plus noise; noise splits into level, pattern and occasion, and each can be audited without a right answer (Part II, App. A) | [T] | audit every judge's occasion noise (second-hand reading) |
| Drama Llama (Sun et al. 2025) | an LLM deciding whether storylet triggers fired was experienced as stochastic (p. 4) | [E] | a judge used as a gate needs its own repeatability check |
| OpenGame (Jiang et al. 2026) | its intent-alignment judge checks presence of requested features, not quality (p. 7) | [E] | presence checks are cheap and reliable; do not mistake them for quality |
| GameFlow (Sweetser & Wyeth 2005) | validated by one expert review of two games, the ranking known beforehand (pp. 11, 19, 22) | [E] | heuristic judging by humans is no better validated |
| Out of Bounds critic seat ([[field-reports/out-of-bounds-2026-10-29-revision-claims-need-a-second-reader]]) | a separate critic seat of the author seats' own family, reading revisions with authorship stripped, found fixes the author seat claimed but had not made, and an unasked change that broke a design law | [P], one game, agent seats | a separate seat with authorship stripped recovers some independence on checkable faults; an author's account of its own fixes is a claim for the judge, not a result |
| Witness loop | a local judge filed 4 favourable and 1 failure where Opus filed 1 and 5; starved judges zero-filled cells; the yield of a pastiche judge was its list of reasons | studio | frontier at boundaries; token floors; keep the reasons |

**Summary of the evidence.** Judges are usable for coarse, holistic, blind
pairwise preference and for checkable presence questions. They are unproven on
naming specific craft qualities, lenient by default, biased to length, and
noisy in the middle of the quality range. They favour their own family's text,
flip with option order, and share errors that more judges do not cancel.
**No human scoring of studio judge verdicts exists yet**
([[studio/lessons-from-the-witness-loop]] §5).

## 2. Pairwise, blind, length controlled (the headline)

- **Blind.** Strip provenance headers, model names, version tags, file
  names and any authorship label. Run both orders of every pair and count a
  verdict only if it survives the swap (position bias); report the
  swap-disagreement rate as part of the noise (a frontier model flipped on
  about a quarter of pairs in the one measurement held; local ones, more).
- **Length controlled.** Report word counts for both sides of every pair. G1
  d0 games ran 5.3K–11.6K words ([[studio/d0-baseline-findings]] §2): an
  uncontrolled judge would favour the long ones on length alone. Prefer
  comparisons at unit grain on length-matched spans, or the same walked path
  through both versions; otherwise record length as a covariate and report the
  preference rate within length bands.
- **Compare played paths, not source.** The judge reads a transcript of a
  walked or house path (text and choices as shown), the same path policy for
  both versions, so it judges what a player meets, not ink markup.
- **Several judges, rank-aggregated** (within-judge ranks, Plackett-Luce).
  This removes the lenient/harsh offset and nothing more: one family's judges
  share mistakes, so mix families where possible, log each verdict's model,
  and keep each judge's verdicts beside the pooled rank
  ([[concepts/independence-of-judges]]). "No preference" is an allowed answer.
- **Reasons are the yield.** Require each verdict to cite the knot or choice it
  rests on, so the reason is checkable; checkable citations reduce, without
  removing, same-family circularity ([[studio/lessons-from-the-witness-loop]] §4).
- **No 1–10 scalars.** Where a heading must be scored, use a binary or
  three-way verdict with a citation.

## 3. Per-choice rubric: heading candidates

Applied to authored choices sampled from walked paths, with the context the
player had at that moment. Each heading is marked by how far a judge can be
trusted on it *before* calibration.

| # | Heading (our wording) | Grounding | Checkable? |
|---|---|---|---|
| C1 | **An intention can form.** Before choosing, the player has enough to foresee what each option is reaching for | Church's intention-forming ([[sources/church-1999-formal-abstract-design-tools|Church 1999]]); informed control ([[sources/mawhorter-choice-poetics|Mawhorter et al. 2014]], p. 6) | partly: pair with the informed-walker gap |
| C2 | **The options differ in kind.** They set different values against each other, not two routes to one end | Iten et al. 2017 (abstract) [E]; Fendt et al. 2012, p. 10 [E, exploratory] | hypothesis |
| C3 | **No option comes free.** Under the goals a player plausibly holds, none is simply better | Meier via Johnson 2009; Compton 2019 [P] | partly: compare with walker payoffs under several modelled goals |
| C4 | **The consequence is perceivable.** Something the player can notice follows, now or later, in the fiction | Fendt et al. 2012 [E]; [[concepts/feedback-and-legibility]] | **yes**: cite the passage; cross-check against the four-way walker class |
| C5 | **A signalled consequence is delivered.** Where the framing says the choice will matter, the graph shows it does | Stang 2019 [T]; Choice of Games [P] | **yes**: against walker data |
| C6 | **The option set fits the protagonist.** It offers what this person could do and says something about who they are | [[concepts/ludonarrative-fit]] [T][P] | hypothesis |
| C7 | **Someone is at stake.** Another character's fate or regard rides on it | Iten et al. 2017 (abstract) [E]; Stang on felt responsibility [T] | presence check: reliable |

Not every choice should pass every heading: an expressive choice is not meant
to change state ([[concepts/meaningful-choice]]). Score a choice against the
**job its unit brief declared** for it (change what happens, say who the
protagonist is, make the player own an outcome), read from the brief by the
instrument, never told to the pen as a target.

Also report how many sampled choices carry C2, C4 and C7 together, the mix
players recalled as mattering (Iten et al. 2017, abstract only). Record per
choice whether its options differ in how far they can be undone, against the
walker's foreclosure points (one game's devlog, [P]). C5 also covers manners
of play the game permits but never answers ([[concepts/false-choice]]).

## 4. Whole-game rubric: heading candidates

| # | Heading (our wording) | Grounding | Judge-safe? |
|---|---|---|---|
| W1 | **Each declared aesthetic is delivered**, with cited beats where it lands | MDA; brief item 4 | presence: fairly safe; strength: hypothesis |
| W2 | **Play and story agree**: the variables the scenes touch are the theme they claim; incentives agree with moral framing, or the disagreement is staged | [[concepts/ludonarrative-fit]] [T] | partly: theme-vs-variables and incentive-vs-framing are checkable against the state model |
| W3 | **Goals and feedback are clear**: an overriding goal and a near one are legible; actions are answered | GameFlow's goal and feedback elements, the two its authors say a reviewer can assess (p. 22) [T] | yes, as the safest GameFlow subset |
| W4 | **Turns are earned**: tension, grief or dread is not released before it has weight | NARRA-Gym [E]; TTCW category [P] | **weak**: humans rewarded this and anchors missed it |
| W5 | **Meaning is left to the player**: scene over summary; no stated morals or themes | TTCW category (reworded) [P] | weak (TTCW null) |
| W6 | **Held questions stay held** (weird briefs): see the ambiguity ledger | [[concepts/held-open-ambiguity]] [T] | weak until calibrated |
| W7 | **Shape suits the pitch**: the realised structure serves the pitch's promise | [[frameworks/ashwell-choice-patterns]] | hypothesis; pair with the structure instrument |

**Reading W2.** A clash found in the script is a candidate: whether a player
feels it turns on whether they can put it down to convention, which the text
cannot settle (Hogenbirk et al. 2018, abstract only [T];
[[concepts/world-consistency-and-secondary-belief]]); check it against house
remarks joining or splitting story and play. Finishing while the protagonist
is lost counts as staged only if the loss is signalled early and plainly
inevitable (Haahr 2023, p. 283 [T]). For C6 and W2, one reader describes the
protagonist from a run's choices alone, another from its narration alone; a
mismatch marks a candidate. The incentive half pairs with the walker.

**Not judged from a script** (GameFlow's own limit, p. 22): pacing as felt,
immersion, challenge fit, concentration, felt steering (makers who aimed not
to steer still nudged: Rose 2013, one interview [P]). These go to the house and E5.

**Aggregation.** If headings are combined into one whole-game number, use a
harmonic mean so one broken heading shows rather than hiding behind good
averages (after GAVEL: [[frameworks/gavel-metrics]]). Report every heading
alongside the aggregate.

**Heuristic pass on early drafts** (HEP-style: first action, clarity,
consistency, restart) is a cheap local-judge screen at unit grain. Measure its
overlap with house findings: some overlap expected, complete overlap means
one is redundant, none means one is noise
([[frameworks/play-and-hep-heuristics]]).

## 5. Calibration against Colin's sessions

Until calibrated, judge headings marked *hypothesis* or *weak* are reported as
**directions, not effects**, and should not by themselves satisfy or block the
F6 stop rule. The calibration design is
[[outputs/instrument-candidates/ic007-judge-and-house-calibration-against-colin]]:
in brief, a fixed set of length-balanced pairs and labelled units, Colin's
blind verdicts as the reference, a human test-retest subset for his own noise
floor, and agreement reported per heading. LitBench's 73% is the reference
point for holistic pairwise; TTCW predicts named-craft headings will do worse.
For C4 and C5, ask Colin the counterfactual question apart from general agency
items: it alone separated branching from acknowledgement (Fendt et al. 2012).
Keep every verdict Colin gives: enough pairs eventually allow a small trained
preference model (LitBench's 78%).

## 6. Operating rules

- **Frontier judge at version boundaries; local judges in loops**, with
  borderline local verdicts spot-checked by the frontier judge.
- **Token floors** (repo rule 29): ≥6,000 `max_tokens` for small-JSON judges.
  Starved judges fail silently.
- **Log what the judge received**, and which model gave each verdict. Reading
  budgets truncate from the head; judge at unit grain and aggregate rather
  than feeding a whole game.
- **Noise audit for every judge**: the same input twice or more; the spread is
  its occasion noise. For gate-judges, report the firing rate: a gate that
  fires stochastically is advisory until it does not.
- **No judge on its own family's work** where another exists. None does
  among the models a subagent can run here, so the boundary judge is the most
  distant one available (`claude-fable-5-1`, the 2026-10-28 ruling under
  Status), never the author seats' own model. Authorship is never shown.
  Where only same-family seats can run (loops, gates), the judge is still a
  separate seat that reads the work itself, not the author's account of
  what changed: that separation recovers some independence (§1, Out of
  Bounds row; one game, [P]), though not from shared errors.
  **Stated confidence is not a weight** when pooling.
- **Dimension separation** before trusting any multi-heading rubric:
  [[outputs/instrument-candidates/ic008-dimension-separation-check]].
- **Prefer behaviour** wherever a score and a behaviour could answer the same
  question (quit points over "engagement" headings).
- **Never compare** verdicts across judge versions, prompts or models.

## Concepts operationalised

[[concepts/judge-reliability]] · [[concepts/independence-of-judges]] ·
[[concepts/meaningful-choice]] · [[concepts/interesting-decisions]] · [[concepts/player-intention]] ·
[[concepts/ludonarrative-fit]] · [[concepts/over-resolution]] ·
[[concepts/over-explanation]] · [[frameworks/ttcw]] ·
[[frameworks/gameflow]] · [[frameworks/play-and-hep-heuristics]]
