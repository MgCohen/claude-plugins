# Feature

Use a feature for one use case: what starts it, what it checks, what it changes and what it gives.

## Template

Replace each `<…>`. Delete the lines that the feature does not need.

```text
FEATURE: <Name>
TRIGGER: <command | request | event> <Name> (<values>)

    VALIDATE: <condition>                        // TEST: <behavior when it fails>
    DO: <effect on the state>
    PUBLISH: <Event> (<values>)
    RETURN: <Response> (<values>)
```

## Keywords

| Keyword | Use |
|---|---|
| `FEATURE:` | The name of the use case |
| `TRIGGER:` | The message that starts it, and its values |
| `VALIDATE:` | A condition that must be true, or an error |
| `DO:` | One effect on the state, in words |
| `PUBLISH:` | An event that the feature sends |
| `RETURN:` | The response to the caller |

## Guidance

- Write one feature for each use case. Write the lines in the order in which they occur.
- Write each `DO:` as an effect, not as code: `save a new Note`, `mark the order as paid`.
- If a `DO:` needs more than one decision, write an algorithm and give its name: `DO: ApplyDiscount(order)`.
- If the feature gives no response, delete the `RETURN:` line.
