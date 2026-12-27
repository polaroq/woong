"""The result page: every test picture with its counts, the marks one can draw on it (a circle and a comment, kept in the
page's database, collection marks) and the three inspection views of inspect_view.py (layers, overlaps, satin paths).
  python page.py <page before it: index.html> <its folder with img/ th/ was/ org/> <out folder>
The rows (names, counts, verdicts) are read from the page before it; the out folder must already hold lay/<id>.svg (made
by lay_all.py). inspect.css and page.js beside this file go into the page. Pictures are copied if the out folder lacks
them. The pictures and the drawings are results of the user's pictures: they are not kept in the repository."""
import json, os, re, shutil, sys
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
if len(sys.argv) != 4: sys.exit(__doc__)
SRC_PAGE, SRC, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
old = open(SRC_PAGE).read(); rows = json.loads(re.search(r'const ROWS = (\[.*?\]);\n', old, re.S).group(1))
for d in ('img', 'th', 'was', 'org'):
    if not os.path.isdir(f'{OUT}/{d}'): shutil.copytree(f'{SRC}/{d}', f'{OUT}/{d}')
for r in rows:
    w, h = Image.open(f'{OUT}/img/{r["id"]}.jpg').size; r['ar'] = round(w / h, 5)
    assert os.path.exists(f'{OUT}/lay/{r["id"]}.svg'), r['id']
CSS = r'''
/* layout: a list of numbered sample cards; picking one opens a single-sample viewer: the picture with its marks left/top, what was marked and the counts beside it */
:root{
  --bg:#eef0ec; --surface:#fbfcfa; --ink:#1b2428; --muted:#5f6b70; --line:#d4d9d3; --accent:#0e6b66;
  --good:#1d7340; --bad:#b0352a; --chip:#e3e7e1; --mark:#e03131; --paper:#ece8e0;
  --body:"IBM Plex Sans KR","Apple SD Gothic Neo","Malgun Gothic",sans-serif; --mono:"IBM Plex Mono",ui-monospace,Menlo,monospace;
}
@media (prefers-color-scheme: dark){ :root:not([data-theme="light"]){
  --bg:#141a1c; --surface:#1d2528; --ink:#e7ecea; --muted:#9aa7aa; --line:#323d40; --accent:#5cc4bc; --good:#6fce92; --bad:#f08a7e; --chip:#283235; color-scheme:dark; } }
:root[data-theme="dark"]{
  --bg:#141a1c; --surface:#1d2528; --ink:#e7ecea; --muted:#9aa7aa; --line:#323d40; --accent:#5cc4bc; --good:#6fce92; --bad:#f08a7e; --chip:#283235; color-scheme:dark; }
*{box-sizing:border-box}
html,body{margin:0}
body{background:var(--bg);color:var(--ink);font-family:var(--body);font-size:15px;line-height:1.55;-webkit-text-size-adjust:100%}
.wrap{max-width:1240px;margin:0 auto;padding:20px 16px 48px}
h1{font-size:22px;font-weight:600;margin:0 0 4px;text-wrap:balance}
.lead{color:var(--muted);margin:0 0 14px;max-width:68ch}
.totals{display:grid;grid-template-columns:repeat(auto-fit,minmax(132px,1fr));gap:8px;margin:0 0 16px}
.tot{background:var(--surface);border:1px solid var(--line);border-radius:6px;padding:8px 10px;min-width:0}
.tot b{display:block;font-size:12px;font-weight:500;color:var(--muted)}
.num{font-family:var(--mono);font-variant-numeric:tabular-nums}
.tot .num{font-size:15px}
.up{color:var(--bad)} .down{color:var(--good)}
.bar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:0 0 10px}
.marksum{font-size:14px;margin:0 0 14px;padding:8px 12px;border-left:3px solid var(--mark);background:var(--surface);border-radius:0 6px 6px 0;max-width:80ch}
button{font:inherit;color:inherit;cursor:pointer}
.chip{background:var(--chip);border:1px solid transparent;border-radius:999px;padding:6px 12px;font-size:14px}
.chip[aria-pressed="true"]{background:var(--accent);color:var(--surface);font-weight:500}
button:focus-visible,a:focus-visible,textarea:focus-visible,input:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px}
.card{background:var(--surface);border:1px solid var(--line);border-radius:6px;padding:0;text-align:left;overflow:hidden;display:flex;flex-direction:column;min-width:0}
.card img{width:100%;aspect-ratio:1/1;object-fit:contain;background:var(--paper);display:block}
.card .cap{padding:7px 9px 9px;display:flex;flex-direction:column;gap:3px;min-width:0}
.card .nm{font-size:13px;font-weight:500;overflow-wrap:anywhere}
.tag{display:inline-flex;align-items:center;gap:5px;font-size:12px;color:var(--muted)}
.tag.mk b{color:var(--mark)}
.dot{width:8px;height:8px;border-radius:50%;background:var(--muted);flex:none}
.worse .dot{background:var(--bad)} .better .dot{background:var(--good)} .mixed .dot{background:var(--accent)}
.worse .tag b{color:var(--bad)} .better .tag b{color:var(--good)}
.tag b{font-weight:500}
/* viewer */
.nav{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:0 0 10px}
.btn{background:var(--surface);border:1px solid var(--line);border-radius:6px;padding:7px 12px;font-size:14px}
.btn[aria-pressed="true"]{border-color:var(--accent);color:var(--accent);font-weight:500}
.btn:disabled{opacity:.4;cursor:default}
.btn.primary{background:var(--accent);border-color:var(--accent);color:var(--surface);font-weight:500}
.btn.draw[aria-pressed="true"]{background:var(--mark);border-color:var(--mark);color:#fff}
.spacer{flex:1}
.sep{width:1px;align-self:stretch;background:var(--line);margin:0 2px}
.count{color:var(--muted);font-size:13px}
.view{display:grid;grid-template-columns:minmax(0,1fr) 320px;gap:16px;align-items:start}
.main{min-width:0}
@media (min-width:861px){.main{position:sticky;top:8px}}
@media (max-width:860px){.view{grid-template-columns:minmax(0,1fr)}}
.tools{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:0 0 8px}
.hint{font-size:13px;color:var(--muted);flex:1 1 220px;min-width:0}
.stepper{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:0 0 8px;background:var(--surface);border:1px solid var(--line);border-radius:6px;padding:8px 10px}
.stepper input[type=range]{flex:1 1 140px;min-width:100px;accent-color:var(--accent)}
.stlabel{flex:1 1 100%;margin:0;font-size:14px;overflow-wrap:anywhere;min-height:44px}
.stlabel b{font-family:var(--mono);font-weight:500}
.stlabel small{display:block;color:var(--muted);font-size:13px}
.swatch{display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid var(--line);vertical-align:-1px;flex:none}
.stage{background:var(--paper);border:1px solid var(--line);border-radius:6px;overflow:auto;max-height:78vh;min-width:0;-webkit-overflow-scrolling:touch}
@media (max-height:599px){.stage{max-height:none}}
.canvas{position:relative;margin:0 auto}
.canvas>img{position:absolute;inset:0;width:100%;height:100%;display:block;max-width:none;-webkit-user-drag:none;user-select:none}
.inswrap{position:absolute;inset:0}
.insmsg{position:absolute;left:12px;top:12px;margin:0;padding:6px 10px;background:#fff;color:#1b2428;border-radius:6px;font-size:14px;z-index:2}
.marks{position:absolute;inset:0;pointer-events:none;z-index:3;-webkit-user-select:none;user-select:none;-webkit-touch-callout:none}
.marks.on{pointer-events:auto;touch-action:none;cursor:crosshair}
.ink{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;overflow:visible}
.ink polyline{fill:none;stroke:var(--mark);stroke-width:3;stroke-linecap:round;stroke-linejoin:round}
.mark{position:absolute;border:3px solid var(--mark);border-radius:50%;box-shadow:0 0 0 1px rgba(255,255,255,.9),inset 0 0 0 1px rgba(255,255,255,.9);pointer-events:auto;cursor:pointer}
.marks.on .mark{pointer-events:none}
.marks.hide .mark:not(.new):not(.sel){display:none}
.mark.other{border-style:dashed}
.mark.sel{border-width:4px;box-shadow:0 0 0 2px #fff,0 0 0 5px rgba(224,49,49,.35),inset 0 0 0 1px #fff}
.mark.new{border-color:#ff6b00}
.badge{display:inline-flex;align-items:center;justify-content:center;min-width:20px;height:20px;padding:0 5px;border-radius:10px;background:var(--mark);color:#fff;font:500 12px/1 var(--mono);flex:none}
.mark .badge{position:absolute;left:-8px;top:-8px;box-shadow:0 0 0 1.5px #fff}
.mark.new .badge{background:#ff6b00}
.composer{position:absolute;z-index:5;width:min(300px,86vw);background:var(--surface);color:var(--ink);border:1px solid var(--line);border-radius:8px;padding:10px;box-shadow:0 6px 24px rgba(0,0,0,.28)}
.chead{display:flex;align-items:center;gap:8px;font-size:13px;font-weight:500;margin:0 0 6px}
.composer textarea{display:block;width:100%;min-height:64px;resize:vertical;font:inherit;font-size:16px;color:inherit;background:var(--bg);border:1px solid var(--line);border-radius:6px;padding:7px 8px}
.cerr{color:var(--bad);font-size:13px;margin:6px 0 0}
.cact{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:8px 0 0}
.ckey{font-size:12px;color:var(--muted)}
.side{display:flex;flex-direction:column;gap:12px;min-width:0}
.panel{background:var(--surface);border:1px solid var(--line);border-radius:6px;padding:12px 14px}
.panel h2{font-size:17px;font-weight:600;margin:0 0 2px;overflow-wrap:anywhere}
.panel h3{font-size:13px;font-weight:500;color:var(--muted);margin:0 0 6px;display:flex;align-items:center;gap:8px}
.panel h3 .lnk{margin-left:auto}
.meta{color:var(--muted);font-size:13px;margin:0}
.lnk{background:none;border:0;padding:2px 0;color:var(--accent);font-size:13px;text-decoration:underline;text-underline-offset:2px}
.lnk[data-armed]{color:var(--bad);font-weight:500}
.mlist{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:8px;max-height:44vh;overflow:auto}
.mrow{border:1px solid var(--line);border-radius:6px;padding:8px 10px;min-width:0}
.mrow.sel{border-color:var(--mark);box-shadow:inset 3px 0 0 var(--mark)}
.mrow.failed{border-style:dashed;border-color:var(--bad)}
.mhead{display:flex;align-items:center;gap:8px;background:none;border:0;padding:0;font-size:12px;color:var(--muted);text-align:left}
.mtext{margin:4px 0 2px;font-size:14px;white-space:pre-wrap;overflow-wrap:anywhere}
.mreply{margin:4px 0 2px;font-size:13px;color:var(--accent);white-space:pre-wrap;overflow-wrap:anywhere}
.mact{display:flex;gap:14px}
.laylist{list-style:none;margin:0;padding:0;max-height:40vh;overflow:auto;position:relative}
.lstop{font-size:12px;color:var(--muted);margin:8px 0 2px}
.lstop:first-child{margin-top:0}
.lrow{display:flex;align-items:flex-start;gap:8px;width:100%;background:none;border:1px solid transparent;border-radius:6px;padding:4px 6px;text-align:left;font-size:13px}
.lrow .swatch{margin-top:4px}
.lrow.sel{border-color:var(--accent);background:var(--chip)}
.ln{color:var(--muted);min-width:20px;text-align:right;flex:none}
.lt{min-width:0;overflow-wrap:anywhere}
.lt small{display:block;color:var(--muted);font-size:12px}
.legend{list-style:none;margin:0 0 8px;padding:0;display:flex;flex-direction:column;gap:6px;font-size:13px}
.legend li{display:flex;align-items:flex-start;gap:8px}
.swb{display:inline-flex;align-items:center;justify-content:center;width:34px;height:20px;border-radius:3px;background:var(--paper);flex:none;margin-top:1px}
.sw{display:block;width:22px;height:11px;border-radius:2px;position:relative}
.sw.hat,.sw.pale{background:repeating-linear-gradient(135deg,#7f857f 0 1.5px,#cfd2cc 1.5px 5px)}
.sw.pale{background:repeating-linear-gradient(135deg,#9a9f99 0 1px,#e2dfd6 1px 5px)}
.sw.rung{background:repeating-linear-gradient(90deg,#4a4f4a 0 1px,#cfd2cc 1px 4px)}
.sw.runl,.sw.runl2,.sw.tv,.sw.trim,.sw.edge,.sw.arrow{height:0;border-radius:0;border-top:2px solid #1b2428}
.sw.runl2{border-top-color:#0b7a3b} .sw.tv{border-top:2px dotted #0b7a3b} .sw.trim{border-top:2px dashed #e03131} .sw.edge{border-top:1px solid #30353a}
.sw.arrow::after{content:"";position:absolute;right:-3px;top:-6px;border:5px solid transparent;border-left:8px solid #111}
.sw.curl{border:2px solid #00c2ff}
.sw.sf{background:#2f9e44} .sw.ff{background:#1c7ed6} .sw.ss{background:#f08c00} .sw.x3{background:#e03131}
.sw.hole,.sw.cring,.sw.ok,.sw.bt{width:12px;height:12px;border-radius:50%}
.sw.hole{border:2px solid #c2255c} .sw.cring{border:2px dashed #c2255c}
.sw.ok{width:9px;height:9px;background:#fff;border:1.5px solid #111}
.sw.bt{width:8px;height:8px;background:#e03131;box-shadow:0 0 0 2px var(--paper),0 0 0 3.5px #e03131}
.sw.stub{border:2px dashed #e03131}
.sw.cols{background:linear-gradient(90deg,#e8590c 0 33%,#1c7ed6 33% 66%,#2f9e44 66%)}
.sw.numb{width:auto;height:auto}
.sw.numb::after{content:"12";font:500 11px/1 var(--mono);color:#111}
table{border-collapse:collapse;width:100%;font-size:14px}
td,th{padding:4px 0;text-align:right;border-bottom:1px solid var(--line)}
tr:last-child td{border-bottom:0}
td:first-child,th:first-child{text-align:left}
th{font-weight:500;color:var(--muted);font-size:12px}
ul{margin:0;padding-left:18px}
.note{font-size:13px;color:var(--muted);margin:18px 0 0;max-width:70ch}
[hidden]{display:none!important}
'''
BODY = '''
<div class="wrap">
  <div id="list">
    <h1>자수 모의 결과 56장</h1>
    <p class="lead">테스트 그림 56장을 돌린 결과입니다. 그림을 누르면 한 장씩 크게 볼 수 있습니다. 그림 위에 동그라미를 치고 바로 코멘트를 적을 수 있고, 레이어를 어떻게 나눴는지, 어디가 겹치는지, 사틴을 어떤 길로 박는지도 그림마다 볼 수 있습니다. 화면 모의이고, 기계로 박아 본 것은 아닙니다.</p>
    <p class="marksum" id="markSum"></p>
    <div class="totals" id="totals"></div>
    <div class="bar" id="filters"></div>
    <div class="grid" id="grid"></div>
    <p class="note">숫자는 지난번 결과 대비이고, 둘 다 같은 검사기로 다시 잰 값입니다. 구멍은 디자인 안쪽에 0.3 mm² 이상 안 덮인 자리, 맞닿은 끝은 겹침 없이 다른 사틴에 닿은 끝, 토막은 너무 짧은 사틴, 안 박은 조각은 계획에서 빼 버린 자리, 질감 섞임은 단색 그림에서 다른 질감으로 박힌 넓이(mm²)입니다. 목록의 "섞임" 표시는 좋아진 숫자와 나빠진 숫자가 같이 있다는 뜻입니다.</p>
  </div>
  <div id="viewer" hidden>
    <div class="nav">
      <button class="btn" id="back">목록</button>
      <button class="btn" id="prev">이전</button>
      <button class="btn" id="next">다음</button>
      <span class="count num" id="pos"></span>
      <span class="spacer"></span>
      <button class="btn" id="zoom">확대 1배</button>
    </div>
    <div class="nav" id="views" role="group" aria-label="보기 고르기">
      <button class="btn" id="showSt" data-v="st" aria-pressed="true">지금</button>
      <button class="btn" id="showWas" data-v="was" aria-pressed="false">지난번</button>
      <button class="btn" id="showOr" data-v="or" aria-pressed="false">원본</button>
      <span class="sep" aria-hidden="true"></span>
      <button class="btn" id="showLay" data-v="lay" aria-pressed="false">레이어</button>
      <button class="btn" id="showOv" data-v="ov" aria-pressed="false">겹침</button>
      <button class="btn" id="showSat" data-v="sat" aria-pressed="false">사틴 경로</button>
    </div>
    <div class="view">
      <div class="main">
        <div class="tools">
          <button class="btn draw" id="annot" aria-pressed="false">동그라미 치기</button>
          <button class="btn" id="noteAll">그림 전체에 한마디</button>
          <span class="hint" id="hint"></span>
        </div>
        <div class="stepper" id="stepper" hidden>
          <button class="btn" id="stPrev" aria-label="앞 층">◀</button>
          <input type="range" id="stRange" min="1" max="1" step="1" value="1" aria-label="층 고르기">
          <button class="btn" id="stNext" aria-label="다음 층">▶</button>
          <button class="btn" id="stAll" aria-pressed="true">전체</button>
          <p class="stlabel" id="stLabel"></p>
        </div>
        <div class="stage" id="stage">
          <div class="canvas" id="canvas">
            <img id="big" alt="" draggable="false">
            <div class="inswrap" id="insWrap" hidden></div>
            <p class="insmsg" id="insMsg" hidden></p>
            <div class="marks" id="marks"><svg class="ink" aria-hidden="true"><polyline id="inkline" points=""/></svg></div>
            <div class="composer" id="composer" hidden>
              <div class="chead"><span class="badge" id="cnum"></span><span id="cwhere"></span></div>
              <textarea id="ctext" rows="3" placeholder="코멘트를 적어 주세요. 안 적고 저장해도 표시는 남습니다." aria-label="코멘트"></textarea>
              <p class="cerr" id="cerr" hidden></p>
              <div class="cact"><button class="btn primary" id="csave">저장</button><button class="btn" id="ccancel">취소</button><span class="ckey" id="ckey">Enter 저장 · Shift+Enter 줄바꿈</span></div>
            </div>
          </div>
        </div>
      </div>
      <div class="side">
        <div class="panel"><h3>지적 <span class="num" id="vmarkN"></span><button class="lnk" id="hideMarks" aria-pressed="false" hidden>표시 가리기</button></h3><ol class="mlist" id="vmarks"></ol><p class="meta" id="vmarkEmpty">아직 없습니다. 그림 위에 동그라미를 치면 여기에 번호대로 쌓입니다. 다 적은 뒤 채팅에서 알려 주시면 Claude가 한꺼번에 읽습니다.</p></div>
        <div class="panel" id="layPanel" hidden><h3>층 목록 (밑에서부터)</h3><ol class="laylist" id="layList"></ol></div>
        <div class="panel" id="legendPanel" hidden><h3>보는 법</h3><ul class="legend" id="legend"></ul><p class="meta" id="legendNote"></p></div>
        <div class="panel"><h2 id="vname"></h2><p class="meta" id="vmeta"></p><p class="tag" id="vtag"></p></div>
        <div class="panel"><h3>지난번 대비</h3><table id="vcmp"></table></div>
        <div class="panel"><h3>땀 파일</h3><table id="vnum"></table></div>
        <div class="panel" id="vwarnBox"><h3>참고</h3><ul id="vwarn"></ul></div>
      </div>
    </div>
  </div>
</div>
'''
SEARCH = ('자수 펀칭 프로그램으로 테스트 그림 56장을 돌린 화면 모의 결과를 한 장씩 넘겨 보고 바로 지적하는 페이지. 그림 위에 동그라미를 치고 코멘트를 적어 저장할 수 있고, '
          '땀이 보이는 지금 결과, 지난번 결과, 원본과 함께 레이어를 어떻게 나눴는지(한 층씩 넘겨 보기), 어디가 겹치는지, 사틴을 어떤 길과 순서로 박는지를 그림마다 볼 수 있다. '
          '구멍·맞닿은 끝·토막 사틴·질감 섞임 숫자를 지난번과 비교해 보여 주고, 좋아짐·나빠짐·지적한 그림으로 걸러 볼 수 있는 갤러리 겸 검수 도구.')
ins_css = open(HERE + '/inspect.css').read(); script = open(HERE + '/page.js').read()
head = old[:old.index('<style>')]
head = re.sub(r'<meta name="claude:search" content="[^"]*">', f'<meta name="claude:search" content="{SEARCH}">', head)
assert SEARCH in head and '<title>자수 모의 결과 56장</title>' in head
html = (head + '<style>' + CSS + ins_css + '</style>\n</head>\n<body>' + BODY + '<script>\nconst ROWS = ' + json.dumps(rows, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c') + ';\n' + script + '</script>\n</body>\n</html>\n')
open(OUT + '/index.html', 'w').write(html)
ids = set(re.findall(r'\$\(\'([A-Za-z]+)\'\)', script)); have = set(re.findall(r' id="([A-Za-z]+)"', BODY))
print('bytes', len(html.encode()), '| ids the script asks for that the page lacks:', sorted(ids - have), '| rows', len(rows), '| files', {d: len(os.listdir(f'{OUT}/{d}')) for d in ('img', 'th', 'was', 'org', 'lay')})
