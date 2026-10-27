# The Game Designer

The design knowledge and working studio of a **Game Author**: an AI designer-writer that takes direction from
Colin and comes back with good game design and narrative. It started on the
[LLM-Wiki pattern](raw/LLMWIKI.md) and has become a design-knowledge compiler. Sources become graded concepts.
Concepts compile into a handbook (how to make) and instruments (how work is observed). These shape the Author
Studio's skins and stages. Folds change the Author one at a time and are measured on real games. Lessons from those
games come back as field reports.

The schema is [[CLAUDE]]: any session working here reads it first. The map is [[index]], and the history is
[[log]]. To share the whole setup without the files, give someone [[SEED]]: a one-file idea
prompt for their own agent.

**Games live in their own repos**, listed in `games.json`, by default in `D:\Project_Vaults\Games\<slug>\`. Each
holds its memory (brief, standing, logs), design, world research, playtests and builds. Each reads this repo but
never writes to it, and sends back only lessons. The first game, *Out of Bounds*, moved out on 27 October 2026. The
history from before the split is in the archived repo `colinfizgig/GameDesign`.

## Shape

```
raw/            immutable: papers (+ text extracts, private), web pointers, studio snapshots, game lessons
sources/        one page per source: graded claims, page-cited
concepts/       the working vocabulary; each ends with "Use: Author side / Instrument side"
frameworks/     MDA, GameFlow, PENS, Ashwell's patterns, GAVEL, the Level Design Book…
lit/            people and bodies of work
synthesis/      cross-cutting essays and filed answers; the overview; the research agenda
studio/         read-only notes on the Ships of Thespis repo (with commit SHAs)
field-reports/  lessons from the games, taken in (with the game's SHA)
handbook/       AUTHOR-FACING: the grounding loaded into the Author's seats
instruments/    MEASUREMENT: never shown to the Author (the Goodhart wall, enforced by a hook)
outputs/        fold candidates; instrument candidates; plans
authoring/      the Author Studio: stages, skins (versioned), stances, engines, the game template
held-out/       git-ignored: sealed pitches and controls
index.md, index/  the one-screen map, and the generated catalogues
log.md, log/    this month's log, and earlier months
tools/          build_index, lint (with stale compiles), find, retire, author (the studio driver), hooks/wall.py
.claude/        skills (the operations), agents (the instrument-side seats), settings (the wall hook)
```

## Things to say to the LLM
- **Ingest:** "Ingest this paper / URL." Design knowledge is filed here; a game's world research goes to that
  game's repo.
- **Ask:** "What does the vault say about delayed consequences in ink?"
- **New game:** "New game: <title>. Pitch: …" It makes a game repo wired to this one (`author.py new`).
- **Direct, or author in stages:** run in the game's repo: "Run S1 on <game>", or "Run it once under each stance".
- **Test before building:** "Can we test <idea> by itself?" The decision rule is fixed first on the instrument
  side; then fresh agent panels run as subagents.
- **Lessons:** "What has <game> taught the Designer?" Its `lessons/` become field reports and, where they warrant,
  folds.
- **Compile, fold, lint, audit, retire, studio-sync:** each is a skill in `.claude/skills/`.

## Using the handbook in the Ships of Thespis studio
The handbook pages are written to be loaded into the Author's context, whole or a page at a time. Loading any of
them into the designer spec is itself a **fold**: one at a time, then measure (repo rules 10, 11 and 31). Strip
the `[[links]]` and the frontmatter when compiling. Never load `instruments/`.

## Obsidian
Open `D:\Project_Vaults\GameDesign` as a vault, and each game repo as its own vault. Links are folder-qualified
(`[[concepts/agency]]`). References across repos are plain text (`game:out-of-bounds/standing`,
`designer:concepts/flow`). The Dataview plugin is useful for querying frontmatter.
