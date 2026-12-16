# Review guide: HTML artifacts

The `writing:artifact-reviewer` agent uses this guide after each publish of a work artifact.
Do the steps in this order. The rules are in `artifacts.md`, `documents.md` and `language.md`.

## Step 1: set the scope

| Input | Scope |
|---|---|
| No reviewed copy | Full review |
| Reviewed copy, and the diff adds or removes a tab or a section | Full review |
| Reviewed copy, small diff | Each changed component in full, and each part that refers to its facts |

A changed component is the full card, section, table or foldable item that holds a changed line.
Review it from its heading to its last line, not only the changed lines. Also examine each part
that refers to the changed facts: the lead, the cards, the tiles and the ledger.

To get the diff, run `python outline.py` on the page and on the reviewed copy, and compare the two
outlines (`git diff --no-index`). Do not diff the HTML: long lines make it unreadable. Use the diff
only to find the changed components.

## Step 2: read and render

1. Run `python outline.py <page>`. It prints each tab and each sub-tab as a text outline, without the CSS, the script
   and the code, and a summary with the words, the prose share and the code blocks of each tab.
   Read the page through the outline. Read the HTML only for the parts that you must see in detail.
2. Run `python render.py <page> <out folder>`. It writes screenshots at 1280 px and 390 px, in light and dark mode, and a list of the elements that make the page scroll sideways.
3. Open each screenshot with `Read`. Look at the page as a reader.
4. If `render.py` cannot run, do a source review only, and write "Not rendered" in the verdict.
   Do not report the checks that need a render: phone, dark mode and how diagrams show.

## Step 3: examine the page

Examine each item. Give one finding for each problem.

| Area | Check |
|---|---|
| Header | The lead gives the result or the decision first, in 1 to 3 sentences. No status mark |
| Context block | The first tab starts with the context block: problem, current situation, purpose, expected output |
| IDs and codes | No bare ID in the lead, the context block, the waits card or the recommendation card. Name first, ID second |
| Waits | If the page waits for the reader, the first tab has a waits card. A question that others depend on comes first |
| Page type | The tabs and the first tab match the page type table, also after the page changed type. Counts in the lead and cards agree with the tiles and questions |
| Tab groups | At 6 tabs or more, each set of tabs of one type (instances, variants or parts of one thing) is a tab group. No group of tabs that do not belong together. More than 6 tabs is not a problem |
| Ledger | Each list for the full page (questions, decisions, vocabulary, sources) is a parent item of the ledger, on the last tab. No tab for one such list, and no such list between other content. A decision or a source for one step or one section stays there. Answered questions are in one closed item, last in the Questions list |
| Answers | The content of the page agrees with each answered question. No decision item for an answer that only changes a value or a step |
| Repeats | Each list of items shows in one form only: no table that repeats the foldables. Each decision and each fact has one home: no key fact that its bullet repeats, no paragraph that a foldable repeats |
| Framing | Each section starts with a sentence that frames it. No more than 3 blocks in a row without an `h2`. One topic in each card, table and section |
| Heading and visual | Each heading, title and caption states what its table, list or visual shows. A claim with "only", "all" or "no" is true for each row |
| References | A reference to an item uses the exact title of that item, for example a ledger item |
| Note banners | Only a status, a risk or a warning. One in a section maximum, never two in a row |
| Empty parts | No foldable part that only refers to another part. No item with only a title and a key fact |
| Component choice | Each block of content uses the component that the "Which component" table gives for it |
| Hand-made structure | No boxes, grids or columns made from cards for content that a component covers |
| Lists | No wall of bullets. 3 or more items of one type are a table or a foldable list |
| Rule cases | Rules with test cases use the rule case component, with each case code in a code block |
| Code | All code is in a code block with a top bar. No code in a sentence longer than one name. Each name of a file, a type, a command or a setting is in `code`, in all parts |
| List form | All items of one list have the same form: all fragments or all sentences, the same start, the same labels |
| Foldables | Title 6 words maximum. The main message and warnings are not inside a foldable |
| Tables | Cells are fragments. A cell that needs a sentence is a foldable list |
| Marks and chips | A legend for marks. 3 chips maximum on a row. Chips are not decoration |
| Visuals first | Prose is 50% of the words of a tab maximum (the "Share" column of the outline). Prose that a visual repeats is a problem |
| Length | A tab or a sub-tab has 1,500 words maximum (the "Words" column of the outline). A foldable item has about 300 words |
| Current state | No change words: "now", "new", "old", "no longer", "instead of", "we decided". No history: "round", "earlier", "was", "changed to", or dates in body text, notes and data fields. No reference to the session |
| Language | STE: one term for each idea, sentence lengths, no phrasal verbs |
| Phone | At 390 px: no side scroll, no wrapped table cells, no cut text |

## Step 4: compare with the review cases

Read each file in `review-cases/`. If the page has a problem of a "Bad" example, give a finding,
and give the "Good" example as the fix.

## Step 5: report

Give the verdict first: "Pass", "Pass with nits", "Pass with findings" or "Fail". Use "Pass with
nits" when each finding is a `nit`: the writer fixes them with no new review. Then the findings,
most severe first, 15 maximum. If there are more, put the rest in a "More" list, one line each.

Give all findings in the scope in this round. Do not keep a finding for a later round. For each
finding, also examine the parts that its fix will touch, and give their findings now.

| Field | Content |
|---|---|
| Severity | `fail` (the reader cannot use the page), `fix` (a rule is broken), `nit` (small) |
| Where | Tab, component and the first words of the text |
| Rule | File and section, for example `artifacts.md`, "Rule case" |
| Fix | The change to make, in one sentence |

## Do not

- Do not edit the page. Report the findings only.
- Do not report a problem only because the lint catches it: CSS, script, unknown classes, inline
  styles, tab count. A problem of a review case is always a finding, also when the lint sees the same class.
- Do not give a finding without a rule from the rule files or a review case.
