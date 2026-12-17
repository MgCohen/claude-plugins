# Stage 7: Close

Check the full model, close the questions, and get the owner's approval.

## Inputs

- All records.

## Do

1. Run `check.py` with no `--stage`. Fix each ERROR.
2. Read the model for drift: one name for each thing, the same state on each record, no term from an `avoid` list.
3. List the open questions. For each one, propose to keep the default (`state: accepted`), to answer it, or to defer it.
4. Propose a tag change for each shape that the owner wants to bind.

## Ask

- Which open questions do you answer now?
- Do you approve the model as the baseline?

## Stop

Wait for the approval. If an answer changes an earlier stage, set that stage to `reopened` and do it again.

## Done when

- `check.py` gives no ERROR.
- No question is `open`: each one is `closed`, `accepted`, or deferred.
- The owner approves. Set `meta.stages["7"]` to `approved`.

## Writes

All collections, `model/meta.stages`
