# Stage 2: Outside

Show the system as one box with its neighbors and its border.

## Inputs

- The approved `usecases`.

## Do

1. Write one `neighbors` record for each tool, system or person that touches the border (see `schema.md`). Give `sends`, `gets` and `usecases`.
2. Write one `ports` record for each border input and each border output. Give the ports names of 1 to 3 words.
3. Write one `keypoints` record (`area: outside`) for each limit or high-level idea of the border. One topic for each key point.
4. Optional: write a `flows` record (`area: outside`) for a key use case: a sequence diagram between the neighbors and the system.
5. Leave `ports.element` empty until stage 3.

## Ask

- Are the neighbors, the inputs and the outputs correct?
- Can a neighbor send the same input two times? Can an input arrive late or out of order?
- What is missing?

## Stop

Wait for the OK.

## Done when

- Each use case has its neighbors.
- Each input and output of a use case has a port.
- Outside has one key point at minimum. If it has none, the outside is not clear yet: ask.

## Writes

`neighbors`, `ports`, `keypoints`, `flows`, `questions`
