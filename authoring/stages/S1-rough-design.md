---
title: "S1: Rough design doc"
type: stage
stage: S1
status: draft
lead: lead-designer
support: ["puzzle-smith", "world-builder", "technical-designer"]
consult: ["wells", "dudeney", "mackenzie", "lovecraft", "blackwood", "howard", "wright-editor"]
inputs: ["brief.md", "standing.md", "design/N-accepted.md", "harvest.md", "takes/README.md"]
output: "design/S1-v{n}.md"
required_sections: ["Pitch in verbs", "Puzzle grammar", "First unit, fully designed", "Second unit, sketched", "Set piece, sketched", "The first ten minutes", "World and structure", "Mystery spine", "Setting grammar", "World laws", "The rule ladder", "The others", "Replay and reward", "Theme", "Platforms", "Build fit", "Biggest risk and cheapest test", "The play check", "Riff points"]
min_solutions: 3
solutions_scope: first
created: 2026-10-08
updated: 2026-10-29
---

# S1: Rough design doc

**Purpose.** A rough but *playable-on-paper* design that Colin can riff on.
Strong on play first; theme comes out of play.

## Procedure
1. **Takes.** The lead-designer runs 2–3 **lens takes**, each a sub-agent
   wearing the lead-designer skin with one lens: puzzle box, mystery, or toy;
   others where the pitch suggests them. Each take follows
   `CONCEPTION-SPEC-v2` in shape. The takes are written to `takes/`.
2. **Compare.** The Director's clerk (a separate utility agent, making no
   quality judgement) lists where the takes agree and where they differ.
   Agreement on structure is a strong signal; agreement on taste is an open
   question for Colin, since the takes share their priors. Write
   `takes/comparison.md`.
3. **Find the way in (the opening build).** Before the rest of the document is
   written, make the first ten minutes of the recommended direction playable on
   their own: a small, rough, throwaway text or card build of only the opening,
   holding where the player stands, what reaches them there, the first help they
   can give, and what brings them back after a miss. Bring the first help to the
   player where they begin, or let the place lead them to it, and leave a first
   miss a clear second chance within the same stretch of play. Before each try,
   write what a player should do and understand by the end of the opening; the
   Director puts it to a few fresh players, says nothing, and watches where they
   go and what they take the day to be. Change what they meet and try the new
   version on players who have not seen it, until players find the way in on
   their own. Keep these players apart from any later panel. Record each try in
   `opening/` (the build, the statement, what the players did, what changed).
4. **Consult (optional).** Put one or two translated questions to a consultant
   or voice skin. For example, a puzzle consultant on a unit's several routes, or Wells on
   the toy. Log each suggestion in `uptake.md`.
5. **Synthesise** `design/S1-v1.md` around the opening play found: the convergent
   core, plus the recommended direction, with every unresolved choice listed under
   **Riff points** as an explicit option set. Write the **World laws** section with
   the world-builder: the laws ledger, and each central question's mode, declared
   before any cause is proposed.
6. **Put it in front of play (the Director's paper gate).** The first unit, the
   first ten minutes and the world's laws are played on cards, paper or text by
   cold players (a toy check where the verb is physical), against a statement,
   written beforehand, of what a player should do and understand. The gate runs
   again on any later change to a whole-game rule. When play finds the opening
   hard to enter, here or at any later version, go back to the opening build:
   change it, try it on fresh players, and only then write the change into the
   document. A change to the opening counts as made once players have found
   their way in with it.
7. **Check:** run `author.py check design/S1-v1.md --stage S1`. Then the
   **critic** (a separate agent, on every version) reviews it and writes observations, in play
   terms only, to `design/S1-vN-critic.md`. The lead-designer answers them in
   `S1-v(N+1)` with a `## Critic response` table (fixed or declined, with
   reasons), re-checks, and hands that version to Colin.

## Template (H2 headings, in order)
- **Pitch in verbs**: *you [verb] by [verb] to [goal]*, plus the title.
- **Puzzle grammar**: the atoms (the player's verbs and tools, the objects that
  respond, the world's systems; the engine profile may add its own), and a
  combination table.
- **First unit, fully designed**: `### Unit <id>: <name>`; the place, an ASCII
  sketch, `#### Solutions` (at least 3, keyed to different ideas: one through the
  world's systems, one found only by exploring, one by skill or effort; the
  engine profile may specialise these), a `deps` block, the aha and how it is
  taught without text, wrong-but-interesting attempts, checks.
- **Second unit, sketched**: teach, test, twist with one new atom; solutions in
  brief.
- **Set piece, sketched**.
- **The first ten minutes**: beat by beat, as play settled it: the version the
  opening tries settled on, then each earlier try in a line with what its change
  taught.
- **World and structure**: the pattern by name, justified against habit; a map
  sketch; gates.
- **Mystery spine**: the questions; **the Why, in full**; a `clues` block for the
  key facts; the reveal and what it re-frames; why the mechanic is the answer.
- **Setting grammar**: the rules of the world, and an artifact table with the
  play each artifact offers.
- **World laws**: the laws ledger (every rule once; what animates each thing
  that moves or changes; what resets and what survives; who writes and reads each
  fact; how each kind of place looks when the player sees it), and the mode of
  each central question. S2 reads this; it doesn't add to it.
- **The rule ladder**: the rules the player comes to perceive (laws of the world,
  techniques, the patterns of its people), in the order they are met. For each
  rung: what the player can do or foresee once they have it, where it is first met,
  where it is used again, and when it retires or folds into a harder one. Each
  stretch of play, each pass of a loop and each level has a rung of its own; a
  stretch that only rearranges rules already held gets a rung or is cut. The climb
  is by what is asked (a rule harder to spot, a rule that generalises an earlier
  one, two rules at once, fewer ways in), evenly, never by making the same thing
  bigger. Most moves succeed; real doubt is kept for the few moves the player
  stakes, and the next rung is something the player chooses to reach for. In a
  loop, what the player has learned shortens the work of repeating it.
- **The others**: voices and presences, the danger and its herald.
- **Replay and reward**.
- **Theme**: short; it should fall out of the mystery.
- **Platforms**: each target platform, and what it changes.
- **Build fit**: what exists in the engine, and what is new.
- **Biggest risk and cheapest test**.
- **The play check**: the paper gate's statement, what the cold players did, and
  what changed.
- **Riff points**: numbered decisions for Colin, each with options and the
  Author's recommendation.

## Gate
The check passes, the paper gate has run, the critic's observations are
answered, the record is closed (no pending responses or uptake rows), and Colin's
verdict, with a rating, is recorded: `author.py verdict <slug> S1 v1 accept|revise|reject --rating N`.
On *revise*, run the **riff** loop (`authoring/stages/RIFF.md`).
