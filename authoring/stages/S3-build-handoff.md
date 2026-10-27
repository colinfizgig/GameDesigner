---
title: "S3: Build hand-off (engine-specific)"
type: stage
stage: S3
status: draft
lead: technical-designer
support: ["puzzle-smith"]
inputs: ["design/S2-accepted.md", "standing.md"]
output: "handoff/S3-v{n}.md"
required_sections: ["Engine profile used", "Build order", "Units", "State and expressions", "Assets", "Test plan"]
min_solutions: 0
created: 2026-10-08
updated: 2026-10-27
---

# S3: Build hand-off

**Purpose.** Translate the accepted worked design into what the target engine
needs, in the engine's own terms. These are taken from
`authoring/engines/<engine>.md`, which names the project's real files, markers
and tools.

The Author **never writes into the game repo.** The hand-off is a document that
Colin, or a session in that repo, builds from.

## Procedure
1. Read the engine profile and the accepted S2.
2. As the **technical-designer**, for each unit write the build spec: geometry
   notes, the markers or objects and their properties, the portal pairs, the
   state expressions, the colliders and materials, the physics bands, and the
   solver checks expressed in the engine's tooling.
3. Give the **build order** smallest-first: the toy and the first unit, so it can
   be playtested early.
4. Write the **test plan**: solver runs, a playtest protocol, and what counts as
   passing.
5. Run `check`, then get Colin's verdict.

## Template (H2 headings)
- **Engine profile used**: which profile file, and its version.
- **Build order**.
- **Units**: one `### Unit <id>` per unit, giving the engine-level spec, for
  example the Blender objects and their `ob` markers.
- **State and expressions**: every variable and its engine expression.
- **Assets**: models, textures, sounds and text, with a reuse or new flag.
- **Test plan**.
