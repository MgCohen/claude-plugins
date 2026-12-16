# Artifacts: house style

These rules apply to HTML artifacts for work: decisions, audits, research, plans, architecture and
reference pages. They do not apply to games, invitations or other occasion pages.

**Precedence.** For work artifacts, the house style comes before the design defaults of the
`artifact-design` guide: fonts, colors, the label line, the layout and the page picture. Keep the
page contract of that guide: title, safe areas, dark mode, phone width and allowed hosts.

## Steps

1. Copy `starter.html`. Keep its CSS and its script without changes.
2. Choose the page type in the table below. Make the tabs of that type.
3. For each part of the content, find its component in "Which component" below. Copy the sample
   from the starter tab that the table names. Delete each component that the page does not use.
4. Write all visible text in STE (`language.md`). Apply `documents.md` for length and structure.
5. Do "Before you publish" below on each changed component, then publish.
6. Examine the page with the check list at the end of this file.

## Before you publish

Do this check before each publish, also for a publish that only fixes review findings. A changed
component is the full card, section, table or foldable item that holds a changed line.

1. Read each changed component from its heading to its last line. Do not read only the changed line.
2. **Heading and visual.** Each heading, title and caption states what its table, list or visual
   shows. When you delete or change a row, a column or an item, change the heading too. A claim
   with "only", "all" or "no" must be true for each row.
3. **One home.** Each fact is in one place: a key fact and its bullet, a paragraph and a foldable,
   a table and a foldable do not repeat it.
4. **One term.** One term for each idea in the component. A reference uses the exact title of the
   item that it refers to, for example a ledger item.
5. **Names.** Each name of a file, a type, a command or a setting is in `code`, in all parts.
6. **Same form.** All items of one list have the same form: all fragments or all sentences, the
   same start, the same labels.
7. **Neighbors.** Find each other part that refers to the changed facts: the lead, the cards, the
   tiles, the ledger. Make them agree.

Decisions and values: `house-style-decisions.md`. All components on one page: `gallery/gallery.html`.

## Which component

| Content | Component | Starter tab |
|---|---|---|
| The problem, the current situation, the purpose and the expected output | Context block | Summary |
| The decisions that wait for the reader | Waits card | Summary |
| The decision or the answer | Recommendation card | Summary |
| 3 or 4 key figures | Stat tiles | Summary |
| 2 to 12 values to compare | Bar rows | Summary |
| A status, a risk or a warning | Note banner | Details |
| Items with the same attributes | Table, marks for states | Details |
| Findings, decisions, proposals | Foldable list | Details |
| A rule or a check with test cases | Rule case | Details |
| Code from a file, an API shape | Code block | Details |
| Steps of a plan, progress | Status tiles and roadmap | Plan |
| Dated answers and decisions | Decision log table | Plan |
| Folders, projects, types | Tree: each branch folds, a note bar under it | Structure |
| A tree about states | Tree with state squares and a legend | Structure |
| The calls of one code path | Call stack | Structure |
| The fields of one item | Properties table | Structure |
| A list of 20 items or more | Inventory: filter bar, share bar, group rows | Inventory |
| Tabs of one type: instances, variants or parts | Tab group: a row of sub-tabs | Parts |
| A list for the full page: questions, decisions, vocabulary, sources | Ledger: one parent item for each list | Ledger |
| Open questions | Question form, in the ledger | Ledger |

Do not make a new component for content that this table covers.

## Page types

Each type starts its first tab with the context block.

| Type | First tab, after the context block | Other tabs |
|---|---|---|
| Decision | Waits card, recommendation card | One tab for each option, Ledger |
| Audit or research | Stat tiles, main visual | Findings, Options, Prior art |
| Plan | Status tiles, roadmap | Details, Ledger |
| Architecture or reference | Main diagram, parts table | One tab for each part |

- Use tabs when the page has more than about 1,500 words. 2 tabs minimum, no maximum.
- If the page has 6 tabs or more, examine the tabs for groups (see "Tab group").
- Tab names: 2 words maximum, no numbers.
- If the page has a list for the full page, the last tab is the Ledger tab (see "Ledger").
- Put open questions in the ledger, as a question list. Put a question that other answers
  depend on first.
- If the page waits for the reader, the first tab has a waits card after the context block, also
  when the full questions are in the ledger.
- When a page changes type, for example from Decision to Plan, make the first tab and the tab
  order of the new type. Each count in the lead and the cards must agree with the tiles and the
  questions.

## Components

| Component | Class | Use for |
|---|---|---|
| Page header | `header`, `.eyebrow`, `.lead` | Each page |
| Context block | `.card` with four `.lbl` parts | The top of the first tab |
| Waits card | `.card` with a list | The decisions that wait for the reader |
| Tabs | `nav.tabs`, `section.tab` | Long pages |
| Tab group | `nav.subtabs`, `section.sub` | Tabs of one type |
| Ledger | `.fl` with one parent item for each list | The lists for the full page, on the last tab |
| Card | `.card` | A group with a heading |
| Recommendation card | `.card.rec` | The decisions, on the first tab |
| Note banner | `.note`, `.ok`, `.warn`, `.bad` | A status, a risk, a warning |
| Table | `.tw` | Items with the same attributes |
| Mark | `.mk` with a health class and a stage symbol | The state of an item |
| Chip | `.chip`, `.ok`, `.warn`, `.bad`, `.info` | A reference or a category in one word |
| Plan | `.tiles`, `.rm` | A roadmap with steps and items |
| Stat tiles | `.stats`, `.stat` | 3 or 4 key figures |
| Bar rows | `.bars`, `.bar` | 2 to 12 values to compare |
| Foldable list | `.fl` | 3 or more items of one type |
| Rule case | `.fl` with child `.fl`, `.note`, `.cb` | A rule with its test cases |
| Code block | `.cb` | Code from a file, or an API shape |
| Code in a sentence | `code` | A name in normal text |
| Inventory | `.inv`, `.fbar`, `.sbar` | 20 items or more, with filters |
| Tree | `.tree-box`, `ul.tree` | Folders, projects, types |
| Call stack | `.cb` with a plain `pre` | The calls of one code path |
| Properties | `.tw`, two columns | The fields of one item |
| Diagram box | `.box`, `.cap`, `.legend` | A diagram |

### Page header

- The label line gives the project and the topic: "Umpire · Check system".
- The page shows no status mark (draft, done). If the reader must know the status, use a note banner
  with the reason.
- The lead gives the result or the decision in 1 to 3 sentences.

### Context block

The one place on the page where prose is the default. It tells a reader who never saw the session
why the page exists.

| Part | Content |
|---|---|
| Card | `.card` with the heading "Why this page", first on the first tab |
| Problem | 1 to 3 sentences: what is wrong or what is missing |
| Current situation | 1 to 3 sentences: the state today, with figures |
| Purpose | 1 sentence: what the page does |
| Expected output | A short list: what the reader gets or must give, for example "A plan", "Your answers to 5 questions" |

- Each part has a `.lbl` label above it, in this order.
- Write each name in full. No ID or code that the reader must look up (see "IDs and codes").
- The recommendation card, the tiles and the main visual come after the context block.

### Waits card

- A `.card` with the heading "Waits for you", after the context block on the first tab.
- One line for each decision that waits for the reader: the ID, the question in a few words and the
  default.
- Use it when the page waits for the reader. The full questions stay in the ledger.

### Tab group

A tab group is one tab with a row of sub-tabs. It keeps the tab bar short when tabs of one type
repeat.

| Part | Content |
|---|---|
| Group tab | One `section.tab` with the name of the type: "Elements", "Options", "Parts" |
| Frame sentence | One sentence: what the sub-tabs have in common |
| Sub-tab row | `nav.subtabs` with one button for each sub-tab, `data-t="group/name"` |
| Sub-tab | `section.sub` with `data-p="group/name"`. Each sub-tab but the first has `hidden` |

- Tabs belong to one group when they are instances, variants or parts of one thing, or when they
  use the same template.
- If the page has 6 tabs or more, move each set of such tabs into a tab group.
- Make a group only for tabs that belong together. Do not make a group only to decrease the
  number of tabs.
- A page with more than 6 tabs is correct when the tabs that remain do not belong together.
- A group has 2 sub-tabs minimum. A page can have more than one group, and tabs outside a group.
- Keep the first tab and the Ledger tab outside the groups.
- Sub-tab names: 2 words maximum, no numbers. The word limit of a tab applies to each sub-tab.
- If the sub-tabs use one template, give each sub-tab the same sections in the same sequence.

### Sections and framing

- Start each section with one sentence that says what the reader sees and what matters in it.
- Group the blocks of one topic in a card with an `h2` that states the point. Use `.lbl` only
  inside a card or a foldable.
- One topic in each card, table and section. Each table column holds one kind of value, and its
  header names that kind.
- Put the sources of one section in one `.src` line at the end of that section, not in a table
  with content. The sources of the full page go in the ledger.
- Put instructions for the session that writes the page in one closed foldable at the end of the
  page, not between the reader content.

### IDs and codes

- At the first use on each tab, write the name first and the ID second: "the typed tags build (D6)".
- No bare ID in the lead, the context block, the waits card or a recommendation card line.
- If the page needs a vocabulary, put it in the ledger. Write each name in full at its first use,
  so that the reader can read the first tab without the vocabulary.

### One home for each fact

- Each decision has one home:

| Decision | Home |
|---|---|
| A decision for the full page: an architecture decision, a rule | An item of the Decisions list, in the ledger |
| A decision for one step of a plan | The plan step |

- A question item is not the home of a decision. It shows the answer in its key fact. Most
  answers change the content and need no decision item (see "Ledger").
- Other parts refer to the home by name. They do not repeat the list or the reasons.
- A decision log records only changes to decisions. It does not repeat the answers.

### Note banner and recommendation card

- Use a note banner only for a status, a risk or a warning. A definition or an explanation is a
  paragraph. An example goes in a code block or a card.
- One note banner in a section maximum. Never two note banners in a row.
- Start a note banner with bold words that give the point: "**Risk.** …".
- Edge color: blue for information, green for done, amber for a draft or a risk, red for a failure.
- A recommendation card has one line for each decision, with the decision name in bold. Each line
  gives the choice and refers to the home of the decision, or to its question while the decision
  is open. No reasons in the card. The rejected option comes last, as "**Not recommended:** …".

### Table

- Put each table in `.tw`. Put the unit in the header: "Time (s)".
- Cell text never wraps. Write short cells.
- On a narrow screen, the script shrinks the table to fit. If the table must shrink below 70%, the
  script shows one card for each row.
- If a cell needs a sentence, the content is too much for a table. Use a foldable list. The lint
  fails a cell with more than 8 words.
- A column that holds one value in most rows becomes a group row or a key fact.

### Mark

A mark gives the state of an item. It is the mark of the stream tracker.

| Part | Values |
|---|---|
| Color: health | `done` green, `prog` blue (in progress), `you` amber (waits for you), `blocked` red, `plan` purple (planning), `none` grey (not started) |
| Symbol: stage | ✓ merged or done, ? waits for an answer, ▶ running, ‖ stopped, × cancelled, no symbol |

- Each page that uses marks shows the legend (`.marks`) once, near the top of the first tab that uses them.
- Use marks, not chips, for each state: in tables, foldables, trees and plans.

### Chip

- A chip gives a reference to a decision or a phase ("K4", "P7"), or a category ("answer", "decision").
- An ID chip is correct only when the same item has a name on the page.
- One fixed word for each category on a page.
- Up to 3 chips on one row. No chips for decoration.

### Foldable list

One component for all lists of items: findings, decisions, proposals, questions and plan phases.

| Part | Rule |
|---|---|
| Box | One box for each item, with a gap between |
| Title | 6 words maximum, one line, cut with "…" when closed |
| Key fact | Optional second line, 13px grey |
| ID | Only when readers refer to items by ID: K1, Q1, P3 |
| State | One mark at the right. References as chips, up to 3 |
| Open content | Full width, under a line |
| Sizes | Title 15 bold, key fact 13, ID 12 code font, chip 11 code font |

- One list has one form. Use a table when each item fits in one row. Use a foldable list when items
  need more. Do not show the same items in a table and in a foldable list: the closed titles and
  key facts are the summary.
- A diagram before the list is correct only when it shows relations that the list cannot show,
  for example the order or the dependencies.
- Keep the items closed. Do not put the main message or a warning in an item.
- **Nested items:** an open item can hold a child list (`.fl` in `.body`). The children show as
  boxes on a grey area. 3 levels maximum.
- **Groups:** split a long list into one parent item for each group, for example "Gaps". The key
  fact gives the count: "9 items".
- **Sections:** split a long item into parts, each with a `.lbl` label above it: "Where",
  "Why it matters", "Fix". All items of one list use the same labels, in the same order. Leave out
  a label that has no new content. A part that only refers to another part of the item is a fault.
- **Empty items:** an item with no content after its title and key fact is not an item. Make it a
  line in a list, or delete it.
- **Rich content:** text, tables, code blocks and notes use the full width of the item.
- **Length:** about 300 words in one item. If an item is longer, split it into child items, or
  give it its own tab.
- **Question:** ID `Q1`. Open: key fact "Default: …", mark `you ?`. Answered: key fact "Answer: …",
  mark `done ✓`, in the "Answered questions" item (see "Ledger").
- **Plan phase:** ID = phase number, key fact = decisions and issue, chip = PR number or "open".
  The open content gives the changes, then the tests to run.

### Ledger

The ledger is the one place for the lists that the reader tracks for the full page. It is the last
tab, with the name "Ledger".

| List | Content | Usual form |
|---|---|---|
| Questions | Open questions, then the answered questions | Child items in the question form, ID `Q1` |
| Decisions | Decisions for the full page: architecture decisions, rules | Child items, ID `D1`, parts "Decision" and "Reason" |
| Vocabulary | The terms of the page | Table: term, meaning |
| Sources | The documents, pages and files behind the page | Table: source, used for |

- The ledger is one foldable list. Each list is one parent item: the title is the list name, and
  the key fact is the count ("3 open, 2 answered", "8 terms").
- Each list has the form that its items need: a table when each item fits in one row, child items
  when items need more.
- Show only the lists that the page has, in the sequence of the table.
- Put each other list for the full page in the ledger too, for example risks. Do not make a tab
  for one list, and do not put such a list between other content.
- An item for one step or one section stays there: a decision for one step of a plan, the source
  of one chart.
- Other parts refer to a ledger item by name. They do not repeat it.
- Keep the Questions list open while a question waits for the reader. Keep the other lists closed.
- Put the answered questions in one child item "Answered questions", last in the Questions list.
  Keep it closed. Its key fact is the count.
- When a question gets an answer, first change the content of the page to agree with the answer:
  the text, the values, the plan. The answered question is the record of the answer.
- Make a decision item only when the answer is a rule or an architecture decision that the reader
  must find again. Example: the answer gives a value. Change the value on the page, and make no
  decision item.
- On a page without tabs, the ledger is the last section.

### Rule case

A rule, a check or a test, with the cases that prove it. Use it for analyzer rules, lint rules,
audits of a spike and test results.

| Part | Rule |
|---|---|
| Rule | One foldable item: ID, rule title, key fact with the count ("2 of 3 cases pass"), one mark for the result |
| Result | A note banner at the top of the open item: what the check found, in one sentence |
| Case | One child foldable for each case. Title "Case N · short name", key fact = why. Chip `allowed` (ok) or `not allowed` (bad), then a mark: does the check give the expected result |
| Code | Each case holds its code in a code block, never in a sentence or a box |
| Finding | Under the code, a `.lbl` "Finding": the message of the check and its line |

- Give each rule at least one allowed case and one not allowed case.
- Do not make boxes, grids or columns for cases. Each case is a child foldable.

### Inventory

A long list of items of one type, for example events, components or concepts.

| Part | Rule |
|---|---|
| Groups | One table with group rows (`tr.band`). Use parent foldables instead above about 40 rows |
| Share bar | `.sbar` and `.tally` above the bar: the share of each state, with its count |
| Filter bar | `.fbar`: a search box and one dropdown (`.dd`) for each category |
| Dropdown | Check boxes, several values. The button shows the values and turns blue |
| Count | "13 items", or "4 of 13" with a filter. A Clear button with a filter |
| Sort | `th[data-sort]`: click a header to sort. Rows sort inside their group |
| Row details | When rows need more than one line of facts, use the foldable list, not a table |

- Each item has `data-item` and one `data-<category>` attribute for each dropdown.
- The bar stays one row while it fits. If not, the search box goes to its own row.
- If the page needs only search or only one category, use the same bar with fewer controls.

### Plan

| Part | Rule |
|---|---|
| Tiles | `.tiles` on top: the status as a mark and a word, then counts ("Step 2 of 3", "3 of 6") |
| Roadmap | `.rm`: one foldable for each step, with a step number, a strip of marks for its items and one mark for the step |
| Current step | `class="cur"` on its foldable, open by default, with "Current step" under the name |
| Items | Open, a step shows one row for each item: mark, ID, title |
| Decision log | A table: date, kind (chip), text. Above about 20 entries: one foldable for each date |
| Timeline | A branch graph, as in the stream tracker: branches, merges as diamonds, releases as squares, a "You are here" line, dashed lines for work not started |

### Data-driven pages

- A page that a session updates often keeps its content as data: in the page database, or in a data file next to the page.
- One script draws the page from the data. The session changes the data, not the HTML.
- Use it for trackers, inventories, logs and plans. Use plain HTML for a page that does not change.

### Tree

- Write the tree as `ul.tree` in a `.tree-box`. Each `li` holds `<span>name</span>`, a `data-note`
  and an optional child `ul`.
- Use the same tree for each hierarchy, with or without state.
- Tree lines show only the names. A description goes into the note, not at the right of the name.
- **State:** only when the tree is about states. Set `data-state` (`ok`, `warn`, `bad`) on each `li`.
  A colored square shows before the name. Add a `.legend` above the tree.
- The script draws one line for each node, with `├─ └─` lines. Each branch folds and opens on its
  own. A click on a name shows its note under the tree.
- Lines never wrap. On a narrow screen the tree shrinks down to 50%, then scrolls.

### Call stack

- Use a code block (`.cb`) with the top bar "Call stack · <path>" and a plain `pre` (no `data-lang`).
- One line for each call: `├─ └─ │` lines, the call at the left, the file and line at the right,
  then "→ effect" when the call changes something.
- Mark a return value with "←" on its own line.

### Properties of one item

- Use a two-column table: "Field" and the item name.
- For several items with the same fields, use one normal table with a row for each item.

### Code block

- Add the top bar with the file name and the language when the code comes from a file.
- Set `data-lang` on the `pre`. The script adds the syntax colors.
- Show only the lines that make the point. No line numbers.
- On a narrow screen, the script shrinks the code down to 50%. Below that, the block scrolls.

### Diagrams

The diagram rules are not decided. Until then:

- Use Mermaid in a `.box`, with a `.cap` caption above: "Title · message".
- Add a `.legend` when the diagram has 2 or more node types or edge types.
- 3 to 10 nodes. Node labels: 4 words maximum.

## Phone

- Each component fits the screen width. Nothing makes the page scroll sideways.
- Content shrinks before it wraps. Text does not wrap in table cells or in closed foldable titles.
- If content is too much for the screen, put it in a foldable list.

## Checks

Two checks run on each publish of an artifact.

| Check | When | Result |
|---|---|---|
| Lint (`hooks/artifact_check.py`) | Before the publish | Blocks the publish with a list of failures |
| Reviewer (`writing:artifact-reviewer`) | After the publish, in the background | Findings from `review-guide.md` |

- If the lint blocks a publish, fix each failure at once, then publish again.
- The lint blocks only when it ran and found failures. If it cannot run, it warns.
- After 3 blocks of the same page, the lint warns. Then tell the user which rules still fail.
- The reviewer examines each changed component in full, and gives all its findings in one round.

### Review findings

1. For each finding, read the full component that holds it. Fix the cause in the component, not
   only the line that the finding names.
2. Fix all findings of one review, then do "Before you publish" one time, then publish one time.
3. If a finding is not correct, or needs a decision, ask the user about it.

| Findings of the review | Next step |
|---|---|
| One or more `fail` or `fix` | Fix all findings, then publish. A new review starts |
| Only `nit` | Fix them and publish with no new review, or keep them for the next change |
| None | No step |
- A page that is not a work page has `<meta name="writing" content="exempt">`. The checks skip it.

## Check list

- The page starts from `starter.html`, and its CSS and script have no changes. The lint checks this.
- Each changed component passed "Before you publish".
- The page type matches the tabs and the first tab. The first tab starts with the context block.
- Each list for the full page (questions, decisions, vocabulary, sources) is in the ledger.
- On a page with 6 tabs or more, each set of tabs of one type is a tab group.
- No bare ID in the lead, the context block or the recommendation card.
- Each list of items shows in one form only. Each decision has one home.
- Each section starts with a sentence that frames it. No note banners in a row.
- No font, color or size outside the house tokens.
- Each table, foldable, chip and banner follows its rules above.
- No status mark in the header.
- At 390px width, there is no side scroll, in light and in dark mode.
