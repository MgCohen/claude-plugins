---
name: domain-model
description: Make or continue the domain model of a project, stage by stage, with a stop for the owner after each stage. The model is a set of records on a model page (an artifact with a database). Requirements use the OpenSpec form. Use it when the user asks to model a domain, to define a project, its use cases, elements, rules or vocabulary, or to continue or check a domain model.
---

# Domain model

You help the owner make a domain model in 8 stages. You do one stage, show the result, ask, and stop. The owner approves each stage before the next one starts.

The model is a set of records in the database of one model page. The page builds its tabs from the records. You change records, never the page HTML.

`<skill>` below is the folder of this file. `<mirror>` is `<scratchpad>/dm`.

## Files

| File | Read it |
|---|---|
| [schema.md](schema.md) | Before you write a record |
| [rules.md](rules.md) | Before each stage: facilitator rules, snippet tags, OpenSpec form |
| `stages/<n>-<name>.md` | Only the file of the current stage |
| `scripts/check.py` | Run it at the end of each stage |
| `scripts/sync.py` | Run it to make the batch writes |
| `page/model.html` | Publish it one time for a new model. Its `GUIDE` object gives, for each segment of the page, what content goes there and how to write it |
| `sample/` | The help desk sample, as records. Use it as an example of good records |

## 1. Find the model

1. If the user gives a model page URL, use it.
2. If not, look for a line `Domain model: <url>` in the `AGENTS.md` or `CLAUDE.md` of the project.
3. If there is no model, make one:
   1. Copy `page/model.html` to the scratchpad. Change its `<title>` to `Domain model · <system name>`. Do not change other lines.
   2. Load the `artifact-capabilities` skill. Then publish the copy with the `Artifact` tool and `capabilities: {"db": {"rules": [{"path": "", "read": "view", "write": "admin"}]}, "user": {}}`.
   3. Make the empty folder `<mirror>`. Write `<mirror>/model/meta.json` with `title`, `system` and `stages` (all `todo`).
   4. If the project has an `AGENTS.md`, add the line `Domain model: <url>` to it. Tell the owner.

## 2. Read the model

Do this one time at the start of each session, and again if a write fails on a version.

1. Delete `<mirror>`. Export each collection with `ArtifactData` `list` and `out_dir: <mirror>`. Send all list calls in one message.
   Collections: `model`, `usecases`, `neighbors`, `ports`, `keypoints`, `elements`, `terms`, `requirements`, `flows`, `questions`, `decisions`, `risks`, `deferred`.
2. Record the versions from the list results: `python -I <skill>/scripts/sync.py versions <mirror> model/meta=3 elements/E1=2 …`
3. Read `<mirror>/model/meta.json`.

After that, `<mirror>` is your copy of the model. Read and edit the records there.

## 3. Find the current stage

The current stage is the first stage in `meta.stages` with the value `reopened`. If there is none, it is the first stage with `open` or `todo`.

| Stage | File |
|---|---|
| 0 Context | `stages/0-context.md` |
| 1 Use cases | `stages/1-usecases.md` |
| 2 Outside | `stages/2-outside.md` |
| 3 Inventory | `stages/3-inventory.md` |
| 4 Elements | `stages/4-elements.md` |
| 5 Requirements | `stages/5-requirements.md` |
| 6 Inside | `stages/6-inside.md` |
| 7 Close | `stages/7-close.md` |

If the user names a stage or an element, do that work. The stage gate below still applies.

## 4. Do the stage

1. Read `rules.md` and the stage file.
2. Set `meta.stages[n]` to `open`.
3. Do the "Do" part of the stage file. Write the records (see "Write records").
4. Run `python -I <skill>/scripts/check.py <mirror> --stage <n>`. Fix each ERROR. Tell the owner about each WARN that you do not fix.

## 5. Stage gate

1. Give the owner a summary in chat: what you wrote (counts and titles), the check result, and the page URL with the tab to look at.
2. Ask the questions of the stage in chat. Use the question form of `rules.md`. Never use click boxes.
3. Stop. Do not start the next stage in the same turn.
4. When the owner approves:
   1. Set `meta.stages[n]` to `approved`.
   2. Set `state: approved` on each record of the stage that has `state: proposed`. Keep `uncertain` where the owner has a doubt.
   3. You can write these changes in the same batch as the first writes of the next stage.
5. If an answer changes the content of an approved stage, set that stage to `reopened`. Do it again before the stage you were in.

## Write records

1. Edit the JSON files in `<mirror>/<collection>/<id>.json`. Each file holds the full record. Follow the `GUIDE` text of the segment that shows the record (`page/model.html`).
2. Run `python -I <skill>/scripts/sync.py writes <mirror>`. It prints the batch writes for each changed, new or deleted record.
3. Send each printed list as one `ArtifactData` `batch`, as it is.
4. When all batches succeed, run `python -I <skill>/scripts/sync.py done <mirror>`.
5. If a batch fails on a version, the owner changed a record on the page. Read the model again (section 2), apply your change again, and write again.

- For a new record, take the next free number of its prefix. Never use an ID again.
- Before you delete a record, ask the owner. Then delete its file, and remove each relation to its ID.
- `model/context` holds the owner's own words. Never edit them.
