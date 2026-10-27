---
title: Vault v2 — the Designer and its games, split
type: meta
status: applied
domains: [process, llm-authorship]
tags: [schema, architecture, proposal, memory, scope]
created: 2026-10-27
updated: 2026-10-27
---

# Vault v2: the Designer and its games, split

A proposal, written from Colin's questions of 27 October:
- how old tracks can be forgotten;
- how game research can be kept apart from designer research;
- whether games should live in their own repos;
- whether to rebuild the vault as a cleaner Master Designer.

Nothing here is applied yet.

## What the vault has become
The vault started as a generic LLM wiki ([[raw/LLMWIKI]]). It is now something narrower: a **design-knowledge
compiler**. The flow runs:
1. raw sources;
2. source pages;
3. graded concepts;
4. two walled outputs: the handbook (how to make) and the instruments (how it is judged);
5. skins and stages;
6. folds, measured on real projects;
7. lessons back from those projects.

Out of Bounds was the first project, and the test bed: "The point of the game was to test the designer on a complex
concept" (Colin, 27 October). The schema should describe this flow, not the generic wiki.

## What is going wrong, measured 27 October

| Symptom | Evidence |
|---|---|
| Game history floods and anchors new work | Every stage loaded the direction log and decisions: about 320 KB. Fixed for now by `standing.md`. |
| Game research mixed into design research | 46 of 303 sources mention Out of Bounds; about 50 are about Route 66, uranium, 1957, Googie or town machines. 10 of 12 synthesis pages and 18 of 155 concept pages mention it. |
| Game builds weigh the knowledge base down | About 440 of the 475 MB tracked, and most of the 764 MB packed history, is Out of Bounds .blend and PNG. |
| Catalogue and log too big to load | `index.md` is 198 KB and `log.md` is 200 KB. At 900 pages the vault is near the scale where commenters report the flat-index pattern failing. |
| Superseded work only half-retired | Until today, 56 old design versions sat beside the accepted ones. The accepted S2 document exists twice (219 KB each). |

Real duplication in the research is low: two near-duplicate title pairs, no orphan concepts, and six weakly linked
sources. The problem is **scope**, not redundancy.

## The shape: two repos and a membrane

### 1. The Designer (this repo, slimmed)
- **Holds:**
  - the knowledge: sources, concepts, frameworks, lit, synthesis;
  - `handbook/` and `instruments/`;
  - the studio: skins, stages, stances, engines, `author.py`;
  - the folds;
  - `held-out/` (ignored).
- **Scope rule:** a page belongs here if it is about how games, play, puzzles or stories work. A page about the
  world a game is set in (its period, places, technology, references) belongs to the game. Scope is decided by
  subject, not by which project caused the ingest.
- **Never holds:** game builds, game drafts, or a game's direction history.

### 2. One repo per game (e.g. `OutOfBounds-Design`)
- **`memory/`:** brief, `standing.md` (hot), direction log, decisions, uptake, harvest (archive).
- **`design/`**, with `design/archive/`.
- **`research/`:** the game's own small wiki in the same page conventions, with
  `scope: project:<slug>`. The 50 or so world sources and the six `out-of-bounds-*` syntheses move here.
- **`playtests/`, `drafts/` and `builds/`.** The heavy binaries go under Git LFS, or stay untracked with a
  backup.
- **`lessons/`:** the outbound valve (below).
- **A short `CLAUDE.md`:** the game's rules, and that the Designer is read-only.

The engine repos (the Godot project) stay separate and read-only to the Author, as now.

### The membrane: one-way valves
- **Down: the Designer to the game.** The studio and the handbook, read-only. A game session runs in the game repo
  with the Designer added through `permissions.additionalDirectories`, plus a deny rule on editing it.
- **Up: the game to the Designer.** Only through **lessons**:
  - a lesson is an abstract claim in our words, with its evidence described (never game text, per the exemplar wall)
    and the game repo's commit SHA;
  - the Designer ingests lessons the way it now studio-syncs from Ships of Thespis: a dated snapshot, then a source
    page of a new type, `field-report`, then concept claims tagged with the evidence they rest on;
  - a lesson that changes the Author's behaviour becomes a fold, as now.

  This is the only path from a game into the Designer, and it is how "abstract it out to the designer" happens.

### The Goodhart wall after the split
Claude Code offers only soft walls on Windows:
- **Deny rules** cover the Read, Grep and Glob tools and common shell reads, but not `git show` or scripts.
- **The OS sandbox** needs WSL2.
- **A PreToolUse hook** can see which named subagent is acting.

So:
- the critic and the playtest-analyst become **named subagent definitions** (`.claude/agents/critic.md` and
  `.claude/agents/playtest-analyst.md`, each with its model and tools);
- a hook blocks reads of `instruments/` and `held-out/` unless the acting agent is one of them.

This is stronger than today's honour system. A third, instruments-only repo is the hard wall, worth doing only if a
leak is ever found.

## The forgetting rule (memory in tiers)
Following the ADR practice (records never deleted, marked superseded, linked both ways) and the tiered agent-memory
literature (hot memory, archive, consolidation):
- **Hot:** `standing.md` per game, and the accepted design documents. Stages load only these. Kept current at each
  riff, by the Director.
- **Archive:** append-only logs, and `archive/` folders. Read only to check a point. Excluded from default search.
- **Retire, don't delete:** a `tools/retire.py <page> --by <newer>` moves a page to `archive/`, writes
  `superseded_by:` on the old page and `supersedes:` on the new, repoints links, and logs it. Lint checks that both
  ends exist.
- **Lock-in follows polish** (Colin's rule): before a game reaches a playable, enjoyable landmark, everything except
  its purpose and nugget is harvest. After it, more locks in.
- **Logs rotate monthly** (`log/2026-10.md`). `index.md` becomes a one-screen map, with one catalogue per folder.

## Missing functions the research points to
1. **A hierarchical index:** the map, then the catalogues. Flat indexes stop fitting in context as a wiki grows.
2. **Frontmatter search:** a small `tools/find.py` that queries by type, scope, domain, status and `feeds`, so
   sessions query instead of loading the catalogue. Proper search is the base pattern's own advice past small scale.
3. **Staleness by dependency:** any compiled page (handbook, instrument, skin, standing) whose `compiled_from`
   pages changed after it was compiled is flagged stale automatically. Today this is done by hand for the handbook
   only.
4. **A provenance audit:** a separate agent samples graded claims each month and checks them against the cited raw
   page. Critics of the pattern call this failure "knowledge-base poisoning": summaries of summaries drifting from
   their sources. The corrections in synthesis v1 on 27 October show the drift is real here too.
5. **A hot file for the Designer itself:** the current spec version, folds in flight, open measurements. The
   Designer's own `standing.md`.
6. **Operations as skills.** Today `CLAUDE.md` carries every procedure on every load. As skills, each loads only
   when invoked: ingest, compile, fold, lint, studio-sync, lesson, retire. `CLAUDE.md` keeps the schema, the walls
   and the map, under about 200 lines, as Claude Code's documentation recommends.

## Migration
- **History:** start both new repos with an import commit that names the old repo's SHA. Archive the old repo
  (private, intact) as the history of everything. The new repos start small. No history rewriting.
- **Order, before the rethink runs:** the runs will create many files that would otherwise have to move.
  1. Classify the research by scope (an agent pass, reviewed by Colin).
  2. Make the game repo and move its folders.
  3. Slim the Designer and write `CLAUDE.md` v2 with the skills.
  4. Add the index split, `retire.py`, `find.py`, the staleness check, and the named critic agents with the hook.
  5. Check that a run's packet resolves across the two repos, then start the runs.
- **Later:** package the studio as a private Claude Code plugin, so a new game repo installs it rather than
  pointing at a folder. Worth doing at the second game, not the first.

## Decisions for Colin
1. The split as shaped here (Designer plus a repo per game, with lessons as the only way up)?
2. A fresh start for the new repos with the old one archived, or history kept by rewriting?
3. Game builds: Git LFS, or untracked with a backup?
4. Instruments: walled by hook and named agents now, or in their own repo now?
5. Do it before the rethink runs (recommended), or after?

## Sources consulted
- Karpathy's pattern ([[raw/LLMWIKI]]), and commentary on running it at scale: the flat index, skipped lint, and cost
  (remio.ai, "Karpathy's LLM Wiki pattern … actually running", accessed 2026-10-27).
- Critiques of drift and poisoning in compiled wikis (search summaries, 2026-10-27; the primary post was not
  reachable).
- ADR supersession practice: Backstage architecture-decision docs; TYPO3 nr-llm ADR lifecycle (links written at both
  ends).
- Tiered agent memory and consolidation: the MemGPT tiers as summarised in *A practical guide to memory for
  autonomous LLM agents* (Towards Data Science); FadeMem (arXiv 2601.18642); *Human-Inspired Memory Architecture*
  (arXiv 2605.08538).
- Claude Code documentation (memory, permissions, settings, sub-agents, hooks, skills, plugins, sandboxing), read
  2026-10-27 by a guide agent.

## Outcome (27 October)
Colin ruled: the split, yes; a fresh start; LFS or untracked builds, whichever connects better; instruments walled by a hook and named agents first; before the runs. Applied the same day ([[log]]). The plugin packaging waits for the second game. The shareable one-file description Colin asked about is [[SEED]]: an idea file anyone can paste into their own agent (no research content, no files needed).
