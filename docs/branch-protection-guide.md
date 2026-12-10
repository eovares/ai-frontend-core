# Basic branch protection

How to protect the default branch (`main`) of any GitHub repository, so that code reaches it only through a pull request that passed its checks.

## 1. Before you start

- A CI workflow that runs on `pull_request`. It must have run at least once, so GitHub can list its checks.
- Admin access to the repository.
- A plan that includes protection: it is free on public repositories; private repositories need a paid plan.

## 2. Settings

Settings → Branches → Add branch protection rule. Branch name pattern: `main`.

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

Also in Settings → General → Pull Requests: turn on **Automatically delete head branches**.

## 3. Optional: require code coverage

GitHub has no coverage setting here. Make the test command fail below a minimum (80% is a reasonable start) and run it in a CI job. Once that job is a required check, a pull request below the minimum cannot be merged.

| Test runner      | How to set the minimum                                         |
| :--------------- | :------------------------------------------------------------- |
| Vitest           | `coverage.thresholds` in the config                            |
| Jest             | `coverageThreshold` in the config                              |
| Node test runner | `--experimental-test-coverage` with `--test-coverage-lines=80` |

## 4. Daily workflow

```bash
git switch -c feat/<topic>
git push -u origin feat/<topic>
gh pr create --fill
```

Wait for the checks, merge, and the branch is deleted.

## 5. Verify the protection

1. Open a pull request: the checks appear as **Required**.
2. Make a check fail: the merge button is blocked.
3. Push a commit straight to `main`: GitHub rejects it.

## 6. Keep it working

- If you rename a CI job, update the required checks, or merges wait forever for the old name.
- If CI itself breaks, fix it in a pull request instead of turning protection off.

## Source

[About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) (GitHub documentation).
