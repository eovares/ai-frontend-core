---
name: create-token-themes
description: Defines, researches, analyzes, tests and documents the theme layer of a design token system (modes such as light and dark, brand slots for any number of brands, runtime selection by attribute and media query, contrast and color-vision checks, browser tests, theme docs, design-tool theme page spec), one area per chat, for any project. Use when asked to create, define, review, change or test a theme, a mode, a brand, a brand family hue, theme rules, or theme selection. Do not use for primitive scales (use create-token-foundations), semantic roles (use create-token-semantics), token JSON syntax or format validation (use design-tokens-workflow), or Figma variable sync (use sync-figma-token or cc-figma-tokens).
compatibility: Python 3.9+ for scripts/verify_theme_files.py. Node 20+ and the repo's node_modules (culori) for scripts/cvd_sweep.mjs and the repo test commands. Needs file access to the project's token repo; without it, drafts go in the reply and the user saves them.
metadata:
  author: Edward Ovares
  version: "2.0"
---

# Create token themes

Works on the theme layer of a design token system: mode files (for example light and dark) and
brand files (any number of brands). A theme never holds values. It points a semantic role, or a
brand slot, at a step of the base scale. Components read semantic roles only.

This skill is not tied to one project. The project's own rules (folders, names, slot contract,
rule IDs, language, approval flow) are discovered in stage 1 and always win over the defaults here.

Read [references/theme-areas.md](references/theme-areas.md) for the areas and their dependencies,
[references/theme-contract.md](references/theme-contract.md) for the default contract and the
rules the checker enforces, and [references/profile.md](references/profile.md) for the optional
project profile.

## Rules that always apply

- **One area per chat.** Finish one area of `theme-areas.md`, record it, and name the next one.
- **Read the repo before proposing anything.** Use the names and format that exist in the theme
  folders, the resolver file and the project's theme docs.
- **Never invent a value.** A color step, a contrast ratio or a browser result must come from the
  repo, the research notebook, a script you ran, or the user. Otherwise write TBD and add it to
  Open questions.
- **Analyze, decide, then draft.** Present options with evidence and one recommendation per
  decision. Wait for the user's answer before writing a value or a file.
- **Three tiers.** Foundations hold values, semantics hold roles, themes only re-point. A theme
  never creates a name and never changes geometry or typography.
- **Contrast is stated.** Every color pair names its ratio. Target WCAG 2.2 AA: 4.5:1 for text,
  3:1 for large text and UI components, unless the user sets another target.
- **Large changes use spec-driven development (SDD).** Follow the project's SDD process; if it has none, use a spec when a change touches the token pipeline, the build
  output, more than one package, a public API, or about five or more files. Changing a base color
  family (for example a hue) is large. Write the spec as a context file with `status: draft`, with
  goal, scope and non-goals, requirements, token and naming decisions, accessibility criteria,
  acceptance criteria and a plan of small verifiable tasks. Stop and wait for approval. Write no
  code before approval. Mark each task done as you finish it.
- **Small changes show the diff first.** Edit repo files only when the user asked for that change
  in the same message, or after an approved plan names the file.
- **Do not commit, push or publish.** The user does.
- **Plain language with the user.** Reply in the language the user writes in. Files, specs, token
  names and code follow the project's language rule (English unless it says otherwise).
- **Do not copy other files into context files.** Reference them by path.

## Workflow

Six stages, in order. Tell the user a stage only when it changes the outcome.

### 1. Evaluate

1. **Discover the project conventions.** Read, in this order, what exists: the project
   instructions (`AGENTS.md` or the equivalent project rules file, or the Project instructions), the index of the project's
   docs, the optional profile (`.agents/token-skills.profile.json`), the resolver file and the
   theme token files. Find: where the theme docs and the decision register live, how to record a
   change (repo context files with an index line, or Project knowledge docs), the rule IDs the
   project uses, and the language rule. If you cannot find them, ask the user once; do not guess.
2. Read the theme docs the area needs (rules and decisions, runtime selection, brand palettes and
   sweeps) and the repo files the area touches (see `theme-areas.md`).
3. Decide the mode: **Create** (nothing exists), **Finish** (open decisions) or **Revise**
   (change an approved result).

Report the area, the mode and the open decision IDs in one short message.

### 2. Analyze

- **Rules check.** Compare the request with the project's theme rules (the defaults are in
  `theme-contract.md`). Name the rule each option touches.
- **Research.** For each open decision, compare at least three reference systems and record the
  source and its date. Prefer official documentation (DTCG Resolver, WCAG, MDN, browser notes). Use
  the research notebook when it is reachable; if notebook and repo disagree, record both and ask
  the user which wins.
- **Evidence.** Measure with the scripts in this skill and the repo checks, not by eye. Keep the
  numbers.
- **Options.** Per decision: what it is, the evidence, the cost, the effect on other areas. One
  recommendation with the reason.

Output: a numbered list of decisions with options and a recommendation. Stop and wait.

Reading the user's answer: "approve" or "accept" means write the recommendation as written;
"for the future" or "defer" means record it as Deferred with the trigger the user names; "in
another chat" means record the hand-off (design-tool work, components work) and do not build it
here.

### 3. Define and plan

1. Close the open decisions with the user, one at a time, with two to four labeled options.
2. If the change is large, write the spec (see rules above) and stop for approval.
3. Otherwise write the steps for this chat: files touched and the check for each.

### 4. Execute

Only after approval:

1. Edit the files named in the plan. Mode and brand files hold references only, for example
   `{color.lime.600}`. No hex, no loose numbers.
2. Keep the per-token version extension that the file already uses.
3. For a new brand, copy an existing brand file and change the family and steps. Do not change
   the slot names.
4. Run the project's token build after each task and fix before moving on.

### 5. Record

Follow the project's way of recording (stage 1). By default:

1. Update the matching context file, or create one with the project's header and sections
   (see [references/context-file-template.md](references/context-file-template.md)). Update an
   existing file instead of creating a duplicate.
2. Add or update one index line under the matching group, if the project keeps an index.
3. Add each decision to the decision register with its ID and date, and the user's own words when
   given. Add a line for any doc that still quotes an old value, or fix it.
4. Update user-facing theme docs when behavior or usage changed.
5. Report the files created or changed and the index line.

### 6. Verify

Run from the project's token repo, using the project's own commands (names below are the common
ones; take the real ones from `package.json` or the project docs):

```bash
python3 <path-to-skill>/scripts/verify_theme_files.py --tokens-dir tokens --resolver tokens.resolver.json
python3 -m unittest discover -s <path-to-skill>/scripts -p 'test_*.py'
npm run build
npm run test:tokens            # contrast pairs
npm run test:browser           # per engine, when a change can affect runtime output
node <path-to-skill>/scripts/cvd_sweep.mjs --root .
```

The checker reads the project profile when it exists (`--profile` to point at another file). Skip
the browser engines you cannot launch and say so. Report what passed, what failed, and what was
not run. Compare the results with the acceptance criteria of the spec, if any, and set its status
to `done` only when every criterion is met.

## What the checker covers

`verify_theme_files.py` checks structure, not contrast: every brand has the same slot set (the
profile's slot list when it has one, otherwise the first brand file's); every
slot is an alias of one family of the base scale; one family per brand; with a profile that sets step directions, hover and pressed move the expected way across the
fill chain (a warning, step proxy for the hover rule); brands define only
`brand.*` keys and modes define none (R2); mode keys exist in the semantic layer (T1); modes do not
override geometry or typography (T3); no literal color values (R5); every file under `themes/` is
referenced by the resolver and every resolver reference exists; every alias target exists.

It does not check: contrast ratios, color-vision distances, browser behavior, or whether a decision
is closed. Contrast is checked by the project's contrast test; color vision by `cvd_sweep.mjs` (a review
aid); behavior by the project's browser tests.

## Output

Report: the area, the mode, decisions closed and still open, files created or changed, the checks
run with their result, anything not run, and the next area in the order.
