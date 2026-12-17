# Stage 5: Requirements

Make requirements from the use cases and the concerns, with an example map.

## Inputs

- `usecases.needs`, `elements.concerns`, `keypoints`, `decisions`

## Do

1. Make an example map in chat for each use case: the rules, one or more examples for each rule, and the questions.
2. After the OK, write each rule as a requirement, in the OpenSpec form of `rules.md`. Do the quick test on each rule.
3. Turn each example into a scenario with concrete values. Add one scenario for each error case.
4. Link each requirement to one `element` and one `usecase`.
5. Set `kind: domain` or `kind: quality` where it applies. A technology choice is not a requirement: it is a decision. If there is no decision, ask.
6. An example with no result is a question.

## Ask

- Is each rule correct? Is a rule missing?
- What happens in each error case: wrong input, a repeat, a timeout, no answer?
- Which examples have no clear result?

## Stop

Wait for the OK on the example map. Then write the records and stop again.

## Done when

- Each use case need is a requirement, a decision or a question.
- Each requirement has one `SHALL`, one scenario at minimum, an element and a use case.
- `check.py --stage 5` gives no ERROR.

## Writes

`requirements`, `questions`, `decisions`
