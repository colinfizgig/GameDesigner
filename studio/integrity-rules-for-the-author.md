---
title: Integrity rules that bind the Game Author and this vault
type: studio
status: draft
domains: [process, evaluation, llm-authorship]
tags: [integrity, goodhart, exemplar-wall, benchmark-leakage, rules, provenance]
sources: []
raw_artifact: ["raw/studio/thespis-CLAUDE@c05c6eb.md", "raw/studio/game-designer-studio@c05c6eb.md", "raw/studio/shakespeare-workshop-mode@c05c6eb.md"]
repo_sha: c05c6eb
repo_branch: game-designer
created: 2026-10-08
updated: 2026-10-08
---

# Integrity rules for the Author

**Why these rules exist.** The repo's CLAUDE.md says each rule "exists because
breaking it has already cost us a result, or would silently invalidate one".
Below are the rules that bind an AI Game Author *and the knowledge base that
grounds it*, each restated briefly, with the incident behind it where the
repo states one.

- **Repo rules** use their CLAUDE.md numbers. Rules 5, 6, 12, 14–16 and
  23–28 are omitted as twin-specific or operational, though rule 27 recurs
  in [[studio/d0-baseline-findings]].
- **Studio Part G** follows.
- **What this means for this vault** comes last. CLAUDE.md §2's two walls
  are this vault's form of these rules.

---

## Integrity (repo §1)

**1. Benchmark leakage.**
- *The rule.* Held-out records, and anything derived from them, never enter
  a spec. A held-out miss may *motivate* a rule only if the rule is
  independently grounded, and the fold cites that grounding, not the
  benchmark. "A twin is allowed to be wrong; the number is the finding."
- *For the Author.* Held-out pitches, and the consultants' `ho-` probes,
  never shape a fold.

**2. Corpus purity.**
- *The rule.* Nothing a model generated ever enters a twin's corpus, whether
  workshop scenes, synthetic verse or a judge's phrasing. Every fidelity
  number depends on it.
- *For the Author.* This becomes studio G1 and this vault's **exemplar
  wall**.

**3. Temporal boundary.**
- *The rule.* A twin knows nothing after its vantage date. Never name a
  post-boundary event in a spec, *even negatively*.
- *For the Author.* The translator to Elias (1934) or Clara (1938) never
  names modern game concepts or later events (studio L5).

**4. Copyright.**
- *The rule.* Public domain only for ingestion. No modern editions or
  scholarship, including quotations inside web annotations. A human reading
  modern work and filing verdicts by hand is fine.
- *For the Author.* Studio G2 extends this: frameworks enter as *concepts
  and names*, never prose.

## Spec passes (repo §2)

**7. Write the wanted manner, never quote the unwanted one.**
- *The rule.* A prohibition that names a behaviour plants it.
- *The incident.* A rule forbidding a particular insult produced that insult
  verbatim, and Shakespeare v1.1 regressed (the not-him rate went from 21%
  to 30%). The repo calls it "the single most expensive lesson in the
  project". The Wilde mint later wrote a forbidden topic into its own spec
  as a "do not mention".
- *For the Author.* Folds and handbook entries describe what the Author
  *does*. Colin's re-conceived pitch for *Death and the Merchant* was framed
  "as wants, not fixes" under this rule.

**8. When a prompt rule won't take, check the psyche.**
- *The rule.* `compile.js` frames the psyche as governing unscripted
  moments, so an absolute there outranks any prompt exception.
- *The incident.* A `moralLines` entry defeated two explicit prompt rules
  and was misfiled as a harness problem for three subjects.
- *For the Author.* This is why the designer is a **spec, not a character**
  (studio C1): an invented psyche would quietly outrank the brief. It also
  bears on the consultants: their `moralLines` shape what they will say
  ([[studio/weird-tales-consultants]]).

**9. Give every predicate an explicit subject.**
- *The rule.* In first-person anchor text, a trailing clause reattaches to
  the speaking "I".
- *The incident.* A twin twice claimed his father's marriage as his own.
- *For the Author.* Briefs and state tables name the actor of every change.
  "Gains trust" is ambiguous; "the keeper's trust in the player rises" is
  not.

**10. One fold at a time, then measure.**
- *The rule.* Bump the version, commit the measured version, and never fold
  and re-measure in one step.
- *For the Author.* This is the designer ratchet (studio F4). The vault's
  `outputs/folds/` proposes one change per file.

**11. Ground every fold in a citable record**, and say which one in the
commit.
- *For the Author.* The studio form is a *design-literature concept*, never
  a judge's phrasing (studio F4). This vault supplies the grounding.

## Measurement (repo §3)

**13. Run human sessions as a distinct probe class.**
- *The rule.* Automated interrogators draft from the record and can't ask
  the questions a person would.
- *The incident.* A human playing a *non-biographer* (a customer, patron or
  fellow player) found **five failures in one session that nine battery
  runs missed**. Play a role that *wants something*.
- *For the Author.* Studio E5: Colin plays each version cold, as a player
  who wants something.

**30. Look at what the seats actually read** before a new subject's first
battery.
- *The incident.* A 400,000-character witness budget split evenly and cut
  from each file's *head* meant Wilde's biographies reached the seats as his
  childhood and other people's boyhoods.
- *For the Author.* Check what the designer, pen, house and judge actually
  receive after truncation. The house later had the same fault: scenes cut
  at 3,800 characters, so it saw 38% of one play.

**31. A before/after claim needs a fold fixed in advance and a noise floor.**
- *The rule.* Commit the fold as a staged patch before the benchmark runs;
  freeze the probes; replay the *unchanged* version for test-retest.
- *The incident.* Wilde's same-version replay changed **3 of 17 verdicts**,
  and the fold's effect sat inside that. "A delta smaller than the floor is
  a direction, not a finding."
- *For the Author.* Studio F5 and F6.

## Generation and workshop discipline (repo §4–6)

**17. Stay a pure consumer** of the twin through the public chat route.
- *The rule.* Add files; modify nothing shared. The conflict-free merge is
  the proof. If a change ever needs `compile.js` or `characters.js`, stop.
- *For the Author.* Studio code lives only in `server/lib/studio/` and
  `scripts/studio-*`. Consultants are never edited from the studio branch.

**18. Output goes to gitignored `data/…`** with a provenance header saying a
machine wrote it. "Never describe it as his words."

**19. Per-draft gates run before the director sees a draft, with
`validateDraft` before all of them.**
- *The rule.* Every gate passes vacuously on empty text. Thresholds and
  bands are derived *empirically*, never from a scholar's summary. A gate
  that would fight another gate is advisory, one-shot.
- *The incidents.* Three empty scenes were banked. Hard metre fought
  anachronism to a dead stop. The studio repair loop counted empty replies
  as rescues.

**20. Whole-work instruments guard what gates can't.**
- *The rule.* The **promise ledger runs live**, because premise drift is
  silent without it. The **house is measured on 2–3 showings averaged**:
  one showing is not a measurement.
- *The incidents.* Premise drift in *The Glass* (11/14 promises). Per-voter
  applause swinging ±1 on identical text.

**21. A reading or revision pass must resume the run's own conversation.**
- *The incident.* A fresh session correctly denied the play was his; putting
  findings to a director who doesn't remember directing is "a harness lie he
  will catch".
- *For the Author.* Revision happens in the design conversation, and
  consultants are resumed in their consult conversations (studio L3 tier 2).

**22. Run the guard after every session** (`workshop-guard.mjs`,
`studio-guard.mjs`).

**29. Claude 5 seats think by default, and thinking is billed against
`max_tokens`.**
- *The rule.* Size the budget as thinking headroom *plus* output. The floors
  are ≥6,000 for a small-JSON judge and ≥12,000–16,000 for a drafting seat.
- *The incidents.* Four seats starved: the Evelyn interrogator, the
  scrivener, comedy scene 15, and the bench judge. Later a truncated
  767-character scene passed every check, after which the scrivener budget
  went to 24,000.
- *Handling.* An empty reply is budget starvation until proven otherwise.
  Check `stop_reason` before calling anything a refusal. Lower `effort` to
  save cost; never disable thinking. Local models are the mirror image.
- *For the Author.* A whole ink game needed up to 128K tokens (G1).

## Studio Part G (the Game Author's own integrity rules)

**G1. Generated games never become exemplars.**
- *The rule.* No studio output enters the designer spec, the pen spec, the
  house personas or the judge rubric as an example.
- *Why.* It stops the pipeline teaching itself its own habits, which is the
  generic designer's version of corpus purity.

**G2. Copyright: concepts and names, never prose.**
- *The rule.* MDA's eight aesthetics, Ashwell's pattern names, Costikyan's
  components, GameFlow's headings, Schell lens *names*. Real GDDs may be
  read, never put in a prompt. openagenticgame-gdd has **no license**, so
  ideas only.
- *Openly licensed:* Schreiber (CC BY; verify the version), *Creating Games*
  (CC BY 4.0), GAVEL and OpenGame-Bench (CC BY 4.0), the artsybarrels
  template (CC BY 4.0).
- *The Level Design Book* is CC BY-NC-SA. Verbatim use would make derived
  text NC-SA, so concepts only, cited by chapter (Part I).

**G3. The designer never sees the instruments' wording.**
- *The rule.* The judge rubric, house personas and walker thresholds are
  hidden from the designer and the pen. Findings arrive as observations ("4
  of 5 players quit at the ferry"), never as rubric language.
- *Why.* Goodhart, as rule 7 in a new form.

**G4. A provenance header on every generated file**: machine-written, which
seats, which spec versions. In ink it is a block comment.

**G5. Output goes in `data/studio/<game-id>/`** (gitignored).
`studio-guard.mjs` fails if studio text, or any 8-gram of it, appears in the
studio specs, the house personas, the rubric, or under `characters/`. Since
G1 it scans changed files only, to separate leaks from shared clichés.

**G6. Report what the run says.** "The headline may well be that `d0` is
close to `dN`. That is a finding."

**Consultant additions (L5).**
- Consult transcripts are transcripts, never corpus.
- No twin package is modified on this branch.
- The translator never names a post-boundary event or work.
- The living twin (`colin`) stays out while any seat is non-local (rule 5).

---

## What this means for this vault

| Repo rule | Vault form |
|---|---|
| G3 + rule 7 | **The Goodhart wall** (CLAUDE.md §2.1): `handbook/` never holds rubric wording, persona descriptions, walker thresholds or judge criteria. A concept can feed both sides, written separately in different words |
| G1 + rule 2 | **The exemplar wall** (§2.2): generated game text never becomes an example in `handbook/`, `concepts/`, `instruments/` or a fold. Projects may *describe* what happened, never quote it as good work |
| rule 7 | Folds and handbook entries describe the wanted manner and never name the unwanted one |
| rule 4 + G2 | Concepts and names, never prose. Handbook and instrument pages carry **no** quotes |
| rule 1 | Held-out pitches and the consultants' `ho-` probes are never summarised into fold or handbook material. **Their contents are deliberately not recorded in this vault** |
| rules 10, 11, 31 | One fold per file; grounded in literature; a pre-registered prediction and a failure condition; outcomes filled in with the repo SHA (CLAUDE.md §5) |
| rule 17 | **The vault never writes to the repo.** Colin carries proposals across by hand |
| rule 13 | `projects/*/direction-log.md` keeps Colin's directions in his own words: his play sessions are the probe class the instruments can't replace |

> [!studio] A practical check for every fold
> Before a fold goes to Colin, ask four questions:
> 1. Does it name an unwanted behaviour (rule 7)?
> 2. Does it echo any instrument's wording (G3)?
> 3. Does it cite a generated game as evidence of good practice (G1)?
> 4. Is its grounding a concept page, rather than a held-out miss (rule 1)?
>
> Any "yes" on 1–3, or "no" on 4, blocks it.

See also: [[studio/workshop-direction-process]],
[[studio/studio-mode-architecture]],
[[studio/lessons-from-the-witness-loop]].
