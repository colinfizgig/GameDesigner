---
name: field-report
description: Take a lesson from a game repo's lessons/ folder into the Designer as a field report, then into concept claims or a fold. Use when a game repo has new lessons, or Colin asks what a game has taught the Designer.
---

# Field report: a lesson comes up from a game

Lessons are the only way anything from a game reaches the Designer (`CLAUDE.md` §4).

1. Read the lesson in the game repo (`<game>/lessons/<date>-<slug>.md`; paths are in `games.json`). It should hold:
   - a claim in our words, abstracted from the game;
   - the evidence, described, never quoted;
   - the evidence's strength;
   - the game repo's SHA.

   If it quotes generated game text, or only restates the game's own design, send it back. Don't ingest it.
2. Snapshot it to `raw/games/<slug>/<lesson>@<sha>.md`.
3. Write `field-reports/<slug>-<date>-<lesson>.md` (`type: field-report`, `scope: design`). It holds:
   - the claim;
   - the evidence and its grade: agent panels are `[P]` at best unless the design was pre-registered; Colin's play
     is `[P]`; outside players with a fixed protocol are `[E]`;
   - the game reference, as plain text: `game:<slug>/...`;
   - what it confirms or contradicts in the concept pages.
4. Update the concept pages: graded claims, with `> [!contradiction]` or `> [!studio]` callouts as needed. If it
   suggests the Author should behave differently, draft a fold.
5. Log it as `field-report`.
