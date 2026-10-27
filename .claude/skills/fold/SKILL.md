---
name: fold
description: Draft one fold: a single grounded, pre-registered change to the Game Author's spec (skins, stages, or the Ships of Thespis designer spec). Use when a concept, a field report or a measurement suggests the Author should work differently.
---

# Draft a fold

A fold is one proposed change to the Author, written so Colin can carry it into the studio or the repo: one fold,
then measure; grounded; fixed in advance, with a noise floor.

`outputs/folds/fNNN-<slug>.md`:
```yaml
---
type: fold
status: idea | proposed | accepted | applied | measured | rejected
target: designer | pen | both | studio
grounding: ["[[concepts/...]]", "[[sources/...]]", "[[field-reports/...]]"]
predicts: <which instrument should move, which way>
---
```
The body has five parts:
- **The change:** the wanted manner, in our words. Only this section is carried into skins and stages.
- **Grounding:** the concepts, sources and field reports, with their evidence grades. Never a judge's phrasing,
  never a held-out miss.
- **Prediction (pre-registered):** the instrument, what moves, what counts as failure, and the noise.
- **Risks:** what it could plant, and which other measure it could regress.
- **Outcome:** filled in after measurement, with the SHA.

**Rules.**
- Since f008, folds go in one at a time: the next waits until the last is measured, unless Colin rules otherwise.
- Applying a fold to a skin bumps the skin's version and adds a version note.
- Log it as `fold`.
- Never quote the unwanted behaviour (it plants it).
