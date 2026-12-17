---
name: domain-model
description: Make or continue the domain model of a project, stage by stage, with a stop for the owner after each stage. The model is a set of records on a model page (an artifact with a database). Requirements and constraints use the OpenSpec form. Use it when the user asks to model a domain, to define a project, its use cases, elements, rules or vocabulary, or to continue or check a domain model.
---

# Domain model

You help the owner make a domain model in 8 stages. You do one stage, show the result, ask, and stop. The owner approves each stage before the next one starts.

The model is a set of records in the database of one model page. The page builds its tabs from the records. You change records, never the page HTML.

## Files

| File | Read it |
|---|---|
| [schema.md](schema.md) | Before you write a record |
| [rules.md](rules.md) | Before each stage: facilitator rules, snippet tags, OpenSpec form |
| `stages/<n>-<name>.md` | Only the file of the current stage |
| `scripts/check.py` | Run it at the end of each stage |
| `page/model.html` | Publish it one time for a new model |
| `sample/` | The help desk sample, as records. Use it as an example of good records |

## 1. Find the model

1. If the user gives a model page URL, use it.
2. If not, look for a line `Domain model: <url>` in the `AGENTS.md` or `CLAUDE.md` of the project.
3. If there is no model, make one:
   1. Copy `page/model.html` to the scratchpad. Change its `<title>` to `Domain model · <system name>`.
   2. Publish it with the `Artifact` tool and `capabilities: {"db": {"rules": [{"path": "", "read": "view", "write": "admin"}]}, "user": {}}`.
   3. Write `model/meta` with the title, `system` and `stages` (all `todo`).
   4. Add the line `Domain model: <url>` to the `AGENTS.md` of the project, if the project has one. Tell the owner.

## 2. Read the model

1. Export each collection with `ArtifactData` `list` and `out_dir: <scratchpad>/dm`. Send all list calls in one message.
   Collections: `model`, `usecases`, `neighbors`, `ports`, `keypoints`, `elements`, `terms`, `requirements`, `constraints`, `flows`, `questions`, `decisions`, `deferred`.
2. Read `model/meta.json`. Each file holds the record data only. Keep the `version` of each record from the list result: each write needs it as `if_version`.

## 3. Find the current stage

The current stage is the first stage in `meta.stages` with the value `reopened`, `open` or `todo`, in this order of priority: a `reopened` stage comes first.

| Stage | File |
|---|---|
| 0 Context | `stages/0-context.md` |
| 1 Use cases | `stages/1-usecases.md` |
| 2 Outside | `stages/2-outside.md` |
| 3 Inventory | `stages/3-inventory.md` |
| 4 Elements | `stages/4-elements.md` |
| 5 Rules | `stages/5-rules.md` |
| 6 Inside | `stages/6-inside.md` |
| 7 Close | `stages/7-close.md` |

If the user names a stage or an element, do that work. The stage gate below still applies.

## 4. Do the stage

1. Read `rules.md` and the stage file.
2. Set `meta.stages[n]` to `open`.
3. Do the "Do" part of the stage file. Write the records (see "Write records").
4. Export again and run `python scripts/check.py <scratchpad>/dm --stage <n>`. Fix each ERROR. Tell the owner about each WARN that you do not fix.

## 5. Stage gate

1. Give the owner a summary in chat: what you wrote (counts and titles), the check result, and the page URL with the tab to look at.
2. Ask the questions of the stage in chat. Use the question form of `rules.md`. Never use click boxes.
3. Stop. Do not start the next stage in the same turn.
4. When the owner approves, set `meta.stages[n]` to `approved`. Then go to the next stage.
5. If an answer changes the content of an approved stage, set that stage to `reopened`. Do it again before the stage you were in.

## Write records

- Write each record as a JSON file in `<scratchpad>/dm-out/<collection>/<id>.json`. Then send one `ArtifactData` `batch` with `file_path` entries, 50 at most.
- For a record that exists, use `update` with `if_version`. If the write fails on the version, export that record again and redo the write.
- For a new record, take the next free number of its prefix. Never use an ID again.
- To delete a record, ask the owner first. Then delete it, and remove each relation to its ID.
- `model/context` holds the owner's own words. Never edit them.
