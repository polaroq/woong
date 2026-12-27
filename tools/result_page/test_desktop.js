// the page, driven like a person would: desktop
// Serve the built page folder first (python3 -m http.server 8765 --bind 127.0.0.1, inside it). Screenshots go to the folder in SHOTS (default: shots/ here).
const { chromium } = require('playwright'); const mock = require('./mock_db.js');
const SHOTS = process.env.SHOTS || require('path').join(__dirname, 'shots'), U = process.env.PAGE || 'http://127.0.0.1:8765/index.html'; require('fs').mkdirSync(SHOTS, { recursive: true });
const out = []; const ok = (name, cond, extra) => { out.push((cond ? 'ok   ' : 'FAIL ') + name + (extra !== undefined ? '  [' + extra + ']' : '')); };
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 }); const p = await ctx.newPage(); const errs = [];
  p.on('pageerror', e => errs.push('pageerror ' + e.message)); p.on('console', m => { if (m.type() === 'error') errs.push('console ' + m.text()); });
  p.on('requestfailed', r => errs.push('requestfailed ' + r.url()));
  await p.addInitScript(mock);
  await p.goto(U); await p.waitForSelector('#grid .card');
  ok('56 cards', await p.locator('#grid .card').count() === 56);
  ok('list says marks are loading or none', /지적|불러오는/.test(await p.textContent('#markSum')), await p.textContent('#markSum'));
  await p.click('#grid .card[data-id="eagle-gi"]'); await p.waitForSelector('#viewer:not([hidden])');
  await p.waitForFunction(() => document.getElementById('big').naturalWidth > 0);
  const size = await p.evaluate(() => { const c = document.getElementById('canvas').getBoundingClientRect(), s = document.getElementById('stage'); return { w: c.width, h: c.height, sw: s.clientWidth, sh: s.clientHeight, scroll: s.scrollHeight > s.clientHeight + 1, bottom: s.getBoundingClientRect().bottom }; });
  ok('whole picture fits the stage and the window at 1x', !size.scroll && size.bottom <= 900, JSON.stringify(size));
  await p.waitForFunction(() => document.getElementById('annot').getAttribute('aria-pressed') === 'true', null, { timeout: 5000 });
  ok('drawing is on once the db answered', true, await p.textContent('#hint'));
  const box = await p.locator('#marks').boundingBox();
  const circle = async (fx, fy, r) => { const cx = box.x + box.width * fx, cy = box.y + box.height * fy; await p.mouse.move(cx + r, cy); await p.mouse.down(); for (let a = 0; a <= 360; a += 20) await p.mouse.move(cx + r * Math.cos(a * Math.PI / 180), cy + r * 0.8 * Math.sin(a * Math.PI / 180)); await p.mouse.up(); };
  await circle(0.5, 0.62, 40);
  await p.waitForSelector('#composer:not([hidden])');
  const comp = await p.locator('#composer').boundingBox(), mk = await p.locator('.mark.new').boundingBox();
  ok('composer opens right under the circle', comp.y >= mk.y + mk.height && comp.y - (mk.y + mk.height) < 30 && Math.abs(comp.x + comp.width / 2 - (mk.x + mk.width / 2)) < 30, JSON.stringify({ comp, mk }));
  ok('textarea has the focus', await p.evaluate(() => document.activeElement.id === 'ctext'));
  await p.screenshot({ path: SHOTS + '/d1_composer.png' });
  await p.keyboard.type('띠 매듭이 왜 타타미랑 사틴이 섞였어'); await p.keyboard.press('Enter');
  await p.waitForSelector('#vmarks .mrow'); await p.waitForSelector('#composer', { state: 'hidden' });
  ok('saved: one row, one circle with badge 1', await p.locator('#vmarks .mrow').count() === 1 && (await p.textContent('.mark .badge')) === '1', await p.textContent('#vmarks .mrow'));
  const doc = await p.evaluate(() => [...window.__store.values()][0]);
  ok('document holds what Claude needs', doc.pic === 'eagle-gi' && doc.name === 'eagle_gi' && doc.view === 'st' && doc.run === '81' && Math.abs(doc.cx - 0.5) < 0.02 && Math.abs(doc.cy - 0.62) < 0.02 && doc.rx > 0 && doc.ry > 0 && typeof doc.at === 'number', JSON.stringify(doc));
  await circle(0.3, 0.3, 30); await p.waitForSelector('#composer:not([hidden])'); await p.click('#csave');           // a circle without words
  await p.waitForFunction(() => document.querySelectorAll('#vmarks .mrow').length === 2);
  ok('a circle without a comment is kept', /표시만/.test(await p.textContent('#vmarks .mrow:nth-child(2) .mtext')));
  await circle(0.7, 0.3, 30); await p.waitForSelector('#composer:not([hidden])'); await p.keyboard.type('세 번째'); await circle(0.7, 0.8, 30);   // drawing the next one while a comment is open keeps the open one
  await p.waitForFunction(() => document.querySelectorAll('#vmarks .mrow').length === 3);
  ok('drawing the next circle saves the open comment', /세 번째/.test(await p.textContent('#vmarks .mrow:nth-child(3) .mtext')));
  await p.click('#ccancel'); await p.waitForSelector('#composer', { state: 'hidden' });
  ok('cancel drops the new circle', await p.locator('.mark').count() === 3 && await p.locator('#vmarks .mrow').count() === 3);
  await p.click('#vmarks .mrow:nth-child(1) [data-act="edit"]'); await p.waitForSelector('#composer:not([hidden])');
  ok('edit opens with the text', (await p.inputValue('#ctext')) === '띠 매듭이 왜 타타미랑 사틴이 섞였어');
  await p.fill('#ctext', '띠 매듭: 한 객체인데 섞임'); await p.click('#csave'); await p.waitForFunction(() => /한 객체인데/.test(document.querySelector('#vmarks .mrow .mtext').textContent));
  ok('edit saved', true);
  await p.click('#vmarks .mrow:nth-child(2) [data-act="del"]'); ok('delete asks once more', (await p.textContent('#vmarks .mrow:nth-child(2) [data-act="del"]')) === '정말 지우기');
  await p.click('#vmarks .mrow:nth-child(2) [data-act="del"]'); await p.waitForFunction(() => document.querySelectorAll('#vmarks .mrow').length === 2);
  ok('deleted', await p.locator('.mark').count() === 2);
  await p.click('#noteAll'); await p.waitForSelector('#composer:not([hidden])'); await p.keyboard.type('전체적으로 선이 지저분함'); await p.keyboard.press('Enter');
  await p.waitForFunction(() => document.querySelectorAll('#vmarks .mrow').length === 3);
  ok('note on the whole picture', /그림 전체/.test(await p.textContent('#vmarks .mrow:nth-child(3) .mwhere')) && await p.locator('.mark').count() === 2);
  // views
  await p.click('#showWas'); await p.waitForFunction(() => document.getElementById('big').getAttribute('src') === 'was/eagle-gi.jpg' && document.getElementById('big').complete);
  ok('circles stay on the other views', await p.locator('.mark.other').count() === 2);
  await p.click('#showOr'); await p.waitForFunction(() => document.getElementById('big').getAttribute('src') === 'org/eagle-gi.jpg');
  await p.click('#showLay'); await p.waitForSelector('#insWrap svg.ins.m-lay');
  const lay = await p.evaluate(() => ({ groups: document.querySelectorAll('#insWrap g.t').length, rows: document.querySelectorAll('#layList .lrow').length, stops: document.querySelectorAll('#layList .lstop').length, label: document.getElementById('stLabel').textContent, c: getComputedStyle(document.querySelector('#insWrap g.t .fb')).fill, bigHidden: document.getElementById('big').hidden, legend: document.querySelectorAll('#legend li').length, note: document.getElementById('legendNote').textContent }));
  ok('layer view: drawing in the page, 31 layers listed', lay.rows === 31 && lay.groups > 31 && lay.bigHidden && lay.legend === 4, JSON.stringify(lay));
  await p.screenshot({ path: SHOTS + '/d2_layers_all.png' });
  await p.click('#stNext'); await p.click('#stNext');
  const st2 = await p.evaluate(() => ({ label: document.getElementById('stLabel').textContent, cur: document.querySelectorAll('#insWrap g.t.cur').length, later: document.querySelectorAll('#insWrap g.t.later').length, past: document.querySelectorAll('#insWrap g.t.past').length, sel: document.querySelector('#layList .lrow.sel').textContent, range: document.getElementById('stRange').value }));
  ok('stepping: layer 2 shown, later ones hidden', st2.cur >= 1 && st2.later > 0 && st2.past >= 1 && st2.range === '2' && /^2 \/ 31/.test(st2.label), JSON.stringify(st2));
  await p.click('#layList .lrow[data-n="11"]'); await p.screenshot({ path: SHOTS + '/d3_layer11.png' });
  ok('layer view: picture still inside the window', await p.evaluate(() => document.getElementById('stage').getBoundingClientRect().bottom <= innerHeight && document.getElementById('stage').scrollHeight <= document.getElementById('stage').clientHeight + 1));
  ok('picking a layer from the list', /^11 \/ 31/.test(await p.textContent('#stLabel')), await p.textContent('#stLabel'));
  await p.click('#annot'); ok('drawing off', await p.getAttribute('#annot', 'aria-pressed') === 'false');
  await p.mouse.click(box.x + box.width * 0.3, box.y + box.height * 0.55);           // tap a thing on the picture
  ok('tapping the picture picks the layer there', !/^11 \//.test(await p.textContent('#stLabel')), await p.textContent('#stLabel'));
  await p.click('.mark[data-id]', { force: true }); ok('a circle can be picked when drawing is off', await p.locator('#vmarks .mrow.sel').count() === 1);
  await p.click('#annot'); await p.click('#stAll');
  await p.click('#showOv'); await p.waitForSelector('#insWrap svg.ins.m-ov'); await p.screenshot({ path: SHOTS + '/d4_overlap.png' });
  ok('overlap view with numbers', /4,457 mm²/.test(await p.textContent('#legend')) && await p.locator('#stepper').isHidden(), (await p.textContent('#legend')).slice(0, 120));
  await p.click('#showSat'); await p.waitForSelector('#insWrap svg.ins.m-sat'); await p.screenshot({ path: SHOTS + '/d5_satin.png' });
  ok('satin view with numbers', /맞닿기만 한 끝 10곳/.test(await p.textContent('#legend')) && /토막 사틴 2줄/.test(await p.textContent('#legend')));
  await p.click('#zoom'); const z2 = await p.evaluate(() => document.getElementById('canvas').getBoundingClientRect().width); await p.click('#zoom'); const z4 = await p.evaluate(() => document.getElementById('canvas').getBoundingClientRect().width);
  ok('zoom 2x and 4x', Math.abs(z2 / size.w - 2) < 0.02 && Math.abs(z4 / size.w - 4) < 0.02, [size.w, z2, z4].join(' '));
  await p.screenshot({ path: SHOTS + '/d6_satin_4x.png' });
  // a circle drawn while zoomed lands where it was drawn
  const sb = await p.locator('#stage').boundingBox(); await p.mouse.move(sb.x + 300, sb.y + 300); await p.mouse.down(); await p.mouse.move(sb.x + 380, sb.y + 360, { steps: 5 }); await p.mouse.up();
  await p.waitForSelector('#composer:not([hidden])'); const c4 = await p.locator('#composer').boundingBox(), m4 = await p.locator('.mark.new').boundingBox();
  ok('zoomed: circle where drawn, composer on screen', Math.abs(m4.x - (sb.x + 300)) < 4 && Math.abs(m4.y - (sb.y + 300)) < 4 && c4.x >= sb.x && c4.x + c4.width <= sb.x + sb.width + 1 && c4.y >= sb.y && c4.y + c4.height <= sb.y + sb.height + 1, JSON.stringify({ m4, c4, sb }));
  await p.keyboard.type('사틴 경로 보기에서 확대하고 적음'); await p.keyboard.press('Enter'); await p.waitForFunction(() => document.querySelectorAll('#vmarks .mrow').length === 4);
  ok('mark from the satin view says so', /사틴 경로 보기에서/.test(await p.textContent('#vmarks .mrow:nth-child(4) .mwhere')));
  await p.click('#zoom');
  // the next picture keeps the view
  await p.click('#next'); await p.waitForFunction(() => document.getElementById('vname').textContent !== 'eagle_gi'); await p.waitForFunction(() => document.querySelector('#insWrap svg.ins.m-sat') && !document.getElementById('insMsg').textContent);
  ok('next picture: the drawing is the new picture\'s', await p.evaluate(() => { const v = document.querySelector('#insWrap svg.ins').getAttribute('viewBox'); return v !== '0 0 162.4 200'; }), await p.evaluate(() => document.querySelector('#insWrap svg.ins').getAttribute('viewBox')));
  ok('next picture: same view, its own drawing, no marks', await p.locator('.mark').count() === 0 && await p.locator('#vmarks .mrow').count() === 0, await p.evaluate(() => location.hash + ' ' + document.getElementById('vname').textContent));
  await p.click('#back'); await p.waitForSelector('#list:not([hidden])');
  ok('list shows what was marked', /지적 4/.test(await p.textContent('#grid .card[data-id="eagle-gi"]')) && /지적한 그림 1/.test(await p.textContent('#filters')) && /그림 1장에 지적 4개/.test(await p.textContent('#markSum')), await p.textContent('#markSum'));
  await p.click('#filters [data-f="marked"]'); ok('filter: marked pictures', await p.locator('#grid .card').count() === 1);
  await p.screenshot({ path: SHOTS + '/d7_list.png' });
  ok('subscribed once', await p.evaluate(() => window.__subs) === 1);
  // a write that fails
  await p.click('#grid .card'); await p.waitForSelector('#viewer:not([hidden])'); await p.click('#showSt'); await p.evaluate(() => { window.__failWrites = true; });
  const bx = await p.locator('#marks').boundingBox(); await p.mouse.move(bx.x + 100, bx.y + 100); await p.mouse.down(); await p.mouse.move(bx.x + 160, bx.y + 150, { steps: 4 }); await p.mouse.up();
  await p.waitForSelector('#composer:not([hidden])'); await p.keyboard.type('저장 실패 시험'); await p.click('#csave'); await p.waitForSelector('#cerr:not([hidden])');
  ok('failed save: composer stays with the text and says so', (await p.inputValue('#ctext')) === '저장 실패 시험', await p.textContent('#cerr'));
  await p.evaluate(() => { window.__failWrites = false; }); await p.click('#csave'); await p.waitForFunction(() => document.querySelectorAll('#vmarks .mrow').length === 5);
  ok('saving again works', true);
  // reload at a picture's address
  await p.goto(U + '#fox-gi'); await p.waitForSelector('#viewer:not([hidden])'); ok('address of one picture opens it', (await p.textContent('#vname')) === 'fox_gi');
  await ctx.close();
  // no database: the views work, drawing says why not
  const ctx2 = await b.newContext({ viewport: { width: 1280, height: 900 } }); const q = await ctx2.newPage(); q.on('pageerror', e => errs.push('pageerror(nodb) ' + e.message));
  await q.addInitScript(() => { window.__noDb = true; }); await q.addInitScript(mock); await q.goto(U + '#flash-18'); await q.waitForSelector('#viewer:not([hidden])');
  await q.waitForFunction(() => /저장할 수 없습니다/.test(document.getElementById('hint').textContent), null, { timeout: 8000 });
  ok('no db: says it cannot save, button off', await q.isDisabled('#annot') && await q.isDisabled('#noteAll'));
  await q.click('#showLay'); await q.waitForSelector('#insWrap svg.ins.m-lay'); ok('no db: views still work', await q.locator('#layList .lrow').count() === 2);
  await q.route('**/lay/sheet-06.svg', r => r.abort()); await q.goto(U + '#sheet-06'); await q.waitForSelector('#viewer:not([hidden])'); await q.click('#showOv');
  await q.waitForFunction(() => /불러오지 못했습니다/.test(document.getElementById('insMsg').textContent)); ok('drawing that cannot be fetched: a message', true);
  await ctx2.close(); await b.close();
  console.log(out.join('\n')); console.log('errors:', errs.filter(e => !/sheet-06\.svg|Failed to load resource/.test(e)).length ? errs : 'none', '| fails:', out.filter(l => l.startsWith('FAIL')).length);
})().catch(e => { console.log(out.join('\n')); console.log('TEST CRASHED', e.message.slice(0, 600)); process.exit(1); });
