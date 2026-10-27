---
name: new-game
description: Start a new game repo wired to the Designer. Use when Colin begins a new game project.
---

# Start a new game

1. Run `python tools/author.py new <slug> --title "<Title>" --engine <engine> [--path <dir>]`. The default path is
   `../Games/<slug>`. It copies `authoring/game-template/`, registers the game in `games.json`, and writes the
   game's `.claude/settings.json`. That file makes the Designer readable but not editable, wires the instrument-wall
   hook, and copies the instrument-side agents.
2. In the new folder, run `git init`. Ask Colin before creating a remote. Then make the first commit.
3. Open sessions for the game in the game repo. The Designer is attached there as a read-only directory.
4. Run S0 with `python tools/author.py stage <slug> S0`, which follows `authoring/README.md`.
5. Log it as `direct | new game <slug>` here, and start the game's `direction-log.md` with Colin's words.
