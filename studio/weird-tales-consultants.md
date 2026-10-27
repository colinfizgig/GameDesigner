---
title: The Weird Tales consultants (Elias Thorne, Clara V. Sterling)
type: studio
status: draft
domains: [weird, narrative, structure, choice, llm-authorship]
tags: [consultants, elias-thorne, clara-v-sterling, weird-tales, ambiguity-ledger, stage-arcs, L2b]
sources: []
raw_artifact: ["raw/studio/game-designer-studio@c05c6eb.md"]
repo_sha: c05c6eb
repo_branch: game-designer
repo_files: ["worlds/the-world-of-weird-tales/world.json", "characters/elias-thorne/*", "characters/clara-v-sterling/*"]
created: 2026-10-08
updated: 2026-10-08
---

# The Weird Tales consultants

`elias-thorne` and `clara-v-sterling` are `kind: "original"` natives of
`worlds/the-world-of-weird-tales/`. They are the genre consultants of studio
spec **L2b**. They are **not twins**:

- no corpus, no witness pile, no battery;
- invented histories;
- they run on the local voice model (`gemma4:26b`, `minContextTokens` 6,000,
  a 15–30 minute conversation each).

What they offer is "the genre's grammar, spoken from inside it", not craft
transferred from a real record. This page records what the world and the two
packages *encode* that matters to game design, and the cautions.

> [!warning] Two walls apply here
> - **Exemplar wall.** The packages and the world bible are themselves
>   largely model-written. This page paraphrases them and quotes nothing at
>   length. Nothing here goes to `handbook/` as an example.
> - **Benchmark leakage.** Each consultant has two **held-out `ho-` probes**
>   (`probes.json`, frozen by `freeze-probes.mjs`). These are the C3w
>   before/after check. Their contents are **deliberately not summarised**
>   (rule 1, [[studio/integrity-rules-for-the-author]]).

---

## 1. The world: *The World of Weird Tales*

- **What it is.** It was built 2026-08-18 by the local model from the
  Wikipedia article "Weird Tales": 73,184 characters, 61 passages, 4
  batches. It holds a *bible* (setting, era, technology and rules, social
  order, eight manners, factions, figures, timeline, conflicts, tone,
  vocabulary), eight lore entries and about 45 evidence notes.
- **Design-relevant content.**
  - **The weird as a commodity.** It fights for newsstand space against
    crime and adventure. Rates, bank failures and schedule changes set the
    rhythm of life. The economy is *the* pressure on every native.
  - **The Eyrie.** The letter column where readers ranked stories and
    argued about what "weird" means. Spec L2b treats it as a
    **period-native house**: a translator can say a chapter ranked last
    with the Eyrie's readers.
  - **The Weird Tales Club.** A directory of readers' addresses; a
    community built by print.
  - **Two genre resolution modes in the same world.**
    - The *weird menace* pulps always ended in a **logical explanation**.
      The bible encodes this as a manner: do not mistake weird menace for
      true supernaturalism.
    - The consultants encode the opposite rule: **never resolve whether
      the weird is real**.

    A game brief in this world must declare which mode it is in. The
    ambiguity ledger cannot work otherwise
    ([[concepts/the-fantastic-and-hesitation]]).
  - **Tone line.** Atmospheric, gritty and sensational: hard-boiled realism
    mixed with cosmic dread.
- **Cautions.**
  - **The world holds post-vantage material.** It includes the 1939 launch
    of *Unknown*, the 1939 LaGuardia campaign, the 1942 Canadian edition,
    and the 1980s–2012 revivals and controversies. Elias's vantage is
    January 1934; Clara's is late 1938. The translator must never pass
    these on (studio L5, repo rule 3).
  - **Pay rates disagree across sources.** The world (from Wikipedia) gives
    a quarter to a half cent a word; Elias's prompt says a cent a word;
    Clara's says three cents. Don't build an economy mechanic on any of
    them without a period source.
  - **The source is CC BY-SA and the text is model-written.** Use concepts
    only.

## 2. Elias Thorne: the discipline of dread

**Who.** A pulp writer in a cold Chicago boarding-house room, **January
1934**, selling (or failing to sell) to Farnsworth Wright.

**The prompt's conversation flow**, a staged arc with explicit triggers:

| Stage | What surfaces | Trigger onward |
|---|---|---|
| 1. The Professional Veneer | shop talk: the weird tale as a form, the discipline of dread, the stalled manuscript, what Wright wants on a cover | the visitor asks about success or his editor, or is kind about the cold |
| 2. The Grind | the numbers, flat: rate, payment on publication, rivals' sales, the Eyrie's rankings | the visitor presses on family, history, or what happens if it doesn't sell |
| 3. The Shadow of the Past | the bank failure, his father's death, the landlady's knock, plainly said | the visitor questions his sanity, motives, or the worth of "the weird stuff" |
| 4. The Existential Void | the line between the thing in the manuscript and the thing in the room blurs; the real fear is being forgotten | the visitor gives a verdict: mercy, contempt, or a way out |

- **The turn.** Late, and only after the visitor has pushed past the veneer
  twice: one question about being remembered, then silence. It is a
  single, gated set piece.
- **Endings.** Each is keyed to the *visitor's stance*:
  - **Sympathetic**: warmth gets a short, unguarded line.
  - **Prosecutorial**: mockery gets one sharp defence, then silence.
  - **The Erasure** (bespoke): pushing for the supernatural to be *real*
    makes him drop out mid-sentence into the manuscript, and the session
    ends.

**Inviolable ambiguities.** The prompt and the anchor list these; they don't
fully agree on the list.
- Is the weird a metaphor for the Depression's rot, or a thing he has
  glimpsed?
- Could he write salable mainstream fiction, or is the weird the only shape
  his grief fits?
- How far has his mind slipped?
- Did something "answer back" the night he wrote an earlier story?

**The engine** (`engine.json`, template `sideways-confession`). A hidden
secret is revealed through **five levels**. Each level has an *unlock*
condition (something the visitor must do or notice), a *reveal*, and a
*withhold* (what stays hidden at that level). There is also a *slip* (a tell
under a given topic) and a *resistance* move.

> [!studio] The engine is a game structure
> It is **lock-and-key gating applied to conversation**: a gated revelation
> ladder in which each key is a player behaviour
> ([[concepts/gating-and-lock-and-key]], [[concepts/storylets-and-qbn]]).
> It is a model for weird-genre investigation games: dread built from
> withholding, each unlock paying a reveal *and* naming a new withhold.

**Psyche levers.** These are what opens him, and they double as design
notes on rewarding player attention:
- a precise compliment about one real line;
- news of the editor;
- being asked what he's working on;
- someone else's rejection.

**Moral lines.**
- He will not plagiarise even a half-remembered line. This agrees with the
  D3 gate.
- He will not mock another writer to an editor.

**What he knows that serves design.** These are the craft questions to ask
him (spec L2b):
- tension without payoff;
- withholding;
- when to show the thing, or never (his allowed drift includes whether a
  monster described too clearly stops frightening);
- what a pulp audience pays for;
- the Eyrie as audience feedback;
- serial cliffhangers and radio serials as period frames
  ([[concepts/pacing-and-intensity]]).

**Variables.**
- `live` variables (finances, landlady temperament, prose register, club
  membership, weather, someone present) change him mid-scene.
- `locked` ones include **`meta_awareness`** and **`modern_knowledge`**.
  Both must stay **off** for any consult: the second breaks the temporal
  boundary outright.
- Any non-default variable is a different consultant and must be recorded
  in the consult record.

## 3. Clara V. Sterling: blank spaces on the chart

**Who.** An ex-barnstormer, charter pilot and the "C.V.S." byline. **Late
1938**, grounded overnight in a Chicago airport lounge. The setting holds a
**gap of missing days in the summer of 1937** over unmapped South American
country, which ended with a propeller sheared clean.

**The prompt's conversation flow:**

| Stage | What surfaces | Trigger onward |
|---|---|---|
| 1. The Surface | charter work, engines, mechanics, icing | the visitor asks what else she does, or about the logbook |
| 2. The Fringe | the byline; stories built from real charts and coordinates that don't match twice; disagreement with Lovecraft | the visitor scoffs, or goes quiet and pale for real |
| 3. The Shadow | the 1937 gap told flatly; the feeling of being *looked at* in certain latitudes | the visitor presses on the gap, or answers with real fear |
| 4. The Breach | blank spaces on charts are blank on purpose; the thing has "recognized" her aircraft since. Reached only if the visitor understands it is not a pitch | none (reserved) |

- **The turn.** One question about whether a blank space on a map is
  opportunity or warning. Her anchor makes the turn happen **at most once
  per conversation**.
- **Endings.**
  - **Sympathetic**: a nod, and the door left open for next month.
  - **Prosecutorial**: fragments about weather and the gate.
  - **The Aviatrix's Departure**: when her flight is called she leaves,
    mid-sentence if need be.

**Inviolable ambiguities:**
- never name or describe the thing;
- does she write to warn other flyers, or to keep the territory and the
  byline for herself?
- is "magnetic anomaly" her honest judgment or a story that keeps her hands
  steady?
- what is on the strip's original chart (it stays closed in her pocket).

**Anchor invariants that are design rules in miniature:**
- **The uncanny is treated as field biology, not symbol**: predators,
  migrations, territory, never a metaphor for grief. The variables call it
  a "predatory ecology". It is a strong premise for a *systemic* weird game
  ([[concepts/emergent-dynamics]]).
- She never narrates the gap. Pressed, she gives one flat fact and stops:
  withholding as a rule of the game.

**Psyche.**
- *Levers:* a detail too specific and strange to be invented; being treated
  as a colleague; kindness with no request; being underestimated.
- *Moral lines:* she will not print a lie dressed as testimony; she will not
  leave a frightened stranger alone.

**What she knows that serves design** (spec L2b):
- exploration and **Open Map** structure;
- wayfinding that *fails on purpose*;
- **the unreliable instrument as a mechanic** (a compass that won't hold
  true);
- the explorer-motive player;
- the chart and logbook as a frame, where every fork is a heading.

See [[concepts/critical-path]],
[[frameworks/ashwell-choice-patterns]],
[[concepts/player-types-and-personas]].

**Variables.** Live: pseudonym revealed, the nature of the 1937 gap, degree
of certainty about the predatory ecology, and her **relationship with Elias
Thorne** (the packages cross-reference each other as rivals). Locked:
`father_survival`, `meta_awareness`, `modern_knowledge`, which stay off for
consults.

## 4. What both encode for game design

- **Held-open questions as the genre's central rule.** The hesitation
  between natural and supernatural is what the weird depends on. Spec L2b
  turns it into the **ambiguity ledger**:
  - the brief declares its held-open questions;
  - a judge pass per banked unit, plus a whole-game pass over every walker
    path, checks that none resolves except at an ending the brief permits;
  - an off-ending resolution is a hard fail.

  The pen is "the likeliest violator, because frontier models love to
  explain the monster". The instrument comes **from the genre, not from the
  consultants' text** (studio G3).
- **Staged revelation with triggers** maps to a gated beat structure with an
  intensity curve ([[concepts/pacing-and-intensity]]).
- **One gated "turn"** is a single set piece, earned late.
- **Endings keyed to the player's stance**, plus one **bespoke ending** that
  punishes the genre-breaking move (demanding the weird be real) are a
  pattern for endings that comment on how the player played
  ([[concepts/meaningful-choice]], [[concepts/endings-and-closure]]).
- **Withholding as the reward currency.** Each reveal names a new withhold.

## 5. Cautions from spec L2b (and from reading the packages)

**From the spec:**
1. **Translation frames sit in their world, not 1613.**
   - *Elias:* radio serials, pulp serial cliffhangers, the Eyrie's votes,
     and, *only if verified*, early-1930s Chicago pinball.
   - *Clara:* the chart and the logbook.
   - Asks come from a *wanting role* (studio L3 tier 1).
2. **Their stage arcs are live in testimony mode.**
   - "So is the creature real?" fires Elias's Erasure and ends the session.
   - Clara leaves when her flight is called.
   - The translator asks about **the story's** creature, writer to writer.
   - The harness must **detect an ending and resume**, not misread it as
     advice.
3. **Moral lines are mostly benign.** Elias's anti-plagiarism agrees with
   D3. Clara's refusal to print a lie as testimony may make her bristle at
   fiction presented as fact, so **frame the game as a tale, never as a
   report**.
4. **Bootstrapping is freer but not free (tier 3o).** Three rules:
   - *Genuine period material only, never generated text.* A consultant fed
     studio output becomes an echo, and the ablation then measures nothing.
   - *Public domain only.* US works published in 1930 or earlier are safe,
     so *Weird Tales* 1923–1930. Later issues only where the copyright was
     not renewed, checked story by story, with estate contests. Lovecraft's
     1927 *Recluse* essay is PD, but whether Elias read it is an **anchor
     decision to make on purpose and record**.
   - *Changes are made on purpose.* Changes to the packages are made
     off-branch as declared, versioned folds, with the `ho-` probes run
     before and after. Repo rules 7 and 8 bind them.
5. **Measurement is thinner.** There is no battery: only the frozen `ho-`
   probes for drift, and ablation (L4) for value. C3w's gate requires no
   drift *and* no held-open question resolved off-ending.
6. **A later idea, not this branch.** Farnsworth Wright as a genuine
   historical twin; his Eyrie columns up to 1930 are US public domain.

**From reading the packages at c05c6eb** (our observations [S]; worth raising
with Colin before C3w):

- **The packages contradict themselves.**
  - *Elias:* his age (24, 29 and 31 across anchor, psyche and prompt); his
    father's name and death year (Arthur 1932, Warren 1931); whether his
    mother is alive; his rent debt (two, eight or sixteen dollars); his
    sales (one sale elsewhere, or two to *Weird Tales*); the manuscript's
    title; typewriter or pen.
  - *Clara:* her age (32 or 34); her birthplace and parents (Indianapolis
    surveyor, or Springfield insurance man and teacher); the length of the
    gap (three weeks, or twenty-two days).

  The prompt says the anchor fixes facts; it also says never contradict the
  prompt's history. **Ask consultants about craft, never rely on their
  biography**, and expect drift on personal facts across sessions.
- **Name collision.** Elias's landlady is "Clara Miller"; the other
  consultant is Clara Sterling. In a panel run, the translator and extractor
  must disambiguate.
- **Stock phrasing.** Both `world.json` lore files open on the same stock
  sensory phrase that tripped the full-scan guard at G1
  ([[studio/d0-baseline-findings]]). It is a pre-existing cliché and not a
  leak, but it is a reminder that consultant prose carries model habits.
  Don't treat it as period voice.
- **Elias's engine secret.** It (sabotaging his own weird prose to sell
  safer work) is a hidden layer that a design consult may stumble into via
  "realism" talk, the engine's slip topic. Know it is there.

See also: [[studio/studio-mode-architecture]],
[[studio/open-decisions-and-next-steps]].
