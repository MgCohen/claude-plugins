# Model

Use a model for the parts of a concept and its relations to other concepts. A model has no steps.

## Template

Replace each `<…>`. Delete the lines that the concept does not need.

```text
MODEL: <Concept>
    IS A <Concept>
    HAS <value>: <kind>
    HAS optional <Part>
    HAS many <Part>
        HAS <value>: <kind>                      // a value of each <Part>
    OWNS <Part>                                  // <who cannot use it>
    USES <Concept>
    EXPOSES <Part>                               // <who uses it>
```

## Keywords

| Keyword | Use |
|---|---|
| `MODEL:` | A concept and its parts |
| `IS A` | Is a kind of another concept |
| `HAS` | Contains one part or one value |
| `HAS optional` | Contains a part that can be missing |
| `HAS many` | Contains zero or more items |
| `OWNS` | Contains a part that others cannot use |
| `USES` | Depends on another concept |
| `EXPOSES` | Gives a part to other concepts |

## Guidance

- To show the parts of a part, indent them under it. Use two levels maximum. For a deeper concept, write a second model.
- Write a value with its kind in words: `HAS name: text`. Write a fixed set with `|`: `HAS kind: answer | reaction`.
- Put a rule of a relation in a comment on its line: `OWNS internal types // other modules cannot use them`.
- If the place of each part matters (folders or files), use the layout recipe.
