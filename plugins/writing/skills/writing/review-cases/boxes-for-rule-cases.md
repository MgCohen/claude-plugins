# Boxes for rule cases

**Seen in:** Blazor view quality page, "Enforcement" tab, 2026-12-03.

**User comment:** The tab started with six bullets and no context. The tool map and the results of
each rule were big blocks. Each rule must be a foldable, its results must be foldables, and its
code must be in code blocks. The user asked for this twice.

## Bad

- A list of 6 bullets as the first item of a tab, with no heading or card.
- One card for each result, in a grid of columns ("yes" and "no" boxes side by side).
- Code inside a sentence or inside a plain box.

```html
<div class="sbs">
  <div class="yes"><b>Allowed</b> &lt;NoteCard Note="note" /&gt;</div>
  <div class="no"><b>Not allowed</b> &lt;div&gt;@note.Title&lt;/div&gt;</div>
</div>
```

## Good

One rule case for each rule (`artifacts.md`, "Rule case"). Each case is a child foldable with a
chip, a mark and a code block. See `starter.html`, `data-g="rulecase"`.

```html
<details><summary><span class="tt"><b>Case 2 · plain div</b><small>Markup outside a component</small></span>
  <span class="chips"><span class="chip bad">not allowed</span><i class="mk done">✓</i></span></summary>
  <div class="body"><div class="cb"><div class="bar-top"><span>Notes.razor</span><span>Razor</span></div>
    <div class="scroll"><pre data-lang="cs">&lt;div&gt;@note.Title&lt;/div&gt;</pre></div></div></div></details>
```

**Rule:** `artifacts.md`, "Rule case" and "Which component".
