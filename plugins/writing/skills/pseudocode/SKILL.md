---
name: pseudocode
description: Core rules and recipes for pseudocode, for a snippet of a concept when its code shape is not decided - algorithms, models, states, flows, features, mappers and folder layouts. Load it before you write pseudocode, or when a snippet must not look like a real API.
---

# Pseudocode

Use pseudocode for a snippet of a concept when its code shape is not decided. Pseudocode cannot compile, so no reader takes it for a real API. This file gives the core rules. Each kind of model has one recipe file with its template and its guidance.

## Steps

1. Select the recipe for the subject in the recipe table.
2. Read the recipe file.
3. Write the model with the template of the recipe and the core rules.
4. Examine the model with the check list of this file and of the recipe.

## Recipes

| Recipe | Use for | File |
|---|---|---|
| Algorithm | Steps and decisions | `recipes/algorithm.md` |
| Model | Parts and relations of a concept | `recipes/model.md` |
| State | States and their changes | `recipes/state.md` |
| Flow | Messages or data between parts, in order | `recipes/flow.md` |
| Feature | One use case: trigger, checks, effects, result | `recipes/feature.md` |
| Mapper | Conversion of one shape into another | `recipes/mapper.md` |
| Layout | Folders, files and their roles | `recipes/layout.md` |

- If the subject is a real type, member or API, use a snippet in the code language, not pseudocode.
- If the subject needs two recipes, write two models. For example, write a model for the parts and an algorithm for the steps.
- If no recipe fits, use the core rules and the nearest recipe. Then tell the user which recipe is missing.

## Core rules

### Form

1. Put each model in a code block with the fence label `text`. Other labels add syntax colors, and the model then looks like real code.
2. Write keywords in capital letters. Use only the keywords of this file and of the recipe.
3. Write one statement on each line. Use four spaces of indentation for each level.
4. Do not use language syntax: no `class`, `interface`, generics (`List<T>`), braces, semicolons or access modifiers.
5. Put a comment at the end of its line, after `//`.

### Names

1. Use the terms of the project vocabulary, if the project has one.
2. Write the name of a model or a subroutine as one word with a capital letter for each part: `CheckBlock`, `NoteToSummary`.
3. Write a concept name with a capital letter for each word: `Module`, `Facts File`.
4. Write a value name in lowercase words: `findings`, `target framework`.
5. Do not use code names, for example `ModuleRegistry`, unless the subject is that type.

### Content

1. Show WHAT the concept does, not HOW the code does it. Do not show caches, indexes or framework calls.
2. Show only the parts that the concept needs. A model is not a full type.
3. Write 30 lines maximum for each model. If a model is longer, split it into two models or into subroutines.
4. Do not add a behavior that the source does not give. If a behavior is necessary but not given, write it as a comment: `// not given: …`.

### Symbols and values

| Form | Meaning |
|---|---|
| `←` | Set a value |
| `→` | Gives, or goes to |
| `a \| b` | One of the values or states |
| `name: kind` | A value and its kind, in words |
| `list of X` | Zero or more items of X, in order |
| `map of X → Y` | One Y for each X |
| `optional` | The part or value can be missing |

## Check list

- The fence label is `text`.
- Each keyword is in this file or in the recipe.
- Each term is in the project vocabulary, or the model is about a new term.
- The model has no language syntax.
- The model has 30 lines maximum.
- A reader can name each step or each part without the code.
- The model adds no behavior that the source does not give.

## Non-goals

- No grammar and no parser. Reason: people and agents read the models, and no tool reads them.
- No `CLASS`, `INTERFACE` or generics. Reason: they suggest a final code shape.
- No complexity analysis on each model. Reason: most concept models do not need it. The algorithm recipe has `// COST:` for the models that need it.

## Sources

- Tom DeMarco, *Structured Analysis and System Specification* (1978): Structured English, with capital keywords and three structures.
- [ruflo `agent-pseudocode` skill](https://github.com/ruvnet/ruflo/blob/main/.agents/skills/agent-pseudocode/SKILL.md): the `ALGORITHM`, `INPUT` and `OUTPUT` layout, and `←` for assignment.
- [create-sparc `spec-pseudocode` mode](https://unpkg.com/@clduab11/gemini-flow@1.3.2/tools/migration/legacy/.roo/rules-spec-pseudocode/rules.md): "WHAT, not HOW" and the `// TEST:` comments.
- [ruflo-sparc plugin](https://raw.githubusercontent.com/ruvnet/ruflo/main/plugins/ruflo-sparc/README.md): the gate of the pseudocode phase, the base of the check list.
