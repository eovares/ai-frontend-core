---
name: create-token-semantics
description: Defines one semantic category of a design token system (color roles, emphasis and states, typography, space, size, radius, border width, elevation, layer, motion, opacity), step by step, one category per chat, for any project. Discovers the project's conventions, evaluates the saved state and the base layer, analyzes options with evidence, plans the decisions, drafts the block in a fixed format, verifies it with a checker, and records it only after the user approves. Use when asked to create, define, review, or finish a semantic category, or to continue the semantic order. Do not use for primitive base values (use create-token-foundations), themes (use create-token-themes), token JSON syntax or format validation (use design-tokens-workflow), or Figma variable sync (use sync-figma-token or cc-figma-tokens).
compatibility: Python 3.9+ for scripts/verify_semantic_block.py. Needs read and write access to wherever the project keeps its token docs (repo context files or Project knowledge). Without write access, the block is drafted in the reply and the user saves it.
metadata:
  author: Edward Ovares
  version: "2.0"
---

# Create token semantics

Defines the semantic layer of a design token system, one category per conversation. Semantic
tokens are aliases of base tokens that express intent, such as `text.default` or
`space.inset.default`. Components consume only semantic tokens.

The output is a definition block in a fixed format, recorded in the project's docs. It is not a
token file. Token JSON is a later step, handled by `design-tokens-workflow`.

This skill is not tied to one project. The project's own rules (where docs live, naming grammar,
language, approval flow, SDD) are discovered in stage 1 and always win over the defaults here.

Read [references/category-order.md](references/category-order.md) for the default order and the
format constraints, [references/naming-rules.md](references/naming-rules.md) for default naming,
and [references/profile.md](references/profile.md) for the optional project profile.

## Rules that always apply

- **One category per chat.** Context fills quickly. Finish one category, record it, and start the
  next in a new chat. When you finish, say which category comes next.
- **Analyze before deciding; decide before drafting.** Present options with evidence and a
  recommendation. Wait for the user's answer before writing any value.
- **Never invent a value.** A value must come from the base layer, the project's docs, the research
  notebook, a script you ran, or the user. Otherwise it is an open decision.
- **Approve, then record.** Nothing is recorded until the user approves. Drafts stay in the reply.
- **Full rewrite on save when the doc store replaces whole files.** Read the doc first, change only
  the category section, and write the full content back.
- **The base layer is read-only here.** If a category needs a base token that does not exist, stop
  and report it as a base change. Do not change base values or names without a decision from the
  user.
- **Decisions one at a time.** Close each open decision with the user before drafting the block.
  When the choice is a list, offer two to four labeled options and let the user pick or type
  another answer.
- **Plain language in Use and Short notes.** Keep them general. Put WCAG numbers, ratios, step
  values and decision IDs in Format and Open decisions.
- **Contrast is stated.** Any color pair named in a block states its ratio. Target WCAG 2.2 AA
  (4.5:1 text, 3:1 large text and UI components) unless the project sets another target.
- **Register the decisions.** Every approved decision goes to the project's decision register with
  its ID and date. Open items live only there.
- **Large changes use spec-driven development.** If the work touches the token pipeline or format,
  more than one package, a public API, or about five or more files, follow the project's SDD
  process: write a spec, wait for approval, then implement.
- **Do not commit, push or publish.** The user does.
- **Language.** Reply in the language the user writes in. Blocks, token names and files follow the
  project's language rule (English unless the project says otherwise).

## Workflow

Six stages, in order. Tell the user a stage only when it changes the outcome.

### 1. Evaluate

1. **Discover the project conventions.** Read, in this order, what exists: the project
   instructions (`AGENTS.md` or the equivalent project rules file, or the Project instructions), the index of the project's
   docs, the optional profile (`.agents/token-skills.profile.json`), and the token files. Find:
   where the semantic doc and the decision register live, how to record a change (repo context
   files with an index line, or Project knowledge docs), the naming grammar, and the language rule.
   If you cannot find them, ask the user once; do not guess a location.
2. Read the semantic doc and find the category section and its open decisions. Read the decision
   register for decisions that touch the category, and the base doc for the groups it aliases.
3. Check the category's dependencies in `references/category-order.md`. A category whose
   dependency is open can still be defined; mark the dependent decision as open.
4. Decide the mode:
   - **Create:** no approved block exists for this category.
   - **Finish:** a block exists and has open decisions.
   - **Revise:** the user asks to change an approved block.

Report the mode and the open decision IDs in one short message.

### 2. Analyze

For the category, check:

- **Overlap.** Every value belongs to one group. Roles go to semantic, brand and mode values to
  themes, component values to components.
- **Naming.** Check the names against the project's grammar, or against
  [references/naming-rules.md](references/naming-rules.md) when it has none.
- **Format constraints.** Check the constraints listed for the category in
  `references/category-order.md` against the DTCG version the project uses (see the
  `design-tokens` skill, under `references/`).
- **Research.** Compare at least three reference systems for each open decision. Record the source
  and its date. Prefer official documentation. Use the research notebook when it is reachable; if
  notebook and repo disagree, record both and ask the user which wins.

For each open decision, write two or more options with: what it is, the evidence, the cost, and
the effect on other categories. Give one recommendation per decision, with the reason.

Output: a numbered list of decisions, each with options and a recommendation. Stop here and wait
for the user.

Reading the user's answer: "approve" or "accept" means write the recommendation as written;
"for the future" or "defer" means record it as Deferred with the trigger the user names; "in the
repo" means record it as Pending repo.

### 3. Plan

Write the steps for this chat, for example:

1. Close the open decisions with the user, one at a time.
2. Draft the block with [references/category-template.md](references/category-template.md).
3. Run the checker (stage 6).
4. Show the draft and wait for approval.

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

Draft the block in the reply. Do not record it yet.

### 5. Record

Only after approval:

1. Save the block as the category's section in the project's semantic doc, following the project's
   way of recording (stage 1). Replace only that section.
2. Update the status of the category in that doc.
3. Add each approved decision to the decision register with its ID and date, and the user's own
   words when given. For any other doc that quoted an old value, fix it or add a line to the
   register's stale-copy list. Add or update the index line if the project keeps an index.
4. Confirm the record in one line, list the files or docs changed, and name the next category.

### 6. Verify

Before recording, check the draft:

1. Save the block to a temporary file in the working directory and run:

   ```bash
   python3 <path-to-skill>/scripts/verify_semantic_block.py path/to/block.md --group <group>
   ```

   `<group>` is the block being checked (for example `color`, `space`, `motion`). The checker reads
   the project profile when it exists (`--profile` to point at another file) and prints
   `file:line: level: message`; it exits 1 on errors.
2. Run the checker's unit tests:

   ```bash
   python3 -m unittest discover -s <path-to-skill>/scripts -p 'test_*.py'
   ```

3. Compare every value in the block with the approved values in the semantic doc and the register.
   The checker cannot do this. Confirm by hand.
4. Confirm that no approved decision was lost and that no other doc now disagrees.

Report the checker's exit status and output. Contrast ratios, the full alias resolution and design
tool import limits are not covered here; they wait for the repository and its CI, and are recorded
as open items.

## What the checker covers

Always: required sections are present, the token table header is exact, every row has four cells,
token names are in backticks and use kebab-case segments, no duplicate token, no empty Value,
Meaning or Use, no placeholder text, no hex literal in a Value, and a warning for raw pixel values.

With a project profile: forbidden name segments, the roots each block may use, a different header or
sections, and a warning for t-shirt segments outside the groups that use them.

It does not check: values against the approved doc, contrast ratios, alias resolution against the
base layer, or whether a decision is closed. Those stay manual, or move to the repository CI.

## Output

Report: the category, the mode (create, finish or revise), the decisions closed and still open, the
checker's result, whether the block was recorded (with the doc path), and the next category in the
order.
