const KEYS = [['mixed','질감 섞임 mm²'],['holes','구멍'],['butted','맞닿은 끝'],['stubs','토막 사틴'],['left_out','안 박은 조각']];
const PIC = {'one-fill':'단색 그림 → 전체 타타미', 'one-satin':'단색 그림 → 전체 사틴', 'multi':'일러스트 → 색 면은 타타미, 선은 사틴'};
// six views of one picture, all in one frame: three pictures (dir) and three ways to look at its inspection drawing (cls)
const VIEWS = {st:{t:'지금', dir:'img/', what:' 지금 결과'}, was:{t:'지난번', dir:'was/', what:' 지난번 결과'}, or:{t:'원본', dir:'org/', what:' 원본'},
               lay:{t:'레이어', cls:'m-lay'}, ov:{t:'겹침', cls:'m-ov'}, sat:{t:'사틴 경로', cls:'m-sat'}};
const VERDICT = {worse:'나빠짐', mixed:'섞임', better:'좋아짐', same:'변화 없음'};
const FLAG = {'too many trims':'실 끊기가 많음','more colour stops than the colours need':'색 바꿈이 필요 이상','too dense for its size':'크기에 비해 너무 촘촘함'};
const RUN = '81';                                   // the results the marks were drawn on
const HEX = /^#[0-9a-f]{6}$/i;
const $ = id => document.getElementById(id);
let filter = 'all', show = 'st', zoom = 1, cur = null;
// marks: circles the viewer drew on a picture, each with a comment. They live in the artifact's database: collection "marks",
// one document a mark {pic, name, view, cx, cy, rx, ry (fractions of the picture), text, at, run} or {…, whole: true} for a note on the whole picture
let annot = true, hideMarks = false, db = null, marks = [], unsaved = [], marksState = 'loading', pending = null, saving = false, selected = null;
// the inspection drawing of the picture on screen (lay/<id>.svg, put into the page so its layers can be stepped through)
const insCache = new Map(); let ins = null, insFor = null, insMsg = '', insMeta = {}, layers = [], groups = [], step = 0;
const esc = s => String(s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const fmt = n => Number(n).toLocaleString('ko-KR');
const num01 = v => Math.min(1, Math.max(0, Number(v) || 0));
const coarse = () => { try { return matchMedia('(pointer: coarse)').matches; } catch (e) { return false; } };
const marksOf = id => marks.filter(m => m.pic === id).sort((a, b) => (Number(a.at) || 0) - (Number(b.at) || 0));
const countOf = id => marks.reduce((s, m) => s + (m.pic === id ? 1 : 0), 0);
const canWrite = () => !!db && marksState !== 'off';
const shown = () => ROWS.filter(r => filter === 'all' || (filter === 'marked' ? countOf(r.id) > 0 : r.v === filter));
function delta(a, b){ const c = b > a ? 'up' : b < a ? 'down' : ''; return `<span class="num">${fmt(a)}</span> → <span class="num ${c}">${fmt(b)}</span>`; }
function stateText(){
  return marksState === 'off' ? '지금은 지적을 저장할 수 없습니다. claude.ai에 로그인한 상태로 이 페이지를 다시 열어 주세요.'
    : marksState === 'loading' ? '적어 둔 지적을 불러오는 중입니다.'
    : marksState === 'late' ? '적어 둔 지적을 아직 불러오지 못했습니다. 연결되면 나타납니다.' : '';
}

function drawList(){
  $('totals').innerHTML = KEYS.map(([k, t]) => { const a = ROWS.reduce((s, r) => s + r.was[k], 0), b = ROWS.reduce((s, r) => s + r.now[k], 0); return `<div class="tot"><b>${t} 합계</b>${delta(a, b)}</div>`; }).join('');
  const n = v => ROWS.filter(r => r.v === v).length, pics = ROWS.filter(r => countOf(r.id) > 0).length;
  if (filter === 'marked' && !pics) filter = 'all';
  const chips = [['all','전체 ' + ROWS.length],['better','좋아짐 ' + n('better')],['mixed','섞임 ' + n('mixed')],['worse','나빠짐 ' + n('worse')],['same','변화 없음 ' + n('same')]];
  if (pics) chips.push(['marked','지적한 그림 ' + pics]);
  $('filters').innerHTML = chips.map(([v, t]) => `<button class="chip" data-f="${v}" aria-pressed="${filter === v}">${t}</button>`).join('');
  $('markSum').textContent = stateText() || (marks.length ? `지금까지 그림 ${pics}장에 지적 ${marks.length}개를 적었습니다. 다 적은 뒤 채팅에서 알려 주시면 Claude가 한꺼번에 읽습니다.` : '아직 적은 지적이 없습니다. 그림을 눌러 들어가서 그림 위에 동그라미를 치면 바로 코멘트를 적을 수 있습니다.');
  $('grid').innerHTML = shown().map(r => { const c = countOf(r.id); return `<button class="card ${r.v}" data-id="${r.id}"><img loading="lazy" src="th/${r.id}.jpg" alt="${esc(r.name)} 땀 결과"><span class="cap"><span class="nm">${esc(r.name)}</span><span class="tag"><span class="dot"></span><b>${VERDICT[r.v]}</b></span><span class="tag">${r.kind} · ${r.mm[0]}×${r.mm[1]} mm${r.plan ? ' · 지시서' : ''}</span><span class="tag">${PIC[r.pic].split(' → ')[1]}</span>${c ? `<span class="tag mk"><b>지적 ${c}</b></span>` : ''}</span></button>`; }).join('');
}
function fit(){                                     // the whole picture on screen at 1x, under what stands above it, where the window is tall enough for that; the zoom multiplies it
  if (!cur) return;
  const s = $('stage'), cv = $('canvas'), main = s.parentElement, view = main.parentElement;
  const top = view.getBoundingClientRect().top + scrollY + s.getBoundingClientRect().top - main.getBoundingClientRect().top;      // where the stage starts on the page (the column it is in may be stuck to the top of the window)
  const tall = innerHeight >= 600 ? Math.max(300, innerHeight - top - 14) : Infinity;
  s.style.maxHeight = tall === Infinity ? '' : tall + 'px';
  const base = Math.max(120, Math.min(s.clientWidth, Math.floor((tall - 2) * cur.ar))), w = Math.round(base * zoom);
  cv.style.width = w + 'px'; cv.style.height = Math.round(w / cur.ar) + 'px';
}
function drawViewer(){
  const list = shown().some(r => r.id === cur.id) ? shown() : ROWS, i = list.findIndex(r => r.id === cur.id), r = cur, v = VIEWS[show];
  $('pos').textContent = `${i + 1} / ${list.length}`; $('prev').disabled = i <= 0; $('next').disabled = i >= list.length - 1;
  $('prev').onclick = () => go(list[i - 1].id); $('next').onclick = () => go(list[i + 1].id);
  const big = $('big'); big.hidden = !v.dir;
  if (v.dir) { const src = v.dir + r.id + '.jpg'; if (big.getAttribute('src') !== src) big.src = src; big.alt = r.name + v.what; }
  document.querySelectorAll('#views [data-v]').forEach(b => b.setAttribute('aria-pressed', b.dataset.v === show));
  $('zoom').textContent = `확대 ${zoom}배`;
  $('vname').textContent = r.name; $('vmeta').textContent = `${r.kind} · ${r.mm[0]}×${r.mm[1]} mm` + (r.plan ? ' · 지시서로 돌림' : ' · 지시서 없이 돌림') + ' · ' + PIC[r.pic];
  $('vtag').className = 'tag ' + r.v; $('vtag').innerHTML = `<span class="dot"></span><b>${VERDICT[r.v]}</b>`;
  $('vcmp').innerHTML = '<tr><th>항목</th><th>지난번 → 지금</th></tr>' + KEYS.map(([k, t]) => `<tr><td>${t}</td><td>${delta(r.was[k], r.now[k])}</td></tr>`).join('');
  $('vnum').innerHTML = [['땀 수', fmt(r.st)], ['실 끊기', fmt(r.trims)], ['색 바꿈', fmt(r.stops)], ['구멍 넓이', r.hole_mm2[0] + ' → ' + r.hole_mm2[1] + ' mm²'], ['박는 시간(예상)', r.mins + ' 분']].map(([a, b]) => `<tr><td>${a}</td><td class="num">${b}</td></tr>`).join('');
  const w = r.flags.map(f => FLAG[f] || f); if (r.again) w.push(`구멍이 생겨 프로그램이 스스로 다시 만든 물건 ${r.again}개`); if (r.blunt) w.push(`사틴 끝 모서리가 실 한 올만큼 뭉툭한 곳 ${r.blunt}개`);
  $('vwarnBox').hidden = !w.length; $('vwarn').innerHTML = w.map(x => `<li>${esc(x)}</li>`).join('');
  drawIns(); drawMarkTools(); fit(); placeComposer();
}

// ---- the inspection drawing: layers, overlaps, satin paths
function loadIns(id){
  if (!insCache.has(id)) {
    const p = fetch('lay/' + id + '.svg').then(r => { if (!r.ok) throw new Error('http ' + r.status); return r.text(); })
      .then(t => { const el = new DOMParser().parseFromString(t, 'image/svg+xml').documentElement; if (!el || el.localName !== 'svg') throw new Error('not a drawing'); return el; });
    p.catch(() => insCache.delete(id)); insCache.set(id, p);
    if (insCache.size > 4) insCache.delete(insCache.keys().next().value);
  }
  return insCache.get(id);
}
function drawIns(){
  const v = VIEWS[show], wrap = $('insWrap'); wrap.hidden = !v.cls;
  if (v.cls && insFor !== cur.id) {
    const id = cur.id; insFor = id; ins = null; insMeta = {}; layers = []; groups = []; step = 0; wrap.textContent = ''; insMsg = '그림을 불러오는 중입니다.';
    loadIns(id).then(el => {
      if (insFor !== id) return;
      ins = document.importNode(el, true); insMsg = '';
      try { insMeta = JSON.parse(ins.getAttribute('data-meta') || '{}') || {}; } catch (e) { insMeta = {}; }
      layers = Array.isArray(insMeta.layers) ? insMeta.layers : []; groups = Array.from(ins.querySelectorAll('g.t'));
      groups.forEach(g => { const L = layers[Number(g.dataset.n) - 1] || {}; if (HEX.test(L.colour || '')) g.style.setProperty('--c', L.colour); if (HEX.test(L.pale || '')) g.style.setProperty('--p', L.pale); });
      ins.querySelectorAll('g.s').forEach(g => { if (HEX.test(g.dataset.k || '')) g.style.setProperty('--k', g.dataset.k); });
      wrap.textContent = ''; wrap.appendChild(ins); buildLayerList(); applyIns();
    }).catch(() => { if (insFor !== id) return; insFor = null; insMsg = '이 보기를 불러오지 못했습니다. 다른 보기를 눌렀다가 다시 눌러 주세요.'; applyIns(); });
  }
  applyIns();
}
function swatch(colour){ const s = document.createElement('span'); s.className = 'swatch'; s.style.background = HEX.test(colour || '') ? colour : 'transparent'; return s; }
function applyIns(){
  const v = VIEWS[show], lay = show === 'lay' && !!ins;
  $('insMsg').textContent = v.cls ? insMsg : ''; $('insMsg').hidden = !v.cls || !insMsg;
  const stepperWas = $('stepper').hidden;
  $('stepper').hidden = !lay; $('layPanel').hidden = !lay; $('legendPanel').hidden = !v.cls || !ins;
  if (stepperWas !== !lay) { fit(); placeComposer(); }
  if (!v.cls || !ins) return;
  ins.setAttribute('class', 'ins ' + v.cls);
  const n = layers.length; if (step > n || step < 0) step = 0;
  const on = show === 'lay' && step > 0;
  groups.forEach(g => { const k = Number(g.dataset.n); g.classList.toggle('past', on && k < step); g.classList.toggle('cur', on && k === step); g.classList.toggle('later', on && k > step); });
  if (lay) {
    const rg = $('stRange'); rg.max = String(Math.max(n, 1)); rg.value = String(step || n); $('stPrev').disabled = step === 1; $('stNext').disabled = step === n; $('stAll').setAttribute('aria-pressed', step === 0);
    const lab = $('stLabel'); lab.textContent = '';
    if (!step) lab.append(`전체 ${n}층을 다 박은 모습입니다. ◀ ▶ 나 막대로 밑에서부터 한 층씩 볼 수 있습니다.`);
    else {
      const L = layers[step - 1], b = document.createElement('b'), sm = document.createElement('small');
      b.textContent = `${step} / ${n}`; sm.textContent = [L.made, L.why ? '이유: ' + L.why : ''].filter(Boolean).join(' · ');
      lab.append(b, ' ', swatch(L.colour), ` ${L.stop}번 실 ${L.cname || ''} · ${L.label || ''}`, sm);
    }
    const box = $('layList'); box.querySelectorAll('.lrow').forEach(b => { const s = Number(b.dataset.n) === step; b.classList.toggle('sel', s); if (s && (b.offsetTop < box.scrollTop || b.offsetTop + b.offsetHeight > box.scrollTop + box.clientHeight)) box.scrollTop = b.offsetTop - box.clientHeight / 2; });
  }
  drawLegend();
}
function buildLayerList(){
  const box = $('layList'); box.textContent = ''; let stop = null;
  layers.forEach((L, i) => {
    if (L.stop !== stop) { stop = L.stop; const h = document.createElement('li'); h.className = 'lstop'; h.textContent = `${L.stop}번 실 · ${L.cname || ''}`; box.appendChild(h); }
    const li = document.createElement('li'), b = document.createElement('button'), n = document.createElement('span'), t = document.createElement('span'), m = document.createElement('small');
    b.type = 'button'; b.className = 'lrow'; b.dataset.n = String(i + 1); n.className = 'num ln'; n.textContent = String(i + 1); t.className = 'lt'; t.textContent = L.label || ''; m.textContent = L.made || '';
    t.appendChild(m); b.append(n, swatch(L.colour), t); li.appendChild(b); box.appendChild(li);
  });
}
function drawLegend(){
  const box = $('legend'), note = $('legendNote'); box.textContent = ''; note.textContent = ''; if (!ins) return;
  const m = insMeta, o = m.overlap_mm2 || {}, u = m.unsewn || {}, mm = v => fmt(Math.round(Number(v) || 0)) + ' mm²', c = v => fmt(Number(v) || 0);
  const rows = show === 'lay' ? [['hat', '빗금: 타타미의 결 방향'], ['rung', '촘촘한 가로줄: 사틴 땀이 놓이는 방향'], ['runl', '가는 선: 러닝'], ['curl', '하늘색 테두리: 지금 보는 층. 먼저 박은 층은 흐리게 보입니다']]
    : show === 'ov' ? [['sf', `초록: 타타미 위에 사틴이 올라간 곳 (${mm(o.sf)})`], ['ff', `파랑: 타타미끼리 겹친 곳 (${mm(o.ff)})`], ['ss', `주황: 사틴끼리 겹친 곳 (${mm(o.ss)})`], ['x3', `빨강: 세 겹 이상 (${mm(o.x3)})`],
        ['hole', `자주색 동그라미: 안 덮인 자리(구멍) ${c(m.holes)}곳`], ['cring', `자주색 점선 동그라미: 끝이 뭉툭한 곳 ${c(m.blunt)}곳`], ['edge', '가는 선: 조각마다의 가장자리. 밑에 깔린 조각이 어디까지 들어갔는지 보입니다']]
    : [['cols', '색 띠: 사틴 한 줄씩. 서로 구분하려고 칠한 색이고 실 색이 아닙니다'], ['rung', '띠 안의 가로줄: 땀이 놓이는 방향'], ['arrow', '검은 선과 화살표: 박아 가는 방향'], ['numb', '숫자: 사틴을 박는 순서'],
        ['ok', '흰 점: 다른 사틴과 겹쳐 이은 끝'], ['bt', `빨간 점과 동그라미: 겹침 없이 맞닿기만 한 끝 ${c(m.butted)}곳`], ['stub', `빨간 점선 테두리: 토막 사틴 ${c(m.stubs)}줄`],
        ['runl2', `초록 선: 러닝 ${c(m.runs)}개`], ['tv', `초록 점선: 다음 조각으로 밑을 지나가는 이동 ${c(m.moves)}번`], ['trim', `빨간 점선: 실을 끊고 건너가는 이동 ${c(m.trims)}번`], ['pale', '연한 면과 빗금: 타타미와 결 방향']];
  rows.forEach(([cls, text]) => { const li = document.createElement('li'), bx = document.createElement('span'), sw = document.createElement('span'); bx.className = 'swb'; sw.className = 'sw ' + cls; bx.appendChild(sw); li.append(bx, text); box.appendChild(li); });
  note.textContent = show === 'lay' ? `층 ${layers.length}개 · 타타미 ${c(m.fills)}개 · 사틴 ${c(m.satins)}줄 · 러닝 ${c(m.runs)}개` + '. 같은 실, 같은 이름의 조각들을 한 층으로 묶었고, 나중에 박는 것이 위에 그려집니다.' + (u.under ? ` 같은 색 바탕 타타미가 밑으로 지나가서 따로 박지 않은 조각 ${c(u.under)}개.` : '') + (u.tiny ? ` 한 땀보다 작아서 뺀 점 ${c(u.tiny)}개.` : '') + (u.other ? ` 그 밖에 박지 않은 것 ${c(u.other)}개.` : '') + ' 동그라미 치기를 끄면 그림을 눌러 그 자리의 층을 고를 수 있습니다.'
    : show === 'ov' ? '프로그램이 설계한 모양 기준입니다. 실이 당겨지는 만큼 넓혀 주는 보정은 여기에 들어 있지 않습니다.' : '확대하면 숫자와 화살표가 잘 보입니다. 설계한 모양 기준이고 기계로 박아 본 것은 아닙니다.';
}
function setStep(k, reveal){
  step = Math.max(0, Math.min(layers.length, Number(k) || 0)); applyIns();
  if (!reveal || !step || zoom === 1) return;
  let x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
  groups.forEach(g => { if (Number(g.dataset.n) !== step) return; const r = g.getBoundingClientRect(); if (!r.width && !r.height) return; x0 = Math.min(x0, r.left); y0 = Math.min(y0, r.top); x1 = Math.max(x1, r.right); y1 = Math.max(y1, r.bottom); });
  const s = $('stage'), q = s.getBoundingClientRect();
  if (x1 > x0 && (x1 < q.left || x0 > q.right || y1 < q.top || y0 > q.bottom)) s.scrollBy((x0 + x1) / 2 - q.left - q.width / 2, (y0 + y1) / 2 - q.top - q.height / 2);
}
$('stPrev').onclick = () => setStep(step ? Math.max(1, step - 1) : layers.length, true);
$('stNext').onclick = () => setStep(step ? step + 1 : 1, true);
$('stAll').onclick = () => setStep(0);
$('stRange').addEventListener('input', e => setStep(e.target.value));
$('layList').addEventListener('click', e => { const b = e.target.closest('.lrow'); if (b) setStep(b.dataset.n, true); });
$('insWrap').addEventListener('click', e => { const g = e.target.closest ? e.target.closest('g.t') : null; if (g && show === 'lay') setStep(g.dataset.n); });

// ---- marks: what is drawn over the picture and listed beside it
function drawMarkTools(){
  if (!cur) return;
  const on = annot && canWrite();
  $('annot').setAttribute('aria-pressed', on); $('annot').disabled = !canWrite(); $('marks').classList.toggle('on', on); $('noteAll').disabled = !canWrite();
  $('marks').classList.toggle('hide', hideMarks); $('hideMarks').setAttribute('aria-pressed', hideMarks); $('hideMarks').textContent = hideMarks ? '표시 다시 보기' : '표시 가리기';
  $('hint').textContent = stateText() || (on ? (coarse() ? '그림 위에 손가락으로 동그라미를 그리면 바로 코멘트를 적을 수 있습니다. 그림을 옮길 때는 손가락 두 개로 끕니다.' : '그림 위에서 끌어 동그라미를 그리면 바로 코멘트를 적을 수 있습니다.')
    : '동그라미 치기를 켜면 그림 위에 표시하고 코멘트를 적을 수 있습니다.');
  $('ckey').hidden = coarse();
  if (pending && !pending.id) $('cnum').textContent = marksOf(pending.pic).length + 1;
  drawMarks(); drawMarkList();
}
function markEl(m, n, cls){
  const el = document.createElement('div'), cx = num01(m.cx), cy = num01(m.cy), rx = num01(m.rx), ry = num01(m.ry);
  el.className = 'mark' + cls; if (m.id) el.dataset.id = m.id;
  el.style.left = ((cx - rx) * 100) + '%'; el.style.top = ((cy - ry) * 100) + '%'; el.style.width = (rx * 200) + '%'; el.style.height = (ry * 200) + '%';
  const b = document.createElement('span'); b.className = 'badge'; b.textContent = n; el.appendChild(b); return el;
}
function drawMarks(){
  const box = $('marks'); box.querySelectorAll('.mark').forEach(e => e.remove()); if (!cur) return;
  const list = marksOf(cur.id);                     // every view shows one frame, so a circle stays in its place from view to view
  list.forEach((m, i) => { if (!m.whole && m.cx !== undefined) box.appendChild(markEl(m, i + 1, (m.id === selected ? ' sel' : '') + (m.view !== show ? ' other' : ''))); });
  if (pending && !pending.id && !pending.whole && pending.pic === cur.id) box.appendChild(markEl(pending, list.length + 1, ' new'));
}
function actBtn(label, act){ const b = document.createElement('button'); b.type = 'button'; b.className = 'lnk'; b.dataset.act = act; b.textContent = label; return b; }
function rowEl(m, n, failedAt){
  const li = document.createElement('li'), failed = failedAt !== undefined; li.className = 'mrow' + (m.id && m.id === selected ? ' sel' : '') + (failed ? ' failed' : '');
  if (m.id) li.dataset.id = m.id; if (failed) li.dataset.u = failedAt;
  const head = document.createElement('button'); head.type = 'button'; head.className = 'mhead'; head.dataset.act = 'go';
  const b = document.createElement('span'); b.className = 'badge'; b.textContent = n;
  const where = document.createElement('span'); where.className = 'mwhere'; where.textContent = failed ? '저장 안 됨' : m.whole ? '그림 전체' : ((VIEWS[m.view] || {}).t || '') + ' 보기에서';
  head.append(b, where);
  const t = document.createElement('p'); t.className = 'mtext'; t.textContent = String(m.text || '') || '(코멘트 없이 표시만)';
  li.append(head, t);
  if (m.reply) { const r = document.createElement('p'); r.className = 'mreply'; r.textContent = 'Claude: ' + String(m.reply); li.appendChild(r); }
  const act = document.createElement('span'); act.className = 'mact';
  if (failed) act.append(actBtn('다시 저장', 'retry'), actBtn('버리기', 'drop')); else act.append(actBtn('고치기', 'edit'), actBtn('지우기', 'del'));
  li.appendChild(act); return li;
}
function drawMarkList(){
  const ol = $('vmarks'); ol.textContent = ''; if (!cur) return;
  const list = marksOf(cur.id), lost = unsaved.map((m, i) => [m, i]).filter(([m]) => m.pic === cur.id);
  $('vmarkN').textContent = list.length ? list.length + '개' : ''; $('hideMarks').hidden = !list.length;
  list.forEach((m, i) => ol.appendChild(rowEl(m, i + 1)));
  lost.forEach(([m, i]) => ol.appendChild(rowEl(m, '!', i)));
  $('vmarkEmpty').hidden = list.length + lost.length > 0;
}
function refreshMarks(){ if (cur) drawMarkTools(); else drawList(); }

// ---- writing a mark
function write(p){
  const r4 = v => Math.round(num01(v) * 10000) / 10000;
  if (p.id) return db.doc('marks/' + p.id).update({text: p.text, edited: Date.now()});
  const d = {pic: p.pic, name: p.name, view: p.view, text: p.text, at: p.at, run: RUN};
  if (p.whole) d.whole = true; else Object.assign(d, {cx: r4(p.cx), cy: r4(p.cy), rx: r4(p.rx), ry: r4(p.ry)});
  if (p.layer) d.layer = p.layer;
  return db.collection('marks').add(d);
}
function placeComposer(){                           // under the circle (over it if there is no room below), inside the part of the picture that is on screen
  const c = $('composer'); if (c.hidden || !pending) return;
  const cv = $('canvas'), cr = cv.getBoundingClientRect(), sr = $('stage').getBoundingClientRect(), W = cr.width, H = cr.height, w = c.offsetWidth, h = c.offsetHeight;
  let x0 = Math.max(cr.left, sr.left, 0) - cr.left, x1 = Math.min(cr.right, sr.right, innerWidth) - cr.left, y0 = Math.max(cr.top, sr.top, 0) - cr.top, y1 = Math.min(cr.bottom, sr.bottom, innerHeight) - cr.top;
  if (x1 - x0 < w + 8) { x0 = 0; x1 = Math.max(W, w + 8); } if (y1 - y0 < h + 8) { y0 = Math.max(0, Math.min(y0, H - h - 8)); y1 = Math.max(H, y0 + h + 8); }
  let x = x0 + 8, y = y0 + 8;
  if (!pending.whole && pending.cx !== undefined) {
    const top = (pending.cy - pending.ry) * H, bot = (pending.cy + pending.ry) * H;
    x = pending.cx * W - w / 2; y = bot + 10; if (y + h > y1 - 4 && top - h - 10 >= y0 + 4) y = top - h - 10;
  }
  c.style.left = Math.round(Math.max(x0 + 4, Math.min(x, x1 - w - 4))) + 'px'; c.style.top = Math.round(Math.max(y0 + 4, Math.min(y, y1 - h - 4))) + 'px';
}
function openComposer(p){
  pending = p; selected = p.id || null; $('composer').hidden = false; $('ctext').value = p.text || ''; $('cerr').hidden = true;
  $('cnum').textContent = p.id ? marksOf(p.pic).findIndex(m => m.id === p.id) + 1 : marksOf(p.pic).length + 1;
  $('cwhere').textContent = p.id ? '지적 고치기' : p.whole ? '그림 전체에 한마디' : '새 지적';
  drawMarks(); drawMarkList(); placeComposer(); $('ctext').focus({preventScroll: !coarse()});
}
function closeComposer(){ pending = null; $('composer').hidden = true; $('ctext').value = ''; $('ctext').blur(); drawMarks(); drawMarkList(); fit(); }
async function saveComposer(){                      // the Save button: the composer stays open if the write fails
  if (!pending || saving || !db) return;
  const p = Object.assign({}, pending, {text: $('ctext').value.trim()});
  if (p.whole && !p.id && !p.text) { closeComposer(); return; }
  saving = true; $('csave').disabled = true; $('cerr').hidden = true;
  try { await write(p); if (pending && pending.at === p.at && pending.id === p.id) closeComposer(); }
  catch (e) { $('cerr').textContent = '저장하지 못했습니다. 잠시 뒤 저장을 다시 눌러 주세요.'; $('cerr').hidden = false; }
  saving = false; $('csave').disabled = false;
}
function commitPending(){                           // something else is started while a comment is open: what was typed is kept; a new circle is kept even without words (a circle alone is a remark, too)
  if (!pending) return;
  const p = Object.assign({}, pending, {text: $('ctext').value.trim()}), was = p.id ? String((marks.find(m => m.id === p.id) || {}).text || '') : null;
  pending = null; $('composer').hidden = true; $('ctext').value = '';
  if (!db || (p.id ? p.text === was : p.whole && !p.text)) return;
  write(p).catch(() => { unsaved.push(p); if (cur) drawMarkList(); });
}

// ---- drawing a circle: the box of whatever was drawn becomes the circle; a tap gives a circle of a fixed size
const ov = $('marks'), ink = $('inkline'), fingers = new Map(); let stroke = null, pan = null;
const centre = () => { let x = 0, y = 0; fingers.forEach(p => { x += p[0]; y += p[1]; }); return [x / fingers.size, y / fingers.size]; };
function endStroke(keep){
  const s = stroke; stroke = null; ink.setAttribute('points', ''); if (!s || !keep || !cur) return;
  const r = ov.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
  let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity;
  for (const [x, y] of s.pts) { x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y); }
  if (x1 - x0 < 16 && y1 - y0 < 16) { const R = Math.max(22, Math.min(r.width, r.height) * 0.045), cx = (x0 + x1) / 2, cy = (y0 + y1) / 2; x0 = cx - R; x1 = cx + R; y0 = cy - R; y1 = cy + R; }
  else { if (x1 - x0 < 24) { const c = (x0 + x1) / 2; x0 = c - 12; x1 = c + 12; } if (y1 - y0 < 24) { const c = (y0 + y1) / 2; y0 = c - 12; y1 = c + 12; } }
  commitPending();
  const p = {pic: cur.id, name: cur.name, view: show, cx: (x0 + x1) / 2 / r.width, cy: (y0 + y1) / 2 / r.height, rx: (x1 - x0) / 2 / r.width, ry: (y1 - y0) / 2 / r.height, text: '', at: Date.now()};
  if (show === 'lay' && step && layers[step - 1]) p.layer = {n: step, label: String(layers[step - 1].label || '')};
  openComposer(p);
}
ov.addEventListener('pointerdown', e => {
  if (!ov.classList.contains('on')) return;
  if (e.pointerType === 'touch') { fingers.set(e.pointerId, [e.clientX, e.clientY]); if (fingers.size >= 2) { endStroke(false); pan = centre(); e.preventDefault(); return; } }
  if (e.pointerType === 'mouse' && e.button !== 0) return;
  e.preventDefault(); try { ov.setPointerCapture(e.pointerId); } catch (x) {}
  const r = ov.getBoundingClientRect(); stroke = {id: e.pointerId, pts: [[e.clientX - r.left, e.clientY - r.top]]};
});
ov.addEventListener('pointermove', e => {
  if (fingers.has(e.pointerId)) {
    fingers.set(e.pointerId, [e.clientX, e.clientY]);
    if (pan && fingers.size >= 2) { const c = centre(), s = $('stage'), top = s.scrollTop; s.scrollLeft -= c[0] - pan[0]; s.scrollTop -= c[1] - pan[1]; if (s.scrollTop === top) window.scrollBy(0, pan[1] - c[1]); pan = c; return; }
  }
  if (!stroke || e.pointerId !== stroke.id) return;
  const r = ov.getBoundingClientRect(); stroke.pts.push([e.clientX - r.left, e.clientY - r.top]);
  ink.setAttribute('points', stroke.pts.map(p => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join(' '));
});
const strokeUp = e => { fingers.delete(e.pointerId); if (fingers.size < 2) pan = null; if (stroke && e.pointerId === stroke.id) endStroke(e.type === 'pointerup'); };
ov.addEventListener('pointerup', strokeUp); ov.addEventListener('pointercancel', strokeUp);
ov.addEventListener('click', e => {               // with drawing off, a circle can be picked
  const m = e.target.closest('.mark'); if (!m || !m.dataset.id || ov.classList.contains('on')) return;
  selected = m.dataset.id; drawMarks(); drawMarkList(); const row = $('vmarks').querySelector('.sel'); if (row) row.scrollIntoView({block: 'nearest'});
});
$('vmarks').addEventListener('click', e => {
  const b = e.target.closest('[data-act]'), li = e.target.closest('li'); if (!b || !li) return;
  const act = b.dataset.act;
  if (li.dataset.u !== undefined) {               // a comment that could not be saved
    const m = unsaved.splice(Number(li.dataset.u), 1)[0]; if (!m) return;
    if (act === 'retry' && db) write(m).catch(() => { unsaved.push(m); drawMarkList(); });
    drawMarkList(); return;
  }
  const m = marks.find(x => x.id === li.dataset.id); if (!m) return;
  if (act === 'go') {
    selected = m.id; if (hideMarks) { hideMarks = false; drawMarkTools(); } else { drawMarks(); drawMarkList(); }
    const el = ov.querySelector('.mark.sel'); if (el) el.scrollIntoView({block: 'center', inline: 'center'});
  } else if (act === 'edit') { commitPending(); openComposer({id: m.id, pic: m.pic, name: m.name, view: m.view, whole: !!m.whole, cx: m.cx, cy: m.cy, rx: m.rx, ry: m.ry, text: String(m.text || ''), at: m.at}); }
  else if (act === 'del') {
    if (b.dataset.armed) { if (pending && pending.id === m.id) closeComposer(); if (selected === m.id) selected = null; if (db) db.doc('marks/' + m.id).delete().catch(() => {}); }
    else { b.dataset.armed = '1'; b.textContent = '정말 지우기'; setTimeout(() => { if (b.isConnected) { delete b.dataset.armed; b.textContent = '지우기'; } }, 3000); }
  }
});
$('annot').onclick = () => { annot = !annot; try { localStorage.setItem('draw', annot ? '1' : '0'); } catch (e) {} drawMarkTools(); };
$('hideMarks').onclick = () => { hideMarks = !hideMarks; drawMarkTools(); };
$('noteAll').onclick = () => { if (!cur || !canWrite()) return; commitPending(); openComposer({pic: cur.id, name: cur.name, view: show, whole: true, text: '', at: Date.now()}); };
function tapOrClick(el, fn){                      // a tap in the first half second after a stroke can lose its click (the browser guards against taps while a swipe runs out): if no click follows a lifted finger, the lifted finger counts
  let down = false, timer = 0;
  el.addEventListener('pointerdown', e => { down = e.pointerType === 'touch'; });
  el.addEventListener('pointercancel', () => { down = false; });
  el.addEventListener('pointerup', e => {
    if (!down) return; down = false; const r = el.getBoundingClientRect();
    if (e.clientX >= r.left && e.clientX <= r.right && e.clientY >= r.top && e.clientY <= r.bottom) { clearTimeout(timer); timer = setTimeout(() => { timer = 0; fn(); }, 350); }
  });
  el.addEventListener('click', () => { clearTimeout(timer); timer = 0; fn(); });
}
tapOrClick($('csave'), saveComposer); tapOrClick($('ccancel'), closeComposer);
$('ctext').addEventListener('keydown', e => {
  if (e.isComposing || e.keyCode === 229) return;  // a Hangul syllable still being composed: Enter belongs to it
  if (e.key === 'Enter' && !e.shiftKey && !coarse()) { e.preventDefault(); saveComposer(); } else if (e.key === 'Escape') { e.stopPropagation(); closeComposer(); }
});

async function initMarks(){
  const late = setTimeout(() => { if (marksState === 'loading') { marksState = 'late'; refreshMarks(); } }, 10000);
  for (let i = 0; i < 25 && !(window.claude && window.claude.use); i++) await new Promise(r => setTimeout(r, 200));      // the platform's script may come a moment after the page's own
  try { db = (window.claude && window.claude.use) ? await window.claude.use('db') : null; } catch (e) { db = null; }
  if (!db) { clearTimeout(late); marksState = 'off'; refreshMarks(); return; }
  refreshMarks();
  db.collection('marks').limit(1000).onSnapshot(snap => {
    marks = snap.docs.map(d => Object.assign({}, d.data(), {id: d.id})).filter(m => typeof m.pic === 'string');
    if (!snap.metadata || !snap.metadata.fromCache) { clearTimeout(late); marksState = 'ready'; }
    if (selected && !marks.some(m => m.id === selected)) selected = null;
    refreshMarks();
  }, () => { clearTimeout(late); marksState = 'off'; refreshMarks(); });
}

function go(id){ if (location.hash !== '#' + id) location.hash = id; else route(); }
function route(){
  const id = location.hash.slice(1); cur = ROWS.find(r => r.id === id) || null;
  if (pending && (!cur || cur.id !== pending.pic)) commitPending();
  $('list').hidden = !!cur; $('viewer').hidden = !cur;
  if (cur){ zoom = 1; selected = null; drawViewer(); $('stage').scrollTo(0, 0); window.scrollTo(0, 0); } else drawList();
}
$('filters').addEventListener('click', e => { const b = e.target.closest('[data-f]'); if (b){ filter = b.dataset.f; drawList(); } });
$('grid').addEventListener('click', e => { const b = e.target.closest('[data-id]'); if (b) go(b.dataset.id); });
$('back').onclick = () => { history.replaceState ? (location.hash = '') : 0; if (!location.hash) route(); };
$('views').addEventListener('click', e => { const b = e.target.closest('[data-v]'); if (b && VIEWS[b.dataset.v]) { show = b.dataset.v; drawViewer(); } });
$('zoom').onclick = () => { const s = $('stage'), fx = (s.scrollLeft + s.clientWidth / 2) / Math.max(s.scrollWidth, 1), fy = (s.scrollTop + s.clientHeight / 2) / Math.max(s.scrollHeight, 1);
  zoom = zoom === 1 ? 2 : zoom === 2 ? 4 : 1; drawViewer(); s.scrollLeft = fx * s.scrollWidth - s.clientWidth / 2; s.scrollTop = fy * s.scrollHeight - s.clientHeight / 2; placeComposer(); };
addEventListener('keydown', e => {
  if (!cur || e.target.closest('textarea,input')) return;
  if (e.key === 'ArrowLeft' && !$('prev').disabled) $('prev').click(); if (e.key === 'ArrowRight' && !$('next').disabled) $('next').click();
  if (e.key === 'Escape') { if (pending) closeComposer(); else $('back').click(); }
});
addEventListener('hashchange', route);
addEventListener('resize', () => { if (cur && document.activeElement !== $('ctext')) { fit(); placeComposer(); } });      // not while a comment is being typed: a phone's keyboard resizes the window
$('stage').addEventListener('scroll', () => { if (pending && document.activeElement !== $('ctext')) placeComposer(); }, {passive: true});

// what is on screen and what is being typed comes back after the page is replaced by a newer version
const hot = window.claude && window.claude.hot;
if (hot && hot.snapshot) hot.snapshot(() => ({filter, show, zoom, annot, step, pending: pending ? Object.assign({}, pending, {text: $('ctext').value}) : null}));
function start(saved){
  saved = saved || {};
  try { if (localStorage.getItem('draw') === '0') annot = false; } catch (e) {}
  if (typeof saved.annot === 'boolean') annot = saved.annot;
  if (typeof saved.filter === 'string') filter = saved.filter;
  if (VIEWS[saved.show]) show = saved.show;
  route();
  if (cur && [1, 2, 4].includes(saved.zoom)) { zoom = saved.zoom; drawViewer(); }
  const back = saved.pending, st = Number(saved.step) || 0;
  if (cur && st && show === 'lay') loadIns(cur.id).then(() => setTimeout(() => setStep(st), 0)).catch(() => {});
  initMarks().then(() => { if (back && cur && back.pic === cur.id && db && !pending) openComposer(back); });
}
if (hot && hot.ready) hot.ready(start); else start((hot && hot.data) || {});
