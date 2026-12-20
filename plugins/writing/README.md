# Writing (ASD-STE100)

This plugin makes Claude write in ASD-STE100 Simplified Technical English (STE). It also gives
content rules for each kind of text: documents describe the current state, and commits and PRs
record the changes.

## Parts

Each rule is in one file that Claude reads.

| Part | File | When it loads | Contains |
|---|---|---|---|
| Output style | `output-styles/technical-english.md` | Always (forced) | Core language rules |
| Router skill | `skills/writing/SKILL.md` | Before files, commits, PRs | Kind of text, place of each fact |
| Language | `skills/writing/language.md` | For all kinds | Examples, edit rules |
| Documents | `skills/writing/documents.md` | Documents, artifacts | Current state, visuals, limits, layout |
| Artifacts | `skills/writing/artifacts.md` | HTML artifacts | House style, page types, components |
| Starter page | `skills/writing/starter.html` | HTML artifacts | House CSS, components, script |
| House style decisions | `skills/writing/house-style-decisions.md` | When necessary | Approved values |
| Review guide | `skills/writing/review-guide.md` | Reviewer agent | Review steps and checks |
| Review cases | `skills/writing/review-cases/` | Reviewer agent | Bad and good examples from user corrections |
| Render script | `skills/writing/render.py` | Reviewer agent | Screenshots, side-scroll check |
| Outline script | `skills/writing/outline.py` | Reviewer agent | Text outline, words and prose share of each tab and sub-tab |
| Reviewer agent | `agents/artifact-reviewer.md` | After each publish | Review of an artifact |
| Commits and PRs | `skills/writing/commits-prs.md` | Commits, PRs | Change record |
| Code comments | `skills/writing/code-comments.md` | Comments, docstrings | Comment rules |
| Pseudocode skill | `skills/pseudocode/SKILL.md` | Before pseudocode | Core rules, recipe table |
| Pseudocode recipes | `skills/pseudocode/recipes/` | One for each kind of model | Template, keywords, guidance |
| Word list | `skills/writing/words.md` | When necessary | Word substitutions |
| Hooks | `hooks/hooks.json` | See the hook table | Pointers, the lint, the stop guard |
| Artifact checks | `hooks/artifact_check.py` | Each publish of an artifact | Lint, review pointer, stop guard |

```mermaid
flowchart LR
    A[SKILL.md] --> B{Kind of text}
    B -->|Document| C[language.md + documents.md]
    B -->|HTML artifact| F[documents.md + artifacts.md]
    B -->|Commit or PR| D[language.md + commits-prs.md]
    B -->|Code comment| E[language.md + code-comments.md]
    B -->|Pseudocode| G[pseudocode skill + one recipe]
    B -->|Chat reply| F[Output style only]
```

| Hook | Text |
|---|---|
| UserPromptSubmit | One-line reminder |
| SessionStart (`compact`) | Read `artifacts.md` and `starter.html` again, and the pre-publish checks. The first publish after it is denied one time |
| SubagentStart | The output style rules, from `hooks/subagent-start.sh` (subagents do not get the output style) |
| PreToolUse (artifact publish) | The lint. It blocks a page that breaks the house style, with a fix order |
| PostToolUse (artifact publish or `edit_version`) | Start the reviewer agent in the background for each changed component in full. No new review for a publish that only fixes nits |
| PostToolUse (`Write` of `.md`, `.html`, `.txt`) | One-line check |
| Stop | Blocks the end of a turn while a blocked page has no passed publish |

### Artifact checks

| Case | Result |
|---|---|
| The lint ran and found failures | Block, with the failures and the fix order |
| The lint cannot run (no Python, no file, an error) | Warning, the publish goes through |
| `edit_version` | Warning, because the tool sends only the changed text |
| The same page blocked 3 times | Warning, and the session tells the user which rules still fail |
| The first publish after a compaction | Block one time, with an order to read `artifacts.md` and `starter.html` again |
| `<meta name="writing" content="exempt">` on the page | No check |

The lint rules: the CSS and the script of `starter.html` without changes, only classes of the
starter CSS, no color, font or size in `style=`, `pre` only in a code block, no bare list, no table
cell of more than 8 words, 2 tabs minimum, 2 sub-tabs minimum in a tab group, tab names of 2 words maximum. The state is one JSON file for each session in the plugin data folder (`CLAUDE_PLUGIN_DATA`),
or else in the temp folder.

The hooks use `cat` on prepared JSON files, `sh` with `awk` for the subagent rules, and Python 3.8
or later for the artifact checks. They work
on macOS, Linux and Windows (Git Bash).

## Change the rules

| To change | Edit |
|---|---|
| Core language rules | `output-styles/technical-english.md` (subagents get the change automatically) |
| Which file loads for a kind of text | `skills/writing/SKILL.md` |
| Rules for one kind of text | The file of that kind in `skills/writing/` |
| Pseudocode rules | `skills/pseudocode/SKILL.md` |
| A pseudocode recipe | A file in `skills/pseudocode/recipes/` and a row in the recipe table |
| Words | `skills/writing/words.md` |
| Other hook text | `hooks/context/*.json` |
| Lint rules | `lint()` in `hooks/artifact_check.py` |
| Review checks | `skills/writing/review-guide.md` |
| A user correction of a page style | A new file in `skills/writing/review-cases/` |

To add a kind of text, add a file in `skills/writing/` and a row in the table of `SKILL.md`.

## Install

The plugin is in the `MgCohen/claude-plugins` marketplace. Enable `writing` in that marketplace
on claude.ai. claude.ai syncs it to each Claude Code session of this account.

For a local test, load the folder directly:

```bash
claude --plugin-dir ./plugins/writing
```

## House limits

| Item | Plugin | ASD-STE100 |
|---|---|---|
| Procedure sentence | 15 words | 20 words |
| Descriptive sentence | 20 words | 25 words |
| Paragraph | 4 sentences | 6 sentences |

The rules are a summary of ASD-STE100, not the standard. Get the full dictionary from
asd-ste100.org.
