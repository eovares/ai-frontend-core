# Sources Manifest

> Retrieved: 2026-11-26. Target: Lit 3.x. Re-fetch these pages and refresh the matching reference file when Lit releases a new major/minor version.

| Reference file | Source URLs |
| :--- | :--- |
| `web-platform.md` | https://developer.mozilla.org/en-US/docs/Web/API/Web_components · https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_custom_elements · https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_shadow_DOM · https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_templates_and_slots |
| `components.md` | https://lit.dev/docs/components/overview/ · https://lit.dev/docs/components/defining/ · https://lit.dev/docs/components/rendering/ · https://lit.dev/docs/components/properties/ · https://lit.dev/docs/components/styles/ · https://lit.dev/docs/components/shadow-dom/ · https://lit.dev/docs/components/events/ · https://lit.dev/docs/api/styles/ |
| `lifecycle.md` | https://lit.dev/docs/components/lifecycle/ |
| `api-cheatsheet.md` | https://lit.dev/docs/api/LitElement/ · https://lit.dev/docs/api/ReactiveElement/ · https://lit.dev/docs/api/misc/ |
| `decorators-and-typescript.md` | https://lit.dev/docs/components/decorators/ · https://lit.dev/docs/api/decorators/ · https://lit.dev/docs/tools/requirements/ |
| `templates.md` | https://lit.dev/docs/templates/overview/ · https://lit.dev/docs/templates/expressions/ · https://lit.dev/docs/templates/conditionals/ · https://lit.dev/docs/templates/lists/ · https://lit.dev/docs/api/templates/ · https://lit.dev/docs/api/static-html/ |
| `directives.md` | https://lit.dev/docs/templates/directives/ · https://lit.dev/docs/templates/custom-directives/ · https://lit.dev/docs/api/directives/ · https://lit.dev/docs/api/custom-directives/ |
| `composition.md` | https://lit.dev/docs/composition/overview/ · https://lit.dev/docs/composition/component-composition/ · https://lit.dev/docs/composition/mixins/ · https://lit.dev/docs/composition/controllers/ · https://lit.dev/docs/api/controllers/ |
| `data.md` | https://lit.dev/docs/data/context/ · https://lit.dev/docs/data/task/ · https://lit.dev/docs/data/signals/ |
| `tooling.md` | https://github.com/lit/lit/blob/main/README.md · https://lit.dev/docs/ · https://lit.dev/docs/getting-started/ · https://lit.dev/docs/tools/overview/ · https://lit.dev/docs/tools/requirements/ · https://lit.dev/docs/tools/development/ · https://lit.dev/docs/tools/testing/ · https://lit.dev/docs/tools/publishing/ · https://lit.dev/docs/tools/production/ · https://lit.dev/docs/tools/starter-kits/ · https://lit.dev/docs/tools/adding-lit/ |
| `anti-patterns.md` | Synthesized from the pages above |

## Refresh procedure

1. Re-download the pages above and diff them against the previous retrieval.
2. Update only the affected reference files; keep each under 500 lines.
3. Update the "Retrieved" date in this file and run `python3 .agents/skills/audit-skill/scripts/audit_skills.py lit-web-components`.
