# Stage 4: Elements

Write the element pages, one side at a time.

## Inputs

- `elements`, `ports`, `usecases`

## Do

Do the sides in this order, with a stop after each side:

1. **Input side, forward.** Start at the input ports. Write each element until clarity stops.
2. **Output side, backward.** Start at the output ports. Ask what each neighbor needs, then write the elements that make it.
3. **Known middle.** Write the middle elements whose design is known.

For each element, write:

- `context`: 1 to 3 sentences. What the element is and its side.
- `shape`: a minimal record or interface. Main fields only, about 10 lines, `tag: sketch` unless the owner agreed more.
- `concerns`: 2 to 4 rules that are easy to break.
- `links`: the elements that it sends to or changes, with one verb each.
- `interactions`: only when a graph shows relations that text cannot.
- `mark`: `done` when the element is complete, or `you` when clarity stops here.

Where clarity stops, write a model question with a default and `element` set. Do not guess. When the question closes, change the element and set `mark: done`.

## Ask

- Show the elements of the side and the point where clarity stops.
- Which shapes bind? Propose `shape` or `contract` only with a reason.

## Stop

Wait for the OK after each side.

## Done when

- Each element that is not deferred has `context`, `shape` and `concerns`.
- Each `contract` shape has `traces`.
- Each `you` element has an open question. Each `done` element has none.

## Writes

`elements`, `questions`, `terms`
