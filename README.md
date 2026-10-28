# The Game Designer

[![Out of Bounds V1: a day in the town of the first game made here](https://img.youtube.com/vi/Cf65bPXcp3k/maxresdefault.jpg)](https://youtu.be/Cf65bPXcp3k)

*Out of Bounds V1, the first game made with the Designer.* [Watch on YouTube](https://youtu.be/Cf65bPXcp3k).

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

## How it works, and why
An illustrated version is at **https://colinfizgig.github.io/game-designer/**.

**The problem it answers.** A model asked to design a game reaches for the average of everything it has read. It
has no memory between sessions, no way to tell lore from findings, and no record of what its last idea did to a
player. If you grade its work with a rubric it can see, it learns to satisfy the rubric instead of the player. And
if one big file holds every project's history, each new idea gets anchored to the last game.

**The answers, one per failure:**

| Failure | What the Designer does | Why it can work |
|---|---|---|
| Average taste, ungrounded claims | Sources compile into concepts, each claim graded (empirical, meta-analysis, practitioner, theory, speculation) | The Author can lean on findings and treat lore as lore; contradictions are named, not smoothed over |
| No memory | The wiki is the memory: compiled once, kept current, cross-linked | Knowledge compounds instead of being re-derived each session (the LLM-wiki idea) |
| Teaching to the test | The Goodhart wall: craft guidance (handbook) and measurement (instruments) are written separately, and a hook keeps author seats out of the instruments | A measure the author never sees can still tell you something |
| Imitating its own drafts | The exemplar wall: generated game text is never an example of good work | Stops the model learning from its own output |
| One voice for everything | The studio: stages with checkable sections, versioned role skins, a Director, stances run blind to each other, a critic on another model | Several narrow seats disagree usefully; one generalist agrees with itself |
| Ideas built before they're tested | Test the core alone first: a cold read beside controls, then a toy played by fresh agent panels to a fourth pass, with the decision rule fixed in advance | Dead ends die cheaply, before humans' time is spent |
| Improvement by accumulation | Folds: one grounded change at a time, with a pre-registered prediction, then measured | You learn which change helped; the Author improves by a ratchet |
| Context flooded by history | Two memory tiers: a small hot memory (standing, accepted designs, the index map) and a cold archive (logs, `archive/`); retire, never delete | Sessions load what still binds, and the history is still there to check |
| Bleed between games | One repo per game; knowledge flows down read-only; only lessons flow up, abstracted, as field reports | Each game is free to be itself, and the Designer learns only what generalises |

**What makes it work in practice:**
- the human stays the director: vision is theirs, means are the team's, and every suggestion's fate is logged;
- most agent work runs as subagents in one session, so it's cheap enough to run panels often;
- the tools are small: an index, a lint, a find, a retire, a stage driver and a hook.

**How it could get better:**
- **Measure the walls.** Count the hook's refusals over time. Move the instruments to their own repo if anything
  leaks.
- **Audit provenance monthly.** Track the rate at which sampled claims hold up against their raw pages.
- **Close the loop with humans.** Agent panels lean toward going on, so check them against outside players once a
  game is workable.
- **Package the studio as a plugin** at the second game, so a new game repo installs the studio rather than
  pointing at a folder.
- **Let lessons accumulate across games** before they change the Author. Two games agreeing beats one game
  insisting.
- **Recompile on dependency, not memory.** Lint already flags stale compiles; a scheduled pass could clear them.

To build your own version without any of these files, start from [[SEED]].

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
