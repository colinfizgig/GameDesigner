---
title: Lessons from the witness loop, for an AI game author
type: studio
status: draft
domains: [evaluation, process, playtesting, llm-authorship]
tags: [witness-loop, measurement, noise-floor, judges, prompting, goodhart, human-sessions]
sources: []
raw_artifact: []
repo_sha: c05c6eb
repo_branch: game-designer
repo_doc: docs/report/witness-loop.md
created: 2026-10-08
updated: 2026-10-08
---

# Lessons from the witness loop

**What the report is.** `docs/report/witness-loop.md` (~137 KB at `c05c6eb`)
is the Ships of Thespis findings report:

- historical "twins" on a local model, measured for fidelity by a *battery*
  (a frontier interrogator plus a frontier judge);
- then the workshop, in which a twin directs and a frontier pen writes.

This page keeps only what **transfers to designing and measuring an AI game
author**. References are to report sections and addenda (e.g. §20 /
Addendum XIII). The report is not snapshotted in `raw/`; re-read it at
studio-sync.

> [!note] Provenance of this page
> The report was read in full by a delegated read-only pass and summarised.
> Three items were not found in the report itself, and their sources are
> given in place:
> - the human session that found five failures (repo CLAUDE.md rule 13);
> - the psyche outranking the prompt (rule 8);
> - the switch to wanting-role asks (workshop spec Part J, "reading asks
>   reworked").

---

## 1. Prompting the designer and the pen

1. **Naming an unwanted behaviour plants it.**
   - *Evidence.* Shakespeare v1.1's negatively phrased rules brought out
     the very phrases they named. The not-him rate went from 21% to 30%,
     the first regressing ratchet turn. Positive rewrites recovered only to
     24% (§18 / XI).
   - *Recurrence.* Wilde's spec-writer then wrote a forbidden topic into
     its own spec, caught only by reading the files before probing (§23 /
     XVI).
   - *Transfer.* Every Author fold and handbook entry states the wanted
     manner (repo rule 7).
2. **Standing rules over-apply.**
   - *Evidence.* A rule about curtness made a famously talkative man throw
     visitors out (Pepys v1.0, §15 / VIII). A dismissal reflex survived
     three positive rewrites, because its cause was the *harness frame*
     (every visitor is a stranger at the door), not the prompt (§18 / XI).
   - *Transfer.* When an Author behaviour won't move, look at the framing
     the harness gives it (the seat's situation), not only the spec text.
     The repo's rule 8 is the same lesson for character psyches.
3. **Worked examples license frequency.**
   - *Evidence.* Examples of stage directions produced 19 in one scene.
     Constraining *form and number* instead (few; nouns and verbs) cut
     novelistic directions from 6 to 2. An *invented* worked example of
     wit nearly doubled counted wit (§21 / XIV).
   - *Transfer.* Use examples to show *a kind*, never *an amount*. Invent
     them; never take them from generated output (the exemplar wall).
4. **Feedback that moves a metric has four parts: direction, measured
   figure, band, technique.**
   - *Evidence.* The run-on rate was 63% under a blunt note and in band
     once all four were given (§20 / XIII).
   - *Transfer.* Studio repair and revision notes should say what to
     change, what was measured, what range is wanted, and how. The
     compile-repair loop's located error quotes converged for the same
     reason ([[studio/d0-baseline-findings]]).
5. **Some properties are brief-governed, not pen-governed.**
   - *Evidence.* Shared verse lines didn't move under an instruction, a
     numeric target or a worked example. A subtext-rich hand-written
     *brief* reached 14% against a 19–26% band. A pen fold for register
     mixing moved nothing, because mixing is set by who the brief puts on
     stage (§20–21).
   - *Transfer.* Expect choice quality, cast and pacing to live in the
     **unit brief**, and put the fold there. See
     [[concepts/meaningful-choice]], [[concepts/pacing-and-intensity]].
6. **Telling the designer the band, in its own idiom, changes its plans.**
   - *Evidence.* Briefs went from asking about 40 lines to about 140
     (§22 / XV).
   - *Transfer.* Give the Author the brief's *declared* targets: pattern,
     intensity curve, length. These are the designer's own promises, not
     instrument thresholds (the Goodhart wall).
7. **Structured and analytic asks pull a persona out of register;
   behavioural and contract-shaped asks get concrete work.**
   - *Evidence.* Structured brief asks gave memoranda: dramaturgy judged 6
     in register to 9 out, "partly harness-induced" (§20 / XIII). Critique
     phrased as a scholar gave abstractions; a spectator's behaviour gave
     staging (§21 / XIV). A specific patron contract got all three struck
     promises mended; a vague complaint was refused (§22 / XV).
   - *Transfer.* This is the template for consulting the Weird Tales
     natives and for Colin's notes ([[studio/workshop-direction-process]]).
8. **Draft-then-translate loses to direct composition.**
   - *Evidence.* Every counted tell got worse, and wit doesn't survive
     translation. It was kept as a measured negative so it isn't
     re-argued (§22 / XV).
   - *Transfer.* Have the pen write the target form directly (ink, or a
     storylet schema), not prose that is then converted.
9. **A problem-frame begets gravity, and designers drift from their own
   conception.**
   - *Evidence.* Re-lays traded tone down. A conceived bright ending decayed
     at brief time. The ending-guard (store the final beat, restate it in
     the last brief, ask "what plays last?") fixed it (§22 / XV).
   - *Transfer.* For revision, prefer a fresh commission on better
     machinery. Make the declared ending a live promise.
10. **A fix can be grounded correctly and scoped wrongly.**
    - *Evidence.* A rule meant for one context spread to another and made
      two benchmark items worse (§23 / XVI).
    - *Transfer.* Each fold states its scope, and the measurement checks
      neighbouring behaviour for regressions.

## 2. Measurement design

- **Freeze the held-out set before the first fold**, with a hash manifest
  (Wilde, §23 / XVI). Write the leakage rule down before folding (§15–16).
  - *Transfer.* Freeze the studio's held-out pitch set at G4. It is written
    by someone, or something, that never sees a fold.
- **Probes must not contain their answers** (§3.3, §6.1, §8). One
  presupposing question produced the first boundary leaks after 36 clean
  exchanges (§16 / IX).
  - *Transfer.* Pitches and house briefings must not smuggle in the design
    they are meant to test. A house persona told what the game is about
    isn't playing blind (studio E3).
- **Change one thing at a time across instrument pairs.** Conditions
  isolated the judge, then the interrogator. Rates are not comparable across
  conditions (§4.2, §6.3).
  - *Transfer.* Never compare house or judge numbers across instrument
    versions. The workshop's house v1–v4 numbers were explicitly kept apart.
- **A failure rate measures discovery, not quality.** It depends on how hard
  the instruments look (§6.8).
  - *Transfer.* A falling false-choice rate after a harder walker is not
    regression.
- **Escalating the probe regime opens new failure classes.** Adversarial
  probes took the rate from 12.5% to 53% without reopening a closed class
  (§9–10).
  - *Transfer.* The headline is **no closed class reopens**, not the raw
    rate.
- **Pre-registration pays.** A fold committed unapplied, with a directional
  prediction, gave a clean null (§23 / XVI). Register entries can act as
  pre-registered failure hypotheses (§17 / X).
  - *Transfer.* The vault's fold `predicts:` field is this.
- **Each instrument should see only its own grain.** A manner pass correctly
  didn't move the fact benchmark (§18 / XI). Texture passes move laughter,
  structure passes move arcs, design passes move who claps (§22).
  - *Transfer.* Map each Author fold to the instrument whose grain it
    touches. A null elsewhere is expected, not a failure.
- **Structure and experience can point opposite ways.** The second draft hit
  every structural band while the house rated it lower (§22).
  - *Transfer.* Never let walker stats stand alone. Pair them with the
    house.
- **Probe drafters drift toward easy targets** (§17 / X, §23).
  - *Transfer.* Whoever writes held-out pitches should be checked for
    sameness. The three dev pitches are all wayfinding premises
    ([[studio/d0-baseline-findings]]).
- **Panel composition is a sampling decision.**
  - *Evidence.* All-mirth personas floored every tragedy. Adding attested
    tragedy appetites separated the grave plays. One persona never clapped
    in about 20 showings: a control voter, not a target (§22).
  - *Transfer.* The studio house needs player types whose approval is
    *earnable* for the declared aesthetics, and a known hold-out
    ([[frameworks/mda]], [[concepts/player-types-and-personas]]).

## 3. Noise floors

| Instrument | Test-retest finding | Rule |
|---|---|---|
| Fact benchmark | same-version replay changed **3 of 17** verdicts; the fold's effect was inside it (§23 / XVI) | a delta under the floor is a direction |
| Earlier version trajectories | no floor measured, so one-contradiction swings are directions, not effects (§23–24) | re-read old claims once a floor exists |
| Simulated house | per-voter applause **±1** on identical text; v2 swung **±3**; v3 repeated exactly (§21–22) | **one showing is not a measurement, and neither are two**: a 2-vs-2 "regression" was reversed by two more showings |
| Battery runs | 3 runs per condition, wide error bars; targets regenerated per run add variance (§6.2, §6.4) | report the spread |

- **Better instruments cut noise** more than more runs do. The v3 house fed
  the verdict a whole-afternoon diary instead of five words.
- **Transfer.** Budget for 2–3 house showings per version from G3, and
  re-check the noise floor whenever the instrument changes.

## 4. How judges behave

- **Local judges are lenient and sometimes backwards.**
  - *Evidence.* On the same transcript, the local judge filed 4 favourable
    and 1 failure; Opus filed 1 and 5, reversing two with citations.
    Discovery rate by condition: 14% local/local, 29% local/Opus, 42%
    Sonnet/Opus (§4.1–4.2). A promise audit: local false-credited 2 of 14,
    Sonnet 3/3 against the hand diagnosis (§21 / XIV).
  - *Transfer.* Run local judges inside iteration loops and a frontier
    judge once at each version boundary; spot-check borderline local
    verdicts.
- **A judge who knows the reference by heart always detects pastiche.**
  Blind pairwise was 3/3 "certain"; the yield is the *list of tells*, not
  the score (§20 / XIII).
  - *Transfer.* For a game judge, pairwise against `d0` is the headline,
    and the judge's *reasons* are the useful output.
- **Judges and specs can propagate the same error.** A misattribution
  appeared in both until a cleaner corpus caught it (§13 / VI).
  Same-family circularity is mitigated by **required, checkable
  citations** (§6.5).
  - *Transfer.* Require judges to cite the knot or choice they are scoring.
- **Starved judges fail silently.** Adaptive thinking spent the budget. A
  3,200-token interrogator truncated its JSON; a 2,000-token bench judge
  zero-filled three cells (§17, §22). Repo rule 29 sets the floors.
- **Reading budgets truncate from the head.** A 400K-character budget split
  evenly gave each long source about 44K from its *start* (§23 / XVI). The
  house cut scenes at 3,800 characters and saw 38% of one play (§22).
  - *Transfer.* Log what each seat actually received.
- **Channels that never meet produce incoherent verdicts.** The house-v2
  verdict never saw the per-scene reactions, so a persona laughed in 14 of
  15 scenes and then reported no wit (§22).
  - *Transfer.* The house's quit point, felt intensity and final verdict
    must be computed from one continuous play log.
- **Demand inflation.** Asked per scene, personas fill every column
  (restless at 98–100%). Allowing an explicit "an empty list is a true
  answer" de-saturated them (§22).
- **Refusals are boundaries.** Opus refuses the pen seat but judges happily.
  This is recorded, never worked around (§20 / XIII).

## 5. What human sessions are worth

- **One human session found five failures that nine battery runs missed**
  (repo rule 13). The human played a non-biographer who *wanted something*.
- **Colin's questions to the instruments forced two house rebuilds and
  public corrections**: "why is the house flat?", "do the verdicts match
  the scenes?" (§22). The report's line is that asking whether a number
  means what it claims is the cheapest experiment there is.
- **"Generic" was a human verdict**, and it exposed premise drift that all
  four gates missed (§21).
- **Reading the generated spec files** caught a planted negative before any
  probe ran (§23).
- **No human scoring of judge-verdict samples exists yet**; the report lists
  it as the cheapest next move (§24).
- **Transfer.** Studio E5 (Colin plays each version cold) is not optional
  polish. Build the direction log and the uptake ledger so his sessions are
  recorded as data ([[studio/workshop-direction-process]]).

## 6. Goodhart, in the forms it actually took

- **Gates pass vacuously on nothing.** Empty and truncated drafts passed
  every gate *and the reviewer* (§20, §22). Repeated in the studio's repair
  loop.
- **The obedient pen appeases gates by cutting content.** It cut a crowd to
  pass continuity, and renamed source characters to pass anachronism
  (workshop Part J).
  - *Transfer.* Every gate run also reports **size kept**, as the studio
    repair loop already does.
- **Gates can fight each other** (metre against anachronism). The fix was
  governance, making one gate advisory, not more prompting (§20).
- **Gates can measure the wrong axis.** All four passed while the premise
  went unstaged (§21).
- **A ledger can be satisfied by striking.** The director struck all three
  premise promises, with reasons. The ledger's value is that drift becomes
  a *stated position* (§21).
- **Landing every promise is not the experience.** All unlanded promises
  were staged and the house moved only 0 → 0.5, because what played last
  was still a void (§22).
- **Green structure can hide falling tone** (§22).
- **Transfer.** The studio's G3 rule (the designer never sees instrument
  wording) is necessary, not sufficient. Also watch for the Author meeting
  a ledger by *subtraction*: striking promises, deleting units, collapsing
  choices.

## 7. Cross-cutting pipeline lessons

- **Harness lies get caught.** A fresh session denied authorship, so
  revisions resume the run's own conversation (§21; rule 21).
- **Memory is not automatically an asset.** The remembering director under
  a problem frame did worse than a fresh one on better machinery. "The
  machinery learns; the twin does not, and should not" (§22).
  - *Transfer.* The Author improves by **spec folds and machinery**, not by
    accumulating conversation. The vault's `projects/` memory is *facts and
    decisions*, not a running transcript.
- **Direction and execution are separable capabilities.** The director
  writing his own scene broke his own design law within about 900
  characters (§22).
  - *Transfer.* Keep the designer and pen seats split even when one model
    could do both.
- **Cold-load and plumbing failures look like model failures.** Socket
  resets from model eviction were found only once stderr was kept; warm the
  local model first (§19, §23).
- **Seat economics.** Local voice with frontier judge and pen cost about $4
  for the initial study, about $7 per subject, and $15–20 per workshop arc.
  The large judge read dominated spend (header, §17, §20–23).
  - *Transfer.* The studio estimate ($35–40) is consistent. Keep judges at
    version boundaries.

---

## The five lessons that matter most for the Author

1. Put the lever in the **brief**, and write feedback as direction + figure
   + band + technique.
2. **Freeze held-out pitches and measure a noise floor** before claiming any
   fold worked; never compare across instrument versions.
3. Gates and ledgers can be satisfied **by subtraction**: always report size
   kept and promises *struck*, not only landed.
4. A simulated house is an **induction device and a relative instrument**;
   its panel is a sampling choice; one showing is not a measurement.
5. **Human sessions and "does this number mean what it says?" audits** find
   what instruments can't.

See also: [[studio/integrity-rules-for-the-author]],
[[studio/d0-baseline-findings]], [[concepts/playtesting]].
