---
name: wai-aria-apg
description: >-
  Authoritative W3C WAI-ARIA 1.2 (default), WAI-ARIA 1.3 (draft support), and
  ARIA Authoring Practices Guide (APG) reference for accessible widget patterns,
  keyboard interaction contracts, roles, states, properties, and practices. Use
  when designing, implementing, or auditing custom UI components, keyboard
  navigation, landmark structure, accessible names/descriptions, or checking
  normative WAI-ARIA role/attribute rules. Do not use for design token syntax
  (use design-tokens), WCAG color contrast calculations (use kb-design-system),
  or browser runtime Playwright/axe execution (use kb-playwright-testing).
compatibility: Python 3.9+ (for scripts/sync_aria.py)
metadata:
  author: workspace-architect
  version: "1.0"
---

# WAI-ARIA & Authoring Practices Guide (`wai-aria-apg`)

Mirrored, verifiable W3C WAI-ARIA specifications and ARIA Authoring Practices Guide (APG) patterns, examples, and practices. Read the local reference files instead of relying on memory.

## Source of Truth & Precedence

| Priority | Standard | Local Copy | Use It For |
| :--- | :--- | :--- | :--- |
| **1. Principal (default)** | **WAI-ARIA 1.2** (W3C Recommendation, 06 June 2023) | `references/wai-aria-1.2/` | Normative roles, states, properties, conformance, accessibility tree, and resolving contradictions |
| **2. Support (draft)** | **WAI-ARIA 1.3** (W3C Working Draft, 04 June 2026) | `references/wai-aria-1.3/` | Secondary reference for upcoming roles, attributes, and clarifications in progress |
| **3. Authoring Guide** | **WAI-ARIA APG** (Overview, Patterns & Practices) | `references/general/`, `references/patterns/`, `references/practices/` | Widget behavior, keyboard interaction contracts, focus management, and example markup patterns |

Upstream sources:
- **WAI-ARIA Overview & Versions**: `https://www.w3.org/WAI/standards-guidelines/aria/` (`#versions`)
- **WAI-ARIA 1.2 (Official Base)**: `https://www.w3.org/TR/wai-aria-1.2/`
- **WAI-ARIA 1.3 (Working Draft)**: `https://www.w3.org/TR/wai-aria-1.3/`
- **APG Repository**: `https://github.com/w3c/aria-practices` (`https://www.w3.org/WAI/ARIA/apg/`)

Rules:
- **Read-only mirrors**: Never edit files under `references/` by hand. Rebuild or verify only via `scripts/sync_aria.py`.
- **First Rule of ARIA**: Always prefer native HTML semantics (`<button>`, `<dialog>`, `<a href>`, `<input>`, `<nav>`) over custom ARIA roles when native elements provide the required behavior (see `references/practices/read-me-first.md`).
- **Resolving contradictions**: When an APG pattern, WAI-ARIA 1.3 draft, or local note conflicts with WAI-ARIA 1.2, verify against `references/wai-aria-1.2/` (`roles.md`, `states_and_properties.md`, `conformance.md`) and follow **WAI-ARIA 1.2** as default unless the user explicitly targets WAI-ARIA 1.3 features.

## Maintaining & Verifying References

```bash
# Offline integrity check (manifests + SKILL.md index)
python3 .agents/skills/wai-aria-apg/scripts/sync_aria.py --verify

# Rebuild all references from W3C & w3c/aria-practices
python3 .agents/skills/wai-aria-apg/scripts/sync_aria.py --build
```

---

## Reference Index

### 1. General & Overview (`references/general/`)

| File | Source | Covers |
| :--- | :--- | :--- |
| [aria-overview.md](references/general/aria-overview.md) | WAI-ARIA Overview (`#versions`) | WAI-ARIA suite summary, technical solutions, APG overview, and version status |
| [apg-home.md](references/general/apg-home.md) | APG Home | APG landing guide and navigation |
| [introduction.md](references/general/introduction.md) | APG Introduction | Purpose, scope, and how to use APG |
| [aria-basics.md](references/general/aria-basics.md) | APG ARIA Basics | Foundational ARIA concepts for authors |
| [patterns-index.md](references/general/patterns-index.md) | APG Patterns Index | Full catalog of widget design patterns |
| [practices-index.md](references/general/practices-index.md) | APG Practices Index | Cross-cutting ARIA authoring practices |
| [example-index.md](references/general/example-index.md) | APG Example Index | Index of all APG reference implementations |
| [about.md](references/general/about.md) | APG About | Project background and related specs |

### 2. APG Patterns & Examples (`references/patterns/*.md`)

Each file includes the pattern specification (About, Keyboard Interaction, WAI-ARIA Roles/States/Properties) plus its APG example documentation.

| Pattern | File | Pattern | File |
| :--- | :--- | :--- | :--- |
| Accordion | [accordion.md](references/patterns/accordion.md) | Menubar / Menu | [menubar.md](references/patterns/menubar.md) |
| Alert | [alert.md](references/patterns/alert.md) | Menu Button | [menu-button.md](references/patterns/menu-button.md) |
| Alert and Message Dialogs | [alertdialog.md](references/patterns/alertdialog.md) | Meter | [meter.md](references/patterns/meter.md) |
| Breadcrumb | [breadcrumb.md](references/patterns/breadcrumb.md) | Radio Group | [radio.md](references/patterns/radio.md) |
| Button | [button.md](references/patterns/button.md) | Slider | [slider.md](references/patterns/slider.md) |
| Carousel | [carousel.md](references/patterns/carousel.md) | Slider (Multi-Thumb) | [slider-multithumb.md](references/patterns/slider-multithumb.md) |
| Checkbox | [checkbox.md](references/patterns/checkbox.md) | Spinbutton | [spinbutton.md](references/patterns/spinbutton.md) |
| Combobox | [combobox.md](references/patterns/combobox.md) | Switch | [switch.md](references/patterns/switch.md) |
| Dialog (Modal) | [dialog-modal.md](references/patterns/dialog-modal.md) | Table | [table.md](references/patterns/table.md) |
| Disclosure | [disclosure.md](references/patterns/disclosure.md) | Tabs | [tabs.md](references/patterns/tabs.md) |
| Feed | [feed.md](references/patterns/feed.md) | Toolbar | [toolbar.md](references/patterns/toolbar.md) |
| Grid | [grid.md](references/patterns/grid.md) | Tooltip | [tooltip.md](references/patterns/tooltip.md) |
| Landmarks | [landmarks.md](references/patterns/landmarks.md) | Treegrid | [treegrid.md](references/patterns/treegrid.md) |
| Link | [link.md](references/patterns/link.md) | Tree View | [treeview.md](references/patterns/treeview.md) |
| Listbox | [listbox.md](references/patterns/listbox.md) | Window Splitter | [windowsplitter.md](references/patterns/windowsplitter.md) |

### 3. APG Practices (`references/practices/*.md`)

| Practice | File | Focus |
| :--- | :--- | :--- |
| Read Me First | [read-me-first.md](references/practices/read-me-first.md) | Fundamental ARIA rules, native HTML first, and browser/AT realities |
| Landmark Regions | [landmark-regions.md](references/practices/landmark-regions.md) | Page region structure, labeling, and avoiding landmark proliferation |
| Names and Descriptions | [names-and-descriptions.md](references/practices/names-and-descriptions.md) | Accessible name computation, `aria-label`, `aria-labelledby`, `aria-describedby` |
| Keyboard Interface | [keyboard-interface.md](references/practices/keyboard-interface.md) | Tab sequences, roving tabindex, `aria-activedescendant`, focus management |
| Grid and Table Properties | [grid-and-table-properties.md](references/practices/grid-and-table-properties.md) | `aria-colcount`, `aria-rowcount`, spanning, sorting, and cell properties |
| Range-Related Properties | [range-related-properties.md](references/practices/range-related-properties.md) | `aria-valuemin`, `aria-valuemax`, `aria-valuenow`, `aria-valuetext` |
| Structural Roles | [structural-roles.md](references/practices/structural-roles.md) | Document structure roles (`heading`, `list`, `table`, `none`/`presentation`) |
| Hiding Semantics | [hiding-semantics.md](references/practices/hiding-semantics.md) | `presentation`/`none`, `aria-hidden`, and decorative/inert subtrees |

### 4. WAI-ARIA 1.2 — Principal / Default (`references/wai-aria-1.2/`)

| Section | File | Section | File |
| :--- | :--- | :--- | :--- |
| Abstract | [abstract.md](references/wai-aria-1.2/abstract.md) | 7. Accessibility Tree | [accessibility_tree.md](references/wai-aria-1.2/accessibility_tree.md) |
| Status of This Document | [sotd.md](references/wai-aria-1.2/sotd.md) | 8. Host Languages | [host_languages.md](references/wai-aria-1.2/host_languages.md) |
| Dedication | [dedication.md](references/wai-aria-1.2/dedication.md) | 9. Handling Author Errors | [document-handling_author-errors.md](references/wai-aria-1.2/document-handling_author-errors.md) |
| 1. Introduction | [introduction.md](references/wai-aria-1.2/introduction.md) | 10. IDL Interface | [idl-interface.md](references/wai-aria-1.2/idl-interface.md) |
| 2. Important Terms | [terms.md](references/wai-aria-1.2/terms.md) | 11. Privacy & Security | [privacy-and-security-considerations.md](references/wai-aria-1.2/privacy-and-security-considerations.md) |
| 3. Conformance | [conformance.md](references/wai-aria-1.2/conformance.md) | A. Type Mapping | [typemapping.md](references/wai-aria-1.2/typemapping.md) |
| 4. Using WAI-ARIA | [usage.md](references/wai-aria-1.2/usage.md) | B. 1.1 → 1.2 Changes | [changelog.md](references/wai-aria-1.2/changelog.md) |
| 5. The Roles Model | [roles.md](references/wai-aria-1.2/roles.md) | C. Acknowledgments | [acknowledgements.md](references/wai-aria-1.2/acknowledgements.md) |
| 6. States & Properties | [states_and_properties.md](references/wai-aria-1.2/states_and_properties.md) | D. References | [references.md](references/wai-aria-1.2/references.md) |

### 5. WAI-ARIA 1.3 — Support / Draft (`references/wai-aria-1.3/`)

| Section | File | Section | File |
| :--- | :--- | :--- | :--- |
| Abstract | [abstract.md](references/wai-aria-1.3/abstract.md) | 8. Host Languages | [host_languages.md](references/wai-aria-1.3/host_languages.md) |
| Status of This Document | [sotd.md](references/wai-aria-1.3/sotd.md) | 9. Handling Author Errors | [document-handling_author-errors.md](references/wai-aria-1.3/document-handling_author-errors.md) |
| 1. Introduction | [introduction.md](references/wai-aria-1.3/introduction.md) | 10. IDL Interfaces | [idl-interface.md](references/wai-aria-1.3/idl-interface.md) |
| 2. Important Terms | [terms.md](references/wai-aria-1.3/terms.md) | 11. Security Considerations | [security-considerations.md](references/wai-aria-1.3/security-considerations.md) |
| 3. Conformance | [conformance.md](references/wai-aria-1.3/conformance.md) | 12. Privacy Considerations | [privacy-considerations.md](references/wai-aria-1.3/privacy-considerations.md) |
| 4. Using WAI-ARIA | [usage.md](references/wai-aria-1.3/usage.md) | A. Type Mapping | [typemapping.md](references/wai-aria-1.3/typemapping.md) |
| 5. The Roles Model | [roles.md](references/wai-aria-1.3/roles.md) | B. Change Log | [changelog.md](references/wai-aria-1.3/changelog.md) |
| 6. States & Properties | [states_and_properties.md](references/wai-aria-1.3/states_and_properties.md) | C. Acknowledgments | [acknowledgements.md](references/wai-aria-1.3/acknowledgements.md) |
| 7. Accessibility Tree | [accessibility_tree.md](references/wai-aria-1.3/accessibility_tree.md) | D. References | [references.md](references/wai-aria-1.3/references.md) |
