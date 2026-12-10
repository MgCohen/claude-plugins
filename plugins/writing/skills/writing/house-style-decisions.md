# House style decisions

The approved house style for artifacts, from four review rounds. The `artifacts.md` rules and the
starter page come from this file.

## Foundations

| ID | Decision | Value |
|---|---|---|
| F1 | Body font | IBM Plex Sans |
| F2 | Heading font | Space Grotesk |
| F3 | Code and label font | IBM Plex Mono |
| F4 | Accent | Blue `#2a5bd7`, tint `#e6edfc` |
| F5 | Status colors | ok `#1f7a4d`, warn `#9a5b00`, bad `#b4232c`, each with a tint |
| F6 | Page background | Light grey `#e9ecf1`. Cards and tables are white |
| F7 | Text sizes | Title 26, heading 19, body 15, table 14, label 11 |
| F8 | Dark mode | One dark token set for each page |

## Page frame

| ID | Decision | Value |
|---|---|---|
| P1 | Page header | Label line (project · topic), title, summary |
| P2 | Tab style | Blue underline on the open tab |
| P3 | Tab numbers | No numbers |
| P4 | Page status | No status mark |
| P5 | Note banner | Left edge in a status color, bold first words |
| P6 | Recommendation card | Green left edge, one line for each decision, rejected option last. Each line refers to the home of the decision, or to its question while the decision is open |
| P7 | Context block | First on the first tab: problem, current situation, purpose, expected output. The one place where prose is the default |
| P8 | Waits card | After the context block when the page waits for the reader. One line for each decision, with its default |
| P9 | Note banner use | Status, risk or warning only. One in a section maximum, never two in a row |
| P10 | Tab count | 2 minimum, no maximum. At 6 tabs or more, tabs of one type go into a tab group. No group for tabs that do not belong together |
| P11 | Tab group | One tab with a row of sub-tabs. Sub-tabs are pills that wrap; the open sub-tab has the accent color and the tint |

## Data

| ID | Decision | Value |
|---|---|---|
| D1 | Table header | Body font, bold, normal case |
| D2 | Table box | White box with outline |
| D3 | Chip style | Filled tint |
| D4 | Table on a phone | Shrink to fit, or one card for each row, chosen by table size. Cell text never wraps. Too much content: use foldables |
| D5 | Stat tiles | Keep |
| D6 | Bar rows | Keep |

## Foldable

One component for all lists: findings, decisions, questions and plan phases.

| ID | Decision | Value |
|---|---|---|
| FL1 | Box style | Separate boxes |
| FL2 | Title row | Title, and a key fact line under it only when necessary |
| FL3 | Long titles | One line, cut with "…" |
| FL4 | Open marker | Triangle at the left |
| FL5 | Item ID | Only when readers refer to items by ID |
| FL6 | State chip | Only when items have a state |
| FL7 | Open content | Full width, line above |
| FL8 | Text sizes | Title 15 bold, key fact 13 grey, ID 12 code font, chip 11 code font |
| FL9 | Open all and Close all | Not used |
| FL10 | Question form | ID Q1…, key fact "Default: …", chip "default" or "answered" |
| FL11 | Phase form | ID = phase number, key fact = decisions and issue, chip = PR or "open" |

Question lists (R2) and phase lists (R3) use the foldable.

## Foldable content

| ID | Decision | Value |
|---|---|---|
| A1 | Nested items | Child items as boxes on a grey area inside the parent |
| A2 | Nesting depth | 3 levels maximum |
| A3 | Groups in a long list | One parent item for each group, with the item count as key fact |
| A4 | Sections in an item | A label above each part. Items of one list use the same labels, in the same order. A label with no new content is left out |
| A5 | Rich content | Text, table, code and note at full width. About 300 words in one item |
| A6 | Chips on one row | Up to 3 chips at the right, for a state or a reference (K4, P7) |

## Page structure

| ID | Decision | Value |
|---|---|---|
| S1 | One form for each list | A table or a foldable list, never both for the same items |
| S2 | One home for each decision | The Decisions list of the ledger (full page) or the plan step (one step). A question item is not a home. Other parts refer to the home by name |
| S3 | IDs | Name first, ID second, at the first use on each tab. No bare ID in the lead, the context block or the cards |
| S4 | Section framing | One sentence at the start of each section. Blocks of one topic in a card with an `h2` |
| S5 | Change of page type | Make the first tab and the tab order of the new type |
| S6 | Table cell length | 8 words maximum. The lint fails a longer cell |
| S7 | Ledger | The last tab. One foldable list with one parent item for each list for the full page: questions, decisions, vocabulary, sources. Each list has its own form |
| S8 | Answered questions | One closed child item, last in the Questions list. An answer changes the page content first, and the answered question is its record. A decision item only for a rule or an architecture decision |

## Inventory

| ID | Decision | Value |
|---|---|---|
| B1 | Groups in a big table | One table with group rows |
| B2 | Count summary | Share bar with counts |
| B5 | Sort | Click a header to sort |
| B6 | Row details | Foldable list when rows need details |
| U1, U4 | Filter bar layout | One row while it fits, else the search box gets its own row |
| U2 | Dropdown | One for each category, with check boxes for several values |
| U3 | Active filters | Count and Clear. A dropdown with a selection turns blue. No filter chips |

Filter and search use one bar (U1 to U4). This replaces the filter buttons and the search box of B3 and B4.

## Structures

| ID | Decision | Value |
|---|---|---|
| C1 | Folder tree | Text tree with lines, names only. Each branch folds. A click on a name shows its note, which holds the description |
| C2 | State in a tree | A colored square before the name, with a legend. Only when the tree is about states |
| C3 | Call stack | Text block in the code style: call, file and line, effect, return values |
| C4 | Properties of one item | Two-column table |
| C5 | Wide trees on a phone | Shrink down to 50%, then scroll. Lines never wrap |

## Plans, progress and time

| ID | Decision | Value |
|---|---|---|
| D1 | Plan overview | Tracker roadmap: numbered foldable steps with a strip of marks |
| D2 | Progress | Marks, status tiles on top, the current step marked |
| D3 | Decision log | Table: date, kind, text. One foldable for each date above about 20 entries |
| D4 | Timeline | Branch graph, as in the stream tracker |
| D5 | Marks | Tracker marks for each state on all pages. Chips stay for references and categories |
| D6 | Tracker style | The stream tracker moves to the house style |
| D7 | Data-driven pages | Content as data, one shared script draws the page |

## Code block

| ID | Decision | Value |
|---|---|---|
| CB1 | Background | Dark `#11141b`, in light and dark mode |
| CB2 | Syntax colors | Keyword `#7fa2ff`, type `#5fcf95`, text `#f0b257`, number `#ff7b84`, comment `#9aa3b5` italic |
| CB3 | Code on a phone | Shrink to fit, down to 50% of the normal size. Below that, scroll sideways |
| CB4 | Top bar | File name and language, when the code comes from a file |
| CB5 | Line numbers | Not used |
| CB6 | Code in a sentence | Code font on a light grey tint, no syntax colors |

## Other components

| ID | Component | Value |
|---|---|---|
| R5 | Legend | Keep |

## Open questions

- Shared scripts for the data-driven patterns (D7): the branch graph timeline, the roadmap, the inventory.
- The stream tracker in the house style (D6).


- Diagrams (R4, R6, R7): which types, when to use each, Mermaid or drawn, and the style. This needs
  its own review.
