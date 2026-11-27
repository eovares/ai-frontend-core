# Glossary

- **Adjacent concerns** — design-system topics such as motion, user flows, personas, localization, or testing that sit beside atomic design rather than inside its component hierarchy (Extensions).
- **Atom** — the smallest functional UI element that stops working if split further (label, input, button, heading, icon, image) (Ch 2).
- **Context-agnostic naming** — naming UI patterns after their structure rather than where they live or what content they hold (`card` instead of `product card`; `carousel` instead of `homepage carousel`) so they stay reusable (Ch 5).
- **Design token** — a named, platform-agnostic design decision (raw primitive, semantic role, or component override) that becomes functional when applied to an atom (Extensions).
- **DRY** — "don't repeat yourself": nest patterns inside larger patterns (Russian nesting dolls / includes) so one change updates every instance (Ch 3).
- **Interface inventory** — a comprehensive audit that screenshots and categorizes every unique UI pattern in an existing product to expose inconsistencies and establish shared vocabulary (Ch 4).
- **Ion** — a shared, categorized property (mode, viewport, style, variation, type, state, status, situation) sitting on top of the atomic hierarchy and assigned to at least one component (Extensions).
- **Molecule** — a simple group of atoms functioning together as one unit with a single responsibility (Ch 2).
- **Organism** — a complex, distinct section of an interface built from molecules, atoms, or other organisms (Ch 2).
- **Page** — a specific instance of a template filled with real or representative content, used to review and test the resilience of the design system (Ch 2).
- **Page variation** — the same template rendered under different content or user states (empty cart, long vs. short headline, admin controls) (Ch 2).
- **Pattern library** — a centralized hub of UI components and living documentation that implements the methodology (Ch 1, Ch 3).
- **Pattern lineage** — metadata showing which smaller patterns compose a component and which larger patterns or templates include it (Ch 3, Ch 5).
- **Single responsibility** — the principle that each molecule does one thing well, simplifying testing, reuse, and consistency (Ch 2).
- **State vs. Status (Ions)** — *States* are structural or data conditions (`disabled`, `checked`, `valid`, `empty`), whereas *Statuses* are transient interaction conditions (`hover`, `focus`, `active`, `visited`) (Extensions).
- **Subatomic** — the layer beneath atoms where design tokens live; formally separated from `Atoms > Global` in Frost's 2019 extension (Extensions).
- **Template** — a page-level layout that places components into slots and defines the underlying content structure (Ch 2).
- **Tier (token)** — a layer in a three-tier token architecture: Tier 1 (raw/global/primitive), Tier 2 (semantic/theme), and Tier 3 (component-specific) (Extensions).
