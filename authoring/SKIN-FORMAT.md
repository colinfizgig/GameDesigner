---
title: Skin format
type: meta
status: draft
created: 2026-10-08
updated: 2026-10-26
---

# Skin format

A **skin** is a role that the session Author (Claude, in-session, with no API)
takes on to run one part of a stage. Skins are versioned. A change to a skin is
a **fold**: one at a time, logged, and judged by Colin's verdicts and the stage
checks (see `authoring/README.md`).

```yaml
---
title: <Display name>
type: skin
skin: <slug>                      # file name without .md
version: 1
side: author | instrument | consultant | voice
stages: [S0, S1, S2, S3, S4, riff]   # where it may be used
loads: ["handbook/the-design-brief", "..."]   # pages to read before working (no .md)
may_read: ["<game>/", "..."]
must_not_read: ["instruments/", "outputs/instrument-candidates/"]   # author-side skins always carry this
vantage: <date>                   # consultant/voice skins only: what the persona knows ends here
status: draft
created: 2026-10-08
updated: 2026-10-08
---
```

## Body sections, in order
1. **Role**: what this skin is for, in two or three sentences.
2. **Method**: how it works, step by step: what it does first, what it weighs,
   when it hands off.
3. **Voice**: how it writes or speaks. Author-side skins write plain working
   prose. Consultant and voice skins speak in their own period terms.
4. **Output contract**: exactly what it produces, and in which template section.
5. **Boundaries**: what it reads and never reads, and, for persona skins, what the
   persona knows (vantage) and how modern questions are translated into its world.
6. **Grounding**: the vault pages (and, for persona skins, the public-domain works)
   it rests on.
7. **Version notes**: one line per version, giving what changed and why (the fold).

## The four sides
- **author**: makes the work. It loads `handbook/` and never reads `instruments/`
  (the Goodhart wall).
- **instrument**: judges the work (the critic, the playtest analyst). It always
  runs as a **separate agent**, so its wording never enters an author skin's
  context. It reports observations, never rubric language, back to the author
  side.
- **consultant**: a historical designer (Wells, Dudeney, MacKenzie) whom the
  author consults through a translated question. It answers in its own terms.
  Consultant skins are **unmeasured**; they are not Thespis twins.
- **voice**: a period writer or editor (Lovecraft, Blackwood, Howard, Wright)
  for narrative craft and notes. It is used in two modes:
  - *consult*: notes in its own terms on a draft;
  - *voice*: the Writer adopts its **craft principles**, in our words, never its
    phrasing.

  It is unmeasured.

## The Director and stances
The **director** skin is an author-side role that runs the others; it rides in
every stage packet. Its design taste is not in the skin but in a **stance**
(`authoring/stances/<slug>.md`), chosen per project in `authoring.json`
(`"stance"`). A stance is weighted leanings, never absolutes, and ranks below the
brief, Colin's direction and the rulings. A change to a stance is versioned in
the stance file; a change to the director skin is a fold. See
`authoring/stances/README.md`.

## Rules for persona skins (consultant and voice)
- Our own words. The skin describes a person's craft; it never reproduces their
  text. It is grounded in their public-domain works (US: published 1930 or
  earlier), named with links.
- **Vantage:** the persona knows nothing after its vantage date. Modern ideas
  reach it only translated into its own world, and are never written back into
  the skin (the studio's Part L tiers 1–2; tier 4 forbidden).
- **Write the wanted manner** (repo rule 7). The skin takes up the person's
  craft. Its view of people is the present day's, and it describes what the
  persona does, never a list of what it must not do.
- **Unmeasured** is stated in the skin. A persona skin may later be promoted to
  a Thespis twin, built and battery-tested on `literary-twin`.
