---
title: "W: The pitch workshop (between S0 and N)"
type: stage
stage: W
status: draft
lead: lead-designer
support: ["scout"]
consult: ["wells", "dudeney", "mackenzie", "lovecraft", "blackwood", "howard", "wright-editor"]
inputs: ["workshop/pitch.md", "brief.md", "standing.md", "direction-log.md"]
output: "workshop/<date>-<topic>/report.md"
required_sections: ["The verdict", "The pitch, as given", "What already exists", "The genre", "The players", "What lasting games teach", "The case against", "Where the evidence meets the design", "Counter-pitches", "Questions for Colin"]
min_solutions: 0
created: 2026-10-29
updated: 2026-10-29
---

# W: The pitch workshop

**Purpose.** Before anything is designed, find out whether the pitch is a great
game idea, and how to make it a far better one. Test it against the world: the
games that already exist, the state of its genre, the players who would play it,
and what games that have lasted show. Then come back to Colin with counter-pitches
built to raise the game's play and entertainment well past the original. Nothing
is built at this stage; the work is thinking about the game as a finished thing.

## The pitch file

`workshop/pitch.md` is the game's running pitch, kept by the Director: the pitch
in Colin's words, what he said he must keep, each choice he has made (A, B or C,
and what he combined), and each riff, verbatim and dated, with where every part
came from. It is updated after every riff, before the next round starts. Each
round's packet is drawn from it, so nothing Colin settled is lost or asked again.

## Procedure
1. **Confirm the pitch.** Before any scout runs, the Director writes the round's
   packet, `workshop/<date>-<topic>/brief.md`, from the pitch file: Colin's own
   words and his answers, and nothing the Author has made since. Show it to Colin
   and ask two things: is this the pitch, and which parts are its core and which
   came from somewhere else (another concept, an old draft, a passing idea)? Only
   what he confirms goes to the scouts.
2. **Choose the scouts for this round.** Each is a scout seat with one
   perspective, working from real sources (web research and the vault's handbook,
   sources and frameworks), citing each source, and keeping what a source shows
   apart from the scout's own reading. The perspectives:
   - **Precedent:** has this been made? The closest games (five to ten), what each
     did, how it was received, and what players loved and complained about.
   - **Genre:** how crowded each genre the pitch touches is now, what is tired in
     it, what is rare, and what here is new to it.
   - **Players:** who would play this, on what, for how long; what else they play
     and love; why they would pick it up, and why they would put it down.
   - **Craft:** what the design knowledge and the games that have lasted say this
     idea needs to be fun to play, minute to minute and over many sessions.
   - **The case against:** the strongest honest case that this idea fails as a
     game, and what would have to be true for it to succeed.
   - **Subject:** when a riff brings in source material (a film genre, a craft, a
     period, a set of named works), one scout studies that material for what it
     offers play: its rules, its patterns, how its stories are won and lost.

   Precedent, craft and the case against sit every round. Genre and players sit
   when the pitch itself changes. A subject scout sits when a riff brings source
   material. A round that turns on one riff runs three or four scouts, not five.
   Scouts work blind to one another; from the second round on, each reads its own
   perspective's earlier file and builds on it rather than redoing it. Each writes
   `workshop/<date>-<topic>/r1-<perspective>.md`.
3. **A second pass (optional).** Each scout reads the others' files and adds what
   they change, agree or contest.
4. **The chair writes the workshop report**, as the lead-designer. The chair also
   reads the game's lessons, if it has any, as warnings to weigh, and says in the
   report that it did; the scouts never read them. The report:
   - opens with **the verdict**, in plain words: is this a great game idea, what
     is the player's verb, and how do they win? A pitch that cannot yet say what
     the player does minute to minute, or how they get out or win, says so first;
   - says what the scouts found and where they agree;
   - names **the axis**: the one question the counter-pitches answer differently
     (how you get out, how the change happens, who the player is);
   - when Colin's riff lists several items (types, places, modes), takes each
     through the same fields in one table, so he can answer item by item;
   - where the game already has a design, lists **where the evidence meets the
     design**: each place the evidence supports it, and each place the evidence
     cuts against it, with the number or source;
   - checks **the numbers the recommendation rests on**: the two or three figures
     a choice leans on are confirmed against a second source, and figures the
     scouts disagree on are flagged as disagreements;
   - gives **two or three counter-pitches**. Each keeps what Colin said he must
     keep, and gives: the game in two sentences; what the player does minute to
     minute; what it borrows from games that have lasted and what it adds that
     they lack; who it is for; why it would play better and entertain more than
     the pitch as given; what it gives up; its biggest risk, and **its cheapest
     test**: a small play test (paper, text, or a toy build) that would show
     within a day whether it works, written so N can run it as its first unit.
   Name the recommended one, and say why.
5. **Colin chooses or riffs.** He picks A, B or C, combines them, or riffs. The
   Director writes the riff into the pitch file and the direction log, verbatim,
   then starts the next round at step 1 with the scouts the riff bears on. The
   workshop repeats until Colin accepts a direction.
6. **Accepted.** The Director writes `design/W-accepted.md`: the accepted
   counter-pitch, Colin's riffs on it, its cheapest test, and a pointer to the
   pitch file. N starts from it: it sharpens it into the nugget and proves it with
   one unit, beginning from that test.
7. **What goes up to the Designer.** Scouts often find things true of games in
   general, not of this one (how long loved games of a kind run, the order players
   quit them in, a pattern that works across a genre). The Director writes each as
   a lesson in the game's `lessons/`, so it reaches the Designer as a field report.
   What is true only of this game (its world, its period, its references) stays in
   the game.

## Practicalities
- The harness may refuse a seat's writes into the game repo. The seat then writes
  its file to the session scratchpad, and the Director copies it in unchanged.
- Every file carries a `provenance:` line naming the seat (scout perspective or
  chair), the round, and the fold that governs the stage.
- Each round's folder holds its brief, the scouts' files and the report.

## Template (H2 headings, in order)
- **The verdict**: in a few plain sentences; the verb and the win, or that they
  are missing.
- **The pitch, as given**: Colin's words, then the Author's one-line reading.
- **What already exists**: the closest games, each in a line, with what players
  said; sources linked.
- **The genre**: crowded or open, what is tired, what is rare; sources linked.
- **The players**: who, what else they play, why they would come and why they
  would leave; sources linked.
- **What lasting games teach**: the design knowledge this idea most needs.
- **The case against**: the strongest case, and what would answer it.
- **Where the evidence meets the design**: for a game with a design already;
  otherwise "none yet".
- **Counter-pitches**: the axis in one line, then `### A: <name>`, `### B:
  <name>`, and `### C: <name>` if there is a third, each as in step 4, then the
  recommendation.
- **Questions for Colin**: few, each saying what it decides.

A round that does not re-run genre or players carries those sections forward in a
line each, pointing to the round that last covered them.

## Gate
Colin confirmed the packet; the scouts' files exist and cite their sources; the
report has two or three counter-pitches, each with its cheapest test; Colin
accepts a direction, with a rating:
`author.py verdict <slug> W v<round> accept --rating N`. Only then does N begin.
