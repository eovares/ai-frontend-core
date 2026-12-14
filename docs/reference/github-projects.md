# How to create and use a GitHub Project

This guide explains how to create a GitHub Project, link repositories to it, add work items, and keep it up to date. It is general: it applies to any user or organization account and any repository.

A GitHub Project is a planning board that lives outside any single repository. It can show issues and pull requests from several repositories in one view, in a board, table, or roadmap layout. A Project does not store code. Repositories keep their code, issues, and pull requests; the Project only organizes them.

Contents:

- Concepts
- Part 1. Create a Project in the web interface
- Part 2. Link repositories
- Part 3. Add and organize items
- Part 4. Create a Project from the command line
- Part 5. Troubleshooting
- Part 6. Add request issues from a workflow
- Checklist

## Concepts

- **Project (v2):** the current kind of GitHub Project. It has views (board, table, roadmap) and custom fields (status, priority, dates, and so on). Older "classic" projects are being retired; use v2.
- **Owner:** a user account or an organization. The Project belongs to the owner, not to one repository.
- **Linked repository:** a repository connected to the Project. Its issues and pull requests can be added to the Project.
- **Item:** an issue, a pull request, or a draft note that appears in the Project.
- **View:** a way of looking at the same items, for example a board by status or a table filtered by repository.

## Part 1. Create a Project in the web interface

1. Open GitHub and go to your profile, or to the organization, then select the **Projects** tab.
2. Select **New project**.
3. Choose a template: **Board** (cards by status), **Table** (spreadsheet-like), or **Roadmap** (timeline). You can add or change views later.
4. Enter a name and select **Create**.
5. The new Project starts with default fields such as **Status**. Add custom fields, such as **Priority** or **Target date**, from the field menu.

## Part 2. Link repositories

1. Open the Project and select the menu (**...**) or **Settings**.
2. Find **Manage repositories** (or **Linked repositories**) and select **Link a repository**.
3. Choose each repository you want to link. A repository can be linked to several Projects.
4. Linking gives the Project access to that repository's issues and pull requests. It does not change the repository's code.

If a repository does not appear, check that the Project's owner is the same account or organization that owns the repository, and that you have at least read access to it.

## Part 3. Add and organize items

- **From an existing issue or pull request:** in the Project, select **Add item**, then type `#` and the number, or paste the issue URL.
- **From a repository:** open the issue, then use the **Projects** section in the sidebar to add it to the Project.
- **Draft items:** select **Add item** and type a title without a number. Draft items live only in the Project. Convert one to an issue when it needs a repository home.
- **Fields:** set **Status**, **Priority**, and other fields per item. Views filter and group by these fields.
- **Automation:** use the built-in workflows (for example, move an item to Done when its issue closes). Check each workflow in the Project settings, because the defaults vary.

Suggested naming: keep the Project title short and general, and put the scope in the views, not the title. For example, one Project for a multi-repository effort, with a view per repository or per stage.

## Part 4. Create a Project from the command line

The GitHub CLI (`gh`) can do the same work from a terminal.

1. Give your token the Project permission once. This is required because the default token does not include it:

   ```bash
   gh auth refresh -s project
   ```

2. Create the Project and note the number it returns:

   ```bash
   gh project create --owner OWNER --title "PROJECT TITLE"
   ```

   Replace `OWNER` with the user or organization name, and `PROJECT TITLE` with the name you want.

3. Link each repository. Replace `NUMBER` with the Project number:

   ```bash
   gh project link NUMBER --owner OWNER --repo OWNER/REPO
   ```

4. Add an existing issue to the Project:

   ```bash
   gh project item-add NUMBER --owner OWNER --url https://github.com/OWNER/REPO/issues/ISSUE_NUMBER
   ```

5. List the Projects of an owner to confirm the numbers:

   ```bash
   gh project list --owner OWNER
   ```

Run `gh project --help` to see the other subcommands, such as field and item editing.

## Part 5. Troubleshooting

- **"Missing scope" or "permission denied" from `gh`:** run `gh auth refresh -s project` and try again.
- **A repository is missing from the link list:** confirm the repository's owner matches the Project's owner, and that your account has access to it.
- **An item does not appear in a view:** check the view's filter. A filter on a field value hides items that do not have that value.
- **Issues from a repository are not visible:** the repository may not be linked, or the view may filter by another repository.
- **`unknown owner type` from `gh project item-add` inside GitHub Actions:** the command cannot resolve the owner of a user Project in that environment, even when the same token works in a terminal. Call the GraphQL API directly instead (Part 6).

## Part 6. Add request issues from a workflow

Use this when the Project's built-in auto-add workflow is not available or does not filter the way you need. It adds issues that carry request labels to the Project, and sets their Status.

1. **Create a token.** Use a classic personal access token from the account that owns the Project, with the `project` and `repo` scopes. Fine-grained tokens are not used here because they do not reliably cover user-owned Projects. Keep the token out of the repository.
2. **Store it as a secret.** In each repository, go to **Settings → Secrets and variables → Actions → New repository secret** and name it `PROJECT_TOKEN`. From a terminal, `gh secret set PROJECT_TOKEN --repo OWNER/REPO` asks for the value without showing it.
3. **Get the IDs.** Find the Project's node ID and the Status field and option IDs with GraphQL. Replace `OWNER` and `NUMBER`:

   ```bash
   gh api graphql -f query='query {
     user(login: "OWNER") {
       projectV2(number: NUMBER) {
         id
         field(name: "Status") { ... on ProjectV2SingleSelectField { id options { id name } } }
       }
     }
   }'
   ```

   Use `organization(login: ...)` instead of `user(login: ...)` for an organization Project.
4. **Write the workflow.** Trigger on `issues` with `types: [opened, reopened, labeled]`. Check the labels in a step, then call the API with the issue's node ID, which the event payload already provides as `github.event.issue.node_id`:

   ```yaml
   env:
     GH_TOKEN: ${{ secrets.PROJECT_TOKEN }}
     ISSUE_NODE_ID: ${{ github.event.issue.node_id }}
   run: |
     item_id=$(gh api graphql -f query='
       mutation($project: ID!, $content: ID!) {
         addProjectV2ItemById(input: {projectId: $project, contentId: $content}) { item { id } }
       }' -f project="$PROJECT_ID" -f content="$ISSUE_NODE_ID" \
       --jq '.data.addProjectV2ItemById.item.id')
     if [ -z "$item_id" ] || [ "$item_id" = "null" ]; then exit 1; fi
   ```

   Call `updateProjectV2ItemFieldValue` with `singleSelectOptionId` to set Status. Set it only when the issue is opened or reopened, so a labeled issue keeps its current Status.
5. **Fail loudly.** Do not hide the result of the add behind a pipe. A failed mutation that looks like success means the issue is silently missing from the Project.
6. **Verify.** Add a request label to a test issue, check the run log, and confirm the item and its Status in the Project. Remove the test issue afterwards.

The add is idempotent: adding an item that is already in the Project returns the existing item.

## Checklist

- [ ] Project created under the correct owner (user or organization)
- [ ] Template chosen and views set up (board, table, or roadmap)
- [ ] Custom fields added (for example, Status and Priority)
- [ ] Each repository linked
- [ ] Items added from issues or drafts
- [ ] Built-in workflows reviewed
- [ ] `gh` has the `project` scope, if the command line is used
- [ ] If a workflow adds items: `PROJECT_TOKEN` set in each repository, IDs checked, and a test issue verified (Part 6)
