# State

Use a state model for the states of one concept and the changes between them.

## Template

Replace each `<…>`.

```text
STATE: <Concept>
    START → <first state>
    <state> → <state> : <trigger>
    <state> → <state> | <state> : <trigger>
    <state> → END
```

## Keywords

| Keyword | Use |
|---|---|
| `STATE:` | The concept that has the states |
| `START`, `END` | The entry and the exit of the states |
| `from → to : trigger` | One change and the event that starts it |

## Guidance

- Write one change on each line. Write each permitted change. A change that is not in the model is forbidden.
- Give the trigger in words after `:`. If the trigger is obvious, do not write it.
- Write each state name in lowercase words: `queued`, `in review`.
- If a change needs a decision, put the decision in the trigger: `active → failed : a rule gives an error`.
