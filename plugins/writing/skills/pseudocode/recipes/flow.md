# Flow

Use a flow for the messages or the data that move between parts, in order.

## Template

Replace each `<…>`.

```text
FLOW: <Name>
    <Sender> → <Receiver> : <verb> <what>
    <Sender> → <Receiver> : <verb> <what>        // <condition or rule>
```

## Keywords

| Keyword | Use |
|---|---|
| `FLOW:` | The name of the flow |
| `A → B : verb what` | A gives something to B, in this order |

## Guidance

- Write one step on each line, in the order of the steps.
- Start the text after `:` with a verb in the simple present: `sends command`, `writes facts`, `loads definition`.
- For data, the sender is the part that writes the data, and the receiver is the part that reads it or keeps it.
- If two sources go into one part, write one line for each source.
- If a step needs a decision, write an algorithm for the decision and give its name in a comment.
