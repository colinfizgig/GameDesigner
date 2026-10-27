# The Game Designer: a seed

A pattern for building an AI game designer that learns from the design literature and from the games it helps
make. This is an idea file. Paste it into your own LLM agent (Claude Code, Codex, or similar) and build the
specifics together: your folders, your genres, your tools. It describes the shape and the reasons, not one fixed
implementation. It grew out of a working setup, where an *LLM wiki* (a markdown knowledge base the agent writes and
maintains) turned into something more specific.

## The idea in one paragraph
Keep two kinds of repository.
- **One Designer:** what is known about making games, compiled from sources into graded concepts, then into craft
  guidance for an AI author and, separately, into ways of observing its work. It also holds the studio: the roles
  and stages the author works through.
- **One repo per game:** that game's memory, design, research and builds.

Knowledge flows down from the Designer into each game as read-only grounding. Experience flows up only as
*lessons*: short, abstract claims with their evidence. Change the author one measured step at a time. Forget on
purpose: keep a small hot memory, archive the rest, and never delete.

## Part 1: the Designer is a knowledge compiler
```
raw sources → source pages → concepts (claims graded by evidence) → handbook (how to make)
                                                                  ↘ instruments (how work is observed)
handbook → roles and stages of the studio → the author's work on real games → lessons → field reports → concepts
```
- **Raw** is immutable: papers, text extracts with page markers, pointer notes for web sources. Never edited after
  ingest.
- **Source pages** summarise one source in your own words, with 4–10 key claims, each with a page number and an
  evidence grade: empirical, meta-analysis, practitioner, theory, speculation. Grading is what lets the author tell
  lore from findings.
- **Concept pages** are the working vocabulary (meaningful choice, flow, pacing, the eerie…). Each has a definition
  in your words, graded claims, the contradictions between sources called out by name, and a closing **Use**
  section in two halves:
  - what a designer *does* with the concept;
  - how it could be *observed or measured*.
- **The handbook** is imperative craft guidance compiled from the concepts' first halves. It is the only knowledge
  the author's seats load.
- **The instruments** are rubrics, checks and playtest protocols compiled from the concepts' second halves. The
  author never sees them.
- **Compiled pages record what they were compiled from.** When a source page changes, the compiled page is stale.
  A tool should flag that, so pages are recompiled, never silently edited.

## Part 2: the walls (keep these, whatever else you change)
1. **The Goodhart wall.** The author learns how to *make* a meaningful choice, never how a judge *scores* one. Craft
   guidance and measurement are written separately, in different words. Instrument folders are closed to every
   author seat. Enforce it with tooling where you can: a hook that refuses author-side agents access to the
   instrument folders, and named agents for the measuring seats. Otherwise your measurements quietly stop meaning
   anything.
2. **The exemplar wall.** Text a model generated for a game never becomes an example of good work in the handbook,
   the concepts or the instruments. Games may describe what happened; they don't get quoted as models.
3. **Write the wanted manner.** Guidance that names a bad behaviour tends to plant it. Describe what to do.
4. **Concepts and names, not prose.** Name frameworks and their authors; summarise in your own words; quote
   sparingly, and never in anything the author loads.

## Part 3: the studio (how the author makes a game)
- **Stages,** each a document with required sections that a checker can verify:
  - **S0:** pitch and brief, from an interview that asks about play before feeling;
  - **N:** the nugget, the smallest idea that has to work;
  - **S1:** a rough design that can be played on paper;
  - **S2:** a worked design, with units, puzzles, world and text;
  - **S3:** a build hand-off for a named engine;
  - **S4:** playtest and revision.

  Between stages, the human riffs; directions are logged in their own words and sorted into *vision* (theirs to
  change) and *means* (open to the team).
- **Skins** are versioned role prompts with four possible sides:
  - **author:** lead designer, puzzle-smith, world-builder, writer, technical designer;
  - **instrument:** critic, playtest analyst, exploiter, pitch-setter;
  - **consultant:** historical or genre masters giving notes in their terms;
  - **voice.**

  A **Director** runs each stage: it plans the seats, puts ideas in front of play early, reads where the seats
  agree, asks the human few questions, and keeps the record closed. **Stances** are named design tastes the
  Director can lean on. Run the same stage under two stances, blind to each other, to see the space.
- **Critique and testing run as separate agents.** The critic reads with authorship stripped, ideally on a
  different model. Playtests use fresh agent panels, with each player given only its own packet and never source
  code it could read the answer from. The rule that turns results into a decision is fixed *before* the results
  come in. Agent panels lean toward going on and toward agreement: treat them as directions, and bring in humans
  once ideas are workable.
- **Test the core by itself before building.**
  - A cold read: the idea, said plainly, beside control pitches. Do readers want to play it? Can they say what
    they'd do?
  - The smallest playable toy of the core loop, played by fresh agents through several passes, not just the first.

## Part 4: change the author one step at a time
A **fold** is one proposed change to a skin or stage. It has:
- grounding in concepts (literature or lessons, never a judge's own wording);
- a pre-registered prediction: which measure should move, which way, what counts as failure, and the noise floor;
- its risks;
- after measurement, its outcome.

Apply one, measure it on real work, then the next. Version the skins, with a note on why each version changed. The
author gets better by a ratchet, not by accumulation.

## Part 5: memory, and forgetting on purpose
- **Hot memory** is what sessions load: the schema, a one-screen index map, the handbook and skins, and per game,
  a short **standing** page of what still binds. That page holds the vision, the human's standing directions (each
  marked vision or means), the rulings, a short "ruled out" fence, and the open questions. It is not the history.
- **The archive** is append-only logs and `archive/` folders. Read it to check a point, and leave it out of
  indexes and searches.
- **Retire, never delete.** A superseded page moves to `archive/`, with "superseded by" and "supersedes" written at
  both ends and links repointed, so nothing breaks.
- **Lock-in follows polish.** Until a game reaches a playable, enjoyable landmark, almost everything except its
  purpose and core is harvest: old ideas a fresh attempt may carry, adapt or drop. More locks in after.
- **Catalogues scale by levels:** a short map, then one catalogue per folder, then a frontmatter query tool. A
  single flat index stops fitting in context somewhere near a thousand pages.
- **Audit provenance monthly.** A separate agent samples graded claims and checks them against the raw pages they
  cite. Summaries of summaries drift.

## Part 6: the game repos
Each game repo holds:
- `brief` and `standing` (hot);
- the logs (direction, decisions, uptake of every suggestion with its ruling);
- `design/` with `archive/`;
- `research/` about *that game's world*: its period, places, technology, references. Scope follows the subject: a
  source about how games work goes to the Designer, even if a game prompted it;
- `playtests/`, `drafts/` and builds (large binaries in LFS, rebuildable outputs untracked);
- `lessons/`, the only way up.

The game's settings attach the Designer read-only and wire the same wall hook. References across repos are plain
text (`designer:concepts/flow`, `game:<slug>/standing`), so neither side breaks when the other changes.

## Part 7: operations (make each one a skill, loaded only when used)
- **ingest:** a source into raw, a source page and concept claims, with contradictions called out;
- **query:** answer from the wiki with citations, and file good answers;
- **compile:** handbook or instruments from concepts, inside the walls;
- **fold:** one grounded, pre-registered change;
- **lint:** broken links, orphans, missing frontmatter, stale compiles, wall breaches, scope drift;
- **audit:** provenance sampling;
- **field-report:** a game's lesson into the Designer;
- **retire:** archive with supersession;
- **new-game:** a wired game repo from a template.

Log every operation with a parseable header: `## [date] op | title`. Rotate the log monthly.

## What to decide with your agent
- Your scope: genres, media, engines.
- Your first twenty sources, and the concepts they seed.
- Your evidence grades and folder names.
- How you measure: which instruments, which panels, and when humans come in.
- Whether the studio's stages fit how you work, or need renaming.
- What your first game is. It is also the test bed for the designer.

Start small: one game, a dozen concepts, three skins, one stage, one wall hook. Let the structure grow from what
the work needs.
