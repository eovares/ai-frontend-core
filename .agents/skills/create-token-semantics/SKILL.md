---
name: create-token-semantics
description: Defines one semantic design token category (color roles, emphasis and states, typography, space, size, radius, border width, elevation, layer, motion, opacity) of the design token semantic layer, step by step, one category per chat. Evaluates the saved state and the base layer, analyzes options with evidence, plans the decisions, drafts the approved block, verifies it with the checker, and saves it to the project doc only after the user approves. Use when asked to create, define, review, or finish a semantic category, or to continue the semantic order. Do not use for foundations or base values (use create-token-foundations), to edit or validate token JSON files (use design-tokens-workflow), or to sync Figma variables (use sync-figma-token or cc-figma-tokens).
compatibility: Python 3.9+ for scripts/verify_semantic_block.py. Saving requires the Projects tool (project_read and project_write) in the Claude.ai Project "Design System". Without it, the block is drafted in the reply and saved by the user.
metadata:
  author: Edward Ovares
  version: "1.0"
---

# Create token semantics

Defines the semantic layer of `eovares/design-tokens`, one category per conversation. Semantic
tokens are aliases of base tokens that express intent, such as `text.default` or
`space.inset.default`. Components consume only semantic tokens.

The output is a definition block in the approved format, saved to the project doc. It is not a
token file. Token JSON is a later step, handled by `design-tokens-workflow`.

Read [references/category-order.md](references/category-order.md) first. It holds the order, the
status of each category, and the dependencies.

## Rules that always apply

- **One category per chat.** Context fills quickly. Finish one category, save it, and start the
  next in a new chat. When you finish, say which category comes next.
- **Analyze before deciding; decide before drafting.** Present options with evidence and a
  recommendation. Wait for the user's answer before writing any value.
- **Approve, then save.** Nothing is saved until the user says "aprobar y guardar" or "guardar".
  Drafts stay in the reply.
- **Full rewrite on save.** `project_write` replaces the whole file. Read the doc first, change
  only the category section, and write the full content back.
- **Base layer is read-only here.** If a category needs a base token that does not exist, stop and
  report it as a base change. Do not change base values, and do not change approved hex values,
  steps, or names without a decision from the user.
- **Decisions one at a time.** Close each open decision with the user before drafting the block.
  When the choice is a list, offer two to four labeled options and let the user pick or type
  another answer.
- **Language.** Category blocks are in English. Prose outside the blocks stays in Spanish.
- **Plain language in Use and Short notes.** Keep them general. Leave WCAG numbers, ratios, step
  values, and decision IDs out of those two columns. Put technical detail in Format and Open
  decisions.
- **Register the decisions.** Every approved decision is written to `claude/decisions.md` with its
  ID and date. Open items live only there.
- **Do not commit or push.** This skill works in the project docs and does not touch repository
  history.

## Workflow

Six stages, in order. Tell the user a stage only when it changes the outcome.

### 1. Evaluate

1. Read the semantic working doc with `project_read` on `claude/design-tokens-semantic.md`. Find
   the category section and its open decisions.
2. Read `claude/decisions.md`, sections 1.4 and 3, for the decisions that touch the category.
3. Read the base doc for the groups the category aliases: `claude/design-tokens-foundations.md`.
4. Check the category's dependencies in `references/category-order.md`. A category whose
   dependency is open can still be defined, but the dependent decision is marked open.
5. Decide the mode:
   - **Create:** no approved block exists for this category.
   - **Finish:** a block exists and has open decisions.
   - **Revise:** the user asks to change an approved block.

Report the mode and the open decision IDs in one short message.

### 2. Analyze

For the category, check:

- **Overlap.** Every value belongs to one group. Roles go to semantic, brand values to themes,
  component values to components.
- **Naming.** Check the names against [references/naming-rules.md](references/naming-rules.md).
- **DTCG 2025.10 constraints.** Check the constraints listed for the category in
  `references/category-order.md`. The format reference is in the `design-tokens` skill, under
  `references/2025.10/format/`.
- **Research.** Compare at least three reference systems for each open decision. Record the source
  and its date. Prefer official documentation.

For each open decision, write two or more options with: what it is, the evidence, the cost, and
the effect on other categories. Give one recommendation per decision, with the reason.

Output: a numbered list of decisions, each with options and a recommendation. Stop here and wait
for the user.

Reading the user's answer:
- "aprobar y aplicar" or "approve": write the recommendation as written.
- "para futuro" or "defer": record it as Deferred with the trigger the user names.
- "en el repo": record it as Pending repo.

### 3. Plan

Write the steps for this chat, for example:

1. Close the open decisions with the user, one at a time.
2. Draft the block in [references/category-template.md](references/category-template.md).
3. Run the checker (stage 6).
4. Show the draft and wait for "aprobar y guardar".

Stop if the plan needs a decision that only the user can make and that changes a value. Ask
before drafting.

### 4. Execute

1. Fill the template: categories and subcategories, Definition, What goes in (one table per area,
   with Token | Value | Meaning | Use), Short notes, What stays out, Format, Open decisions.
2. Every value is an alias to a base token. Write the base token's full name. No hex, no loose
   numbers.
3. Write Use and Short notes in plain language. Keep Meaning short and concrete.
4. Mark anything still undecided in Open decisions with its register ID. Do not leave a
   placeholder value.

Draft the block in the reply. Do not save yet.

### 5. Create (save)

Only after "aprobar y guardar" or "guardar":

1. Read `claude/design-tokens-semantic.md`. Replace only the category's section. Write the full
   content back with `project_write`.
2. Update the category status line in `claude/design-tokens-semantic.md` and in
   `references/category-order.md` when the skill is updated.
3. Add each approved decision to `claude/decisions.md` with its ID and date, and the user's own
   words when given. Read the file first and write the full content back.
4. For any other doc that quoted an old value, add a line to the stale-copy section of
   `claude/decisions.md`.
5. Confirm the save in one line and name the next category in the order.

### 6. Verify

Before saving, check the draft:

1. Save the block to a local file in the working directory and run:

   ```bash
   python3 .agents/skills/create-token-semantics/scripts/verify_semantic_block.py path/to/block.md --group <group>
   ```

   `<group>` is the token group: `color`, `emphasis`, `typography`, `space`, `size`, `radius`,
   `border`, `elevation`, `layer`, `motion`, or `opacity`. The checker prints
   `file:line: level: message` and exits 1 on errors.
2. Run the checker's unit tests:

   ```bash
   python3 -m unittest discover -s .agents/skills/create-token-semantics/scripts -p 'test_*.py'
   ```

3. Compare every value in the block with the approved values in the semantic doc and the register.
   The checker cannot do this. Confirm by hand.
4. Confirm that no approved decision was lost, and that no other doc now disagrees.

Report the checker's exit status and output in the reply. Contrast ratios, the full alias
resolution, and Figma import limits are not covered here; they wait for the repository and the
CI, and are recorded as open items.

## What the checker covers

It checks: required sections are present, the token table header is exact, every row has four
cells, token names are in backticks and start with the group, names use kebab-case segments, no
forbidden segment appears (`primary`, `brand-primary`, `display`, `h1` to `h6`), no duplicate
token, no empty Value, Meaning or Use, no placeholder text, no hex literal in a Value, and warnings
for raw pixel values and T-shirt segments outside size-type groups.

It does not check: values against the approved doc, contrast ratios, alias resolution against the
base layer, or whether a decision is closed. Those stay manual, or move to the repository CI.

## Output

Report: the category, the mode (create, finish, or revise), the decisions closed and still open,
the checker's result, whether the block was saved (with the doc path), and the next category in
the order.
