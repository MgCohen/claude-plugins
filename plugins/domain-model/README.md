# Domain model

This plugin helps the owner of a project make a domain model in 8 stages. Claude does one stage, shows the result, asks, and stops until the owner approves.

The model is a set of records with stable IDs on one model page: an artifact with a database. The page builds its tabs from the records, so a name lives in one record and the tabs cannot drift. Requirements use the OpenSpec form and content rules: one `SHALL` or `MUST` statement, GIVEN, WHEN and THEN scenarios, and no implementation details.

## Parts

| Part | File | Contains |
|---|---|---|
| Router skill | `skills/domain-model/SKILL.md` | Find the model, the current stage, the stage gate |
| Stages | `skills/domain-model/stages/` | One file for each stage: Inputs, Do, Ask, Stop, Done when, Writes |
| Rules | `skills/domain-model/rules.md` | Facilitator rules, question form, snippet tags, OpenSpec form |
| Schema | `skills/domain-model/schema.md` | The record collections and their fields |
| Check | `skills/domain-model/scripts/check.py` | Consistency checks on exported records |
| Sync | `skills/domain-model/scripts/sync.py` | The local mirror of the records, and the batch writes for each change |
| Model page | `skills/domain-model/page/model.html` | The page that builds the tabs from the records |
| Sample | `skills/domain-model/sample/` | A help desk model as records |

## Stages

`0 Context → 1 Use cases → 2 Outside → 3 Inventory → 4 Elements → 5 Requirements → 6 Inside → 7 Close`

## Model page tabs

| Tab | Built from |
|---|---|
| Main | `model/meta`, `usecases`, `model/context` |
| Overview | Counts, coverage of each use case, `meta.stages` |
| Design | `decisions` (architecture, technology, guidelines, with alternatives), `risks` |
| Blackbox | `neighbors`, `ports`, `elements.links`, `flows`, `keypoints` |
| Elements | An inventory subtab, then one subtab for each record of `elements` |
| Requirements | `requirements`, in one group for each element |
| Ledger | `questions`, `deferred`, `terms` |

## Check

```
python skills/domain-model/scripts/check.py <export dir> [--stage N]
```

The script reads a folder with the layout `<collection>/<id>.json`. This is the layout of an `ArtifactData` export with `out_dir`, and of `sample/`.
