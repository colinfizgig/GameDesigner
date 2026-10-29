---
title: Independence of judges (reading a panel of seats)
type: concept
status: draft
domains: [evaluation, process, llm-authorship, playtesting]
feeds: [handbook, instruments]
evidence: mixed
tags: [wisdom-of-crowds, independence, diversity, aggregation, noise, noise-audit, decision-hygiene, correlated-errors, self-preference, director, clerk, panels]
sources: ["[[sources/surowiecki-2004-wisdom-of-crowds]]", "[[sources/lorenz-2011-social-influence-wisdom-of-crowds]]", "[[sources/kahneman-sibony-sunstein-2021-noise]]", "[[sources/kim-2025-correlated-errors-llms]]", "[[sources/panickssery-2024-llm-self-preference]]", "[[sources/ambinder-2009-valve-playtesting]]"]
created: 2026-10-26
updated: 2026-10-29
---

# Independence of judges

## Definition

How much a set of judgements (from people, personas or AI seats) is worth **as a set**
depends on whether the judges could have disagreed. Pooling helps only when their
errors are partly independent: when they hold different information, form their views
without seeing each other's, and are combined by a stated rule. When judges share
information, share training, or see one another first, their agreement adds confidence
faster than it adds accuracy.

Three terms we use:

- **Independence**: each judge forms its view before seeing any other judge's.
- **Diversity**: the judges differ in what they know or attend to, so their errors
  differ. Independence without diversity (one model asked three times, blind) still
  shares its errors.
- **Aggregation**: the rule that turns several views into one (median, rank, vote, a
  clerk's comparison), fixed before the views are read.

## Origin

Surowiecki's popular synthesis named the conditions for "wise crowds"
([[sources/surowiecki-2004-wisdom-of-crowds|Surowiecki 2004]]); Lorenz et al. tested
the independence condition in the lab
([[sources/lorenz-2011-social-influence-wisdom-of-crowds|Lorenz et al. 2011]]);
Kahneman, Sibony and Sunstein built a practice of noise audits and decision hygiene on
it ([[sources/kahneman-sibony-sunstein-2021-noise|Kahneman et al. 2021]]). LLM research
since 2024 shows models share errors and favour their own work
([[sources/kim-2025-correlated-errors-llms|Kim et al. 2025]];
[[sources/panickssery-2024-llm-self-preference|Panickssery et al. 2024]]), which
puts AI panels on the weak side of every condition.

## Claims

### Independence

- [E] Seeing others' estimates shrank a group's spread without making its pooled
  answer meaningfully better
  ([[sources/lorenz-2011-social-influence-wisdom-of-crowds|Lorenz et al. 2011]], Fig. 1).
- [E] After mutual exposure the true answer drifted toward the edge of the group's
  range (same, Fig. 2).
- [E] Exposure raised members' confidence while their accuracy stayed flat (same,
  Fig. 2B).
- [T] Collective error equals average individual error minus diversity; a panel that
  converges by imitation loses accuracy unless its members get better (same, Materials
  and Methods).
- [P] Group discussion amplifies noise; collect individual judgements first
  ([[sources/kahneman-sibony-sunstein-2021-noise|Kahneman et al. 2021]], Ch. 8);
  Valve orders survey before individual and then group questioning for the same reason
  ([[sources/ambinder-2009-valve-playtesting|Ambinder 2009]], s. 24–25).

### Diversity, and why AI seats lack it

- [E] LLMs that are wrong pick the same wrong answer far above chance; shared
  provider and architecture raise the overlap, and the most accurate models overlap
  most ([[sources/kim-2025-correlated-errors-llms|Kim et al. 2025]], Sec. 3.2).
- [E] A model judging others by its own answers over-credits weaker models of its own
  family (same, Sec. 4).
- [E] Models recognise their own text above chance and prefer it; the label "you wrote
  this" alone moves the preference
  ([[sources/panickssery-2024-llm-self-preference|Panickssery et al. 2024]], Sec. 2.4, 3.5).
- [E] LLM ideas and answers converge across samples and models
  ([[concepts/homogenisation-and-house-style]]).

### Noise vocabulary and hygiene

- [T] Judgement error is bias plus noise; noise splits into level (harsh vs lenient),
  pattern (a judge's own reaction to particular features) and occasion (the same judge
  another time) ([[sources/kahneman-sibony-sunstein-2021-noise|Kahneman et al. 2021]], Part II).
- [T] Noise can be audited without knowing the right answer: give the same case to
  several judges, or the same judge twice, and measure the spread (same, App. A).
- [P] Sequence information so a judge sees only what it needs when it needs it (Ch. 20);
  split a judgement into assessments fixed in advance, score each separately, and form the
  whole view last (Ch. 25); prefer relative to absolute scales (Ch. 23) (same).

### Where agreement means something

- [T] Crowds are wisest on questions with a checkable answer; critics argue they do not
  suit creative or self-defined problems
  ([[sources/surowiecki-2004-wisdom-of-crowds|Surowiecki 2004]] and Lanier's critique, via
  the pointer).
- [S] Herding is likely stronger where there is no correct answer
  ([[sources/lorenz-2011-social-influence-wisdom-of-crowds|Lorenz et al. 2011]], Discussion).
- [T] Noise is a concept for judgements where disagreement is unwelcome; matters of
  taste are expected to differ
  ([[sources/kahneman-sibony-sunstein-2021-noise|Kahneman et al. 2021]], Ch. 4, unverified).

## Variants and contradictions

> [!contradiction] Rank aggregation removes offsets, but not shared errors
> NARRA-Gym found that disagreement among three judge models was mostly a lenient/harsh
> offset that rank aggregation removes
> ([[sources/huang-2026-narra-gym|Huang et al. 2026]], p. 26; see
> [[concepts/judge-reliability]]). In Kahneman's terms that is **level noise**, the
> easy part. Kim et al. show the hard part: errors **shared** across models, which no
> pooling removes because every judge carries them. Aggregation fixes what the judges
> disagree about; it cannot fix what they agree on wrongly.

> [!contradiction] Less noise is not always better
> Kahneman et al. treat variability as error to cut. Critics (Blastland, Donohoe, via
> the pointer) warn that cutting variability can cut diversity of thought, and that when
> bias is lopsided, a uniform panel fails together. For a design panel, a seat's
> dissent is often the information, not noise (Lorenz's range reduction says the same).

> [!question] How much independence does swapping the model buy?
> Kim et al. measure knowledge questions. Whether different models also share **design**
> and **taste** errors is unmeasured; the homogenisation evidence suggests they do.

> [!studio] **A separate seat, same model** ([[field-reports/out-of-bounds-2026-10-29-revision-claims-need-a-second-reader]]).
> [P]. At Out of Bounds a critic seat of the same model family, reading copies
> with authorship stripped, still found the author seat's over-claimed fixes
> and an unasked change that broke a law. Weak evidence that a separate seat
> with stripped authorship recovers some independence, even without swapping
> the model.

## Related

[[concepts/judge-reliability]] · [[concepts/llm-playtesters]] ·
[[concepts/persona-simulation]] · [[concepts/playtesting]] ·
[[concepts/homogenisation-and-house-style]] · [[concepts/proxy-scoring-and-gaming-the-system]] ·
[[concepts/direction-and-stakeholders]] · [[concepts/agentic-design-pipelines]]

## Use

### Author side

How a director runs several takes on one design question:

- Give each seat the brief and nothing from the other seats. Collect every take
  before anyone compares them.
- Make the seats differ on purpose: different vantage, different information, and a
  different model where one is available. Three copies of one voice are one voice.
- Decide how takes will be compared before reading them, and give that job to a
  clerk who did not write any of them.
- Read agreement on questions that have an answer (does the key come before the lock,
  can the player reach the ledge) as evidence. Read agreement on questions of feel as a
  shared lean, and take those to Colin.
- When most seats agree and one does not, read the one first.
- Keep any seat from judging work it wrote, and keep authorship off what a judging
  seat sees.

### Instrument side

- **Noise audit of a seat**: run it twice on identical input; the spread is its occasion
  noise. Run the panel on a fixed set of cases to see level noise (one seat always
  harsher) and pattern noise.
- **Agreement split by kind**: tally seat agreement separately for structural items
  (checkable) and taste items, and report how each predicts Colin's acceptance.
- **Blind and order-shuffled** comparisons; strip authorship.
- **Model diversity on the record**: log which model ran each seat, so correlated
  agreement can be discounted.
- **Pool with medians or ranks**, not means; keep the per-seat record beside the pool
  (outliers are data).
- **Confidence is not a signal**: a panel that converged after seeing each other will
  report more confidence; do not use stated confidence to weight seats.
