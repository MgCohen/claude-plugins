# Context with bare codes

**Seen in:** K5 Issue Plan Check, Code Cleanup Plan and Typed Tags, 2026-12-05.

**User comment:** The first tab must say what the problem is, what the situation is, what the page
is for and what output to expect. A purpose such as "close C4 and reanalyze C3" forces the reader to
look up C4 and C3 before the page makes sense.

## Bad

- The first tab starts with a recommendation card, key/value tables or stat tiles.
- The lead and the card use IDs with no name: "Step 13 runs in four phases … outside the D1, D6 and D7 files".
- The output of the page is the last row of an "Inputs and output" table.

## Good

The context block first (`artifacts.md`, "Context block"), with names in full. See `starter.html`,
`data-g="context"`.

```html
<div class="card">
  <h2>Why this page</h2>
  <div><div class="lbl">Problem</div><p>The K5 review round made 33 issues for the engine. The T3 change moved the facts to <code>State/</code>, so many issues name code that is not in the engine.</p></div>
  <div><div class="lbl">Current situation</div><p>1 issue is solved, 18 stay valid, 9 changed, and 5 wait for other designs.</p></div>
  <div><div class="lbl">Purpose</div><p>Give the state of each issue, and a plan that a build session can use.</p></div>
  <div><div class="lbl">Expected output</div><ul><li>The state of each issue.</li><li>Your answers to 9 questions.</li></ul></div>
</div>
```

**Rule:** `artifacts.md`, "Context block" and "IDs and codes".
