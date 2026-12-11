# Cross-repository dispatch with a GitHub App

How one repository tells another that something was published, and how the second repository opens a pull request in response. Generic guide: placeholders stand for your own names.

| Placeholder | Meaning |
| :--- | :--- |
| `<owner>` | The account or organization that owns both repositories |
| `<source-repo>` | The repository that publishes (sends the event) |
| `<target-repo>` | The repository that receives the event and opens the pull request |
| `<APP_ID>` | The numeric App ID shown on the App's settings page |

Use it when a release in one repository should start work in another (for example, a new package version that the other repository must adopt). The receiving side always opens a pull request; the owner reviews and merges it.

## 1. Why a GitHub App

| Option | Use it when | Drawback |
| :--- | :--- | :--- |
| `GITHUB_TOKEN` | Work stays inside one repository | It cannot start workflows in another repository, and a pull request it opens does not start CI |
| Fine-grained personal access token | A quick pilot with one person | It expires (a year at most), belongs to a person, and must be rotated by hand |
| **GitHub App** (recommended) | Automation that must outlive any one person | Setup takes longer: create the App, install it, store its key |

A GitHub App mints a token that lasts about one hour, is scoped to the repositories where it is installed, and is not tied to a person. Its permissions are the only ones the workflows get.

## 2. Create the App

Open the App settings for the account that owns the repositories: `https://github.com/settings/apps/new` (for an organization, `https://github.com/organizations/<owner>/settings/apps/new`).

- **Name:** something that says what it does, for example `<owner>-release-bridge`.
- **Homepage URL:** any URL you control.
- **Webhook:** turn **Active** off. The workflows do not need webhooks.
- **Repository permissions**, only these:
  - **Contents:** Read and write (to send `repository_dispatch` and to push a branch).
  - **Pull requests:** Read and write (to open the pull request).
  - **Metadata:** Read-only (added by default).
- **Where can this App be installed:** *Only on this account*.

Create the App. Note the **App ID** on its settings page.

## 3. Install the App on the repositories that need it

On the App's page, choose **Install App**, then select **only** `<source-repo>` and `<target-repo>`. Do not install it on every repository.

## 4. Generate and store the private key

On the App's page, under **Private keys**, choose **Generate a private key**. A `.pem` file is downloaded. Store it as a secret in each repository that uses the App (see below), then delete the file from disk. Do not commit it, paste it into a chat, or keep it in a shared folder.

To store the values in each repository (**Settings → Secrets and variables → Actions**):

- **Variable** `APP_ID` (the App ID; not secret): on the **Variables** tab.
- **Secret** `APP_PRIVATE_KEY` (the whole `.pem` content, including the `-----BEGIN` and `-----END` lines): on the **Secrets** tab.

With the GitHub CLI (replace the placeholders):

```bash
gh variable set APP_ID -R <owner>/<source-repo> -b <APP_ID>
gh secret set APP_PRIVATE_KEY -R <owner>/<source-repo> < path/to/app-private-key.pem
gh variable set APP_ID -R <owner>/<target-repo> -b <APP_ID>
gh secret set APP_PRIVATE_KEY -R <owner>/<target-repo> < path/to/app-private-key.pem
```

Check the names (the command does not show values):

```bash
gh variable list -R <owner>/<source-repo>
gh secret list -R <owner>/<source-repo>
```

## 5. Sending side: notify after a release

Add this to the workflow that publishes (after the publish step). It is skipped when the variable is not set, so the release keeps working before the App exists.

```yaml
      - name: Create a token for the target repository
        id: app-token
        if: ${{ vars.APP_ID != '' }}
        uses: actions/create-github-app-token@v3
        with:
          app-id: ${{ vars.APP_ID }}
          private-key: ${{ secrets.APP_PRIVATE_KEY }}
          owner: <owner>
          repositories: <target-repo>
          permission-contents: write

      - name: Send repository_dispatch
        if: ${{ steps.app-token.outputs.token != '' }}
        env:
          GH_TOKEN: ${{ steps.app-token.outputs.token }}
          VERSION: ${{ github.ref_name }}
        run: |
          jq -n --arg v "${VERSION#v}" '{event_type: "<event-name>", client_payload: {version: $v}}' \
            | gh api repos/<owner>/<target-repo>/dispatches --input -
```

Name the event (`<event-name>`, for example `package-published`) and agree it with the target repository. Keep the payload small: a version, never secrets.

## 6. Receiving side: open a pull request

```yaml
on:
  repository_dispatch:
    types: [<event-name>]
  workflow_dispatch:
    inputs:
      version:
        description: 'Version to adopt, without the v prefix'
        required: true

permissions:
  contents: read

jobs:
  update:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - name: Resolve and validate the version
        id: version
        env:
          FROM_EVENT: ${{ github.event.client_payload.version }}
          FROM_INPUT: ${{ inputs.version }}
        run: |
          version="${FROM_EVENT:-$FROM_INPUT}"
          if [[ ! "$version" =~ ^[0-9]+\.[0-9]+\.[0-9]+(-[0-9A-Za-z.-]+)?$ ]]; then
            echo "Refusing an invalid version: '$version'" >&2
            exit 1
          fi
          echo "version=$version" >> "$GITHUB_OUTPUT"

      - name: Create a token for this repository
        id: app-token
        uses: actions/create-github-app-token@v3
        with:
          app-id: ${{ vars.APP_ID }}
          private-key: ${{ secrets.APP_PRIVATE_KEY }}
          owner: <owner>
          repositories: <target-repo>
          permission-contents: write
          permission-pull-requests: write

      - uses: actions/checkout@v7
        with:
          token: ${{ steps.app-token.outputs.token }}

      - uses: actions/setup-node@v7
        with:
          node-version: 22

      - name: Change the dependency on a new branch and open a pull request
        env:
          GH_TOKEN: ${{ steps.app-token.outputs.token }}
          VERSION: ${{ steps.version.outputs.version }}
        run: |
          git config user.name "github-actions[bot]"
          git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
          git checkout -b "chore/update-<dependency>-$VERSION"
          npm install --save-dev "<package>@$VERSION"
          if git diff --quiet -- package.json package-lock.json; then
            echo "Already on $VERSION; nothing to do."
            exit 0
          fi
          git add package.json package-lock.json
          git commit -m "chore(deps): update <package> to $VERSION"
          git push -u origin "chore/update-<dependency>-$VERSION"
          gh pr create --base main --head "chore/update-<dependency>-$VERSION" \
            --title "chore(deps): update <package> to $VERSION" \
            --body "Automated: version $VERSION was published. Owner reviews and merges."
```

Notes:
- The pull request is opened with the App token, so its CI runs. A pull request opened with `GITHUB_TOKEN` does not start workflows.
- Replace `npm install` with the package manager of the target repository. If the package comes from a private registry, give the job `packages: read` and set the registry credentials the same way the repository already does.
- Keep the version check. It stops a crafted payload from injecting shell input.

## 7. Verify

1. Run the receiving workflow by hand with a version that is already published: **Actions → (workflow) → Run workflow**. It should open a pull request, or report that nothing changed.
2. Publish a test version (for example a pre-release tag) and check that the event arrives, the receiving run starts, and the pull request's CI passes.

## 8. Troubleshooting

| Symptom | Likely cause |
| :--- | :--- |
| `create-github-app-token` fails with "not installed" | The App is not installed on that repository. Install it under the App's **Install App** page. |
| The token output is empty and nothing happens | `APP_ID` variable or `APP_PRIVATE_KEY` secret is missing or in the wrong repository. Check with `gh variable list` and `gh secret list`. |
| "Resource not accessible by integration" on dispatch | The App lacks **Contents: Read and write** on the target repository, or the App is not installed there. |
| Pull request opens but CI does not run | The pull request was opened with `GITHUB_TOKEN` instead of the App token. |
| Version check refuses the value | The payload carried something other than `MAJOR.MINOR.PATCH` with an optional pre-release suffix. |

## 9. Keeping it safe

- Least privilege: only the two permissions above, only the repositories that need them.
- Rotate the key: generate a new private key, update the secret, then delete the old key on the App's page.
- Revoke at once: uninstall the App from a repository, or delete the App, if a key may have leaked.
- Do not echo the token or the key in logs. The `GH_TOKEN` values above are only passed as environment variables.
- Review the first pull request the App opens, as you would any dependency update.

## Related

- The phased plan that uses this pattern: `docs/cross-repo-sdd-plan.md` (phase 5).
- Least-privilege notes for `actions/create-github-app-token`: the action's README.
