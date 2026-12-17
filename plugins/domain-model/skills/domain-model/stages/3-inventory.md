# Stage 3: Inventory

List all elements, from input to output, also the planned ones.

## Inputs

- `usecases`, `neighbors`, `ports`

## Do

1. Write one `elements` record for each element: `name`, `side`, `summary` (8 words maximum), `usecases`, `order` (input first, output last). Set `mark: plan`, or `mark: none` with a `deferred` record.
2. Give each element a first shape with `tag: sketch`, if its shape is clear. Main fields only.
3. Set `element` on each port.
4. Add the terms that the model already uses and that have a special meaning. State `proposed`.
5. Write each technology choice that the owner already agreed as a `decisions` record with `kind: technology`. Keep other limits as use case `needs`: stage 5 makes requirements from them.

## Ask

- Is the element list complete, and is the order correct?
- Does each name say what the element is? Is a name already used for something else?
- Which elements wait for a later version?

## Stop

Wait for the OK.

## Done when

- Each element traces to a use case. Each use case has an element that makes its output.
- Each port has an element.
- `check.py --stage 3` gives no ERROR.

## Writes

`elements`, `ports`, `terms`, `decisions`, `questions`, `deferred`
