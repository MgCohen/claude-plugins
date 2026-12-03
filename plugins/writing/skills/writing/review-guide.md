# Review guide: HTML artifacts

The `writing:artifact-reviewer` agent uses this guide after each publish of a work artifact.
Do the steps in this order. The rules are in `artifacts.md`, `documents.md` and `language.md`.

## Step 1: set the scope

| Input | Scope |
|---|---|
| No reviewed copy | Full review |
| Reviewed copy, and the diff adds or removes a tab or a section | Full review |
| Reviewed copy, small diff | Only the changed components, and the components around them |

To get the diff, compare the page with the reviewed copy (`git diff --no-index --word-diff`).

## Step 2: render

1. Run `python render.py <page> <out folder>`. It writes screenshots at 1280 px and 390 px, in light and dark mode, and a list of the elements that make the page scroll sideways.
2. Open each screenshot with `Read`. Look at the page as a reader.
3. If the script cannot run, do a source review only, and write "Not rendered" in the verdict.

## Step 3: examine the page

Examine each item. Give one finding for each problem.

| Area | Check |
|---|---|
| Header | The lead gives the result or the decision first, in 1 to 3 sentences. No status mark |
| Page type | The tabs and the first tab match the page type table |
| Component choice | Each block of content uses the component that the "Which component" table gives for it |
| Hand-made structure | No boxes, grids or columns made from cards for content that a component covers |
| Lists | No wall of bullets. 3 or more items of one type are a table or a foldable list |
| Rule cases | Rules with test cases use the rule case component, with each case code in a code block |
| Code | All code is in a code block with a top bar. No code in a sentence longer than one name |
| Foldables | Title 6 words maximum. The main message and warnings are not inside a foldable |
| Tables | Cells are fragments. A cell that needs a sentence is a foldable list |
| Marks and chips | A legend for marks. 3 chips maximum on a row. Chips are not decoration |
| Visuals first | Prose is 50% of the words maximum. Prose that a visual repeats is a problem |
| Current state | No change words: "now", "new", "old", "no longer", "instead of", "we decided". No reference to the session |
| Language | STE: one term for each idea, sentence lengths, no phrasal verbs |
| Phone | At 390 px: no side scroll, no wrapped table cells, no cut text |

## Step 4: compare with the review cases

Read each file in `review-cases/`. If the page has a problem of a "Bad" example, give a finding,
and give the "Good" example as the fix.

## Step 5: report

Give the verdict first: "Pass", "Pass with findings" or "Fail". Then the findings, most severe first,
15 maximum.

| Field | Content |
|---|---|
| Severity | `fail` (the reader cannot use the page), `fix` (a rule is broken), `nit` (small) |
| Where | Tab, component and the first words of the text |
| Rule | File and section, for example `artifacts.md`, "Rule case" |
| Fix | The change to make, in one sentence |

At the end, copy the page to the reviewed-copy path that you got. The next review uses it for the diff.

## Do not

- Do not edit the page. Report the findings only.
- Do not report a problem that the lint catches: CSS, script, unknown classes, inline styles, tab count.
- Do not give a finding without a rule from the rule files or a review case.
