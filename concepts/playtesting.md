---
title: Playtesting
type: concept
status: draft
domains: [playtesting, process, evaluation]
feeds: [handbook, instruments]
evidence: practitioner
tags: [design-hypothesis, observation, think-aloud, telemetry, blind-protocol, suggestions-as-symptoms, human-sessions]
sources: ["[[sources/ambinder-2009-valve-playtesting]]", "[[sources/desurvire-2004-hep-heuristics]]", "[[sources/sweetser-wyeth-2005-gameflow]]", "[[sources/holmgard-2019-procedural-personas]]", "[[sources/cormio-2024-design-approaches-conversations]]", "[[sources/level-design-book]]", "[[sources/mda-framework]]", "[[sources/medlock-2002-rite-method]]", "[[sources/fullerton-game-design-workshop]]", "[[sources/birdwell-1999-valve-cabal]]", "[[sources/weinbaum-2015-eastshade-tissue-testing]]", "[[sources/van-dongen-2018-finding-enough-playtesters]]", "[[sources/sigman-2005-paper-prototyping]]", "[[sources/lorenz-2011-social-influence-wisdom-of-crowds]]", "[[sources/kahneman-sibony-sunstein-2021-noise]]"]
created: 2026-10-08
updated: 2026-10-29
---

# Playtesting

## Definition

Putting a working version of a game (or one part of it) in front of players,
or player stand-ins, to answer a stated design question: watching what they
do, asking why, and measuring outcomes. It is distinct from bug-hunting (QA),
balancing and focus-testing (asking people what they would like).

## Origin

Practitioner craft, written up by studios and textbooks (Valve:
[[lit/ambinder-mike]] and [[sources/birdwell-1999-valve-cabal|Birdwell 1999]];
Fullerton's *Game Design Workshop*, partly read, [[lit/fullerton-tracy]]; the
Level Design Book), formalised for games usability as Microsoft's RITE method
([[frameworks/rite-method]]), and studied in HCI through comparisons with
expert review ([[lit/desurvire-heather]]).

## Claims

### What a playtest is for

- [P] A design is a hypothesis and a playtest is the experiment; the goal is
  fun, explicitly not bug-finding, balancing or focus testing
  ([[sources/ambinder-2009-valve-playtesting|Ambinder 2009]], s. 5–6).
- [E] Practising designers use early prototypes to check whether an idea becomes
  a fun experience at all, and per-mechanic tests to check whether players
  understand it and do what was intended
  ([[sources/cormio-2024-design-approaches-conversations|Cormio et al. 2024]], p. 14).
- [E] Designers fold evaluation into testing rather than treating it as a
  separate step (same, p. 19).
- [P] Tuning is iterative refinement by playtesting, with stated aesthetic goals
  as the measure of progress ([[sources/mda-framework|Hunicke et al. 2004]], p. 4).
  Fullerton makes the same move from the start: write player experience goals
  first and test every prototype against them, not against the feature list
  ([[sources/fullerton-game-design-workshop|Fullerton]], 5e excerpt).
- [P] Each session needs one stated goal, broad (is it fun, does it flow) or
  narrow (one system's balance) ([[sources/sigman-2005-paper-prototyping|Sigman 2005]],
  playtesting section).
- [P] A usability test can instead target a list, agreed before testing, of what
  every player must be able to do; problems are judged against that list
  ([[sources/medlock-2002-rite-method|Medlock et al. 2002]], p. 2). See
  [[frameworks/rite-method]].

### Who to test with

- [P] Widen the testers as the prototype firms up: the designer alone, then
  confidants, then strangers from the target audience, who are the most
  objective ([[sources/fullerton-game-design-workshop|Fullerton]], via TUM s. 7, 9).
- [P] First-contact questions (does the opening teach, is the start too hard)
  need people who have never played; returning testers misjudge tutorials and
  difficulty ([[sources/van-dongen-2018-finding-enough-playtesters|van Dongen 2018]];
  [[sources/weinbaum-2015-eastshade-tissue-testing|Weinbaum 2015]]). See
  [[concepts/fresh-testers]].
- [P] Valve recruited strangers for Half-Life, but about half its sessions used
  repeat players ([[sources/birdwell-1999-valve-cabal|Birdwell 1999]],
  "Pearls Before Swine").

### How to read players

- [P] What players do matters more than what they say; observers bias results,
  and one salient event can skew interpretation
  ([[sources/ambinder-2009-valve-playtesting|Ambinder 2009]], s. 16).
- [P] Think-aloud explains "why" but disturbs play and its reports are
  inaccurate; group Q&A suffers anchoring and social pressure; ask in the order
  survey, individual, group (same, s. 18–25).
- [E] Controlled evidence for the anchoring worry: in a lab study, mild exposure
  to others' estimates cut the diversity of answers without improving the
  group's accuracy, and raised people's confidence
  ([[sources/lorenz-2011-social-influence-wisdom-of-crowds|Lorenz et al. 2011]],
  Fig. 1–2). The task was factual estimation, not taste; carrying it to play
  reports is [S]. Kahneman et al. add that discussion amplifies noise, because
  early or confident voices set the direction, so individual judgements should
  be taken before any group talk
  ([[sources/kahneman-sibony-sunstein-2021-noise|Kahneman et al. 2021]], Ch. 8) [P].
- [P] Telemetry is objective and comparable, but averages hide extremes and
  patterns can be illusory (same, s. 35).
- [P] Watch silently, brief briefly, trust actions over words; a tester's
  diagnosis of a problem is usually right even when their proposed fix is not;
  test early and often ([[sources/level-design-book|Level Design Book]], Playtesting).
- [P] Valve's Half-Life observers sat behind the player, gave no hints and only
  started or reset the game. A two-hour session yielded about 100 action items;
  the first 20-30 sessions taught the team what was fun; and logged position,
  health and events, graphed across sessions, located boring, too-easy and
  too-hard stretches ([[sources/birdwell-1999-valve-cabal|Birdwell 1999]],
  "Pearls Before Swine").
- [P] Fullerton's session script agrees: don't explain the rules or the vision,
  don't teach or answer, help only when the player is completely stuck, and ask
  a few non-leading questions afterwards
  ([[sources/fullerton-game-design-workshop|Fullerton]], via TUM s. 10-17).

### Players versus experts

- [E] On an early mock-up, an expert heuristic pass found more issues than four
  think-aloud sessions, but users found specific interface issues and some
  visible only in play; the overlap was large
  ([[sources/desurvire-2004-hep-heuristics|Desurvire et al. 2004]], p. 1510).
- [T] Expert review cannot judge pacing, fit to different skill levels or
  immersion; those need observed play
  ([[sources/sweetser-wyeth-2005-gameflow|Sweetser & Wyeth 2005]], p. 22).
- [T] Testing methods form a spectrum from designer imagination through
  playtests and betas to analytics, with agent-based testing as a new point
  ([[sources/holmgard-2019-procedural-personas|Holmgård et al. 2019]], p. 1).

## Contradictions

> [!contradiction] "Players know best" and "players don't know why"
> Valve's slides say players, not designers, know what is best (s. 8), and also
> that people do not know why they do what they do (s. 24). The resolution the
> sources share (Ambinder; Level Design Book) is to trust behaviour and
> reported problems, and to treat players' explanations and suggested fixes as
> symptoms to diagnose.

> [!contradiction] Usability or fun?
> RITE is a usability method: it asks whether players *can* do the listed
> things (Medlock et al. 2002, p. 2). Valve says a playtest is for fun
> (Ambinder 2009, s. 6). Fullerton's book puts the two questions in different
> chapters (functional, complete and balanced in Ch. 10; fun and accessible in
> Ch. 11; 2e table of contents). Our reading [S]: a session asks one or the
> other, and a stuck player tells you nothing about fun.

> [!contradiction] Thin evidence for the canon
> Fullerton's book is now partly read (Ch. 1 directly; Ch. 9 only through a
> lecture deck that credits it), so the remaining gap is the playtesting
> chapter's own text. Most of the page still rests on practitioner testimony
> [P], one small comparison study and one uncontrolled RITE case.

> [!studio] Human sessions are not optional ([[studio/lessons-from-the-witness-loop]], §5)
> In the workshop, one human session (a player who *wanted something*) found
> five failures that nine battery runs missed, and "generic" was a human
> verdict that exposed premise drift every gate missed. Studio E5 has Colin
> play each version cold and file verdicts by hand; E3's house borrows the
> blind protocol (observe first, debrief second) and treats a player's
> suggestion as a symptom, never the fix
> ([[studio/studio-mode-architecture]], E3, E5). E5 has not started.

> [!studio] **A departure is a confound** ([[field-reports/out-of-bounds-2026-10-29-build-fixes-must-not-carry-design]]).
> [P]. At an Out of Bounds gate a fix made in the build alone changed a rule
> of the design under test, and the behaviour it touched could not be read
> for a second play. A build lists every departure from its document; one the
> designer did not make is a confound, not a fix. Observers are briefed in
> the order they work, so they do not see results before they score.

## Related

[[concepts/iterative-design]] · [[concepts/fresh-testers]] ·
[[concepts/prototyping]] · [[frameworks/rite-method]] ·
[[concepts/independence-of-judges]] · [[concepts/llm-playtesters]] ·
[[concepts/persona-simulation]] · [[concepts/quit-points-and-drop-off]] ·
[[concepts/player-experience-measurement]] · [[concepts/questionnaire-validity]] ·
[[concepts/player-intention]] · [[concepts/feedback-and-legibility]] ·
[[frameworks/play-and-hep-heuristics]] · [[frameworks/gameflow]]

## Use

### Author side

- Before any test, write down the design question and what you expect players
  to understand and do; afterwards, read what happened against that statement.
- Test early, with the roughest version that can answer the question.
- Treat what players report as real problems, and their suggested fixes as
  clues to the problem rather than instructions.
- Change the design to answer the question you asked; do not count votes for
  features.
- Do not explain the game to the tester; anything you would need to say is
  something the game must show.
- Before a usability session, list what every player must be able to do by the
  end of the stretch under test.
- Choose the tester for the question: someone who has never played for first
  contact, a returning player for depth.
- Ask "can they do it?" and "do they want to keep playing?" in separate
  sessions, from separate evidence.

### Instrument side

- Attach a stated design question to every house run.
- Weight behaviour (where a persona stopped, what it tried, what it skipped)
  above its explanations.
- Collect each persona's report independently, before any aggregation or
  comparison, to avoid anchoring.
- Keep per-persona traces alongside averages.
- Intention match: compare house behaviour with the Author's pre-stated
  intention for each mechanic or choice.
- Log ink telemetry (visited knots, choice frequencies) beside persona reports.
- Record tester exposure (fresh or returning) with every session.
- Count failures and errors per session against the pre-agreed must-do list.
