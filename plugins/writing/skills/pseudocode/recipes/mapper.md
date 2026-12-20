# Mapper

Use a mapper for the conversion of one shape into another: a record into a response, an input into a record, or a file into a model.

## Template

Replace each `<…>`.

```text
MAPPER: <Name>
FROM: <Concept>
TO: <Concept>

    <target value> ← <source>.<value>
    <target value> ← <source>.<value>, or <default> if it is missing
    <target value> ← <part> of each item of <source>.<collection>
    <target value> ← none                        // no source
```

## Keywords

| Keyword | Use |
|---|---|
| `MAPPER:` | The name of the conversion |
| `FROM:`, `TO:` | The source shape and the target shape |
| `target ← source` | One target value and where it comes from |

## Guidance

- Write one target value on each line, in the order of the target shape.
- Give the default of each value that can be missing.
- If a value of the source has no target, write a comment: `// not mapped: <value>`.
- If the conversion needs a decision, write it in words on the line: `status ← "late" if the due date is past, or "open"`.
