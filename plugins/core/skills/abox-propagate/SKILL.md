---
name: abox-propagate
description: Decide if a change in one ABox-labs repository (core, apphost, umpire, vsa, vsa-consumer-dotnet) must reach the others, in what order, and when the work ends. Use before you open a PR because another ABox repository changed, before you increase the version of an ABox package, after a merge or a publish in an ABox repository, and before you rename or break something that other repositories use.
---

# Propagate a change between the ABox repositories

A repository takes a change only when it needs it. A new version of a package is not a reason for a PR.

```
core → apphost → umpire → vsa → vsa-consumer-dotnet
```

A repository can use each repository on its left. A reference never goes to the left.

## Who follows

| Change | Who follows | The work ends when |
|---|---|---|
| Documents, tests, CI, internal code | Nobody | It merges |
| New public API | Only the repository that needs it now | The PR of that repository merges |
| Breaking change, rename | Each direct user, in one planned batch | `04-console` of `vsa-consumer-dotnet` passes |
| Security fault, serious fault | Each affected repository, immediately | `04-console` passes |
| Shared guideline (`core/docs/guidelines.md`) | Each repository, in its next normal PR | It merges in `core` |

## Before the first merge

1. Find the change in the table.
2. Write the list of the repositories that must follow, and show it to the user.
3. If the list is empty, the first merge ends the work.

## Follow a change

1. Go from left to right in the graph.
2. Wait until nuget.org lists the new version, before the next repository uses it.
3. In the PR, change only the versions and the code that they break.

If one app uses two packages with different versions of `core`, NuGet selects the higher one. That is correct, and needs no PR.

## Stop

- Do not open a PR only to use the newest version.
- Do not open a PR for something that you find on the way. Give it to the user as a list.
- Do not write a package version in the text of a document. Write `<version>`.
- When the list of step 2 is done, say that the work is complete.
