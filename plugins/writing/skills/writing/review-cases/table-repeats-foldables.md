# Table repeats the foldables

**Seen in:** Repeated Code Audit and Rule Handler Structure, 2026-12-05.

**User comment:** A long list is correctly in foldables, but a table before it restates all the
items. The reader reads each item two times.

## Bad

A summary table with one row for each item, then a foldable list with the same IDs, titles and chips.

```html
<div class="tw"><table><thead><tr><th>ID</th><th>Finding</th><th>Places</th><th>Kind</th></tr></thead>
  <tbody><tr><td>F1</td><td>Own JSON reader and writer</td><td>6 files</td><td><span class="chip info">library</span></td></tr></tbody></table></div>
<div class="fl">
  <details><summary><span class="id">F1</span><span class="tt"><b>Own JSON reader and writer</b><small>System.Text.Json is already in the project</small></span><span class="chips"><span class="chip info">library</span></span></summary></details>
</div>
```

## Good

Only the foldable list. The extra fact of the table goes into the key fact.

```html
<div class="fl">
  <details><summary><span class="id">F1</span><span class="tt"><b>Own JSON reader and writer</b><small>6 files · System.Text.Json is already in the project</small></span><span class="chips"><span class="chip info">library</span></span></summary></details>
</div>
```

**Rule:** `artifacts.md`, "Foldable list": one list has one form.
