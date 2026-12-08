---
name: create-token-foundations
description: Defines one primitive (base) category of a design token system (for example color, typography, breakpoints, sizing, border, radius, shadow, z-index, motion, opacity, spacing), step by step, one category per chat, for any project. Discovers the project's conventions, evaluates the saved state, analyzes open decisions with evidence, plans, drafts the block in a fixed format, verifies it with a checker, and records it only after the user approves. Use when asked to create, define, review, or finish a foundations category, or to continue the foundations order. Do not use for semantic roles (use create-token-semantics), themes (use create-token-themes), token JSON syntax or format validation (use design-tokens-workflow), or Figma variable sync (use sync-figma-token).
compatibility: Python 3.9+ for scripts/verify_foundation.py. Needs read and write access to wherever the project keeps its token docs (repo context files or Project knowledge). Without write access, the block is drafted in the reply and the user saves it.
metadata:
  author: Edward Ovares
  version: "2.0"
---

# Create token foundations

Defines the primitive (base) layer of a design token system, one category per conversation. Base
tokens hold raw values and no meaning: `space.16`, `color.blue.600`. The output is a definition
block in a fixed format, recorded in the project's docs. It is not a token file. Token JSON is a
later step, handled by `design-tokens-workflow`.

This skill is not tied to one project. The project's own rules (where docs live, naming rules,
language, approval flow) are discovered in stage 1 and always win over the defaults here.

Read [references/category-order.md](references/category-order.md) for the default order and the
dependencies, and [references/profile.md](references/profile.md) for the optional project profile.

## Rules that always apply

- **One category per chat.** Context fills quickly. Finish one category, record it, and start the
  next in a new chat. Say which category comes next when you finish.
- **Never invent a value.** A value must come from the project's docs or token files, the research
  notebook, a script you ran, or the user. Otherwise it is an open decision, not a number.
- **Approve, then record.** Nothing is recorded until the user approves ("approve and save",
  "aprobar y guardar", "guardar" or similar). Drafts stay in the reply.
- **Full rewrite on save when the doc store replaces whole files.** Read the doc first, change only
  the category section, and write the full content back. Never write a partial doc.
- **Decisions one at a time.** Close each open decision with the user before drafting the final
  block. When the choice is a list, offer two to four labeled options and let the user pick or
  type another answer.
- **Plain language in Use and Short notes.** Keep them general. Put WCAG numbers, ratios, hex steps
  and decision IDs in Open decisions and Format.
- **Contrast is stated.** Any color pair named in a block states its ratio. Target WCAG 2.2 AA
  (4.5:1 text, 3:1 large text and UI components) unless the project sets another target.
- **Tool spikes are not solved in chat.** If a decision needs a test in a design tool or a build
  tool, record it as open with who runs it.
- **Large changes use spec-driven development.** If the work touches the token pipeline or format,
  more than one package, a public API, or about five or more files, follow the project's SDD
  process: write a spec, wait for approval, then implement.
- **Do not commit, push or publish.** The user does.
- **Language.** Reply in the language the user writes in. Blocks, token names and files follow the
  project's language rule (English unless the project says otherwise).

## Workflow

Six stages. Do them in order. Tell the user the stage only when it changes the outcome.

### 1. Evaluate

1. **Discover the project conventions.** Read, in this order, what exists: the project
   instructions (`AGENTS.md` or the equivalent project rules file, or the Project instructions), the index of the project's
   docs, the optional profile (`.agents/token-skills.profile.json`), and the token files. Find:
   where the foundations doc and the decision register live, how to record a change (repo context
   files with an index line, or Project knowledge docs), the naming rules, and the language rule.
   If you cannot find them, ask the user once; do not guess a location.
2. Read the foundations doc and find the category section and its open decisions. Read the
   category definitions doc if there is one, and the decision register for decisions that touch the
   category.
3. Decide the mode:
   - **Create:** no approved block exists yet for this category.
   - **Finish:** a block exists but has open decisions.
   - **Revise:** the user asks to change an approved block.

Report the mode and the open decision IDs in one short message.

### 2. Analyze

For the chosen category, check:

- Dependencies in [references/category-order.md](references/category-order.md). A category that
  depends on an unfinished one can still be defined; mark the dependent decision as open.
- Overlap with other groups: roles belong to the semantic layer, brand and mode values to themes,
  component values to components. Each value belongs to one group only.
- Naming rules in [references/naming-rules.md](references/naming-rules.md) and the project's own
  rules. Check the existing keys against them.
- Standards that apply: the DTCG format constraints for the category's types, and WCAG for color,
  size and motion.
- Research for each open decision: compare at least three reference systems and record the source
  and its date. Prefer official documentation.

Write the findings as a short list: what is settled, what is open, what conflicts. For each open
decision give two or more options with evidence and one recommendation. Stop and wait for the user.

### 3. Plan

Write the steps for this chat. Typical plan:

1. Close the open decisions, one at a time, with the user.
2. Draft the block with [references/category-template.md](references/category-template.md).
3. Run the checker (stage 6).
4. Show the draft and wait for approval.

Stop if the plan needs a decision that only the user can make and that changes values. Ask before
drafting.

### 4. Execute

1. Fill the template: Definition, What goes in (one table per subgroup, with Token | Value |
   Meaning | Use), Short notes, What stays out, Format, Open decisions.
2. Keep every value the user approved. Do not change values, steps or token names without a
   decision from the user.
3. Write Use and Short notes in plain language. Keep Meaning short and concrete.
4. Mark anything still undecided in Open decisions with its register ID. Never leave a placeholder
   value.

Draft the block in the reply. Do not record it yet.

### 5. Record

Only after approval:

1. Save the block as the category's section in the project's foundations doc, following the
   project's way of recording (stage 1). Replace only that section.
2. Update the status line of the category in that doc: accepted or approved, and what is still
   open.
3. Add each approved decision to the decision register with its ID, date and the user's own words
   when given. Add or update the index line if the project keeps an index.
4. Confirm the record in one line, list the files or docs changed, and name the next category.

### 6. Verify

Before recording, check the draft:

1. Save the block to a temporary file in the working directory and run:

   ```bash
   python3 <path-to-skill>/scripts/verify_foundation.py path/to/block.md --group <group>
   ```

   `<group>` is the token group the names must start with, for example `color`, `font`, `space`.
   The checker reads the project profile when it exists (`--profile` to point at another file) and
   reports `file:line: error: message`; it exits 1 on errors.
2. Run the checker's unit tests:

   ```bash
   python3 -m unittest discover -s <path-to-skill>/scripts -p 'test_*.py'
   ```

3. Compare every value in the block with the approved values in the foundations doc. The checker
   cannot do this. Confirm by hand.
4. Confirm that no approved decision was lost and that no other doc now disagrees.

Report the checker's exit status and output. Anything the checker does not cover is a manual check.

## What the checker covers

Always: required sections are present, the table header is exact, every row has the right number of
cells, token names are in backticks and start with the group, no duplicate token, no empty Value,
Meaning or Use, and no placeholder text.

With a project profile: forbidden name segments (for example t-shirt names or `primary` in the base
layer), a different table header, or different required sections.

It does not check: values against the approved doc, contrast ratios, tool import limits, or whether
a decision is closed. Those stay manual.

## Output

Report: the category, the mode (create, finish or revise), the decisions closed and still open, the
checker's result, whether the block was recorded (with the doc path), and the next category in the
order.
