---
name: atomic-and-subatomic-design
description: "Knowledge base from Atomic Design by Brad Frost (2016) plus extensions: design tokens as subatomic particles (Frost's extending-atomic-design post and Subatomic course) and Ions as a property layer (Chris Cid). Use when structuring UI component systems, pattern libraries, or design systems; deciding whether a UI element is an atom, molecule, organism, template, or page; modeling component variations with Ions; or positioning design tokens as a subatomic layer. Do not use for W3C DTCG token file syntax, types, aliases, or resolvers (use design-tokens), for editing or validating token files (use design-tokens-workflow), or for syncing Figma variables or building Figma component sets (use cc-figma-tokens or cc-figma-component)."
---

# Atomic Design and Subatomic Extensions

**Sources**:
- Brad Frost, *Atomic Design* (2016) — primarily Chapter 2 (*Atomic Design Methodology*), with structural cross-references to Chapters 1 and 3–5.
- Brad Frost, ["Extending Atomic Design"](https://bradfrost.com/blog/post/extending-atomic-design/) (July 2019).
- Chris Cid, ["Introducing 'Ions', an extension to the Atomic Design"](https://www.cjcid.com/essays/ions-introduction/) (June 2019).
- Brad Frost & Ian Frost, [*Subatomic: The Complete Guide to Design Tokens*](https://designtokenscourse.com/) (curriculum overview).

Synthesized, not quoted. Read the files in `references/` for full detail.

## How to Use This Skill

- **Structuring a UI or classifying elements** (`atoms`, `molecules`, `organisms`, `templates`, `pages`): apply the Core Frameworks below, then read [ch02-atomic-design-methodology.md](references/ch02-atomic-design-methodology.md).
- **Positioning design tokens or modeling component variations with Ions**: read [ext-subatomic-tokens-and-ions.md](references/ext-subatomic-tokens-and-ions.md).
- **Resolving vocabulary or naming questions**: read [glossary.md](references/glossary.md).
- **Quick classification tests, smells, and shipping checks**: read [cheatsheet.md](references/cheatsheet.md).

---

## Core Frameworks & Mental Models

### The Five Stages (Frost, Ch. 2)
Atomic design is a **mental model, not a linear process**. The stages operate concurrently, with **bidirectional traversal** between parts and whole (`tokens ↔ atoms ↔ molecules ↔ organisms ↔ templates ↔ pages`):

- **Atoms**: irreducible UI elements (labels, inputs, buttons, headings, icons, images) that stop being functional if split further. Each atom carries intrinsic properties (size, font, color) that shape how it is applied.
- **Molecules**: relatively simple groups of atoms functioning as one unit with a single purpose (e.g. label + input + button = search form). Apply the single-responsibility principle: one molecule, one job, making testing, reuse, and consistency easier.
- **Organisms**: relatively complex, distinct interface sections built from molecules, atoms, or other organisms (e.g. a site header combining logo + primary nav + search form; or a product grid repeating one product-card molecule).
- **Templates**: page-level layouts that place organisms and molecules into a structure and define the **content skeleton** (slots, image dimensions, character limits)—never final copy.
- **Pages**: specific instances of templates filled with real or representative content and **page variations** (empty carts, first-time dashboards, admin-only controls, 40-char vs. 340-char headlines). Pages test the system: when real content breaks a pattern, loop back and fix it at the atom, molecule, organism, or template level.

### Rules of Thumb
- **Classify by function, not by size.** A level reflects its role in the hierarchy: a molecule is a single-responsibility unit; an organism is a distinct interface section.
- **Design the part in the context of the whole.** Follow Frank Chimero's painter rhythm: zoom in to craft a component, step back to verify it inside real templates with real content.
- **Structure and content influence each other.** Templates define content constraints; pages expose real-world breakage so lower levels can adapt.
- **Names are a tool.** Keep `atoms / molecules / organisms` if they clarify hierarchy, or rename them for stakeholders (e.g. GE's `Principles / Basics / Components / Templates / Features / Applications`).
- **Atomic design applies to all UIs** (native mobile apps like Instagram, desktop software, ATMs) and prescribes no CSS or JavaScript architecture.
- **Structural practices from Ch. 3–5**: nest patterns instead of copying (**DRY / Russian nesting dolls**, Ch. 3); audit existing UIs with an **interface inventory** (Ch. 4); use **context- and content-agnostic naming** (`card`, not `product card`, Ch. 5); and track **pattern lineage** (dependencies and usages, Ch. 3 & Ch. 5).

### Design Tokens: The Subatomic Layer (Frost, Extensions)
- **2016 → 2019 shift**: in 2016 (Ch. 3), Pattern Lab initially placed colors, fonts, and animations under `Atoms > Global`. Frost's 2019 *Extending Atomic Design* post formally moves them beneath atoms as **subatomic particles**: named, platform-agnostic design decisions (color, type, spacing, radius, shadow, motion, breakpoints) that come to life only when applied to an atom.
- Keep token names and values synchronized across design tools and code (naming parity).
- The *Subatomic* course frames tokens as *"how do we share a system without making everything look the same?"* (multi-brand, white-label, dark mode, sub-brands) using a **three-tier architecture** (Tier 1 raw/global/primitives → Tier 2 semantic theme/meaning → Tier 3 component-specific overrides). Higher tiers reference lower tiers, never the reverse.
- **Keep adjacent concerns adjacent**: Frost warns against forcing every concern (tokens, motion, flows, personas, localization, testing) into one overloaded component taxonomy.

### Ions: A Property Layer (Cid, Extension)
- Ions are a **third dimension**—a shared repository of properties (modes, viewports, styles, variations, types, **states**, **statuses**, situations) sitting *on top of* atoms, molecules, and organisms so the structural hierarchy stays clean.
- **Traceability**: every Ion must be assigned to at least one component (e.g. via JSON mapping). Most attach to atoms; some apply to molecules or organisms (e.g. *one-hand usage* for an organism).
- **Motivation**: a single button can reach **190+ variations** (style × content × state × status × language × color scheme). Compose shared Ions instead of hand-building every variant.
- **States vs. Statuses**: *States* model structural/data conditions (`disabled`, `checked`, `valid`, `read-only`); *Statuses* model transient interaction conditions (`hover`, `focus`, `active`, `visited`). Avoid reusing any term across Ion categories (e.g. keep `default` only in States).

---

## Level Index

| Level | Question it answers | Reference |
| :--- | :--- | :--- |
| Tokens (subatomic) | What named design decisions sit beneath atoms? | [ext-subatomic-tokens-and-ions.md](references/ext-subatomic-tokens-and-ions.md) |
| Atoms | What is the smallest functional UI element? | [ch02-atomic-design-methodology.md](references/ch02-atomic-design-methodology.md) |
| Molecules | What simple group of atoms does one job? | [ch02-atomic-design-methodology.md](references/ch02-atomic-design-methodology.md) |
| Organisms | What distinct section of the UI is this? | [ch02-atomic-design-methodology.md](references/ch02-atomic-design-methodology.md) |
| Templates | What layout and content skeleton holds them? | [ch02-atomic-design-methodology.md](references/ch02-atomic-design-methodology.md) |
| Pages | How does it hold up with real content and variations? | [ch02-atomic-design-methodology.md](references/ch02-atomic-design-methodology.md) |
| Ions (property layer) | Which shared properties, states, and contexts apply? | [ext-subatomic-tokens-and-ions.md](references/ext-subatomic-tokens-and-ions.md) |

## Supporting Files

- [references/ch02-atomic-design-methodology.md](references/ch02-atomic-design-methodology.md): Chapter 2 methodology, mental models, and web/mobile worked examples.
- [references/ext-subatomic-tokens-and-ions.md](references/ext-subatomic-tokens-and-ions.md): subatomic design tokens, Ions property layer, and Tokens vs. Ions guide.
- [references/glossary.md](references/glossary.md): canonical definitions across the book and extensions.
- [references/cheatsheet.md](references/cheatsheet.md): level tests, decision rules, smells, and shipping checks.

---

## Scope & Limits

- Synthesizes Chapter 2 and the Subatomic/Ions extensions in depth; Chapters 1 and 3–5 (pattern libraries, Pattern Lab, workflow, maintenance) are cross-referenced only for key structural practices, not summarized in full.
- For W3C DTCG JSON token specification, validation, or Figma variable sync, defer to `design-tokens`, `design-tokens-workflow`, or `cc-figma-tokens`.
- Subatomic and Ion terms vary across teams; confirm naming conventions with the team before committing them to code.
