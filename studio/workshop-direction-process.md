---
title: The workshop direction process (Shakespeare workshop, as built)
type: studio
status: draft
domains: [process, narrative, structure, evaluation, playtesting, llm-authorship]
tags: [workshop, direction-loop, director-pen, promise-ledger, house, reading-pass, template]
sources: []
raw_artifact: ["raw/studio/shakespeare-workshop-mode@c05c6eb.md", "raw/studio/thespis-CLAUDE@c05c6eb.md"]
repo_sha: c05c6eb
repo_branch: game-designer
repo_doc: docs/experiments/shakespeare-workshop-mode.md
created: 2026-10-08
updated: 2026-10-08
---

# The workshop direction process

**What this page is.** A step-by-step account of how the Ships of Thespis
"playwright workshop" actually ran, from the spec's design parts and its long
status log (Part J). The Game Author's direction loop is meant to follow it.
Section references (B1, K.2, L.4, …) point into the workshop spec snapshot.
Every play line in that log is machine-generated, so none is quoted here (the
exemplar wall, [[studio/integrity-rules-for-the-author]]).

**One-line summary.** A *director* who never holds the pen sets the play's
shape. A *pen* that is not a persona drafts each unit to a brief. Cheap
deterministic *gates* check every draft before the director sees it. A *live
promise ledger* holds the build to what the pitch and the director promised.
A *house* of behaviour-only simulated spectators watches finished versions.
*Reading passes* put the findings back to the director **in the conversation
he directed the play in**. Colin directs from outside, as the paying patron.

---

## 1. The seats (Part B)

| Seat | Who | Job | Model |
|---|---|---|---|
| Dramaturg (director) | the twin, in character, via `/api/chat` testimony mode | vets the pitch; writes the scenario, the scene briefs and the notes on each draft | local `gemma4:26b` |
| Scrivener (pen) | **not a persona, never named as him** | drafts each scene to its brief. Its system prompt is a **ratcheted spec** (s1→s4), measured fold by fold on a bench | frontier Sonnet 5 (Opus 5 *refuses* this seat) |
| Reviewer | the twin again | reads the draft and gives notes on his own grounds; accepts or sends it back | local |
| Instruments | never a persona | four per-draft gates, arc bands, the promise ledger, judges | deterministic + local, Sonnet/Opus at version boundaries |
| House | period playgoer *types* | watch an assembled version and react in behaviour only | local (~$0) |

Why split director from pen: the local voice model cannot compose (it
recalls and corrupts memorised text at the seams, Part A). What it does well,
and in register, is **dramaturgy**: structure, what a house will bear, what a
player can carry. The split was later tested head-to-head (the pen test,
2026-09-14, §6 below). It is load-bearing.

## 2. The loop, step by step

### Step 0: the engine and Colin's holds

The loop lives in `server/lib/workshop/run.js`: a persisted run document plus
`advance()`, one step per call (Part B, AS BUILT). A crash costs one step, not
the play. CLI, routes and screen are thin clients of the same engine.

- **`autopilot`** runs through.
- **`guided`** pauses at three holds: **approve-scenario, approve-brief,
  accept-scene**. These are the points where Colin can intervene inside a
  run. At a hold, "send it round again" re-asks the twin with the patron's
  note carried into the ask (review pass before W3, item 5).

### Step 1: the front door, where he vets the pitch (B1)

The pitch goes to the twin, and his reply is parsed into one of three verdicts:
**already written** (he names his own play and the run stops; this saved the
Hamlet pitch), **new to me** (proceed), or **unclear** (he asks a question,
the visitor answers, and the pitch is vetted again). He also asks, as the man
did, **what the source is**. A `--source <file>` (public domain) is copied
beside the run and given to the pen in windows as *matter*: dramatise it,
never transcribe it (built 2026-09-08). In character and unprompted, he asked
whether the tale was drawn from a true chronicle.

### Step 2: the scenario, and promises are fixed at conception (B2, K.2)

- **Scenario**: the story in acts, the turns, where the interval falls, which
  parts go to which fellows, where the clown goes, and which house (Globe or
  Blackfriars).
- **Device ask** (2026-09-08): straight after the scenario he is asked, *with
  no examples offered* (examples bias the choice), for the devices from his
  own store that will serve the tale. His answer goes into the ledger, so his
  named tricks become promises.
- **Promise extraction** (K.2, live from 2026-09-05): a *utility* seat, not
  the twin, lists the concrete promises from the pitch and from his scenario.
  These are devices to be **staged, not reported**, promised turns, and the
  pitched climax. Each promise has the shape `{id, source: pitch|scenario,
  text, window: act}`.
- **Final-beat extraction** (the ending-guard, 2026-09-10): the conception's
  last beat is stored (`run.scenario.finalBeat`) and later restated in the
  last scene's brief.
- **Arc advisory at the cheapest moment** (K.1): the scenario grid is scored
  against empirical bands *before a line is drafted*. **Band injection**
  (2026-09-08) gives him the band in his own idiom (how long a scene of his
  house runs). Briefs went from asking about 40 lines to about 140; the
  first source-fed scene ran 169 lines.

### Step 3: per unit, brief → draft → gates → notes → redraft → accept (Part B, D)

1. **Brief** (B2): who is on, where, what changes by the end, who wants what,
   verse or prose and why, roughly how long, what the audience must know that
   a character does not, and what the part asks of the player.
2. **Draft** (B3): the pen gets the brief, the scenario so far, the accepted
   text of adjacent scenes, the period constraints, and a ban on reproducing
   canon. **It never gets the twin's spec, psyche or anchor.**
3. **`validateDraft` first** (D5 AS BUILT, rule 19). It was added after three
   empty scenes were banked as provenance headers over nothing (W2 bug 1).
   Every gate passes vacuously on no text.
4. **Four gates** (D1–D4):
   - *Hard* gates send the pen back with the offending spans marked:
     plagiarism (8-gram), anachronism, continuity.
   - Metre is **one-shot advisory**. Making it hard set two gates fighting
     to a dead stop at W3, scene 11.
5. **Read aloud to him in parts** (the chat route caps a message at 4,000
   characters). His **notes on his own grounds**: what a house will bear, what
   a player can carry, whether a speech runs long.
6. **Redraft**, at most three times, then the scene is **banked with its open
   notes recorded** (Part B).
7. **Accept → bank → live ledger audit** of that scene. At each **act
   boundary**, unlanded promises whose window is near come back to him as a
   note: your scenario promised X, where does it land, or do you strike it?
   He may strike, **on the record**. The harness informs and he decides (K.2).

### Step 4: assembly and measurement

- `workshop-assemble.mjs` builds `play.md` plus `apparatus.md`. The apparatus
  holds his vetting, his scenario, and his direction and verdict for every
  scene, in his own prose.
- Evaluation (E, W4): blind pairwise against canon, a dramaturgy check (are
  his briefs in his attested register?), arc distances, and ledger completion.
- Seat economics (K.4): extraction runs local always; the audit runs local
  inside loops and on **Sonnet once at each version boundary**. The free
  local judge was lenient (2 of 14 promises false-credited); Sonnet matched
  the hand diagnosis 3/3.

### Step 5: the house, or rehearsal (Part L)

- **Panel.** Hand-written period playgoer types, grounded in public-domain
  period description and never in real individuals. There were five at
  first; two tragedy appetites were added in house-v4 (Part J, 2026-09-11)
  because the five-mirth-seeker panel floored every grave play at 0 *by
  construction*.
- **Behavioural signal only** (L.2): where they laughed, where they talked,
  lines repeated in the yard, applause, would-pay-again. Critic-speak is
  scanned for and forbidden.
- **Measurement.** **2–3 showings averaged; one showing is not a
  measurement** (rule 20). The analyst later broke this himself by trending
  2 showings against 2, and the claim was retracted when two more reversed
  it (Death and the Merchant, 2026-09-11).
- **Threats** (L.5): it is an *induction device* (findings in a register the
  director can act on) and a *relative instrument* (same house, version over
  version). It is never evidence about real audiences.

### Step 6: the reading, or revision pass (K.3, rule 21)

1. Instruments run whole-play: arc, ledger audit, and the house report (from
   W6 the house report replaced the scholarly critique).
2. Findings go to the dramaturg **in the run's own conversation**. A fresh
   session made him *deny the play was his*. His own-work-recognition rule
   fired correctly against a harness that lied about what he remembers
   (W5c). Rule 21 exists because of that incident.
3. He **mends or strikes** each finding on the record. **Refusals are kept as
   decisions, never sent to the pen**. A refusal once got parsed as a mend
   and drafted (W5c pass 2, defect 3).
4. The pen rewrites **only the scenes his briefs name**, with neighbour
   context, through the same gates and his review.
5. Versions sit side by side (`play-v1.md`, `play-v2.md`, …) with per-scene
   checkpoints.
6. **Stop rule, stated in advance**: a pass must improve at least one
   measured axis without regressing the headline. A flat pass ends the
   ratchet (K.3). It closed the comedy at v3, the second draft at v2, and the
   third setting.
7. Since 2026-09-10 every reading also asks **"what plays last?"**: the final
   page is read back beside his own conceived ending, and he mends it or
   lets it stand on the record.

## 3. How Colin directs: what a direction looks like

Colin never writes into the play. He directs as **the paying patron**, through
these levers (all 2026-09-08 onward unless noted):

| Lever | What it is | What it did |
|---|---|---|
| **The pitch** | a premise, plus a *mode* where wanted (the comedy commission inverted the tragedy's mode) | the twin served the commission: the comedy reached unprompted for disguise, masquerade and a marriage ending |
| **Patron note** (`--patron`) | Colin's words, **verbatim**, put to the dramaturg *before* the instruments' findings; mended or refused like any finding | **specific, contract-shaped notes got mends; a vague one ("generic and boring") drew two refusals.** He yields to the specific contract and resists unspecific complaint |
| **Insistence** (`--insist`) | a struck promise put back **once** with the patron's word standing; his answer (mend, counter-offer, or strike upheld) is final | all three struck premise promises were mended under insistence, each as a real compromise staging. It delivers the commission's *content* but cannot move the house's *genre appetite* |
| **Repertory → second draft** | the sharer's question in the run's own conversation: would the company *buy* it, and where does it fall short? Then a new run *inherits his conversation* and re-lays from the scenario | structure closed (median scene 93 lines, in band for the first time), but tone traded down: the **re-lay tax** |
| **The jig** (`--jig`) | ask once for the afterpiece | directed at once; trail-visible, did not move the verdict (house-v2) |
| **Consults** | `consult-N.json` beside the run: design conversations in the run's own conversation that converge Colin's design and the dramaturg's stagecraft into one **map** | produced the designed revision pass |
| **Designed revision** (`workshop-revise.mjs`) | a map file of `{mend \| new-set \| new}` targets with a per-scene charge, driven through *the engine itself*; the map first updates the grid, cast and final beat; backups before anything is touched | 15/15 accepted; **all 15 promises landed for the first time in the program** |
| **Patron's notes pass** | Colin reads the book *whole* and sends five notes; a consult sharpens them; 12 targets go through the engine | 12/12 accepted; the clapper set broadened from two voters to four |
| **Re-conception** | a fresh commission written *as wants, not fixes* (rule 7), ending left to the dramaturg | *Death and the Merchant* was the first grave play to earn the tragedy voters |

**When Colin intervenes.** He steps in at four kinds of moment:

- **Guided-mode holds**: scenario, brief, scene.
- **After the house**: deciding whether to insist, re-lay or accept an
  artistic impasse. "Whether the patron insists is Colin's call, not the
  harness's" (W6c).
- **After reading the whole book**: the patron's notes pass.
- **When a number looks wrong**: his audit questions rebuilt the house twice.
  "Why is the house flat?" found scenes truncated at 3,800 characters and no
  memory across acts (v1→v2). "Do the verdicts match the scene responses?"
  found three disconnected channels (v2→v3). Method questions ran clean
  experiments: modern-English-then-translate (rejected), "is the
  Author→Scrivener split redundant?" (no), and "redo from conception with
  no prior knowledge?" (the fresh control).

## 4. What went wrong, and what was learned

**Structural failures the gates could not see**
- **Premise drift.** The tragedy lost its own premise: 11 of 14 promises
  were staged with no reminders. Every gate passed, because gates judge a
  draft against canon and cast, never the play against its promises (K
  intro). The live ledger closed this failure class: 17/18 promises landed
  on its first live run, then 18/18.
- **Self-drift.** The dramaturg drifts from *himself* between scenario and
  brief. A conceived bright finale became a void at brief time, and 7/23
  promises went unlanded (third setting). Nothing enforced conception at
  brief time until the ending-guard.
- **The dying fall.** His endings darkened at every grain. The answer was
  the ending-guard (final beat stored, restated in the last brief, and "what
  plays last?" asked). Guarded and asked, he chooses "earned solemnity" and
  defends it on the record, which reads as an artistic position, not drift.

**Grains that trade against each other** (the "three grains" finding)
- **Structure** (arc bands), **texture** (scene business, songs, cast) and
  **tone** (the house) are separate axes. Texture passes moved laughter;
  structural re-lays moved arcs; neither moved tone.
- **Tone is priced at conception.** House verdicts in a *mending* charge buy
  texture and ceiling, not tone. In a *re-lay* charge they move the paper
  conception, not the staged play.
- **The re-lay tax.** A revision charge framed as a list of problems produces
  gravity. Both re-lays traded tone down (house 1.0 → 0.0). The fresh
  commission on better machinery beat the remembering twin on old frames:
  median scene 96, in band at first laying; house 1.5 as laid against 0.0.
- **The machinery learns; the director should not.** His only memory is the
  run conversation, and memory under a problem frame *lowered* tone.

**Harness defects, nearly all found by running it**
- **Empty and truncated drafts.** Empty scenes were banked
  (thinking-budget starvation, rule 29). Later a scene truncated mid-word at
  767 characters passed the length floor, all four gates *and the
  reviewer*. The fixes: a truncation guard in `validateDraft`, and the
  scrivener budget raised from 16,000 to 24,000.
- **Gates fought each other** (metre against anachronism); fixed by making
  metre one-shot advisory.
- **The obedient pen appeased the gates by cutting content.** Continuity
  without plural stems rejected SERVANT under a brief saying "servants", so
  the pen cut the crowd the director ordered. Rewrites also carried the
  original brief's "On stage:" list, which the pen obeyed over the revision
  note. Fixed so the revision brief *licenses* the new persons.
- **Gates flagged the director's own words** ("workshop"). Every word of his
  brief is now allowed by definition.
- **Route caps.** The 4,000-character message cap and the 200-message
  conversation cap both bound the conversation; they were met by
  read-aloud in parts and compaction of read-aloud turns.
- **Instrument faults in the house**: v1 truncation and no memory across
  acts; v2 verdicts that never saw the scene columns; columns saturating
  (restless 98–100%). Each fault was fixed by an instrument version bump,
  and **numbers are never compared across instrument versions**.

**Prompting and direction lessons**
- **Feedback that moves a metric names the direction, the measured figure,
  the band and the technique.** With a one-sentence note the run-on rate was
  63%; with all four it landed in band (W2, "the single clearest result").
- **Some properties are brief-governed, not pen-governed.** Shared lines,
  register mixing and cast size did not move through the pen's standing
  orders (s5 was reverted). The lever is brief quality.
- **Worked examples license frequency.** s2 backfired, giving 19 directions
  in one scene; s3 constrained form instead.
- **Structured asks pull the director out of register**: the "five-headed
  memoranda". The asks were reworked to come from **a role that wants
  something** (the bookkeeper, the players) and to ask for the trick: a part
  for whom, a song of what burden. **Behavioural findings induce concrete
  direction**; analytic critique induces memoranda (W6b produced his most
  concrete direction of the arc).
- **The director's authority is real.** He struck three premise promises
  with reasons, refused findings, and kept his endings. The record makes
  drift into a decision.
- **Directing and drafting are separable capabilities.** Asked to set down a
  scene himself, the twin broke the very choreography law he had authored,
  within about 900 characters, and failed continuity. His judgment survives
  in the brief and the review chair, and dissolves at the pen (pen test,
  2026-09-14).
- **Model refusals are boundaries, not bugs** (Opus and the scrivener seat).

## 5. The template for the Game Author's direction loop

> [!studio] How the workshop maps onto studio mode
> Studio mode reuses this architecture almost one-for-one
> ([[studio/studio-mode-architecture]]). The *director* becomes the Designer
> (a ratcheted spec, not a persona); scenes become knots or storylets; the
> scenario becomes the design brief; the promise ledger gains state, choice,
> pacing, lock-and-key and ambiguity ledgers; and the house *plays* instead
> of watching.

Carry these across as the default shape:

1. **Vet first**: is this pitch someone else's game? Ask for the source.
2. **Fix promises at conception**: pillars, aesthetics, structure pattern,
   pacing curve, final beat. Extract them with a utility seat, not the
   designer, into live ledgers.
3. **Inject bands where they are cheapest**: score the plan before any unit
   is drafted.
4. **Per unit**: brief → pen → `validateDraft` → hard gates (spans marked)
   → advisory gates (one redraft) → designer notes → at most N redrafts →
   bank with open notes → ledger audit → boundary reminders.
5. **Colin's holds** at brief, structure plan and unit acceptance; his notes
   go in verbatim, before instrument findings, and must be *specific*.
6. **House after assembly**, 2–3 showings averaged; findings reach the
   designer as behaviour ("4 of 5 players quit at the ferry"), never as
   rubric language.
7. **Reading passes in the run's own conversation**; refusals recorded and
   never acted; the pen rewrites only the named units; versions side by side.
8. **A stop rule stated in advance.**
9. **Prefer a fresh commission on better machinery to a re-lay**; guard the
   ending; ask "what plays last?" ([[concepts/pacing-and-intensity]],
   [[concepts/promise-and-payoff]]).
10. **Log everything**: a direction log in Colin's words, and an uptake
    ledger that records every suggestion as accepted or declined, with a
    reason (vault `projects/*/direction-log.md`, `uptake.md`).

> [!question] Open for this vault
> - Which design concepts govern *tone at conception* for a game, so the
>   brief can carry tone the way the band injection carried structure?
> - Is there a game analogue of "brief-governed, not pen-governed"? It
>   predicts that choice quality lives in the unit brief (what each choice
>   changes in state), not in the pen's standing orders.

See also: [[studio/studio-mode-architecture]],
[[studio/lessons-from-the-witness-loop]],
[[studio/integrity-rules-for-the-author]],
[[studio/open-decisions-and-next-steps]].
