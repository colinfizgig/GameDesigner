---
title: Research agenda
type: synthesis
status: draft
domains: [process]
tags: [meta, gaps, lint]
created: 2026-10-08
updated: 2026-10-08
---

# Research agenda

What the vault knows it does not know, as of the founding build (2026-10-08).
Lint (`python tools/lint.py`) keeps the wanted-pages list honest. The rest is
kept by hand: strike an item when it is filed, and log it.

## 1. Wanted pages (linked from somewhere, not yet written)

| Page | Why it's wanted | Likely sources |
|---|---|---|
| [[concepts/uncertainty]] | Six sources link it (suspense, fear, LUDI). It is the general dial that suspense, the fantastic and challenge are cases of. | Costikyan, *Uncertainty in Games* (2013; not ingested); the suspense sources already filed |
| [[concepts/promise-and-payoff]] | The promise ledger is the studio's central live instrument, and three studio pages link it. Today the craft lives in [[handbook/pacing-and-promise]] and [[concepts/pacing-and-intensity]]. | the workshop record; dramatic-structure craft (Chekhov's gun as a named principle); IF practitioners on delayed payoff |
| [[concepts/endings-and-closure]] | Weird pitches need closure without answers. Carroll's and Haahr's closure clashes with the weird tradition's (see [[concepts/held-open-ambiguity]]). | Carroll (1990) via Haahr; endings in IF (Short; Choice of Games) |
| [[concepts/procedural-rhetoric]] | How rules make arguments: the parable vs dilemma debate leans on it. | Bogost, *Persuasive Games* (2007) |
| [[concepts/prospect-refuge]] | Evelyn's consultancy (studio L2) and wayfinding. | Level Design Book, *Prospect–refuge* chapter |
| [[concepts/fair-play-mystery-design]] | Conan Doyle as a consultant; clue design is lock-and-key. | Knox's and Van Dine's rules (1928–29; PD status to check); mystery IF practice |
| [[concepts/balance-and-dominant-strategies]] | G7 mechanical games. | GAVEL (filed); Sirlin; Ludii |
| [[concepts/abstract-game-design]] | G7. | Browne; Ludii; Jetan (Burroughs 1922, PD) |
| [[concepts/feedback-for-revision]] | How findings are phrased to the Author without crossing the wall. | the workshop record; [[concepts/iterative-design]] |
| core-loop | A seed slug never staged. The handbook cites the studio spec instead. | Sellers, *Advanced Game Design*; core vs meta loop (openagenticgame, ideas only) |
| [[lit/weird-fiction-craft]] | A body-of-work page for period craft writing. | Lovecraft 1927 and James 1929 (both filed); Blackwood; Machen |

## 2. Primary sources known only secondhand

Read these and file them properly; claims resting on summaries are graded down
until then.
- Hocking (2007), the ludonarrative dissonance post (the host is dead; try archive.org by hand)
- Meier's GDC 2012 "interesting decisions" talk; Bateman's critique; Ingold's talks and *Heaven's Vault* postmortem
- Todorov, *The Fantastic* (the book; current pages come from a handout); Fisher, *The Weird and the Eerie*
- Fullerton, *Game Design Workshop*, the playtesting chapters
- Björk & Holopainen, *Patterns in Game Design* (2005); Caillois, *Man, Play and Games* (no vault source describes the four categories)
- Vermeulen et al. (2010) on measuring responses to interactive stories (it sat behind a bot check that was not bypassed)
- VanderMeer's introduction to *The Weird*; Joshi; Perron (ed.), *Horror Video Games* (2009)
- Empirical meaningful-choice papers 2015–2026 that sit behind ACM and ScienceDirect paywalls (Iten et al. is filed from abstracts only)

## 3. Citations to verify before pages go `mature`

- Bond & Beale (2009): DOI not in the extract
- Deterding et al. (2011) and Knaving & Björk (2013): DOIs `doi_unverified`
- MDA (2004): venue taken from Deterding's reference list
- Caroux & Pujol (2023): volume and pages; the Klimmt, Rizzo et al. 2009 double listing
- Mawhorter et al. (2018) volume and DOI; the Jenkins (2004) page range; the Fendt et al. (2012) editors
- ~~Dubbelman (2016)~~: verified against Crossref, 2026-10-08

## 4. Evidence gaps (questions no source answers yet)

- **"Don't show the monster"** has no direct test. [[concepts/monster-reveal]] proposes a cheap studio experiment.
- **When is a game finished?** No source covers how designers decide. The handbook defers to Colin.
- **Does an LLM house work for IF?** It is validated only for ranking difficulty in strategy games, and MeepleLM finds general models weakest on experience-driven players. See [[concepts/llm-playtesters]].
- **Branching vs acknowledgement.** Fendt et al. is the only direct test, and it is confounded (only the branching version had later callbacks). See [[concepts/false-choice]].
- **Structural house style.** No paper measures convergence at the level of structure. The studio's own hub finding may be partly an artefact. See [[concepts/homogenisation-and-house-style]].
- **Narrative's effect on enjoyment** was never pooled in the meta-analysis. The literature's silence is not a null.

## 4a. Gaps found by the Author Studio skins (2026-10-08)
- **World-bible and narrative-voice craft:** no handbook page covers a world
  bible, voice sheets, caption craft, or how to write voice lines for games.
  Research game-writing practice (e.g. narrative design postmortems, barks and
  voice-line craft) and compile a `handbook/writing-for-games` page.
- **Hand-off and greybox practice:** no handbook page covers writing a build
  hand-off or blocking out a greybox. The Level Design Book's blockout chapters
  are a start.
- **Instruments for 3D physics and puzzle games:** the instruments are built for
  ink. Track P in [[outputs/author-build-plan]].

## 4b. Sources found while checking twin candidates (2026-10-08)
- **Alister MacKenzie, *Golf Architecture* (1920, public domain)**: holes with
  several routes, strategic hazards, camouflage. It is the closest period
  source to multi-route mini-golf hole design. Too small (about 21K words) for a
  twin; ingest it as a source. See `outputs/twin-candidates/`.

## 5. Next sources Colin might add

- Colin's own games and stories (as `projects/`, with direction logs), which are the Author's real memory
- Schreiber, *Game Design Concepts* (CC BY): an openly licensed curriculum
- Sylvester, *Designing Games*; Koster, *A Theory of Fun*; Swink, *Game Feel*: concepts only
- Failbetter and inkle postmortems; Emily Short's later storylet essays
