---
title: "Yang et al. (2024): Holodeck, language-guided generation of 3D embodied AI environments"
type: source
status: draft
domains: [llm-authorship, evaluation, process]
evidence: empirical
tags: [3d, layout, spatial-constraints, constraint-solver, objaverse, ai2-thor, greybox, technical-designer]
sources: []
citation: "Yang, Y., Sun, F.-Y., Weihs, L., VanderBilt, E., Herrasti, A., Han, W., Wu, J., Haber, N., Krishna, R., Liu, L., Callison-Burch, C., Yatskar, M., Kembhavi, A., & Clark, C. (2024). Holodeck: Language guided generation of 3D embodied AI environments. In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR 2024). https://arxiv.org/abs/2312.09067"
url: https://arxiv.org/abs/2312.09067
raw_artifact: raw/web/yang-2024-holodeck.md
license: arXiv non-exclusive distribution licence 1.0
created: 2026-10-26
updated: 2026-10-26
---

# Yang et al. (2024): Holodeck

**Citation.** Yang et al. (2024), CVPR. Locators are sections, tables and appendices of
the arXiv version (v2).

## Summary

Holodeck builds furnished 3D interiors from a prompt for training embodied agents. GPT-4
proposes rooms, doors, windows and objects, and then, rather than giving coordinates,
writes **spatial relations** (near, against the wall, facing, centred on, on top of).
A solver places the objects to satisfy as many relations as possible, while never
allowing collisions or objects outside the room: an object that cannot fit is left out.
Human raters preferred its scenes to a procedural baseline. The key ablation: letting
the LLM output coordinates directly was **no better than random placement**. There is no
visual check inside the loop. For the technical designer it says: state relations and
let code place and guard them, and check geometry with code, but it leaves the "does
it read right" question to a separate look.

## Key claims

1. **LLM coordinates are unreliable**: directly generated positions ranked level with
   random placement (mean reciprocal rank 0.364 vs 0.369), with out-of-bounds and
   collision errors (Sec. 4.3, Table 1). [E]
2. **Relations plus a solver work best**: constraint-based layout ranked highest (0.706)
   (Sec. 4.3, Table 1). [E]
3. **Five families of relation** cover most furniture placement: global, distance,
   position, alignment, rotation (Sec. 3). [T]
4. **Hard and soft constraints**: no collision and in-bounds are never broken; relations
   may be relaxed when they conflict (App. A.5). [E] (design)
5. **Silent omission**: an object that cannot be placed under hard constraints is dropped
   (App. A.5). [E] (design)
6. **Humans preferred it** to ProcTHOR on asset choice (59.8%), layout coherence (56.9%)
   and overall (64.4%), judging from top-down images; and on 28 of 52 diverse scene types
   from top-down images and 360-degree video (Sec. 4.1–4.2). [E]
7. **Complex layouts remain hard** (restaurants), and missing assets limit range
   (Sec. 4.2). [E]

## Methods and limits

- Interiors for robot training, scored for realism and coherence, not for play,
  wayfinding or mood.
- No visual feedback in generation; raters looked from above and in 360 video, not from
  a walking player's eye.
- Holodeck's layout ablation is human-ranked, with no reported collision rates.
- Cost about $0.20 and 3 minutes per room (App. A.1); cultural bias noted (App. D).

## What this gives the Game Author

- Describe placements as relations and let code place them; do not hand-type coordinates
  from a language model and trust them.
- Separate the checks: geometry that code can prove (no overlap, inside bounds,
  reachable), and reading that only a look can judge.
- After a solver runs, count what it left out: a clean scene can be clean because
  something was dropped.

## Feeds

- [[concepts/render-and-inspect]] (primary)
- [[concepts/compile-vs-correctness]] (silent omission as empty success), [[concepts/generate-and-test]], [[concepts/agentic-design-pipelines]]
- [[lit/martin-lara-and-callison-burch-chris]] (Callison-Burch is a co-author)
- Companion: [[sources/hu-2024-scenecraft]]
