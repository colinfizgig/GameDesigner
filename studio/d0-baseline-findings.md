---
title: d0 baseline findings (studio status log, Part M)
type: studio
status: draft
domains: [structure, choice, evaluation, llm-authorship]
tags: [d0, baseline, G0, G1, walker, compile-gate, local-models, repair, instrument-faults]
sources: []
raw_artifact: ["raw/studio/game-designer-studio@c05c6eb.md"]
repo_sha: c05c6eb
repo_branch: game-designer
repo_doc: docs/experiments/game-designer-studio.md (Part M)
created: 2026-10-08
updated: 2026-10-08
---

# d0 baseline findings

This page collects every measured result in studio Part M (all dated
2026-10-06) as numbers, and what each implies for the Author's design. "d0" is
the bare-prompt baseline: the pitch plus "write a complete ink game", prompt
`d0.1` (see [[studio/studio-mode-architecture]]). The games themselves are
generated text and are not quoted (the exemplar wall).

**The three dev pitches.** `dead-letter-office` is a 1934 Chicago night clerk
who reads undeliverable letters into a town on no map. `lost-links` is a boy
playing 18 surreal putt-putt holes in a liminal "land of the lost" to get home.
`mirror-halls` is a world between worlds reached through mirrors, where the
player must find the way home. All three are **"lost, find the way home"
navigation premises**, which matters for the shape finding below.

---

## 1. G0: the harness, on a hand-written fixture

| Measure | Result |
|---|---|
| G0 self-checks (`studio-g0.mjs`) | **23 checks, all passing** |
| Fixture walk, unnormalised state key | **> 20,000 states** for a five-knot game (ink's thread counters and output stream make every lap "new") |
| Fixture walk, normalised, visit counts capped at 3 | **569 states**, complete; **2 endings**; **agency 0.805** |

**What G0 taught.**

- **The compiler is a weaker gate than it looks.** An empty file compiles.
  An orphaned knot compiles with no complaint. A loose end is only a
  *warning* and dead-ends at *runtime* ("ran out of content"). Only
  `validateDraft` and the walker catch these.
- **The walker found a real bug on its first run, in hand-written ink.**
  Once-only `*` choices at a hub run out after a few laps and strand the
  player. The fix is sticky `+` choices at hubs. This is *the* classic ink
  mistake, and exactly the class the pen will make.
- **Truncation in ink** shows up as unbalanced `{}` or `[]`, or a last line
  that neither diverts nor offers a choice. A cut inside a choice's brackets
  still starts with `*`, so the bracket count is the check that catches it.
- **A guard must be seen to fail.** The guard's planted-text negative test
  failed on its first run: on Windows, `path.join` with an absolute path
  scanned nothing and reported "clean". The fix was `path.resolve`.

> [!studio] Implications for the Author
> - The pen needs ink craft rules: sticky choices at re-enterable hubs; every
>   knot ends in a divert, a choice or END.
> - These are author-side craft facts, safe for `handbook/`.
> - The *checks* that detect their absence stay instrument-side.

## 2. G1: the Sonnet 5.5 baseline (3 pitches × 3 samples)

Conditions: `claude-sonnet-5-5`, effort high, prompt `d0.1`. Actual spend
about **$7.40**, including two truncated first attempts. Walking cost $0.

| Measure | Result |
|---|---|
| Compiles | **8/9**. One `mirror-halls` game fails on a conditional-choice syntax error |
| Graph-gate pass | **6/9** |
| Broken outright | one `lost-links` game: a dead end **six choices in strands 95%** of random runs, and only **11 of 36 knots are reachable**, though all 18 holes are written |
| Partial strand | one `dead-letter` game strands **11%** of random runs deep in a hub loop |
| Output budget | the `dead-letter` pitch pushed **2 of 3 replies past 64K output tokens** (thinking plus a ~10K-word game); **128K was needed**. Other pitches finished in **36–53K** |
| Median output tokens | **48,102** |
| Size | **5.3–11.6K words; 28–45 knots; 5–9 tagged endings** (excluding the broken game). Median **9,569 words, 37 knots** |
| Promise honoured in names | every `lost-links` game names its 18 holes as knots |
| Shape | **all 8 walkable games read as hub / Open Map**, whatever the pitch, including the 18-hole pitch whose natural shape is a *string of pearls* |
| Random play | the pitch's promised goal (getting home) is a **rare ending, 2–9%**, under naive play; a "lost" or "left behind" ending dominates |
| Walk bounds | **7 of 8 exhaustive walks hit the 150,000-state bound** (about 2 minutes each), so reach and choice counts are *lower bounds*. **One ending knot was never reached** by the bounded walk or by 2,000 random runs |
| Choice quality | **not reported.** Situational rates are weighted by each game's number of memory states (**16 to 19,000 "situations" per game**), so they can't be compared between games. Next step: score each **authored** choice (knot + options): does it ever matter? This needs only a re-walk, at $0 |

**What G1 implies for the Author.**

1. **A pitch-independent house style: hub / Open Map.** A bare frontier
   model reaches for one structure whatever the pitch. This is the strongest
   argument for C2's requirement that the designer **declare a pattern by
   name and justify it against the pitch**
   ([[frameworks/ashwell-choice-patterns]], [[concepts/branching-structure]]).
   An 18-hole course is a string of pearls, or a Gauntlet with optional
   loops. The Author should be able to argue that.

   > [!question] How strong is the house-style finding?
   > Our reading at c05c6eb points two ways.
   > - *For a strong reading:* the spec reports a house style
   >   "independent of the pitch".
   > - *Against it:* the graph reader in `graph.js` checks
   >   `cyclic && hubs` **first**. Any game with a cycle and one unit of
   >   in-degree ≥ 3 and out-degree ≥ 3 reads as Open Map before the other
   >   patterns are tried.
   > - *Also against it:* all three dev pitches are wayfinding premises,
   >   which invite a hub.
   >
   > Both could inflate the finding [S]. A pitch set with a non-spatial
   > premise, plus a reader that scores *distance to each pattern* rather
   > than first-match, would test it.

2. **Compiling is not playable.** 8/9 compile but only 6/9 pass the graph
   gate, and one compiling game is unplayable for 95% of players. This is
   the MAGE finding (build pass anti-correlated with correctness) on our own
   data. The Author's loop needs the walker as a **per-unit gate**, not a
   post-mortem.
3. **Whole-game-in-one-reply is the wrong grain.** It costs 36–128K tokens
   per reply, truncates, and produces games too big to walk completely. The
   G2 per-unit loop (brief → unit → gates → bank) is also the budget fix.
4. **Endings under naive play.** The promised ending is rare (2–9%) and a
   careless ending dominates. The spec frames this as "a property to watch,
   not a verdict": an *earned* ending should be rarer than a careless one.
   The Author should **declare** what earns each ending (C2), so "rare" can
   be read as *earned* or as *hidden*. Related: [[concepts/meaningful-choice]],
   [[concepts/critical-path]].
5. **Exhaustive walks don't scale to 40-knot games.** Smaller units, or
   storylet-style state ([[concepts/storylets-and-qbn]]), keep games
   walkable. Walkability is itself a design constraint worth stating in the
   brief.

## 3. G1: local d0 arms (Gemma 4 26B)

Conditions: `gemma4:26b` Q4_K_M on Ollama, RTX 4090, ~**139 tok/s**, $0; same
prompt and instruments; 3 × 3 per arm.

| Arm | Compiles | Gate pass | Median output tokens | Median size |
|---|---|---|---|---|
| `d0` Sonnet 5.5, effort high | 8/9 | 6/9 | 48,102 | 9,569 words, 37 knots |
| `d0g-off` Gemma, think off | **0/9** | 0/9 | 1,451 | none compiled |
| `d0g-on` Gemma, think on | **0/9** | 0/9 | 3,356 (incl. thinking) | none compiled |

- **The failures are ink syntax, and varied**, not one habit:
  - multi-branch conditionals as `{ cond: … | … }`;
  - tags after a divert;
  - `->->` with no tunnel;
  - `VAR` without a value;
  - function-call syntax on divert targets;
  - a choice condition wrapped round the label.
- **Thinking** roughly doubles the output and fixes none of it.
- **Volume.** Gemma writes **about 1/30 of Sonnet's volume**: a sketch, not
  a game.

**Implication.** As a bare-prompt ink author, the local model does not work
at all. The open G2 question is whether it works *inside* a loop with a
compile gate, or behind a **structured representation that code renders to
ink**. That design choice favours a schema-first pen: a JSON storylet table
compiled to ink by code.

## 4. Compile-repair experiment (Gemma)

Conditions: `studio-repair.mjs`, repair note `r0.1`. The note carries
**compiler errors only, with the offending lines quoted, and nothing about
design**. Same model, same conversation, at most 5 rounds, $0, **15 minutes
for 18 games**.

| Arm | Compiling after round 1 / 2 / 3 / 4 / 5 | Gate pass after rescue | Size kept |
|---|---|---|---|
| `d0g-off` | 3 / 6 / 8 / 8 / **9 of 9** | 1/9 | median 1.00 |
| `d0g-on` | 4 / 8 / **9** / 9 / 9 of 9 | 1/9 | median 1.00 |

- **The compile gate alone rescues every local game, honestly.** All 18
  compile within five rounds, and thinking-on converges faster. No repair
  bought compilation by deleting content: size was kept at about 100%. The
  repair script measures size *because* a model can "fix" a game by
  cutting what's broken.
- **Compiling is not playable, again.** **16 of 18** rescued games fail the
  graph gate, nearly all on **dead ends** (knots ending with no divert). The
  compiler reports these only as **warnings**, which `r0.1` didn't pass on.
  One game diverts to a misnamed start knot and **strands 11 knots**.
- **Size.** Rescued local games are **about 1/7 of Sonnet's size**: 9–23
  knots, 5–9K characters.

**Implications.**

- **Dead ends belong in the repair note as hard failures, not warnings.**
  The next layer of the loop hands the model the warnings *and* the walker's
  hard failures ("dead end at X", "unreachable Y").
- **Feedback form matters.** Exact, located, mechanical feedback converges.
  This matches the workshop's lesson on feedback form: direction, figure,
  band and technique ([[studio/lessons-from-the-witness-loop]]).
- **The guard was rescoped.** On this run the full-scan guard "failed" on a
  stock phrase that Gemma shares with **16 character scenario files**
  untouched since the branch was cut. The same stock phrase opens a
  `world.json` entry in both Weird Tales consultant packages
  ([[studio/weird-tales-consultants]]). A full scan cannot tell a leak from a
  cliché both sides always had. The guard now scans protected files
  *changed since the merge-base*; `--full` lists pre-existing matches
  without failing; the planted-text self-test still scans in full.

## 5. Qwen 3.5 27B arms

Conditions:
- **Model**: `qwen3.5:27b-creative`, dense 26.9B Q4_K_M.
- **Settings**: num_ctx **12,288**, temperature 0.95, top_p 0.92,
  presence_penalty 1.5.
- **Speed**: about **38 tok/s**, against Gemma's 139.
- **Fixed**: same prompt, instruments and repair note; the window was never
  widened.

| Arm | Bare compiles | Rescued by repair (corrected) | Gate pass | Repair stopped by window |
|---|---|---|---|---|
| `d0g-off` Gemma | 0/9 | 9/9 | 1/9 | 0 (49K window) |
| `d0g-on` Gemma | 0/9 | 9/9 | 1/9 | 0 (49K window) |
| `d0q-off` Qwen | 0/9 | **2/9** | 0 | **7/9** |
| `d0q-on` Qwen | 1/9* | **3/8** | 0 | 2 (plus 5 empty or truncated replies) |

\*The one Qwen game that compiled bare **never starts**: it has no top-level
divert, so every knot is unreachable.

- **Bare, Qwen is no better at ink than Gemma.** It makes the same error
  classes:
  - `~` used for non-assignments;
  - empty diverts;
  - tags after a divert;
  - knot headers carrying titles;
  - duplicate VARs.

  It writes larger games, up to 7K tokens without thinking.
- **The 12K window, not the model, decides the repair result.** Prompt,
  original game, errors and corrected game together overflow 12,288 tokens
  by round 2–3; 7 of 9 think-off runs stopped there. With thinking on,
  thinking spends the window: **five repair replies came back empty or cut
  off**.

**Implications.**

- **Context window is a design parameter of the loop**, not only of the
  model. A per-unit pen with small context (brief + adjacent units + state
  table) suits local models far better than whole-game repair.
- **Local seats are viable only at unit grain**, if at all.

## 6. Instrument faults found (and what each teaches)

| Fault | Found by | Fix | Lesson for the Author's instruments |
|---|---|---|---|
| Guard scanned nothing on Windows (`path.join` with an absolute path) | its own negative test | `path.resolve` | **a guard must be seen to fail** |
| Repair loop counted a round as rescued when it *compiled*, and an empty reply compiles | anomalous Qwen numbers | `validateDraft` runs first; `studio-repair-rescore.mjs` re-scored every banked round. **Qwen fell from 8 rescues to 5**; Gemma unchanged | rule 19's trap **again, in a new script**: every new instrument re-earns `validateDraft`-first |
| Repair size counter missed `==` knot headers (valid ink) | inspection | fixed | size metrics must count every legal form, or "size kept" lies |
| Full-scan guard flagged a stock cliché shared with untouched files | the Gemma run | scan changed files since the merge-base | separate *leak* from *shared cliché* |
| Situational choice rates weighted by memory-state count (16 vs 19,000) | analysis before reporting | rates withheld; per-authored-choice score planned | **don't report a number whose denominator differs by three orders of magnitude between games** |
| Shell heredocs stripped backslashes and corrupted 3 generated patches | broken regexes and literal newlines | code with escapes goes only through the editor or script files (rule 27) | operational, not design |

## 7. Summary: what d0 tells the Game Author

- **Declare structure against the pitch.** The bare model's default is a
  hub. Choosing a pattern is the designer's first real act
  ([[frameworks/ashwell-choice-patterns]]).
- **The walker is the first honest instrument.** Compile pass is nearly
  meaningless (MAGE). Dead ends, reachability and ending distribution are
  what count.
- **Dead ends are warnings to the compiler and failures to a player.** The
  loop must treat them as failures.
- **Work per unit, not per game.** This is the budget fix, the
  walk-completeness fix and the local-model fix in one.
- **The local model cannot author ink bare.** The compile loop rescues
  syntax but not play. A structured, code-rendered representation is the
  open path.
- **Choice quality is still unmeasured.** The per-authored-choice score is
  the next $0 step, and the first number that touches
  [[concepts/meaningful-choice]] directly.
