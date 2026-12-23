---
name: nuget-publish
description: Publish and update the public .NET packages of the ABox-labs organization on nuget.org with GitHub Actions and Trusted Publishing. Use when the user asks to publish, release or update a NuGet package, to add a package to a repo, to prepare a repo (new or existing) to publish to nuget.org, or when a publish run fails.
---

# Publish to nuget.org

Each repo publishes with its own workflow. nuget.org trusts that workflow through a Trusted Publishing policy, so there is no stored key.

```
merge to main → .github/workflows/publish.yml → key for 1 hour → push → scan → public package
```

Do not publish .NET packages to GitHub Packages. New packages there are private, no API changes that, and an install needs a token.

## Rules

- A version on nuget.org is permanent: you can hide it, but not delete it. Publish only if the user asked for it.
- Do not make or store an API key.
- Publish a dependency first, and wait until nuget.org has it.
- To decide which repositories use the new version, load the `abox-propagate` skill.
- Ask the user before you create a repo.

## Publish a new version

| Version | Action |
|---|---|
| Next preview, `<Version>-preview.<n>` | Merge a change that can change a package (`paths` in `publish.yml`) to `main` |
| A specific version | Push the tag `v<version>` |

`<Version>` is in `src/Directory.Build.props`. All packages of a repo have the same version.

## Add a package to a repo

1. Give the project an ID that starts with `ABox.` and that the policy of the repo permits:

   | Repo | Pattern |
   |---|---|
   | `core` | `ABox.*` |
   | `apphost` | `ABox.AppHost*` |
   | `umpire` | `ABox.Umpire*` |
   | `vsa` | `ABox.Vsa*` |

2. Add a `<Description>` to the project file.
3. Make sure that `tests/Packages/check.sh` packs the project.

## Prepare a repo

The reference is [ABox-labs/core](https://github.com/ABox-labs/core). Copy its files, then change the solution, the names and the URL.

1. If the repo does not exist, create it: `gh repo create ABox-labs/<repo> --public`.
2. Copy `.github/workflows/publish.yml` and `ci.yml`.
3. Copy the package data in `src/Directory.Build.props`, and the check in `tests/Packages/`.
4. Set the nuget.org profile: `gh variable set NUGET_USER -R ABox-labs/<repo> --body MgCohen`.
5. Add the policy (see the next section).
6. Merge to `main`, then check the result.

## Add the policy

nuget.org has no command for this. Use the Chrome of the user, where they are signed in: https://www.nuget.org/account/trustedpublishing. If the page asks for a sign-in, the user must do it.

Complete the fields in this order. The scopes stay disabled until the package owner is set.

| Field | Value |
|---|---|
| Policy Name | `<repo>` |
| Package Owner | `ABox-labs` |
| CI/CD Provider | GitHub Actions |
| Repository Owner | `ABox-labs` |
| Repository | `<repo>` |
| Workflow File | `publish.yml` |
| Environment | Empty |
| Scopes | Push new packages and package versions |
| Glob Patterns | `ABox.<Name>*`, for example `ABox.Vsa*`. Do not write `ABox.<Name>.*`, because it does not match the package `ABox.<Name>` |

Make sure that "Push" is selected before you click "Create". The policy then shows as "Active" in the list.

To change the pattern of a policy, click "Edit". The pattern field is empty, and the text that you save replaces the old pattern.

## Check the result

1. Read the run: `gh run list -R ABox-labs/<repo> --workflow publish.yml --limit 1`.
2. Wait for the scan. A push that succeeds is not available until the scan is complete, which can take many minutes for a new package.
3. Look for the version: `curl -s https://api.nuget.org/v3-flatcontainer/<id in lowercase>/index.json`. Before the scan is complete, a new package gives 404.
4. For a tool package, also wait for `https://api.nuget.org/v3/registration5-gz-semver2/<id in lowercase>/index.json`. `dotnet tool restore` reads that index, which can be ready later.

## Hide a version

Hide a version only if the user asked for it. A hidden version does not show in search, but existing references still work.

1. Open `https://www.nuget.org/packages/<id>/<version>/Manage` in the Chrome of the user.
2. Open "Listing", clear "List in search results." and click "Save". Do this for each version.

## Failures

After you correct the cause, run the same run again: `gh run rerun <run id> -R ABox-labs/<repo> --failed`. It uses the same version.

| Error | Cause | Action |
|---|---|---|
| `does not have a confirmed email address` | The nuget.org organization has no confirmed email | The user clicks the link in the confirmation email |
| `Token exchange failed` | No policy matches the run | Compare the policy with the repo and the file name. `NUGET_USER` is the person who made the policy, not the organization |
| `At least one scope must be selected` | "Push" is not selected in the form | Select "Push" |
| Restore does not find an `ABox.*` version | The scan of the dependency is not complete | Wait, then run it again |
