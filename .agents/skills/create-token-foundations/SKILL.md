---
name: create-token-foundations
description: Defines one primitive foundations category (Color, Typography, Breakpoints, Sizing, Border, Radius, Shadow, Z-index, Motion, Opacity, Spacing) of the design token base, step by step, one category per chat. Evaluates the saved state, analyzes open decisions, plans the order, drafts the approved block, verifies it with the checker, and saves it to the project doc only after the user approves. Use when asked to create, define, review, or finish a foundations category, or to continue the foundations order. Do not use to edit or validate token JSON files (use design-tokens-workflow) or to sync Figma variables (use sync-figma-token).
compatibility: Python 3.9+ for scripts/verify_foundation.py. Saving requires the Projects tool (project_read and project_write) in the Claude.ai Project "Design System".
metadata:
  author: Edward Ovares
  version: "1.0"
---

# Create token foundations

Defines the primitive (base) token layer of `eovares/design-tokens`, one category per conversation. The output is a definition block in the approved format, saved to the project. It is not a token file. Token JSON, if ever needed, is a later step handled by `design-tokens-workflow`.

Read [references/category-order.md](references/category-order.md) first to know the order, the current status of each category, and its open decisions.

## Rules that always apply

- **One category per chat.** Context fills quickly. Finish one category, save it, and start the next in a new chat. Say which category comes next when you finish.
- **Approve, then save.** Nothing is saved until the user says "aprobar y guardar" or "guardar". Drafts are shown in the reply only.
- **Full rewrite on save.** `project_write` replaces the whole file. Read the doc first, change only the category section, and write the full content back. Never write a partial doc.
- **Decisions one at a time.** Close each open decision with the user before drafting the final block. When the choice is a list, offer two to four labeled options and let the user pick or type another answer.
- **Language.** Category blocks are in English, as approved. Prose outside the blocks stays in Spanish, as the rest of the doc.
- **Plain language in Use and Short notes.** The user asked for general, non-technical wording. Avoid WCAG numbers, hex steps, ratios, and A10 codes in those two columns. Keep technical detail in Open decisions and Format.
- **Figma spikes are not solved in chat.** A10-h and A10-n need a test in Figma. Record them as open; do not decide them in the conversation.

## Workflow

Six stages. Do them in order. Tell the user the stage only when it changes the outcome.

### 1. Evaluate

1. Read the foundations doc with `project_read` on `claude/design-tokens-foundations.md`. Find the category section and its "Open decisions" list.
2. Read `claude/design-tokens-category-definitions.md` for the approved one-line definitions.
3. Read `claude/decisions.md` if the category touches a decision already made there.
4. Decide the mode:
   - **Create:** no approved block exists yet for this category.
   - **Finish:** a block exists but has open decisions.
   - **Revise:** the user asks to change an approved block.

Report the mode and the open decision IDs in one short message.

### 2. Analyze

For the chosen category, check:

- Dependencies in [references/category-order.md](references/category-order.md). A category that depends on an unfinished one can still be defined, but mark the dependent decision as open.
- Overlap with other groups. Use the "What stays out" rule: roles go to `semantic/`, brand values to `themes/`, component values to `components/`, and each value belongs to one group only.
- Naming rules in [references/naming-rules.md](references/naming-rules.md). Check the existing keys against them.

Write the findings as a short list: what is settled, what is open, what conflicts.

### 3. Plan

Write the steps for this chat. Typical plan:

1. Close the open decisions, one at a time, with the user.
2. Draft the block in the template in [references/category-template.md](references/category-template.md).
3. Run the checker (stage 5).
4. Show the draft and wait for "aprobar y guardar".

Stop if the plan needs a decision that only the user can make and that changes the values. Ask before drafting.

### 4. Execute

1. Fill the template: Definition, What goes in (one table per subgroup, with Token | Value | Meaning | Use), Short notes, What stays out, Format, Open decisions.
2. Keep every value the user approved. Do not change hex values, sizes, steps, or token names without a decision from the user.
3. Write Use and Short notes in plain language. Keep Meaning short and concrete.
4. Mark anything still undecided in Open decisions with its A10 ID. Do not leave a placeholder value.

Draft the block in the reply. Do not save yet.

### 5. Create (save)

Only after "aprobar y guardar" or "guardar":

1. Save the block as the category's section in `claude/design-tokens-foundations.md`, or as the new section in `claude/design-tokens-category-definitions.md` if the user chose a separate doc. Use `project_read`, replace only that section, and write the full content back with `project_write`.
2. Update the "Revisión por categoría" line in the foundations doc: move the category to accepted or approved, and list what is still open.
3. Confirm the save in one line and name the next category from the order.

### 6. Verify

Before saving, check the draft:

1. Save the block to a local file (a temporary file in the working directory) and run:

   ```bash
   python3 .agents/skills/create-token-foundations/scripts/verify_foundation.py path/to/block.md --group <group>
   ```

   `<group>` is the token group, for example `color`, `font`, `space`, `size`, `border`, `radius`, `shadow`, `opacity`, `motion`, `breakpoint`, or `z-index`. The checker reports `file:line: level: message` and exits 1 on errors.
2. Run the checker's unit tests:

   ```bash
   python3 -m unittest discover -s .agents/skills/create-token-foundations/scripts -p 'test_*.py'
   ```

3. Compare every value in the block with the approved values in the foundations doc. The checker cannot do this. Confirm by hand.
4. Confirm that no approved decision was lost.

Report the checker's exit status and output in the reply. Anything the checker does not cover is a manual check.

## What the checker does and does not cover

It checks: required sections are present, the table header is exact, every row has four cells, token names start with the group, no t-shirt or forbidden base names (`primary`, `brand`), no duplicate tokens, and no empty Use cell.

It does not check: values against the approved doc, contrast ratios, Figma import limits, or whether a decision is closed. Those stay manual.

## Output

Report: the category, the mode (create, finish, or revise), the decisions closed and still open, the checker's result, whether the block was saved (with the doc path), and the next category in the order.
