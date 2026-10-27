---
title: "Hu et al. (2024): SceneCraft, an LLM agent for 3D scenes as Blender code"
type: source
status: draft
domains: [llm-authorship, evaluation, process]
evidence: empirical
tags: [3d, blender, scene-graph, spatial-constraints, vlm-critic, render-and-inspect, library-learning, greybox, technical-designer]
sources: []
citation: "Hu, Z., Iscen, A., Jain, A., Kipf, T., Yue, Y., Ross, D. A., Schmid, C., & Fathi, A. (2024). SceneCraft: An LLM agent for synthesizing 3D scenes as Blender code. In Proceedings of the 41st International Conference on Machine Learning (Vol. 235, pp. 19252-19282). PMLR. https://proceedings.mlr.press/v235/hu24g.html"
url: https://proceedings.mlr.press/v235/hu24g.html
raw_artifact: raw/web/hu-2024-scenecraft.md
license: CC BY 4.0 (arXiv version)
created: 2026-10-26
updated: 2026-10-26
---

# Hu et al. (2024): SceneCraft

**Citation.** Hu et al. (2024), ICML, PMLR 235. Locators are sections and tables of the
arXiv version.

## Summary

SceneCraft writes Blender Python that builds and renders a described scene. It first
turns the description into a scene graph of spatial relations, then writes a scoring
function for each relation and solves for the layout. It then **renders the scene and
has a vision-language model look at it** against the description; the critic names
relations that are missing or wrong and edits the code and the checks. Fixes that recur
across scenes are kept in a growing library. Against an adapted BlenderGPT baseline it
satisfied far more constraints and was preferred by human raters, and removing the
look-and-revise loop gave the largest single drop in its ablation (88.9 full, 64.5 without the library, 26.1 without the loop as well, 5.6 baseline; Table 1, read as cumulative). For the Game Author's technical designer it
is the nearest published model of "build it, then look at it, then fix it", and it also
shows the gap: the critic looks from one camera, not the player's.

## Key claims

1. **First drafts are usually wrong**: the agent often does not produce the right layout
   first time, so a feedback loop is needed (Sec. 2.3). [E]
2. **Relations before coordinates**: an explicit scene graph of relations, each turned into
   a numeric 0-to-1 check, is the backbone; removing it collapsed performance
   (Sec. 2.2–2.3; Table 1). [E]
3. **Looking at the render fixes layout errors**: a VLM compares render with description
   and revises constraints and code (Sec. 2.3). [E]
4. **The look also fixes the checks**: its worked example repairs a "parallel" test that
   compared position but not orientation (Sec. 2.3). [E] (one example)
5. **Effect size**: constraint score 88.9 for the full system vs 5.6 for BlenderGPT;
   without the library 64.5; without the visual loop as well, 26.1 (Table 1, ablation
   rows read as cumulative). [E]
6. **Humans agree**: raters preferred SceneCraft for text fidelity (77% vs 13%),
   composition (84% vs 11%) and aesthetics (75% vs 15%) (Table 2). [E]
7. **Keep what fixes recur**: merging repeated fixes into a reusable library improved later
   scenes without fine-tuning (Sec. 2.4; Table 1). [E]

## Methods and limits

- Small benchmark: 40 synthetic queries, 20 used to build the library, 20 held out;
  evaluation constraints written by annotators.
- Human study small (22 raters, 10 pairs); baseline adapted by the authors.
- The critic sees one render; no viewpoint choice, player camera, scale or walkability
  check is described. Scenes are still images, not playable spaces.
- No stated limitations section; iteration counts not reported.

## What this gives the Game Author

- Build from named relations ("the lamp stands beside the bench, facing the path"), each
  with a check the code can score, before placing anything by number.
- After building, render and look, comparing the picture with the written intent, and
  let the look correct both the scene and the checks that missed it.
- Keep a running library of fixes that keep recurring, so each greybox starts from them.
- Extension, ours [S]: a game scene must read from where the player stands, so look
  from the player's camera, not only from a composed overview.

## Feeds

- [[concepts/render-and-inspect]] (primary)
- [[concepts/generate-and-test]], [[concepts/compile-vs-correctness]], [[concepts/agentic-design-pipelines]]
- Companion: [[sources/yang-2024-holodeck]]; VLM judging in games: [[sources/jiang-2026-opengame]]
