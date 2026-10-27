---
title: "Jefferies (2018), Shadows of Doubt DevBlog 10: Gameplay Loop"
author: "Cole Jefferies (ColePowered Games)"
year: 2018
venue: "ColePowered Games developer blog, 30 October 2018"
url: https://colepowered.com/shadows-of-doubt-devblog-10-gameplay-loop/
accessed: 2026-10-17
license: "developer copyright (concepts only)"
kind: "developer devlog (pre-release, text with images)"
---

# Pointer: Jefferies (2018), Shadows of Doubt DevBlog 10

Pointer note only. No source text is copied here. A text post of roughly
1,300 words with screenshots and GIFs, written about four and a half years
before Early Access (April 2023). The author flags much of it as early and
likely to change. Later devlogs (#15 onward, on itch.io) are mostly video and
were not usable as text.

## Our notes

- On city load the simulation fast-forwards a day (about sixty times speed)
  until the first killing has happened, so the player never waits for the
  case to start.
- The killer is an ordinary simulated citizen. It picks a victim from its own
  acquaintances, tails them until they are alone, kills (knife only at this
  stage), then carries the weapon home and hides it. Nothing is scripted; any
  citizen could kill any other, and witnesses may or may not notice.
- Discovery is guaranteed by a ladder of fallbacks: citizens who see signs of
  forced entry break routine to look; citizens who hear a scream go to look;
  last, the smell reaches neighbours. The finder's name and address go to the
  player, and the finder waits outside for a while.
- At the scene the player seals it, inspects the body, wound and door damage;
  a coroner's report (blood, DNA, prints, time of death) arrives after about
  two in-game hours.
- Questioning: citizens are asked where they were and whom they saw. They
  remember people they know, and people out of place (a stranger in their
  building), better than others. Answers become timelines that can be plotted
  as routes on a map.
- Every person, place and object has a case folder that can be pinned to a
  corkboard and joined by "facts" (strings).
- An "incrimination" flow: sources such as the wound emit it; it travels along
  links, each capped by a reliability value; strength, reliability and
  direction are drawn on the string. The player's job is to steer the flow
  onto one suspect. At this stage only the weapon is strong enough to convict.
- Two routes into a suspect's home: a warrant (costs paperwork and time; the
  suspect may move the weapon meanwhile, planned) or illegal entry by
  lockpick or vent, after learning the suspect's habits. Illegal entry
  confirms a hunch but its evidence cannot be used in the case.
- Caught trespassing: no combat or death; the player is escorted out and
  reprimanded. Planned penalties (budget cuts, bad detective traits, bad
  press) were mostly not built yet.
