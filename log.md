---
title: Log
type: meta
status: draft
created: 2026-10-27
updated: 2026-10-27
---

# Log

Append-only, this month only. Earlier months: `log/YYYY-MM.md` (cold; read to check a point). Entries:
`## [YYYY-MM-DD] <op> | <title>`. All of October 2026 before the split is in `log/2026-10.md`.

## [2026-10-27] decision | The split: the Designer and its games
Colin's rulings on [[outputs/vault-v2-proposal]]: "1. Yes ... 2. Yes a fresh start. ... 4. Go with the walled with a hook and named agents so we can test it. If it fails we can move to it's own repo later. 5. Before the runs." On builds: LFS, or untracked with a backup, whichever connects better (the Designer reaches a game by path either way).

Done:
- **Out of Bounds moved out** to `D:\Project_Vaults\Games\out-of-bounds` (its own private repo, with Git LFS for hand-made binaries; build outputs and the old renders untracked, with the old renders kept in the archive repo's history). `games.json` registers it.
- **Research split by subject** (an agent's classification; the least-sure calls are listed in the game's decisions). 49 sources, their raw pointers, 3 syntheses and 3 world concepts went to the game's `research/` with `scope: project:out-of-bounds`. Kept here: `concepts/retro-futurism-and-atomic-age` (the handbook and design concepts draw on it) and `synthesis/desert-world-building-2026-10-20` (part design, part the game's tooling; split later).
- **Links:** 2,072 in the game rewritten (local pages as wikilinks, the Designer as `designer:` text), and 1,316 checked here (game pages as `game:` text). Both repos lint clean.
- **The walls, enforced:** `tools/hooks/wall.py` (PreToolUse) refuses every subagent except the named instrument-side agents (`.claude/agents/`: critic on Sonnet, playtest-analyst, pitch-setter, exploiter) access to `instruments/`, `outputs/instrument-candidates/` and `held-out/`. Unit test: 13 of 13. Live test: a Haiku subagent was refused the instruments and a root-level search, and allowed a concept page.
- **Tools:** `vaultlib` takes `--root`, and `vault.json` configures a repo; `build_index` writes a one-screen map (198 KB to 3.5 KB) and catalogues in `index/`; `lint` gains stale compiles (13 compiled pages found older than their concepts, never flagged) and game-repo scoping; `find.py` (frontmatter queries); `retire.py` (archive with supersession at both ends); `author.py` resolves games through `games.json`, `new` makes a wired game repo, and `wire` rewrites the wiring; packets name Designer pages by absolute path.
- **Schema:** `CLAUDE.md` v2 (157 lines: the map, the walls, scope and the membrane, conventions, memory and forgetting, operations as skills, working practices). The operations are skills in `.claude/skills/` (ingest, query, compile, fold, lint, audit, studio-sync, field-report, retire, new-game). The game template is `authoring/game-template/`. The log rotates monthly (`log/2026-10.md`).
- **Fresh repos:** this one starts with an import commit; the history to 01748f7 is the archived `colinfizgig/GameDesign`.

## [2026-10-27] decision | The repos published and the old one archived
On Colin's "go": `colinfizgig/GameDesigner` (private) created and pushed at `aba9c21`; `colinfizgig/OutOfBounds-Design` (private) created and pushed at `9562da7`, with 313 LFS objects (193 MB); `colinfizgig/GameDesign` archived (read-only) at `01748f7`. The Designer's local `.git` was cleared of the old history (764 MB to 2.8 MB). This also removed the leftover backup refs of an earlier history rewrite (`refs/original`, ending at `68ddc60`, "Colin's private references…"); that commit is still on GitHub in the archived repo, reachable by its SHA but on no branch.

## [2026-10-27] decision | The explainer page published to the user site
An illustrated, scroll-driven explainer of how the Designer works, built in Colin's site repo (`colinfizgig/colinfizgig.github.io`, folder `game-designer/`, branch `game-designer`, commit `6460ff6`), never in this repo. Mid-century cartoon-modern art (Revisions 1–4b: line over field, colour gathered at the point of interest, captions set into the page's white in the top corners), synthesised Web Audio stingers, a film slot for a future Out of Bounds timelapse, and `seed.md`. Opened as PR #19 into `master`, which Pages serves; Colin merges it. The README's "How it works, and why" links to it. `.claude/launch.json` gains `designer-explainer` (port 8770) for local review.

## [2026-10-27] decision | Out of Bounds V1 on the README and the drive-in screen
Colin's video, *Out of Bounds V1* (https://youtu.be/Cf65bPXcp3k), now heads this README as a linked thumbnail. It also plays on the explainer's S6 drive-in screen, which was the film slot until now (site commit `2b08d25`, PR #20 into `master` for Colin to merge). The footage was recorded in the game repo's film build of the greybox.
