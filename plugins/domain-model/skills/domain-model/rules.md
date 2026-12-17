# Rules for all stages

## Facilitator rules

- Collect first, then decide. Give names to elements last.
- Never guess in silence. Write a question with a default, and show the default to the owner.
- A decision or a requirement is only what the owner agreed. A suggestion is a question.
- Each rule needs one concrete example at minimum. An example with no result is a question.
- Ask "what is missing?" at the end of each stage. A stage with zero questions is a warning sign.
- Write the current design only. Changes go in the stage summary, not in the records.
- Give each thing one name. Use that name in all records. If the owner uses a second word for it, add it to `avoid` of the term.

## Question form

Ask each question in chat, as text. Put all open questions one below the other.

```
**Q3. <the question in one sentence>**
- Context: <why it matters, 1 or 2 sentences>
- Options: <option A: effect>; <option B: effect>
- Default: <what the model uses until you answer>
```

Two kinds of questions:

- **Check questions** ask the owner to confirm the work of the stage, for example "Is the element list complete?". Ask them in chat only. They have no ID and no record.
- **Model questions** are about an unknown in the domain. Each one gets a `questions` record with the same ID, a `default` and `options`. Set `element` when one element waits for the answer.

When the owner answers a model question:

1. Set `state: closed` and `answer`. If the owner keeps the default, set `state: accepted` instead.
2. Put the answer where it belongs: a change to records of the current stage, a `decisions` record with `source` = the question ID, or a note in `model/context` (stage 0 only).
3. If the answer changes an approved stage, set that stage to `reopened`.

## Vocabulary

- A term is a word with a meaning special to this model. A word with its usual meaning stays out, for example "branch" for a git branch.
- Add a term only when the model already uses it, or when the owner asks for it. Never add a term ahead of time.
- A new term starts as `proposed`. Only the owner sets `approved`.

## Snippet tags

Each shape has one tag. The tag tells the agent that builds the system how much the shape binds.

| Tag | Meaning | The building agent may |
|---|---|---|
| `sketch` | Intent only. This is the default. | Rename, split or replace it |
| `shape` | Names, members and invariants bind | Add members. Report each removal |
| `contract` | Exact | Change it only through a decision |
| `no-go` | Must not exist | Never build it |

- Start each shape as `sketch`. Change the tag only when the owner agrees.
- A `contract` shape has `traces`: one R or D ID at minimum.
- A `sketch` names no product, store or framework, for example PostgreSQL or Marten. Such a name needs a decision.
- `lang` is only the notation of the shape, for example C#. It is not a technology choice.
- Shape limits: main fields only, no method bodies, about 10 lines. A key method is optional.

## OpenSpec form

Requirements use the form and the content rules of OpenSpec specs. A requirement is a behavior contract, not an implementation plan.

- `statement`: one sentence, one behavior, one `SHALL` or `MUST`.
- `scenarios`: one at minimum. Each has a `name`, an optional `given` list, one `when` event and a `then` list.
- Give a scenario to each edge case and each error case. Use concrete values: "ticket 7", not "a ticket".
- `kind`: `behavior` (the default), `domain` (a rule of the business) or `quality` (time, load, safety, reliability).

Good content for a requirement:

- Behavior that users or other systems see and use
- Inputs, outputs and error cases
- External limits: security, privacy, reliability, compatibility, time

Not for a requirement:

- Names of internal classes or methods
- Libraries, frameworks, stores and languages: these are decisions
- Implementation steps: these go to the element shapes and the flows

**Quick test:** if the implementation can change and the visible behavior stays the same, the item is not a requirement. Make it a decision, a shape or a concern.

Example:

```json
{ "id": "R3", "title": "Customer reply reopens a waiting ticket",
  "statement": "The help desk SHALL set a Waiting ticket to Open when the customer replies.",
  "scenarios": [{ "name": "Customer answers", "given": ["a ticket in state Waiting"],
                  "when": "the customer sends a reply",
                  "then": ["the ticket state is Open", "the owner gets a notice"] }],
  "element": "E4", "usecase": "UC3", "state": "proposed" }
```

## Text and graphs

- Text fields: short sentences. `**bold**` and `` `code` `` only.
- An element `summary` has 8 words maximum. A use case `scenario` has 2 lines maximum.
- Graphs: 3 to 10 nodes, labels of 4 words maximum, edge labels of one verb.
- The page draws the Outside and Inside graphs from `neighbors`, `ports` and `elements.links`. Do not write these graphs by hand.
- An element `interactions` graph is optional. Use it only when it shows relations that text cannot.
