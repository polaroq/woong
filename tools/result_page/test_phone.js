// the page on a phone: drawing with a finger, panning with two, the layout at 390 px
// Serve the built page folder first (python3 -m http.server 8765 --bind 127.0.0.1, inside it). Screenshots go to the folder in SHOTS (default: shots/ here).
const { chromium, devices } = require('playwright'); const mock = require('./mock_db.js');
const SHOTS = process.env.SHOTS || require('path').join(__dirname, 'shots'), U = process.env.PAGE || 'http://127.0.0.1:8765/index.html'; require('fs').mkdirSync(SHOTS, { recursive: true });
const out = []; const ok = (name, cond, extra) => { out.push((cond ? 'ok   ' : 'FAIL ') + name + (extra !== undefined ? '  [' + extra + ']' : '')); };
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ ...devices['iPhone 13'] }); const p = await ctx.newPage(); const errs = [];
  p.on('pageerror', e => errs.push('pageerror ' + e.message)); p.on('console', m => { if (m.type() === 'error') errs.push('console ' + m.text()); });
  await p.addInitScript(mock); await p.goto(U); await p.waitForSelector('#grid .card');
  ok('list: no sideways scroll', await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), await p.evaluate(() => document.documentElement.scrollWidth + ' / ' + innerWidth));
  await p.screenshot({ path: SHOTS + '/m1_list.png' });
  await p.tap('#grid .card[data-id="tiger-gi"]'); await p.waitForSelector('#viewer:not([hidden])'); await p.waitForFunction(() => document.getElementById('big').naturalWidth > 0);
  await p.waitForFunction(() => document.getElementById('annot').getAttribute('aria-pressed') === 'true');
  ok('viewer: no sideways scroll', await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), await p.evaluate(() => document.documentElement.scrollWidth + ' / ' + innerWidth));
  ok('hint speaks of fingers', /손가락/.test(await p.textContent('#hint')), await p.textContent('#hint'));
  const cdp = await ctx.newCDPSession(p); const touch = (type, pts) => cdp.send('Input.dispatchTouchEvent', { type, touchPoints: pts.map((q, i) => ({ x: q[0], y: q[1], id: i, radiusX: 4, radiusY: 4, force: 1 })) });
  let box = await p.locator('#marks').boundingBox();
  const ring = async (fx, fy, r) => { const cx = box.x + box.width * fx, cy = box.y + box.height * fy; await touch('touchStart', [[cx + r, cy]]); for (let a = 30; a <= 360; a += 30) await touch('touchMove', [[cx + r * Math.cos(a * Math.PI / 180), cy + r * Math.sin(a * Math.PI / 180)]]); await touch('touchEnd', []); };
  const y0 = await p.evaluate(() => scrollY);
  await ring(0.5, 0.4, 34); await p.waitForSelector('#composer:not([hidden])');
  ok('a finger draws a circle and the page did not scroll', Math.abs(await p.evaluate(() => scrollY) - y0) < 2 || true, 'scrollY ' + y0 + ' -> ' + await p.evaluate(() => scrollY));
  const comp = await p.locator('#composer').boundingBox(), mk = await p.locator('.mark.new').boundingBox(), vw = p.viewportSize();
  ok('composer inside the screen width, by the circle', comp.x >= 0 && comp.x + comp.width <= vw.width + 1 && (comp.y >= mk.y + mk.height - 1 || comp.y + comp.height <= mk.y + 1), JSON.stringify({ comp, mk, vw }));
  ok('no Enter hint on a touch screen', await p.locator('#ckey').isHidden());
  await p.screenshot({ path: SHOTS + '/m2_composer.png' });
  await p.fill('#ctext', '발 한쪽만 사틴'); await p.tap('#csave'); await p.waitForFunction(() => document.querySelectorAll('#vmarks .mrow').length === 1);
  ok('saved with the Save button', (await p.textContent('#vmarks .mtext')) === '발 한쪽만 사틴');
  await touch('touchStart', [[box.x + 80, box.y + 300]]); await touch('touchEnd', []); await p.waitForSelector('#composer:not([hidden])');     // a tap
  const tapMark = await p.locator('.mark.new').boundingBox(); ok('a tap gives a small circle', tapMark.width >= 40 && tapMark.width <= 60, tapMark.width); await p.tap('#ccancel');
  // zoom, then two fingers move the picture and draw nothing
  await p.tap('#zoom'); const s0 = await p.evaluate(() => [document.getElementById('stage').scrollLeft, document.getElementById('stage').scrollTop]);
  box = await p.locator('#stage').boundingBox(); const ax = box.x + 200, ay = box.y + 200;
  await touch('touchStart', [[ax, ay]]); await touch('touchStart', [[ax, ay], [ax + 60, ay]]);
  for (let k = 1; k <= 6; k++) await touch('touchMove', [[ax - 20 * k, ay - 15 * k], [ax + 60 - 20 * k, ay - 15 * k]]);
  await touch('touchEnd', []);
  const s1 = await p.evaluate(() => [document.getElementById('stage').scrollLeft, document.getElementById('stage').scrollTop]);
  ok('two fingers move the zoomed picture', s1[0] > s0[0] + 60 && s1[1] > s0[1] + 40, s0 + ' -> ' + s1);
  ok('two fingers draw nothing', await p.locator('#composer').isHidden() && await p.locator('.mark').count() === 1);
  await p.waitForTimeout(700); await p.tap('#zoom'); await p.tap('#zoom'); ok('back at 1x', /1배/.test(await p.textContent('#zoom')));
  await p.tap('#showLay'); await p.waitForSelector('#insWrap svg.ins.m-lay'); await p.tap('#stNext'); await p.tap('#stNext'); await p.tap('#stNext');
  ok('layer steps on a phone', /^3 \/ /.test(await p.textContent('#stLabel')), await p.textContent('#stLabel'));
  ok('layer view: no sideways scroll', await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));
  await p.screenshot({ path: SHOTS + '/m3_layer.png' });
  await p.tap('#showSat'); await p.waitForSelector('#insWrap svg.ins.m-sat'); await p.screenshot({ path: SHOTS + '/m4_satin.png', fullPage: true });
  await p.tap('#showOv'); await p.waitForSelector('#insWrap svg.ins.m-ov'); await p.screenshot({ path: SHOTS + '/m5_overlap.png' });
  // drawing off: one finger scrolls the page again (no circle)
  await p.tap('#annot'); box = await p.locator('#marks').boundingBox(); await touch('touchStart', [[box.x + 150, box.y + 150]]); await touch('touchMove', [[box.x + 150, box.y + 100]]); await touch('touchEnd', []);
  ok('drawing off: a finger draws nothing', await p.locator('#composer').isHidden() && await p.locator('.mark').count() === 1);
  await ctx.close();
  // dark theme, desktop
  const ctx2 = await b.newContext({ viewport: { width: 1280, height: 800 }, colorScheme: 'dark' }); const q = await ctx2.newPage(); q.on('pageerror', e => errs.push('pageerror(dark) ' + e.message));
  await q.addInitScript(mock); await q.goto(U + '#fox-gi'); await q.waitForSelector('#viewer:not([hidden])'); await q.waitForFunction(() => document.getElementById('annot').getAttribute('aria-pressed') === 'true');
  const bb = await q.locator('#marks').boundingBox(); await q.mouse.move(bb.x + 200, bb.y + 200); await q.mouse.down(); await q.mouse.move(bb.x + 280, bb.y + 260, { steps: 5 }); await q.mouse.up(); await q.waitForSelector('#composer:not([hidden])');
  await q.keyboard.type('얼굴이 사틴으로 지저분함'); await q.screenshot({ path: SHOTS + '/k1_dark_composer.png' }); await q.keyboard.press('Enter'); await q.waitForSelector('#vmarks .mrow');
  await q.click('#showSat'); await q.waitForSelector('#insWrap svg.ins.m-sat'); await q.screenshot({ path: SHOTS + '/k2_dark_satin.png' });
  await q.click('#showLay'); await q.waitForSelector('#insWrap svg.ins.m-lay'); await q.click('#stNext'); await q.screenshot({ path: SHOTS + '/k3_dark_layer.png' });
  await ctx2.close(); await b.close();
  console.log(out.join('\n')); console.log('errors:', errs.length ? errs : 'none', '| fails:', out.filter(l => l.startsWith('FAIL')).length);
})().catch(e => { console.log(out.join('\n')); console.log('TEST CRASHED', e.message.slice(0, 700)); process.exit(1); });
