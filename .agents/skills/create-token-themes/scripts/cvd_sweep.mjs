#!/usr/bin/env node
// Color-vision sweep for the brand fills of a design-tokens repo (review aid, not a certification).
//
// Usage: node cvd_sweep.mjs --root <repo> [--threshold 4.5] [--families green,red,amber,teal]
//   [--modes light,dark] [--css dist/css/tokens.css] [--brands-dir tokens/themes/brands]
//   [--json-dir dist/json] [--json-name "{mode}-{brand}.json"] [--brand-root brand]
//   [--color-root color] [--fill-key fill.$root] [--states danger,success,warning,info]
// Every flag has the default shown, so a repo with that layout needs only --root. The defaults
// can also come from the "themes.cvd" section of the project profile (--profile), flags win.
//
// For each brand and mode it compares the brand fill with the same step of each comparison family,
// under normal vision, protanopia, deuteranopia and tritanopia (culori simulation, severity 1.0,
// CIEDE2000). It reads dist/css/tokens.css (with or without a variable prefix such as `ds-`),
// so run `npm run build` first.
// The simulation model comes from culori and was not checked against its source.
// Exit status: 0 always when it ran (a low pair is a finding, not a failure); 2 on bad input.
import { readFileSync, readdirSync, existsSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

const args = process.argv.slice(2);
const opt = (name, fallback) => {
  const i = args.indexOf(`--${name}`);
  return i >= 0 && args[i + 1] ? args[i + 1] : fallback;
};
const root = resolve(opt('root', '.'));
const profilePath = opt('profile', join(root, '.agents', 'token-skills.profile.json'));
let cfg = {};
if (existsSync(profilePath)) {
  try { cfg = JSON.parse(readFileSync(profilePath, 'utf8'))?.themes?.cvd ?? {}; }
  catch (e) { console.error(`cannot read the profile ${profilePath}: ${e.message}`); process.exit(2); }
}
const o = (name, key, fallback) => opt(name, cfg[key] !== undefined ? String(cfg[key]) : fallback);
const threshold = Number(o('threshold', 'threshold', '4.5'));
const families = o('families', 'families', 'green,red,amber,teal').split(',');
const modes = o('modes', 'modes', 'light,dark').split(',');
const brandRoot = o('brand-root', 'brand_root', 'brand');
const colorRoot = o('color-root', 'color_root', 'color');
const fillKey = o('fill-key', 'fill_key', 'fill.$root').split('.');
const states = o('states', 'states', 'danger,success,warning,info').split(',');
const jsonName = o('json-name', 'json_name', '{mode}-{brand}.json');
// Role keys in the resolved JSON ({state} is replaced). Profile keys: brand_fill_role, brand_text_role,
// state_fill_roles, state_mark_roles (comma-separated lists in the profile are arrays).
const list = (v, d) => (Array.isArray(v) ? v : v ? String(v).split(',') : d);
const brandFillRole = cfg.brand_fill_role ?? 'background.brand.$root';
const brandTextRole = cfg.brand_text_role ?? 'text.brand';
const stateFillRoles = list(cfg.state_fill_roles, ['background.{state}.bold.$root']);
const stateMarkRoles = list(cfg.state_mark_roles, ['border.{state}', 'icon.{state}', 'text.{state}']);

const culoriPath = join(root, 'node_modules', 'culori', 'src', 'index.js');
const cssPath = join(root, o('css', 'css', 'dist/css/tokens.css'));
const brandsDir = join(root, o('brands-dir', 'brands_dir', 'tokens/themes/brands'));
const jsonDir = join(root, o('json-dir', 'json_dir', 'dist/json'));
for (const p of [culoriPath, cssPath, brandsDir]) {
  if (!existsSync(p)) {
    console.error(`missing: ${p} (install dependencies and build the tokens in ${root}, or pass --css and --brands-dir)`);
    process.exit(2);
  }
}
const { parse, differenceCiede2000, filterDeficiencyProt, filterDeficiencyDeuter, filterDeficiencyTrit } =
  await import(pathToFileURL(culoriPath).href);

const css = readFileSync(cssPath, 'utf8');
const vars = {};
for (const m of css.matchAll(new RegExp(`--(?:[a-z0-9]+-)??(${colorRoot}-[a-z]+-\\d+):\\s*([^;]+);`, 'g'))) vars[m[1]] = m[2].trim();
const color = (family, step) => (vars[`${colorRoot}-${family}-${step}`] ? parse(vars[`${colorRoot}-${family}-${step}`]) : null);

const dE = differenceCiede2000();
const sims = {
  normal: (x) => x,
  prot: filterDeficiencyProt(1),
  deut: filterDeficiencyDeuter(1),
  trit: filterDeficiencyTrit(1),
};

const fillAlias = (brand, mode) => {
  const data = JSON.parse(readFileSync(join(brandsDir, `${brand}.tokens.json`), 'utf8'));
  let node = data?.[brandRoot]?.[mode];
  for (const k of fillKey) node = node?.[k];
  const value = node?.$value;
  const m = typeof value === 'string' ? value.match(new RegExp(`^\\{${colorRoot}\\.([a-z0-9-]+)\\.(\\d+)\\}$`)) : null;
  return m ? { family: m[1], step: m[2] } : null;
};

let flagged = 0;
console.log(`threshold: delta E ${threshold} (CIEDE2000); review aid, culori simulation, severity 1.0\n`);
for (const file of readdirSync(brandsDir).filter((f) => f.endsWith('.tokens.json')).sort()) {
  const brand = file.replace('.tokens.json', '');
  for (const mode of modes) {
    const fill = fillAlias(brand, mode);
    if (!fill) { console.log(`${brand} ${mode}: fill is not a {color.<family>.<step>} alias`); continue; }
    const a = color(fill.family, fill.step);
    for (const other of families.filter((f) => f !== fill.family)) {
      const b = color(other, fill.step);
      if (!a || !b) { console.log(`${brand} ${mode}: ${fill.family}.${fill.step} vs ${other}.${fill.step} missing in tokens.css`); continue; }
      const row = Object.entries(sims).map(([k, f]) => [k, dE(f(a), f(b))]);
      const low = row.filter(([, v]) => v < threshold).map(([k]) => k);
      if (low.length) flagged += 1;
      console.log(
        `${(brand + ' ' + mode + ' ' + fill.family + '.' + fill.step + ' vs ' + other).padEnd(40)}` +
          row.map(([k, v]) => `${k} ${v.toFixed(1)}`).join(' | ') + (low.length ? `   <-- below ${threshold}: ${low.join(', ')}` : ''),
      );
    }
  }
}
console.log(`\n${flagged} pair(s) below the threshold (same-step comparison, a wide net).`);

// Second view: the real roles. Brand fill against the state fills, and brand text against the
// state border, icon and text colors, as resolved in dist/json/<mode>-<brand>.json.
const flat = (o, p = [], out = {}) => {
  if (o && typeof o === 'object' && '$value' in o) out[p.join('.')] = o.$value?.hex ?? o.$value;
  else if (o && typeof o === 'object') for (const [k, v] of Object.entries(o)) flat(v, [...p, k], out);
  return out;
};
const worst = (a, list) => {
  let w = [Infinity, ''];
  for (const [name, hex] of list) {
    for (const [sn, fn] of Object.entries(sims)) {
      const d = dE(fn(parse(a)), fn(parse(hex)));
      if (d < w[0]) w = [d, `${name} ${hex} ${sn}`];
    }
  }
  return w;
};
console.log('\nAgainst the real state roles (brand fill vs state fills; brand text vs state border, icon and text):');
for (const file of readdirSync(brandsDir).filter((f) => f.endsWith('.tokens.json')).sort()) {
  const brand = file.replace('.tokens.json', '');
  for (const mode of modes) {
    const json = join(jsonDir, jsonName.replace('{mode}', mode).replace('{brand}', brand));
    if (!existsSync(json)) { console.log(`${brand} ${mode}: ${json} missing`); continue; }
    const t = flat(JSON.parse(readFileSync(json, 'utf8')));
    const fill = t[brandFillRole], text = t[brandTextRole];
    const fills = states.flatMap((s) => stateFillRoles.map((r) => r.replace('{state}', s)).map((k) => [k, t[k]])).filter((x) => x[1]);
    const marks = states.flatMap((s) => stateMarkRoles.map((r) => r.replace('{state}', s)).map((k) => [k, t[k]])).filter((x) => x[1]);
    const f = worst(fill, fills), m = worst(text, marks);
    console.log(`${(brand + ' ' + mode).padEnd(14)} fill ${f[0].toFixed(1)} (${f[1]}) | text ${m[0].toFixed(1)} (${m[1]})${Math.min(f[0], m[0]) < threshold ? '   <-- below ' + threshold : ''}`);
  }
}
console.log('\nTake any finding to the user; do not fail the build on it. Decide on the real roles, not on the wide net alone.');
