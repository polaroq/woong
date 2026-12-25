# East Asian primary pages actually read: what Japanese, Chinese and Korean punching lessons teach (rules, numbers, sources)

Companion to `east_asia_sources.md` (which was built from search snippets only). This file records what was **read on the fetched pages themselves** once the sites became reachable, and corrects the earlier file where the page says something different.

**Evidence tags**
- **[V]** = I read it on the fetched page (URL given).
- **[S]** = search-result snippet only (Naver blog-tab snippets; the blog page itself was not reachable).
- **[?]** = my inference / interpretation.

**How to read the numbers.** Every number below is one author's rule of thumb. Japanese numbers come from one working shop that sells Wilcom ES training (糸の帆 / itonoho). Chinese numbers come from Ricoma China's "打版技巧" articles, which are **reposted web text** (most carry the footer "文章部分图片和文字来源于网络") and are internally inconsistent in places. Korean numbers are snippet fragments. Treat all of them as starting defaults to be tuned by sew-out.

---

## 0. What was reachable, and how thin each tradition is

| Site | Result | What it yielded |
|---|---|---|
| itonoho.com (糸の帆, JP) | Reachable. Sitemap lists 123 posts + 17 pages; all downloaded. | 44 pages read in full, ~20 more read with a keyword filter, the rest scanned and found to have no punching content (machine reviews, prices, shop news). This is the richest source by far. |
| www.ricoma.cn (瑞珂玛, ZH) | Reachable. News listing classes 13 and 14 (341 titles) enumerated. | 30 articles read; about 10 contain real 制版/打版 rules. Two 2026 articles (`13_1084`, `13_1113`) are image-only, no text. |
| www.6xiu.com (联科/六绣, ZH) | Reachable but **thin**. The old tutorial paths are gone (`/Article/emb/201304/74391.html` → 404, `/Article/` → 403, `6xiucom.pdf` → 404). The site is now a pattern-download and classifieds site. | Only the training-school curriculum pages were readable (course structure and syllabus topic list, no rule text). |
| nekoshima.exblog.jp (脱！刺繍屋, JP) | **Unreachable.** The site's CloudFront returned 403 "Request blocked" on the home page and on article `/12306576/`. Tried once, moved on, no workaround. | Nothing. All nekoshima rules in the earlier file stay **[S] unverified**. |
| search.naver.com (KR) | Reachable, snippets only. 38 queries on the blog tab → 610 unique result URLs, ~128 relevant. | Fragments only. `blog.naver.com` pages are not reachable, so **no Korean page was read**. |
| ricoma.com.cn (the "十八点" page, id=256), seiken-kagu8.co.jp, cafe.daum.net, etc. | Not on the allowed list → not fetched. | Earlier-file rules attributed to them stay [S]. |

**Plain statement on Korean material:** nothing Korean was read as a page. Everything Korean in this file is a 1–3 sentence search snippet, usually truncated mid-sentence, mostly from shop blogs advertising their work. It is enough to confirm vocabulary and a handful of habits; it is not enough to state "what Korean courses teach". The Korean snippets also show that Korean learners themselves say the same: one learner blog writes that there are few places that teach "언더레이를 어떨 때 사용해야 하고, 각 스티치 별 length 최대/최솟값은 얼마이고 … 어떤 순서로 해야 하는지" [S] (https://blog.naver.com/izasu_40/224122571604).

---

## 1. Planning before any stitch is made

**Rules**
- Before punching: assign colours, decide the stitch type of each part, and set the real sewn size. [V] (https://www.ricoma.cn/cn/ndetail13_604)
- Study the picture first: form, colours, countable details (example given: count the stripes of the US flag before starting). [V] (https://www.ricoma.cn/cn/ndetail13_427)
- On receiving artwork, **measure the thinnest and the widest parts first** to predict stitch length, and decide per part: "これならサテンで振っても大丈夫そうとか、この細さはランニングで表現しないと厳しいな". Parts that cannot be expressed must be simplified or changed during digitizing. "ステッチ長の確認作業は地味に重要な工程". [V] (https://itonoho.com/measuring-tools/)
- Work with a 10 × 10 mm grid always on and check at 1:1 zoom often; zoomed-in views mislead beginners about what is sewable. [V] (https://itonoho.com/measuring-tools/)
- A design is engineered for one size. Scaling without recalculation makes it sparse (up) or over-dense (down, "最悪下糸もぐちゃぐちゃ"); after a resize, redo stitch count, density **and underlay and pull compensation**. Machine files (.dst) are "せいぜい5％程度まで" scalable; .pes about 20 % per step in 刺しゅうPRO. [V] (https://itonoho.com/stitch-scale/)
- A design is also engineered for one product: "アイテムごとにデータを変えなければいけない". [V] (https://itonoho.com/emb-learning/) Fabric presets in Wilcom change three things per fabric: stitch length/spacing, pull compensation, underlay type, separately for four object classes (タタミ/プログラムスプリット, 幅広サテン, 幅狭サテン, レタリング). [V] (https://itonoho.com/auto-fabric/)
- Simplify tiny designs instead of forcing detail: fewer spots, drop legs/antennae, consider deleting the outline ("アウトラインを消すことで縫いずれもなくなります"). [V] (https://itonoho.com/embroidery-back/)
- Shrink-prone base materials need the artwork itself enlarged: water-soluble lace +110 %, hexagonal mesh +110 %, 定型沙 110 % or 107 %, Swiss mesh +110 %. [V] (https://www.ricoma.cn/cn/ndetail13_735)
- Korean shops tell customers the thinnest line must be ≥ 1 mm or it will clump. [S] (https://blog.naver.com/nomincustom/224524659050, https://blog.naver.com/standard_custom/224477900849)

---

## 2. Splitting artwork into objects and layers

This remains the least-documented judgment in all three languages. What the pages do say:

- Trace the artwork **part by part with the fill in mind** ("埋め縫いを意識しながらパーツごとに分けてトレース"). Horse example: head / body / hair as separate parts, then shadow areas as several separate blocks; regions without an outline are drawn as fill shapes only. [V] (https://itonoho.com/photo-trace/)
- Split into parts **before** auto-conversion so that each block can receive its own stitch angle ("素材作りの段階で読み込みやすく編集しやすいデータ"). [V] (https://itonoho.com/stitch-angle/)
- One written stroke is not one object: the kana 「さ」 looks like 2 strokes but is about 4 column objects. [V] (https://itonoho.com/font-transformation/)
- Curved or pointed shapes must be punched in **segments** ("分段打"); one segment cannot keep stitches even. Narrow shapes get a tilted angle line. [V] (https://www.ricoma.cn/cn/ndetail13_746) "要懂得四种角的分段打法" (know the four ways of segmenting corners; the four are not listed on the page). [V] (https://www.ricoma.cn/cn/ndetail13_604)
- Use column tools (two-sided input) where the digitizer must control where stitches converge, and free-shape fill tools for areas; beginners overuse free shapes. [V] (https://itonoho.com/line-stitch/)
- Large fashion motifs: "分片打法" (punch in panels). "看出图形的立体对象进行走线打版" (see the 3-D form of the object and route stitches accordingly). [V] (https://www.ricoma.cn/cn/ndetail13_604)
- Very small repeated features must each be drawn separately (teeth 0.1–2 mm in a 1 cm design). [S] (https://blog.naver.com/spacetania/224449218838)
- Object order and stitch grain together decide how overlaps look: "레이어 순서에 따라 겹치는 모양이 미세하게 달리 표현되기 때문에 개체 순서와 스티치 결을 살려 작업". [S] (https://blog.naver.com/spacetania/224509127862)

**Gap:** no page gives a procedure for deciding where one object ends and the next begins beyond "per part / per stroke segment / per angle block".

---

## 3. Stitch types and when to use each

### 3.1 The three basics
- Running (ランニング / 单针·平针 / 런닝): outlines, fine detail, underlay, connectors. Variants: single, triple, backstitch, motif. [V] (https://itonoho.com/satin-tatami/, https://www.ricoma.cn/cn/ndetail13_538)
- Satin (サテン / 平包针·包针·挨针 / 사틴): edge-to-edge stitches; clear outlines and small-area fills; letters and patch borders are mostly satin; glossy because stitches are long. Too long → snags; on wide shapes the stitches become fluffy and loose. [V] (https://itonoho.com/satin-tatami/, https://www.ricoma.cn/cn/ndetail13_538)
- Tatami (タタミ / 他他米·它它米·榻榻米 / 다다미): large or irregular closed areas; offset rows avoid visible split lines; fewer snags, less gloss, so vary the angle or add curves for relief. [V] (same two pages)

### 3.2 Width thresholds
- Satin ↔ tatami boundary: "だいたい5～10mmくらいを境に". Maximum stitch length guide: **7 mm on clothing and other snag-prone items, 12 mm where there is no snag risk**. Otherwise the choice is "基本的には見た目の好み". [V] (https://itonoho.com/satin-tatami/)
- Chinese banding: strips 1–5 mm wide → satin with centre underlay; ≥ 5 mm → satin still usual ("面线通常平包针"), underlay amount by fabric; blocks ≥ 12 mm → normally not satin. [V] (https://www.ricoma.cn/cn/ndetail13_604)
- Prefer satin whenever it is possible: "在能用平包针的情况下，就不用他他米针" (reasons given: saves time, easy to sew, looks good); letters normally satin, fills normally tatami. [V] (https://www.ricoma.cn/cn/ndetail13_427) "打字时能用包针尽量用包针". [V] (https://www.ricoma.cn/cn/ndetail13_663)
- In the **narrow part of a tatami** shape, switch to satin ("在榻榻米狭窄部分，应该使用平包针"). [V] (https://www.ricoma.cn/cn/ndetail13_746)
- Too thin for satin → running; if one pass looks weak, sew it double or as triple run, and when doubling, offset the needle points so the second pass does not pierce the first thread. [V] (https://itonoho.com/embroidery-back/)
- On very small designs, columns become clutter; replace them with simple running. [V] (https://itonoho.com/embroidery-back/)
- Korean: tatami "넓은곳에!! 넓은곳을 사틴으로 메꾸는데는 한계가 있다" (wide satin shrivels and deforms once unhooped). [S] (https://blog.naver.com/chokhn/120124217594) Cap shop: "디자인이 굵기가 0.7mm 미만은 얇은스티치로 해야" (below 0.7 mm → run). [S] (https://blog.naver.com/tkacht422/223754547948) Tatami lettering has about twice the stitch count of satin and puckers more, so garment text should be satin. [S] (https://blog.naver.com/liverpea/221508979655) A dissenting practitioner: "넓은 면은 다다미를 넣어야해? 이런거 공식 아님" — wide satin is acceptable if reinforced with a centre run or decorative stitches on top. [S] (https://blog.naver.com/embme/223456136902)

### 3.3 Other stitch types mentioned
- Manual single stitch (手动单针): no needle points between input points; used as a short no-trim connection. [V] (https://www.ricoma.cn/cn/ndetail13_538)
- E-stitch (E字针): comb-shaped; for borders, especially appliqué edge covering, or loose fills; insert a few single-run stitches so the E follows the edge. [V] (https://www.ricoma.cn/cn/ndetail13_538)
- Program split / patterned tatami: decorative; use on emphasised parts, not the whole design. [V] (https://itonoho.com/program-split/)
- Motif fill: no underlay, light, can be layered without bulk; motif size 5–10 mm. Cross-stitch fill: underlay and pull compensation are switched off automatically. [V] (https://itonoho.com/motifs/, https://itonoho.com/cross-stitch/)
- Needle-point placement as a design tool: aligning the needle points of a tatami along leaf veins or fin rays draws visible lines without any extra running stitch (works even at about 2 cm). Wilcom default tatami offset fraction A 0.25 / B 0.25. [V] (https://itonoho.com/stitch-point/, https://itonoho.com/pattern/)
- Thin lines in logos should not be left as bare running stitch in patches ("로고 디자인에서는 저런 런닝 스티치 기법은 되도록 사용안하는 것이 좋읍니다"). [S] (https://mydesigncap.tistory.com/16859706)

---

## 4. Stitch direction

- Same angle on every part = flat "ベタ塗"; giving each stroke or block its own angle gives brush-like relief and makes overlaps read clearly. Angle changes apparent brightness, so one thread colour can show several tones. Inserting satin between differently-angled tatami blocks adds relief; using a slightly darker thread in the satin parts enriches it. [V] (https://itonoho.com/stitch-angle/)
- "注意绣向, 不同绣向体现臂章立体感" (direction differences give an emblem its relief). [V] (https://www.ricoma.cn/cn/ndetail13_663)
- Avoid two adjacent objects meeting at exactly 90° with different directions, and avoid a different-colour object lying fully on top of another with exactly the same direction ("尽量避免正直角异向, 以及完全同向异色重迭"). [V] (https://www.ricoma.cn/cn/ndetail13_663)
- Shrink acts along the stitch direction and pushes out across it, so direction choice decides where compensation is needed (see §7). [V] (https://itonoho.com/material-puckering/)
- Looping threads: a data-side cause is "ステッチの角度が悪い" → try changing the stitch direction from vertical to horizontal. [V] (https://itonoho.com/thread-loop/)
- Narrow shape → tilt the angle rather than stitching straight across. [V] (https://www.ricoma.cn/cn/ndetail13_746)
- Gloss wants aligned threads and longer stitches; a natural look wants scattered needle points. [V] (https://itonoho.com/overlap/)
- Underlay direction should be perpendicular to the top stitch direction on soft thin fabric so the load is shared in two directions ("制版走底线针迹方向要与表面的针迹垂直方向走，两个方向受力"). [V] (https://www.ricoma.cn/cn/ndetail13_670)
- Korean shops describe adjusting tatami direction to express waves and keeping "개체 순서와 스티치 결". [S] (https://blog.naver.com/spacetania/224499576471)

---

## 5. Underlay (下縫い / 打底·底线·下缝针 / 밑박음·언더레이)

### 5.1 Why
Six purposes listed by 糸の帆: stop backing/fabric slip; raise coverage and stop show-through; stabilise against shrink; stop stitches sinking in soft fabric; flatten nap; add loft. "上縫いの密度を上げる前に、まずは下縫いを調整" — fix coverage with underlay before tightening top density; the larger the fill, the more the underlay matters. [V] (https://itonoho.com/undersew/)
Chinese text agrees and adds: "用取消打底针迹的方法来减少针迹数量只能降低最终产品的质量" (deleting underlay to save stitches only lowers quality). [V] (https://www.ricoma.cn/cn/ndetail13_538)

### 5.2 Which type where
| Condition | Underlay | Source |
|---|---|---|
| Satin ≤ 2 mm wide | centre run (中心ランニング) | [V] https://itonoho.com/undersew/ |
| Satin strip 1–5 mm | underlay "必须对中走" (must run on the centre) | [V] https://www.ricoma.cn/cn/ndetail13_604 |
| Satin < 1 mm wide | underlay must be zigzag (锯齿) | [V] https://www.ricoma.cn/cn/ndetail13_604 |
| Satin, wider | edge run (ふちランニング) to stop pull and edge sinking; zigzag / double zigzag against shrink and for density; combine for loft | [V] https://itonoho.com/undersew/ |
| Wide fills | tatami / double tatami underlay, "引っ張られるのをせき止める" | [V] https://itonoho.com/undersew/ |
| Block ≥ 12 mm | one run around the shape + underlay at an angle opposing the top stitches, spacing 2–5 mm | [V] https://www.ricoma.cn/cn/ndetail13_604 |
| Large fill | underlay stitch length 3–4 (unit not stated) | [V] https://www.ricoma.cn/cn/ndetail13_427 |
| Small letters | "一根底线足矣，且针步要小，太长容易露出底线" (one line, short stitches) | [V] https://www.ricoma.cn/cn/ndetail13_427 |
| Letters ≤ 1 cm | underlay is at most a running stitch; ≤ 5 mm → no underlay | [V] https://itonoho.com/undersew/ |
| Small areas generally | no underlay | [V] https://itonoho.com/undersew/ |
| Blend / long-short (插针) areas | a whole block of light, non-standard-density tatami underneath to stabilise the whole design | [V] https://www.ricoma.cn/cn/ndetail13_427 |
| Napped fabric | lengthen underlay stitches "通常は2.5mm程度のところを4mm以上に"; towel loops also need water-soluble topping | [V] https://itonoho.com/undersew/ |
| Long-pile wool | underlay spacing 2 mm | [V] https://www.ricoma.cn/cn/ndetail13_604 |
| Many small objects of mixed colours packed together | sew one underlay for the **whole** design first; stabilises and prevents shrink gaps between the small objects | [V] https://itonoho.com/robot/ |
| Curved-fill effects on stretch fabric | auto underlay bends with the effect and weakens → turn it off and put a separate wide lattice at 45° underneath | [V] https://itonoho.com/curved-fills/ |
| Foam 3D | sometimes tack the foam roughly with running first; Chinese text: manual zigzag underlay | [V] https://itonoho.com/undersew/, https://www.ricoma.cn/cn/ndetail13_604 |
| Reversed fold positions (export orders) | add satin underlay | [V] https://www.ricoma.cn/cn/ndetail13_604 |

### 5.3 By fabric
- Coarse fabric → more underlay; tightly woven → less (too much causes puckering and show-through of the underlay). [V] (https://www.ricoma.cn/cn/ndetail13_427)
- Knit: "中でも重要なのは下縫い。布帛だと下縫いが適当でも刺繍できてしまう…ニットの場合そうはいきません". Backing and underlay are "最初に見直すべきポイント". For hard cases the author builds **separate underlay objects** tuned to the fabric instead of auto underlay. [V] (https://itonoho.com/knit-embroidery/)
- Underlay edge margin: if an edge run pokes out of the satin, increase its inset. 3D-satin style stacked zigzags travel along each layer's edge and can poke out on small sizes; auto underlay travels on the centre and does not. [V] (https://itonoho.com/undersew/, https://itonoho.com/overlap/)
- Underlay too close to the object edge, or too sparse / at the wrong angle, is listed as cause 1 and 2 of registration shift (走位). [V] (https://www.ricoma.cn/cn/ndetail13_613)
- Delete underlay stitches that lie on top of each other. [V] (https://www.ricoma.cn/cn/ndetail13_746)
- Underlay can be used expressively: zigzag under satin makes it plump. Assign each underlay a stated intent ("この下縫いは立体感を出すため/パッカリングを防ぐため"). [V] (https://itonoho.com/overlap/)
- Korean snippets: white tatami on black fleece needs enough density and dense underlay or the black shows through the needle holes [S] (https://mydesigncap.tistory.com/16859746); plush toys need thorough underlay so stitches do not sink, but too much raises defects [S] (https://blog.naver.com/bodlez/224513592076); cut-pile fabric → underlay in two passes before the top [S] (https://blog.naver.com/applejasu/224339764292); small-letter tip "0.4mm 인셋으로 서로 수직인 2줄 언더레이" (context truncated) [S] (https://blog.naver.com/applejasu/224173752878); underlay left switched on under tiny initials made them messy [S] (https://blog.naver.com/dragonvalleys1115/224427343140).

---

## 6. Density and stitch length

- Standard satin density in the Chinese text: 0.4 mm ("埃针密度一般0.4mm"). When the stitch length (column width) is very short the effective density rises → loosen it. [V] (https://www.ricoma.cn/cn/ndetail13_724)
- Tatami can be loosened 0.4 → 0.45 → 0.5 to cut stitch count. [V] (https://www.ricoma.cn/cn/ndetail13_538)
- Narrow parts should use a looser density than wide parts. [V] (https://www.ricoma.cn/cn/ndetail13_746)
- Small-design guide from 糸の帆 (1 cm ladybug, 120d thread): stitch spacing "最低でも0.5mm以上（1.5mm以上だと安心）"; "1mm間の糸の数：標準で4本前後"; a run of ~0.5 mm stitches makes hard embroidery. If afraid of gaps, improve the underlay, not the top density. [V] (https://itonoho.com/embroidery-back/)
- Short stitches: < 0.3 mm must be deleted (high pull, thread breaks). [V] (https://www.ricoma.cn/cn/ndetail13_724) Avoid 0.1–0.5 mm stitches; the short stitches at the ends of tatami rows break thread. [V] (https://www.ricoma.cn/cn/ndetail13_746) Minimum stitch by machine: new imported 0.3 mm, new domestic 0.4, old/1-year 0.5, 2-year 0.6. [V] (https://www.ricoma.cn/cn/ndetail13_604)
- Lengthen stitches slightly at corners; shorten run stitch length at sharp turns. [V] (https://www.ricoma.cn/cn/ndetail13_746, https://www.ricoma.cn/cn/ndetail13_538)
- Hidden travel runs can use 3.5–5 mm stitch length for speed. [V] (https://www.ricoma.cn/cn/ndetail13_538)
- Denser = stronger colour, sparser = weaker colour. [V] (https://www.ricoma.cn/cn/ndetail13_524)
- Finer thread (75D/2 with a #7–8 needle) lets density go up and makes tiny designs read more clearly. [V] (https://www.ricoma.cn/cn/ndetail13_546) Needle ↔ thread: 75d/2 → #9–10, 120d/2 → #10–11, 200d/2 → #11–14. [V] (https://itonoho.com/embroidery-needle/)
- Metallic thread: lower the density; avoid 3 or more stacked layers, many tiny stitches and dense areas. [V] (https://www.ricoma.cn/cn/ndetail13_516, https://www.ricoma.cn/cn/ndetail13_738)
- Stacked layers too dense → lower the density of the upper stitches or delete duplicates. [V] (https://www.ricoma.cn/cn/ndetail13_724)
- Density by fabric as listed in the Chinese text (spacing in mm; "市场货" = domestic market grade, "外单" = export grade, "色反" = thread contrasting with the ground, one step denser). The list mixes grades and does not match the 0.4 mm standard elsewhere on the same site, so use it as a **relative ordering** [?]: denim satin 0.7 / tatami 0.6 (export 0.5); long-pile wool satin 0.5 / tatami 0.45 (export 0.4, contrast 0.38); corduroy 0.6 (run border stitch length 1.2 mm); washed fabric 0.7, stretch washed 0.85, thin stretch washed 1–1.5; coarse-texture 0.4; knit thin 0.6 / thick 0.4; silk and soft mesh 2 mm; water-soluble (fine thread) 1.2–1.8; yardage 1–3 mm; foam 3D 0.2 mm. [V] (https://www.ricoma.cn/cn/ndetail13_604)
- Second Chinese statement, different scale: "绸缎可以用5-6左右。牛仔布…3-4左右", linen denser because stitches sink, tight weaves looser. Unit not stated (software units, not mm). [V] (https://www.ricoma.cn/cn/ndetail13_427)
- Korean snippets: thick 450D thread → "Stitch Length 5mm 이상… Density 1.0 mm" [S] (https://blog.naver.com/applejasu/221477735716); Wilcom forces a jump (hence a trim on some machines) above 12.7 mm stitch length [S] (https://blog.naver.com/applejasu/223291200639); triple run stitch length 3.20 mm as a favourite [S] (https://blog.naver.com/spacetania/223759560809).

---

## 7. Shrink / pull compensation (縫い縮み・縮み補正 / 收缩补偿 / 당김 보정)

- Mechanism: thread tension pulls the fabric in **along the stitch direction** and pushes it out across. Fix by pre-distorting the shape the opposite way or letting stitches overshoot. [V] (https://itonoho.com/material-puckering/)
- Stretch table: woven — warp barely stretches, weft stretches, bias stretches a lot; knit — lengthwise somewhat, crosswise a lot, bias a lot; felt/non-woven — hardly any direction. The stretchier the direction, the stronger the compensation. Always test on the production fabric and thread. [V] (https://itonoho.com/material-puckering/)
- Measured experiment (1 mm felt, Ø1 cm and Ø2 cm circles, light edge-run + zigzag underlay): with fusible backing and no compensation the circle was ~0.5 mm short along the stitch direction; without fusible ~1 mm short; without fusible but with the circle pre-stretched along the stitch direction it came out near round. [V] (https://itonoho.com/material-puckering/)
- Round parts get more: "今回は0.5ミリくらい補正" on the round parts of a patch. [V] (https://itonoho.com/robot/)
- Chinese rule for satin and tatami: "包针与它它米物件，前后会向外伸出一针，而两侧则会向内缩一针，所以，做版时，前后应内退一针而两侧则应加出缩补偿" — the sewn object grows by one stitch at the front and back and shrinks by one stitch at the two sides, so in the data pull the front and back in by one stitch and add compensation at the two sides. [V] (https://www.ricoma.cn/cn/ndetail13_663) Reading "front/back" as the direction the column advances (push) and "two sides" as the stitch ends (pull) is my interpretation. [?]
- Right-angled satin deforms with fabric shrink → reserve a shrink amount in the data. [V] (https://www.ricoma.cn/cn/ndetail13_746)
- Running-stitch border: "平针包边在针点内0.1-0.3mm，同角度方向线外包出0.1-0.3mm" — 0.1–0.3 mm inside the needle points, and 0.1–0.3 mm outside where the border runs in the same direction as the stitch lines. [V] (https://www.ricoma.cn/cn/ndetail13_604) I read this as: inside where the border crosses the stitch ends (which pull in), outside where it runs alongside the stitches (which push out). [?]
- Knock-outs must keep an overlap for shrink (see §8). [V] (https://itonoho.com/donut-sewing/)
- Foam 3D: turn pull compensation and the short-stitch function **off**. [V] (https://www.ricoma.cn/cn/ndetail13_566)
- Interfacing (接着芯): in the felt test the fused sample distorted 0.5 mm against 1 mm unfused; the shop applies it basically always unless the fabric is very stiff. [V] (https://itonoho.com/material-puckering/, https://itonoho.com/interlining/)
- Korean: shops list "크기, 밀도, 언더레이, 당김 보정" as the four things re-edited when a patch file is reused on fleece or padding [S] (https://blog.naver.com/gorillajasu/224441003342, https://blog.naver.com/gorillajasu/224457056714); a factory forgot puckering prevention on a souvenir-jacket design and added compensation at the second sample [S] (https://blog.naver.com/applejasu/223690773463).

**Gap:** no page gives a compensation table by fabric in mm. The only measured figures are the felt experiment and the 0.5 mm on round patch parts.

---

## 8. Overlap, knock-out and deliberate layering

- Stacking costs: wasted thread, bumps, fabric and thread damage, needle breaks, stiff garments, loops and bird-nests. "2～3オブジェクトくらいは重ねても特に問題ありません" (depends on underlay and size). [V] (https://itonoho.com/donut-sewing/) Layering for effect: "だいたい2～3層くらいを目安にしている方が多い", "明確なルールはない" → test sew. [V] (https://itonoho.com/overlap/)
- When knocking out (ドーナツ縫い / くり抜き / 中抜き / 挖): "縫い縮を考慮してオーバーラップ…生地にもよりますが1～3mm程度重ねておく". Alternative to a knock-out: keep the lower object but thin its density there like an underlay. [V] (https://itonoho.com/donut-sewing/)
- "大面积榻榻米该挖的要挖掉" — large tatami must be cut out where it should be; mind the start and end points and keep the default run stitches underneath to a minimum. [V] (https://www.ricoma.cn/cn/ndetail13_663)
- "对象之间的重叠为1.0mm" — overlap between objects 1.0 mm. [V] (https://www.ricoma.cn/cn/ndetail13_663)
- Fill under a satin border: the fill extends 0.7–2 mm into the border's width. [V] (https://www.ricoma.cn/cn/ndetail13_604)
- Auto-punched data usually contains doubled fills → knock them out. Shapes whose outlines cross, or that have several direction lines, cannot be knocked out automatically in 刺しゅうPRO 11. [V] (https://itonoho.com/donut-sewing/)
- Deliberate layering: a solid tatami base with a **thin** satin of the same colour on top gives muscle relief and gloss ("しっかりした土台の上から重ねると上手く馴染む"). Blur where two colours meet: knock out but leave a moderate thread overlap; low-density interleaved layers for gradients. [V] (https://itonoho.com/overlap/, https://itonoho.com/cat-embroidery/, https://itonoho.com/gradation/)
- Free-standing lace: columns overlap moderately and a foundation run is laid on each junction ("オブジェクト同士に適度なオーバーラップを持たせながら、その境目にしっかりと土台となるランニングを敷く"). [V] (https://itonoho.com/chemical-lace/)
- Ladybug lesson lists "埋め縫いくり抜きの判断基準" (when to knock out a fill) as one of the judgments a beginner must learn, without giving the criterion beyond the 2–3 object guide. [V] (https://itonoho.com/embroidery-back/)

---

## 9. Complex satin: corners, junctions, splitting, overlapping, 挡针 / 垫针

This is the topic the user asked about specifically ("사틴이 복잡할때 … 겹쳐 박는지 나눠서 박는지").

### 9.1 Corners
- Sharp corners disturb the stitches. The classic manual method is to **split the object at the corner and join the two pieces**. Wilcom's three automatic corner types, with the page's guidance:
  - **Mitre (マイター)**: the corner is split along its centre line, clear seam; "主に20～45度くらいのコーナー".
  - **Cap (キャップ)**: a parallel cap closes the tip; fewest stitches; for especially sharp corners.
  - **Lap (ラップ)**: common in apparel; the second stroke overlaps the first (full overlap or split overlap).
  [V] (https://itonoho.com/smart-corner/)
- Chinese: lengthen the stitches slightly at corners and repair the short stitches that pile up on the inside of sharp turns; right-angle satin needs shrink allowance; segment curves and points. [V] (https://www.ricoma.cn/cn/ndetail13_746)

### 9.2 Junctions and neighbours (挡针 / 垫针)
- "同向会相吃应挡针, 挡针与应挡物件距离0.3—0.4mm" — where two neighbours have the **same** stitch direction their stitches sink into each other, so put a blocking run (挡针) 0.3–0.4 mm from the object to be protected.
- "异向会拉开处应垫针, 垫针用单针, 密度1.0—1.2mm" — where neighbours have **different** directions and will pull apart, put a pad (垫针) of single run with 1.0–1.2 mm spacing under the join.
- "非必要请勿垫针" — do not pad unless necessary.
  All three [V] (https://www.ricoma.cn/cn/ndetail13_663)

### 9.3 Splitting versus overlapping
- Overlap order of strokes: "文字の重なり方に関しては、書き順に合わせるのが一般的", but breaking stroke order sometimes looks better and shops disagree. [V] (https://itonoho.com/stitch-angle/)
- Flat work: objects are often cut and re-joined so the path needs fewer trims. **Foam 3D is the exception**: "3Dの場合はこれをやると汚くなります。3D刺繍に関しては糸切りしても良いので縫い順と縫い方向にもこだわる" — accept trims and choose order and direction for the look. [V] (https://itonoho.com/3d-embroidery/)
- A satin outline that closes on itself: where a bordered product's outer run closes, overlap the closing section so stitches do not drop ("包边产品外圈走单针应重叠一段才不会掉针"). [V] (https://www.ricoma.cn/cn/ndetail13_663)
- Satin and tatami start and end points should fall on the longest stitch. [V] (https://www.ricoma.cn/cn/ndetail13_663, wording on the page is garbled: "应走最长针(短对用线起针)")
- Enter a satin via a running stitch rather than starting the satin cold ("いきなりサテンに入らずにランニングから入る"). [V] (https://itonoho.com/anti-fray/)
- Auto split for long satin stitches in fur areas: split length 4–7 mm, spacing 0.5 mm, underlay off, feathered edges 3 mm on both sides. [V] (https://itonoho.com/cat-embroidery/)
- Contour (line-stitch) fills behave better on column objects than on free-shape fills because the digitizer decides where stitches converge at the two ends. [V] (https://itonoho.com/line-stitch/)
- Narrow part of a wide shape: switch that part to satin; narrow satin: tilt the angle. [V] (https://www.ricoma.cn/cn/ndetail13_746)
- Wilcom knife tool splits run, satin and tatami objects; after cutting a tatami an overlap strip appears at the cut. [S] (https://blog.naver.com/applejasu/224156744011)
- Same logo punched three ways for comparison by a Korean shop: tatami, satin, and "사틴+스템 스티치 오버랩". [S] (https://blog.naver.com/krisnco/224349489080)

**Gap:** the pages name the choices (split and join, mitre, cap, lap, overlap by stroke order, blocking run, pad) but give only one numeric selector (mitre for 20–45°). No page states a width or angle at which a satin junction should be overlapped rather than butted, other than the general 1.0 mm object overlap.

---

## 10. Sequence, connectors, trims, tie-offs, start and end points

### 10.1 The governing principle
- "刺繍の基本は一筆書き。糸切り・ほつれ止めはなるべくしない方が綺麗" — the basis is one continuous path; trims and tie-offs are avoided wherever possible. [V] (https://itonoho.com/connectors/) "刺繍は普段でも糸切りを少なくするのが鉄則". [V] (https://itonoho.com/chemical-lace/)
- The main cause of an ugly back side is the number of trims ("裏面が汚くなる原因の第一…糸切りの多さ"). [V] (https://itonoho.com/embroidery-back/)
- Chinese equivalents: connect via the nearest point and along edges where possible ("联线走最近点, 可边线的要尽量联线"); simplify the colour sequence as far as possible; sew one colour in one go (letters B and D in the same colour are sewn together); avoid jumps and hide the travel. [V] (https://www.ricoma.cn/cn/ndetail13_663, https://www.ricoma.cn/cn/ndetail13_746, https://www.ricoma.cn/cn/ndetail13_604)

### 10.2 The professional workflow (shape first, order second, connect last)
- (1) "まずは一通り表面の形だけ作る" → (2) "縫い順を並び替える" → (3) "必要に応じてランニングステッチなどで接続する". In phase 1 connecting runs are deliberately **not** added ("あえて一筆書きにしておかない") so the data stays easy to reorganise. [V] (https://itonoho.com/hitofudegaki/)
- The beginner method (make an object, walk to the next start by running stitch, make the next object) works for simple designs only; on complex ones you cannot picture the order, hit dead ends and lose track of sew order versus stack order. [V] (https://itonoho.com/hitofudegaki/)
- In manual punching "生成したオブジェクトの順番＝縫い順". Because pro software lets you reorder and insert objects anywhere, "最初から縫い順通りにデータを作り始める必要性も薄れて" — re-sequencing efficiently matters more than drawing in order. [V] (https://itonoho.com/color-change/, https://itonoho.com/time-saving/)
- The same workflow is described for free-hand, stained-glass and dot designs: shape roughly, assign colours, fix order, trims and underlay at the end. [V] (https://itonoho.com/freehand/, https://itonoho.com/stained-glass/, https://itonoho.com/dot-embroidery/)

### 10.3 Ordering constraints
- Colour-change optimisation must keep the stacking order: "単純に色ごとにまとめているわけではなく、デザインの重なり順は維持したまま". Reordering does not remove trims; that is separate work. Keep colour changes low even on multi-needle machines. [V] (https://itonoho.com/color-change/)
- Round-logo worked example, 4 colours: (1) light-blue tatami area → (2) yellow tatami area → (3) dark-blue thin lines as run and triple run, thicker lines as satin → (4) red lettering in satin last. Fills first, lines next, lettering last. [V] (https://www.ricoma.cn/cn/ndetail14_598)
- Sew from the centre outward: "打版时应尽可能从中心往外围打出，这样在生产过程中较稳定". [V] (https://www.ricoma.cn/cn/ndetail13_613)
- Do not separate a placement line from its cover: "不要在一个地方走一条单针，然后就直跑到离单针很远的地方绣一大朵花，再返回来用包针把那条单针给包起来" — it looks fine on screen and shifts on the machine. [V] (https://www.ricoma.cn/cn/ndetail13_613, also https://www.ricoma.cn/cn/ndetail13_735)
- Sew order that hides connectors: with all black parts joined by running stitches, sew black → red so the red fill covers the connectors. [V] (https://itonoho.com/embroidery-back/)
- An order that jumps back and forth across the design causes registration shift ("生地・デザインによっては柄ズレの原因"). [V] (https://itonoho.com/hitofudegaki/)
- Keep the colour order in the software's listed order so the file is easy to check. [V] (https://www.ricoma.cn/cn/ndetail13_663)
- Foam objects go last, each on its own colour stop (§16). [V] (https://www.ricoma.cn/cn/ndetail13_566)

### 10.4 Start and end points
- Start point convention: circle → directly at the top; rectangle → top-right corner; irregular shape → the highest point. [V] (https://www.ricoma.cn/cn/ndetail13_663)
- "開始点と終了点はなるべく次の埋め縫いで踏むように配置する" — place start and end where the next fill will sew over them. [V] (https://itonoho.com/robot/)
- A start point may sit inside the design; because underlay is sewn first, the start needs no tie-in and is covered later. [V] (https://itonoho.com/anti-fray/)
- Trim removal by software works by moving the end of one object and the start of the next to their nearest points. [V] (https://itonoho.com/nearest-point/)

### 10.5 Connector choice and trims
| | Running connector | Jump |
|---|---|---|
| Movement | moves while stitching | moves without needle drops |
| Use where | hidden by a later fill, or between very close places | the thread must not show |
| Tie-off | none | needed |
| Trim | none | yes (or left to cut by hand) |
[V] (https://itonoho.com/connectors/)

- Trim-reduction tricks: adjust start/end points; use the underlay as the route; run along outlines where the connector is inconspicuous ("アウトラインに沿わせて目立たなく繋ぐ"). [V] (https://itonoho.com/connectors/)
- Visible running connectors are tolerated only between extremely close marks (the two dots of a dakuten); for sale, "濁点の間など以外はカットして販売するのが常識". [V] (https://itonoho.com/connectors/)
- Leftover connector threshold: brand-grade work trims anything over "概ね1ミリ以下に設定"; some shops leave connectors up to 4 mm or more. [V] (https://itonoho.com/anti-fray/)
- Manual single stitches are used as short no-trim connections. [V] (https://www.ricoma.cn/cn/ndetail13_538)
- Remove needless trim and colour-change codes; they cost time. [V] (https://www.ricoma.cn/cn/ndetail13_538)

### 10.6 Tie-offs (ほつれ止め / 锁针 / 매듭)
- Two kinds: 止め縫い (same place) and 返し縫い (different place). The machine may add its own at a colour change, giving a double tie-off; too many look bad. [V] (https://itonoho.com/anti-fray/)
- Lock with 0.6 mm run stitches when the needle first goes down and before a jump. [V] (https://www.ricoma.cn/cn/ndetail13_604)
- Lock stitches are needed on large letters with long stitches, at borders, and before a trim. [V] (https://www.ricoma.cn/cn/ndetail13_427)
- String-like long stitches fray: tie off at start and end, "刺繍機側の設定と合わせて最低2回以上". [V] (https://itonoho.com/string-name/)
- T-shirt back side: one continuous path cuts trims and hides tie-offs; example of 8 colours with a single visible tie-off. Example 「愛」 (13 strokes) sewn with zero trims and one tie-off. [V] (https://itonoho.com/knit-embroidery/, https://itonoho.com/anti-fray/)
- Wings users: per-letter tie-in/tie-off only applies when each letter sits on its own film (layer) in sequence. [S] (https://blog.naver.com/embdesign/224161482563)

### 10.7 Automatic pathing versus manual
- Wilcom "最近のポイント" keeps the object order and only moves neighbouring start/end points, so it creates almost no unwanted travel; "プロもよく使う". "ブランチング" also reorders and joins; on complex data there is a "不要なトラベルランニングが生成されるリスク" and to a professional eye the result is "マニュアルで作成するよりは汚いデータ". [V] (https://itonoho.com/nearest-point/)
- Measured comparison: the branched file had about **5,000 more stitches** than the hand-connected one; at 500 rpm that is 10 minutes more per piece. [V] (https://itonoho.com/hitofudegaki/)
- Yet in a sew-out comparison ordinary viewers could not tell the two apart; "表面部分は手動で作り、糸をつなぐ作業だけを自動化する方法であれば、仕上がりもきれい". [V] (https://itonoho.com/embroidery-branching/)

---

## 11. Lettering, including kana / kanji / 汉字 / 한글 and small text

- Japanese is a special case because of the character count (JIS level 1 = 2,965 kanji, level 2 = 3,390). Name-embroidery businesses need at least level 1, preferably level 2. Commercial embroidery fonts are punched **one character at a time by professionals**; Wilcom's Japanese set is 10 typefaces of 3,700–7,707 characters. [V] (https://itonoho.com/font-data/)
- Auto-converted TrueType/OpenType lettering has three defects: the overlap order does not follow stroke order, gaps open where strokes overlap, and stitch angles look wrong. Professional fonts are sometimes deliberately made with an overlap order that differs from stroke order because it looks better ("あえて書き順と違う重なりで作られていることもあります"). [V] (https://itonoho.com/font-data/)
- "刺繍フォントは、書き順と見栄えを考慮しながら、糸切りが少なくなるようにデジタイズ" — stroke order, looks and fewest trims are balanced; strokes inside a glyph are sometimes joined by hand-placed running connectors that the connector setting cannot remove. [V] (https://itonoho.com/font-transformation/)
- Per-stroke angle gives calligraphic relief; overlap normally follows stroke order. [V] (https://itonoho.com/stitch-angle/)
- Letter-to-letter joining (Wilcom 接合): **as digitized** keeps each glyph's designed stroke order but trims between letters, and is required for special or bordered fonts; **closest join** gives the fewest trims but regenerates start/end and can change stitch order, so check complex kanji; **bottom join** routes connectors along the baseline so they hide in pile, for towels. [V] (https://itonoho.com/es-connectors/)
- A 5 cm letter whose strokes are wider than 5 mm → consider tatami, depending on use. [V] (https://itonoho.com/satin-tatami/)
- Letters ≤ 1 cm: underlay is a running stitch at most; ≤ 5 mm: none. [V] (https://itonoho.com/undersew/) Small letters: one underlay line with short stitches. [V] (https://www.ricoma.cn/cn/ndetail13_427) Small letters on caps: remove the underlay ("防止小字母漏线的简单技巧：去掉底层的针迹"). [V] (https://www.ricoma.cn/cn/ndetail13_324)
- Chinese lettering rules: use satin for lettering whenever possible; draw guide lines when setting lettering lines ("打字线时能画辅助线尽量画"); letters must contrast with the background colour. Final check must look for dropped ®, TM, dots, commas and thin lines. [V] (https://www.ricoma.cn/cn/ndetail13_663, https://www.ricoma.cn/cn/ndetail13_427)
- Fine lettering needs a medium non-woven backing, a #7–8 needle and 75D/2 thread. [V] (https://www.ricoma.cn/cn/ndetail13_498, https://www.ricoma.cn/cn/ndetail13_546)
- Hangul and Korean lettering, snippets only:
  - Letter order follows the direction of travel and may differ from handwriting order; for "A": one lap of run underlay, then the crossbar, then the two legs ("글자쓰는 순서와 다소 다를수 있어요 일단 밑밖음(런닝선)한바퀴 주고 그다음 가운데 가로선 그다음에 삼각산"). [S] (https://blog.naver.com/dpmsk12/223225782426)
  - Script lettering is punched "글이 써지는 순서와 방향대로". [S] (https://blog.naver.com/spacetania/224168776341)
  - A factory criticises auto-digitized Hanja that "획순을 전혀 고려 하지 않은것". [S] (https://blog.naver.com/applejasu/221153865853)
  - Small Hangul inside a round border: density adjusted so threads do not pile up. [S] (https://blog.naver.com/zazaknamu_jasu/224435199056)
  - Lettering should use connectors so the machine keeps its speed. [S] (https://blog.naver.com/dragonvalleys1115/224427343140)
  - Small letters cannot be traced accurately, so TrueType conversion is used; the post cites Tajima and English YouTube sources and a figure of 1.1 mm (context truncated). [S] (https://blog.naver.com/izasu_40/224241167465)

**Gap:** no fetched page states a minimum height for kana, kanji, 汉字 or Hangul. The earlier file's 6.5 mm / 7 mm Hangul and 5–8 mm 汉字 figures remain [S] from hosts that were not reachable.

---

## 12. Outlines and borders

- A satin outline around tatami is used "깔끔함을 위해서" (for neatness). [S] (https://blog.naver.com/chokhn/120124217594)
- Removing an outline removes the registration problem it creates ("アウトラインを消すことで縫いずれもなくなります"); a thin outline on a small design can be a double pass of running stitch. [V] (https://itonoho.com/embroidery-back/)
- Run-stitch border position relative to the fill: 0.1–0.3 mm inside the needle points, 0.1–0.3 mm outside where it runs parallel to the stitch lines (see §7 for the wording and my reading). Corduroy: border run stitch length 1.2 mm. [V] (https://www.ricoma.cn/cn/ndetail13_604)
- Satin border over a fill: fill tucked 0.7–2 mm under it. [V] (https://www.ricoma.cn/cn/ndetail13_604)
- Closing a border run: overlap the closing section. [V] (https://www.ricoma.cn/cn/ndetail13_663)
- Offsets (run / triple run / satin column) are generated from the design outline; negative values go inside. [V] (https://itonoho.com/offset-advanced/)
- Checklist item: "细的包针的底线有没有偏移" (has the underlay of a thin satin drifted outside it). [V] (https://www.ricoma.cn/cn/ndetail13_427)
- After a sample, a Korean shop enlarged the border line by about 1 mm for stability. [S] (https://blog.naver.com/spacetania/224244314261)

---

## 13. Patches and emblems (ワッペン / 章仔·臂章 / 와펜)

- Appliqué-method patch data needs three elements: guide line, tack-down stitch, satin for the edge, with frame-out stops between them. "サテンは生地厚にもよりますが、2.5ミリ以上あると安心". Any machine has about 0.1 mm of error, so sew the tack-down slowly. "決まったやり方はありません". [V] (https://itonoho.com/wappen/)
- Fray-prone twill: sew a narrow satin (0.7 mm used) around the piece and then heat-cut; felt: die-cut, or run + heat-cut. [V] (https://itonoho.com/wappen/)
- "刺繍データを作る際にサテンのアウトラインを入れておくとやりやすい…品質向上にも" — add a satin outline in the data for heat-cut patches. The base must melt (100 % polyester or nylon: エンブクロス, washable felt, poly twill); the thread must not (rayon top, cotton bobbin; polyester bobbin is acceptable if the satin is wide enough). Match the fabric colour to the outline thread because melted residue sticks to the edge. [V] (https://itonoho.com/heat-cutting/)
- Patch with one colour scattered across it: use running connectors, place start/end under later fills, sew a whole-design underlay first, compensate round parts more (0.5 mm), then generate the heat-cut outline by offset and adjust its satin width. [V] (https://itonoho.com/robot/)
- Appliqué edge satin: at about 5 cm motif size the satin must be at least 2 mm wide, +1 mm for each further 5 cm; on loose appliqué fabric the die line sits 2 mm outside the placement line; on long-pile fabric sew underlay first and then the die line; appliqué that is not die-cut (mesh, foam) is programmed last. [V] (https://www.ricoma.cn/cn/ndetail13_604)
- Emblem relief comes from differing stitch directions. [V] (https://www.ricoma.cn/cn/ndetail13_663)
- Shop-floor patch steps: two layers of backing hooped, sew, cut excess, singe edge fuzz with a lighter, iron on adhesive. [V] (https://www.ricoma.cn/cn/ndetail13_653)
- Korean snippets: "아플리케를 3mm 사틴 시리얼로 잡는 작업 … 컷팅선 --- 두께 2.3에 침폭 1.86 --- 두께 3mm" (cut line, then a 2.3 mm pass, then the 3 mm satin; "일반적인것이지 꼭 그래야만 하는 것은 아님") [S] (https://blog.naver.com/chokhn/120165638688); the cut line is exported for laser or die cutting [S] (same); borders can be satin or zigzag, and full-tatami grounds are sometimes replaced by appliqué because customers find them messy [S] (https://blog.naver.com/cheongpa_jasu/224385378042).

---

## 14. Caps

- Keep the design at least 1/2 inch (≈ 12.7 mm) above the brim: "请不要将花样定位在离帽沿1/2英寸以内的地方，以免针断" [V] (https://www.ricoma.cn/cn/ndetail13_324); the companion article says the bottom of the design must stay at least half an inch from where needle and hook meet [V] (https://www.ricoma.cn/cn/ndetail13_276).
- Pull compensation, density and stitch order must be tuned specifically for caps. Small letters on caps: remove underlay. Speeds: about 600 rpm typical, 500 for fine design and lettering, soft caps 600–700, structured 500–600. Foam 2–3 mm thick → raise the presser foot to 1.5–2 mm. [V] (https://www.ricoma.cn/cn/ndetail13_276, https://www.ricoma.cn/cn/ndetail13_324)
- Centre-outward order is given as a general stability rule (§10.3); the Ricoma cap articles do not themselves state "centre-out, bottom-up" for caps. [V] (https://www.ricoma.cn/cn/ndetail13_613)
- Topping film over foam on caps stops stitches sinking. [V] (https://itonoho.com/3d-embroidery/)
- Korean cap shop: on sponge-mesh caps fills are tatami, accents raised; below 0.7 mm line weight use run. [S] (https://blog.naver.com/tkacht422/223754547948)

**Gap:** the 2026 Ricoma cap article (`ndetail13_1113`) has no extractable text. Cap-specific sequencing remains unverified from East Asian pages.

---

## 15. Fabric- and garment-specific changes

- "布帛とニットでは加工環境もデータも変える必要がある". Knit distortion cannot be eliminated, only reduced: slower speed ("糸を引っ張る力はスピードに比例"), thinner needle, one thick backing rather than several thin, topping for nap; in the data, density, stitch length and compensation matter but underlay matters most. [V] (https://itonoho.com/knit-embroidery/)
- Best base fabric: taut, dense, low stretch. Satin weave is hard. Non-woven does not stretch in any direction. Free-standing base fabric requires the whole area to be tatami. [V] (https://itonoho.com/embroidery-cloth/)
- Napped fabric (corduroy, towel, velvet, fleece): longer underlay stitches (≥ 4 mm), topping, more underlay; corduroy grooves swallow stitches so it looks like skipped stitches. [V] (https://itonoho.com/undersew/, https://www.ricoma.cn/cn/ndetail13_498)
- Stretch sportswear: loosen tension. Soft thin fabric: avoid dense designs and lay underlay perpendicular to the top. Polyester thread puckers more than rayon. Silk: small needle. [V] (https://www.ricoma.cn/cn/ndetail13_670)
- Backing by fabric: medium non-woven (~60 g) for stretch knits, caps and fine designs or small letters; tear-away base for stable natural fabrics; water-soluble topping for pile; fusible cover on the back for baby wear. Thick fabric → thick backing, thin → thin. [V] (https://www.ricoma.cn/cn/ndetail13_498, https://www.ricoma.cn/cn/ndetail13_624)
- Hooping: the hoop should just fit the design; smaller and round hoops are steadier; do not over-stretch (it springs back after unhooping); keep the grain straight. [V] (https://itonoho.com/embroidery-frame/)
- Towels: bottom-join lettering so connectors hide in the pile. [V] (https://itonoho.com/es-connectors/)
- Metallic thread: low density, no stacking of 3+ layers, no tiny stitches; smooth short-nap fabric. [V] (https://www.ricoma.cn/cn/ndetail13_516, https://www.ricoma.cn/cn/ndetail13_738)
- Korean: "같은 디자인이라도 원단에 따라 밑박음, 자수 밀도, 실의 장력, 자수 방향 등을 다르게 설정해야" [S] (https://blog.naver.com/wonmi514/224459300343); fleece: re-edit size, density, underlay and pull compensation [S] (https://blog.naver.com/gorillajasu/224441003342); pile fabric: flatten the nap with underlay instead of vinyl topping [S] (https://blog.naver.com/com-jasu/224216091711).

---

## 16. 3D foam, appliqué, lace and other special work

### Foam 3D (3D刺繍 / 立体绣 / 입체·엠보자수)
- Foam objects are digitized **last**, and even when they share a colour with flat objects they get their own colour stop so the machine halts for the foam; open ends must be capped to cut the foam ("断面要封口，切断泡沫"); turn off the short-stitch function and pull compensation; density 0.35–0.4. Sew: outline first → lay foam → sew → tear foam away. Padding thickness 3–5 mm. [V] (https://www.ricoma.cn/cn/ndetail13_566)
- Satin over foam must be denser than normal so foam does not show and tears cleanly; trims are accepted in order to control order and direction; add split-prevention and hidden stitches as the design needs. Foam 1.5 mm and 3 mm; dense foam keeps sharp corners, soft foam rounds them and tears more easily. [V] (https://itonoho.com/3d-embroidery/, https://itonoho.com/3d-form/)
- Other figures seen: foam 0.2 mm with manual zigzag underlay [V] (https://www.ricoma.cn/cn/ndetail13_604); "새틴밀도를 0.1mm" [S] (https://blog.naver.com/gogiryu1/222389790026); only the satin border layer is foamed and the foam goes on at the third colour [S] (https://blog.naver.com/spacetania/224309919404); emboss parts get "밑박음 지그재그 처리 + 엣지부분 추가 스티치" [S] (https://blog.naver.com/spacetania/223759560809).
- Without foam: "3Dサテン" = stacked zigzag underlays at different angles with margins. [V] (https://itonoho.com/overlap/)

### Appliqué (アップリケ / 贴布绣 / 아플리케)
- Order: placement outline → lay fabric (spray adhesive) → tack → trim (or use a pre-cut piece) → satin or E-stitch edge → details and lettering last. Two cutting modes: pre-cut, or trim after tack-down. The two fabrics should not differ much in stretch or weight. [V] (https://www.ricoma.cn/cn/ndetail13_495, https://www.ricoma.cn/cn/ndetail13_671, https://www.ricoma.cn/cn/ndetail13_263, https://www.ricoma.cn/cn/ndetail13_666)
- Korean: "1. 아플리케 원단 고정 — 런닝 스티치로 고정 — 가위 커팅/철형". [S] (https://blog.naver.com/emb_art/223765163903)

### Free-standing lace
- One continuous path; satin columns joined by running; moderate overlaps with a foundation run on each junction; whole underlay first, then top; split-prevention stitches; slow speed, new needle. [V] (https://itonoho.com/chemical-lace/)
- Korean lace butterfly: "바깥쪽에서 안쪽으로 작업 (나비 날개에서 나비 몸 쪽으로)", running grid first, satin wing outline second. [S] (https://blog.naver.com/emb_art/223776772215)

### Fur, gradients, hand-stitch look
- Fur recipe (Wilcom): satin-type fill, spacing 0.5 mm, auto split 4–7 mm, underlay off, feathered edges on both sides (range 3 mm), hand-stitch randomisation (angle 2–5); colours meet with a knock-out that leaves some overlap. Free raw stitches cannot be rescaled; objects can. [V] (https://itonoho.com/cat-embroidery/)
- Gradients: varying spacing on one tatami, or two such layers in two colours. [V] (https://itonoho.com/gradation/)
- Stained-glass look: no underlay and slightly wider spacing for translucency. [V] (https://itonoho.com/stained-glass/)

---

## 17. Test sewing and troubleshooting

- "明確なルールはない" for layering → test sew; test on the production fabric and thread. [V] (https://itonoho.com/overlap/, https://itonoho.com/material-puckering/)
- Chinese school loop: teach → homework → practise → sew a sample on the machine (上机试版) → teacher corrects. [V] (https://www.6xiu.com/jpx.htm)
- Final checklist before release: underlay stitch length, fabric, density, stitch lengths; is every border present; show-through (露底); thin-satin underlay drifting out; missing small marks. After punching: check completeness, remove short stitches, save, print the worksheet. [V] (https://www.ricoma.cn/cn/ndetail13_427, https://www.ricoma.cn/cn/ndetail13_604)
- Data-side causes by symptom:

| Symptom | Data-side cause and fix | Source |
|---|---|---|
| Registration shift (走位 / 柄ズレ) | underlay too near the edge; underlay too sparse or wrong angle; not sewn centre-out; a placement run separated from its cover by distant work; back-and-forth order | [V] https://www.ricoma.cn/cn/ndetail13_613, https://itonoho.com/hitofudegaki/ |
| Puckering (起皱 / パッカリング) | too dense for a soft fabric; underlay not perpendicular to top; fix backing and underlay first | [V] https://www.ricoma.cn/cn/ndetail13_670, https://itonoho.com/knit-embroidery/ |
| Loops, bird-nest | bad stitch angle (turn vertical → horizontal); stitches concentrated in one place | [V] https://itonoho.com/thread-loop/ |
| Thread breaks | stitches < 0.3 mm; 0.1–0.5 mm stitches; too many layers; short stitches at tatami row ends | [V] https://www.ricoma.cn/cn/ndetail13_724, https://www.ricoma.cn/cn/ndetail13_746 |
| Show-through | weak underlay (fix underlay before top density) | [V] https://itonoho.com/undersew/ |
| Hard, stiff embroidery; ugly back | too dense, too many trims, over-detailed design | [V] https://itonoho.com/embroidery-back/ |
| Circle sews as oval | no compensation along the stitch direction | [V] https://itonoho.com/material-puckering/ |
| Underlay visible | underlay stitches too long under small letters; edge run too near the edge | [V] https://www.ricoma.cn/cn/ndetail13_427, https://itonoho.com/undersew/ |

- Korean: signs that the file, not the machine, needs editing: bumpy logo outline, different result per fabric, shape drifting after mid-run, repeated breaks. [S] (https://blog.naver.com/jo-march/224155598957) Shops routinely sew a sample, adjust and then run production; one factory reports six punching rounds for a jacket design. [S] (https://blog.naver.com/applejasu/223690773463)

---

## 18. What distinguishes a professional's data, and how it is taught

- Professionals punch manually; auto-punch degrades with many colours and fine detail and is "あくまで自動でアウトラインを作成する機能". The pro world long held that "オートパンチは使い物にならない". A workable middle path is semi-auto: shapes by hand, pathing automated, or auto shapes then manual repair. For plain tatami fills auto and manual results differ little. [V] (https://itonoho.com/manual-auto/, https://itonoho.com/auto-line/, https://itonoho.com/embroidery-branching/)
- Skill test for a puncher: given a file full of trims and scrambled order, can you recompose it into one path. [V] (https://itonoho.com/hitofudegaki/)
- The shop's data inspection checks 17 items, including trims, sew order, underlay and tool choice, with "データ販売可能なレベル" as the bar; "絶対にこうじゃないといけないという決まり…がありません". [V] (https://itonoho.com/correction/) The 17 items are not listed publicly.
- 糸の帆 curriculum: manual-punch basics ("いわゆる一筆書き", three manual patterns, 2–3 h); time-saving tools (1–2 h); quality points "下縫い、つなぎ糸、ほつれ止め" described as the minimum for selling goods (1–2 h); how to reason about run / satin / tatami values (1–2 h); lettering adjustment including connectors and joins (1–2 h); technique classes for animals, hand-stitch look, 3D. Its self-study index of punching basics lists: stitch angle, tie-offs, shrink, underlay, knock-out, connectors, sharp corners. [V] (https://itonoho.com/wilcom-training/, https://itonoho.com/embroidery-manual/)
- Learning time: auto-punch functions about a week, manual about a month, real skill from iteration and from studying professional files. Know-how for knits is "each company's secret; little is published". [V] (https://itonoho.com/emb-learning/, https://itonoho.com/knit-embroidery/)
- 联科 (6xiu) school, Wilcom-based, one-to-one, 10–30 days ("不限时长，包会为止"): stage 1 basics until a multi-colour satin design can be completed; stage 2 techniques until any design can be modified and the student can "理解制版的核心逻辑"; stage 3 quality refinement; stage 4 special embroidery (sequin, towel, toothbrush, chain, yardage). Video syllabus topics in order: run and triple-run input; satin parameters; satin input methods A/B/C; joining run and satin; tatami parameters, shrink, edge wrap, input, curves; letters; resequencing objects and colours; zigzag; reshaping entry/exit points; user-defined splits; judging satin density; cut-outs; splitting satin; auto start/end; pull compensation; smart joins; auto border and underlay; manual lock stitches; stitch editing; smart corners; then E-stitch, blends, eyelets, foam detail, towel, appliqué, toothbrush, advanced editing. [V] (https://www.6xiu.com/jpx.htm, https://www.6xiu.com/jyc.htm, https://www.6xiu.com/ydypx.html)
- Chinese title-level claim of what makes a qualified 制版师: read the picture, prefer satin, colour contrast, density by fabric, underlay by fabric, lock stitches, final check. [V] (https://www.ricoma.cn/cn/ndetail13_427)
- Korean practitioners in snippets say the same about automation: "자동기능은 최대한 배제하고 매뉴얼기능, 즉 수동펀칭" [S] (https://blog.naver.com/embdesign/223751270955); a 27-year factory prefers manual and uses auto only for simple work followed by manual editing [S] (https://blog.naver.com/applejasu/224530189737); Korean one-to-one class syllabus: auto and manual punching, converting between satin / fill / outline / run, density and underlay adjustment, pull compensation, PES→DST [S] (https://blog.naver.com/jasuzipshop/222573059901).

---

## 19. Disagreements between sources (who says what)

| Question | Position A | Position B |
|---|---|---|
| Satin or tatami when both fit | Ricoma: always prefer satin [V] (https://www.ricoma.cn/cn/ndetail13_427) | 糸の帆: a matter of looks, boundary 5–10 mm, 7 mm cap on garments [V] (https://itonoho.com/satin-tatami/); Korean blogger: "공식 아님" [S] (https://blog.naver.com/embme/223456136902) |
| Stroke overlap order in lettering | Follow stroke order: 糸の帆 "一般的" [V] (https://itonoho.com/stitch-angle/); Korean factory criticises ignoring 획순 [S] (https://blog.naver.com/applejasu/221153865853) | Pro fonts deliberately break it for looks [V] (https://itonoho.com/font-data/); Korean: follows direction of travel, "글자쓰는 순서와 다소 다를수" [S] (https://blog.naver.com/dpmsk12/223225782426) |
| Underlay under small letters | None ≤ 5 mm, run only ≤ 10 mm [V] (https://itonoho.com/undersew/); remove on caps [V] (https://www.ricoma.cn/cn/ndetail13_324) | One short-stitch line [V] (https://www.ricoma.cn/cn/ndetail13_427); zigzag is mandatory under satin < 1 mm [V] (https://www.ricoma.cn/cn/ndetail13_604); two perpendicular lines at 0.4 mm inset [S] (https://blog.naver.com/applejasu/224173752878) |
| Colour changes and shift | Fewer colour changes, provided nothing shifts [V] (https://www.ricoma.cn/cn/ndetail13_735) | More colour changes greatly reduce shift, at a cost in efficiency [V] (https://www.ricoma.cn/cn/ndetail13_613) |
| Spatial order | Centre outward [V] (https://www.ricoma.cn/cn/ndetail13_613) | Lace butterfly outside inward [S] (https://blog.naver.com/emb_art/223776772215) — a different product type |
| Overlap amount | 1.0 mm between objects [V] (https://www.ricoma.cn/cn/ndetail13_663) | 1–3 mm at knock-outs by fabric [V] (https://itonoho.com/donut-sewing/); 0.7–2 mm under a satin border [V] (https://www.ricoma.cn/cn/ndetail13_604) |
| Leftover connector length | ≤ 1 mm for brand goods [V] | ≥ 4 mm left by some shops [V] (both https://itonoho.com/anti-fray/) |
| Foam satin density | 0.35–0.4 [V] (https://www.ricoma.cn/cn/ndetail13_566) | 0.2 mm [V] (https://www.ricoma.cn/cn/ndetail13_604); 0.1 mm [S] (https://blog.naver.com/gogiryu1/222389790026); "denser than normal" [V] (https://itonoho.com/3d-embroidery/) |
| Pull compensation on foam | Turn it off [V] (https://www.ricoma.cn/cn/ndetail13_566) | Not addressed by 糸の帆 |
| Patch edge satin width | ≥ 2.5 mm [V] (https://itonoho.com/wappen/) | ≥ 2 mm at 5 cm, +1 mm per 5 cm [V] (https://www.ricoma.cn/cn/ndetail13_604); 3 mm [S] (https://blog.naver.com/chokhn/120165638688) |
| Minimum stitch | Delete < 0.3 mm [V] (https://www.ricoma.cn/cn/ndetail13_724) | Avoid 0.1–0.5 mm [V] (https://www.ricoma.cn/cn/ndetail13_746); manual stitches ≥ 0.5 mm, 1.5 mm safe [V] (https://itonoho.com/embroidery-back/) |
| Automatic pathing | Unusable to a pro eye; +5,000 stitches [V] (https://itonoho.com/nearest-point/, https://itonoho.com/hitofudegaki/) | Indistinguishable to ordinary viewers [V] (https://itonoho.com/embroidery-branching/) |

---

## 20. Gaps

- nekoshima.exblog.jp refused (403); its rules (inside → outside order, patch border 2–2.5 mm, underlay perpendicular to top, border-first exception for pre-cut patches) are still unverified.
- Korean: zero pages read. No Korean threshold in this file is better than [S].
- 6xiu: the tutorial articles and PDF that the earlier file cites no longer exist at those URLs; only curricula were read.
- Ricoma's rule articles are unattributed reposts; density tables conflict with each other and with the 0.4 mm standard on the same site.
- Not found on any fetched page: minimum lettering heights for CJK scripts; a pull-compensation table by fabric; the angle/width at which a satin junction should overlap rather than butt; cap-specific sequencing; the 17 inspection items; the "four corner types" of the Chinese text; Korean qualification standards.
- itonoho keeps its detailed 3D, animal and inspection know-how in paid courses; public pages state principles and a few numbers only.

---

# (1) Source ledger

"Full" = the whole article text was read. "Filtered" = headings plus every line containing a number or a punching keyword were read (the rest of the page was not). "Scanned" = keyword scan only, nothing relevant found.

## itonoho.com (糸の帆) — https://itonoho.com/<slug>/

| Slug | Title (original) | Translation | Read |
|---|---|---|---|
| satin-tatami | 刺繍ステッチの基本！「サテン」と「タタミ」の使い分けについて | Stitch basics: when to use satin and tatami | Full |
| stitch-angle | ステッチ角度によって変わる刺繍のイメージ！細かく調整するコツは？ | How stitch angle changes the look; fine-tuning tips | Full |
| manual-auto | マニュアルパンチとオートパンチの違いとは？ | Manual versus auto punching | Full |
| photo-trace | 写真をイラスト化して刺繍データを作ってみた | Making data from a photo turned into an illustration | Full |
| anti-fray | ミシン刺繍のほつれ止めテクニック！糸切り回数を少なくするコツとは？ | Tie-off technique; how to reduce trims | Full |
| material-puckering | 丸い刺繍は難しい？縫い縮みを考慮した刺繍データの作り方 | Are circles hard? Data that allows for shrink | Full |
| undersew | 下縫いの目的と重要性！逆にしない方が良いケースもある？ | Purpose of underlay; cases where it is better omitted | Full |
| donut-sewing | ドーナツ縫いで刺繍の重なりをなくそう！ステッチを重ねるデメリット | Knock-outs; drawbacks of stacking stitches | Full |
| stitch-scale | 刺繍データの拡大・縮小って出来るの？リサイズと拡張子の関係 | Can data be scaled? Resizing and file types | Full |
| connectors | つなぎ糸（渡り糸）の特徴と使い方。販売するときの処理はどうする？ | Connector threads: properties, use, handling for sale | Full |
| stitch-point | ステッチポイントの調整による面縫いの表現テクニック | Expressive fills by adjusting needle points | Full |
| embroidery-back | ミシン刺繍の裏面が汚い時のデータ修正方法 | Fixing the data when the back is messy | Full |
| program-split | プログラムスプリットとは？ミシン刺繍ならではの装飾的な面縫い | Program split: decorative fills | Full |
| overlap | ステッチを重ねることで生まれる刺繍の表現 | Effects created by layering stitches | Full |
| measuring-tools | 測定系ツールを駆使した丁寧な刺繍データ作り | Careful data making with measuring tools | Full |
| resize | 基準線を使ったサイズ変更。下絵画像の調整にも便利です【Wilcom ES】 | Resizing by reference line | Full |
| correction | 刺繍データの検品講習サービスはじめました | Data inspection lesson service | Full |
| nearest-point | 「最近のポイント」と「ブランチング」の違いは？自動で糸切りを最小限に抑える | Closest point versus branching | Full |
| smart-corner | スマートコーナーとは？角度のきついコーナーも綺麗に刺繍できます | Smart corners for sharp angles | Full |
| 3d-embroidery | 3D刺繍とは？3Dフォーム（ウレタン）を使った立体的なミシン刺繍 | 3D embroidery with foam | Full |
| wappen | 綺麗な刺繍ワッペンの作り方。ヒートカットで端が汚れるのを防ぐテクニック | Clean patches; keeping heat-cut edges clean | Full |
| heat-cutting | ヒートカットのやり方と必要な道具まとめ | Heat cutting: method and tools | Full |
| thread-loop | ミシン刺繍で糸のループや鳥の巣ができる原因とは？対処法まとめ | Causes of loops and bird-nests | Full |
| line-stitch | ラインステッチの上手な使い方【Wilcom ES】 | Using contour (line) stitch well | Full |
| color-change | 色替えの回数を自動で最適化する方法【Wilcom ES】 | Optimising colour changes automatically | Full |
| knit-embroidery | Tシャツなど、ニット素材へのミシン刺繍のコツは？ | Embroidering knits such as T-shirts | Full |
| hitofudegaki | 刺繍データの一筆書きが怖くなくなる！プロがやってるマニュアルパンチの考え方 | One-path data without fear: how professionals think | Full |
| embroidery-branching | 刺繍データの糸切りを減らす方法。Wilcom ES「ブランチング」で簡単に一筆書き | Reducing trims with branching | Full |
| robot | ロボットの刺繍ワッペンを作りました | Making a robot patch | Full |
| chemical-lace | ケミカルレース（自立型レース）の作り方 | Making free-standing lace | Full |
| font-data | 刺繍の名入れサービスを始めるならフォントデータは必要？ | Do you need font data for a name service? | Full |
| auto-fabric | 自動生地設定とは？生地に合わせた適切なステッチ値に一括調整 | Auto fabric settings | Full |
| wilcom-training (page) | 刺繍ソフト講習カリキュラム【対面・リモート】 | Software course curriculum | Full up to the technique classes |
| embroidery-manual (page) | 読んで学べるミシン刺繍教室 | Read-and-learn embroidery classroom (index) | Full (index only) |
| embroidery-data, estimation, service (pages) | 刺繍データの作成代行について etc. | Data-making service, price list, services | Filtered; no rules |
| 3d-form | サンペルカを使って3Dフォームのちぎれやすさを実験してみた | Foam tear-off experiment | Filtered |
| time-saving | 知らないと損する！？業務用刺繍ソフトならではの時短ツールとは | Time-saving tools in pro software | Filtered |
| emb-learning | 刺繍データ作成の習得にはどれくらいの期間がかかるの？ | How long does it take to learn? | Filtered |
| cat-embroidery | 毛並みも再現！ネコ刺繍の作り方【ミシン刺繍】 | Cat embroidery with fur | Filtered |
| font-transformation | フォント（文字）を変形する方法【Wilcom ES】 | Transforming fonts | Filtered |
| es-connectors | レタリングの接合タイプを使いこなそう【Wilcom ES】 | Lettering join types | Filtered |
| string-name | ストリングステッチを使ったネーム刺繍 | Name embroidery with string stitch | Filtered |
| offset-advanced | 上級オフセットとは？刺繍デザインのアウトラインボーダーを簡単に作成 | Advanced offsets for outline borders | Filtered |
| gradation | グラデーション機能でミシン刺繍に奥行きを付けよう | Gradation | Filtered |
| hand-stitch-effect | 手縫い風のミシン刺繍がしたい！Wilcom ESの「手縫い風効果」を使ってみた | Hand-stitch effect | Filtered |
| curved-fills | カーブ効果とは？曲線のラインでミシン刺繍に動きを与える | Curve effects | Filtered |
| illustrator-emb | Illustratorは刺繍データ作りに必要なの？ | Is Illustrator needed? | Filtered |
| embroidery-cloth | ミシン刺繍に適した生地（布）とは？よく使われる生地を紹介します | Fabrics suited to embroidery | Filtered |
| interlining | ミシン刺繍における「接着芯」の役割とは？選び方も合わせて紹介 | Role of fusible interfacing | Filtered |
| embroidery-needle, thread-thickness | (needle and thread-weight pages) | Needles; thread thickness | Filtered |
| freehand | 絵を描くように刺繍がしたい！液タブを使った刺繍データ作りを紹介 | Free-hand data with a pen display | Filtered |
| pattern | バスケットの刺繍データから学ぶ手軽な表現方法3選 | Three easy effects from a basket design | Filtered |
| auto-line | オートパンチで作る2種類の線画刺繍。塗り絵のように色付けもできます！ | Two kinds of line-art embroidery by auto punch | Filtered |
| embroidery-frame | ミシン刺繍枠の正しい使い方！デザインや生地に応じて使い分けよう | Using hoops correctly | Filtered |
| motifs, cross-stitch, stipple, stained-glass, dot-embroidery, data-transfer, ai-soft | (feature pages) | Motif fill, cross-stitch, stipple, stained glass, dot 3D, data transfer, AI software | Filtered (hit lines only) |
| about 50 further posts | machine reviews, prices, software purchase, shop news, materials | — | Scanned, no punching rules |

## www.ricoma.cn (瑞珂玛) — https://www.ricoma.cn/cn/ndetail<id>

| Id | Title (original) | Translation | Read |
|---|---|---|---|
| 13_663 | 瑞珂玛教您电脑绣花制版的15个技巧，建议收藏 | 15 punching tips | Full |
| 13_427 | 做到这7点，你就是一个合格的绣花制版师！ | Do these 7 things and you are a qualified puncher | Full |
| 13_604 | 超实用的基础打版技巧，建议保存收藏 | Very practical basic punching techniques | Full |
| 13_724 / 13_539 | 【打版技巧】小针步及密度的处理 | Handling small stitches and density | Full |
| 13_735 | 打版时，几种常见的花样图形尺寸应加大的比例 | Enlargement ratios for common motif types | Full |
| 13_746 | 8个制版技巧，助您绣出漂亮花样！ | 8 punching tips | Full |
| 14_598 | 圆标的制版方法实例 | Worked example: punching a round logo | Full |
| 13_538 | 电脑绣花中常见的针法，你知道几种？ | Common stitch types | Full |
| 13_613 | 怎样避免绣花机走位？ | How to avoid registration shift | Full |
| 13_566 | 栩栩如生的3D立体绣，原来是这样绣出来的！ | How 3D foam embroidery is made | Full |
| 13_670 | 绣花时，布料总是起皱？不如试试这几个方法 | Fabric always puckers? Try these | Full |
| 13_276 | 省时省钱的5个帽绣技巧 | 5 cap tips | Full |
| 13_324 | 来自帽绣专家们的刺绣技巧 | Tips from cap experts | Full |
| 13_653 | 章仔要怎么绣？简单几步搞定它！ | How to sew a patch | Full |
| 13_516 | 教你巧用金银线，降低断线率 | Using metallic thread with fewer breaks | Full |
| 13_738 | 金银线刺绣容易断线？这7个技巧你必须知道！ | 7 metallic-thread tips | Full |
| 13_498 | 布料"难弄"？你需要选对衬纸！ | Difficult fabric? Choose the right backing | Full |
| 13_624 | 绣花衬这样用，事半功倍 | Using backing well | First two-thirds |
| 13_263, 13_495, 13_671, 13_666 | 贴布绣 articles | Appliqué tutorials and skipped-stitch fixes | Full |
| 13_546 | 如何挑选电脑绣花针？ | Choosing needles | Filtered |
| 13_524, 14_258, 13_563, 13_536, 14_519, 13_662 | colour matching, crafts overview, cap hoops, cap making, thread | — | Filtered; almost no rules |
| 13_1084 | 降低返工损耗！绣花工厂量产提质实用技巧 | Reducing rework in mass production | Image-only page, no text |
| 13_1113 | 做帽子刺绣，这些细节别忽略 | Cap embroidery details | Image-only page, no text |
| ~20 others | product and promotional posts | — | Scanned, no rules |

## www.6xiu.com (联科绣花培训 / 六绣)

| URL | Title | Translation | Read |
|---|---|---|---|
| https://www.6xiu.com/jpx.htm | 绣花制版培训 (school course page) | Punching training course | Full |
| https://www.6xiu.com/jyc.htm | 视频教程 (video course syllabus) | Video tutorial syllabus | Full |
| https://www.6xiu.com/ydypx.html | 一对一培训 | One-to-one training | Full |
| /Article/emb/201304/74391.html, /d/file/embfile/free/soft/6xiucom.pdf | (tutorial and PDF cited by the earlier file) | — | 404 — gone |

## nekoshima.exblog.jp
Home page and `/12306576/`: HTTP 403 from the site. Not read.

## search.naver.com (blog tab), snippets only
38 queries, among them 자수 펀칭 기초, 자수 펀칭 순서, 자수 밑박음, 사틴 다다미 차이, 와펜 펀칭, 윌컴 펀칭 강좌, 자수 펀칭 겹침, 펀칭 당김 보정, 한글 자수 최소 크기, 컴퓨터자수 디자인 과정, plus follow-ups on density, small text, caps, foam, appliqué, stroke order, towels, underlay and sample testing. Result blogs quoted in this file (all [S]): chokhn, emb_art, dpmsk12, spacetania, embdesign, applejasu, izasu_40, tkacht422, liverpea, embme, krisnco, cheongpa_jasu, zazaknamu_jasu, dragonvalleys1115, bodlez, gorillajasu, com-jasu, wonmi514, jo-march, jasuzipshop, gogiryu1, nomincustom, standard_custom (all blog.naver.com) and mydesigncap.tistory.com.

---

# (2) Corrections to east_asia_sources.md

Rule numbers refer to §7 of the earlier file.

| Earlier rule | Verdict and what the page actually says |
|---|---|
| A1 width bands, 7 mm / 12 mm caps | **Confirmed** for the itonoho part: boundary "5～10mm", 7 mm on snag-prone clothing, 12 mm otherwise (https://itonoho.com/satin-tatami/). The 0.7–1 mm lower bound is not on that page; the only lower bound found is a Korean snippet of 0.7 mm [S]. |
| A2 prefer satin | **Confirmed** verbatim (https://www.ricoma.cn/cn/ndetail13_427). |
| A5 symmetric parts same stitch type (联科 PDF) | **Unverifiable**: the PDF returns 404. |
| A6 blurry tatami edge → satin border, attributed to itonoho/satin-tatami | **Contradicted as attributed**: that page contains no such statement. The nearest verified statements are that heat-cut patches benefit from a satin outline (https://itonoho.com/heat-cutting/) and a Korean snippet that tatami is ringed with satin "깔끔함을 위해서" [S]. |
| B8 "text ≤ 10 mm → run stitch is sufficient; ≤ 5 mm → no underlay" | **Corrected**: the sentence is about the letter's **underlay**: "1cm以内の文字は、せいぜいランニングステッチ程度で十分。5mm以下なら下縫いを入れないのが無難". Letters ≤ 1 cm get at most a running-stitch underlay; it does not say the letters themselves are sewn in run stitch (https://itonoho.com/undersew/). |
| B10 small letters: one centre underlay line, short stitches (丽绣坊) | **Confirmed from another page**: "一根底线足矣，且针步要小" (https://www.ricoma.cn/cn/ndetail13_427); the "on top of a fill" condition is not there. |
| B11 horizontal bar on top at stroke crossings (Tajima agent) | **Not confirmed; partly contradicted**: itonoho says overlap follows stroke order "一般的" and that shops differ (https://itonoho.com/stitch-angle/), and that pro fonts sometimes break stroke order for looks (https://itonoho.com/font-data/). The "horizontal on top" rule stays [S]. |
| C12 underlay by width (< 1 mm zigzag, 1–5 mm centre, ≥ 12 mm edge + opposing 2–5 mm) | **Confirmed** (https://www.ricoma.cn/cn/ndetail13_604). Addition: itonoho puts the centre-run case at satin "2mm以内" (https://itonoho.com/undersew/). |
| C13 tatami underlay perpendicular to top | **Partly confirmed**: itonoho names tatami underlay for wide fills and says to try various angles, without "perpendicular"; a Ricoma page does say perpendicular, for soft thin fabric (https://www.ricoma.cn/cn/ndetail13_670); Ricoma 13_604 says "opposing angle". The nekoshima source stays unverified. |
| C14 underlay by fabric; knit underlay first | **Confirmed** (https://www.ricoma.cn/cn/ndetail13_427, https://itonoho.com/knit-embroidery/). |
| C15 global underlay under a cluster, attributed to itonoho/undersew | **Corrected source**: it is on the robot-patch page ("最初に全体の下縫いをする"), not on undersew (https://itonoho.com/robot/). |
| C16 over-wide satin → underlay mandatory (Ricoma 7点) | **Not found** on that page. The page says more underlay for coarse fabric and less for tight weaves. |
| D17 layer order overrides colour grouping | **Confirmed in substance** from a different page: colour optimisation keeps stacking order (https://itonoho.com/color-change/). The 联科 PDF is gone. |
| D18 background → subject, outlines last | **Partly confirmed**: the round-logo example runs fills → thin lines → lettering (https://www.ricoma.cn/cn/ndetail14_598). The slogans 由后向前 etc. were not on any reachable page. |
| D19 inside → outside | **Confirmed in Chinese only**: "从中心往外围打出" (https://www.ricoma.cn/cn/ndetail13_613). nekoshima unverified. A Korean lace example goes outside → inside [S]. |
| D20 pre-cut patch: border first (nekoshima) | **Unverifiable** (403). |
| D21 minimise colour changes, one colour in one pass | **Confirmed** (https://www.ricoma.cn/cn/ndetail13_663, https://www.ricoma.cn/cn/ndetail13_746), with the counter-statement that more colour changes reduce shift (https://www.ricoma.cn/cn/ndetail13_613). "Darker before lighter" was not found. |
| D22 shape → reorder → connect | **Confirmed** verbatim, plus the 5,000-stitch / 10-minute figure (https://itonoho.com/hitofudegaki/). |
| D23 start points | **Confirmed** (https://www.ricoma.cn/cn/ndetail13_663, https://itonoho.com/anti-fray/, https://itonoho.com/robot/). |
| D24 connector table, 1 mm / 4 mm | **Confirmed**; the 1 mm / 4 mm figures are on anti-fray, the table on connectors. |
| E25 2–3 stacked objects | **Confirmed** (https://itonoho.com/donut-sewing/, https://itonoho.com/overlap/). |
| E26 knock-out overlap 1.0 mm / 1–3 mm | **Confirmed**, with corrected source for the 1.0 mm: it is item 15 of the ricoma.cn list (https://www.ricoma.cn/cn/ndetail13_663), not only the unreachable ricoma.com.cn page. |
| E27 fill 0.7–2 mm under satin border | **Confirmed** (https://www.ricoma.cn/cn/ndetail13_604). |
| E28 挡针 0.3–0.4 mm, 垫针 1.0–1.2 mm | **Confirmed** on ricoma.cn item 13 (https://www.ricoma.cn/cn/ndetail13_663). |
| Earlier §3 reading "avoid same-colour overlap" (Ricoma list) | **Corrected**: item 14 reads "完全同向异色重迭" — same direction, **different** colour, fully overlapping. |
| Earlier claims "非必要勿用踏踏米" and "stitches under 0.9 mm" as part of the Ricoma list | **Not on ricoma.cn**: the 15-item list was read in full and has neither. They belong to the ricoma.com.cn "十八点" page, which was not fetched. |
| E29 thin upper layers / delete duplicate underlay | **Confirmed** (https://www.ricoma.cn/cn/ndetail13_724, https://www.ricoma.cn/cn/ndetail13_746). |
| F30 compensation wording | **Confirmed** on ricoma.cn item 9 ("前后内退一针, 两侧加出缩补偿") and by the felt experiment (https://itonoho.com/material-puckering/). |
| F31 compensation 0.3–0.5 / 0.8–1.2 mm | **Unverified** (hosts not reachable). Only verified figures: 0.5–1 mm distortion on felt circles; 0.5 mm applied to round patch parts. |
| F33 different angles for adjacent regions | **Confirmed** (https://itonoho.com/stitch-angle/, https://www.ricoma.cn/cn/ndetail13_663). |
| G34 delete < 0.3 mm; machine floors | **Confirmed** (https://www.ricoma.cn/cn/ndetail13_724, https://www.ricoma.cn/cn/ndetail13_604). The 0.9 mm sliver rule is unverified. |
| G35 lock stitches, 0.6 mm | **Confirmed** (https://www.ricoma.cn/cn/ndetail13_427, https://www.ricoma.cn/cn/ndetail13_604). |
| G36 patch border widths; "no border around metallic thread" | **Partly confirmed**: itonoho gives ≥ 2.5 mm (https://itonoho.com/wappen/); border-run overlap confirmed (https://www.ricoma.cn/cn/ndetail13_663). The 2–2.5 / 3–3.5 mm figures (nekoshima) are unverified. "No border around metallic thread" was **not found** on either Ricoma metallic article. |
| G37 pre-flight checklist | **Confirmed** (https://www.ricoma.cn/cn/ndetail13_427). |
| Earlier note that branching "adds stitches / causes 柄ズレ" attributed to the nearest-point page | **Corrected source**: those statements are on hitofudegaki; nearest-point says "unwanted travel runs" and "dirtier than manual". |
| All nekoshima rules | **Still [S]**: site refused. |
| All Korean rules | **Still [S]**: no Korean page was readable. |

---

# (3) Glossary KR – JP – ZH – EN, marked by whether I saw the term in use

Marks: **V** = seen in running text on a fetched page; **S** = seen only in a Naver snippet; **–** = not seen by me in this pass (carried over from the earlier file or standard usage, unverified here).

| English | Korean | Japanese | Chinese |
|---|---|---|---|
| digitizing / punching | 펀칭 (S), 디지타이징 (S), 자수 데이터 (S) | パンチング (V), 刺繍データ作成 (V), デジタイズ (V) | 制版 (V), 打版 (V), 版带 (V), 花版 (V) |
| manual / auto punching | 수동펀칭 (S), 자동펀칭·오토디지타이징 (S) | マニュアルパンチ (V), オートパンチ (V) | 自动打版 (V) |
| run stitch | 런닝·러닝 (S), 런닝선 (S) | ランニング (V), 走り縫い (–) | 单针 (V), 平针 (V), 走线 (V) |
| triple run | 트리플런 (S) | トリプルランニング (V) | 三次绣 (V), 三针 (V) |
| manual stitch | 매뉴얼 스티치 (S) | マニュアルステッチ (V) | 手动单针 (V) |
| satin | 사틴 (S), 새틴 (S), 싸틴 (S), 샤틴 (S), 사틴 시리얼 (S, Wings) | サテン (V), コラム (V) | 平包针 (V), 包针 (V), 挨针 (V), 埃针 (V) |
| tatami / fill | 다다미 (S), 채우기 (S) | タタミ (V), 埋め縫い (V), 複合埋め縫い (V), 面縫い (V) | 他他米 (V), 它它米 (V), 榻榻米 (V), 填针 (V) |
| E-stitch | – | – | E字针 (V) |
| blend / long-short | 보카시 (S) | ぼかしステッチ (V) | 插针 (V) |
| zigzag | 지그재그 (S) | ジグザグ (V) | 锯齿针 (V) |
| underlay | 밑박음 (S), 밑밖음 (S), 언더레이 (S), 밑자수 (S) | 下縫い (V), 下打ち (V) | 底线 (V), 打底 (V), 下缝针 (V), 底针 (V) |
| centre-run / edge-run underlay | – | 中心ランニング (V), ふちランニング·エッジラン (V) | 对中走的底线 (V), 绕图形一周 (V) |
| density / spacing | 밀도 (S) | 密度 (V), ステッチ間隔 (V) | 密度 (V), 间距 (V) |
| stitch length | 땀폭 (S), 침폭 (S), 스티치 길이 (S) | ステッチ長 (V), 振り幅 (V) | 针步 (V), 针长 (V), 针距 (V) |
| stitch count | 침수 (S), 땀수 (S) | ステッチ数 (V) | 针数 (V) |
| stitch direction / angle | 결 (S), 스티치 방향 (S) | ステッチ角度 (V), 縫い方向 (V) | 绣向 (V), 角度 (V) |
| shrink / pull | 수축 (S), 오그라듬 (S), 당김 (S) | 縫い縮み (V) | 收缩 (V) |
| pull compensation | 당김 보정 (S), 당기기 보정 (S) | 縮み補正 (V) | 收缩补偿 (V), 缩补偿 (V), 拉力补偿 (V) |
| puckering | 퍼커링·파카링 (S), 원단이 우는 현상 (S) | パッカリング (V) | 起皱 (V) |
| registration shift | 틀어짐 (S) | 柄ズレ (V), 縫いずれ (V) | 走位 (V) |
| knock-out | – | ドーナツ縫い (V), くり抜き (V), 中抜き (V), 切り抜き (V) | 挖 (V) |
| overlap | 겹침·오버랩 (S) | オーバーラップ (V), 重なり (V) | 重叠 (V), 重迭 (V) |
| blocking run | – | – | 挡针 (V) |
| pad / support run | – | – | 垫针 (V) |
| sew order / sequence | 작업 순서 (S), 박히는 순서 (S), 개체 순서 (S) | 縫い順 (V) | 色序 (V), 走线顺序 (V) |
| one continuous path | – | 一筆書き (V), 一筆描き (V) | 联线 (V) |
| connector thread | 연결선 (S) | つなぎ糸 (V), 渡り糸 (V), トラベルランニング (V) | 联线 (V), 跳线 (V) |
| jump | 점프 (S) | ジャンプ (V) | 跳针 (V) |
| trim | 사절 (S) | 糸切り (V) | 剪线 (V) |
| tie-off / lock stitch | 매듭 (S), 고정·잠금 (S) | ほつれ止め (V), 止め縫い (V), 返し縫い (V) | 锁针 (V) |
| start / end point | – | 開始点·終了点 (V) | 起针点 (V), 起点·结束点 (V) |
| colour change | 칼라 체인지 (S) | 色替え (V) | 换色 (V), 换线 (V) |
| closest-point join / branching | – | 最近のポイント (V), ブランチング (V) | 智能连接 (V, syllabus) |
| smart corner (mitre / cap / lap) | – | スマートコーナー (V), マイター·キャップ·ラップ (V) | 智能拐角 (V, syllabus) |
| segmenting a shape | 쪼개다 (S) | 分割 (V) | 分段打 (V), 分片打法 (V), 平包针分断 (V, syllabus) |
| short stitches | – | – | 短针步 (V), 小针步 (V) |
| show-through | 바닥이 비침 (S) | 透け (V) | 露底 (V), 露线 (V) |
| outline / border | 테두리 (S), 외곽선 (S), 아웃라인 (S) | アウトライン (V), 縁 (V) | 包边 (V), 边线 (V) |
| patch / emblem | 와펜 (S), 패치 (S), 엠블럼 (S) | ワッペン (V) | 章仔 (V), 臂章 (V) |
| heat cut / die / laser cut | 인두 컷팅 (S), 철형 (S), 레이져컷팅 (S) | ヒートカット (V), レーザーカット (V) | 刀模 (V), 刀模线 (V), 激光切割 (V) |
| appliqué | 아플리케 (S) | アップリケ (V) | 贴布绣 (V), 镶绣 (V), 补花绣 (V) |
| 3D foam embroidery | 입체자수 (S), 엠보자수 (S), 고무자수 (S), 스펀지 (S), 에바폼 (S) | 3D刺繍 (V), ウレタン (V), 3Dフォーム (V) | 立体绣 (V), 泡沫 (V), EVA胶 (V) |
| backing / topping | 심지 (S), 비닐 (S) | 下紙 (V), 接着芯 (V), 水溶性シート (V) | 衬纸 (V), 底衬 (V), 面衬 (V), 水溶衬 (V) |
| hoop | 수틀 (S) | 刺繍枠 (V) | 绣框 (V), 箍框 (V) |
| loops / bird-nest | 실 뭉침 (S) | ループ (V), 鳥の巣 (V) | – |
| sample / test sew | 샘플 (S), 테스트 (S) | 試し縫い (V) | 试版 (V), 打样 (–) |
| contrast thread colour | – | – | 色反 (V) |
| layer (Wings software) | 필름 (S) | – | – |
| nap / pile | 기모 (S), 융모 (S) | 毛足 (–) | 绒毛 (V), 长毛 (V) |

Spelling note for a Korean-language tool: the snippets show at least four live spellings of satin (사틴 / 새틴 / 싸틴 / 샤틴), two of underlay (밑박음 / 밑밖음, plus the loanword 언더레이) and two of run (런닝 / 러닝). A program's Korean UI or search should accept all of them. [S]

---

# (4) Rules that could be automated directly

Format: IF condition → THEN action — source — tag. Units are mm unless stated. Numbers are single-source defaults to tune by sew-out. Rules whose wording combines sources are marked [?] after the tag of the underlying facts.

**A. Planning and sizing**
1. IF artwork is loaded → measure minimum and maximum local width of every shape at final size before choosing stitch types; flag shapes too thin for satin or too wide for the stitch-length cap. — https://itonoho.com/measuring-tools/ — [V]
2. IF a design is resized → recompute stitch count, density, underlay and pull compensation; never scale stitches only. — https://itonoho.com/stitch-scale/ — [V]
3. IF input is a stitch file (.dst) AND requested scale change > 5 % → refuse or warn. — https://itonoho.com/stitch-scale/ — [V]
4. IF base is water-soluble lace, hexagonal mesh or Swiss mesh → scale artwork to 110 %; 定型沙 → 107–110 %. — https://www.ricoma.cn/cn/ndetail13_735 — [V]
5. IF target fabric changes → swap a preset that changes three things per object class (tatami, wide satin, narrow satin, lettering): spacing/length, pull compensation, underlay type. — https://itonoho.com/auto-fabric/ — [V]
6. IF any line in the artwork is thinner than 1.0 at final size → warn that it will clump or must become run stitch. — https://blog.naver.com/nomincustom/224524659050 — [S]

**B. Stitch type**
7. IF local width ≤ W_max → satin; ELSE tatami. W_max = 7 on clothing or snag-prone items, 12 otherwise; treat 5–10 as a soft zone where appearance decides. — https://itonoho.com/satin-tatami/ — [V]
8. IF both satin and tatami are feasible AND no look preference is given → satin. — https://www.ricoma.cn/cn/ndetail13_427 — [V]
9. IF block width ≥ 12 → not satin. — https://www.ricoma.cn/cn/ndetail13_604 — [V]
10. IF a tatami shape has a narrow portion → convert that portion to satin. — https://www.ricoma.cn/cn/ndetail13_746 — [V]
11. IF a shape is too thin for satin → run stitch; IF a single pass looks weak → double pass or triple run, with needle points of the second pass offset from the first. — https://itonoho.com/embroidery-back/ — [V]
12. IF line weight < 0.7 → run stitch. — https://blog.naver.com/tkacht422/223754547948 — [S]
13. IF object is lettering → satin by default. — https://www.ricoma.cn/cn/ndetail13_663 — [V]
14. IF letter height ≈ 50 AND stroke width > 5 → offer tatami. — https://itonoho.com/satin-tatami/ — [V]
15. IF design is tiny (about 10) AND columns crowd each other → replace columns with run stitch and drop details. — https://itonoho.com/embroidery-back/ — [V]

**C. Direction**
16. IF adjacent blocks share a colour → give them different angles to separate them and create relief. — https://itonoho.com/stitch-angle/ — [V]
17. IF two adjacent objects would meet at exactly 90° with different directions, OR a different-colour object fully overlaps another with the identical direction → change one angle. — https://www.ricoma.cn/cn/ndetail13_663 — [V]
18. IF a satin shape is narrow → tilt its angle line instead of stitching square across. — https://www.ricoma.cn/cn/ndetail13_746 — [V]
19. IF fabric is soft and thin → set underlay direction perpendicular to the top direction. — https://www.ricoma.cn/cn/ndetail13_670 — [V]
20. IF lettering strokes overlap → default stacking order = stroke order, user-overridable per glyph. — https://itonoho.com/stitch-angle/, https://itonoho.com/font-data/ — [V]

**D. Underlay**
21. IF satin width < 1 → zigzag underlay. — https://www.ricoma.cn/cn/ndetail13_604 — [V]
22. IF satin width ≤ 2 (JP) or within 1–5 (ZH) → centre-run underlay. — https://itonoho.com/undersew/, https://www.ricoma.cn/cn/ndetail13_604 — [V]
23. IF satin is wider → edge run, plus zigzag or double zigzag when shrink resistance or loft is wanted. — https://itonoho.com/undersew/ — [V]
24. IF fill block ≥ 12 → one edge run around the shape + underlay at an angle opposing the top, spacing 2–5. — https://www.ricoma.cn/cn/ndetail13_604 — [V]
25. IF letter height ≤ 5 → no underlay; IF ≤ 10 → single running underlay only, with short stitches. — https://itonoho.com/undersew/, https://www.ricoma.cn/cn/ndetail13_427 — [V]
26. IF fabric has nap → underlay stitch length ≥ 4 (normal 2.5) and require topping for loops. — https://itonoho.com/undersew/ — [V]
27. IF fabric is coarse → more underlay; IF tightly woven → less. — https://www.ricoma.cn/cn/ndetail13_427 — [V]
28. IF fabric is knit → generate underlay as separate, fabric-tuned objects and tune it before density or compensation. — https://itonoho.com/knit-embroidery/ — [V]
29. IF a design consists of many small adjacent objects in mixed colours → insert one whole-design underlay as the first object. — https://itonoho.com/robot/ — [V]
30. IF an area uses blend / long-short stitches → put a full light tatami block under it. — https://www.ricoma.cn/cn/ndetail13_427 — [V]
31. IF coverage is insufficient → strengthen underlay first; raise top density only after that. — https://itonoho.com/undersew/ — [V]
32. IF two underlay passes coincide → delete the duplicate. — https://www.ricoma.cn/cn/ndetail13_746 — [V]
33. IF an edge-run underlay lies closer to the edge than its margin allows (pokes out, or thin-satin underlay drifts) → increase inset; flag in the final check. — https://itonoho.com/undersew/, https://www.ricoma.cn/cn/ndetail13_427 — [V]
34. IF a curve effect is applied on stretch fabric → disable auto underlay and add a wide lattice at 45°. — https://itonoho.com/curved-fills/ — [V]

**E. Density and stitch length**
35. Default satin spacing 0.4; IF column width is very short → loosen. — https://www.ricoma.cn/cn/ndetail13_724 — [V]
36. IF stitch count must drop → loosen tatami 0.4 → 0.45 → 0.5 before touching underlay. — https://www.ricoma.cn/cn/ndetail13_538 — [V]
37. IF any stitch < 0.3 → delete it; floor by machine class 0.3 / 0.4 / 0.5 / 0.6. — https://www.ricoma.cn/cn/ndetail13_724, https://www.ricoma.cn/cn/ndetail13_604 — [V]
38. IF manual stitches in a tiny design are spaced < 0.5 → warn (hard embroidery); target about 4 threads per mm. — https://itonoho.com/embroidery-back/ — [V]
39. IF a travel run will be hidden → stitch length 3.5–5. — https://www.ricoma.cn/cn/ndetail13_538 — [V]
40. IF run stitch turns sharply → shorten stitch length locally; IF satin turns a corner → lengthen stitches slightly and repair inner short stitches. — https://www.ricoma.cn/cn/ndetail13_538, https://www.ricoma.cn/cn/ndetail13_746 — [V]
41. IF thread is metallic → lower density, forbid ≥ 3 stacked layers and tiny stitches. — https://www.ricoma.cn/cn/ndetail13_516 — [V]
42. IF layers stack → lower density of the upper layer or delete duplicated stitches. — https://www.ricoma.cn/cn/ndetail13_724 — [V]
43. IF satin stitch length would exceed 12.7 → split it (a jump is inserted above that length). — https://blog.naver.com/applejasu/223291200639 — [S]

**F. Compensation**
44. Per object: extend along the stitch direction and pull back about one stitch at the two ends across it. — https://www.ricoma.cn/cn/ndetail13_663, https://itonoho.com/material-puckering/ — [V] (axis mapping of the Chinese "前后 / 两侧" is my reading [?])
45. IF shape is a circle or round part → pre-stretch along the stitch direction; starting values 0.5 on fused felt, 1.0 on unfused felt, 0.5 on round patch parts; more on stretchier directions (woven bias, knit crosswise). — https://itonoho.com/material-puckering/, https://itonoho.com/robot/ — [V] (mapping to a formula [?])
46. IF a run-stitch border follows a fill → place it 0.1–0.3 inside at the stitch ends and 0.1–0.3 outside along the stitch sides. — https://www.ricoma.cn/cn/ndetail13_604 — [V] (which side is "inside" is my reading [?])
47. IF satin has a right-angle corner → add shrink allowance at the corner. — https://www.ricoma.cn/cn/ndetail13_746 — [V]
48. IF object is foam 3D → pull compensation off, short-stitch function off. — https://www.ricoma.cn/cn/ndetail13_566 — [V]

**G. Overlap and knock-out**
49. IF stacked objects at a point ≤ 3 → allow; ELSE knock out the hidden part (or thin its density there). — https://itonoho.com/donut-sewing/ — [V]
50. IF knocking out → keep overlap 1.0 by default, 1–3 by fabric stretch. — https://www.ricoma.cn/cn/ndetail13_663, https://itonoho.com/donut-sewing/ — [V]
51. IF a fill meets a satin border → extend the fill 0.7–2 under the border. — https://www.ricoma.cn/cn/ndetail13_604 — [V]
52. IF two neighbours share the same stitch direction → insert a blocking run 0.3–0.4 from the boundary. — https://www.ricoma.cn/cn/ndetail13_663 — [V]
53. IF two neighbours have different directions AND a gap is predicted → pad with single run at 1.0–1.2 spacing; otherwise no pad. — https://www.ricoma.cn/cn/ndetail13_663 — [V]
54. IF auto-traced input contains doubled fills → knock out before anything else. — https://itonoho.com/donut-sewing/ — [V]

**H. Corners and complex satin**
55. IF satin corner angle is 20–45° → mitre; IF sharper → cap; IF apparel look or stroke-like shape → lap (second stroke over first). — https://itonoho.com/smart-corner/ — [V] (the "sharper → cap" cut-off is the page's wording "especially sharp", no number)
56. IF a satin shape is curved or pointed beyond what one column keeps even → split into segments. — https://www.ricoma.cn/cn/ndetail13_746 — [V]
57. IF a satin object starts → enter it via a short run rather than starting on the satin; place start and end on the longest stitch. — https://itonoho.com/anti-fray/, https://www.ricoma.cn/cn/ndetail13_663 — [V]
58. IF a border run closes on itself → overlap the closing section. — https://www.ricoma.cn/cn/ndetail13_663 — [V]
59. IF satin stitches in a fur/hand-look area exceed 7 → auto split at 4–7. — https://itonoho.com/cat-embroidery/ — [V]

**I. Sequence, connectors, tie-offs**
60. Pipeline: generate all visible objects → sort → insert connectors; never route while shaping. — https://itonoho.com/hitofudegaki/ — [V]
61. Sort constraint: stacking order is a hard constraint; minimise colour changes subject to it. — https://itonoho.com/color-change/ — [V]
62. Default spatial order centre → outward. — https://www.ricoma.cn/cn/ndetail13_613 — [V]
63. Default category order: fills → thin lines and outlines → lettering. — https://www.ricoma.cn/cn/ndetail14_598 — [V]
64. IF a placement or outline run is later covered by satin → keep the two adjacent in sequence. — https://www.ricoma.cn/cn/ndetail13_613 — [V]
65. Start point: circle → top; rectangle → top-right; irregular → highest point; prefer positions a later fill covers. — https://www.ricoma.cn/cn/ndetail13_663, https://itonoho.com/robot/ — [V]
66. Between consecutive same-colour objects → move end/start to nearest points; IF the path is covered by a later object or the gap is tiny → running connector, no tie-off, no trim; ELSE jump with tie-off and trim. — https://itonoho.com/nearest-point/, https://itonoho.com/connectors/ — [V]
67. Trim threshold parameter: 1 for retail-grade, up to 4 for production. — https://itonoho.com/anti-fray/ — [V]
68. Prefer routing connectors along existing outlines or inside underlay. — https://itonoho.com/connectors/ — [V]
69. Tie-in and tie-off with 0.6 run stitches at first needle-down and before every jump or trim; skip the tie-in when the object starts with underlay that is later covered. — https://www.ricoma.cn/cn/ndetail13_604, https://itonoho.com/anti-fray/ — [V]
70. IF the planned order makes the path cross the design repeatedly → penalise (shift risk and extra time; 5,000 extra stitches = 10 min at 500 rpm). — https://itonoho.com/hitofudegaki/ — [V]
71. IF shift risk is high → allow extra colour stops in exchange for a more local order. — https://www.ricoma.cn/cn/ndetail13_613 — [V]

**J. Lettering**
72. IF lettering join mode is unspecified → closest join for plain text; as-digitized for special or bordered fonts; bottom join on towels and pile. — https://itonoho.com/es-connectors/ — [V]
73. IF a glyph comes from automatic font conversion → flag overlap order, overlap gaps and stitch angles for review. — https://itonoho.com/font-data/ — [V]
74. IF lettering colour is close to the ground colour → warn. — https://www.ricoma.cn/cn/ndetail13_427 — [V]
75. IF small letters are on a cap → no underlay. — https://www.ricoma.cn/cn/ndetail13_324 — [V]
76. IF text is on a garment → satin, not tatami (about half the stitches, less puckering). — https://blog.naver.com/liverpea/221508979655 — [S]

**K. Patches, appliqué, foam, caps**
77. IF product is an appliqué-method patch → emit guide line → stop → tack-down → stop → edge satin ≥ 2.5. — https://itonoho.com/wappen/ — [V]
78. IF appliqué motif ≈ 50 → edge satin ≥ 2; add 1 per further 50; die line 2 outside the placement line on loose fabric. — https://www.ricoma.cn/cn/ndetail13_604 — [V]
79. IF product is a heat-cut patch → add a satin outline; require meltable base and non-melting thread. — https://itonoho.com/heat-cutting/ — [V]
80. IF an object is foam 3D → move it to the end, give it its own colour stop, cap open ends, satin denser than flat work, allow trims. — https://www.ricoma.cn/cn/ndetail13_566, https://itonoho.com/3d-embroidery/ — [V]
81. IF product is a cap → keep the design ≥ 12.7 above the brim; retune pull compensation, density and order. — https://www.ricoma.cn/cn/ndetail13_324 — [V]
82. IF product is free-standing lace → single path, overlapped columns with a run under every junction, whole underlay first. — https://itonoho.com/chemical-lace/ — [V]

**L. Final checks**
83. Before export → check: every border present; show-through; thin-satin underlay drift; missing dots, ®, TM, commas and thin lines; stitches below the machine floor; stacked-density hot spots; trim count. — https://www.ricoma.cn/cn/ndetail13_427, https://www.ricoma.cn/cn/ndetail13_604, https://itonoho.com/embroidery-back/ — [V]
84. IF loops are reported in a region → propose rotating its direction from vertical to horizontal and spreading concentrated stitches. — https://itonoho.com/thread-loop/ — [V]
85. IF shift is reported → check underlay inset, underlay density and angle, centre-out order and separated run/cover pairs. — https://www.ricoma.cn/cn/ndetail13_613 — [V]

### Limits of this rule list
- Rules 6, 12, 43 and 76 rest on Korean snippets only.
- Rules 21–24 combine a Japanese shop and a Chinese repost that use different width bands; the bands overlap rather than agree.
- Rule 55 is the only verified numeric selector for corner treatment; rules 52–53 are the only verified numbers for neighbour handling. Both come from single sources.
- Nothing here supplies a per-fabric compensation table or CJK minimum heights; those still need either the unreachable sources or sew-out data.
