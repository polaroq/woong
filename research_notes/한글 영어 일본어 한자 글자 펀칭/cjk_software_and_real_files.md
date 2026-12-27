# Hangul, kana and kanji lettering: software documentation and real files

Finished 27 Dec 2026. Scope: what embroidery SOFTWARE says and what REAL FILES show. What schools and shops say, and stroke-order data, are in the other notes of this folder.

How to read the marks:
- **[M]** measured by me from the files in section 2.
- **[R]** page, manual or repository text that I opened myself; link given.
- **[S]** search excerpt only: the page itself was not reachable from here, so treat it as a lead.
- **[I]** my inference.

## 0. Short answer

1. An open satin font for kana and kanji exists and is already on this machine: `honoka` in the Ink/Stitch font library (496 kana and kanji measured). The earlier Latin measurement counted it as 0 glyphs because its files lie in a sub-folder.
2. It is built from written strokes: one column per stroke, and one more where a crossing interrupts a stroke. I found no crossing where two full columns lie on top of each other (0 of 495, 27 of them undecided).
3. At a crossing the later-written stroke runs through in 87 % (408 of 468). "Vertical runs through" explains 79 %, "longer runs through" 57 %.
4. The big difference from Latin: a corner inside one written stroke (㇕, ㇆, hooks) is turned inside one column in 98 % (645 of 661). Latin fonts keep 10-23 % of such corners in one column.
5. For Hangul I found no free hand-drawn satin file. The free Hangul typefaces that exist (5 typefaces, 12,492 PES files, one maker) are area fills at one constant angle, not strokes. Hangul stroke rules below are therefore analogy, plus one open program whose author tested a sample by sewing.
6. No maker's manual I could open gives stroke-order rules for Hangul, kana or kanji. Wilcom's general rule fits what I measured: specify the stroke order, and leave the overlap to pull compensation.

**Weight of the evidence:** the stroke rules rest on ONE font by one adapter. They are consistent inside that font, but they are not an industry average.

## 1. Rules a program can use

### 1.1 Kana and kanji, built from strokes (counts from `honoka`, all [M])

| # | Rule | Count |
|---|---|---|
| K1 | Start with one column per written stroke. | Kanji: 2,672 strokes became 3,184 columns (1.19 per stroke); 81 % of strokes are one column, 16 % two, 2 % three. Katakana 231 to 271 (84 % one). Hiragana 228 to 329 (59 % one, 28 % two). |
| K2 | At a crossing (十) never lay two full columns on each other. One stroke runs through, the other is two halves that stop at its sides. | 0 of 495 crossings have two full columns; 468 are clearly one through and one split; 27 could not be decided by the program. |
| K3 | The later-written stroke runs through. | All: 408 of 468 (87 %). Kanji 353 of 392 (90 %), hiragana 41 of 51 (80 %), katakana 14 of 25 (56 %, too few to rely on). |
| K4 | A corner or hook inside one written stroke stays in one turning column. | 70-100°: 527 kept, 10 cut. 100-135°: 92 kept, 3 cut. Over 135°: 26 kept, 3 cut. |
| K5 | Where two different strokes meet at a corner (口 日 国), do not mitre. The vertical fills the corner and the horizontal stops at its side. | Kanji: 468 of 579 (81 %); the horizontal fills it in 81 (14 %). Said by writing order: the earlier-written stroke fills it in 506 of 579 (87 %). |
| K6 | A stroke end that meets another stroke is drawn exactly to the edge. The overlap comes from pull compensation. | Kanji: 83 % of 2,422 ends within 0.05 mm of the edge, 2 % inside, 15 % short of it. Compensation is 0.3 mm on 5,109 of 5,720 pieces, so about 0.3 mm overlap, 14 % of the column width. |
| K7 | Sew the end that gets covered first, then the stroke that covers it. | Ending piece first: kanji 848 of 1,027 (83 %), hiragana 69 of 79 (87 %), katakana 30 of 34 (88 %). At corners there is no preference (32-51 %). Where the through piece is uncut, both halves come first in 159 of 179 (89 %). |
| K8 | Join strokes by running stitches that later satin covers, and jump only between separate parts. | 5,798 connectors, median 4.2 mm; 95 % are hidden under satin, 87 % under satin sewn later. Moves over 3 mm: 0.62 per character. |
| K9 | Keep column width nearly constant, and thin only a little in dense characters. | Median width 2.38 mm at 1-4 strokes, 2.26 at 5-8, 2.12 at 9-12, 2.05 at 13+ (characters 23.3 mm high). Narrowest column: 2.33, 2.12, 1.83, 1.59 mm. |

K3 is the most useful new result, because it separates "vertical on top" from "writing order":

| Pair at the crossing | Later stroke runs through | Earlier stroke runs through |
|---|---|---|
| horizontal written first, vertical later (十 中 車 東) | 302 | 29 |
| vertical written first, horizontal later (女 母 毎 海) | 57 | 24 |
| all pairs with a diagonal | 49 | 7 |

Rule comparison on the 412 vertical/horizontal crossings: later-written 359 (87 %), vertical 326 (79 %), longer 249 (60 %).

Test characters for a program (a character can appear twice, because it can have several crossings):
- Horizontal is later and runs through: 五 女 本 母 毎 海 安 魚 教 建 黒 事 青 着 町 田 有 王 曲 君 船 全 馬.
- Horizontal is later but the vertical still runs through: 右 学 子 出 男 生 国 画 姉 字 写 主 住 重 体 妹 野 球 も れ わ.
- Vertical is later but the horizontal runs through: 雨 毎 画 朝 肉 病 風 野 曲 助 声 相 サ ザ ゼ ホ ボ ポ モ ャ ヤ.

The author is not consistent within one shape: the 田 pattern has the bar through in 田 町 黒 and the vertical through in 男 画 野. A program does not have to match every case.

### 1.2 Hangul

- **H1 [I]** Modern jamo strokes touch and turn but do not cross. The question "which stroke runs through" does not arise; only K4, K5, K6 and K7 are needed. ㄱ and ㄴ follow K4 (one turning column), ㅁ follows 口 (K5), ㅏ ㅓ ㅗ ㅜ follow K6 and K7 (the short bar ends at the long stroke's edge and is sewn first). None of this was measured on Hangul.
- **H2 [R]** Order of parts, from the open program myembro, rule "user-confirmed" on 24 Oct 2026: two parts are on the same line if twice their vertical overlap is at least the smaller height; then left goes first, otherwise top goes first. It gives ㅈ, ㅓ, ㅇ for 정 and ㅁ, ㅣ, ㄴ for 민, so initial, vowel, final. Travel fell from 67.6 to 44.3 mm for the two syllables. [Source](https://github.com/linker2k/myembro/blob/bf4517486826f6f7144cd94430eac9db8a10d351/docs/hangul-satin-krsat3.md)
- **H3 [R]** Finish one syllable before the next. The first sewn sample went back and forth between two syllables with 9 jumps; after sewing it, the author asked to "complete each character individually". [Source](https://github.com/linker2k/myembro/blob/bf4517486826f6f7144cd94430eac9db8a10d351/docs/hangul-satin-routing.md) The later sample had not been confirmed by sewing yet.
- **H4 [M]** The free Hangul files do not keep a fixed initial-vowel-final order: with a final consonant, the lowest part is sewn last in 679 of 1,483 syllables (46 %). A vowel on the right is sewn last in 100 of 108 syllables without a final.

### 1.3 Sizes

| Source | Hangul | Kana, kanji | Latin in the same source |
|---|---|---|---|
| [Brother 刺しゅうPRO 11](https://download.brother.com/welcome/doch102049/pro11im03ja.pdf), built-in fonts [R] | - | 15 mm or more | 10 mm or more |
| Brother mini fonts [R] | - | 3-6 mm, special fonts, weaker tension, slower | 3-6 mm |
| [Wilcom Japanese fonts](https://docs.wilcom.com/embroiderystudio/28/en/downloads/FontInclusions.pdf) [R] | - | from 8 mm (楷書, 行書) or 10 mm (ゴシック, 丸ゴシック, 明朝, 勘亭), up to 70 mm | - |
| [Janome NS-4](https://www.janome.co.jp/products/sewing_machine/dedicated/ns4.html) name machine [S] | - | 9.8-44.0 mm | 6.4-30.1 mm |
| `honoka`, scale limits set by its author [M] | - | 11.6-46.6 mm (column 1.06 mm at the smallest) | - |
| [ShokujoDX](https://github.com/K1ngNatsu/ShokujoDX/blob/7b5deb6f358aee7e8de9d87f13f264d531e75e89/docs/adr/0145-the-height-of-japanese-text-and-thin-strokes.md), smallest useful sizes [R] | - | 刺繍 9.5, 東京 8.5, 書 11, ありがとう 7.5; never under 5 mm | - |
| [myembro](https://github.com/linker2k/myembro/blob/bf4517486826f6f7144cd94430eac9db8a10d351/docs/lettering.md), detail floor [R] | 7 mm | - | 5 mm |
| [myembro](https://github.com/linker2k/myembro/blob/bf4517486826f6f7144cd94430eac9db8a10d351/docs/lettering.md), older estimate for filled TrueType outlines, not sewn [R] | regular gothic 16-19.5, bold 12-15.5, serif 15.5-28.5 mm | - | bold 6-8.5 mm |
| [jasu.stellalabs.co.kr](https://jasu.stellalabs.co.kr/guides) [S] | under 6.5 mm triple run instead of satin; 7 mm minimum for name tags; 10 mm chest names; 15 mm for double finals | - | - |

Working value [I]: satin from about 7 mm (Hangul) and 8-10 mm (kanji), comfortable from 10 and 15 mm, triple run below. The figures come from different makers and do not measure the same thing.

### 1.4 When strokes cannot be found

- Free typefaces that skip strokes fill each connected outline at one constant 45° angle: neighbouring lines 0.28 mm apart, an edge run underneath, stitches up to 6.2 mm (5,950 of 5,950 files sampled) [M]. Use this for brush, puffy or joined shapes. It does not look like satin lettering.
- ShokujoDX cuts the outline at bridges between concave corners. The longer piece runs through a crossing and the shorter is cut [R]. On `honoka` "longer runs through" is right in only 57 % [M], so writing order is the better rule if the character is known.
- myembro traces the centre line and turns it into satin of one measured width per character. In a test of 450 hard Hangul cases, 432 were generated and 18 rejected, all 18 in Nanum Myeongjo [R]. [Source](https://github.com/linker2k/myembro/blob/bf4517486826f6f7144cd94430eac9db8a10d351/docs/hangul-centerline-sweep.md)

### 1.5 Compared with the Latin results

Latin figures: `research_notes/자수 펀칭 판단 규칙집/measured_from_real_files.md`. Rows marked = use the same method on uncut pieces.

| Point | Latin | Kana, kanji (`honoka`) | Verdict |
|---|---|---|---|
| Columns per letter | one per straight stroke, one more per crossing | the same | same |
| Crossing | one through, two halves | the same, 0 full overlaps | same |
| T ends at the edge = | 49 % | kanji 77 %, hiragana 70 %, katakana 68 % | same idea, stricter |
| Overlap after compensation = | 0.20 mm, 8.5 % of width | 0.29-0.30 mm, 14 % | larger |
| Covered end sewn first = | 76 % (font mean), 83 % pooled | 83-88 % | same |
| Corners of 70-100° kept in one column | 10-23 % | 98 % inside one stroke; 43 % if corners between two strokes are counted too | **different** |
| Corner between two strokes | cut | cut, vertical fills it | same, with a clear owner |
| Column width to letter size | 10 % | kanji 9 %, kana 11 % | same |
| Connectors at least 90 % hidden under satin sewn later | 74 % (all fonts), 91 % (fonts without auto-route) | 87 % | same |

## 2. Files found

"Free" means open download without login, e-mail or payment. Everything is in `/tmp/claude-0/s/364799766322/scratchpad/cjk_files/` and nothing was copied into the project.

| Name | Source | Licence | Author | Contents | How it was made |
|---|---|---|---|---|---|
| `honoka` (コルの書きこも) | [Ink/Stitch fonts, commit c3de16e](https://github.com/inkstitch/embroidery-fonts/tree/c3de16e547f7202a3ce162bdfec51f79c1ffcb8a/src/honoka) | SIL OFL 1.1 | adapted by Corinne Renaud from Honoka Antique Kaku | 512 glyphs, 5,720 satin pieces, 5,810 runs (SVG with satin columns, not a stitch file) | Drawn columns; every object carries an id of the auto-route tool, so cuts and sewing order are partly made by the tool |
| "m plus stitch" | [Godan/japanese-fonts-for-stitch, commit 76a88cb](https://github.com/Godan/japanese-fonts-for-stitch) | SIL OFL 1.1 | godan | 10 glyphs (あ-お, ぁ-ぉ), 60 satin columns | Drawn, looks unfinished |
| おえかき刺繍, 17 CJK typefaces | [prototype-labs-llc/oekaki-embroidery-download, commit 2cb3877](https://github.com/prototype-labs-llc/oekaki-embroidery-download) | SIL OFL 1.1 | Prototype Labs LLC | 74,697 PES files, one per character (signs and Latin included) | Almost certainly converted by program from TrueType outlines [I] |

The 17 typefaces (base font, PES files):
- **Hangul:** hangul (Noto Sans KR, 2,501), hangulbrush (Nanum Brush, 2,495), hangulmyeongjo (Noto Serif KR, 2,501), hangulpuffy (Bagel Fat One, 2,501), hangulround (Jua, 2,494).
- **Japanese:** kanjigothic (Noto Sans JP, 3,607), marugothic (Zen Maru Gothic, 3,564), mincho (Shippori Mincho B1, 3,607), popji (Mochiy Pop One, 3,600), fudemoji (Yuji Syuku, 3,605).
- **Simplified Chinese:** hans (Noto Sans SC, 6,899), hansbrush (Ma Shan Zheng, 6,875), hanspop (ZCOOL KuaiLe, 6,876), hansserif (Noto Serif SC, 6,899).
- **Traditional Chinese:** hant (Noto Sans TC, 5,557), hantkai (LXGW WenKai TC, 5,559), hantserif (Noto Serif TC, 5,557).

**Independence:** three makers, so three samples, not 74,000. Only two of them were drawn as strokes, and only `honoka` is large enough to count.

KanjiVG (stroke order and centre lines, CC BY-SA 3.0, [source](https://github.com/KanjiVG/kanjivg)) was used to match columns to written strokes.

## 3. Measurements

### 3.1 `honoka` [M]

| | Hiragana | Katakana | Kanji |
|---|---|---|---|
| Characters matched to strokes | 80 | 79 | 337 |
| Written strokes | 228 | 231 | 2,672 |
| Sewn pieces, after the tool's cuts | 476 | 408 | 4,803 |
| Columns as drawn, cuts re-joined | 329 | 271 | 3,184 |
| Character size at scale 1 | 18.4-18.8 mm (kana) | same | 23.3 mm |
| Ends touching another column: at the edge / short / inside | 67 / 15 / 18 % | 73 / 13 / 14 % | 83 / 15 / 2 % |
| Depth of those ends, 5th / 50th / 95th percentile (minus = short) | -0.11 / 0.00 / 0.19 mm | -0.12 / 0.00 / 0.09 | -1.01 / 0.00 / 0.02 |
| Ends more than 0.3 mm short | 3.5 % | 2.9 % | 12.3 % |
| Characters sewn exactly in writing order | 4 of 41 | 2 of 45 | 5 of 328 |

- **Widths:** median 2.12 mm (5th percentile 1.59, 95th 2.49). Verticals 2.30 mm, kanji horizontals 2.12, kana horizontals 1.95.
- **White gaps** between columns that do not touch: median 1.59 mm; 5th percentile 0.26 mm in kanji and 0.7 mm in kana.
- **Touching without crossing, kanji:** horizontal stops at vertical 597, vertical at horizontal 498, pairs with a diagonal or of the same direction 293. The later-written stroke is the one that stops in 981 of 1,388 (71 %).
- **Sewing order is not writing order** (rank correlation 0.33 for kanji). It follows the auto-route tool, so it is no evidence of what a digitizer would choose.
- **Settings:** zigzag underlay on all 5,720 pieces, inset 0.2 mm; pull compensation 0.3 mm on 5,109 pieces, 0.2 mm on 277, unset on 334; stitches longer than 7 mm are split on 3,969 pieces; spacing left at the Ink/Stitch default (0.4 mm); lock stitches switched off on 3,808 pieces (`ties="3"` means "neither end"), a half-stitch start lock on 901 and forced locks on 720; connectors at 2.5 mm stitch length. All satin apart from one fill.
- **Seen in the drawings:** 十 is a bar in two halves with the vertical through. 口 is three columns: left vertical, one column that turns at the top right, and a bottom bar between the two verticals. In の and similar loops one column runs round continuously and strokes that cross it are cut.

### 3.2 おえかき刺繍 [M], 350 random characters from each of the 17 typefaces

| Group | Size | Stitches per character | Trims per character, median (90th percentile) |
|---|---|---|---|
| Hangul, 5 typefaces | 24.6-28.9 mm | 620-932 | 4-5 (6-8) |
| Kana and kanji, gothic, round, pop, brush | 27.9-28.4 mm | 1,118-1,255 | 7 (12-14) |
| Kana and kanji, mincho | 28.2 mm | 1,096 | 14 (23) |
| Chinese, gothic, brush, pop, kai | 26.2-28.2 mm | 964-1,213 | 6-9 (10-16) |
| Chinese, serif | 28.7-28.8 mm | 1,129-1,197 | 15-16 (23-25) |

- Main stitch angle 45° in all 5,950 files. 60-75 % of the thread length lies at that angle; the rest is edge run and travel.
- Lines 0.28 mm apart; median stitch 2.8-4.2 mm; longest 6.2-6.3 mm. Longer lines are split.
- No overlap at crossings or contacts, because each connected outline is one area. Rings (ㅇ ㅁ 口) are filled in 2-3 sections.
- The maker's own words: "Many characters are dense, so sewing at around 3 cm works best" [R], said of two Traditional Chinese typefaces ([source](https://github.com/prototype-labs-llc/oekaki-embroidery-download/blob/main/fonts/hant/story.en.md)).
- Stroke width was not measured.

### 3.3 "m plus stitch" [M]

- All 8 crossings (あ ぁ お ぉ, two each) are two full columns on top of each other: the opposite of `honoka`.
- In あ the ends run 41-53 % of the column width into the other column. Curves are chains of 2-5 arc pieces with flush joins.
- Ten glyphs by one person, without underlay or compensation settings. Treat it as an example of an unfinished build, not as a model.

### 3.4 Checks and weak points

- The crossing result was measured twice. The first method assigns each column to a stroke; the second looks only at the direction of the column that covers the crossing point. They agree in 437 of 437 shared cases. The table in 1.1 uses the second.
- I compared the counts with drawings of 20 characters (女 子 母 毎 右 左 生 車 中 事 海 書 男 力 九 七 土 か も せ) and found no contradiction.
- 12.3 % of kanji ends stop more than 0.3 mm short. I did not check whether these are deliberate gaps or strokes that merely pass close by.
- `honoka` follows the outlines of one gothic-like typeface. Brush or mincho lettering may be built differently.
- Nothing was sewn.
- Scripts are in `/tmp/claude-0/s/364799766322/scratchpad/cjk_scripts/` (`hon_cross2.py`, `hon_depth.py`, `hon_an2.py`, `oek.py`, `god_run.py`). The scratch folder is temporary.

## 4. Software evidence

### Wilcom EmbroideryStudio [R]
- **Fonts:** seven Japanese fonts: Japanese Kaisho, Heisei Gosic, Gyosho, Kaisho, Kantei, Maru Gosic and Mincho, all preset to "closest join", "3000 characters each". The non-Roman groups listed are Cyrillic, Hebrew and Japanese; no Korean or Chinese font. [Font list, PDF](https://docs.wilcom.com/embroiderystudio/28/en/downloads/FontInclusions.pdf)
- They are offered "for customers who wish to use them", so I did not download them. [Page](https://help.wilcom.com/portal/en/kb/articles/japanese-fonts-bonus)
- **TrueType:** "an important feature for Asian fonts which may contain several thousands of characters". Shapes are "'cut' into Column A or Column B embroidery objects. Overlaps and stroke order are detected and stitch angles defined"; the quality "may not be quite as good" as manual work. [Source](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Lettering/lettering_custom/lettering_custom-2.htm)
- **Own fonts:** "It is also important to specify the stroke order as this is maintained when sequencing is calculated", and digitize strokes "in the direction they are most likely to be stitched in". Letters are "generally 20 to 40 mm in height"; the reference height is that of capital letters. [Source](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Lettering/lettering_custom/lettering_custom-9.htm)
- **Overlap:** "No need for overlap on narrow strokes as pull compensation will provide sufficient overlap." This is what K6 shows. [Source](https://docs.wilcom.com/embroiderystudio/27/en/OnlineHelp/Management/custom_fonts/custom_fonts-23.htm)
- **Joins:** closest join is recommended "in most cases"; "as digitized" keeps the drawn order. [Source](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Lettering/lettering_advanced/lettering_advanced-16.htm)
- Nothing in these pages is specific to kanji stroke order.

### Brother
- **刺しゅうPRO 11 [R]** ([manual, PDF](https://download.brother.com/welcome/doch102049/pro11im03ja.pdf)): 4 Japanese fonts, 2 of them for mini text; 楷書 and 行書 have a 15 mm minimum (p. 393). For TrueType, choose fonts with even, thick lines such as gothic (PDF p. 2 and p. 367).
- **Korean and Chinese** only through TrueType; the manual's example is Korean "Gulim" (p. 365).
- **Joins between characters:** standard, nearest point, farthest point. The setting is not available for TrueType, own or mini fonts (p. 127-128).
- **Own fonts (Font Creator, p. 313-335):** draw straight and curved satin blocks by hand over a picture, or convert TrueType automatically. The sewing order is changed by dragging parts in a list, and a filled view shows how parts overlap. A text search of the manual found no advice on stroke order or overlap depth.
- **ネームPRO, name machine program, 2010 [R]** ([manual, PDF](https://download.brother.com/welcome/doch010119/namepro_ug01jp.pdf)): size 3.5-200 mm, stroke thickness 60-180 %, density 10-200 %, satin or tatami, trim between characters on or off. "文字を拡大、縮小しても、文字の太さや密度は変わりません": resizing a character does not change stroke thickness or density. Sizes are corrected per character: in its example at 14 mm, 田 is 15 x 17.5, 中 is 13 x 13 and 謙 is 14 x 14 mm.
- 刺しゅうPRO 6 [S]: 楷書 2,739 characters, 行書 3,277. [Page](https://www.brother.co.jp/product/hsm/embropc/shishu_pro/)

### Tajima DG by Pulse
- A Tajima dealer [R]: 楷書 and bold gothic are the usual standard fonts; 行書, 明朝, 丸ゴシック, 勘亭流 and スポーツ楷書 cost extra. In these fonts "全部の文字が糸の向き、縫い順番などが最適化されています" (thread direction and sewing order are tuned for every character). [Source](https://www.seiken-kagu8.co.jp/blog/2020072915282054.html)
- The same dealer [R]: satin letters are split into parts with the overlap order planned, and are sewn "字を書いているように" (as if writing the character); tatami letters are filled flat from the outline. [Source](https://www.seiken-kagu8.co.jp/blog/2020101917062493.html)
- [S] Hiragana and kanji may need a Japanese font pack ([forum](https://dgcommunity.pulsemicro.com/topic477-language-fonts-japanese-writing.aspx)). TrueType shapes are cut by hand with a slice tool ([page](https://dgml14.pulsemicro.com/pulse-products-importtruetype.htm)).

### Janome NS-4 name machine [S]
楷書 or 行書 included; 明朝, 新楷書 and 角ゴシック also listed. Sizes in 1.3. [Page](https://www.janome.co.jp/products/sewing_machine/dedicated/ns4.html)

### Open programs [R]
- **ShokujoDX** (GPL-3.0, commit 7b5deb6): at crossings "the longer piece goes through and the shorter is cut into two pieces", each new end stopping "a little inside the edge" ([ADR 0143](https://github.com/K1ngNatsu/ShokujoDX/blob/7b5deb6f358aee7e8de9d87f13f264d531e75e89/docs/adr/0143-crossings-junctions-and-one-stitch-for-the-text.md)). Before that change both columns went through and gave two layers, 6.3 % of the area on average. One stitch type is chosen for the whole text, because mixing satin and tatami within a character looked uneven. The route counts ends that lie on top of an earlier column as a cost ([ADR 0153](https://github.com/K1ngNatsu/ShokujoDX/blob/7b5deb6f358aee7e8de9d87f13f264d531e75e89/docs/adr/0153-the-sew-order-at-joints.md)).
- **myembro** (GPL-3.0, commit bf45174): Hangul text defaults to satin from the centre line. It does not recognise jamo; it orders ink parts by position (H2).
- **[timcsy/embroider](https://github.com/timcsy/embroider)** and **[FW1201/stitch-design](https://github.com/FW1201/stitch-design)**: Traditional Chinese from TrueType outlines; no sample stitch files.

## 5. Not found, and what would close the gap

- **No free hand-drawn Hangul stitch file.** No stitch file in 43 open embroidery repositories has a CJK name (I checked names, not contents), code search returned only the Godan font, and web searches returned paid designs, membership sites or text converters.
- **One hand-made kanji file exists but is out of reach:** the characters 刺繍, free, on [blog.emble.art](https://blog.emble.art/2022/03/07/try-embroidery-letters-of-shishu/). Search excerpt [S]: satin parts layered by writing order, vertical over horizontal in the left part of 刺, parts separated so that stops and sweeps show. That agrees with K3. The host is blocked here and I have not read its terms.
- **No information found** on built-in Hangul or kanji fonts for Juki, Barudan, Happy, ZSK or SWF/SunStar. Hatch, BERNINA and Embird were not checked separately.
- **Paid, membership or unclear [S]:** Grand Slam Designs kanji (priced; a "3 free designs per week" offer is mentioned, host blocked here), Brother ハートステッチズ (membership), a hiragana set given away by a Rakuten shop.

What would help, in this order:
1. Five to ten Hangul syllables punched by a person, for example 가 하 한 글 마 밥 꽃 의 뿔. The user may own such files, or a shop could make them. This is the only way to confirm H1.
2. Access to `blog.emble.art` for the 刺繍 file.
3. Access to `jasu.stellalabs.co.kr` and `stitch.seulbom.com`, two Korean programs that make Hangul files. The search summary says the first shows a notice about a security incident; read it before using the site.

One slip to record: an early connection check included `blog.naver.com`. The proxy refused it, so nothing reached Naver, and it was not tried again.
