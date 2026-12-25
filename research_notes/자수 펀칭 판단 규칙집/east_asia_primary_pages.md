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
- Chinese rule for satin and tatami ends and sides: "前后内退一针, 两侧加出缩补偿" — pull the two ends (across the stitch direction) back by one stitch and add compensation on the two sides (along the stitch direction). The page prints this as a correction of "前后向外伸出一针, 两侧向内缩一针". [V] (https://www.ricoma.cn/cn/ndetail13_663)
- Right-angled satin deforms with fabric shrink → reserve a shrink amount in the data. [V] (https://www.ricoma.cn/cn/ndetail13_746)
- Running-stitch border: place it 0.1–0.3 mm **inside** the needle points of the fill where it runs across the stitch ends, and 0.1–0.3 mm **outside** where it runs parallel to the stitch direction. [V] (https://www.ricoma.cn/cn/ndetail13_604)
- Knock-outs must keep an overlap for shrink (see §8). [V] (https://itonoho.com/donut-sewing/)
- Foam 3D: turn pull compensation and the short-stitch function **off**. [V] (https://www.ricoma.cn/cn/ndetail13_566)
- Interfacing (接着芯) roughly halves the distortion in the felt test and should be applied basically always unless the fabric is very stiff. [V] (https://itonoho.com/material-puckering/, https://itonoho.com/interlining/)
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
