---
title: Machine-checkable conventions for stage documents
type: meta
status: draft
created: 2026-10-08
updated: 2026-10-08
---

# Conventions that `tools/author.py check` reads

Stage documents are ordinary markdown, plus a few conventions that make the
important properties checkable. A document that ignores them fails `check`.

## Units
A **unit** is a hole, room, scene or level: anything with a puzzle. Write each as
a level-3 heading:

```
### Unit H01: Vacancy
```

Inside a unit, a `#### Solutions` subsection lists each solution as a bullet
that starts with a bold letter:

```
#### Solutions
- **A. Through 24** (portal bypass; medium): ...
- **B. The Deep End** (pure golf; hard): ...
- **C. The Sign Door** (exploration; medium): ...
```

`check` counts the solutions in every unit against the stage's `min_solutions`.
A unit may opt out with a stated reason, using an HTML comment inside it:
`<!-- solutions-exempt: a story beat with no puzzle -->`.

## Dependency charts (`deps` blocks)
In a fenced block tagged `deps`, write one edge per line: `A -> B` means "A
enables B". Several sources may share one line: `A, B -> C`. Two nodes are
reserved:
- `START` is where the unit begins.
- `GOAL` is the unit solved.

Keys and locks use prefixes: `key:lantern` and `lock:lantern`.

````
```deps
START -> walkway
walkway -> door24 -> GOAL
START -> slab4 -> coping -> GOAL
START -> stakes -> loneDoor -> signDoor -> GOAL
```
````

`check` verifies three things:
- `GOAL` is reachable from `START`.
- Every node is reachable from `START`, so there is no dead content.
- Every `lock:X` has `key:X` among its ancestors, so the key comes before the
  lock.

It also counts the **distinct routes** to `GOAL`, as a sanity check against the
solutions list.

## State (`state` blocks)
A fenced block tagged `state` holds one variable per line:
`name | set by | read by`. A variable with an empty or `-` *set by* is never
written. One with an empty or `-` *read by* is never read, which makes it a
choice that silently does not matter.

````
```state
door24.clear | H01 hole-out | H01 shortcut; atlas
routes.H01 | each solution | journal; replay
```
````

## Clues (`clues` blocks)
A fenced block tagged `clues` holds one key fact per line:
`fact | route 1 | route 2 [| route 3 …]`. `check` requires at least two routes
for every fact (the redundancy rule from [[handbook/mystery-and-lore]]).

## Provenance
Every generated stage document carries `provenance:` in its frontmatter:
machine-written, the skin and its version, and the date.
