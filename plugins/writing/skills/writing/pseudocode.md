# Pseudocode

Use pseudocode for a snippet of a concept when its code shape is not decided. Pseudocode cannot compile, so no reader takes it for a real API. This file gives one notation for two kinds of model: logic models and structure models.

The samples show the notation. They are not specifications.

## When to use it

| Subject | Use |
|---|---|
| A real type, member or API | Snippet in the code language |
| Steps or decisions of a concept | Logic model |
| Parts, relations or states of a concept | Structure model |

If a snippet shows a shape that a task must not copy, use pseudocode.

## Shared rules

1. Put each model in a code block with the fence label `text`. Other labels add syntax colors, and the model then looks like real code.
2. Write keywords in capital letters. Use only the keywords of this file.
3. Use the terms of the project vocabulary, if the project has one. Write a concept name with a capital first letter: `Module`, `Slice`, `Request`.
4. Do not use code names, for example `ModuleRegistry`, unless the subject is that type.
5. Write one statement on each line. Use four spaces of indentation for each level.
6. Do not use language syntax: no `class`, `interface`, generics (`List<T>`), braces, semicolons or access modifiers.
7. Put a comment at the end of its line, after `//`.

| Symbol | Meaning |
|---|---|
| `←` | Set a value |
| `→` | Gives, or goes to |
| `\|` | Or, between values or states |

## Logic models

A logic model shows the steps and the decisions of a concept: an algorithm, a rule or a handler.

### Sample: a check of the slices of a block

```text
ALGORITHM: CheckBlock
INPUT: block
OUTPUT: list of Finding

    IF block has no Definition
        FAIL "The block has no definition"          // TEST: a block with no definition fails
    END IF
    findings ← empty list
    FOR EACH slice IN block.slices
        ADD CheckSlice(slice) TO findings
    END FOR
    RETURN findings

SUBROUTINE: CheckSlice
INPUT: slice
OUTPUT: list of Finding

    findings ← empty list
    FOR EACH dependency IN slice.dependencies
        IF dependency is in another Module
        AND dependency is not a Request
            ADD Finding(slice, dependency) TO findings   // TEST: a slice that uses another module gives a finding
        END IF
    END FOR
    RETURN findings
```

### Keywords

| Keyword | Use |
|---|---|
| `ALGORITHM:` | The name of the model |
| `SUBROUTINE:` | A named part of an algorithm |
| `INPUT:`, `OUTPUT:` | The values in and out, in words |
| `IF`, `ELSE IF`, `ELSE`, `END IF` | A decision |
| `AND`, `OR`, `NOT` | Parts of a condition |
| `FOR EACH … IN`, `END FOR` | Each item of a collection |
| `WHILE`, `END WHILE` | Repeat while a condition is true |
| `ADD … TO` | Put an item in a collection |
| `RETURN` | Give the result and stop |
| `FAIL` | Stop with an error and its reason |

To call a subroutine, write its name with its input in parentheses: `CheckSlice(slice)`.

### Rules

1. Show WHAT the concept does, not HOW the code does it. Do not show caches, indexes or framework calls.
2. Make each step one action or one decision that a reader can name.
3. If a block has more than seven lines, move it to a `SUBROUTINE`.
4. Show each error path with `FAIL`, or with a `RETURN` of a finding. Do not put an error path only in a comment.
5. Show the edge cases: an empty input, a missing value, a duplicate value.
6. Put a `// TEST:` comment on each behavior that a test must prove.
7. If the cost matters, put a `// COST:` comment on the line, for example `// COST: O(n)`.

## Structure models

A structure model shows the parts of a concept, their relations and their states. It has no steps.

### Samples

```text
MODEL: Feature
    IS A Module
    HAS name: text
    HAS many Slice
    OWNS internal types                     // other modules cannot use them
    EXPOSES many Request                    // other modules send these

STATE: Evaluation
    queued → active
    active → passed | failed
    failed → active                         // a new run of the same block

FLOW: A command from a host
    Host → Bus : command
    Bus → Validator : command               // an input error stops the flow
    Bus → Handler : command
    Handler → Host : response
```

### Keywords

| Keyword | Use |
|---|---|
| `MODEL:` | A concept and its parts |
| `STATE:` | The states of a concept and their changes |
| `FLOW:` | The messages between parts, in order |
| `IS A` | Is a kind of another concept |
| `HAS` | Contains one part or one value |
| `HAS many` | Contains zero or more items |
| `OWNS` | Contains a part that others cannot use |
| `USES` | Depends on another concept |
| `EXPOSES` | Gives a part to other concepts |

### Rules

1. Write a value as `name: kind`. Write the kind in words: `text`, `number`, `yes or no`, `date`.
2. Write a collection in words: `list of Finding`, `map of name → Module`.
3. Write a fixed set of values with `|`: `passed | failed`.
4. In a `STATE`, write one change on each line: `from → to`.
5. In a `FLOW`, write one message on each line: `sender → receiver : message`.
6. Show only the parts that the concept needs. A model is not a full type.

## Non-goals

- No grammar and no parser. Reason: people and agents read the models, and no tool reads them.
- No `CLASS`, `INTERFACE` or generics. Reason: they suggest a final code shape.
- No complexity analysis on each model. Reason: most concept models do not need it. Use `// COST:` only where the cost matters.

## Sources

- Tom DeMarco, *Structured Analysis and System Specification* (1978): Structured English, with capital keywords and three structures.
- [ruflo `agent-pseudocode` skill](https://github.com/ruvnet/ruflo/blob/main/.agents/skills/agent-pseudocode/SKILL.md): the `ALGORITHM`, `INPUT` and `OUTPUT` layout, and `←` for assignment.
- [create-sparc `spec-pseudocode` mode](https://unpkg.com/@clduab11/gemini-flow@1.3.2/tools/migration/legacy/.roo/rules-spec-pseudocode/rules.md): "WHAT, not HOW" and the `// TEST:` comments.
- [ruflo-sparc plugin](https://raw.githubusercontent.com/ruvnet/ruflo/main/plugins/ruflo-sparc/README.md): the gate of the pseudocode phase, the base of the check list.

## Check list

- The fence label is `text`.
- Each keyword is in a keyword table of this file.
- Each term is in the project vocabulary, or the model is about a new term.
- The model has no language syntax.
- A reader can name each step or each part without the code.
- In a logic model, each error path is explicit, and each behavior that a test must prove has a `// TEST:` comment.
