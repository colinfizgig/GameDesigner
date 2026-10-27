---
title: "Jefferies (2018): Shadows of Doubt DevBlog 10: Gameplay Loop"
type: source
status: draft
domains: [systems, mechanics, structure, narrative]
evidence: practitioner
tags: [shadows-of-doubt, colepowered, simulated-city, npc-routines, emergent-cases, procedural-mystery, witness-memory, evidence-board, trespass, discovery-guarantee]
sources: []
citation: "Jefferies, C. (2018, October 30). Shadows of Doubt DevBlog 10: Gameplay loop. ColePowered Games. https://colepowered.com/shadows-of-doubt-devblog-10-gameplay-loop/"
url: https://colepowered.com/shadows-of-doubt-devblog-10-gameplay-loop/
raw_artifact: raw/web/jefferies-2018-shadows-of-doubt-devblog-10.md
license: "developer copyright (concepts only)"
created: 2026-10-17
updated: 2026-10-17
---

# Jefferies (2018): Shadows of Doubt DevBlog 10: Gameplay Loop

**Citation.** Jefferies, C. (2018, October 30). Shadows of Doubt DevBlog 10:
Gameplay loop. ColePowered Games.
https://colepowered.com/shadows-of-doubt-devblog-10-gameplay-loop/

> [!note] Locators
> Web devlog, no page numbers. Claims cite "n.p." and name the part of the
> post (murder, discovery, scene, questioning, case board, entry).

## Summary

The solo developer of *Shadows of Doubt* (ColePowered Games, Early Access
2023, 1.0 in 2024) walks through one whole case as the systems stood in 2018.
A murder is not authored: an ordinary simulated citizen picks a victim among
its acquaintances, follows them until they are alone, kills them and takes the
weapon home. A ladder of fallback rules makes sure someone finds the body. The
player then works from what the world holds: the body and the door, a
coroner's report, and the memories of citizens, who recall faces they know and
strangers who looked out of place. Evidence is pinned to a board and joined by
links, and a visible "incrimination" quantity flows along those links,
weighted by how reliable each one is. To reach the weapon, the player either
waits for a costly warrant or breaks in, which is quick but yields evidence
that cannot be used. It is the clearest text statement we found of the game's
core loop, but it is early and much of it changed.

## Key claims

1. **The case starts itself.** On load the city runs at about sixty times speed until the first killing, so play opens on a fresh crime (Jefferies, 2018, n.p., murder). [P]
2. **The killer is a citizen, not a script.** It chooses from its own acquaintances, waits for the victim to be alone, and hides the weapon at home; any citizen could kill any other (n.p., murder). [P]
3. **Discovery is guaranteed by fallbacks, not by a cutscene.** Signs of forced entry, then a heard scream, then smell pull citizens off their routines to the scene; in limited testing the body was always found (n.p., discovery). [P]
4. **Witness memory is selective in a legible way.** Citizens remember acquaintances and out-of-place strangers better, so a stranger in a building is the strongest kind of sighting (n.p., questioning). [P]
5. **Testimony becomes geometry.** Answers are stored as timelines and drawn as routes on the city map, so alibis can be compared in space (n.p., questioning). [P]
6. **Deduction is made visible as a flow.** Evidence emits incrimination, links pass it on capped by their reliability, and each string's colour, width and motion show amount, reliability and direction (n.p., case board). [P] Whether this helps players reason, or lets them follow the meter instead of thinking, is untested here. [S]
7. **The lawful route and the transgressive route trade off.** A warrant costs paperwork and time, and the suspect may act meanwhile; breaking in by lockpick or vent is fast but only confirms a hunch, since what is found that way is inadmissible (n.p., entry). [P]
8. **Trespass is punished socially, not lethally.** Caught intruders are escorted out and reprimanded; budget and reputation penalties were planned (n.p., entry). [P]

## Methods and limits

- One developer describing his own work in progress, four and a half years
  before Early Access, from what he calls limited testing. Knife only; warrants
  and most penalties not yet built.
- The released game differs: the player became a freelance private
  investigator, evidence widened to fingerprints, camera footage and more,
  citizens turn hostile when they catch illegal acts, and a solved case hands
  over to a new killer (per the game's Wikipedia entry, accessed 2026-10-17;
  not ingested). The warrant route does not appear to have survived.
- No player data, and no measure of whether the incrimination meter worked.
- Reviewers of the release found cases formulaic and NPC behaviour unreliable
  (same secondary report). The devlog cannot speak to that.

## What this gives the Game Author

- A schedule can produce the event. Let a rule acting on routines (alone,
  acquainted, at home) make it happen, and author the rules that make sure it
  is noticed.
- Build a ladder of fallbacks so a key discovery always happens, each rung
  slower and coarser than the last.
- Make witnesses fallible by a rule players can learn: familiar faces and
  people out of place are the ones remembered.
- Turn testimony into routes on a map, so the player compares lives in space.
- Offer a slow lawful route and a fast transgressive one, and let the fast one
  tell the player something without settling the matter.

## Feeds

- [[concepts/emergent-dynamics]] (primary)
- [[concepts/embedded-vs-emergent-narrative]]
- [[concepts/clockwork-worlds-and-schedules]]
- [[concepts/mystery-structure-and-clue-economy]]
- [[concepts/multiple-solutions-and-systemic-design]]
- [[concepts/drama-management]]
- [[concepts/feedback-and-legibility]]
- [[concepts/environmental-storytelling]]
