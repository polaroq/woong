# East Asian (Korean / Japanese / Chinese) teaching sources on embroidery punching: decision rules and terminology

**Read this first — evidence status.** Every `WebFetch` in this session failed (`getaddrinfo ENOTFOUND`) for all 13 hosts tried: koreascience.kr, cclim.kr, m.cafe.daum.net, ace-emb.com, itonoho.com, matsubun.com, tsukumado.com, sweetembroiderystory.blogspot.com, support.brother.co.jp, ricoma.cn, 6xiu.com, 55xiu.com, blog.sina.com.cn. No other hosts were attempted after that. **No page was read in full. There are zero [V] findings in this file.** Everything tagged **[S]** comes from search-engine result excerpts/summaries of the cited page (native-language queries; ~75 searches). Where the search summary did not make clear which of two pages a sentence came from, the citation says "attribution uncertain". **[?]** = my inference or background knowledge, not sourced. Numbers below are shop/blog rules of thumb, not standards, and should be treated as starting values for sew-out tests.

Tags: **[V]** read on a fetched page (none) · **[S]** search-result excerpt only · **[?]** inference/background.

Not repeated here: the generic English-language parameter tables already in `research_notes/자수 펀칭 자동화 프로그램 설계/pro_digitizer_workflow.md` (satin 1–7/12 mm, lettering minima, cap bottom-up/center-out, etc.). They are referenced only for comparison in §4.

---

## 1. Korean: what 컴퓨터자수 펀칭 courses, blogs, cafés and manuals teach

### Takeaway
Korean-language teaching material that is reachable by search is thin and mostly descriptive: it names the three stitch families (런닝 / 사틴 / 다다미), gives a couple of width thresholds, and says "underlay first, then fill/satin", but almost never states sequencing, overlap or layer-splitting rules. The knowledge is evidently passed on in 1:1 paid lessons and inside shops; the most rule-like Korean numbers found came from a hobby/auto-tool site for Hangul name embroidery (작은 글자 → 3중 러닝) and from one old Daum-café post.

### Cited Findings
- [S] A 2000 Korean conference paper on building a punching program states the program is built on three core functions — "밑박음질(Running), 박음질(Satin), 누비기(Tatami)" — and that 누비기(다다미) is used "범위가 넓어 박음질(Satin)로 처리를 못할 때" and for varied patterns; a sibling version of the paper gives the workflow "먼저 밑박음질로 원단의 틀어짐을 방지하고" (first underlay/run to stop the fabric shifting), then finish near the edge with satin. — [KIPS 학술대회논문 (KoreaScience) CFKO200033239352454](https://koreascience.kr/article/CFKO200033239352454.pdf); [sibling paper CFKO200033239352813](https://koreascience.kr/article/CFKO200033239352813.pdf)
- [S] A Daum-café post for sewing-trade workers ("다두 기계의 스티치 기법") teaches: 런닝 스티치 = thin lines, basic length about **2–3 mm**, also used for 원단 고정 and 자수 밑작업; 트리플 런닝 = "빈 스티치" (bean); 새틴 스티치 = zigzag, used for widths "**1mm 이상 7~8mm 이하**", the most-used technique ("다두식 자수의 주류"); 새틴 필 = 다다미, for wide areas, short stitches repeated to fill, called both 일본어 "다다미(Tatami)" and "스텝(Step)". Old post; values may be dated. — [봉제인의쉼터 (Daum 카페): 다두 기계의 스티치 기법](https://m.cafe.daum.net/bongjaein/8GQY/5?svc=cafeapi)
- [S] Another café glossary defines 펀칭 as "실의 칼라 및 침수를 일정한 프로그램에서 작업하는 것", 다다미 as filling so densely the base fabric/felt does not show, 플로타 자수 as the printed sheet of thread-colour order and stitch count (worksheet), and 접착 as backing the fabric/felt with 부직포. — [패션메이커 (Daum 카페): 자수의 정의 및 용어](https://m.cafe.daum.net/fashionmaker7/A01B/7?listURI=%2Ffashionmaker7%2FA01B)
- [S] The only course outline found: a Namyangju shop sells "자수펀칭 기술 100시간 레슨(1:1 과외)", "하루 8시간 기준 12일 정도"; syllabus = 런닝 / 사틴 / 다다미 / 3D 입체 고무자수 / 데이타 수정 / 도안 수정 / 3D 시뮬레이션 (CorelDRAW), plus setting up a punching system; "특수기법 제외". It says students learn to pick a punching technique "사이즈별, 원단별, 주문 상황, 작업 환경 등을 고려하여" (last quote: attribution probable, not certain). — [남양주 컴퓨터자수 (softvoice.co.kr)](https://softvoice.co.kr/)
- [S] A Korean studio's work blog (Wilcom user) describes its process: scan the hand drawing → redraw outlines in Wilcom ("아웃라인을 따라 그려냅니다"); simple shapes can be auto-traced but detail needs 수작업 펀칭; 사틴스티치(지그재그 스티치) = "도안의 아웃라인을 따라 선을 면으로 만들어내기" (turning a line into an area); for 3D 엠보 parts it adds "밑박음 지그재그" and extra edge stitches; outlines are done separately as 트리플스티치 (one example note: "런닝 땀폭 2.80 / 아웃라인 4 mm"); order of work = 드로잉 → 디지타이징 → 샘플테스트 → 본작업. — [spacetania (Naver blog mirror): 사틴, 아웃라인 트리플스티치 두 가지 기법 활용](https://www.keyzard.cc/spacetania/nb/223759560809); [spacetania: 트리플런닝 자수 도안 디지타이징](https://www.keyzard.cc/spacetania/nb/223768717791)
- [S] A Korean web tool for Hangul name embroidery publishes its own rules (self-described as "업계에서 흔히 쓰는 값" to be corrected after real sew-outs — **not validated**): letters smaller than **6.5 mm** are switched from 새틴 to **3중 러닝** because in satin "받침이 서로 붙어" (final consonants merge); at 5 mm the stroke width is 0.46 mm vs thread 0.38 mm; 7 mm letter height is listed as "이름표·모자 옆면 최소 크기"; satin follows stroke width and "7mm가 넘으면 나눠 박거나 타타미로 채운다" (over 7 mm → split satin or tatami; reads as stroke width, summary ambiguous); stitch counts for a 3-syllable name: 5 mm 397땀, 7 mm 620, 10 mm 907 (32.4×10.8 mm), 15 mm 1,600 (새틴 1,072 + 언더레이 409 + 이동·고정), 20 mm 2,123; five fabric presets (티셔츠, 피케, 수건, 모자, 데님) vary 언더레이 종류 / 새틴 간격 / 풀보정 — "수건은 두껍게, 데님은 가볍게". — [Stella Labs: 자수 가이드](https://jasu.stellalabs.co.kr/guides); [Stella Labs: 한글 자수 파일 만들기](https://jasu.stellalabs.co.kr/)
- [S] A Korean B2B blog on outline/fill misregistration (citing Wilcom guidance): needle work pulls fabric inward so gaps appear between shapes or outlines deform, but "모든 어긋남의 원인은 아니며" — fabric fixing (hooping), data position and **작업 순서** must also be checked. The same blog claims small areas densely filled with 다다미 pucker after washing (no evidence given). — [CCLIM: 자수 윤곽선과 채움이 어긋났을 때 원인 비교](https://cclim.kr/blog/d928e6e1-5498-5902-bd53-11e29f1e0e44/); [CCLIM: 세탁 내구성 가이드](https://cclim.kr/blog/1152b530-7f96-4e2b-9623-226f1dd58c26/)
- [S] Korean academic experiment (한양대, 2019): machine embroidery on thin wovens and knits with 사틴 vs **스텝** (= tatami) technique; shrinkage rises with embroidery width; for the same width it is larger on thicker / higher-cover-factor fabric; "니트 수축 방지에는 사틴보다 스텝 기법이 더 적합". An earlier paper "기계자수 원단의 수축에 관한 연구" (강창희·안춘순, 2004, 한국의류학회지 28(8)) exists but was not excerpted. — [장은정·박명자, 한국의상디자인학회지 (KoreaScience JAKO201928862524018)](https://koreascience.kr/article/JAKO201928862524018.page?lang=ko)
- [S] A Korean order-guide blog: logo-size failures come from fixing a small size first; "작은 크기에 복잡한 요소를 모두 넣으면 선이 붙고 글자가 흐려집니다" — no numeric thresholds. — [미소 블로그: 자수 로고 크기 정하기](https://miso.kr/blog/thread/%EC%9E%90%EC%88%98-%EB%A1%9C%EA%B3%A0-%ED%81%AC%EA%B8%B0-%EC%A0%95%ED%95%98%EA%B8%B0-%EA%BF%80%ED%8C%81)
- [S] Trade vocabulary seen in Korean sources this session: 펀칭 / 디지타이징, 펀칭사 (job-ad title, alongside 컴퓨터자수, 핸들자수), 런닝·러닝, 트리플 런닝·빈 스티치·3중 러닝, 사틴·새틴, 지그재그 스티치, 다다미·타타미·스텝·새틴 필·누비기, 밑박음(질)·밑작업·언더레이, 당김 보정·풀보정, 땀·땀폭·땀 수, 침수, 와펜, 메로우 테두리 / 레이저 커팅 테두리, 3D 엠보·입체 고무자수, 심지. — sources above; [Indeed 채용공고 (펀칭사)](https://kr.indeed.com/q-%ED%95%9C%EC%8A%A4%EC%9E%90%EC%88%98%ED%8E%80%EC%B9%AD,%EC%9E%90%EC%88%98-%EC%B1%84%EC%9A%A9%EA%B3%B5%EA%B3%A0.html); [프린팅스타 (와펜 테두리)](https://www.printingstar.co.kr/)
- [S] **지누이** was found only as a *sewing* (봉제) term: "초벌박기 · 봉제전 형태의 안정성을 위해 미리 봉제하는 작업" (pre-stitching for shape stability; glossed in one list as "running stitch"). No source tied it to embroidery punching. — [봉제인의쉼터: 봉제용어 정리](https://m.cafe.daum.net/bongjaein/63FX/2839?svc=cafeapi); [KOTITI: 봉제용어의 이해](https://www.kotiti-global.com//ko/newninfo/rtextile.do?mode=download&articleNo=236438&attachNo=22927)

### Inferences
- [?] Korean field vocabulary is a three-layer mix: Japanese-derived shop words (다다미; probably 지누이 = 地縫い used for underlay/base run by analogy with its sewing meaning), English loanwords from Wilcom/Tajima software (사틴, 런닝, 언더레이, 풀보정), and native coinages in academic/official text (밑박음질, 박음질, 누비기, 스텝). A Korean UI should accept all three for the same concept.
- [?] The user's term **밑박기** was not found verbatim; the attested forms are 밑박음 / 밑박음질 / 밑작업. Treat them as synonyms of underlay.
- [?] Because Hangul syllable blocks stack 2–4 components (받침 included) in one em-square, the stroke-to-height ratio is far lower than Latin; the 6.5 mm → triple-run switch from the Stella Labs tool is the only Korean-specific numeric rule found and matches the Chinese-source guidance for 汉字 (§3: 5–8 mm → single run). A Hangul rule should key on **measured stroke width**, not letter height.
- [?] The Korean academic result "스텝 (tatami) shrinks knits less than satin of the same width" supports a rule: on knits, lower the satin→tatami switch width.

### Gaps
- No Korean source found that states rules for 펀칭 순서 (sequence), 겹침 (overlap amount), knock-out vs layering, or how to split artwork into objects. Queries for these returned hand-embroidery or painting pages.
- **사시, 오도리** (and other shop jargon the brief listed) could not be verified in any source; I do not know their punching meanings with confidence and have not guessed in the glossary.
- Naver blog/카페, 티스토리 and YouTube content is essentially invisible to the search tool; one YouTube title surfaced ("[컴퓨터 자수] 자수와 펀칭에 대한 기본정의 들어가기", [link](https://www.youtube.com/watch?v=xctX26w8krQ)) with no usable description.
- No Korean-language Wilcom / Tajima DG(Pulse) manual excerpts were found, so the official Korean UI terms (e.g., what "pull compensation" is called in the Korean Wilcom build) are unverified.
- No Korean source for 와펜 border width, 마크 outline practice, or cap rules.

---

## 2. Japanese: 刺繍データ作成 / パンチング teaching (blogs by working punchers, Brother 刺しゅうPRO, Tajima agents)

### Takeaway
Japanese sources are the richest of the three for *judgment* rules, mainly from a Wilcom dealer/puncher site (糸の帆 itonoho), a professional embroiderer's blog (脱！刺繍屋), a Tajima agent's blog and Brother 刺しゅうPRO community lessons. The core teachings: choose サテン vs タタミ by フリ幅 (switch at 5–10 mm, 7 mm on snag-prone garments, ≤8–9 mm at some shops); 縫い順 means "deciding what sits on top", has no fixed answer, but defaults to 中から外へ and to building a 一筆書き by reordering *after* drawing the top shapes; overlaps are tolerated up to 2–3 objects, otherwise knock out (ドーナツ縫い) while leaving 1–3 mm; and 縫い縮み is along the stitch direction, so shapes are pre-distorted and underlay is laid at right angles to the top stitching.

### Cited Findings

**Stitch type choice (サテン / タタミ / 走り縫い)**
- [S] A Japanese embroidery shop's "基本の打ち方" page teaches three punches: サテン打ち (stitching from edge to edge of the shape), タタミ打ち, ステッチ縫い (thin lines). サテン is used for widths about **0.7 mm–8 mm**; below 0.7 mm it cannot be made into an embroidery pattern, above 8 mm "刺繍が割れたり、すぐに糸が切れてほどけてしまう恐れ". "幅が太い場合は、タタミ打ち". "刺繍を重ねる場合、基本的にタタミ打ちの上から重ねます" (layered embroidery goes on top of a tatami base). — [エース刺繍: コンピュータミシン刺繍の基本の打ち方](http://ace-emb.com/publics/index/25/detail=1/b_id=75/r_id=51/)
- [S] A large embroidery maker: タタミ縫い is used "フリ幅が9mm以上の時や、刺繍を重ねる場合に土台部分で主に使われます"; 振り縫い(フリ縫い=satin): "下縫いをしてからフリ縫いで被せる事により、刺繍にボリューム感がでます"; 走り縫い is for fine lines but weak. — [マツブン: いろいろな刺繍技術](https://www.matsubun.com/embroidery.php) (run-stitch remark: attribution uncertain between this and [刺繍屋](https://shisyuya.jp/information/1135/))
- [S] 糸の帆: the satin/tatami boundary is "だいたい5～10mmくらい"; concrete guide — **7 mm** for items that snag easily (clothing), **12 mm** for items that do not; satin gives gloss, tatami is snag-safe but duller, so vary the angle or add curve effects for depth; where a tatami edge looks blurry, border it with satin to sharpen the outline (last point: attribution uncertain among the pages in the same search). — [糸の帆: 「サテン」と「タタミ」の使い分け](https://itonoho.com/satin-tatami/)
- [S] A middle option between the two: above ~1 cm people default to タタミ, but tatami gets stiff and stitch-heavy, so a "中間縫い" with a wider pitch is taught. — [つくまど: サテン縫いとタタミ縫いの中間縫いとは？](https://tsukumado.com/column/436/)
- [S] Thin parts: measure the narrow places with the software's measuring tool; if too narrow, "この細さはランニングで表現しないと厳しい" — express with running, doubled if a single line is weak. — [糸の帆: 測定系ツール](https://itonoho.com/measuring-tools/); [糸の帆: ミシン刺繍の裏面が汚い時のデータ修正方法](https://itonoho.com/embroidery-back/)
- [S] Stitch-length/density sanity values from the same site: manual stitch spacing minimum 0.5 mm (1.5 mm+ is safe); standard density about **4 threads per 1 mm**; runs of ~0.5 mm stitches harden and damage fabric; shrinking a design raises density and messes the bobbin side, so re-tune after resizing. — [糸の帆: 裏面が汚い時のデータ修正](https://itonoho.com/embroidery-back/); [糸の帆: リサイズ](https://itonoho.com/stitch-scale/)

**下縫い / 下打ち (underlay)**
- [S] Purposes: stop slip between backing paper and fabric, raise coverage so fabric does not show through, stabilise fabric against wrinkles/shrink. Types: **エッジラン(ふちランニング)** on the object edge stops the fill edge sinking into the fabric; **ジグザグ** counters shrink and adds density/loft; **タタミ下縫い** "引っ張られるのをせき止める" under large fills. Underlay is sometimes better omitted (e.g., fur-texture fills were done with 下縫いOFF). — [糸の帆: 下縫いの目的と重要性](https://itonoho.com/undersew/); [糸の帆: ネコ刺繍](https://itonoho.com/cat-embroidery/)
- [S] Small text: "1cm以内の文字は、せいぜいランニングステッチ程度で十分。5mm以下なら下縫いを入れないのが無難". — [糸の帆: 下縫いの目的と重要性](https://itonoho.com/undersew/)
- [S] For clusters of small objects where shrink gaps open easily: "最初に全体の下縫いをする" (one global underlay first). — [糸の帆 (search excerpt; page among undersew/donut-sewing articles)](https://itonoho.com/undersew/)
- [S] Direction: a working embroiderer lays the underlay "上から被さるタタミに対して直角方向に、密度を下げて" (perpendicular to the covering tatami, at lower density). — [脱！刺繍屋: 面倒だね](https://nekoshima.exblog.jp/27050068/) (attribution probable; same search also listed [何故にこの角度？](https://nekoshima.exblog.jp/12683313/))
- [S] Knits: unlike wovens, careless underlay ruins the result; fix underlay *before* touching density / stitch length / pull compensation; a messy back is better cured by underlay than by raising top density. — [糸の帆: ニット素材へのミシン刺繍のコツ](https://itonoho.com/knit-embroidery/)
- [S] Brother 刺しゅうPRO: 下打ち can be set on fills, and from Ver.7 also on satin, manual-punch blocks and text; fill underlay density selectable 濃い/標準/薄い; a teacher's advice quoted by a hobbyist: "下打ちが有ると、縫い縮みし難くなったり、特にサテン縫いの部分は、刺繍にボリュームが出ます"; small embroidery may be better without 下打ち. — [Brother FAQ: 刺しゅうPRO Ver.7](https://support.brother.co.jp/j/b/faqend.aspx?c=jp&lang=ja&prod=hf_pro7jp&faqid=faqh00010029_001); [Brother 刺しゅうPRO 8 説明書](https://download.brother.com/welcome/doch010099/pro8im01jp.pdf); [Sweet Embroidery Story](http://sweetembroiderystory.blogspot.com/2014/11/blog-post_21.html)

**縫い順 (sequence) and 一筆書き (pathing)**
- [S] "縫い順" = deciding which part of the design sits on top; "どちらが正解という決まりはなく、デザインによって臨機応変に"; for lettering, not following stroke order but putting the horizontal bars (横棒) on top can look cleaner, though some designs want the vertical on top. — [精研 (Tajima agent) blog: 刺繍データ作成 3](https://www.seiken-kagu8.co.jp/blog/2020051414413773.html); same text at [tajimajapan.com agent page](http://www.tajimajapan.com/agent_w/2020051911370425.html) (横棒 sentence: attribution probable)
- [S] "「刺繍は中から外へ」が一般的です" — colour example 赤→緑→紺; if the outer ring is sewn first, the fabric distortion from the inner stitching "has nowhere to escape" and the fabric warps/bags; finish with the outer radial satin to absorb the distortion. The author titles it "決まりじゃないんだが" (not a rule, many exceptions). For an appliqué-style piece: tack the appliqué fabric, finish the inside embroidery, sew the border last. — [脱！刺繍屋: 決まりじゃないんだが](https://nekoshima.exblog.jp/26534271/)
- [S] Left/right progression taught for a patch: "中心スタートで左へ・・・左端から仕上げて、右へ・・・中心に戻ってくる". — [脱！刺繍屋: ワッペン用刺繍データ作製講座](https://nekoshima.exblog.jp/12306576/)
- [S] How pros build a single path: the basic-course method "create objects in sewing order" dead-ends on complex designs; in the field you first make only the visible top shapes, then reorder, then connect only where needed with running stitches; forcing connections early makes later clean-up hard. — [糸の帆: プロがやってるマニュアルパンチの考え方](https://itonoho.com/hitofudegaki/)
- [S] Wilcom's automatic "ブランチング" is said to be little used by pros because the auto order is not optimal, can add stitches and cause 柄ズレ (registration shift). — [糸の帆: ブランチング](https://itonoho.com/embroidery-branching/); [糸の帆: 最近のポイントとブランチングの違い](https://itonoho.com/nearest-point/)
- [S] Connectors and tie-offs: put the start point inside and let the later fill cover it; hide travel as running under areas to be covered; a running connector has no ほつれ止め and frays if cut, a jump gets tie-offs (use where no thread may show); fewer trims → fewer tie-offs → cleaner look; sold designs usually set the trim threshold so connectors ≤1 mm stay, while some shops leave 4 mm+ 渡り糸. — [糸の帆: ほつれ止めテクニック](https://itonoho.com/anti-fray/); [糸の帆: つなぎ糸（渡り糸）](https://itonoho.com/connectors/)
- [S] Brother 刺しゅうプロNEXT beginner lessons: regroup fills and lines so the same thread colour runs consecutively (fewer thread changes); order parts to avoid cuts — e.g., "腕や尻尾を先に縫い、最後に身体を縫う"; run start/end-point optimisation after reordering, then hand-fix; for same-colour pieces sew nearest-next from top or from bottom; complex logos split into many blocks need trial and error. — [ミシン刺繍倶楽部: 初心者講座5 縫い順について](https://ameblo.jp/embroidery410/entry-12439854264.html); [講座11 縫い始めと縫い終わり](https://ameblo.jp/embroidery410/entry-12442136856.html); [講座6 マニュアルパンチ](https://ameblo.jp/embroidery410/entry-12440101566.html)
- [S] 3D (urethane foam) data, unlike flat data, must be particular about 縫い順 and 縫い方向. — [糸の帆: 3D刺繍](https://itonoho.com/3d-embroidery/)

**重なり (overlap), くり抜き (knock-out), layering**
- [S] Downsides of stacking: wasted thread, bumpy look, stiff fabric, needle breaks, loops/birdnests. Guideline: "2～3オブジェクトくらいは重ねても特に問題ありません". Knock-out is called ドーナツ縫い (Brother), 分解, 中抜き・切り抜き, オーバーラップの削除 depending on software. When knocking out, an exact-size hole opens a gap after shrink, so leave overlap: "生地にもよりますが1～3mm程度重ねておくと良いでしょう". — [糸の帆: ドーナツ縫いで刺繍の重なりをなくそう](https://itonoho.com/donut-sewing/)
- [S] Deliberate layering is a technique (relief, gloss, shading); about 2–3 layers, depends on underlay and density, no universal rule — test. — [糸の帆: ステッチを重ねることで生まれる刺繍の表現](https://itonoho.com/overlap/)
- [S] Brother workflow: arrange the order first, then run 編集 → "重なり削除". — [ミシン刺繍倶楽部: 講座7](https://ameblo.jp/embroidery410/entry-12440969417.html)
- [S] Tajima agent: the final step of data conversion is to "縫い縮みなどを考慮して糸を重ねる部分を作ったりする" (create overlapping parts to allow for shrink); Tajima's entry-level タジマライタープラス does not consider 縫い縮み or 縫い順 — both are manual. — [精研: 刺繍データ変換あれこれ](https://www.seiken-kagu8.co.jp/blog/2020052914001589.html); [精研: タジマライタープラス](https://www.seiken-kagu8.co.jp/blog/2020052816544127.html)

**縫い縮み / 縮み補正 (pull) and 縫い方向 (direction)**
- [S] Shrink occurs basically along the stitch direction: a round design becomes an ellipse; compensation = distort the data the opposite way / let stitches overshoot — "ステッチ方向に円を伸ばし" so it shrinks back to a circle; strength must follow the fabric's stretch direction; in a felt (1 mm) test, compensation without fusible backing beat backing without compensation. — [糸の帆: 丸い刺繍は難しい？](https://itonoho.com/material-puckering/)
- [S] Same design sewn with horizontal vs vertical stitch direction: horizontal shrank left–right, vertical shrank top–bottom, changing the look. — [精研: 刺繍データ作成 4](https://www.seiken-kagu8.co.jp/blog/2020052209075531.html)
- [S] Working embroiderer: the direction the thread spans shrinks and the perpendicular direction *grows*; so make the outline larger on the shrinking side and shave it on the growing side; adjust per fabric and letter size. — [脱！刺繍屋: 面倒だね](https://nekoshima.exblog.jp/27050068/)
- [S] Shop habit: stitch direction varies by design, "うちはカットソーが多いので基本横方向" (mostly knits → default horizontal). — [ajicat (ameblo): 身の縮む思い（縫い縮みの話）](https://ameblo.jp/ajicat/entry-12308676623.html)
- [S] Brother defines 縮み補正 as extending the sewn area in the stitch direction to compensate shrink; dealers warn "かけすぎると細部が崩れる"; example: thin lettering on thick fabric → raise 縮み補正 by about 0.3. — [Brother 刺しゅうPRO 11: 面のぬい方](https://support.brother.co.jp/j/s/sewing_support/htmldoc/ped/im/pro11/ja/PED11_ja/pages/16_1293518.html); [大隅ブラザー blog](http://osumibrotherweblog.blogspot.com/2013/11/proapple.html); [ミシンショップ: 刺しゅうミシンを楽しむための4つのヒント](https://www.mishin-shop.co.jp/feature/index_enjoy.html)
- [S] Same thread colour looks lighter/darker at different stitch angles (light reflection); auto-punch cannot set angles finely, so split the image into parts and set angle per block; for gloss align needle points and use longer stitches, for a natural look scatter them. — [糸の帆: ステッチ角度](https://itonoho.com/stitch-angle/)

**ワッペン (patches)**
- [S] Puncher's patch course: make a run line as the die-cut line, convert it to satin to overcast the edge; "出来るだけ糸切り箇所を少なくした方があとが楽ですので、最初に縁をかがってしまう方がいい"; satin swing width must not be too thin — "素材にもよりますが、2～2.5mmが限界"; guide line about 1 mm inside the die line; base non-woven must be heat-cuttable (polyester/nylon); make data slightly larger than the die. — [脱！刺繍屋: ワッペン用刺繍データ作製講座](https://nekoshima.exblog.jp/12306576/)
- [S] Dealer site: border satin "2.5ミリ以上あると安心"; procedure = appliqué data → guide-line stitch → tack patch → 留め縫い + パイピング → final heat cut; for fray-prone fabric run a thin satin (0.7 mm in the example) before heat-cutting; whole-design outline via Wilcom "簡単オフセット"; rayon top thread/カタン bobbin common on patch borders. — [糸の帆: 綺麗な刺繍ワッペンの作り方](https://itonoho.com/wappen/)
- [S] Hobby lesson: sew an Eステッチ tack first, then the satin border; pre-cut fabric + final satin border looks cleaner than scissor-cut. — [ミシン刺繍倶楽部: ワッペンをきれいに仕上げるには](https://ameblo.jp/embroidery410/entry-12586836507.html)

**Curricula**
- [S] A Wilcom dealer's course list: 基礎編 = マニュアルパンチの基本 (2–3 h), 時短パンチング, ステッチ数値の考え方, レタリング調整; 技法編 = 手縫い風, 3D, フォト, グラデーション (≈1 h each); initial instruction 5 h. Stated learning time: auto-punch ≈ 1 week, manual punch ≈ 1 month to use the basics — but "数日の講習で身につくものではなく" (real skill needs repeated make→sew→check→fix). — [糸の帆: 刺繍ソフト講習カリキュラム](https://itonoho.com/wilcom-training/); [糸の帆: 習得期間](https://itonoho.com/emb-learning/)
- [S] An online 刺しゅうPRO 11 course "丁寧に覚えるマニュアルパンチ①" lists: resizing cautions, 下ぬいの考え方, converting to 一筆書き, 縫い順, 縫い縮み対策. — [ミシン刺繍フェスティバルブログ](https://misinsisyu.com/?p=24138); [course page](https://www.shisyumisin.com/omotugu/1shanbai-2s)

### Inferences
- [?] The Japanese practitioner consensus is explicitly anti-dogmatic ("決まりじゃない", "臨機応変"): defaults exist (inside→out, tatami base under layered detail, horizontal bars on top, underlay ⟂ top stitch) but each is overridden by trim-count or distortion considerations. For automation these are best encoded as **soft costs**, not hard constraints.
- [?] The itonoho "top shapes first, order later, connect last" workflow maps directly onto a program pipeline: (1) object decomposition from visible shapes, (2) precedence graph, (3) path/connector synthesis — and argues against trying to plan pathing during shape extraction.
- [?] "Shrink along stitch direction, growth perpendicular" + "underlay perpendicular to top stitching" is a compact physical model the engine can apply per object from its stitch angle alone.

### Gaps
- No official Tajima (DG/Pulse) Japanese training text or Tajima technical guide was reachable; only an agent's blog. Barudan Japanese material: nothing found.
- 引き補正 as a Japanese term was not attested in results (Brother uses 縮み補正; bloggers say 縫い縮み補正). センターラン was not attested either.
- No Japanese numeric minimum for kanji/kana lettering was found.
- The [文化学園 紀要 paper](https://bunka.repo.nii.ac.jp/record/523/files/001031444_04.pdf) was summarised inconsistently by two searches (one says wider stitch spacing/longer stitch length → more shrink and weft > warp shrink; another says it concerns unavoidable shrink in chemical-lace base dissolving); not usable without reading it.

---

## 3. Chinese: 绣花制版 / 打版 / 打带 training material

### Takeaway
Chinese material is the most *numeric* and rule-list-like: factory/vendor checklists ("15个注意事项", "十八点", "7点") circulate widely (heavily reposted, often garbled). They teach a clear planning order — 由后向前、由简至精、由粗至细 (background→foreground, big simple areas→fine areas, outlines last), layer order overrides colour order, 先打底 then 他他米/平包针 then run/triple-run outlines — and give specific geometry rules not seen in the English notes: object overlap 1.0 mm, "挡针" at 0.3–0.4 mm between same-direction neighbours, "垫针" (single-run pad, 1.0–1.2 mm) where different-direction blocks pull apart, pull back one stitch at the ends and add compensation at the sides, fixed start-point positions by shape, and width-keyed underlay types.

### Cited Findings

**Planning / sequence / layering (顺序 · 分层 · 色序)**
- [S] Decide colour-change order before punching; goal = fewest colour changes. Principle: "由后向前（例从背景到实物），由简至精（例从简单的大区至精细复杂的小区），由粗至细（例后打轮廓）"; same colour within one area is punched in one go. — [成都甄甄绣品: 新手学习绣花制版应该注意的地方](https://lmxhc.com/html/3521781837.html); [东莞先达: 电脑绣花制版新手应该注意的地方](http://www.dgxd.cn/news_content-829394.html)
- [S] Training handout (联科, Guangzhou school): the **upper/lower layer relation of shapes outranks colour order** — colour order must obey shape order; typical order 树叶 → 树枝 → 花瓣 → 花芯; stitch-wise "先打底", then 他他米 and 平包针, then 平针返回 and 三次绣 (outline stitches); symmetric parts must use the same stitch type (if one arm is 平包针 the other must be too). — [联科绣花培训教程: 超级菜鸟解惑篇 (PDF)](https://www.6xiu.com/d/file/embfile/free/soft/6xiucom.pdf)
- [S] "应先由中间开始，绣到一边，然后再绣另一边" (start in the middle, sew to one side, then the other). The same old article: everyone sequences by their own experience; no two punchers do it alike. — [联科绣花网: 绣花打版技巧及绣花相关问题](https://www.6xiu.com/Article/emb/201304/74391.html); [新浪博客: 绣花打版的基本方法](https://blog.sina.com.cn/s/blog_530c258201009uzt.html)
- [S] Vendor tutorial: build separate objects per layer (e.g., a flower as 花瓣 / 叶片 / 枝干); do **not** merge into one layer or later density/colour-order edits mean total rework; order "先底层填充、后表层轮廓，先深色、后浅色" to cut long cross-area jumps; three zones — 轮廓 (平针/人字针), 填充 (榻榻米), 细节; simulate to check stacked stitches, broken corners, excess jumps; test-sew a 10 cm sample on the same fabric. — [好创好科技: 电脑绣花机花样制版调试](http://www.hch2008.com/news/151330.html); [好创好: 花样制版与面料校准](http://www.hch2008.com/news/151334.html)
- [S] Thread maker's planning article: analyse size and colour scheme first; plan the jumps between colours so jump threads are not sewn over (easier trimming); a customary order "先下后上，先右后左" (convention, not a hard rule); stretchy or napped fabric needs firmer underlay and more compensation. — [杭州樱花线业: 浅谈绣花制版的图样规划](https://www.sakurahz.com/id3280933.html). A patent states "先上后下，先右后左" and takes the bottom-layer colour as the first colour unit — **the two sources conflict on up/down**. — [CN106521838A 一种电脑绣花制版方法](https://patents.google.com/patent/CN106521838A/zh)
- [S] Copying from a physical sample (仿版): first scale the image to 1:1 before punching (scaling afterwards deforms the tape); "首先看花样颜色的堆压顺序，接着看同色对象的走线方向" (first read the stacking order of colours, then the stitch direction of same-colour objects); it is re-creation, not tracing. — [CSDN: 电脑绣花制版-仿版的过程与注意事项](https://blog.csdn.net/hongwah/article/details/50670241); [富锦纺 repost](http://www.fujinfang.com/html/zh-detail-75.html)
- [S] Checklist items: colour order in the tape should match the software's colour sequence for easy checking; sew one colour in one pass where possible; **start-point position: 圆形在正上方，方形在右上角，不规则形状在最高处**; on bordered products the outer single-run must overlap itself for a stretch "才不会掉针". — [瑞珂玛 Ricoma: 电脑绣花制版的15个注意事项](https://www.ricoma.cn/cn/ndetail13_663); [Ricoma: 刺绣机打版需要注意的十八点事项](https://www.ricoma.com.cn/about_details.html?id=256)

**Stitch-type choice**
- [S] "在能用平包针的情况下，就不用他他米针" (prefer satin whenever possible — faster, looks good); letters → 平包针, large areas → 他他米. A sibling Ricoma list says "非必要，请勿用踏踏米". — [Ricoma: 做到这7点，你就是一个合格的绣花制版师](https://www.ricoma.cn/cn/ndetail13_427); [Ricoma 十八点](https://www.ricoma.com.cn/about_details.html?id=256)
- [S] 平包针/挨针 = narrow bands; on wide shapes the stitches go loose and cover poorly. 他他米 = large or irregular closed areas, rows offset to avoid visible split lines. Old Tajima tutorial: "平包针不能超过12毫米，不能小于1毫米". Ricoma: blocks **≥12 mm** normally not 平包针. Old Wilcom tutorial: column wider than 7 auto-splits; normal stitch length 0.4–7. 平针 = single run for lines and underlay; 三次绣 = triple pass, mostly for block borders. — [百度百科: 挨针](https://baike.baidu.com/item/%E6%8C%A8%E9%92%88/1795375); [福建绣花网: 田岛绣花打版针法介绍](https://fj.ch66.cn/article/8905.html); [Ricoma: 超实用的基础打版技巧](https://www.ricoma.cn/cn/ndetail13_604); [新浪博客: 威尔克姆教程 第四章](https://blog.sina.com.cn/s/blog_15c0baa290102wgm6.html); [创虹绣花网: 田岛简明教程](https://www.ch66.cn/zlcg_view.asp?id=134)
- [S] Small text by height (single commercial blog, low reliability): 字高 >0.8 cm 平包针; 0.5–0.8 cm 单针; <0.5 cm E形针; avoid 他他米. Chinese characters: a T-shirt platform advises 1–1.2 cm height, more for many-stroke characters (e.g., 14-stroke "嘉" clogs at 1 cm); a POD blog says ≥15 mm; Tajima HK shows 5 mm and 3 mm characters as showcase work, not production norm. — [五五绣花网: 1cm以下小字体](https://www.55xiu.com/1932.html); [T社](https://www.tshe.com/posts/270f2c76); [灵图POD](https://www.ipoddy.cn/blog/11451); [田岛香港](https://www.tajima.com.hk/gsxw/550.html)
- [S] Small letters sewn on top of an already-sewn fill: one underlay line is enough, keep stitches short or the underlay shows. — [丽绣坊: 电脑绣花制版高手应必备的打带知识](http://www.lixiufang.net/baike/258.html)

**打底 / 底线 (underlay)**
- [S] Width-keyed rules: strips **1–5 mm** — the wide underlay must run on the centre ("对中走"); blocks **≥12 mm** — underlay goes once around the shape, plus underlay at an angle opposing the top thread, spacing 2–5 mm; satin **<1 mm** — underlay "必须用锯齿" (zigzag); lock with 0.6 mm run stitches when starting and before a jump; on long-pile fabric add underlay before the die-cut line. — [Ricoma: 超实用的基础打版技巧](https://www.ricoma.cn/cn/ndetail13_604)
- [S] Fabric-keyed: coarse fabric → more underlay; tightly woven fabric → less (too much causes puckers and show-through); large fills: underlay stitch length 3–4 (mm implied); over-wide 平包针 "一定要打底线，因为国产机收缩较大"; a whole block of 他他米 can itself serve as underlay to stop shifting. Underlay must not be too thick; on knits excess can even make holes. — [Ricoma 7点](https://www.ricoma.cn/cn/ndetail13_427); [联科 PDF](https://www.6xiu.com/d/file/embfile/free/soft/6xiucom.pdf); [五五绣花网: 常见问题](https://www.55xiu.com/2014.html)
- [S] Thin fabric anti-pucker underlay in Wilcom ("自动下缝"): single/run type, spacing 1.5–2.0 mm (commercial blog). — [五五绣花网: 轻薄面料打底](https://www.55xiu.com/1905.html)

**Overlap, compensation, neighbours (重叠 · 补偿 · 挡针 · 垫针)**
- [S] "对象之间的重叠为1.0mm". "同向会相吃，应挡针，挡针与应挡物件的距离为0.3—0.4mm" (same-direction neighbours bite into each other → add a blocking run 0.3–0.4 mm from the object). "异向会拉开处应垫针，垫针应用单针，密度为1.0—1.2mm" (where different-direction objects pull apart → pad with single run). "非必要，请勿垫针". Avoid right-angle contact of different directions and complete same-colour overlap; watch object spacing to avoid stitches under 0.9 mm. — [Ricoma 十八点](https://www.ricoma.com.cn/about_details.html?id=256); [Ricoma 15个注意事项](https://www.ricoma.cn/cn/ndetail13_663)
- [S] Push/pull rule: 包针 and 它它米 stick out one stitch at front/back (ends) and shrink in one stitch at both sides, so "前后应内退一针而两侧则应加出缩补偿"; start and end points of 包针/他他米 should use the longest stitch; large 榻榻米 "该挖的要挖掉" (knock out what should be knocked out), mind start/end points and minimise default travel runs underneath. — [联科: 绣花打版技巧](https://www.6xiu.com/Article/emb/201304/74391.html); [Ricoma 15个注意事项](https://www.ricoma.cn/cn/ndetail13_663)
- [S] Borders: run-stitch border sits 0.1–0.3 mm inside the needle points, and extends 0.1–0.3 mm outward along the stitch-angle direction; under a satin border the fill must extend **0.7–2 mm** into the border's zone. Do not add a border around metallic thread (it cuts the thread). — [Ricoma: 超实用的基础打版技巧](https://www.ricoma.cn/cn/ndetail13_604); [联科: 绣花打版技巧](https://www.6xiu.com/Article/emb/201304/74391.html)
- [S] Compensation values quoted (unverified vendor figures): stretch knits 0.8–1.2, woven cotton 0.3–0.5 (mm implied); elastic fabric +5–10 %; compensation depends on fabric stretch *and* size of the filled area; small letters need special care with thread direction. — [好创好](http://www.hch2008.com/news/151330.html); [五五绣花网: 基础常识](https://www.55xiu.com/1443.html); [联科](https://www.6xiu.com/Article/emb/201304/74391.html)

**Density, short stitches, corners (细节取舍)**
- [S] Delete stitches under 0.3 mm (thread-break cause; Tajima DG/ML can auto-delete); standard 埋针 density 0.4 mm, reduce density where stitch length gets short; where layers stack, lower the upper layers' density or delete duplicate stitches; sharp corners pile up — use shorter stitches / smart corners; punch curved and pointed parts in segments. Minimum stitch by machine: new imported 0.3 mm, old 0.5 mm, new domestic 0.4 mm. Avoid 0.1–0.5 mm stitches, overlapping underlay and over-density; leave shrink allowance on right-angled motifs. — [樱花线业: 小针步及密度的处理](https://www.sakurahz.com/id8286414.html); [Ricoma 小针步](https://www.ricoma.cn/cn/ndetail13_724); [Ricoma: 8个制版技巧](https://www.ricoma.cn/cn/ndetail13_746)
- [S] Fabric-keyed density list in the widely reposted "打带知识" article (units inconsistent between reposts; quoted as-is): market goods 平包针 0.7 / 他他米 0.6; long-pile wool 平包针 0.5; corduroy 0.6; washed fabric 0.7; coarse texture 0.4; reversed-colour or export orders go one step denser; keep stitch length constant within a motif; base-layer stitch about 4 mm. — [福建绣花网: 绣花打带知识](https://fj.ch66.cn/article/10840.html); [丽绣坊](http://www.lixiufang.net/baike/258.html)
- [S] Lock stitches (锁针): needed on large letters with long stitches, at borders, and before trims. Final checklist: underlay stitch length, density, stitch types, whether borders are complete, any 露底 (base showing), thin-satin underlay drift, missed small letters/dots/thin lines. — [Ricoma 7点](https://www.ricoma.cn/cn/ndetail13_427)
- [S] Direction: different 绣向 give a badge its relief ("用不同绣向方能体现臂章的立体感"); knit grain changes how stitches sit; choose thread direction to avoid creating pull. — [联科: 绣花打版技巧](https://www.6xiu.com/Article/emb/201304/74391.html)

**章仔 / 臂章 (patches)**
- [S] Border (包边/锁边) width: one Taiwanese maker fixes it at 3.5 mm, another says ≈3 mm and to keep artwork away from the edge; regular shapes get an overlocked border, irregular shapes are laser/heat cut (edge fused); base fabrics 斜纹布 (twill), 毛毡 (felt). — [永丞: 電繡章](https://yoncheng.com.tw/embroidery-patch/); [gifts.world](https://www.gifts.world/product/embroidered-logo-patches/); [百度百科: 绣花徽章](https://baike.baidu.com/item/%E7%BB%A3%E8%8A%B1%E5%BE%BD%E7%AB%A0/12763024) (per-claim attribution approximate)

### Inferences
- [?] The Chinese lists encode a neighbour-interaction model missing from the English notes: classify each pair of touching objects by **relative stitch direction** — same direction → they "eat" into each other (add 挡针 run at 0.3–0.4 mm); different direction → they pull apart (overlap 1.0 mm and, only if needed, 垫针 pad). This is directly computable from object adjacency + stitch angles.
- [?] "前后内退一针、两侧加缩补" is the same push/pull pre-compensation as in English sources but expressed in *stitch units* (one stitch ≈ one row spacing/penetration), which is convenient for an engine working in stitch space.
- [?] "国产机收缩较大" shows compensation/underlay defaults are tuned to machine class in China; a machine-profile factor (not just fabric) may be warranted.
- [?] Many figures are reposts of 2005–2013 forum texts; the density numbers (0.7/0.6) are likely in an old software's unit, not mm spacing in the modern sense — do not import them.

### Gaps
- bilibili, zhihu and 绣花论坛 threads did not surface with usable excerpts; douyin results were video stubs. Structured vendor training outlines (e.g., 华艺/联科 course chapter lists) surfaced only as titles ("5.4 自动打底针技巧与参数").
- "压线/叠边" as named concepts returned little beyond the 1.0 mm overlap and 0.7–2 mm under-border rules; no Chinese source discussed knock-out vs full layering as a policy beyond "该挖的要挖掉".
- The complete 15/18-point lists could not be read; items above are the ones the excerpts exposed, and their numbering is unknown.

---

## 4. Do these traditions teach rules that differ from the English-language ones?

### Takeaway
The fundamentals agree with the English notes (run / satin / tatami by width, underlay first, background→foreground, compensate along the stitch direction). The differences are of emphasis and of specific defaults: larger stated overlaps (JP 1–3 mm, CN 1.0 mm), an explicit direction-pair rule (CN 挡针/垫针), stricter satin caps at some shops (JP 8–9 mm; KR 7–8 mm), a strong "prefer satin over tatami" bias (CN), fixed start-point conventions (CN), and CJK-specific small-text handling (switch to run stitch far earlier than Latin guidance).

### Cited Findings
- [S] Overlap defaults: JP "1～3mm程度" when knocking out ([糸の帆](https://itonoho.com/donut-sewing/)); CN "对象之间的重叠为1.0mm" and fill under satin border 0.7–2 mm ([Ricoma](https://www.ricoma.com.cn/about_details.html?id=256); [Ricoma](https://www.ricoma.cn/cn/ndetail13_604)).
- [S] Knock-out vs layering: JP tolerates stacking "2～3オブジェクト" and teaches layering as an expressive tool, otherwise knock out ([糸の帆 donut](https://itonoho.com/donut-sewing/); [糸の帆 overlap](https://itonoho.com/overlap/)); JP shops put layered detail on a tatami base ([エース刺繍](http://ace-emb.com/publics/index/25/detail=1/b_id=75/r_id=51/); [マツブン](https://www.matsubun.com/embroidery.php)); CN says knock out under large tatami ("该挖的要挖掉") and avoid complete same-colour overlap ([Ricoma](https://www.ricoma.cn/cn/ndetail13_663)).
- [S] Satin width caps: JP shop 0.7–8 mm ([エース刺繍](http://ace-emb.com/publics/index/25/detail=1/b_id=75/r_id=51/)), JP maker tatami from 9 mm ([マツブン](https://www.matsubun.com/embroidery.php)), JP dealer 7 mm garments / 12 mm non-snag ([糸の帆](https://itonoho.com/satin-tatami/)); KR café 1–7~8 mm ([봉제인의쉼터](https://m.cafe.daum.net/bongjaein/8GQY/5?svc=cafeapi)); CN 1–12 mm ([福建绣花网](https://fj.ch66.cn/article/8905.html)).
- [S] Stitch-type bias: CN "能用平包针就不用他他米" / "非必要勿用踏踏米" ([Ricoma](https://www.ricoma.cn/cn/ndetail13_427)); KR study recommends step (tatami) over satin on knits for shrink ([장은정·박명자](https://koreascience.kr/article/JAKO201928862524018.page?lang=ko)).
- [S] Sequencing mnemonics: CN 由后向前 / 由简至精 / 由粗至细, 先深色后浅色, layer order over colour order, 先下后上·先右后左 (conflicting variant 先上后下) ([甄甄](https://lmxhc.com/html/3521781837.html); [好创好](http://www.hch2008.com/news/151330.html); [联科 PDF](https://www.6xiu.com/d/file/embfile/free/soft/6xiucom.pdf); [樱花线业](https://www.sakurahz.com/id3280933.html)); JP 中から外へ, explicitly "not a rule" ([脱！刺繍屋](https://nekoshima.exblog.jp/26534271/)); CN also "由中间开始" ([联科](https://www.6xiu.com/Article/emb/201304/74391.html)).
- [S] Start-point convention by shape (circle top, square top-right, irregular highest point) appears only in CN lists ([Ricoma](https://www.ricoma.cn/cn/ndetail13_663)).
- [S] Patch/border practice: JP puncher says overcast the edge *first* on pre-cut patches to minimise trims, satin ≥2–2.5 mm ([脱！刺繍屋](https://nekoshima.exblog.jp/12306576/)), while the same author's general rule is border last so distortion can escape ([脱！刺繍屋](https://nekoshima.exblog.jp/26534271/)); TW/CN factories quote 3–3.5 mm overlock borders ([永丞](https://yoncheng.com.tw/embroidery-patch/)).
- [S] CJK small text: KR tool <6.5 mm → triple run ([Stella Labs](https://jasu.stellalabs.co.kr/guides)); JP ≤1 cm run is enough, ≤5 mm no underlay ([糸の帆](https://itonoho.com/undersew/)); CN 0.5–0.8 cm single run, 汉字 ≥1–1.2 cm for satin ([五五绣花网](https://www.55xiu.com/1932.html); [T社](https://www.tshe.com/posts/270f2c76)).

### Inferences
- [?] Versus the English notes (overlap usually sub-millimetre to ~1 mm as inset "under" the later object; satin floor 1–1.5 mm; Latin caps ≥4–5 mm in satin): East Asian sources set the **satin→run switch for text at roughly 2× the Latin letter height** (6.5–10 mm), which is the single most important localisation for a Korean product.
- [?] The JP 1–3 mm knock-out overlap is larger than typical English advice because it is stated for hobby/felt/knit contexts with weak stabilising; treat it as an upper bound scaled by fabric stretch, with CN's 1.0 mm as the woven default.
- [?] The apparent contradiction "border first vs border last" resolves by product type: pre-cut/merrowed patch on stable twill → border early is acceptable and saves trims; direct embroidery or appliqué on garment → border last.

### Gaps
- No East Asian source was found comparing itself with Western practice; all differences above are my side-by-side reading.
- 와펜/마크 outline practice in Korea specifically: no source.

---

## 5. Vocational qualification standards that define assessed punching competencies

### Takeaway
No national occupational standard specific to embroidery digitizing was found in any of the three countries. China has the nearest formal text: a Ministry of Education higher-vocational teaching standard (2025) that requires command of 1–2 电脑刺绣制版 programs, plus a group standard listing 编程制版 as a process step. For Korea (NCS, 자수기능사) and Japan (技能検定) the searches returned nothing on punching — reported as not found, not as non-existent.

### Cited Findings
- [S] China — 教育部《刺绣设计与工艺专业教学标准（高等职业教育专科）》(posted 2025-02): graduates must "掌握1～2 种电脑刺绣制版软件的操作方法，能够运用电脑刺绣软件完成绣花制版"; target posts include 电脑刺绣制版助理 and 电脑绣花制版师; typical work process: trend research → draw the computer-embroidery artwork → 制版 → machine embroidery → finishing. — [教育部 PDF](http://www.moe.gov.cn/s78/A07/zcs_ztzl/2017_zt06/17zt06_bznr/bznr_zyjyzyjxbz/gdzyjy_zk/zk_whysdl/whysdl_yssjl/202502/P020250207548402330215.pdf); [知乎 专业简介](https://zhuanlan.zhihu.com/p/635537480)
- [S] China — a Hunan vocational college's industry survey proposes assessed abilities such as "电脑刺绣图案打样与机绣面料弹性测试能力" (sampling + testing fabric elasticity) and "能熟练的运用一种以上的机绣针法进行电脑刺绣制版的能力", and notes a shortage of 制版 talent. — [湖南工艺美术职业学院 调研论证 PDF](https://sgzw.hnmeida.com.cn/__local/0/85/C2/B5C0D617C06330F975054B2E3A5_604529FB_6BD55.pdf?e=.pdf)
- [S] China — group standard T/DCGZMX 002-2022 (苗绣机器刺绣) lists a 编程制版 step: program and make the tape according to the design's shapes and the chosen 绣法针法. — [国家标准馆](https://www.ndls.org.cn/standard/detail/12f921612745d0241cd37b21aa0b6a63)
- [S] China — searches of 国家职业技能标准 returned only adjacent occupations: 服装制版师 6-05-01-01 (garment pattern-making, not embroidery) and 缝制机械装配调试工 6-21-03-00 (assembling/servicing embroidery machines). — [人社部 服装制版师](https://chinajob.mohrss.gov.cn/upload/resources/jnbzpdf/4ccc6a76ab911f3f490a0c.pdf); [人社部 缝制机械装配调试工](https://www.mohrss.gov.cn/xxgk2020/fdzdgknr/qt/fzcwjxx/202112/W020211227599132333963.pdf)
- [S] Japan — 技能検定 result pages (133 occupations) surfaced with no embroidery/パンチング category in the excerpts; the only industry body seen was 日本ジャガード刺繍工業組合 (promotion, no qualification mentioned). — [厚労省 技能検定 資料](https://www.mhlw.go.jp/content/11806001/001737198.pdf); [公募ガイド press release](https://koubo.jp/press-release/prtimes/c193454_r2)
- [S] Korea — searches on ncs.go.kr material and 자수기능사 returned only generic NCS/qualification documents; no 능력단위 or 출제기준 text mentioning 컴퓨터자수 펀칭 was exposed. — [NCS 교육과정 가이드라인](https://www.ncs.go.kr/ve/guide/ncsEduGuide.pdf); [Q-Net](https://q-net.or.kr/crf011.do)

### Inferences
- [?] In all three countries punching competence is certified de facto by software vendors/dealers (Wilcom, Tajima, Brother courses) and by shop apprenticeship, not by the state; there is no authoritative competency list to copy as a spec. The Chinese college wording ("sample and test fabric elasticity") is the closest thing to an assessed judgment skill — and it is about the sew-out loop, not layer splitting.

### Gaps
- Could not query ncs.go.kr, q-net.or.kr or 고용24 한국직업사전 directly (hosts blocked); whether an NCS 능력단위 for 자수 디자인/컴퓨터자수 exists, and whether 한국직업사전 has a "자수펀칭원" entry, remains **unverified** — worth a manual check by the user.
- Japanese 職業能力評価基準 and Chinese provincial/专项职业能力 (e.g., "电脑绣花制版" 专项能力考核规范) were not found either way.

---

## 6. Korean–Japanese–Chinese–English glossary of punching terms

Cell tags: plain = attested in a search excerpt this session **[S]**; *italic†* = not attested this session, my background knowledge or the brief's wording **[?]**; "—" = nothing found.

| Concept (EN) | 한국어 | 日本語 | 中文 | Note |
|---|---|---|---|---|
| digitizing / punching | 펀칭, 디지타이징 | パンチング, 刺繍データ作成 | 制版, 打版, 打带 | CN "版带/花版" = the design file ("tape") |
| digitizer | 펀칭사, *펀쳐†* | *パンチャー†* | 制版师, *打版师†* | |
| manual vs auto digitizing | 수작업 펀칭 / 자동 트레이싱 | マニュアルパンチ / オートパンチ | *手动制版 / 自动制版†* | |
| run stitch | 런닝(러닝) 스티치; 밑박음질 (2000 paper uses it for "Running") | 走り縫い, ランニング, ステッチ縫い | 平针, 单针, 走针 | CN 平针 ≠ 平包针 |
| triple run / bean | 트리플 런닝, 빈 스티치, 3중 러닝, 트리플스티치 | *三重縫い†* (Brother: 走り縫いの回数) | 三次绣 | |
| satin / column | 사틴·새틴, 지그재그 스티치; 박음질 (paper); 직자수 (earlier notes) | サテン縫い, サテン打ち, 振り縫い(フリ縫い) | 平包针, 包针, 挨针 | |
| satin width | 폭 | フリ幅, 振り幅 | 栏宽 | |
| tatami / fill | 다다미·타타미, 스텝, 새틴 필; 누비기 (paper) | タタミ縫い, タタミ打ち, 埋め縫い | 他他米, 它它米, 榻榻米, 踏踏米 | CN "埋针/埃针" seen once with density 0.4 mm — meaning unclear |
| underlay | 밑박음(질), 밑작업, 언더레이; *밑박기†*; *지누이†* (attested only as sewing "초벌박기") | 下打ち (Brother), 下縫い | 打底, 底线, 底针, 铺底, 下缝(自动下缝) | CN 底线 also means bobbin thread — context! |
| edge-run underlay | — | エッジラン, ふちランニング | 底线绕图形一周 (description) | |
| centre-run underlay | — | *センターラン†* | 底线对中走 (description) | |
| zigzag underlay | 밑박음 지그재그 | ジグザグ | 锯齿 (底线) | |
| pull compensation | 당김 보정, 풀보정 | 縮み補正 (Brother); *引き補正†* | 收缩补偿, 缩补, 伸缩补偿, 拉力补偿 | |
| pull / shrink | 당김, 수축 | 縫い縮み | 收缩 | |
| blocking run between same-direction neighbours | — | — | 挡针 | CN-specific concept |
| padding run where blocks pull apart | — | — | 垫针 | CN-specific concept |
| density | 밀도 | 密度, 糸密度 | 密度 | |
| stitch count | 침수, 땀 수 | *針数†* | 针数 | |
| stitch length | 땀 길이, 땀폭 | ステッチ長, ピッチ | 针步, 针距 | |
| stitch angle / direction | *스티치 방향†* | 縫い方向, ステッチ角度, 糸方向 | 针迹方向, 绣向 | |
| sequence / colour order | 작업 순서, 색 순서 | 縫い順 | 顺序, 色序, 换色顺序 | |
| overlap | *겹침†* | 重なり, 重ね, オーバーラップ | 重叠; *压线·叠边†* | |
| knock-out (remove hidden overlap) | — | ドーナツ縫い, くり抜き, 中抜き, 重なり削除 | 挖 (挖掉) | |
| jump / connector | *점프†* | ジャンプ, 渡り糸, つなぎ糸 | 跳针, 跳线 | CN 跳针 can also mean skipped stitch |
| trim | *사절·트림†* | 糸切り | 剪线 | |
| tie-in / tie-off (lock) | 고정 땀 | 止め縫い, 返し縫い, ほつれ止め | 锁针 | |
| single continuous path | — | 一筆書き | — | |
| start point | — | 縫い始め, 始点 | 起针点 | |
| short stitches | — | — | 短针步, 小针步 | |
| E-stitch | — | Eステッチ | E字形针, E形针 | |
| registration shift | 어긋남 | 柄ズレ | 走位 | |
| puckering | 퍼커링, 우글거림 | パッカリング, シワ | 起皱 | |
| base showing through | — | 透け | 露底 | |
| test sew-out | 샘플, 샘플테스트 | 試し縫い | 试绣, 打样 | |
| patch | 와펜 | ワッペン | 绣花章, 章仔, 臂章, 布章 | |
| overcast patch border | 메로우 테두리; *오바로크†* | 縁かがり, パイピング | 包边, 锁边 | |
| heat / laser cut edge | 레이저 커팅 | ヒートカット | 激光切, 切边 | |
| appliqué | *아플리케†* | アップリケ | 贴布绣 | |
| 3D puff | 3D 엠보, 입체 고무자수 | 3D刺繍 (ウレタン) | 立体绣 | |
| backing / stabiliser | 심지, 접착(부직포) | 接着芯, 下紙, 安定紙 | 衬底 | |
| worksheet (colour order + count) | 플로타 자수 | — | *工艺单†* | |
| 사시, 오도리 (asked in brief) | **not found** | — | — | meaning unverified; not guessed |

---

## 7. Rules that could be automated directly

Each rule: IF condition → THEN action — source — tag. All are single-source rules of thumb from search excerpts ([S]); numbers are starting defaults to be tuned by sew-out. Rules I composed from sources are marked [?].

**A. Stitch type by geometry**
1. IF local width < ~0.7–1 mm → run stitch (double it if one pass looks weak); 0.7/1 mm ≤ width ≤ W_max → satin; width > W_max → tatami. W_max = 7 mm on snag-prone garments, 8–9 mm shop default, 12 mm absolute/non-snag. — [エース刺繍](http://ace-emb.com/publics/index/25/detail=1/b_id=75/r_id=51/); [マツブン](https://www.matsubun.com/embroidery.php); [糸の帆](https://itonoho.com/satin-tatami/); [봉제인의쉼터](https://m.cafe.daum.net/bongjaein/8GQY/5?svc=cafeapi); [福建绣花网](https://fj.ch66.cn/article/8905.html) — [S]
2. IF a shape could be either satin or tatami (width ≤ W_max) → prefer satin. — [Ricoma 7点](https://www.ricoma.cn/cn/ndetail13_427) — [S]
3. IF fabric is knit AND width is near W_max → prefer tatami/step (less shrink than satin at the same width). — [장은정·박명자 2019](https://koreascience.kr/article/JAKO201928862524018.page?lang=ko) — [S] (rule wording mine [?])
4. IF width > ~10 mm AND softness/stitch-count matters → offer wide-pitch "intermediate" fill instead of full tatami. — [つくまど](https://tsukumado.com/column/436/) — [S]
5. IF two parts are mirror-symmetric counterparts (left/right arm) → force the same stitch type on both. — [联科 PDF](https://www.6xiu.com/d/file/embfile/free/soft/6xiucom.pdf) — [S]
6. IF a tatami region's edge will read as blurry → add a satin border on top. — [糸の帆 (attribution uncertain)](https://itonoho.com/satin-tatami/) — [S]

**B. CJK / small lettering**
7. IF Hangul letter height < 6.5 mm → triple run instead of satin; treat 7 mm as minimum for name tags/cap sides. — [Stella Labs](https://jasu.stellalabs.co.kr/guides) — [S] (tool's own unvalidated default)
8. IF text height ≤ 10 mm → run stitch is sufficient; IF ≤ 5 mm → no underlay. — [糸の帆: 下縫い](https://itonoho.com/undersew/) — [S]
9. IF 汉字 height > 8 mm → satin; 5–8 mm → single run; < 5 mm → E-stitch; never tatami for small text; warn below 10–12 mm for many-stroke characters. — [五五绣花网](https://www.55xiu.com/1932.html); [T社](https://www.tshe.com/posts/270f2c76) — [S] (low reliability)
10. IF small letters sit on top of an already-sewn fill → one centre underlay line only, short stitches. — [丽绣坊](http://www.lixiufang.net/baike/258.html) — [S]
11. IF stroke crossing in lettering → default horizontal bar on top (overridable). — [精研/Tajima agent](https://www.seiken-kagu8.co.jp/blog/2020051414413773.html) — [S]

**C. Underlay**
12. IF satin width < 1 mm → zigzag underlay; IF 1–5 mm → centre-line underlay; IF block ≥ 12 mm (fill) → edge run once around + cross-angle underlay at 2–5 mm spacing. — [Ricoma 基础打版技巧](https://www.ricoma.cn/cn/ndetail13_604) — [S]
13. IF large fill → tatami-type underlay laid perpendicular to the top stitch angle at reduced density. — [脱！刺繍屋](https://nekoshima.exblog.jp/27050068/); [糸の帆](https://itonoho.com/undersew/) — [S]
14. IF fabric is coarse/loose → more underlay; IF tightly woven → less; IF knit → design underlay first, before touching density or compensation. — [Ricoma 7点](https://www.ricoma.cn/cn/ndetail13_427); [糸の帆: ニット](https://itonoho.com/knit-embroidery/) — [S]
15. IF a cluster of many small adjacent objects → one global underlay under the whole cluster first. — [糸の帆](https://itonoho.com/undersew/) — [S]
16. IF satin is "over-wide" (near W_max) → underlay mandatory. — [Ricoma 7点](https://www.ricoma.cn/cn/ndetail13_427) — [S]

**D. Sequence**
17. Precedence: object lower in the visual stack sews first; **layer order overrides colour grouping**. — [联科 PDF](https://www.6xiu.com/d/file/embfile/free/soft/6xiucom.pdf); [精研](https://www.seiken-kagu8.co.jp/blog/2020051414413773.html) — [S]
18. Within precedence: background → subject; large simple areas → small fine areas; outlines last (由后向前, 由简至精, 由粗至细); per object: underlay → tatami/satin → run/triple-run outlines. — [甄甄绣品](https://lmxhc.com/html/3521781837.html); [联科 PDF](https://www.6xiu.com/d/file/embfile/free/soft/6xiucom.pdf) — [S]
19. Spatial default: inside → outside (centre first, then one side, then the other); enclosing borders/rings last so distortion can escape. — [脱！刺繍屋](https://nekoshima.exblog.jp/26534271/); [联科](https://www.6xiu.com/Article/emb/201304/74391.html) — [S]
20. Exception: IF product = pre-cut/overcast patch on stable base → border may be sewn first to cut trims. — [脱！刺繍屋: ワッペン講座](https://nekoshima.exblog.jp/12306576/) — [S]
21. Objective after constraints: minimise colour changes, sew one colour in one pass, tie-break darker before lighter. — [甄甄绣品](https://lmxhc.com/html/3521781837.html); [好创好](http://www.hch2008.com/news/151330.html); [Ricoma](https://www.ricoma.cn/cn/ndetail13_663) — [S]
22. Pipeline order: generate top-visible objects first → reorder → add running connectors only where needed (do not path while drawing). — [糸の帆: 一筆書き](https://itonoho.com/hitofudegaki/) — [S]
23. Start point: circle → top; rectangle → top-right; irregular → highest point; hide start points inside areas a later fill covers. — [Ricoma 15个注意事项](https://www.ricoma.cn/cn/ndetail13_663); [糸の帆: ほつれ止め](https://itonoho.com/anti-fray/) — [S]
24. Connector choice: IF travel will be covered → running connector; IF it would show → jump with tie-offs; trim threshold 1 mm (retail-quality) to 4 mm (production). — [糸の帆: つなぎ糸](https://itonoho.com/connectors/) — [S]

**E. Overlap / knock-out / neighbours**
25. IF stacked objects at a point ≤ 2–3 → allow layering; IF more → knock out the hidden part (ドーナツ縫い / 挖). — [糸の帆: ドーナツ縫い](https://itonoho.com/donut-sewing/); [Ricoma](https://www.ricoma.cn/cn/ndetail13_663) — [S]
26. WHEN knocking out → keep overlap: 1.0 mm default (woven), up to 1–3 mm on stretchy/soft fabric. — [Ricoma 十八点](https://www.ricoma.com.cn/about_details.html?id=256); [糸の帆](https://itonoho.com/donut-sewing/) — [S]
27. IF a fill meets a satin border → extend the fill 0.7–2 mm under the border. — [Ricoma 基础打版技巧](https://www.ricoma.cn/cn/ndetail13_604) — [S]
28. IF two adjacent objects have the same stitch direction → insert a blocking run (挡针) 0.3–0.4 mm from the boundary; IF different directions and a gap is predicted → overlap, and only if still needed add a single-run pad (垫针, 1.0–1.2 mm). — [Ricoma 十八点](https://www.ricoma.com.cn/about_details.html?id=256) — [S]
29. IF layers stack → reduce density of upper layers or delete duplicate underlay under them. — [樱花线业](https://www.sakurahz.com/id8286414.html); [Ricoma 8个技巧](https://www.ricoma.cn/cn/ndetail13_746) — [S]

**F. Compensation / direction**
30. Per object: lengthen along the stitch direction (pull) and shorten by ~one stitch at the two ends across it (push) — "前后内退一针，两侧加缩补"; circle → pre-stretch into an ellipse along the stitch angle. — [联科](https://www.6xiu.com/Article/emb/201304/74391.html); [糸の帆](https://itonoho.com/material-puckering/); [脱！刺繍屋](https://nekoshima.exblog.jp/27050068/) — [S]
31. Compensation amount = f(fabric stretch, filled-area size): woven ≈ 0.3–0.5, stretch knit ≈ 0.8–1.2 (mm, vendor figures); cap it — too much destroys detail. — [好创好](http://www.hch2008.com/news/151330.html); [大隅ブラザー](http://osumibrotherweblog.blogspot.com/2013/11/proapple.html) — [S]
32. IF fabric is knit/cut-and-sew AND no artistic reason otherwise → default fill direction horizontal. — [ajicat](https://ameblo.jp/ajicat/entry-12308676623.html) — [S] (one shop's habit)
33. Adjacent same-colour regions → assign different stitch angles to separate them visually (light reflection) and give relief. — [糸の帆: ステッチ角度](https://itonoho.com/stitch-angle/); [联科](https://www.6xiu.com/Article/emb/201304/74391.html) — [S]

**G. Stitch hygiene / patches**
34. Delete stitches < 0.3 mm (floor 0.3/0.4/0.5 mm by machine class); avoid sub-0.9 mm slivers between objects; split sharp corners/curves into segments; reduce density where stitch length shortens. — [樱花线业](https://www.sakurahz.com/id8286414.html); [Ricoma 十八点](https://www.ricoma.com.cn/about_details.html?id=256) — [S]
35. Add lock stitches on long-stitch large letters, at borders and before every trim (0.6 mm runs at start and before a jump). — [Ricoma 7点](https://www.ricoma.cn/cn/ndetail13_427); [Ricoma 基础打版技巧](https://www.ricoma.cn/cn/ndetail13_604) — [S]
36. Patch border: satin overcast ≥ 2–2.5 mm (heat-cut) / 3–3.5 mm (overlock look); guide line ~1 mm inside the cut line; overlap the closing run of a border so it does not unravel; no border around metallic thread. — [脱！刺繍屋](https://nekoshima.exblog.jp/12306576/); [糸の帆](https://itonoho.com/wappen/); [永丞](https://yoncheng.com.tw/embroidery-patch/); [Ricoma](https://www.ricoma.cn/cn/ndetail13_663); [联科](https://www.6xiu.com/Article/emb/201304/74391.html) — [S]
37. Pre-flight check list: missing/incomplete borders, 露底 (uncovered base), underlay drifting outside thin satin, dropped small letters/dots/thin lines, stacked-density hot spots, excess jumps. — [Ricoma 7点](https://www.ricoma.cn/cn/ndetail13_427); [好创好](http://www.hch2008.com/news/151330.html) — [S]

### Gaps (for this rule list)
- None of rules 1–37 was verified on a full page; several come from reposted forum texts with garbled numbering. Before coding, the highest-value pages to read in full (need network allowlisting) are: itonoho.com (undersew, donut-sewing, hitofudegaki, satin-tatami, material-puckering), nekoshima.exblog.jp (26534271, 12306576, 27050068), ricoma.cn (ndetail13_663, _604, _427) / ricoma.com.cn (id=256), 6xiu.com (6xiucom.pdf, 74391), seiken-kagu8.co.jp (刺繍データ作成 1–4), m.cafe.daum.net/bongjaein/8GQY/5, jasu.stellalabs.co.kr/guides, koreascience.kr JAKO201928862524018.
- No rule was found in any of the three languages for *how to split artwork into objects* beyond "one object per layer/part (petal, leaf, stem); do not merge" and "split satin strokes into separately-angled blocks"; object decomposition remains the least-documented judgment.
