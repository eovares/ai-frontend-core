# Theme areas and order

A default list of the areas of a theme layer. The status of each area (done, open items) lives in
the project's theme docs and decision register, not here. Read them in stage 1. The project's own
list, if it has one, wins.

The order follows dependencies: an area comes after the areas whose results it uses.

| # | Area | Typical files it touches | Depends on |
| :-- | :--- | :--- | :--- |
| 1 | Modes (for example light, dark) | mode token files under the themes folder | Semantic roles, base scales |
| 2 | Brands (slots and base families) | brand token files, the base color family each brand uses | 1 |
| 3 | Selection at runtime | build config, generated CSS, usage doc | 1, 2 |
| 4 | Contrast and color vision | pairing manifest, contrast test, `cvd_sweep.mjs` | 1, 2 |
| 5 | Browser tests | browser test file per engine | 3 |
| 6 | Docs | theme docs (overview, usage, modes, brands) | 1 to 5 |
| 7 | Design-tool theme page | spec only here; built in the design-tool work | 1, 2 |
| 8 | Deferred | for example high-contrast mode, nested themes, user theme control | none |

## Closing passes

- Rerun the build, the contrast test and the browser tests after any change to area 1, 2 or 3.
- Rerun `cvd_sweep.mjs` after any change to a brand family and before activating a brand.
- Check that the docs, the context files and the index quote the same values. Search for the old
  values.

## Rules for the order

- Work the list top to bottom. A later area may start before an earlier one closes; mark the
  dependent decision open.
- Component-level checks (state indicators, forced colors) belong to the components work. Record
  them as pending for it; do not decide them here.
- Design-tool work belongs to its own chat or owner. Here, write the page spec in markdown only.
