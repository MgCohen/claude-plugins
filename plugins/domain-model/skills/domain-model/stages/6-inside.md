# Stage 6: Inside

Connect the elements, from border input to border output, and write the failure paths.

## Inputs

- `elements.links`, `ports`, `requirements`

## Do

1. Make sure that each port and each `links` entry is correct. The page draws the Inside graph from them.
2. Write one `flows` record (`area: inside`) for each key use case: a call stack from a border input to a border output, or a diagram.
3. Write `failures` for each flow: what happens when a step fails. Link each failure to a requirement, or write a question.
4. Write one `keypoints` record (`area: inside`) for each idea of the inside. One topic for each key point.
5. Write each design choice that the owner agreed as a `decisions` record: a structure, a pattern or a rule for the code. Add the refused `alternatives`.
6. Write each risk that the owner named as a `risks` record, with its mitigation.

## Ask

- Does the Inside graph show the correct path for each use case?
- What happens when each step of the flow fails?
- What is missing?
- Which rules must the code of all elements follow?

## Stop

Wait for the answers. Then change the elements and the rules.

## Done when

- Each input port reaches an output port through `links`.
- Each key use case has a flow with failures.

## Writes

`flows`, `keypoints`, `elements`, `decisions`, `risks`, `questions`
