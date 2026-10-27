---
title: "Medlock et al. (2002): The RITE method (Rapid Iterative Testing and Evaluation)"
type: source
status: draft
domains: [playtesting, process, evaluation]
evidence: practitioner
tags: [rite, usability, microsoft-games-studios, age-of-empires-ii, tutorial, fix-and-verify, small-samples, decision-makers-present]
sources: []
citation: "Medlock, M. C., Wixon, D., Terrano, M., Romero, R. L., & Fulton, B. (2002, July). Using the RITE method to improve products: A definition and a case study [Conference paper]. Usability Professionals' Association 2002 Annual Conference, Orlando, FL. http://www.jpattonassociates.com/wp-content/uploads/2015/04/rite_method.pdf"
url: http://www.jpattonassociates.com/wp-content/uploads/2015/04/rite_method.pdf
raw_artifact: raw/web/medlock-2002-rite-method.md
license: not stated; private study
created: 2026-10-26
updated: 2026-10-26
---

# Medlock et al. (2002): The RITE method

**Citation.** Medlock, Wixon, Terrano, Romero & Fulton (2002), UPA conference
paper, 7 pp. Page numbers are the PDF's (p. 1-7). A longer version appeared as a
book chapter (Medlock, Wixon, McGee & Welsh, 2005, in *Cost-Justifying
Usability*, pp. 489-517; not read).

## Summary

Microsoft Games Studios' user-testing leads, with Ensemble Studios' designer,
define a discount usability method that practitioners already used informally.
In a RITE test the build is changed as soon as a problem and its fix are both
clear, sometimes after a single participant, and the following participants
then show whether the fix worked or broke something else. The aim is not to
find every problem but to get problems *fixed*, and to know that the fixes work.
The case is the Age of Empires II tutorial, tested on 16 people new to real-time
strategy: errors and failures fell to near zero over six revisions, 30 of 31
problems found were fixed, and one fix in five had to be fixed again. The
authors are candid that small samples miss rare problems and that the
commercial evidence is circumstantial.

## Key claims

1. **Why findings go unfixed.** Teams don't believe the issues, lack time, get
   the feedback too late, or doubt the fix will work; RITE is designed against
   all four (pp. 1-2). [P]
2. **Fix when cause and fix are clear, not after a fixed count.** After each
   participant, issues are binned: obvious cause and quick fix (change now);
   obvious cause, slow fix (start now, swap in when ready); no obvious cause, or
   possibly an artefact of the test (collect more data first) (p. 2). [P]
3. **Preconditions.** A list, agreed before testing, of what every user must be
   able to do; changes possible within hours; time after each session for
   decision makers to decide; enough later participants to verify fixes; an
   observer experienced in the domain; decision makers who take part, not just
   watch (p. 2). [P]
4. **Case results.** 16 participants (no prior RTS play); build revised after
   participants 1, 2, 5, 8, 9 and 10; failures and errors fell to zero or one by
   the end; six further participants verified the fixes (pp. 3-4). [E]
   (single uncontrolled case)
5. **Fixing exposes the next problem.** Errors rose briefly after early fixes,
   because players got further into the tutorial; removing a blocker lets the
   later material be tested at all (p. 4). [E]
6. **Fixes need fixing.** Of 36 changes, 6 needed a re-fix (20%); a wording
   problem was fixed the wrong way first and only caught because the next
   participant failed the same way (p. 4). [E]
7. **Confidence goes on the fix, not the finding.** The authors argue that, in
   a business setting, establishing that a fix works matters more than
   establishing that a problem is reliable; an observation can be enough when
   the observer's knowledge explains it (p. 6). [P]
8. **Named dangers.** Changing when cause or fix is unclear; too many changes at
   once; skipping verification; missing rarer problems with small samples
   (p. 6). [P]

## Methods and limits

- One case (a tutorial, a usability question), no control condition, no
  comparison with ordinary rapid testing. Sales and awards are offered as
  support but cannot be tied to the method (pp. 4-5).
- Lewis and Sauro (2020, MeasuringU) add that no study compares RITE with
  standard formative testing, that stopping rules are informal, and that most
  later uses skip the verification step ("RITE-lite").
- Usability, not fun: the targets are "can the player do X", agreed in advance.
  Whether the game is enjoyable is outside the method.

## What this gives the Game Author

- Before a test, list what every player must be able to understand or do at
  that point; that list decides which problems matter.
- Change the build between players when cause and fix are both plain; when they
  are not, watch more players before touching it.
- Treat every fix as a new hypothesis and check it on the next fresh players.
- Expect each fix to uncover the next problem further in; a rising count right
  after a fix can be progress.
- Change one thing at a time where possible, so a regression can be traced.

## Instrument implications

(Kept separate from the guidance above.)
- Per-participant failure and error counts against a pre-agreed must-do list,
  plotted against build revisions, are a cheap and readable trace.
- Two ratios from the paper are directly reusable: share of found problems that
  received a fix, and share of fixes that needed re-fixing.
- A verification run of N clean participants after the last change is a stated
  stopping rule; record N and the detection probability it buys.

## Feeds

- [[concepts/playtesting]], [[concepts/iterative-design]] (primary; additions in
  `_staging/research-A.md`)
- [[concepts/fresh-testers]] (each fix is checked on new participants)
- [[sources/fullerton-game-design-workshop]] (Wixon sidebar in later editions)
