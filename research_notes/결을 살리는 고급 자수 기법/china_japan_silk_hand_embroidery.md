# Silk grain and shading stitches of Chinese and Japanese silk hand embroidery: geometry, colours, veins, relief, quality

State: 2026-12-28. For a program (picture to Tajima DST) and for the report writer. It continues our note "hand_embroidery_direction_and_voids.md" (rules D.., G.., L.., S.., T.. there); direction maps and voids are **not** repeated here. Translations are mine.

**Tags.** `[V]` I read the page text myself. `[V*]` page opened, but only through a fetch tool that hands over extracts written by a model (the patents). `[S]` only the search engine's excerpt was seen; wording approximate. `[M]` my own measurement or calculation. `[?]` my inference. **Nothing here has been sewn out.**

**Words used for the geometry.** *Row* = 批 / 皮, one band of threads. *L* = length of one stitch. *Advance* = distance from the start of one row to the start of the next, measured along the thread. "Covers 8/10" therefore means an advance of 0.2 L. *Column* = the lane of one thread; neighbouring columns are one thread width apart (0.4 mm on our machine). *Layers*: 1.0 = threads side by side, touching, once.

**Old units.** 1 fen (分) = 3.2-3.5 mm, 1 li (厘) = 0.32-0.35 mm, 1 cun (寸) = 32-35 mm `[?]` (the books do not say which foot they mean). All conversions below use this.

**What the main sources are.** Shen Shou's manual of 1919 (*Xuehuan xiupu*, transcription on a blog, read in full); a Suzhou course text on the flat stitches with exact proportions (blog copy, read in full); a Suzhou stitch list of 2006; two chapters of Zhu Feng's *Suxiu* (typed by a reader, many typing errors); Ding Pei's manual of 1821; Chinese patents of 2008-2018. Every Japanese page could only be seen as a search excerpt.

**Short answer**

1. **There are two families, and they differ in one geometric fact.** 抢 (stepped rows of 3-5 mm): the new thread stands in the *same* column as the last one and pierces its end; the steps are meant to be seen. 套 (overlapping rows): the new thread goes into the *gap between* two threads; the steps vanish. "Grain that lives" is 套, with 施 (loose finer threads) on top.
2. **The standard stitch for petals, leaves and feathers is 散套:** outer edge clean, inner ends staggered by 2/10-3/10 of the length; every later row has equally long threads, one on, one off, covers 8/10 of the row before, and is as far from it as the stagger.
3. **With 0.4 mm machine thread the literal 8/10 gives 2.5 layers, far too thick** `[M]`. 6/10 gives 1.25 layers without bare ground. 5/10 gives exactly 1.0 - which is the needle pattern of an ordinary fill with half offset. So the geometry of the simplest overlap (单套, 平套) is already in our fill; what is missing is the **change of colour at the needle points**.
4. **Shades:** 3-4 per colour on common goods, 5-6 for fine leaves and stems, 10 and more for fine flowers; on scales 2 shades at about 1.6 mm, 4-5 from about 3 to 10 mm.
5. **Pale rim, dark inside** is the default for flower and leaf on ordinary goods, for scales and for the peony. Lotus and hibiscus are the reverse. There is no single law.
6. **Fine veins of a petal are sewn after the petal, and only on flowers that show them.** For camellia and peony the book says: not shown. The client's pictures show them, so the picture wins and the rule of the hibiscus applies: petal first, fibres on top.
7. **Relief:** 1 layer of padding in the shade, 2-3 (at most 4) on the lit side, always across the top threads.
8. **Quality is defined in words, not numbers.** The standards found grade colour, strength and visible faults, looked at from 60-80 cm; none gives stitches per cm or a stitch length. The only stitch figure (spacing of 虚实针 at most 2 mm, Canton) is an example in a draft. A Chinese group standard for computer-embroidered fabric does name what the client asks for - stitches "even and flowing", colours that "pass naturally" - and demands it only of the two upper grades.
9. **Published machine versions are few.** The usable ones: a second, looser, longer row that covers half of the first; neighbouring stitches turned by 2-10°; stitch by stitch instead of the software's automatic fill.

## 1. How is each shading stitch built: length, interlock, spacing, layers, order, turns, use?

### Takeaway
The proportions are given as shares of the stitch length, seldom in millimetres: 抢 3-5 mm per row, 平套 10-20 mm per row with 6/10 covered, 散套 8/10 covered with a stagger of 2/10-3/10, 双套 at 3/4 - 2/4 - 1/4. Every overlapping stitch starts with a dense row whose outer edge is clean, works from the rim to the root, and lays each new thread into a gap.

### Cited Findings

**1a. The filling stitches side by side**

| stitch | length of a row | reach over the row before | threads inside a row | order | ends | used for |
|---|---|---|---|---|---|---|
| **齐针 / 缠针** satin: straight, across or slanting | one row, as long as the shape is wide | none | touching; no ground visible, no overlap | one way | clean on both edges | slim petals, leaves, stems - [Suzhou course, flat stitches](https://blog.sina.com.cn/s/blog_01ff92c70102w8dx.html) `[V]`; single-colour parts; not where one petal or leaf carries several shades; good for thin petals such as chrysanthemum - [13 Suzhou stitches](https://blog.sina.com.cn/s/blog_4bc6b1220102xhs6.html) `[V]` |
| **正抢** forward steps | **3-5 mm** - [Suzhou course, flat stitches](https://blog.sina.com.cn/s/blog_01ff92c70102w8dx.html) `[V]`; rows about 1 fen (3.2-3.5 mm) apart - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]` | none; it pierces the middle of the end of the last thread | touching | rim to middle | clean in every row, steps visible | petals and leaves in decorative style |
| **反抢** reverse steps | rows of equal depth | none; goes down against a hold thread (扣线) | touching | middle to rim | a tight arc at every step | the same; for concave petals a line of stem stitch replaces the hold thread - [Suzhou course, flat stitches](https://blog.sina.com.cn/s/blog_01ff92c70102w8dx.html) `[V]` |
| **叠抢** (迭抢) alternate steps | equal rows, **odd** number | joins the ends of both neighbours | touching | rows 1, 3, 5, 7, then 2, 4, 6 | clean | ornamental fruit - [Suzhou course, flat stitches](https://blog.sina.com.cn/s/blog_01ff92c70102w8dx.html) `[V]` |
| **单套** single overlap | no mm; longer than 双套 | row 2 starts in the middle of row 1; row 3 enters row 1 by "一厘许" (about 0.3 mm) | one thread, one gap | rim to inside | first and last row clean, the others uneven | flowers on common goods, thicker thread - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]` |
| **平套** level overlap | **10-20 mm** | row 2 is about 1/10 longer and covers **6/10** of row 1; row 3 lies between the threads of row 2 and meets the end of row 1 | row 1 dense; then one on, one off, gap = thread width | rim to inside | clean | even shading on flat shapes - [Suzhou course, flat stitches](https://blog.sina.com.cn/s/blog_01ff92c70102w8dx.html) `[V]`, [Palace Museum glossary](https://blog.sina.com.cn/s/blog_4d3b17090100d8t9.html) `[V]` |
| **双套** double overlap | shorter than 单套 | Shen Shou: row 3 reaches 1/2, row 4 reaches 1/3 of row 1 - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`. Stitch list: rows 2, 3, 4 enter row 1 at **3/4, 2/4, 1/4** - [Suzhou stitch list 2006](https://blog.sina.com.cn/s/blog_47860854010005yl.html) `[V]` | as 单套 | rim to inside | as 单套 | feathers always; fine flowers - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]` |
| **木梳套** comb overlap | like 单套, looser | 1/2 | every other thread | rim to inside | clean | no use named - [Suzhou stitch list 2006](https://blog.sina.com.cn/s/blog_47860854010005yl.html) `[V]` |
| **散套** free overlap | from row 2 on all threads **equally long**; no mm given | covers **8/10** | row 1 dense; then one on, one off | rim to inside | outer edge clean; inner ends staggered by **2/10-3/10 of L, never more than 1/2** | main stitch of modern pictures - [Suzhou course, flat stitches](https://blog.sina.com.cn/s/blog_01ff92c70102w8dx.html) `[V]`; used most for flowers and feathers - [13 Suzhou stitches](https://blog.sina.com.cn/s/blog_4bc6b1220102xhs6.html) `[V]`; water on dragon robes - [Palace Museum glossary](https://blog.sina.com.cn/s/blog_4d3b17090100d8t9.html) `[V]` |
| **集套** gathered overlap | like 平套 | 6/10 | row 1 slightly open outside; then one on, one off; from row 3 **one hidden short stitch after every three** | outside to centre | all end in the centre - [Suzhou course, flat stitches](https://blog.sina.com.cn/s/blog_01ff92c70102w8dx.html) `[V]`, in one hole - [Suzhou stitch list 2006](https://blog.sina.com.cn/s/blog_47860854010005yl.html) `[V]` | circles, ovals |
| **擞和针** (长短针) flat long-and-short | long | none: threads lie side by side; row 3 meets the end of row 1 | touching | rim to inside | staggered, traces visible | trunks, rocks - [Suzhou course, flat stitches](https://blog.sina.com.cn/s/blog_01ff92c70102w8dx.html) `[V]`, [Palace Museum glossary](https://blog.sina.com.cn/s/blog_4d3b17090100d8t9.html) `[V]` |
| **施针** laid-on threads | free | later threads lie **between** the earlier ones, not on them | first layer open, as a rule "间隔两针" (a gap of two threads), equal distances | layer by layer | free, uneven | birds, cats - [Suzhou course, flat stitches](https://blog.sina.com.cn/s/blog_01ff92c70102w8dx.html) `[V]`; of its uses seven to eight tenths are birds and animals, two to three tenths clouds, water, slopes - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]` |
| **虚实针** open-and-dense | from long to short | - | from sparse to dense, from thick to thin thread | - | staggered | grass, animal hair - [Palace Museum glossary](https://blog.sina.com.cn/s/blog_4d3b17090100d8t9.html) `[V]`, [Hunan, how it is made](https://blog.sina.com.cn/s/blog_9649beca010169bx.html) `[V]` |
| **偏毛套** feather overlap | lengths slightly uneven | as 双套 | as 双套 | along the barbs | uneven | feathers - [Suzhou stitch list 2006](https://blog.sina.com.cn/s/blog_47860854010005yl.html) `[V]` |
| **活毛套** live-hair overlap | - | (a) groups of three flat stitches, the third crossed by one more; (b) row 2 covers 1/2 | (b) tight inside, spreading outside | (b) outside to inside | ragged | animals; both can be mixed - [Suzhou stitch list 2006](https://blog.sina.com.cn/s/blog_47860854010005yl.html) `[V]` |

**1b. What these words mean in thread layers** `[M]` (own model: straight parallel threads of one width; first row left out)

| wording | advance | layers | zone in which two shades mix | bare ground |
|---|---|---|---|---|
| 平套 | 0.5 L on average | **1.0** | 0.5 L | none |
| 单套 | about 0.48 L | **1.04** | 0.54 L | none |
| 双套, a row = every 2nd / 3rd / 4th thread | 0.25 L | 2.0 / 1.33 / 1.0 | 0.75 L | none |
| 散套 as written (8/10) | 0.2 L | **2.5** | 1.1 L | none |
| 散套 with 7/10, 6/10, 5/10 covered | 0.3 / 0.4 / 0.5 L | 1.66 / **1.25** / 1.0 | 0.9 L at 6/10 | none, see below |
| 施针 with a gap of two threads | - | 1/3 per pass, three passes = 1.0 | - | wanted in pass 1 and 2 |

For "one on, one off" the rule is: **layers = 0.5 x L / advance**. No ground shows if 2 x advance is not longer than L (every column keeps its own long or short place), or, if long and short are drawn at random, if **2 x advance + stagger is not longer than L**.

**1c. Rules**

- **N1 Steps or blend.** IF the piece is decorative and its layers should read clearly THEN 抢; IF it is a picture and the colour should flow THEN 套. WHY 抢 is "层次清晰，富有装饰性" (clear in its layers, decorative), while in 散套 the threads overlap lightly and "千针万线不露针迹" (thousands of stitches show no trace) - [Suzhou course, flat stitches](https://blog.sina.com.cn/s/blog_01ff92c70102w8dx.html) `[V]`. IF the shape is smaller than about 1 fen (3 mm) THEN no rows at all, plain satin; from 2 fen (6-7 mm) up to more than 1 cun (32 mm) rows - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`.
- **N2 Where the needle goes in.** IF 抢 THEN into the middle of the end of the thread before, "切忌" (never) between two threads; IF 套 THEN always between two threads of the row before - [Suzhou course, flat stitches](https://blog.sina.com.cn/s/blog_01ff92c70102w8dx.html) `[V]`. WHY the first keeps the head of each row crisp, the second hides the stitch ends.
- **N3 First row.** IF any 套 on a flower or leaf THEN row 1 is dense, its outer edge clean, its inner ends long and short by 0.2-0.3 L, never by more than half - [Suzhou course, flat stitches](https://blog.sina.com.cn/s/blog_01ff92c70102w8dx.html) `[V]`. WHY `[?]` the outside carries the contour, the inside needs room for the next row. On animals the clean first row is left out ("除去绣花卉的出边") - [Zhu Feng, animals](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1i.html) `[V]`.
- **N4 Distance of the rows.** IF 散套 THEN stagger = distance between rows: "两皮之间的距离相当于同一皮线条长短参差" (the distance of two rows equals the difference between long and short in one row) - [Suzhou course, flat stitches](https://blog.sina.com.cn/s/blog_01ff92c70102w8dx.html) `[V]` (one typing error corrected). WHY `[?]` the needle points then spread over all depths instead of lining up.
- **N5 Last row.** IF the far edge is reached THEN clean and dense again - [Suzhou course, flat stitches](https://blog.sina.com.cn/s/blog_01ff92c70102w8dx.html) `[V]`, [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`.
- **N6 Length at a bend.** IF the line turns THEN shorter threads and small steps of the angle - [Suzhou course, flat stitches](https://blog.sina.com.cn/s/blog_01ff92c70102w8dx.html) `[V]`; the more turns, the shorter; a big straight trunk may have longer ones - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`. WHY at a bend long threads show their ends and the colour looks thin; short ones hide them and the colour "自觉腴厚" (looks rich by itself) - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`.
- **N7 Narrowing shapes.** IF the threads run towards a point THEN from the third row on hide one short stitch after every three, and more of them near the centre - [Suzhou course, flat stitches](https://blog.sina.com.cn/s/blog_01ff92c70102w8dx.html) `[V]`; every row has fewer threads than the one before ("绣一批少一批针数，批批藏短针") - [Suzhou stitch list 2006](https://blog.sina.com.cn/s/blog_47860854010005yl.html) `[V]`. Sichuan has a word for each case: 车 = begin in the centre and spread, 拧 = add or drop long and short stitches from outside inwards - [Four schools compared](https://blog.sina.com.cn/s/blog_62b50a120102yod1.html) `[V]`.
- **N8 Single or double.** IF feathers THEN 双套 even on common goods; IF flowers on common goods THEN 单套 is enough. WHY single is longer, coarser and hard to blend; double is shorter, finer, turns easily and looks fuller - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`. (For wings the same book allows single overlap on ordinary goods, see N13.)
- **N9 The ridge of 反抢.** IF steps should stand up as fine ridges THEN work from the middle outwards; before each new row lay one thread across the end of the last row, pull it with the first (middle) stitch into a 丫 shape, and stitch from the bare ground down against it, from the middle to both sides - [Suzhou course, flat stitches](https://blog.sina.com.cn/s/blog_01ff92c70102w8dx.html) `[V]`. WHY the held thread gives a tight, clean arc. Older work was mostly 反抢; by 1919 正抢 had been usual for about thirty years - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`.
- **N10 Laid-on threads (施针).** IF birds, fur, water or clouds need life THEN sparse, uneven threads over the finished ground: "疏而不密，歧而不并，活而不滞" (sparse, not dense; forked, not parallel; alive, not stiff). Fine work: **one** layer over 套针. Finest: 施针 as ground and up to four to six layers, each giving way to the one below. The ground is the palest, each layer darker; the lit side gets few shades, the shaded side deep ones (its ground may be one step deeper too); where both meet, long and short threads and no visible border - all [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`.
- **N11 Feathers shaped like scales** (back of crane, pigeon, peacock, pheasant). Two ways: laid ground with scale outlines (铺针 + 刻鳞), or every feather in 散套 "从浅到深，层层叠起" (from pale to deep, layer upon layer). Work from the shaft outwards or from the edge to the shaft; towards the head the scales blur - [Zhu Feng, animals](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1i.html) `[V]`. Keep the outer edge of each feather neat; on its inner side, where colours meet, the stitch ends must not form a step ("不能成节形") - [Zhu Feng, animals](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1i.html) `[V]`.
- **N12 Long plumes.** IF tail plumes (peacock) THEN first fix the branches of the plume, then lay the barbs along them in straight, joined or stem stitches, two neighbouring hues side by side (emerald with blue, autumn green with yellow-green) - [Zhu Feng, animals](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1i.html) `[V]`. IF a light, airy tail (paradise flycatcher) THEN an open base first, 施针 over it, thread "靠翅干略粗，出来渐细" (thicker at the shaft, finer outwards) - [Zhu Feng, animals](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1i.html) `[V]`.
- **N13 Wings.** Upper side dark, underside pale; ordinary work single, fine work double overlap; the pit of the wing: 套针 pale, 施针 over it somewhat darker, long and short mixed - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`. Peacock wing: white first, then a pale-grey line at the rim, then the rings - [Zhu Feng, animals](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1i.html) `[V]`.
- **N14 Backs and bellies.** Back of crane, phoenix, peacock, duck, fish: long straight stitches along the edge of the back, thick thread, as a base. Belly: 双套; in fine work 施针 over it, "双套色浅，施针色深" (overlap pale, laid-on dark) - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`.
- **N15 Transparent things** (insect wings; by analogy fins `[?]`). The veins come **first**, darker, one strand (丝), joined straight stitches; then an open filling along the veins, paler, a third of a strand - [Zhu Feng, animals](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1i.html) `[V]`. Goldfish tail: fine thread, open spacing, for "轻薄、透明感"; body thicker and dense - [Suzhou stitch list 2006](https://blog.sina.com.cn/s/blog_47860854010005yl.html) `[V]`.
- **N16 Fish.** 散套 throughout; colours a little deeper than in life because of the water; mouth, cheeks, tail and fins must look alive - [Zhu Feng, animals](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1i.html) `[V]`. Sichuan names a stitch of its own for carp scales, 虚实覆盖针 (open-and-dense covering stitch), without describing it - [Sichuan, overview](https://blog.sina.com.cn/s/blog_7d8e9fae0100r2hh.html) `[V]`.
- **N17 Whirls** (curls, bent trunks, eddies). 旋针 = joined or stem stitches wound along the turn, short, even and dense, no visible stitch ends - [Suzhou stitch list 2006](https://blog.sina.com.cn/s/blog_47860854010005yl.html) `[V]`, [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`. Grapes: 散套 plus 旋针, starting at the centre and turning outwards along the grain - [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]`.
- **N18 Clouds, smoke, mist.** 散整针: dense part overlap with fine thread; paler part joined stitches plus long and short laid-on threads; palest part single, finest threads - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`. 虚实针 for shaded drawing: towards the light "绣愈稀，线愈细，色愈淡" (ever sparser, finer, paler) until nothing is left - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`.
- **N19 Flat water** in several hues: 散套 for sheets, joined stitches for single lines (our D60). 接针 is the line stitch for land and water in the Palace Museum list too - [Palace Museum glossary](https://blog.sina.com.cn/s/blog_4d3b17090100d8t9.html) `[V]`.

**1d. Line, laid and scale stitches**

| stitch | construction | thread | used for |
|---|---|---|---|
| **滚针** (曲针) stem stitch | 2nd stitch starts at the middle of the 1st, pressed against it, its hole hidden under the thread; 3rd meets the end of the 1st, 4th the end of the 2nd; result "如一笔写" (as if written in one stroke) - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`. The list says "slightly ahead of the middle" - [Suzhou stitch list 2006](https://blog.sina.com.cn/s/blog_47860854010005yl.html) `[V]` | whole thread for coarse work, 1/2 for fine, 1/3-1/4 if the thread is thick - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]` | stems, feelers, coarse hair, fine folds, calm water |
| **接针** joined straight stitches | 2nd starts in the middle of the end of the 1st; all equally long ("不可长短参差") - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]` | - | writing, water lines, loose hair |
| **切针 / 刺针** back stitch | 2nd starts in the last hole of the 1st; "一芝麻三针" (three stitches to a sesame seed) - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`; that is about 1 mm each `[?]` | fine | fine lines |
| **铺针** laid ground | long straight stitches, close, along the edge of the back - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`; too long threads are held down - [Suzhou stitch list 2006](https://blog.sina.com.cn/s/blog_47860854010005yl.html) `[V]` | thick | under 刻鳞 and 施针 |
| **扎针** tied stitch | straight stitches along the leg, then cross bars at equal distances - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`, [Palace Museum glossary](https://blog.sina.com.cn/s/blog_4d3b17090100d8t9.html) `[V]` | - | legs of large birds, skin of litchi |
| **刻鳞针** scale stitch | outline of every scale in firmly twisted thread, then short fine stitches astride the outline so that the laid ground shows inside - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`, [Palace Museum glossary](https://blog.sina.com.cn/s/blog_4d3b17090100d8t9.html) `[V]` | outline firm, short stitches fine | scales, scale-like feathers |
| **平金 / 钉线** couching | metal or cord laid, held by silk every 1-1.5 fen (3-5 mm), in staggered rows - [Suzhou stitch list 2006](https://blog.sina.com.cn/s/blog_47860854010005yl.html) `[V]` | - | ornament, outlines |
| **扪针** (Canton) | dense laid base parallel to the centre line of the body; at bends in joined stitches; thread loosened - [Canton, common stitches](https://blog.sina.com.cn/s/blog_15c0588ec0102wci6.html) `[V]` | loosened | under 扎针 and 刻鳞: back of peacock, crane, goldfish; pomegranate, litchi |

**1e. Hair**

| stitch | construction | source |
|---|---|---|
| **鬅毛针** bristling hair (Hunan, named 1962) | threads spread like a fan: the open end thicker and sparser, the other end finer, denser, with the thread end hidden, so that the hair seems to grow into the flesh at one end and to rise at the other; several layers | [Hunan, three core techniques](https://blog.sina.com.cn/s/blog_60d0fd520101i6s6.html) `[V]`, [Hunan, Yu Zhenhui](https://blog.sina.com.cn/s/blog_60d0fd520101itdt.html) `[V]`, [Hunan, introduction](https://blog.sina.com.cn/s/blog_5f1b8c5f0102w4nw.html) `[V]` |
| the same in a patent on tigers | single fine strands laid together, several shades within one hair | [CN105839317B](https://patents.google.com/patent/CN105839317B/zh) `[V*]` |
| **箭毛针** arrow hair | soft straight base; the ridge line parts two directions; "所有针脚无平行线" (no two stitches parallel), so that the sheen differs; inner soft hair 3-5 strands, outer stiff hair 3 strands, each hair separate, twisted one full turn per stitch, left of the ridge to the left, right to the right; inner colour 2-3 steps darker than the outer | [CN105839317B](https://patents.google.com/patent/CN105839317B/zh) `[V*]` |
| **汗毛针** down on the nose | 1/3-1/4 of the thread, short; two or three stitches merged into one hair, pointed at both ends, thick in the middle | [CN105862283A](https://patents.google.com/patent/CN105862283A/zh) `[V*]` |
| **卷毛针** curls | 2-3 strands, stitches 5-8 mm, the 2nd meets the 1st at its middle | [CN105862283A](https://patents.google.com/patent/CN105862283A/zh) `[V*]` |
| cat by a Suzhou master (piece 33 x 43 cm) | outline in 1/16 thread, at least three to four rows along the edge; body 2/16; outer hair 1/32 or 1/64 in joined and laid-on stitches, denser and thicker towards the inside; about ten shades from yellow back to white belly. Stitch length "三至四厘米" (30-40 mm) as printed; perhaps a slip for mm `[?]` | [Lu Jianying on animals](https://blog.sina.com.cn/s/blog_95f312de0101brtu.html) `[V]` |
| tiger, cat in Zhu Feng | tiger: thick thread in 套 first, fine thread in 施 after; cat: open base, then 施针 over it; base thread thicker and paler, hair thread finer and deeper; edge ragged | [Zhu Feng, animals](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1i.html) `[V]` |
| **交叉针** (Sichuan) | crossing stitch for fur, named only | [Sichuan, overview](https://blog.sina.com.cn/s/blog_7d8e9fae0100r2hh.html) `[V]` |

**1f. Random stitch (乱针)**

- **N20** IF the picture is painterly (oil painting, landscape, tree, rock, fur) THEN crossing stitches in layers instead of parallel rows. WHY each crossing leaves small gaps in which further colours can be laid - [Random stitch, basics](https://blog.sina.com.cn/s/blog_5ed9c34c0101dix0.html) `[V]`. Usual order: colour ground, detail, finish - [Yangzhou random stitch](https://blog.sina.com.cn/s/blog_3d0f95010102yddw.html) `[V]`.
- **N21** Angles, lengths, threads:

| what | value | source |
|---|---|---|
| parallel cross: water, sky, trunks, clothes, hair | 25-35°, crossing at 2/5, one stitch longer, one shorter | [CN103541166A](https://patents.google.com/patent/CN103541166A/zh) `[V*]` |
| #-cross: hard, rough things (old skin, stone, leaves) | 55-65°, crossing at 1/2 | [CN103541166A](https://patents.google.com/patent/CN103541166A/zh) `[V*]` |
| triangle: faint background, distance, cloud, mist | 85-95°, crossing at 1/3 | [CN103541166A](https://patents.google.com/patent/CN103541166A/zh) `[V*]` |
| slanting cross | about 30, 55 or 60°, never 90° or 180° | [CN106167963A](https://patents.google.com/patent/CN106167963A/zh) `[V*]` (contradicts the triangle above) |
| small / large cross (小 / 大交叉) | stitches up to 5 mm / over 5 mm | [CN106167963A](https://patents.google.com/patent/CN106167963A/zh) `[V*]` |
| evenness | in one area stitches of similar length, not one of 3 mm and one of 30 mm | [Random stitch, basics](https://blog.sina.com.cn/s/blog_5ed9c34c0101dix0.html) `[V]` |
| portrait, six layers | 3 threads, 2, 1, 1/2, then 1/20 for contours, 1/20 for the last tuning | [CN106167963A](https://patents.google.com/patent/CN106167963A/zh) `[V*]` |
| animal hair, five steps | 4 threads, 3, 2 (hair lines picked out, edge hair with 1 long thread), 1, 1/2; tips 1/10 | [CN106167963A](https://patents.google.com/patent/CN106167963A/zh) `[V*]` |
| upright crosses | faces, trunks, animals; level crosses: sky, water; triangles: large areas | [Random stitch, basics](https://blog.sina.com.cn/s/blog_5ed9c34c0101dix0.html) `[V]` |
| one-hue open version (虚实乱针) | 3-4 shades; thread from half (绒) to half a strand (丝); sparse in the light, thicker and denser to the dark; no neat line of stitches on the border of two planes | [Open random stitch](https://blog.sina.com.cn/s/blog_a453b41401013h8w.html) `[V]` |

**1g. Regional names**

- **Hunan:** the main shading stitch 掺针 ("mixing stitch") changes colour inside one hue; the joints must be uneven and interlocked, "交接搭线不可过长，也不可一线太长或一线太短" (the overlap not too long, no single thread too long or too short) - [Hunan, introduction](https://blog.sina.com.cn/s/blog_5f1b8c5f0102w4nw.html) `[V]`; the thread of the famous lotus-and-crane piece was split into 16 - [Hunan, lotus and crane](https://blog.sina.com.cn/s/blog_16642081f0102xfw1.html) `[V]`. A patent says 掺针 and Suzhou's 抢针 are the same stitch - [CN103866507A](https://patents.google.com/patent/CN103866507A/zh) `[S]`; the description above (no visible joint) fits 套 better `[?]`.
- **Sichuan:** 晕针 is named as the typical shading stitch, with several variants - [ihchina.cn 20819](https://www.ihchina.cn/project_details/20819.html) `[S]`; 二二针, 二三针, 三三针 are called unique to Sichuan - [Chinese embroidery, overview](https://blog.sina.com.cn/s/blog_494f6b030102wrci.html) `[V]`; 12 classes, 122 stitches - [Four schools compared](https://blog.sina.com.cn/s/blog_62b50a120102yod1.html) `[V]`. **No text describes how they are laid.** One writer adds that Sichuan overlap is freer than Suzhou's and that its voids may be wide and tapering - [Sichuan, Zhang Yuxin](https://blog.sina.com.cn/s/blog_1422f5e250102vann.html) `[V]`.
- **Canton:** 洒插针 = short, uneven long-and-short stitches; worked from the top down it is called 插, from the bottom up 洒 - [Canton, common stitches](https://blog.sina.com.cn/s/blog_15c0588ec0102wci6.html) `[V]`; one page equates it with 擞和针 - [maigoo.com](https://m.maigoo.com/citiao/155054.html) `[S]`. "鸟羽针" as a Cantonese stitch was not found anywhere.
- **Beijing (京绣):** nothing on shading stitches beyond the Palace Museum list - [Palace Museum glossary](https://blog.sina.com.cn/s/blog_4d3b17090100d8t9.html) `[V]`.

**1h. Japan** (all `[S]`: excerpts written by the search tool)

- **J1 刺し繍 (long and short).** Petals (dianthus): rows 1 and 2 regular, long and short in turn; row 3, which "drops into the centre" (中央に落とし込む), irregular; in a small petal row 3 is only a few stitches; large petals sometimes in bent rows (屈折さしぬい) - [Kurenai-kai, さしぬい](https://www.kurenai-kai.jp/blog/2019/01/04/%E6%97%A5%E6%9C%AC%E5%88%BA%E7%B9%8D%E3%81%AE%E6%8A%80%E6%B3%95%E3%80%8C%E3%81%95%E3%81%97%E3%81%AC%E3%81%84%E3%80%8D/) `[S]`. Cherry petals: 長短さしぬい; peony leaves: 乱れさしぬい (irregular) - [Kurenai-kai, list of techniques](https://www.kurenai-kai.jp/jpembroidery/technique.html) `[S]`.
- **J2 The only millimetres found for Japanese silk shading** come from an English magazine: flat silk, three shades of one hue; row 1 in the darkest shade, two strands, from the centre line to each side, long stitch about **10 mm** (3/8 inch), short about **7 mm** (1/4 inch); row 2 about **8 mm** (5/16 inch); every later row pierces the middle of the stitches before it - [PieceWork, silk shading](https://pieceworkmagazine.com/long-and-short-silk-shading/) `[S]`. (Not said there whether row 1 is the rim.)
- **J3 割り繍 (split leaf or feather).** Start on the centre line slightly inside the tip; sew the left half outwards; then the right half, butted against the left on the centre line; if the ends are lined up (針目づき) a clean vein appears by itself - [Kyoto studio, 割繍](https://japanese-embroidery.com/japanese-embroidery/technic/technique-of-the-japanese-embroidery4-warinui) `[S]`. IF the halves change colour THEN at the same height on both sides, with the same number of threads and the same width - [Kurenai-kai, padding and 割りぬい](https://www.kurenai-kai.jp/blog/2019/03/01/%E6%97%A5%E6%9C%AC%E5%88%BA%E7%B9%8D%E3%81%AE%E6%8A%80%E6%B3%95%E3%80%80%E8%82%89%E5%85%A5%E3%82%8C%E5%BC%95%E3%81%A3%E5%BC%B5%E3%82%8A%E3%81%A8%E3%81%98%EF%BD%9E%E5%89%B2%E3%82%8A%E3%81%AC%E3%81%84/) `[S]`. The first stitch decides; at the tip no "chopping stitches" (きざみ針, extremely short ones) - [Kurenai-kai, 割りぬい](https://www.kurenai-kai.jp/blog/2018/11/22/%E6%97%A5%E6%9C%AC%E5%88%BA%E7%B9%8D%E3%81%AE%E6%8A%80%E6%B3%95%E3%80%8C%E5%89%B2%E3%82%8A%E3%81%AC%E3%81%84%E3%80%8D/) `[S]`. A "reversed" form (逆割りぬい) serves for paulownia leaves; the slant of the thread changes the look; the excerpt does not say what is reversed - [Kurenai-kai, 逆割りぬい](https://www.kurenai-kai.jp/blog/2019/10/04/%E6%97%A5%E6%9C%AC%E5%88%BA%E7%B9%8D%E3%81%AE%E6%8A%80%E6%B3%95%E3%80%80%E9%80%86%E5%89%B2%E3%82%8A%E3%81%AC%E3%81%84/) `[S]`.
- **J4 菅繍 (sedge stitch).** Threads laid along the weave and held by a finer thread every **2-3 mm**; on one obi every second weft is skipped - [Kyoto studio, obi with clematis](https://japanese-embroidery.com/japanese-embroidery/works/nagoya-style-sash-clematis) `[S]`. A lotus leaf worked so gets its veins from the holding stitches - [Kurenai-kai, curriculum piece](https://www.kurenai-kai.jp/blog/2018/12/03/%E3%82%AB%E3%83%AA%E3%82%AD%E3%83%A5%E3%83%A9%E3%83%A0%E8%A6%8B%E6%9C%AC%E3%81%AE%E5%88%B6%E4%BD%9C/) `[S]`.
- **J5 まつい繍** (stem stitch) for the lines of waves - [Kurenai-kai, list of techniques](https://www.kurenai-kai.jp/jpembroidery/technique.html) `[S]`. **駒繍** (couching) also under the surface, see section 4.
- **J6 Counts.** Kyoto: 15 basic stitches, about 30 in use, about 150 with fine variants - [Kyo-nui](https://kogeijapan.com/locale/en_US/kyonui/) `[S]`, [Kyoto prefecture](https://www.pref.kyoto.jp/senshoku/kyonui.html) `[S]`. Kurenai-kai school: 12 groups, 42 stitches - [Kurenai-kai, list of techniques](https://www.kurenai-kai.jp/jpembroidery/technique.html) `[S]`. Kaga's official list: chain, sedge, couching, knot, crossed, split (割り), patterned, padded, Takeyamachi and "mustard seed" stitches - [Kaga-nui](https://kougeihin.jp/en/craft/0301/) `[S]`.
- **J7 Sheen and roundness.** Flat silk is stroked with a laying tool (てこ針) until it shines; the padding under it has to bring out the swelling of the petal - [Kurenai-kai, padding under flat silk](https://www.kurenai-kai.jp/blog/2019/04/25/%E6%97%A5%E6%9C%AC%E5%88%BA%E7%B9%8D%E3%81%AE%E6%8A%80%E6%B3%95%E3%80%80%E8%82%89%E5%85%A5%E3%82%8C%EF%BD%9E%E3%81%9F%E3%81%A6%E3%81%AC%E3%81%84%E3%81%8D%E3%82%8A%E5%B9%B3%E7%B3%B8/) `[S]`. **Raised rims:** R3 in section 3.

**1i. Thickness of the thread**

| source | how a silk thread (花线) divides | used for |
|---|---|---|
| [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]` | hank = about 30 threads; thread = 2 绒 | fine stem stitch 1/2 to 1/4; flowers finest, leaves thicker, stems thickest |
| [Suzhou stitch list 2006](https://blog.sina.com.cn/s/blog_47860854010005yl.html) `[V]` | 1/2 = 绒, 1/12 = 丝 | goldfish tail finer, body thicker; stones, old trunks thick |
| [CN104963053A](https://patents.google.com/patent/CN104963053A/zh) `[S]`; [Suzhou trader 2007](https://blog.sina.com.cn/s/blog_4b83fcc201000bvi.html) `[V]` | 1/16 = 丝 | the trader calls 4 丝 (a quarter thread) "已是相当不错的了" (already quite good) on the market and 1/64 a fable |
| [Lu Jianying on animals](https://blog.sina.com.cn/s/blog_95f312de0101brtu.html) `[V]` | 1/16, 2/16, 1/32, 1/64 | cat, see 1e |
| [CN106167963A](https://patents.google.com/patent/CN106167963A/zh) `[V*]` | 48 丝 | base with 4-5 whole threads, last layers 1/20 |
| [CN108193401B](https://patents.google.com/patent/CN108193401B/zh) `[V*]` | 32 丝; 50 denier = 6 丝 | double-sided work in 4-8 丝 |
| [Zhu Feng, animals](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1i.html) `[V]` | 丝, down to 1/30 丝 | insects; duck: toes 2 丝, web 1 丝 |
| [Chaozhou, buyer's guide 2010](https://blog.sina.com.cn/s/blog_62f4729a0100jy00.html) `[V]` | 4, 6, 8, 12, 16 strands twisted together | the fewer, the finer and slower |
| [Kyoto studio site](https://japanese-embroidery.com/japanese-embroidery/technic/technique-of-the-japanese-embroidery2-3-nikuire-hiranui) `[S]` (result set) | flat silk = 10 fine strands; an English page says 12 or 16 - [wormspit.com](https://www.wormspit.com/in-progress-peony-embroidery) `[S]` | number raised or lowered to suit the motif |

### Inferences
- `[?]` **A machine sews everything with the whole, unsplit thread.** From [CN108193401B](https://patents.google.com/patent/CN108193401B/zh) `[V*]` one 丝 is about 8 denier, so a whole 花线 is about 270 denier and a 1/16 strand about 17. An ordinary machine thread of 120 denier x 2 (my figure, general knowledge) is about 240: the thickness that the trade calls coarse. That is why 8/10 overlap and four to six open layers are possible by hand and not on the machine: 2.5 layers of 1/16 thread are still thinner than one layer of machine thread.
- `[?]` 双套 in both wordings means an average advance of 0.22-0.25 L.
- `[?]` **How many threads must end in a narrowing petal:** share per row = advance / distance to the point where the threads would meet. "One in four" (集套) is right where that distance is four advances. With an advance of 2.4 mm: 1 in 4 at 10 mm, 1 in 8 at 20 mm, 1 in 12 at 30 mm from the meeting point.
- `[?]` **The pale rim is simply the part of row 1 that stays visible.** With 8/10 covered, a 4 mm first row leaves 0.8 mm. The cream rim of the client's red camellia measures about 0.7 mm `[M]`.
- `[?]` Needle points fall on four different depths, not on two, if the stagger is **half** the advance (checked in the model for 6/10 cover). For thick thread this hides the joints better than the book's "stagger = distance", which relies on 2.5 layers to hide them.

### Gaps
- No Chinese text gives the length of a 散套 stitch in mm; no thesis or museum study with measured stitch lengths could be opened. The paper most likely to have them compares 单套, 双套, 散套 and 自由散套 ("free" 散套, not described in the excerpt) in Yangzhou work: Yan Jiaping and others, "扬州刺绣中各类型套针比较", *Silk* (丝绸) 54 (12), 2017, p. 67-72 - [record](https://opaj.napstic.cn/periodicalArticle/0120180101086785) `[S]`. Only title, abstract and keywords were visible.
- No text gives the largest angle step between neighbouring threads in a bend.
- How 晕针, 二二针, 二三针, 三三针, 虚实覆盖针 and 鸟羽针 are laid: not found. No numbers for 鬅毛针 beyond "thicker / finer, sparser / denser".
- The most wanted chapter, the same author's "how to embroider flowers" (blog_01ff92c70102w8dy), is withheld by the blog host ("under maintenance").

## 2. Colour: how many shades, where is light and dark, how wide is the change?

### Takeaway
Three or four shades of one hue are ordinary work, five or six fine leaves, ten and more fine flowers. The ordinary default is a pale rim and a dark inside, but some species are the other way round, so the picture and the species decide. No source gives the width of the change in mm; it follows from the stitch length.

### Cited Findings

**2a. Number of shades**

| thing | ordinary work | fine work | source |
|---|---|---|---|
| any colour of a flower, leaf or stem | **3-4** | - | [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]` |
| leaves and stems | 3-4 | **5-6** | [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]` |
| flowers | 3-4 | **10 and more** | [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]` |
| one petal with a turned-over part | - | 2-3 shades inside this one petal (top, middle, left, right) | [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`, [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]` |
| scale about 1.6 mm (half a fen) | - | **2** | [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]` |
| scale about 3-10 mm (1-3 fen) | 2: ground + outline; middle grade 3: pale half, dark half, softening thread | **4-5** | [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]` |
| crest of a bird | - | 3-4, the laid-on threads palest | [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]` |
| Suzhou pictures in general | 3-4 threads of one hue or of neighbouring hues | - | [Four famous embroideries](https://blog.sina.com.cn/s/blog_7037f39a0101jqj1.html) `[V]` |
| badge with a peacock, early Qing, 31 x 32 cm | body and wings in **3** steps | - | [Peacock badges](https://blog.sina.com.cn/s/blog_4c2f22e50102e1uc.html) `[V]` |
| "three blues" (tapestry weaving, 三蓝缂) | 3 steps, chosen from five named blues, and a white line at the edge | - | [Palace Museum glossary](https://blog.sina.com.cn/s/blog_4d3b17090100d8t9.html) `[V]` |
| all-blue embroidery (全三蓝) | 3-4 in plain satin | up to 10 and more, satin and 单套 | [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]` |
| grey cat | 4 colour groups: white, yellow-grey, tile-grey, purple-grey | - | [Zhu Feng, animals](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1i.html) `[V]` |
| cat, master's piece 33 x 43 cm | - | about 10, yellow back to white belly | [Lu Jianying on animals](https://blog.sina.com.cn/s/blog_95f312de0101brtu.html) `[V]` |
| random stitch | waterfall 6-7, detail of a trunk 12 | skin at least 20 | [Random stitch, basics](https://blog.sina.com.cn/s/blog_5ed9c34c0101dix0.html) `[V]` |
| random stitch in one hue | 3-4 | - | [Open random stitch](https://blog.sina.com.cn/s/blog_a453b41401013h8w.html) `[V]` |
| petal in flat silk, Japanese manner | 3 of one hue | - | [PieceWork, silk shading](https://pieceworkmagazine.com/long-and-short-silk-shading/) `[S]` |

Shade cards: 88 colours in 745 shades - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`; red in nine steps from strong red to almost white, blue in more than ten - [Ding Pei 1821](https://blog.sina.com.cn/s/blog_4cfbe0890102e82f.html) `[V]`.

**2b. Where light and dark lie**

- **C1 Default.** IF nothing else is known and the work is ordinary THEN "花叶边浅而中深" (flower and leaf pale at the edge, deep in the middle), stems pale where straight and deep where they bend - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`. WHY not stated; `[?]` the pale rim keeps the petal readable against its neighbour.
- **C2 Petals run either way.** "或蒂浅而尖深，或尖浅而蒂深" (either pale at the foot and deep at the tip, or the reverse) - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`. Zhu Feng: deep at the foot, in some flowers deep at the tip; lit side pale, shaded side deep; outer petals pale, inner petals strong; closed flowers deep, open ones pale - [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]`. THEN take it from the picture first, from the species table second, from C1 last.
- **C3 By species**

| flower | light and dark | fibres of the petal | source |
|---|---|---|---|
| **peony** | dark inside, pale outside; top petals large, few, pale, inner ones small, many, deep; yellow stamens; leaf veins green | not shown | [Ding Pei 1821](https://blog.sina.com.cn/s/blog_4cfbe0890102e82f.html) `[V]`, [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]` |
| **camellia** | pale red, deep red, or both mixed; stamens powder yellow; leaves thick, stiff, curled outwards, light and dark green | not shown; **leaf veins thick and plain to see** | [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]` |
| **lotus** | dark outside, pale inside, a little green at the foot; leaf front dark, back pale | shown: they meet at both ends and spread in the middle | [Ding Pei 1821](https://blog.sina.com.cn/s/blog_4cfbe0890102e82f.html) `[V]`, [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]` |
| **hibiscus** (芙蓉) | rim deep red, fading to pale and green; "unlike ordinary flowers" | shown | [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]` |
| autumn mallow | mostly yellow, foot purple-red | shown: they meet at the root and spread outwards | [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]` |
| orchid | white with a touch of green | shown, **dark red** | [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]` |
| chrysanthemum | - | half hidden, sparse or dense | [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]` |
| peach | red to white; turned petal in 2-3 shades | not shown | [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]` |
| plum, apricot, begonia, rose, wisteria | - | not shown; begonia leaf with red, net-like veins | [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]` |

- **C4 Leaves.** IF the front of a leaf is seen THEN dark, IF its back THEN pale. All sources agree - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`, [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]`. Two strands together in one needle for the difficult tones: young leaf bright green with mid red, scorched leaf deep green with deep ochre - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`.
- **C5 Which petal is darker where two meet.** IF petals lie over each other THEN the lower layer dark, the upper one pale, "以衬托出花瓣的层次" (to bring out the layers of the petals) - [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]`. The joint must lie flat and still be clear: "既要接合熨贴，又要分别清楚" - [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]`.
- **C6 From one hue to another.** Either through white: "白为诸色之过文" (white is the passage between all colours), which avoids a hard cut in two - [Ding Pei 1821](https://blog.sina.com.cn/s/blog_4cfbe0890102e82f.html) `[V]`; the palest step of every colour can meet white - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`. Or through **mixed needles** (针上调色): a twig from red to green in three steps of the needle: 1.5 strands red + 0.5 green, then 1 + 1, then 0.5 + 1.5, that is 3:1, 1:1, 1:3 - [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]`. In the dotted variant (点彩绣) usually five threads (four to seven) go together, neighbouring stitches share a linking colour, and no colour may form a stripe or a block; it takes the shine away - [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]`.
- **C7 Borders between light and shade.** Long and short stitches, colours in harmony, "不可露界画之迹" (no trace of a drawn border) - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`. In later layers no two threads of the same colour side by side - [Suzhou course, flat stitches](https://blog.sina.com.cn/s/blog_01ff92c70102w8dx.html) `[V]`.
- **C8 Crane.** Cheeks, throat, neck black-grey; tail black and deep blue; crown deep and pale red; bill and legs blue-grey; body white or grey; back feathers from pale to deep, layer on layer - [Zhu Feng, animals](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1i.html) `[V]`. **Pheasant:** back feathers red (upper part) or green (lower part), each with a black edge - [Zhu Feng, animals](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1i.html) `[V]`. **Peacock:** N12, N13.
- **C9 Fish.** Colours somewhat deeper than in life - [Zhu Feng, animals](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1i.html) `[V]`. For koi (white, ochre, navy) no source gives an order or a number of shades. Scales: edge pale, inside dark in the middle and in the fine grade - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`.
- **C10 Water.** Rushing water is lit, whirling water is dark; flat water is bright far away and dark near by; reflections of things are dark close to the water and brighter farther up - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`. A later Suzhou text first repeats "远明近晦" (far bright, near dark) and then says far deeper, near paler - [Suzhou landscapes](https://blog.sina.com.cn/s/blog_4b83fcc201000bvn.html) `[V]`.
- **C11 Strong natural contrasts keep their step.** A pale edge drawn by nature (peacock wing: pale-grey line at the rim after the white base) is sewn as a line of its own - [Zhu Feng, animals](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1i.html) `[V]`.

**2c. How wide is the change from one shade to the next?** Not in any source. From the model `[M]`: with stitches of 5 mm two shades mix over about 2.5 mm in 平套 / 单套, 4.5 mm in 散套 at 6/10 cover, 5.5 mm in 散套 as written. Upper limits for the number of shades in one petal:

| depth of the petal, rim to foot | stitch | rows (6/10 cover) | mixing zone | at most |
|---|---|---|---|---|
| 15 mm | 5 mm | 6 | 4.5 mm | 3 shades |
| 25 mm | 6 mm | 9 | 5.4 mm | 4 |
| 35 mm | 6 mm | 14 | 5.4 mm | 6 |
| 50 mm | 6 mm | 20 | 5.4 mm | 9 |

### Inferences
- `[?]` The client's petals (15-50 mm deep, flat colour in the drawing) need 3-4 shades of one hue: rim, body, foot, and one darker shade where a petal goes under its neighbour. More shades cost colour changes and are hardly seen with 0.4 mm thread.
- `[?]` The drawings are flat. Any shading is therefore an **addition** to the picture and should stay within one or two steps of the drawn colour until the client has agreed.
- `[?]` Mixed needles can be copied by alternating columns: three of colour A and one of B, then one and one, then one and three. That blends two hues in one layer, without overlap.

### Gaps
- No number for the colour distance between neighbouring shades; no rule for koi patterns; nothing on camellia with cream rims.

## 3. Veins, fine lines and the rim of a petal

### Takeaway
Fine lines are the last thing sewn: finer and deeper than what lies under them, along the growth, only where the species (or the picture) shows them. A leaf vein can be made in six ways, from "nothing sewn" to "drawn on top". For the pale rim there is no special stitch: it is the visible part of the first row. In Japan the rim of a petal that lies over another one is lifted by a cord under the silk.

### Cited Findings

- **V1 Petal fibres (瓣丝).** IF the flower shows them THEN first the petal, then the fibres: "先绣花瓣，再绣瓣丝" - [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]`. Stitch: laid-on threads (施针); ribbed and inlaid (嵌) work are named as alternatives - [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]`. Number varies with the species; the path must follow the growth: from the root outwards, or meeting at both ends - [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]`. WHY their grain is that of the petal, so they run **along** the ground threads, not across.
- **V2** IF peony, camellia, peach, plum, rose THEN no fibres (table C3) - [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]`. IF the client's drawing shows them all the same THEN follow the drawing, with the construction of V1 `[?]`.
- **V3 Colour of fibres.** The only colour given is dark red for the orchid - [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]`. For hair and feathers the top thread is finer **and deeper** than the base: base "粗淡些" (coarser, paler), hairs "细深一点" (finer, deeper) - [Zhu Feng, animals](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1i.html) `[V]`. Exception: the crest, where the laid-on threads are the palest - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`. Light veins on a dark petal, as in the client's camellia, are not described anywhere.
- **V4 Six ways to make a leaf vein**

| way | when | source |
|---|---|---|
| nothing: two halves butt on the centre line, stitch ends lined up | formal, clean leaf | [Kyoto studio, 割繍](https://japanese-embroidery.com/japanese-embroidery/technic/technique-of-the-japanese-embroidery4-warinui) `[S]` |
| groove one thread wide, the vein **inlaid** into it | fine veins | [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]` |
| path of the vein left free, vein sewn after the leaf in straight stitch or 套针 | broad veins (lotus leaf) | [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]` |
| leaf first in long-and-short from the middle to the tip, then the veins **drawn on top** | mallow leaf on a Song-dynasty fan | [Song-dynasty embroidery](https://blog.sina.com.cn/s/blog_699a6b290100k915.html) `[V]` |
| the void itself is the vein: wide at the root, tapering | Sichuan | [Sichuan, Zhang Yuxin](https://blog.sina.com.cn/s/blog_1422f5e250102vann.html) `[V]` |
| veins made by the holding stitches of the laid ground | Japanese lotus leaf | [Kurenai-kai, curriculum piece](https://www.kurenai-kai.jp/blog/2018/12/03/%E3%82%AB%E3%83%AA%E3%82%AD%E3%83%A5%E3%83%A9%E3%83%A0%E8%A6%8B%E6%9C%AC%E3%81%AE%E5%88%B6%E4%BD%9C/) `[S]` |

- **V5 Weight and colour of the vein.** Thickness fits the size of the leaf; the depth of its colour fits the colour of the leaf - [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]`. Camellia: "叶脉粗显" (veins thick and plain) - [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]`.
- **V6 Order in wings.** IF the thing is transparent THEN veins first, filling after (N15) - [Zhu Feng, animals](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1i.html) `[V]`.
- **V7 Barbs of a feather.** Short slanting threads of uneven length on both sides of the shaft; the outer edge is even, the base thread pale and coarse, the barbs fine and deep - [Zhu Feng, animals](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1i.html) `[V]`. Japanese split stitch gives both halves of a feather with the same number of threads and the colour steps at the same height - [Kurenai-kai, padding and 割りぬい](https://www.kurenai-kai.jp/blog/2019/03/01/%E6%97%A5%E6%9C%AC%E5%88%BA%E7%B9%8D%E3%81%AE%E6%8A%80%E6%B3%95%E3%80%80%E8%82%89%E5%85%A5%E3%82%8C%E5%BC%95%E3%81%A3%E5%BC%B5%E3%82%8A%E3%81%A8%E3%81%98%EF%BD%9E%E5%89%B2%E3%82%8A%E3%81%AC%E3%81%84/) `[S]`.
- **V8 Single hairs.** Straight stitches joined end to end, uneven in length and density, crossing a little; for a stray hair "切忌用滚针" (never stem stitch); WHY joined stitches are freer and softer and the colour can be changed at any point - [Lu Jianying on animals](https://blog.sina.com.cn/s/blog_95f312de0101brtu.html) `[V]`. Whisker: 3-4 threads at the root, one at the tip - [Lu Jianying on animals](https://blog.sina.com.cn/s/blog_95f312de0101brtu.html) `[V]`. Growing sprays: pine needles by slanting cut-off stitches + long and short + stretched, tied threads give strong and weak, near and far - [Kurenai-kai, 斜めぬいきり](https://www.kurenai-kai.jp/blog/2019/07/12/%E6%97%A5%E6%9C%AC%E5%88%BA%E7%B9%8D%E3%81%AE%E6%8A%80%E6%B3%95%E3%80%80%E6%96%9C%E3%82%81%E3%81%AC%E3%81%84%E3%81%8D%E3%82%8A%EF%BD%9E%E3%81%95%E3%81%97%E3%81%AC%E3%81%84%EF%BD%9E%E5%BC%95%E3%81%A3/) `[S]`.
- **V9 Gold.** No text uses gold for the veins of a petal or leaf in silk pictures. Gold appears as couched outline or ground in decorative work - [Suzhou stitch list 2006](https://blog.sina.com.cn/s/blog_47860854010005yl.html) `[V]`, [Chaozhou embroidery](https://blog.sina.com.cn/s/blog_6a0a63d201014wlr.html) `[V]`.

**The rim**

- **R1** IF a petal has an edge THEN the first row makes it: dense, outer ends exactly on the line - [Suzhou course, flat stitches](https://blog.sina.com.cn/s/blog_01ff92c70102w8dx.html) `[V]`. On ordinary goods this row is the palest shade (C1). There is **no extra rim stitch** in any text I read; the word 覆輪 did not lead to a technique either.
- **R2** IF a petal turns over THEN the turned part has its own shade (2-3 within the petal), blended in 双套 - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`, and its own direction (our D14).
- **R3** IF an edge should stand out in Japanese work THEN pad the **rim** only. (a) Magnolia: a cord is couched (駒肉入れ) along the rims of the petals that lie over each other, then flat silk in long and short goes over it. WHY it gives the petals thickness - [Kurenai-kai, magnolia](https://www.kurenai-kai.jp/blog/2019/03/22/%E6%9C%A8%E8%93%AE/) `[S]`. (b) Arrow feather: a little cotton at the rim makes the edge "くっきり" (crisp) - [Kurenai-kai, padding and 割りぬい](https://www.kurenai-kai.jp/blog/2019/03/01/%E6%97%A5%E6%9C%AC%E5%88%BA%E7%B9%8D%E3%81%AE%E6%8A%80%E6%B3%95%E3%80%80%E8%82%89%E5%85%A5%E3%82%8C%E5%BC%95%E3%81%A3%E5%BC%B5%E3%82%8A%E3%81%A8%E3%81%98%EF%BD%9E%E5%89%B2%E3%82%8A%E3%81%AC%E3%81%84/) `[S]`. (c) General rule for a border that is to rise: a cord, held by close small stitches. WHY it also guides the needle of the top layer - [Kurenai-kai, 駒肉入れ](https://www.kurenai-kai.jp/blog/2019/03/15/%E6%97%A5%E6%9C%AC%E5%88%BA%E7%B9%8D%E3%81%AE%E6%8A%80%E6%B3%95%E3%80%80%E3%81%9F%E3%81%A6%E3%81%AC%E3%81%84%E3%81%8D%E3%82%8A%EF%BD%9E%E9%A7%92%E8%82%89%E5%85%A5%E3%82%8C/) `[S]`.
- **R4** IF the border of an exposed wing shoulder must be strong THEN one whole, firmly twisted thread in stem stitch, covered by 套针 - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`.
- **R5** IF gradation comes in visible steps THEN 反抢: its held thread makes a fine ridge at every step (N9) - [Suzhou course, flat stitches](https://blog.sina.com.cn/s/blog_01ff92c70102w8dx.html) `[V]`.

**What the client's camellia shows** `[M]` (picture scaled to 250 mm height; 14 arcs across four petals, 8-26 mm from the petal root; 74-135 veins found, depending on the threshold)

| feature | value |
|---|---|
| light veins, width | about 0.33 mm (two pixels, the limit of the picture) |
| distance between veins | median 1.5 mm, middle half 1.1-1.9 mm |
| number across a petal | 8-15 on the large red one (arc 12-27 mm), 5-7 and 9-11 on two others |
| share of the petal covered by veins | about 22 % |
| cream rim of the red petal | about 0.7 mm (middle half 0.5-0.8 mm) |
| course (by eye) | meet at the root, some fork, end at different distances before the rim; cream near the root, paler pink outside |

### Inferences
- `[?]` **Three to four machine threads fit between two veins.** That is the pattern of 施针 with an open first layer: one column in four carries the light thread. So there are two machine ways: (a) *on top*: finished petal, then single runs along the grain; (b) *inlaid*: leave every fourth column of the red fill open and sew the light thread into it. (a) is safe in register but the thread may sink between parallel threads; (b) lies flat but needs a register better than about 0.2 mm.
- `[?]` Against sinking: finer thread, a triple run, or turning the ground 5-10° against the vein. No source tests this.
- `[?]` A vein should start at the root, stay a single run, and end 1-4 mm before the rim at uneven distances. Forks: start the branch on the main vein, not beside it.
- `[?]` The rim: cream first row 3-4 mm deep with staggered inner ends; the red starts 0.7-0.8 mm inside the edge. It needs no extra line on top. If the red starts on a clean parallel line the rim looks drawn, if it starts staggered the rim looks painted.

### Gaps
- No number of fibres per petal, no thread size for fibres, no text on light fibres on dark petals, no Japanese text on petal veins or on a rim of another colour.

## 4. Relief: where is padding used, how many layers, which way?

### Takeaway
One layer in the shade, two to three on the lit side, four at most; always across the top threads. In Suzhou for flowers, trees and rocks only; Chaozhou pads dragons and faces; Japan pads petals and the rims of front petals and of feathers.

### Cited Findings
- **P1 Layers.** Ordinary flowers, leaves, branches: 1. Middle grade: shaded side 1, lit side 2. Fine: shaded 1, lit 2-3, "亦可至四层" (up to four) where the light is very strong - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`. WHY "阳厚而阴薄，薄至称地" (thick in the light, thin in the shade, thin down to the ground).
- **P2 Direction.** Base straight, top long-and-short, "一纵一横，不可上下同势" (one lengthwise, one crosswise, never the same way) - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`. Same rule in Japan: a few threads laid at right angles to the later top - [Kyoto studio, 肉入](https://japanese-embroidery.com/japanese-embroidery/technic/technique-of-the-japanese-embroidery2-3-nikuire-hiranui) `[S]`; and in Western teaching: the last padding layer at right angles to the top - [needlenthread.com](https://www.needlenthread.com/2017/01/padding-embroidery-stitches-two-ways-tips.html) `[S]`.
- **P3 Material.** Fine white cotton thread; for big trunks and rocks cotton wool held by a loose net of stitches, then laid ground, then long-and-short - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`. Edo: cotton or paper - [kougeihin.jp, 2019](https://kougeihin.jp/info/20190925_blog/) `[S]`.
- **P4 Where not.** "惟花卉木石宜之" (fit only for flowers, trees, stones); the deepest shade of a large trunk gets none - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`.
- **P5 Lines in relief.** Shoulder of a wing: R4. Border: couched cord under the surface - [Kurenai-kai, 駒肉入れ](https://www.kurenai-kai.jp/blog/2019/03/15/%E6%97%A5%E6%9C%AC%E5%88%BA%E7%B9%8D%E3%81%AE%E6%8A%80%E6%B3%95%E3%80%80%E3%81%9F%E3%81%A6%E3%81%AC%E3%81%84%E3%81%8D%E3%82%8A%EF%BD%9E%E9%A7%92%E8%82%89%E5%85%A5%E3%82%8C/) `[S]`. Rim of a front petal or of a feather: R3. Ridge between shades: N9.
- **P6 Kaga** shows relief by building up layers of thread - [Kaga-nui](https://kougeihin.jp/en/craft/0301/) `[S]`.
- **P7 Chaozhou** pads high with cotton for dragons, phoenixes, lions, and for human faces - [Chaozhou embroidery](https://blog.sina.com.cn/s/blog_6a0a63d201014wlr.html) `[V]`. The padding hides the drawing, so the lines are drawn again on top - [Chaozhou, buyer's guide 2010](https://blog.sina.com.cn/s/blog_62f4729a0100jy00.html) `[V]`. Judged by whether height differs in clear steps and follows the anatomy; bad padding gives a "歪嘴龙" (dragon with a crooked mouth) - [Chaozhou, buyer's guide 2010](https://blog.sina.com.cn/s/blog_62f4729a0100jy00.html) `[V]`. The Chaozhou group standard sorts its stitches into flat floss, padded floss, flat gold and padded gold and lists paper, velvet and cotton wool as filling - [T/CZBXBZ 004-2022](https://www.ttbz.org.cn/Home/PdfFileStreamGet/c3QsNTk1ODA%28eq%29) `[S]`. **Height:** one search answer quotes an article, which it does not name, with "二、三公分" (two to three **centimetres**) above the surface for raised motifs; two more searches did not find that article, so treat it as weak.

### Inferences
- `[?]` Machine: shade = the normal underlay; body of the petal = one layer of open fill (0.8-1.0 mm) across the grain; lit part = a second, smaller layer, kept 1.0-1.5 mm inside the edge; no more than two extra layers under a shaded top of 1.25 layers.
- `[?]` For turned-over folds and the front petal of a flower padding does more than a third shade: it changes the light by itself (S4 in our note).

### Gaps
- No reliable height: only the weak 2-3 cm for Chaozhou relief (P7), nothing for flat silk pictures. No measured effect of padding on the sheen.

## 5. Quality: what do the words of the trade mean, and are there numbers?

### Takeaway
The eight words are well defined and each can be turned into a measurement, but the trade itself gives no numbers for stitches. The one national standard found (Sichuan embroidery, in force since 1 November 2026) measures colour, fastness and strength, as far as the press reports show. The Chaozhou group standard has four grades and fixed conditions for looking (60-80 cm, 600 lx), but speaks of the stitches in words only.

### Cited Findings

**5a. The eight words**

| word | meaning | older test or reason (Ding Pei 1821) | what a program could measure `[?]` |
|---|---|---|---|
| **平** flat | surface flat and smooth, "熨贴如画" (fits like a painting) - [Chaozhou, buyer's guide 2010](https://blog.sina.com.cn/s/blog_62f4729a0100jy00.html) `[V]` | touched by hand it feels level again; "直始能平" (only straight threads lie flat) | number of layers: spread within one petal; no point above 3 |
| **齐** even edge | stitch ends even, contour clear - [Chaozhou, buyer's guide 2010](https://blog.sina.com.cn/s/blog_62f4729a0100jy00.html) `[V]` | as if cut with sharp scissors, "不使一毫出入" (not a hair in or out) | distance of the stitch ends from the contour: 95 % within 0.2 mm |
| **细** fine | delicate needle, fine thread - [Chaozhou, buyer's guide 2010](https://blog.sina.com.cn/s/blog_62f4729a0100jy00.html) `[V]` | thread split extremely fine; coarse thread leaves hollows between threads | thread width; share of details narrower than the thread |
| **密** dense | tight, no trace of stitches - [Chaozhou, buyer's guide 2010](https://blog.sina.com.cn/s/blog_62f4729a0100jy00.html) `[V]` | fine and dense "无异镜面" (like a mirror) | share of bare ground inside filled areas, target 0 |
| **匀** even | row heads even, same spacing - [Chaozhou, buyer's guide 2010](https://blog.sina.com.cn/s/blog_62f4729a0100jy00.html) `[V]` | "粗细适均，疏密相称" (even thickness, balanced spacing) | variation of the distance between neighbouring threads: under 15 % |
| **顺** smooth flow | grain reasonable, "圆转自如" (turns freely) - [Chaozhou, buyer's guide 2010](https://blog.sina.com.cn/s/blog_62f4729a0100jy00.html) `[V]` | at bends the lengths change step by step; one slanting thread ruins it | largest angle between neighbours; no thread more than 10° off its surroundings |
| **和** harmony | colours in tune, strong and pale in proportion - [Chaozhou, buyer's guide 2010](https://blog.sina.com.cn/s/blog_62f4729a0100jy00.html) `[V]` | pass through white; no cut in two | colour step between neighbouring shades; width of the mixing zone |
| **光** sheen | brilliant, colour fresh - [Chaozhou, buyer's guide 2010](https://blog.sina.com.cn/s/blog_62f4729a0100jy00.html) `[V]` | follows from an even edge and from thread combed clean | how alike the directions are within one patch; long parallel threads |

The sayings in the third column: [Ding Pei 1821](https://blog.sina.com.cn/s/blog_4cfbe0890102e82f.html) `[V]`. That book has seven words (齐, 光, 直, 匀, 薄, 顺, 密: even edge, sheen, straight, even, thin, smooth, dense); I have sorted "straight" and "thin" under 平 and 细 `[?]`. A second modern list agrees in substance - [Four famous embroideries](https://blog.sina.com.cn/s/blog_7037f39a0101jqj1.html) `[V]`.

- **Q1 How buyers test.** Tilt the piece to see whether the sheen is flat, move it up and down to see the colours change; look at the evenness of the gradation; count strands: 4 < 6 < 8 < 12 < 16, fewer is finer - [Chaozhou, buyer's guide 2010](https://blog.sina.com.cn/s/blog_62f4729a0100jy00.html) `[V]`. Hunan: dense stitches, fine thread, smooth shine - [Hunan, introduction](https://blog.sina.com.cn/s/blog_5f1b8c5f0102w4nw.html) `[V]`.
- **Q2 What raises the price** (a Suzhou trader, 2007) - [Suzhou trader 2007](https://blog.sina.com.cn/s/blog_4b83fcc201000bvi.html) `[V]`: short stitches over long, dense over open, split thread over whole thread; many shades, because the threads must be laid in short overlapping stitches, which doubles the time. Full background of 40 x 50 cm in triangle stitch: 8 hours, that is about 250 cm² per hour `[M]`. Fine against poor work of the same picture: at least four times the price.
- **Q3 Faults with a name or a number**

| fault | source |
|---|---|
| colours meet in a step like a joint ("成节形") | [Zhu Feng, animals](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1i.html) `[V]` |
| a drawn border between light and shade | [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]` |
| birds only in overlap, without laid-on threads: "光而钝，齐而板" (shiny but blunt, even but stiff) | [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]` |
| one thread pulled slantwise to save work | [Ding Pei 1821](https://blog.sina.com.cn/s/blog_4cfbe0890102e82f.html) `[V]` |
| single threads up to 10 cm long, gaps of more than 5 mm | [Suzhou trader 2007](https://blog.sina.com.cn/s/blog_4b83fcc201000bvi.html) `[V]` |
| "drizzle marks" on skin where the grain stands at 45-80°; near-level grain is calmer and looks finer (one artist's view) | [Xu Yongxie, essay 2015](https://blog.sina.com.cn/s/blog_ee202fb50102w2jw.html) `[V]` |
| in one area stitches of 3 mm beside stitches of 30 mm | [Random stitch, basics](https://blog.sina.com.cn/s/blog_5ed9c34c0101dix0.html) `[V]` |
| corners in waves ("圭角"), tangled threads | [Suzhou landscapes](https://blog.sina.com.cn/s/blog_4b83fcc201000bvn.html) `[V]` |
| padding without structure | [Chaozhou, buyer's guide 2010](https://blog.sina.com.cn/s/blog_62f4729a0100jy00.html) `[V]` |
| double-sided work: thread ends longer than 1/5 mm | [Hunan, three core techniques](https://blog.sina.com.cn/s/blog_60d0fd520101i6s6.html) `[V]` |

- **Q4 Standards** (all `[S]`: excerpts of the documents or of press reports; none could be opened)

| document | what is known | source |
|---|---|---|
| **GB/T 47521-2026 Shu embroidery**, the first national standard for this school; approved 30 April 2026, in force 1 November 2026 | classes, requirements, inspection, marking; the grade follows the worst single item; named in the press: colour difference (graded), breaking strength, creep, seam slippage, colour fastness. Nothing about stitches | [scol 8104601](https://cbgc.scol.com.cn/news/8104601) `[S]`, [scol 8104837](https://cbgc.scol.com.cn/news/8104837) `[S]` |
| Hunan provincial standard for the protected name "Xiang embroidery", 2020 | materials, stitches, protected area, quality assessment | [voc.com.cn](https://m.voc.com.cn/rmt/article/17733920.html) `[S]` (result set) |
| Zhenhu (Suzhou): protected name 2010 with a local standard; Xiang embroidery: protected name 28 March 2011 | only that they exist | [zdic, Su](https://www.zdic.net/hans/%E8%8B%8F%E7%BB%A3) `[S]`, [zdic, Xiang](https://www.zdic.net/hans/%E6%B9%98%E7%B9%A1) `[S]` |
| **T/CZBXBZ 004 Chaozhou embroidery**, group standard of 30 March 2022, revised 1 February 2023 | four grades (优等, 一等, 二等, 三等). Look: flat and shiny, contour even, "线条排列紧凑，不露针迹", "线条粗细均匀，排列疏密一致" (dense without visible stitches; even thickness and spacing). **Test:** by eye and hand from **60-80 cm** in at least **600 lx**, front side; faults of the back count only if they show in front; colour against the grey scale GB/T 250 from about 60 cm; size read to 1 mm at 1/4 and 3/4 of length and width. The only graded number seen is for the ground cloth: thread count within 3, 4, 5, 6 % | [2023](https://www.ttbz.org.cn/upload/file/20230206/6381127818521980197469736.pdf) `[S]`, [2022](https://www.ttbz.org.cn/Home/PdfFileStreamGet/c3QsNTk1ODA%28eq%29) `[S]` |
| **T/UNP 10-2022 embroidered fabric for decoration** (computer embroidery) | experts give one point per item met: 13, 11 or 9 points for the three grades. Items seen: no missed stitch or broken thread, contour even, no overlap, no displacement, flat without puckering, colours in tune; only for the two upper grades: stitches even and flowing, "过渡自然" (colours pass naturally). Single fault under 5 mm; 0, 1 or 2 faults per roll | [ttbz](https://www.ttbz.org.cn/Home/PdfFileStreamGet/c3QsNzM4NTg%28eq%29) `[S]` |
| Draft on new products from old crafts, Guangdong industrial design association (T/GDIDA, 2025) | the **only stitch figure in any of these papers**: a sample form for Canton embroidery has the entry "虚实针针距≤2 mm" (spacing of 虚实针 at most 2 mm). An example, not a rule | [ttbz](https://www.ttbz.org.cn/upload/file/20260115/6390407020800907313824128.pdf) `[S]` |
| Buyi embroidery T/CHBYCX 01-2019 (Guizhou); She embroidery T/ZZB 3916-2024 (Zhejiang) | threads evenly laid, ground not showing, stitch ends not showing; no thread so tight that the ground shows or so loose that it floats. No numbers | [Buyi](https://www.ttbz.org.cn/Home/PdfFileStreamGet/c3QsMjk3MzI%28eq%29) `[S]`, [She](https://www.ttbz.org.cn/Home/PdfFileStreamGet/c3QsMTU1MDI5) `[S]` |
| T/CPRA 3101.3-2025, rebuilding embroidery stitches by computer | steps: prepare, split into stitches, rebuild, judge (by people and by the image measures PSNR, SSIM, LPIPS, FID). No lengths or densities in the excerpt | [ttbz](https://www.ttbz.org.cn/Home/PdfFileStreamGet/c3QsMTMxMDQ0) `[S]` |
| Japan: official craft designation of Kyoto and Kaga embroidery | lists of permitted stitches, threads (flat or twisted by hand or tool), no numbers in the excerpts | [Kyo-nui](https://kogeijapan.com/locale/en_US/kyonui/) `[S]`, [Kaga-nui](https://kougeihin.jp/en/craft/0301/) `[S]` |

### Inferences
- `[?]` The numbers in the right column of 5a are mine. They are meant as first thresholds for our own checker, not as rules of the trade.
- `[?]` The official viewing distance supports the 0.2 mm limit for edges: one minute of arc, about the finest detail a normal eye separates, is 0.17 mm at 60 cm and 0.23 mm at 80 cm `[M]`. Our preview should therefore be judged at the size and distance of a real piece seen from 60-80 cm, not only enlarged.
- `[?]` Of the eight, 齐, 匀 and 顺 depend on the program alone; 细 and 光 mostly on the thread; 平 and 密 on the number of layers, where the machine reaches its limit first.

### Gaps
- **No binding number for stitches per cm, stitch length or tolerance of a stitch** was found in any Chinese, Japanese or English standard, grading rule or judging sheet. The full texts were not reachable, so the tables of faults per grade (T/CZBXBZ 004, GB/T 47521) may still hold some. No group standard for Suzhou, Hunan or Canton embroidery turned up; no inspection rule for the certificates of Kyoto or Kaga embroidery either.

## 6. Carrying these stitches over to machines

### Takeaway
Published attempts agree on three points: the software's automatic fill is not used, thread directions are varied by a few degrees, and later rows are looser and cover the end of the row before. Almost nobody publishes densities. What is lost is the fineness of the thread, the free length of the stitches, and the light, soft hand.

### Cited Findings

**6a. Recipes and patents**

| source | what it does | values |
|---|---|---|
| "imitation hand embroidery" on treadle and home machines (仿手绣) - [Embroidery on a sewing machine](https://blog.sina.com.cn/s/blog_715a3b6f0101l3y5.html) `[V]` | (1) outline the petal with a double run; (2) satin along the outer edge, narrower at both sides; (3) go back and lay a looser, longer zigzag that is "插入" (pushed into) the satin and covers half of it; repeat inwards | cover **1/2**; upper thread looser than the lower; needle 9 or 11 |
| same page, 人字针 | small melon-seed petals: split in two, slanting satin to the centre line, one half after the other | - |
| same page, 稀三角 | light, thin flowers: outline; one straight line along the growth from root to rim; a loose zigzag beside it; next line at the width of the zigzag | - |
| machine double-sided picture - [CN108193401B](https://patents.google.com/patent/CN108193401B/zh) `[V*]` | hand-placed stitches (satin, inserted, turned, random) because the software's own fill tore the gauze; layers built by depth of colour, inserted stitches between layers; sewn from the inside to the outside; slower in every later phase | neighbouring stitches turned **2-10°**; 50 denier untwisted silk; lotus: 9 areas, base about 20° from the vertical (turn 5°), top about 50° (turn 3°) |
| "imitation hand" on multi-head machines - [CN101775718B](https://patents.google.com/patent/CN101775718B/zh) `[V*]` | long, loose stitches; splits with uneven, overlapping ends | stitches **3-35 mm**; thread 300 denier instead of 120; needle-plate hole 2.5 mm; tension 80 g; backing 100 g |
| picture in four process colours - [CN101333740B](https://patents.google.com/patent/CN101333740B/zh) `[V*]` | cells with their own number and direction of stitches in yellow, magenta, cyan, black; colours side by side, mixed by the eye | cells 1-5 mm, example 2 x 2 mm |
| random stitch by program - [CN101859335A](https://patents.google.com/patent/CN101859335A/zh) `[V]` | first pass: crossing pairs at the picture's direction plus and minus an angle; then fine passes with a shrinking window (long to short), adding the missing colour | first pass covers 10-30 %; stitches over 15-25 pixels are split; ends of one colour nearer than 2-5 pixels are joined |
| digitising program, jagged edge - [Wilcom](https://www.wilcom.com/help/e4/es/en/MainHelp/Decorative/specialty/Jagged_edges.htm) `[S]` | stitch ends fall at random within a margin, for satin or fill | roughness 1-10; no mm given |
| digitising program, colour blending - [Wilcom](https://docs.wilcom.com/embroiderystudio/28/en/ProductHelp/Decorative/blends/blends-6.htm) `[S]` | two layers, one getting denser while the other gets looser; same base spacing; automatic underlay off; spacing or angle changed slightly against moiré | no mm given |

**6b. How machine work gives itself away.** All stitches the same length ("通篇一样长的针脚"), more than three times the weight for the same picture, stiff feel, back full of connecting threads - [Hand or machine 2014](https://blog.sina.com.cn/s/blog_ed32ee9a0101kymm.html) `[V]`; long, regular, thick threads and stiff changes of colour - [Hand or machine 2012](https://blog.sina.com.cn/s/blog_a4b1e8fe01011nm8.html) `[V]`. It works best for random-stitch oil paintings and landscapes - [Hand or machine 2014](https://blog.sina.com.cn/s/blog_ed32ee9a0101kymm.html) `[V]`.

### Inferences `[M]` / `[?]`

**Version A - shading without extra layers (first step).** Keep the present grain lines. Cut each line at a needle point into shade segments. The cut moves from column to column over four depths, in a zone of 3-6 mm. The next shade starts 0.8-1.2 mm before the cut. Cover stays 1.0 except in the zone. This is the geometry of 单套 / 平套.

**Version B - true 散套 for the main petals.** Columns a, b, c, d are 0.4 mm apart and repeat every 1.6 mm. Example for L = 6 mm (advance 2.4, stagger 1.2):

| row | column, start of the stitch measured from the rim (mm) |
|---|---|
| 1 (all columns start on the rim) | lengths a 6.0, b 3.6, c 7.2, d 4.8 |
| 2 | b 2.4, d 3.6 |
| 3 | a 4.8, c 6.0 |
| 4 | b 7.2, d 8.4 |
| 5 | a 9.6, c 10.8 ... |

Every later stitch is 6 mm long; two stitches in one column overlap by 1.2 mm; joints lie on four depths. Cover 1.25. Row 1 for L = 5 mm: 5 / 3 / 6 / 4 mm. In row 1 the shortest thread is half as long as the longest; the hand rule allows no more (N3).

| stitch length L | advance (0.4 L) | stagger (0.2 L) | stitches per cm² | the same as one plain layer |
|---|---|---|---|---|
| 4 mm | 1.6 | 0.8 | 78 | 62 |
| 5 mm | 2.0 | 1.0 | 62 | 50 |
| 6 mm | 2.4 | 1.2 | 52 | 42 |
| 7 mm | 2.8 | 1.4 | 45 | 36 |

- `[?]` A row is sewn out along one column and back along the next but one. The side steps at the inner end disappear under the next row; those at the outer end stay visible (0.8 mm across, 1.2 mm along, 34° to the grain). A plain zigzag without side steps would tilt every thread by about 7.6° instead, which lies within the 2-10° of [CN108193401B](https://patents.google.com/patent/CN108193401B/zh) `[V*]` and may even help the look.
- `[?]` 8/10 cover as in the book means 104-156 stitches per cm² and 2.5 layers of 0.4 mm thread: stiff, needle breaks. Use it only with much finer thread.
- `[?]` The colours of one petal are sewn in the order of the rows: rim shade first, foot last. With several petals sew the same shade of all petals that do not touch, to save colour changes, but never a front petal before the one behind it.

### Gaps
- No published sew-out with settings for 套针 on a Tajima or any other multi-needle machine; no comparison of 40, 60 and 100 weight thread for laid-on lines.
- Papers that would help but were not opened: random-stitch rendering in the Journal of Computer-Aided Design (10.3724/SP.J.1089.2018.16471 and .2022.18962).

## Where the sources contradict each other

| question | one side | other side | what I would do `[?]` |
|---|---|---|---|
| petal front and back | front pale, back dark - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]` | front dark, back pale - [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]` | follow the picture; else the turned part takes the shade that contrasts with what it covers |
| rim or foot pale | rim pale (ordinary goods), peony - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`, [Ding Pei 1821](https://blog.sina.com.cn/s/blog_4cfbe0890102e82f.html) `[V]` | rim dark: lotus, hibiscus - [Ding Pei 1821](https://blog.sina.com.cn/s/blog_4cfbe0890102e82f.html) `[V]`, [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]` | species table C3 |
| reach of 双套 | 1/2, 1/3 - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]` | 3/4, 2/4, 1/4 - [Suzhou stitch list 2006](https://blog.sina.com.cn/s/blog_47860854010005yl.html) `[V]` | almost the same advance (0.22 and 0.25 L) |
| what a 丝 is | 1/12 - [Suzhou stitch list 2006](https://blog.sina.com.cn/s/blog_47860854010005yl.html) `[V]`; 1/16 - [Suzhou trader 2007](https://blog.sina.com.cn/s/blog_4b83fcc201000bvi.html) `[V]` | 1/32 - [CN108193401B](https://patents.google.com/patent/CN108193401B/zh) `[V*]`; 1/48 - [CN106167963A](https://patents.google.com/patent/CN106167963A/zh) `[V*]` | never compare "丝" between sources |
| how fine the best work is | 1/32-1/64, even 1/30 丝 - [Lu Jianying on animals](https://blog.sina.com.cn/s/blog_95f312de0101brtu.html) `[V]`, [Zhu Feng, animals](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1i.html) `[V]` | 1/64 is a fable, 1/4 thread is good market work - [Suzhou trader 2007](https://blog.sina.com.cn/s/blog_4b83fcc201000bvi.html) `[V]` | museum pieces against shop goods |
| later layers of 施针 | darker and darker - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]` | crest: palest on top - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]` | dark on light bodies, light on dark crests |
| crossing at 90° | never - [CN106167963A](https://patents.google.com/patent/CN106167963A/zh) `[V*]` | triangle 85-95° - [CN103541166A](https://patents.google.com/patent/CN103541166A/zh) `[V*]` | soft distance 90°, everything else 25-65° |
| padding | only flowers, trees, stones - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]` | dragons, faces - [Chaozhou embroidery](https://blog.sina.com.cn/s/blog_6a0a63d201014wlr.html) `[V]`; rims of feathers - [Kurenai-kai, padding and 割りぬい](https://www.kurenai-kai.jp/blog/2019/03/01/%E6%97%A5%E6%9C%AC%E5%88%BA%E7%B9%8D%E3%81%AE%E6%8A%80%E6%B3%95%E3%80%80%E8%82%89%E5%85%A5%E3%82%8C%E5%BC%95%E3%81%A3%E5%BC%B5%E3%82%8A%E3%81%A8%E3%81%98%EF%BD%9E%E5%89%B2%E3%82%8A%E3%81%AC%E3%81%84/) `[S]`; rims of petals - [Kurenai-kai, magnolia](https://www.kurenai-kai.jp/blog/2019/03/22/%E6%9C%A8%E8%93%AE/) `[S]` | flowers and rims; body of koi and crane flat |
| flat water | far bright, near dark - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]` | far deep, near pale - [Suzhou landscapes](https://blog.sina.com.cn/s/blog_4b83fcc201000bvn.html) `[V]` (same text says both) | follow the picture |
| 掺针 | same as 抢针 - CN103866507A `[S]` | interlocked, no visible joint - [Hunan, introduction](https://blog.sina.com.cn/s/blog_5f1b8c5f0102w4nw.html) `[V]` | treat as 套 |
| 割り繍 | a split leaf made of satin - [Kyoto studio, 割繍](https://japanese-embroidery.com/japanese-embroidery/technic/technique-of-the-japanese-embroidery4-warinui) `[S]` | "split stitch" - [TRC Leiden](https://trc-leiden.nl/trc-needles/regional-traditions/east-asia/japan/sashi-nui) `[S]` | the Dutch page probably translates the word only |
| direction of work | rim to inside (all hand texts) | machine: inside to outside - [CN108193401B](https://patents.google.com/patent/CN108193401B/zh) `[V*]` | rim to inside, so that the rim stays under the next row |

**Corrections to our earlier note**

1. *Rows of 3-5 mm (D13 and the final section)* hold for **抢针** only. Overlap rows are longer (平套 10-20 mm) and interlock; the blend comes from needle points in gaps, not from short rows.
2. *No sewn vein where two halves meet (D22)* does not suit camellia leaves: their veins are to be thick and plain.
3. *Petal fibres on top (D12)* needs the species list: peony, camellia, peach, plum, rose have none in the book.
4. *One hidden short stitch in three (D3)* is right only close to the centre, about four advances away from it. Farther out one in 8 to 15 is enough `[M]`.
5. *Scales in three grades (D50)*: add the number of shades (2 at 1.6 mm, 4-5 at 3-10 mm) and, for the middle grade, half the scale pale and half dark.
6. *Water, hair and clouds (D42, D60, D63)*: confirmed, nothing to change.

## Rules a program can use

*How sure:* **A** = several independent texts agree on the construction; **B** = one text, or agreed construction with a number from my model; **C** = my own inference. All machine values are untested. L = stitch length; "column" = lane of one 0.4 mm thread.

### Table 1 - what is seen, what to sew

| no. | condition in the picture or the order | what to sew | values | source | sure |
|---|---|---|---|---|---|
| **X1** | any flower, animal, landscape | things behind first, things in front last; base first, fine lines last. Bird: tail, body feathers, underside, then neck and head | - | [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]`, [Zhu Feng, animals](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1i.html) `[V]` | A |
| **X2** | petal or leaf half up to about 7 mm along the grain, one shade | plain satin, no rows | 0.4 mm | N1: no rows below 3 mm, rows from 6-7 mm - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]` | B |
| **X3** | larger petal, picture-like order | overlap rows from rim to foot, threads along the growth, new threads in the gaps | L 5-6 mm; advance 0.4 L; stagger 0.2 L; cover 1.25. Cheap version: cover 1.0, colour cut at needle points over a 3-6 mm zone | N1-N5 - [Suzhou course, flat stitches](https://blog.sina.com.cn/s/blog_01ff92c70102w8dx.html) `[V]`; values `[M]` | A / B |
| **X4** | larger petal, decorative order ("clear layers") | stepped rows 正抢 from the rim, or 反抢 from the middle with a ridge | rows 3-5 mm, same columns, bite 0.3 mm, a new shade each row | N1, N9 - [Suzhou course, flat stitches](https://blog.sina.com.cn/s/blog_01ff92c70102w8dx.html) `[V]`, [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]` | A |
| **X5** | first row of any petal, leaf, feather | outer ends exactly on the outline, inner ends at four lengths | 0.6 / 0.8 / 1.0 / 1.2 L; hand rule: stagger 0.2-0.3 L, never over 0.5 L | N3 - [Suzhou course, flat stitches](https://blog.sina.com.cn/s/blog_01ff92c70102w8dx.html) `[V]` | A |
| **X6** | how many shades in a petal | rim, body, foot of one hue; darker shade where it goes under a neighbour | 15 mm deep: 3; from 25 mm: 4. By hand 3-4 ordinary, 10 and more fine | 2a - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`; limit `[M]` | A / B |
| **X7** | where is the pale shade | as drawn; if flat: pale rim, deep inside. Lotus, hibiscus: dark rim | one or two steps apart | C1-C3 | B |
| **X8** | one petal lies on another | the lower one gets a darker zone along the border, the upper one keeps its pale rim | zone 3-5 mm `[?]` | C5 - [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]` | B |
| **X9** | narrow pale rim is drawn (up to 1 mm) | first row in the rim colour, 3-4 mm deep; the next shade starts at the width of the rim | client's camellia 0.7 mm | R1; `[M]` | B |
| **X10** | petal edge turned over (petal lying over another: see also X33) | own area, own direction, 2-3 shades, one layer of padding | - | R2 - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`; D14 | A |
| **X11** | fine veins drawn in the petal | petal first, then single runs along the growth, root to rim, uneven ends; colour as drawn | run stitch 2-3 mm; ends 1-4 mm before the rim; distance as drawn, not under 1.0 mm; thread finer than the ground if there is one | V1 - [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]`; values `[M]`, `[?]` | A / C |
| **X12** | no veins drawn; peony, camellia, peach, plum, rose | none | - | C3 - [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]` | B |
| **X13** | circle, fruit, eye of a flower | rows from outside to the centre (集套) or whirls from the centre (grapes) | end 1 column in (distance to the centre / advance): 1 in 4 at 10 mm, 1 in 8 at 20 mm with advance 2.4 mm | N7, N17 - [Suzhou course, flat stitches](https://blog.sina.com.cn/s/blog_01ff92c70102w8dx.html) `[V]`, [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]`; `[M]` | A / B |
| **X14** | grain bends | shorten the stitch | L not over the square root of 1.6 x radius (mm): radius 5 mm: 2.8; 10 mm: 4.0; 20 mm: 5.7; 30 mm: 6.9 | N6 (principle) - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`, [Suzhou course, flat stitches](https://blog.sina.com.cn/s/blog_01ff92c70102w8dx.html) `[V]`; formula `[M]`: the thread then leaves the curve by at most 0.2 mm | A / C |
| **X15** | leaf | two halves, slanting off the midrib; rim pale, middle deep; front dark, back pale | 2-3 greens; by hand 3-6 | C1, C4 - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`, [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]` | A |
| **X16** | veins drawn in the leaf | wide vein: keep its path free, sew it last in satin, tapering to the tip; thin vein: run in the groove or on top | satin from 0.8 mm width, else run; camellia: thick and plain | V4, V5 - [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]`, [Song-dynasty embroidery](https://blog.sina.com.cn/s/blog_699a6b290100k915.html) `[V]` | A |
| **X17** | small scale-like feathers (coverts, 5-7 mm) | each feather by itself, from the tail towards the head, pale to deep; outer edge clean, inner ends ragged | 2 rows, L 3-4 mm, 2 shades `[?]` | N11 - [Zhu Feng, animals](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1i.html) `[V]` | A / C |
| **X18** | long flight feathers | shaft as a line; barbs slanting on both sides, colour steps at the same height; upper side dark, underside pale | 0.4 mm; L as wide as the half feather, up to 7 mm | V7, N13 - [Kurenai-kai, padding and 割りぬい](https://www.kurenai-kai.jp/blog/2019/03/01/%E6%97%A5%E6%9C%AC%E5%88%BA%E7%B9%8D%E3%81%AE%E6%8A%80%E6%B3%95%E3%80%80%E8%82%89%E5%85%A5%E3%82%8C%E5%BC%95%E3%81%A3%E5%BC%B5%E3%82%8A%E3%81%A8%E3%81%98%EF%BD%9E%E5%89%B2%E3%82%8A%E3%81%AC%E3%81%84/) `[S]`, [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]` | A |
| **X19** | loose plumes with single barbs | shaft first, then barbs one by one as joined runs, two related hues side by side; thicker near the shaft | run 2-3 mm, distance 1-1.5 mm `[?]` | N12 - [Zhu Feng, animals](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1i.html) `[V]` | B |
| **X20** | breast, belly, neck, fur, down | pale base with ragged edge, then sparse threads in a deeper shade, uneven, 0-15° apart | base 0.4-0.45 mm; per pass one thread every 1.2 mm, L 3-5 mm; 1 pass, 2 at most | N10, 1e - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`, [Zhu Feng, animals](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1i.html) `[V]`; values `[M]`, `[?]` | A / C |
| **X21** | scales 4-9 mm (koi) | outer half pale, inner half deep; between scales a void or, in the fine version, only the contrast; from tail to head | 2 shades, 3 at most (hand 4-5); L 3-4 mm; void 0.4-0.5 mm | 2a, D50 - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]` | A / C |
| **X22** | scales under 3 mm | laid ground, arcs as lines on top | arc: run or 0.6-0.8 mm satin; scales smaller near the neck | [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]` (刻鳞) | B |
| **X23** | fins, insect wings, veils | rays first, darker; then an open filling along them, paler; free ends | filling one thread every 0.8-1.2 mm | N15 - [Zhu Feng, animals](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1i.html) `[V]`, [Suzhou stitch list 2006](https://blog.sina.com.cn/s/blog_47860854010005yl.html) `[V]` | B / C |
| **X24** | sheet of water | overlap rows along the flow; lit where it rushes, dark where it whirls | 2-4 shades | N19, C10 - [Suzhou landscapes](https://blog.sina.com.cn/s/blog_4b83fcc201000bvn.html) `[V]`, [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]` | A |
| **X25** | drawn water lines, crests, eddies | line stitch on top; in eddies short stitches | 2-3 mm; eddies 1.5-2 mm | N17 - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`, [Kurenai-kai, list of techniques](https://www.kurenai-kai.jp/jpembroidery/technique.html) `[S]` | A |
| **X26** | cloud, smoke, mist | three densities, one drift, no border, paler as it thins | thread every 0.4 / 0.8 / 1.6 mm | N18 - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`; values `[?]` | A / C |
| **X27** | trunk, rock | long threads side by side, uneven ends visible; light middle, dark sides; padded on the lit side | L 5-7 mm, cover 1.0 | 擞和针 - [Suzhou course, flat stitches](https://blog.sina.com.cn/s/blog_01ff92c70102w8dx.html) `[V]`, [Palace Museum glossary](https://blog.sina.com.cn/s/blog_4d3b17090100d8t9.html) `[V]`; [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]`; P1 | A |
| **X28** | rope, cord, long narrow leaf | slanting satin with cut-off ends, "勢い" (drive) | one satin per strand `[?]` | [Kurenai-kai, 斜めぬいきり](https://www.kurenai-kai.jp/blog/2019/07/12/%E6%97%A5%E6%9C%AC%E5%88%BA%E7%B9%8D%E3%81%AE%E6%8A%80%E6%B3%95%E3%80%80%E6%96%9C%E3%82%81%E3%81%AC%E3%81%84%E3%81%8D%E3%82%8A%EF%BD%9E%E3%81%95%E3%81%97%E3%81%AC%E3%81%84%EF%BD%9E%E5%BC%95%E3%81%A3/) `[S]` | B |
| **X29** | part should stand out, light falls on it | padding across the top grain, only there | shade 1 layer, lit side 2-3 | P1, P2 - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]` | A |
| **X30** | two hues meet inside one thing | through the palest shade, or alternate columns 3:1, 1:1, 1:3 | - | C6 - [Ding Pei 1821](https://blog.sina.com.cn/s/blog_4cfbe0890102e82f.html) `[V]`, [Zhu Feng, flowers](https://blog.sina.com.cn/s/blog_b64f91cc0102yz1h.html) `[V]` | A |
| **X31** | shaded area meets lit area | uneven ends on both sides, never a line | zone 0.5-0.9 L | C7 - [Shen Shou 1919](https://blog.sina.com.cn/s/blog_4cfbe0890102e82d.html) `[V]`; `[M]` | A |
| **X32** | painterly picture (oil, distant landscape) | crossing stitches in layers instead of rows | crossing 25-35° for water, sky, trunks, hair; 55-65° for stone, leaves; about 90° for mist; first pass 10-30 % cover | N20, N21 - [CN103541166A](https://patents.google.com/patent/CN103541166A/zh) `[V*]`, [CN101859335A](https://patents.google.com/patent/CN101859335A/zh) `[V]` | B |
| **X33** | a petal lies over another one and should stand out (rich, Japanese manner) | a cord under the rim of the **upper** petal only, then its first row over it, threads crossing the cord | machine: triple run or narrow satin (0.8-1.0 mm) 0.5-0.8 mm inside the edge, colour of the rim `[?]` | R3 - [Kurenai-kai, magnolia](https://www.kurenai-kai.jp/blog/2019/03/22/%E6%9C%A8%E8%93%AE/) `[S]`, [Kurenai-kai, 駒肉入れ](https://www.kurenai-kai.jp/blog/2019/03/15/%E6%97%A5%E6%9C%AC%E5%88%BA%E7%B9%8D%E3%81%AE%E6%8A%80%E6%B3%95%E3%80%80%E3%81%9F%E3%81%A6%E3%81%AC%E3%81%84%E3%81%8D%E3%82%8A%EF%BD%9E%E9%A7%92%E8%82%89%E5%85%A5%E3%82%8C/) `[S]` | B / C |

### Table 2 - every hand stitch, laid by a machine with 0.4 mm rows `[?]`

| hand stitch | how a machine could lay it | what is lost |
|---|---|---|
| 齐针, 缠针, 平繍 | satin, 0.4 mm, 1-7 mm wide; wider: split with ends scattered over four depths | long free threads |
| 正抢 | satin bands 3-5 mm deep, threads along the growth, all bands in the same columns, each band starting 0.3 mm inside the last; one shade per band | nothing essential; the easiest stitch to copy |
| 反抢 | same bands from the foot outwards; a run across the end of each band, covered by the next band | the drawn-in arc is only a small ridge |
| 叠抢 | bands 1, 3, 5, then 2, 4, 6 with 0.3-0.5 mm overlap at both ends | - |
| 单套, 平套 | our present grain fill with half offset, colour changed at the needle points (version A) | long threads |
| 散套 | version B: L 5-6 mm, advance 0.4 L, stagger 0.2 L | part of the overlap: 6/10 instead of 8/10, so the shades mix over 0.9 L instead of 1.1 L |
| 双套 | not separately: 1.33-2.0 layers; use 散套 | density of colour |
| 集套 | version B with columns ending towards the centre; stop 1-1.5 mm before it and close with a small dot | the single hole |
| 擞和针, 掺针, 洒插针 | fill along the growth, uneven ends, cover 1.0, no overlap | - |
| 施针 | passes of single stitches 3-5 mm, one column in three, each pass shifted by one column, shades pale to deep; over a finished base one pass, two at most | lightness: four to six layers are impossible with 0.4 mm thread |
| 虚实针 | spacing 0.4, 0.8, 1.2, 1.6 mm step by step, ends uneven, no edge run | thread getting thinner; could be copied by a second, finer thread |
| 刺し繍 | version B, stagger more irregular from row 3 on | - |
| 割り繍 | two satins ending on the same centre line, needle points opposite each other, gap 0-0.2 mm, no line on top | - |
| 菅繍 | laid stitches of up to 7 mm, 0.8 mm apart, all in one direction, held by a run every 2-3 mm; ground colour visible | true long threads |
| 刻鳞针 | ground fill; arcs as 0.6-0.8 mm satin or triple run; short stitches 1-1.5 mm astride the arc | - |
| 铺针, 扪针 | fill with 7 mm stitches along the centre line of the body | sheen of one long thread |
| 扎针 | satin, then cross bars of 0.6-0.8 mm at equal distances | - |
| 鬅毛针 | fans of 4-6 stitches (4-8 mm) from one hidden point, open end 0.6-0.8 mm apart, rows from tail to head, each covering the points of the row before | change of thickness within a fan |
| 乱针 | long and short crossing stitches, 3-8 mm, two to three passes, total cover not over 1.5 | fine layers |
| 旋针 | spiral of joined runs, 1.5-2 mm, lines 0.4 mm apart | - |
| 滚针, まつい繍 | two runs shifted by half a stitch, or triple run; 2-3 mm | twist of the rope |
| 接针, 切针 | plain run 2-3 mm; run 1-1.5 mm | - |
| 平金, 駒繍 | cord device; without it triple run held every 3-5 mm | metal thread |
| 肉入れ, 肉入针 | open fill across the grain, 0.8-1.0 mm; second layer only on the lit part, 1.0-1.5 mm inside the edge | soft, rounded height |
| 针上调色 | alternate columns of two colours | true mixture within one thread |

### Table 3 - first things to try, in this order `[?]`

1. **Colour change at the needle points** of the grain fill we already have (version A), three shades, pale rim.
2. **Cream rim as a first row** with the red starting 0.7 mm inside.
3. **Petal veins as runs on top**, ends uneven, on the client's camellia, against the inlaid variant (every fourth column).
4. **Version B on one petal** next to version A, both sewn out; compare stiffness, bare ground and visible joints.
5. **One pass of 施针** on the breast of the crane and at the foot of the petals.
6. **Padding** under the turned-over folds only; next to it a triple run under the rim of the front petals (X33).

## Sources that would have been useful but could not be opened

- Standards and heritage pages: www.ttbz.org.cn (full texts of T/CZBXBZ 004-2023, T/UNP 10-2022 and T/CPRA 3101.3-2025: **the first host to allow**), cbgc.scol.com.cn (reports on GB/T 47521-2026), www.ihchina.cn, news.ifeng.com.
- Studies: opaj.napstic.cn (record of the Yangzhou paper on the kinds of 套针, see the gaps of section 1), themefile.culture.tw (survey of the embroidery techniques of the Han Chinese in Taiwan).
- Japan: kogeijapan.com, kougeihin.jp, www.kaganui.or.jp, www.ishikawa-densankan.jp, www.meti.go.jp; tsukuba.repo.nii.ac.jp (Osaki's thesis on modern Japanese embroidery, chapter 5 on techniques: probably the best source for J1-J5). Not tried beyond the search excerpt: www.kurenai-kai.jp, japanese-embroidery.com. **Best lead for exact Japanese constructions:** the collection of standard techniques (標準技術集) of the Japanese ministry of economy, in which the Kurenai-kai says its techniques are recorded - [Kurenai-kai, list of techniques](https://www.kurenai-kai.jp/jpembroidery/technique.html) `[S]` (result set). It turned up in the last search; then the session's shared budget of 1,000 searches was used up, so I could not look for it.
- English: pieceworkmagazine.com, trc-leiden.nl, www.wormspit.com, egausa.org, japanese-wiki-corpus.github.io, forum.embroideres.com, www.pandasilk.com.
- China: www.sohu.com, m.maigoo.com, www.toutiao.com, www.news.cn; the flower chapter of the Suzhou course text (blog_01ff92c70102w8dy, withheld by its host).
- patents.google.com refused a plain download for all but one patent (automated-traffic notice). The other seven were then read once each through the page-reading tool, hence `[V*]`. I made no further requests there.

**Limits.** The Chinese manuals were read as blog copies, with typing and scanning errors; I corrected obvious ones in the quotes (for example 问 for 间) and kept the sense. "Stitch length", "interlock" and "layers" in section 1b and all values marked `[M]` come from a simple model of straight, parallel threads of equal width: no pull, no thread twist, no fabric. No tension, density or colour value here has been sewn.
