---
name: studio-sync
description: Sync the read-only mirror of the Ships of Thespis repo: snapshot changed studio docs and update studio/ pages. Use when Colin says the repo moved, or before drafting folds for the designer spec.
---

# Studio-sync (Ships of Thespis)

The repo (`E:\projects2\Ripples_Colin_Riffs\1_Ships of Thespis\Ships_of_Thespis`, branch `game-designer`) is read-only.

1. Read the studio spec (`docs/experiments/game-designer-studio.md`) and the status log. Note the commit SHA.
2. Snapshot each changed doc to `raw/studio/<file>@<sha>.md`.
3. Update the `studio/` pages, always with the SHA. Mark any finding that confirms or contradicts a concept page
   with a `> [!studio]` callout on that page.
4. Log it as `studio-sync`.
