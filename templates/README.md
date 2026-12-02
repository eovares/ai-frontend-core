# Starter Project Templates

This folder stores optional starter configuration templates for **new target repositories** (kept separate from the private `ai-frontend-core` orchestration layer under `.agents/`).

- [`eslint.config.example.js`](./eslint.config.example.js): Reference ESLint v9 flat config for ES module frontend projects. Copy into a target repository as `eslint.config.js` when bootstrapping a new project.

> **Note**: `.editorconfig`, `.prettierrc`, and `.prettierignore` remain at the `ai-frontend-core` root intentionally to maintain formatting hygiene on hub documentation and protect `.agents/skills/design-tokens/references/` from accidental reformatting.
