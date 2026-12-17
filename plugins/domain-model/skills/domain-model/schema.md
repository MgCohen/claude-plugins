# Record schema

A model is a set of records in the database of one model page. Each record is one document. The document ID is the record ID. Relations use IDs, never names. The page builds all tabs from these records.

An export with `ArtifactData` `out_dir` writes `<dir>/<collection>/<id>.json`. The local mirror of the skill and the sample in `sample/` use the same layout, so `check.py` and `sync.py` read all three. Files and folders that start with `_` are not records.

## General rules

- IDs have a prefix and a number: `UC1`, `E4`, `R12`. Never use an ID again, also after a delete.
- `order` is a number. The page sorts each list by `order`, then by ID.
- Text fields accept `**bold**` and `` `code` `` only.
- `state` of an item: `proposed` (the agent wrote it), `uncertain` (the owner doubts it) or `approved` (the owner agreed).
- A field that is empty can be absent.

## Collections

| Collection | ID | Stage that writes it |
|---|---|---|
| `model` | `meta`, `context` | 0, and each stage gate |
| `usecases` | `UC1` | 1 |
| `neighbors` | `N1` | 2 |
| `ports` | `P1` | 2 |
| `keypoints` | `K1` | 2, 6 |
| `elements` | `E1` | 3, 4 |
| `terms` | `V1` | 3 to 7 |
| `requirements` | `R1` | 5 |
| `flows` | `F1` | 2, 6 |
| `questions` | `Q1` | all |
| `decisions` | `D1` | all |
| `risks` | `T1` | all |
| `deferred` | `X1` | all |

### `model/meta`

```json
{ "title": "Help desk", "eyebrow": "Domain model", "lead": "One sentence about the system.",
  "system": "Help desk",
  "idea": { "title": "One help desk for all support requests", "text": "…" },
  "goals": ["One entry for all tools: …"],
  "priorities": [{ "quality": "Consistency", "why": "Each tool must show the same ticket state." }],
  "stages": { "0": "approved", "1": "approved", "2": "open", "3": "todo" } }
```

- `system`: the name of the system box on the graphs.
- `lead`: 1 to 3 sentences under the page title: what the system does. Stage 1 writes it.
- `idea`: what the system does and for whom. `title` 2 to 5 words, `text` 1 to 3 sentences.
- `goals`: 2 to 6 deliverables or high-level results of the system, one sentence each.
- `priorities`: the top 3 qualities, most important first. `why`: one sentence.
- `stages`: one value for each stage `0` to `7`: `todo`, `open`, `approved` or `reopened`.

### `model/context`

```json
{ "notes": ["raw line, as the owner wrote it"], "sources": ["Support inbox export"] }
```

The text stays as the owner wrote it. The agent never edits it.

### `usecases`

```json
{ "id": "UC3", "order": 3, "title": "Customer replies by email", "sub": "A change to an open ticket",
  "scenario": "Two lines maximum, the business need.", "input": "…", "output": "…",
  "needs": ["The mail gateway can send the same email two times."],
  "state": "approved" }
```

- `needs`: the owner's words. Stage 5 makes requirements from them.

### `neighbors`

```json
{ "id": "N2", "order": 2, "name": "Mail gateway", "sends": "commands", "gets": "", "usecases": ["UC3"] }
```

- A neighbor is the person, tool or system that touches the border. If a person uses an app, the app is the neighbor, and the person is in the use case.
- `sends`: the label of the arrow to the system. `gets`: the label of the arrow back. One of the two can be empty.

### `ports`

```json
{ "id": "P1", "order": 1, "name": "Commands", "dir": "in", "element": "E3" }
```

- A port is a border input (`dir: in`) or a border output (`dir: out`).
- `element`: the first element inside that receives the input, or the element that makes the output.
- The Outside and Inside graphs use the same port names.

### `keypoints`

```json
{ "id": "K1", "order": 1, "area": "outside", "title": "Many senders, one entry",
  "sub": "A sender never needs its own path", "text": "…",
  "refs": ["T1"], "shape": { "tag": "shape", "lang": "C#", "title": "Border", "src": "…" } }
```

- `area`: `outside` or `inside`. One topic for each key point.

### `elements`

```json
{ "id": "E4", "order": 4, "name": "Ticket", "side": "middle", "mark": "done",
  "summary": "State and history of one request",
  "context": "…",
  "shape": { "tag": "sketch", "lang": "C#", "title": "Ticket.cs", "src": "…", "traces": [] },
  "concerns": ["…"],
  "links": [{ "to": "E5", "label": "changes" }],
  "interactions": { "cap": "Ticket states", "src": "stateDiagram-v2 …" },
  "usecases": ["UC1", "UC3"] }
```

- `side`: `input`, `middle` or `output`.
- `mark`: the state of the element.
  - `plan`: listed, not written yet. Stage 3 sets it.
  - `you`: clarity stops here. An open question has `element` = this ID.
  - `done`: `context`, `shape` and `concerns` are written, and no open question names it.
  - `none`: deferred. A `deferred` record names it.
- `summary`: 8 words maximum.
- `shape.tag`: see [rules.md](rules.md#snippet-tags). `traces`: R or D IDs. Necessary for `contract`.
- `links`: the arrows of the Inside graph. Relations between elements live only here.
- `interactions`: an optional Mermaid graph about this element only.

### `terms`

```json
{ "id": "V1", "order": 1, "term": "Participant", "meaning": "A person or system that sends or gets",
  "state": "approved", "avoid": ["Actor", "User"] }
```

- `avoid`: words that mean the same thing. `check.py` reports each one that it finds.

### `requirements`

```json
{ "id": "R5", "order": 5, "title": "Customer reply reopens a waiting ticket",
  "statement": "The help desk SHALL set a Waiting ticket to Open when the customer replies.",
  "scenarios": [{ "name": "Customer answers", "given": ["a ticket in state Waiting"],
                  "when": "the customer sends a reply", "then": ["the ticket state is Open"] }],
  "element": "E4", "usecase": "UC3", "state": "approved" }
```

- A requirement follows the OpenSpec form and the OpenSpec content rules (see `rules.md`). The page shows the requirements in one group for each element, as OpenSpec has one spec for each capability.
- `kind`: `behavior` (the default, can be absent), `domain` (a rule of the business) or `quality` (time, load, safety, reliability). The page shows the kind as a chip on each requirement.
- `statement`: one sentence with one `SHALL` or `MUST`.
- `scenarios`: one at minimum. `given` is optional. `when` is one event. `then` has one result at minimum.

### `flows`

```json
{ "id": "F1", "order": 1, "area": "inside", "title": "Customer replies by email", "usecase": "UC3",
  "lang": "C#", "src": "Submit(AddMessage)  border, input\n├─ …",
  "failures": ["Unknown ticket number: the gateway gets a refusal with the reason."] }
```

- `area`: `outside` (between the neighbors and the system) or `inside` (between the elements).
- A flow has `src` (a call stack, text) or `diagram` (Mermaid source, for example a `sequenceDiagram`). Not both.
- `failures`: optional. What happens when a step fails.

### `questions`

```json
{ "id": "Q2", "order": 2, "title": "Reminder rules", "text": "When does a waiting ticket get a reminder?",
  "why": "…", "options": [{ "name": "Fixed times", "text": "one rule for all tickets" }],
  "default": "Remind after 48 hours, close after 7 days",
  "element": "E7", "state": "open", "answer": "" }
```

- `state`: `open`, `closed` (the owner answered: `answer` is necessary) or `accepted` (the owner keeps the default).
- Only model questions get a record. Check questions stay in chat (see `rules.md`).
- `element` is optional. Without it, the question is global.

### `decisions`

```json
{ "id": "D3", "order": 3, "kind": "technology", "title": "One PostgreSQL database", "text": "…",
  "date": "2026-12-06", "source": "operations", "elements": ["E4"],
  "alternatives": [{ "option": "A document store", "reason": "…" }] }
```

- A decision is a design choice: how the system is built. It is the home of the parts of an OpenSpec `design.md`. The page shows decisions on the Design tab.
- `kind`: `architecture` (the default: structure, patterns, data flow), `technology` (a product, store, framework or language) or `guideline` (a rule for how to write the code).
- `text`: the choice and the reason, 1 to 3 sentences.
- `alternatives`: optional. Each option that the owner refused, with the reason.
- `elements`: optional. The elements that the decision applies to. Without it, the decision is global.
- `source`: the ID of a use case, a question or a requirement, or a short text such as "the team".
- Only what the owner agreed. A suggestion is a question. Behavior is a requirement, not a decision.

### `risks`

```json
{ "id": "T1", "order": 1, "title": "One database is one point of failure",
  "mitigation": "Daily backups and a restore test each month.", "decision": "D3", "elements": ["E4"] }
```

- The OpenSpec "Risks / Trade-offs" list: a risk and its mitigation. The page shows it on the Design tab.
- `title`: the risk, one sentence. `mitigation`: one or two sentences.
- `decision` and `elements`: optional. The decision that makes the risk, and the elements that it affects.

### `deferred`

```json
{ "id": "X1", "order": 1, "title": "Escalation to a lead", "text": "…",
  "when": "Agents report tickets that wait for more than one week.", "element": "E8" }
```

- `when`: the event that makes the topic come back.
