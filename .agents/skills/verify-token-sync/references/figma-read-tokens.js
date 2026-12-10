// Read-only export of the component Tokens tables, for use_figma (figma-use skill).
// Never write to the file in this step. Return the array; save it as JSON outside the repo.
// Each Tokens table is a frame named "Tokens table" on a page named "Components - <Name>".
// Each row is a frame named "Row" with four cells: Token, Light, Dark, Meaning.
const rows = [];
const texts = (node) => {
  const out = [];
  const walk = (n) => {
    if (n.type === 'TEXT') out.push(n.characters.replace(/​/g, '').trim());
    if ('children' in n) for (const c of n.children) walk(c);
  };
  walk(node);
  return out.filter(Boolean);
};
for (const page of figma.root.children) {
  if (!page.name.startsWith('Components -')) continue;
  await figma.setCurrentPageAsync(page);
  const table = page.findOne((n) => n.name === 'Tokens table' && n.type === 'FRAME');
  if (!table) continue;
  const component = page.name.replace('Components - ', '');
  for (const row of table.children.filter((c) => c.name === 'Row')) {
    if (row.children.length !== 4) continue;
    const token = texts(row.children[0]).join(' ');
    if (!token || token === '—') continue;
    rows.push({
      component,
      token,
      light: texts(row.children[1]).join(' '),
      dark: texts(row.children[2]).join(' '),
    });
  }
}
return rows;
