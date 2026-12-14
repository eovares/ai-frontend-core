# Basic branch protection

How to protect the default branch (`main`) of any GitHub repository, so that code reaches it only through a pull request that passed its checks.

## 1. Before you start

- A CI workflow that runs on `pull_request`. It must have run at least once, so GitHub can list its checks.
- Admin access to the repository.
- A plan that includes protection: it is free on public repositories; private repositories need a paid plan.

## 2. Settings

Use one of the two mechanisms, not both:

- **Ruleset** (recommended): Settings → Rules → Rulesets → New branch ruleset. Set Enforcement to Active, target the default branch and leave the bypass list empty.
- **Classic rule**: Settings → Branches → Add branch protection rule. Branch name pattern: `main`.

The names below are the classic ones. In a ruleset, "Allow force pushes: Off" is **Block force pushes**, "Allow deletions: Off" is **Restrict deletions**, and an empty bypass list replaces "Do not allow bypassing".

| Setting                               | Value        |
| :------------------------------------ | :----------- |
| Require a pull request before merging | On           |
| Required approvals                    | See below    |
| Require status checks to pass         | Your CI jobs |
| Require branches to be up to date     | On           |
| Require conversation resolution       | On           |
| Do not allow bypassing these settings | On           |
| Allow force pushes                    | Off          |
| Allow deletions                       | Off          |

**Required approvals:** one maintainer, `0`; two or more, `1`. You cannot approve your own pull request, so with a single maintainer `1` blocks every merge.

**Status checks:** search for the job name shown in a pull request, not the workflow file name. A job without `name:` is listed by its id.

### Repository pull request settings

Settings → General → Pull Requests:

| Setting                                       | Value | Why                                                 |
| :-------------------------------------------- | :---- | :-------------------------------------------------- |
| Allow squash merging                          | On    | One commit per pull request on `main`               |
| Allow merge commits                           | Off   | Leaves squash as the only way to merge              |
| Allow rebase merging                          | Off   | Leaves squash as the only way to merge              |
| Always suggest updating pull request branches | On    | Shows **Update branch** when `main` has moved ahead |
| Automatically delete head branches            | On    | Deletes the remote branch after the merge           |
| Allow auto-merge                              | Off   | A person decides each merge                         |

**Update branch** only suggests: pressing it adds `main` to the branch and runs CI again, so pull before you keep working locally. GitHub does not delete your local branch; delete it yourself or with the `merge-pull-request` skill.

## 3. Private packages in CI

Skip this if the repository installs only public packages.

A workflow that installs a private GitHub Packages dependency from another repository fails with `403 permission_denied: read_package` until the package grants it access:

1. Open the package's page → Package settings → **Manage Actions access**.
2. **Add Repository**, choose the repository that consumes the package, role **Read**.
3. Give the job `packages: read` and pass `GITHUB_TOKEN` to the install step.
4. In the blocked pull request, choose **Re-run failed jobs**.

## 4. Optional: require code coverage

GitHub has no coverage setting here. Make the test command fail below a minimum (80% is a reasonable start) and run it in a CI job. Once that job is a required check, a pull request below the minimum cannot be merged.

| Test runner      | How to set the minimum                                         |
| :--------------- | :------------------------------------------------------------- |
| Vitest           | `coverage.thresholds` in the config                            |
| Jest             | `coverageThreshold` in the config                              |
| Node test runner | `--experimental-test-coverage` with `--test-coverage-lines=80` |

## 5. Daily workflow

```bash
git switch -c feat/<topic>
git push -u origin feat/<topic>
gh pr create --fill
```

Wait for the checks, merge, and the branch is deleted.

## 6. Verify the protection

1. Open a pull request: the checks appear as **Required**.
2. Make a check fail: the merge button is blocked.
3. Push a commit straight to `main`: GitHub rejects it.

## 7. Troubleshooting

- **Blocked with "review required" and one maintainer:** set Required approvals to `0`. If it still asks for a review, turn off the extra approval for unattributed changes in the same pull request rule.
- **A failing check does not block the merge:** the status checks rule is off, or the job was not added to it.
- If you rename a CI job, update the required checks, or merges wait forever for the old name.
- If CI itself breaks, fix it in a pull request instead of turning protection off.

## Source

[About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) (GitHub documentation).
