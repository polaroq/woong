// Render every layers.svg under <out_dir> to render.png (white page).  usage: node contact_sheet.js <out_dir>
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => { const dir = process.argv[2]; const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 600, height: 600 }, deviceScaleFactor: 1 });
  for (const id of fs.readdirSync(dir)) { const f = path.join(dir, id, 'layers.svg'); if (!fs.existsSync(f)) continue;
    const rep = JSON.parse(fs.readFileSync(path.join(dir, id, 'report.json'), 'utf8')); const paper = rep.paper_color || '#fff';
    const svg = fs.readFileSync(f, 'utf8').replace(/width="[^"]+" height="[^"]+"/, 'style="max-width:600px;max-height:600px;width:100%;height:100%"');
    await p.setContent(`<body style="margin:0;background:${paper};width:600px;height:600px;display:flex;align-items:center;justify-content:center">${svg}</body>`);
    await p.screenshot({ path: path.join(dir, id, 'render.png') }); }
  await b.close(); })();
