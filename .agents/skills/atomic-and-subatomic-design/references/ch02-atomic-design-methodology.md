# Chapter 2: Atomic Design Methodology

*Atoms, Molecules, Organisms, Templates, and Pages* — Brad Frost, *Atomic Design* (2016), Chapter 2 (pp. 38–63). Synthesized, not quoted.

## Core Idea
Interfaces, like matter, can be decomposed into a finite set of building blocks (analogous to Josh Duck's *Periodic Table of HTML Elements*). Build them up in a deliberate hierarchy, and keep the parts and the whole in view at the same time.

## Frameworks Introduced
- **Five-stage hierarchy** (`atoms ↔ molecules ↔ organisms ↔ templates ↔ pages`)
  - Note on directionality: the 2016 book drew unidirectional arrows (`→`) in its diagram while emphasizing non-linear traversal in prose; Frost's 2019 extended diagram explicitly replaced them with bidirectional arrows (`↔`) and placed `design tokens` to the left of atoms.
  - When to use: any time you define or audit a UI component system or pattern library.
  - How: start from the smallest functional element and combine upward; check each level inside the next one's context; use pages to test the system with real content and loop back down when content breaks a pattern.
- **Concurrent, non-linear process**
  - When to use: when a team wants to "design atoms first, then assemble".
  - How: treat the stages as a mental model you move through repeatedly, not as sequential steps 1–5.
- **Content skeleton vs. representative content**
  - When to use: defining templates and deciding what a component must tolerate.
  - How: templates declare the slots and size or character-length constraints; pages pour in realistic content and reveal breakage.

## Key Concepts
- **Atom**: the smallest functional UI element (label, input, button, heading, icon, image); stops being functional if split further. Each atom has intrinsic properties (e.g. hero image dimensions, primary heading font size) that shape its application.
- **Molecule**: a relatively simple group of UI elements functioning together as a single unit with one job (e.g. search form: label + input + button).
- **Organism**: a relatively complex, distinct section of an interface composed of groups of molecules, atoms, or other organisms—either dissimilar types (website header) or the same molecule repeated (e-commerce product grid).
- **Template**: a page-level object that places components into a layout and articulates the design's underlying content structure (slots, image sizes, character limits) rather than final copy.
- **Page**: a specific instance of a template populated with real or representative content, used for stakeholder review and to test the resilience of the underlying design system.
- **Page variation**: the same template under different content states (1 vs. 10 cart items; first-time vs. returning dashboard; 40-char vs. 340-char article headline; admin-only edit/delete actions vs. regular user).
- **Single responsibility**: each molecule should "do one thing and do it well", making testing easier, encouraging reuse, and keeping the interface consistent.
- **Periodic Table of HTML Elements** (Josh Duck): demonstrates that web interfaces decompose into a finite set of elemental HTML building blocks, just as matter decomposes into chemical elements.
- **Naming taxonomy**: the stage names are a communication tool; alternatives (such as GE's *Principles, Basics, Components, Templates, Features, Applications*) are valid as long as they express hierarchy for the organization.

## Mental Models
- Use atomic design when you need a shared hierarchy across designers and developers.
- Think of a template as the skeleton and a page as the skeleton with meat on its bones.
- Think of an organism as the place where simpler components are seen in action as a distinct interface section.
- Think of a molecule as a simple, portable, single-responsibility unit—always verified inside organisms, templates, and pages rather than designed in a vacuum.
- Use the painter's rhythm (Frank Chimero): zoom in to craft a component, step back to assess it in the whole composition.
- Use it for any UI (native mobile apps, desktop software, ATMs), not only web pages; atomic design has nothing to do with CSS or JavaScript architecture.

## Anti-patterns
- **Designing parts in isolation** — designing buttons and elements in a vacuum and hoping they gel at the page level.
- **Treating the stages as a waterfall** — losing the feedback loop from pages back to molecules, organisms, and templates.
- **Mixing final copy into the template** — templates should state content structure and constraints, not final copy.
- **Ignoring variations** — designing only happy-path content breaks in production.
- **Letting a chemistry metaphor confuse stakeholders** — transition to domain-appropriate terms at templates/pages or rename stages for your team.
- **Tying the methodology to a technology** — treating atomic design as a CSS or JavaScript architecture rulebook.

## Worked Examples

### 1. Web Example: Search Header, Time Inc. Skeleton, and Content-Breakage Loop
1. **Atoms**: form label (`SEARCH THE SITE`), text input, submit button (`SEARCH`), logo image.
2. **Molecule**: search form (`label` + `input` + `button`). The label defines the input; clicking the button submits.
3. **Organism**: global header (`logo` atom + `primary navigation` molecule + `search form` molecule).
4. **Template**: homepage layout placing the header organism, hero, feature blocks, story grid, factoids, and footer with explicit structural constraints (e.g. Time Inc.'s `1250x703` hero, `830x525` feature image, `400x100` card thumbnails, and 37-character headline slots).
5. **Page & feedback loop**: populate templates with real representative content and edge-case variations (e.g. 40-character vs. 340-character article headlines, or a `person block` molecule where a very long username wraps onto five lines). Fix breakage at the atom, molecule, organism, or template level rather than patching one page.

### 2. Non-Web Example: Instagram Native Mobile App (Ch. 2, pp. 60–61)
1. **Atoms**: UI icons, text-level elements, and two image types (primary photo and user avatar).
2. **Molecules**: bottom navigation bar and photo actions bar (like/comment icons), plus simple text/image pairings.
3. **Organism**: photo post organism combining user info, timestamp, primary photo, actions bar, like count, and caption—stacked repeatedly in the feed.
4. **Template**: screen layout exposing the dynamic content skeleton (handle, avatar, photo, like count, caption slots).
5. **Page**: final mobile screen populated with real content, proving atomic design applies to native UIs regardless of technology stack.

## Key Takeaways
1. Name each element by its function in the hierarchy, and check it inside the next level up.
2. Build small, single-purpose molecules, and reuse them inside organisms.
3. Define the content skeleton in templates, and test with real content and variations in pages.
4. Use pages to find fixes in lower levels; loop back rather than patching the page.
5. Keep the vocabulary that your organization can actually use.

## Connects To
- **Ch 1 (Designing Systems)**: the case for design systems and pattern libraries over static pages.
- **Ch 3 (Tools of the Trade)**: DRY pattern nesting (Russian nesting dolls / Mustache includes), pseudo-patterns for variations, pattern lineage (what a pattern contains and where it is used), and Pattern Lab.
- **Ch 4 (The Atomic Workflow)**: interface inventories as the cross-disciplinary audit step before building the pattern library.
- **Ch 5 (Maintaining Design Systems)**: context- and content-agnostic naming (`card`, not `product card`; blur-the-content naming exercise) and pattern lineage for QA.
- **Tokens and Ions**: see [ext-subatomic-tokens-and-ions.md](ext-subatomic-tokens-and-ions.md) for the layers beneath and on top of atoms.
