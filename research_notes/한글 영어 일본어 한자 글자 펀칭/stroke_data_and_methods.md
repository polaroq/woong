# Stroke data and stroke-finding methods for Hangul, Latin, kana and kanji/Hanja lettering

Research notes, 27 Dec 2026. Part A: data. Part B: methods, patents, sewing of joints. Part C: gaps. Nothing here has been built or sewn yet.

## Recommendation

**1. Which data for which script**

| Script | Use | Version, address | Licence | If a character is missing or does not fit |
|---|---|---|---|---|
| Hangul | jamo centre lines and block layouts of `hangul-writer`, plus the 2-stroke ㅈ/ㅊ and the six block types of tegaki's `hangul.ts` | npm `hangul-writer` 1.0.1; [`hangul.ts`](https://raw.githubusercontent.com/gkurt/tegaki/main/packages/generator/src/stroke-order/hangul.ts) (read 27 Dec 2026, sha256 `6043023c…`) | MIT, both | covers all 11,172 syllables |
| Kana, Japanese kanji | KanjiVG | tag [`r20250816`](https://raw.githubusercontent.com/KanjiVG/kanjivg/r20250816/kanji/0521d.svg) (npm `@madcat/kanjivg` 5.0.0 is a 2020 copy) | CC BY-SA 3.0 | `@k1low/hanzi-writer-data-jp` 0.8.0 with `@k1low/kakitori-data` 0.10.1 |
| Hanja, Korean forms | hanjamaster-kaiti-strokes, 3,878 + 956 forms, Korean stroke order | [repository files](https://raw.githubusercontent.com/heyday07/hanjamaster-kaiti-strokes/main/README.md) | Arphic Public License | KanjiVG |
| Chinese | `hanzi-writer-data` | npm 2.0.1 | Arphic Public License | – |
| Latin | our own punched constructions, as now | – | – | `hersheytext` 2.0.0 (MIT, fonts partly OFL) for centre lines |

Do not use: `taiwan-strokes` (non-commercial), `cjkvi-ids` and the LibreCAD/KiCad stroke fonts (GPL), CASIA (described as research only), `korean-stroke` (counts segments, not strokes). Also useful: the Ink/Stitch font `honoka` (OFL), found by a parallel task (`cjk_software_and_real_files.md`), holds real satin constructions for 336 kanji and almost all kana. Use it like the Latin fonts where it fits, and as the yardstick for what this method produces.

**2. Licence duties for a commercial web service**

- *MIT:* show the copyright lines and the licence text on the service's licence page (© 2014 David Chanin, © 2026 Miro; © 2026 Gokhan Kurt if tegaki's table or code is ported).
- *KanjiVG:* name KanjiVG and its author (Ulrich Apel), link to kanjivg.tagaini.net and to the licence. Anything recognisably made from its lines that the public can load or see must itself be CC BY-SA 3.0. Putting it on a web page counts.
- *Arphic:* keep `ARPHICPL.TXT` unchanged beside the data; a changed data file must say when and how it was changed, and must be offered publicly under the same licence.
- *Therefore:* keep the reference files **unchanged, on the server, each in its own folder with its licence**; write corrections into a separate small file of our own; use the reference only for *number, order, direction and joints of the strokes*. All edges come from the customer's letter. Do not show or sew the reference drawing itself. This is a reading of the texts, not legal advice; have it checked before launch.

**3. Which method, and why**

Reference-guided ink graph (part B1, "the method I would build"): triangulate the smooth outline → stroke bodies with their left and right edge, ends, junctions → lay the reference on it (box, then per jamo or component, then linear per stroke) → give each piece its reference stroke by distance *and* direction → at each junction let geometry and the reference's relation table decide who runs through → rebuild the hidden edges → check count, distance (≤ 0.15 of the diagonal), ink coverage and joints → otherwise try the next letter form, then ordered-by-reference only, then the general splitter with a note in the log.

Why: it works on the clean outline and returns two rails per stroke; it needs no training and no graphics card; an MIT implementation exists (tegaki's generator) with published rates of 99–100 % on kanji and kana. The best trained network reaches 0.92 mIoU, needs the same reference, and returns pixel masks. **Warning:** those rates are from pen-like fonts. On a joined-up Hangul pen font only 58 % of syllables matched stroke for stroke, and nothing is published for gothic, 명조/明朝 or brush, so build a test set with these first.

**4. How crossings and joints are sewn** (part B3)

- 十: the later-written stroke runs through whole, on top; the earlier one is split and its two arms end at the edge, 0.2–0.3 mm inside. Never two full columns, never three layers (木: only one runs through). The measured kanji font does this in all 468 clear cases, with the later stroke on top in 87 %.
- Hangul has no crossings, only stops and corners. A stop ends at the edge plus 0.2–0.3 mm.
- A corner inside one written stroke (ㄱ, ㄴ, upper right of 口) is turned in one column (98 % in that font); at a corner shared by two strokes (upper left of ㅁ, 口) the upright fills the corner and the bar stops at its side.
- Hooks and serifs belong to their stroke; a dot is one short column.

**5. Decisions needed**

1. Stops: rule 21 (stopping stroke first) contradicts rule 38 (writing order) in about 71 % of kanji stops. Proposal: writing order decides who lies on top at *crossings*, rule 21 decides at *stops*; for 楷書, 行書 and brush, writing order everywhere.
2. Rule 25 (split corners over about 70°) should allow 90° turns inside one written stroke.
3. ㅈ ㅊ ㅉ: two correct constructions exist (2/3/4 or 3/4/6 strokes). Proposal: take the one that fits the drawing.
4. Whether CC BY-SA data on the server is acceptable at all. If not: draw about 180 kana ourselves and use only the Arphic sets for kanji.

---

# Part A – the stroke data

## A1. Which open stroke data exist, what they hold, what their licences ask

### Takeaway

- **Hangul:** two complete, permissive (MIT), machine-readable sources were found and no more: the npm package `hangul-writer` 1.0.1 (51 jamo, all 11,172 syllables) and the file `hangul.ts` in the source of `tegaki` (jamo templates and the six block layouts). They differ only in ㅈ/ㅊ (see A2).
- **Kana and kanji:** KanjiVG gives the best centre lines (one path per written stroke, also through the loop of あ; stroke type labels; component groups) under CC BY-SA 3.0. The Make Me a Hanzi family (hanzi-writer-data, its Japanese edition, AnimCJK, the Korean-form Hanja set "hanjamaster") gives centre lines **and** a closed outline per stroke, under the Arphic Public License.
- **Latin:** the project already has punched fonts; Hershey/EMS/Relief are a fallback for centre lines only.
- Both share-alike licences bind the *data and what is derived from it when it is handed out*, not a program that only looks things up. Two open-source projects draw that line in opposite situations: tegaki says licences "do not attach" because "reference polylines inform order/direction/pairing decisions only"; han-compose, which copies KanjiVG geometry into its glyphs, licenses the result CC BY-SA 3.0. So: **use the reference for count, order, direction and joints; take every rail from the customer's letter.** This is a reading of licence texts, not legal advice.

### Cited findings – overview table

| Source (version read) | What one character holds | Coverage | Licence | Where fetched |
|---|---|---|---|---|
| `hangul-writer` 1.0.1 (npm, 8 Oct 2026) | medians per stroke in writing order; even-width outlines are generated from them | 51 jamo, 11,172 syllables | MIT | [npm](https://registry.npmjs.org/hangul-writer), [source](https://raw.githubusercontent.com/mirodn/hangul-writer/master/README.md) |
| tegaki `hangul.ts` (main branch, Dec 2026) | centre-line templates per jamo in a unit box + six block layouts | 11,172 syllables + jamo | MIT | [file](https://raw.githubusercontent.com/gkurt/tegaki/main/packages/generator/src/stroke-order/hangul.ts) |
| KanjiVG (master; release tag used by tegaki: `r20250816`) | SVG, one cubic centre line per stroke, order, stroke type, nested component groups; no width | 6,984 characters: 6,611 unified CJK, 90 hiragana, 94 katakana, 86 compatibility, 68 ASCII … (11,941 files with variants, 3,488 "Kaisho") | CC BY-SA 3.0 | [index](https://raw.githubusercontent.com/KanjiVG/kanjivg/master/kvg-index.json), [readme](https://raw.githubusercontent.com/KanjiVG/kanjivg/master/README.md), one file per character under [the release tag](https://raw.githubusercontent.com/KanjiVG/kanjivg/r20250816/kanji/0521d.svg); npm `@madcat/kanjivg` 5.0.0 is a mirror **of 31 Oct 2020**, five years older |
| Make Me a Hanzi = `hanzi-writer-data` 2.0.1 (npm, 1 Oct 2018) | `strokes` (closed outline per stroke), `medians` (points), `radStrokes`; separate dictionary with IDS and stroke→component `matches` | >9,000 hanzi, no kana | outlines/medians Arphic PL; `dictionary.txt` LGPL v3+ | [npm](https://registry.npmjs.org/hanzi-writer-data), [COPYING](https://raw.githubusercontent.com/skishore/makemeahanzi/master/COPYING) |
| `@k1low/hanzi-writer-data-jp` 0.8.0 (npm, 24 May 2026) | same JSON as above, Japanese forms | 6,688 files: 6,140 kanji, 86 hiragana, 91 katakana, fullwidth | Arphic PL + LGPL v3+ + Unicode; digits OFL 1.1 | [npm](https://registry.npmjs.org/@k1low/hanzi-writer-data-jp) |
| `@k1low/kakitori-data` 0.10.1 (npm, 18 Nov 2026) | stroke endings (tome/hane/harai) and `strokeGroups` that join strokes the data split | 2,322 characters, endings filled for 368, groups for 43 | MIT | [npm](https://registry.npmjs.org/@k1low/kakitori-data) |
| AnimCJK | SVG with stroke outlines + medians; dictionaries with strokes per component | Ja 7,368; kana 187; **Ko 576** Hanja; zh-Hans 8,556; zh-Hant 2,185 | `graphics*.txt` and character SVG Arphic PL; the rest LGPL v3+ (kana SVG at your option) | [readme](https://raw.githubusercontent.com/parsimonhi/animCJK/master/README.md), [licence](https://raw.githubusercontent.com/parsimonhi/animCJK/master/licenses/COPYING.txt); npm `hanzi-writer-data-acjk` 1.0.0 |
| heyday07/hanjamaster-kaiti-strokes | same JSON as Make Me a Hanzi, **Korean forms and Korean stroke order** | 3,878 Hanja (한국어문회 8급–특급) + 956 alternative forms; 1,500 checked by eye | Arphic PL | [readme](https://raw.githubusercontent.com/heyday07/hanjamaster-kaiti-strokes/main/README.md) (`data/kaiti/<HEX>.json`) |
| `taiwan-strokes` 1.0.0 | stroke data of the Taiwanese ministry | 6,063 | CC BY-NC-ND 3.0 TW – **not usable commercially** | [npm](https://registry.npmjs.org/taiwan-strokes) |
| GlyphWiki / KAGE | control points + line type + start/end shape per stroke, components by reference | >210,000 | free use, copy and change, no credit required, per the site's licence page (see below) | site not reachable from this machine; engine: npm `@kurgm/kage-engine` 0.7.0 (GPL-3.0, code only) |
| `hersheytext` 2.0.0, `hershey` 2.1.7, Relief SingleLine | single-line Latin (Hershey also Greek, some kana/kanji) | Latin | MIT code + Hershey note; EMS and Relief: OFL | [npm](https://registry.npmjs.org/hersheytext), [Relief](https://raw.githubusercontent.com/isdat-type/Relief-SingleLine/main/README.md) |
| LibreCAD `kst32b.lff`, `unicode.lff`; KiCad `newstroke_font.cpp` | plotter segments, **no writing order** | kst32b 5,813 kanji + kana; no Hangul in any | GPL v2+ | [LibreCAD](https://raw.githubusercontent.com/LibreCAD/LibreCAD/master/librecad/support/fonts/kst32b.lff), [KiCad](https://gitlab.com/kicad/code/kicad/-/raw/master/common/newstroke_font.cpp) |
| LingDong-/chinese-hershey-font | strokes found automatically by scanning a raster; no order | 20,975 (Heiti, Kaiti) | MIT code | [readme](https://raw.githubusercontent.com/LingDong-/chinese-hershey-font/master/README.md) |

Counts are from my own counting of the fetched index or package files unless the readme states them.

### Cited findings – formats with real examples

- **KanjiVG** (109 × 109 box, y down). 初 = 7 paths in writing order, `kvg:type` ㇔ ㇇ ㇑ ㇒ ㇔ inside the group 衤 (`kvg:position="left"`) and ㇆ ㇒ inside 刀 (right); 十 = ㇐, ㇑; 口 = ㇑, ㇕b, ㇐b (left side; top + right side; bottom). あ = 3 paths, the third one draws the whole loop in one stroke; kana carry no `kvg:type`. — [初](https://raw.githubusercontent.com/KanjiVG/kanjivg/master/kanji/0521d.svg), [十](https://raw.githubusercontent.com/KanjiVG/kanjivg/master/kanji/05341.svg), [口](https://raw.githubusercontent.com/KanjiVG/kanjivg/master/kanji/053e3.svg), [あ](https://raw.githubusercontent.com/KanjiVG/kanjivg/master/kanji/03042.svg)
- **Make Me a Hanzi JSON** (1024 em, y up, top 900, bottom −124). 初: 7 `strokes` (closed SVG outlines) and 7 `medians`, the first `[[319,826],[409,770],[432,733]]`; 十: both outlines run **through** the crossing, so each stroke is complete and they overlap. — `hanzi-writer-data` 2.0.1, files `初.json`, `十.json`
- AnimCJK dictionary line for Korean Hanja: `{"character":"初","set":["hanja5","hanja1800a"],"decomposition":"⿰衤刀","acjk":"初⿰衤5刀.2"}` – 5 strokes in 衤, 2 in 刀. — [dictionaryKo.txt](https://raw.githubusercontent.com/parsimonhi/animCJK/master/dictionaryKo.txt)
- Kana trap: in AnimCJK and everything made from it, a kana stroke that overlaps itself is cut in pieces: "「あ」 is 3 strokes but has 4 strokes in the data" ([hanzi-writer-data-jp](https://registry.npmjs.org/@k1low/hanzi-writer-data-jp)); `kakitori-data` repairs this with groups such as あ `[[0],[1],[2,3]]`. KanjiVG does not have the problem.
- **`hangul-writer`** (the npm package holds one readable script file, `dist/index.cjs.js`, no JSON; `HangulWriter.loadCharacterData('각')` returns `{strokes, medians}` but not which jamo a stroke belongs to, so for our use the jamo tables and the layout table are better copied over once, with the MIT notice) (1024 box, x 0–1024, y −124…900, y up). ㄱ is one median `[[200,700],[780,700],[780,430],[770,320],[748,210],[705,80]]`; ㄴ `[[240,720],[240,90],[820,90]]`; ㅈ = `[[220,720],[800,720]]`, then a left-falling line from the middle of the bar (512,720), then a right-falling line that starts at (491,650), just below the start of the second. — [giyeok.ts](https://raw.githubusercontent.com/mirodn/hangul-writer/master/src/hangul/data/giyeok.ts), [jieut.ts](https://raw.githubusercontent.com/mirodn/hangul-writer/master/src/hangul/data/jieut.ts)
- KAGE lines are `type:start:end:x1:y1:x2:y2…`, e.g. `1:12:13:44:59:44:87`. A paper that uses the data says: "Each stroke of a character is stored in KAGE format … control points, line type, start shape, and end shape. There are six line types, seven start shapes, and 15 end shapes", "more than 210,000 of characters". — [Miyazaki et al. 2017](https://arxiv.org/pdf/1701.05703)

### Cited findings – licence texts and what they ask

**MIT** (`hangul-writer`, tegaki, `kakitori-data`): the copyright line and permission notice must be included "in all copies or substantial portions of the Software". For `hangul-writer` that is "© 2014 David Chanin, © 2026 Miro". Its readme also states the origin: "All Hangul character data in this repository was created for this project … none of its images or shapes are included" (about the CC BY-SA diagrams it was checked against). — [README](https://raw.githubusercontent.com/mirodn/hangul-writer/master/README.md)

**CC BY-SA 3.0** (KanjiVG; text in [COPYING](https://raw.githubusercontent.com/KanjiVG/kanjivg/master/COPYING)):
- Adaptation = "any other form in which the Work may be recast, transformed, or adapted including in any form recognizably derived from the original".
- An adaptation may be distributed or publicly performed "only under the terms of: (i) this License; (ii) a later version … (iii) a Creative Commons jurisdiction license … (iv) a Creative Commons Compatible License".
- "Publicly Perform" includes "to make available to the public Works in such a way that members of the public may access these Works from a place and at a place individually chosen by them" – so **serving** the data or drawings made from it on a web site counts, not only shipping files.
- Credit: author name, title, the URI, and "in the case of an Adaptation, a credit identifying the use of the Work in the Adaptation"; "may be implemented in any reasonable manner".
- KanjiVG's own header asks: "You must attribute the work by stating your use of KanjiVG in your own copyright header and linking to KanjiVG's website (http://kanjivg.tagaini.net)".

**Arphic Public License** (Make Me a Hanzi family; text `ARPHICPL.TXT` in [hanzi-writer-data](https://registry.npmjs.org/hanzi-writer-data)):
- copies are allowed "provided that you retain this license file (ARPHICPL.TXT) unaltered in all copies";
- a changed copy must "insert a prominent notice in each modified file stating how and when you changed that file" and you must "make such modifications Freely Available as a whole to all third parties under the terms of this License, such as by offering access to copy the modifications from a designated place";
- the "Font" includes derivatives made by "modifying glyph, reordering glyph, converting format"; independent works and mere aggregation are not covered; charging is allowed.
- A commercial Android app shows how to comply: it publishes its changed stroke files on GitHub "to satisfy Section 2(b) of the Arphic Public License". — [hanjamaster readme](https://raw.githubusercontent.com/heyday07/hanjamaster-kaiti-strokes/main/README.md)

**How two projects draw the line between "using" and "deriving"**
- tegaki (MIT, makes stroke bundles from fonts): "Providers never contribute geometry to output bundles — reference polylines inform order/direction/pairing decisions only, so dataset licenses (CC BY-SA, Arphic PL) do not attach to generated bundles." — [types.ts](https://raw.githubusercontent.com/gkurt/tegaki/main/packages/generator/src/stroke-order/types.ts)
- han-compose: "Composed glyphs that use KanjiVG cuts are CC BY-SA 3.0". — [README](https://raw.githubusercontent.com/mkpoli/han-compose/main/README.md)

**Unicode-3.0** (Unihan; only needed for tables such as stroke counts): the notice must "appear with all copies of the Data Files or Software" or "in associated Documentation". — [text at SPDX](https://raw.githubusercontent.com/spdx/license-list-data/main/text/Unicode-3.0.txt)

**GlyphWiki**: an English translation of the site's licence page (2008) is kept with the WebKit tests; as summarised by the search tool: registered glyphs and articles may be used by anyone, copying and changing are allowed, no restriction on crediting, fonts may be made from them, and the Japanese text prevails. I could not open the site itself, so the present wording is **unverified**. — [copy in WebKit](https://webkit.googlesource.com/WebKit/+/068b4c01e91ec356a78d10dc04fb3ed10e825ea3/LayoutTests/fast/text/resources/gw432047-license.txt); npm `@vp-tw/cjk-web-fonts-jigmo` lists the font made from GlyphWiki as "MIT AND CC0-1.0".

**Handwriting sets.** CASIA-OLHWDB: several pages describe it as research-only; one Chinese overview says it is free for academic research after a signed agreement and commercial use must be paid for; the official text was not seen. — [overview](https://github.com/DataLoaderX/datasetsome/blob/master/casia/CASIA%E6%89%8B%E5%86%99%E6%B1%89%E5%AD%97%E7%AE%80%E4%BB%8B.md) (read through the search tool). For ETL (AIST) and the KAIST Hangul sets no licence text was found. They hold pen tracks or scans of handwriting, not clean constructions, so they are not needed here.

**Decomposition tables** (which component sits where): amake/cjk-decomp offers a choice of licences that includes MIT and Apache 2.0, ~75,000 characters, unmaintained ([repo files](https://raw.githubusercontent.com/amake/cjk-decomp/master/README.md)); yi-bai/ids MIT ([repo](https://raw.githubusercontent.com/yi-bai/ids/main/README.md)); cjkvi-ids comes from CHISE and is GPLv2 → avoid.

**Metafont-like fonts.** Tsukurimashou is "a font meta-family for Japanese, English, and Korean, made with METAFONT and released under the GPL v3 with embedding exception"; it covers "hiragana, katakana, hangul, and Latin" fully and kanji partly. — [tsukurimashou.org](https://tsukurimashou.org/) (read through the search tool). Copyleft source, so only an idea source.

### Inferences

1. If the program reads a reference file only on the server, in order to decide *how many strokes, in which order, which direction, where one stops at another*, and the needle positions come from the customer's outline, nothing of the reference geometry leaves the server. That is the same position tegaki takes. Showing the customer the reference centre lines on screen, or sewing a letter that *is* the reference drawing, would be handing out an adaptation. Keep these two apart in the code.
2. Whichever set is chosen, keep it as **unchanged files in their own folder with their own licence file**, and put corrections in a separate small file of our own ("overlay": joins, stops, endings). That keeps the Arphic duty (publish changed files) and the CC duty (share-alike of adaptations) small and clean.
3. GlyphWiki would be the only source for kanji without copyleft, but its line order is not promised to be the writing order, and the wording of its licence has to be read on the site first.

### Gaps

- Official conditions of ETL, KAIST/PE92/SERI95 and the exact CASIA wording: not found.
- Present GlyphWiki licence text: site blocked from here.
- No open single-line font for Hangul was found (KiCad and LibreCAD stroke fonts contain none; npm search gave only `hangul-writer` and `tegaki`).
- No court or licensor statement was found on whether an embroidery file whose *order* came from KanjiVG or an Arphic set is a derivative.

---

## A2. Hangul: strokes per jamo, order, block types, and where it is stated in machine-readable form

### Takeaway

`hangul-writer` 1.0.1 states all of it as data (medians in writing order per jamo; ten layouts = five vowel shapes × with/without final; order initial → vowel → final), and tegaki's `hangul.ts` states it a second time with exactly the six classic block types. The two agree on every basic jamo **except ㅈ and ㅊ** – and that difference is a difference of letter shape, so the program should decide it from the drawing.

### Cited findings – strokes and order

From the source files under [`src/hangul/data/`](https://raw.githubusercontent.com/mirodn/hangul-writer/master/src/hangul/data/giyeok.ts) (one file per jamo); the same counts and order in tegaki's [`hangul.ts`](https://raw.githubusercontent.com/gkurt/tegaki/main/packages/generator/src/stroke-order/hangul.ts) unless noted.

| Jamo | Strokes | Order and direction |
|---|---|---|
| ㄱ | 1 | right, then down, in one stroke |
| ㄴ | 1 | down, then right, in one stroke |
| ㄷ | 2 | top bar; then ㄴ |
| ㄹ | 3 | ㄱ; middle bar; ㄴ |
| ㅁ | 3 | left side; top + right side in one stroke; bottom |
| ㅂ | 4 | left post; right post; middle bar; bottom bar |
| ㅅ | 2 | left-falling; right-falling, starting a little below the top of the first |
| ㅇ | 1 | from the top, counter-clockwise |
| ㅈ | 3 (`hangul-writer`, print form) or 2 (tegaki) | bar; left-falling; right-falling **or** bar + left-falling in one stroke; right-falling |
| ㅊ | 4 or 3 | short top stroke, then ㅈ as above |
| ㅋ | 2 | ㄱ; middle bar |
| ㅌ | 3 | top bar; middle bar; ㄴ |
| ㅍ | 4 | top bar; left post; right post; bottom bar |
| ㅎ | 3 | short top stroke; long bar; circle |
| ㅏ / ㅑ | 2 / 3 | post; bar(s), top first |
| ㅓ / ㅕ | 2 / 3 | bar(s), top first; post |
| ㅗ / ㅛ | 2 / 3 | short post(s), left first; long bar |
| ㅜ / ㅠ | 2 / 3 | long bar; post(s), left first |
| ㅡ / ㅣ | 1 / 1 | left to right / top to bottom |
| ㅐ / ㅒ | 3 / 4 | left post; bar(s); right post |
| ㅔ / ㅖ | 3 / 4 | bar(s); left post; right post |
| ㅘ ㅙ ㅚ ㅝ ㅞ ㅟ ㅢ | 4 5 3 4 5 3 2 | the part under the initial first, then the part beside it |
| ㄲ ㄸ ㅃ ㅆ ㅉ | 2 4 8 4 6 (4 with the 2-stroke ㅈ) | two narrow copies, left one first |
| ㄳ ㄵ ㄶ ㄺ ㄻ ㄼ ㄽ ㄾ ㄿ ㅀ ㅄ | 3 4 4 4 6 7 5 6 7 6 6 (ㄵ 3 with the 2-stroke ㅈ) | left letter, then right letter |

- `hangul-writer` says why ㅈ/ㅊ have 3/4 strokes: "ㅈ and ㅊ use the print form (a bar with ㅅ beneath, in 3 and 4 strokes)". — [README](https://raw.githubusercontent.com/mirodn/hangul-writer/master/README.md)
- A Korean handwriting site gives the hand form: ㅈ 2 strokes, ㅊ 3 strokes, ㅌ 3, ㅍ 4 (no authority named). — [geulssibang.com](https://geulssibang.com/hangul/order/) (read through the search tool)
- The comment in `ssangjieut.ts` says "4 strokes", but the code doubles the three medians of ㅈ, so the data hold 6. — [ssangjieut.ts](https://raw.githubusercontent.com/mirodn/hangul-writer/master/src/hangul/data/ssangjieut.ts)
- `korean-stroke` 1.1.5 (npm, MIT) counts straight pieces, not pen strokes (ㄱ 2, ㄴ 2, ㄷ 3, ㄹ 5, ㅁ 4), so do not use it. — [npm](https://registry.npmjs.org/korean-stroke)

### Cited findings – block types

The syllable code is arithmetic (`0xAC00 + (initial × 21 + vowel) × 28 + final`). The vowel's shape and the presence of a final give six types; tegaki lists them as `vertical`, `horizontal`, `compound`, `verticalFinal`, `horizontalFinal`, `compoundFinal`, with boxes in a unit square, y down ([hangul.ts](https://raw.githubusercontent.com/gkurt/tegaki/main/packages/generator/src/stroke-order/hangul.ts)):

| Type | Example | Initial (x1,y1,x2,y2) | Part under | Part beside | Final |
|---|---|---|---|---|---|
| vertical vowel ㅏㅐㅑㅒㅓㅔㅕㅖㅣ | 가 | .05 .10 .55 .90 | – | .60 0 .95 1 | – |
| horizontal vowel ㅗㅛㅜㅠㅡ | 고 | .15 .05 .85 .50 | 0 .55 1 .95 | – | – |
| compound ㅘㅙㅚㅝㅞㅟㅢ | 과 | .05 .05 .55 .45 | 0 .50 .70 .90 | .70 0 1 1 | – |
| vertical + final | 각 | .05 .05 .55 .50 | – | .60 0 .95 .60 | .15 .65 .85 .98 |
| horizontal + final | 곡 | .15 .02 .85 .32 | 0 .35 1 .62 | – | .15 .66 .85 .98 |
| compound + final | 곽 | .05 .02 .55 .32 | 0 .35 .70 .62 | .70 0 1 .65 | .15 .68 .85 .98 |

`hangul-writer` refines this: vowels with two posts (ㅐㅒㅔㅖ, ㅙㅞ) get a wider box and the initial a narrower one; double finals get a wider strip (x 110–914 instead of 170–854 of 1024); neighbouring areas are kept "~120 units apart so strokes of different jamo don't touch"; one jamo axis may be stretched at most 1.5 times more than the other (finals 2.5, but not ㅇ ㅎ). — [syllable.ts](https://raw.githubusercontent.com/mirodn/hangul-writer/master/src/hangul/syllable.ts). Centre-line areas (left, right, bottom, top; 1024 box, y up):

| Vowel shape | without final: initial / vowel | with final: initial / vowel |
|---|---|---|
| ㅏㅑㅓㅕㅣ | 90,470,120,780 / 590,900,−60,840 | 90,470,360,800 / 590,900,290,840 |
| ㅐㅒㅔㅖ | 90,420,120,780 / 540,920,−60,840 | 90,420,360,800 / 540,920,290,840 |
| ㅗㅛㅜㅠㅡ | 170,854,450,830 / 90,934,−50,330 | 190,834,580,830 / 90,934,290,460 |
| ㅘㅚㅝㅟㅢ | 110,560,480,830 / 90,620,−40,360 + 740,900,−60,840 | 110,560,620,830 / 90,620,290,500 + 740,900,290,840 |
| ㅙㅞ | 100,470,480,830 / 80,540,−40,360 + 640,930,−60,840 | 100,470,620,830 / 80,540,290,500 + 640,930,290,840 |
| final | – | 170,854,−70,170 (double finals 110,914,−70,170) |

### Inferences

1. The layout boxes are only a **starting position**. In the drawn letter each jamo is almost always a connected blob or a small group of blobs, so after the first placement each jamo box should be refitted to the ink it covers (tegaki does this in three rounds by moving each letter's centroid, translation only – see part B). In 명조 and gothic text faces the jamo of one syllable usually do not touch; where they do (tight display faces, brush), the box border tells which arm belongs to which jamo.
2. ㅈ/ㅊ/ㅉ: keep both constructions and choose by fit. If both legs of ㅅ hang from the middle of the bar, use the 3-stroke form; if the bar's right end turns into the left leg, use the 2-stroke form. The choice also changes the sewing: 3 columns with two T-joints, or 2 columns with one turn.
3. ㅎ/ㅊ top stroke: it may be a short bar, a dot or a short post, and may or may not touch the bar. It is one free column in every case; read its direction from the ink, not from the template.
4. ㅌ and ㄷ: with the middle/top bar as its own stroke and ㄴ as another, the joint is an L-corner at the upper left (ㄷ) and T-joints on the post (ㅌ) – see part C for the sewing.

### Gaps

- No page of the 국립국어원 or the ministry that fixes the order of strokes was found (two searches). One question-and-answer page and the "자모 순서" page of the institute are about the alphabetical order, not the stroke order. So the order rests on two independent open-source tables that agree with each other, plus common teaching.
- No published source with measured jamo boxes for 명조 or gothic faces was found; the two tables are the authors' own layouts.

---

# Part B – finding the strokes of a KNOWN character in the outline of any typeface

Marks: **[read]** = I read the paper, patent text or source file itself. **[excerpt]** = known only through the search tool's summary or quotations of the page.

## B1. Published methods

### Takeaway

- The idea "look up the character, lay its strokes on the outline, cut the outline into strokes" is old and published: a Fujitsu patent of 1995 does exactly this for fonts, with a fixed list of ways to close the gap where another stroke covers the outline.
- The only complete open implementation that works on **smooth outlines**, needs **no training**, uses a **reference character** and has a **permissive licence** is the generator inside `tegaki` (MIT, TypeScript). It publishes its own match rates: kanji, kana 99–100 % on two pen-like fonts; Hangul only 58 % of syllables stroke for stroke on a joined-up pen font, the rest ordered by the reference without a 1:1 match. **No gothic, 명조/明朝 or heavy brush face is in its published results.**
- Learned methods with a reference reach 0.92 mIoU against 0.65–0.69 for the older matching method; without the reference the same network falls to 0.57. They give pixel masks, not edges. A network trained on Kaiti works on other *printed* styles by the authors' pictures (no figures), but falls from 78.73 to 11.27 (box AP) on handwriting.
- For Hangul outlines no paper was found that cuts them into pen strokes with a template; the template route has to be built from the jamo tables of part A.

### Cited findings – overview

| Method | Input | Reference character? | Crossings and joints | Reported result | Code, licence | Speed |
|---|---|---|---|---|---|---|
| **tegaki generator**, 2026 [read] | outline | yes (KanjiVG, Make Me a Hanzi, own Hangul table) | all pairings of the arms of a junction are tried; best total of bend + width difference; then regrouped by the reference | Klee One: 403 of 404 kanji+kana with dataset order; LXGW WenKai: 1000 of 1000 Han, stroke count equal in 987; Nanum Pen: 380 of 650 syllables + 269 guided | [source](https://raw.githubusercontent.com/gkurt/tegaki/main/packages/generator/src/geometry/ink/cover.ts), MIT | not stated |
| **Fujitsu US 5,917,501**, 1995 [read] | outline → bitmap skeleton | yes ("basic strokes" + learned stroke templates) | outline pieces per stroke; each gap closed by the template's "cut operator" (21 kinds) | none given | none; patent expired | not stated |
| **Miyazaki et al.**, 2017 [read] | raster of about 15 sample characters | yes (GlyphWiki skeleton) | five relations between two strokes; adaptive contour; gap = cubic Bézier | 47 fonts, 2,965 characters built; skeletons corrected by hand | not found | skeleton fitting by hand "can be completed in minutes" |
| **SDNet / ExtractNet**, 2023 [read] | 256 × 256 image | yes (Kaiti strokes) | three networks; every stroke gets its own mask, overlaps allowed | mIoU 0.924 / 0.917 with matching | [repo named in the paper](https://github.com/MengLi-l1/StrokeExtraction), licence not found | not stated |
| **EasyFont**, 2018 [excerpt] | handwriting image | yes (skeleton from a trained manifold) | non-rigid point-set registration | "correct for more than 90% characters" of 639 | not found | not found |
| **MERL US 8,306,328**, 2009 [excerpt] | outline (CJK) | yes (same character in a uniform-width stroke font) | iterative fitting of stroke bodies with distance fields | not found | none | not found |
| **StrokeStyles**, 2022 [excerpt] | outline | no | medial axis + pairs of concave corners; seven junction types | shown on 103 fonts, no rate | not found | not found |
| **CompVecFont**, Dec 2026 [read] | outline + component skeleton or mask | component skeletons | outline pieces assigned to a component by nearest visible skeleton; gaps closed by a line or curve | about 6 million glyphs left after filtering 1,294 fonts × 6,763 characters, i.e. roughly 70 % (my arithmetic) | [repo named in the paper](https://github.com/yh7383/CompVecFont), licence not seen | not seen |
| **CCSE (Mask R-CNN)**, 2022 [read] | image | no | instance masks | box AP 78.73 / mask AP 44.89 on Kaiti; 72.09 / 68.27 on handwriting; Kaiti model on handwriting 11.27 / 0.01 | [repo named in the paper](https://github.com/lizhaoliu-Lec/CCSE), licence not found | trained on one Titan XP |

### Cited findings – the methods in steps

**1. tegaki generator** (MIT, © 2026; repository [gkurt/tegaki](https://raw.githubusercontent.com/gkurt/tegaki/main/LICENSE); not published on npm, only the renderer is). Geometry only. In my own words:

1. *Mesh.* The outline is resampled every 0.006 em and triangulated (Delaunay). A triangle with two outline edges is a stroke end, with one a piece of stroke body, with none a junction. The midpoints of the inner edges are the centre line, their lengths the stroke width. So "junctions are found where the ink actually branches, whether or not the outline has a sharp corner there". — [mesh.ts](https://raw.githubusercontent.com/gkurt/tegaki/main/packages/generator/src/geometry/ink/mesh.ts)
2. *False branches.* A side branch is removed only when "every triangle it spans lies (up to a tolerance) inside the node's inscribed disk", because a round pen leaves a square corner 0.41 of its radius short; the tolerance is half the radius. — [graph.ts](https://raw.githubusercontent.com/gkurt/tegaki/main/packages/generator/src/geometry/ink/graph.ts)
3. *Junctions.* Every junction claims a disk of 0.6 × its inscribed radius; the branches are trimmed there so that directions are read on clean stroke body. Junctions whose disks swallow the branch between them become one cluster ("the two junction triangles of an X, the stem-arm-leg knot of a K").
4. *Who runs through.* In each cluster all pairings of the arms are tried (up to 8 arms). Cost of a pair = √(bend / 75°) + 0.5 × (1 − smaller width / larger width); a bend over 75° is not allowed; an arm left alone costs 0.75. The 75° limit has a reason: joined strokes bend 60–75°, "crossings that must NOT merge (T, E, t, f) meet at ~90°". A pair is joined by a cubic curve along both directions; a single arm runs on to the centre of the junction (the stem of a T reaches the middle of the bar). Serifs are absorbed into the end of the stem. — [cover.ts](https://raw.githubusercontent.com/gkurt/tegaki/main/packages/generator/src/geometry/ink/cover.ts)
5. *Corners of CJK strokes.* One stroke may turn only from "right" into "down" (横折) or from "down" into "right" (竖折). "Every other corner is where one stroke ends and another starts (口's top-left …; its bottom-right …)", and a box's bottom bar is always its own stroke, written last. Corner = turn of 60° or more, measured 1.5 stroke widths to each side; a free arm under 2.5 widths is a hook or a serif, not a stroke. — [bends.ts](https://raw.githubusercontent.com/gkurt/tegaki/main/packages/generator/src/geometry/bends.ts)
6. *Placing the reference.* Bounding box on bounding box, each axis on its own scale; an axis that is almost flat in the reference (一, ㅡ, dots: under 20 % of the frame) borrows the other axis's scale. — [register.ts](https://raw.githubusercontent.com/gkurt/tegaki/main/packages/generator/src/stroke-order/register.ts)
7. *Matching.* 24 points per stroke, mean distance as a share of the glyph's diagonal, both directions, best assignment of all strokes together (Hungarian method). Accepted when the counts agree and the mean cost is at most 0.15; good pairs measured 0.01–0.06. — [match.ts](https://raw.githubusercontent.com/gkurt/tegaki/main/packages/generator/src/stroke-order/match.ts), [pipeline.ts](https://raw.githubusercontent.com/gkurt/tegaki/main/packages/generator/src/geometry/pipeline.ts)
8. *Regrouping when the counts differ.* Every piece of centre line is labelled with its nearest reference stroke, plus a penalty for a different direction – "the penalty keeps the crossing from flickering the label". Where the label changes, the stroke is split ("a box (口) is extracted as one closed annulus loop … splitting at the seams yields exactly the three prescribed strokes"); pieces with the same label are joined. The proposal is used only if it then passes step 7. — [regroup.ts](https://raw.githubusercontent.com/gkurt/tegaki/main/packages/generator/src/geometry/regroup.ts)
9. *Fallback.* If no 1:1 match exists (joined-up writing), the strokes keep their own shape but are put in the order in which they start along the reference; each jamo box is first moved onto the ink nearest to it in three rounds, by shifting only; accepted when the mean distance is at most 0.06 of the diagonal. — [guide.ts](https://raw.githubusercontent.com/gkurt/tegaki/main/packages/generator/src/stroke-order/guide.ts)
10. KanjiVG and Make Me a Hanzi are never mixed for one character, because "the two disagree on some shared characters" (以, 那, 着, the 阝 radical). — [types.ts](https://raw.githubusercontent.com/gkurt/tegaki/main/packages/generator/src/geometry/types.ts)

Results, counted by me from its published score files ([Klee One](https://raw.githubusercontent.com/gkurt/tegaki/main/packages/renderer/scoreboard/klee-one.json), [LXGW WenKai](https://raw.githubusercontent.com/gkurt/tegaki/main/packages/renderer/scoreboard/lxgw-wenkai.json), [Nanum Pen](https://raw.githubusercontent.com/gkurt/tegaki/main/packages/renderer/scoreboard/nanum-pen-script.json)):

| Font | Script | Glyphs | Stroke count equal to reference | Order from the reference 1:1 | Guided order | No reference order |
|---|---|---|---|---|---|---|
| Klee One | kanji / hiragana / katakana | 240 / 81 / 83 | 239 / 80 / 83 | 240 / 80 / 83 | 0 / 1 / 0 | 0 |
| LXGW WenKai | Han | 1,000 | 987 | 1,000 | 0 | 0 |
| Nanum Pen | Hangul syllables | 650 | 383 | 380 | 269 | 1 |
| Nanum Pen | jamo | 40 | 35 | 35 | 1 | 4 |

Ink not covered by the strokes found: 0.19–0.32 % on average, against 1.7–2.6 % for its older raster thinning.

**2. Fujitsu US 5,917,501, "Method of cutting outline fonts into strokes and parts"** (priority 1995, granted 1999, shown as "Expired – Lifetime"). — [US5917501A](https://patents.google.com/patent/US5917501A/en)

1. Per character a record of basic strokes: number in writing order, start and end point, type code. It "can be used regardless of the style of type".
2. The target letter is drawn as a bitmap and thinned; the thinned picture becomes a net of short lines between nodes; the basic strokes are laid over it and each picks its short lines.
3. With that, the outline is split into pieces that belong to one stroke each. Where another stroke touches there is a gap.
4. For every stroke a *template* of the same type is looked up whose outline points run in the same directions (eight compass directions on each side) and have the same overlap flags ("Inside Overlap", "ON Line Overlap", "Corner Overlap").
5. The template says how each gap is closed. The kinds, in plain words: cut level or upright; run one edge on until it meets another outline; run two edges on until they meet (corner); connect both ends smoothly (stroke passes under another); join them by a straight end (stroke stops); arrow-shaped end that stays inside the other stroke; "Cross cuts the intersection between strokes"; no cut for dots, sweeps and hooks that stand free.
6. An operator cuts e.g. 63 typical strokes once per typeface, then the system "cuts several thousand remaining characters into strokes and parts automatically"; characters that fail are listed, a few are cut by hand, learned, and the run is repeated.

**3. Miyazaki et al., "Automatic Generation of Typographic Font from a Small Font Subset"** — [arXiv 1701.05703](https://arxiv.org/pdf/1701.05703)
- Placing: scale from the two bounding rectangles, rotation by iterative closest points between skeleton samples and the medial axis, then control points are dragged by hand.
- Relation of two strokes, with contact when the distance is under 2(τ + τ′) (τ = stroke thickness): end on end = *continuous*; end on body = *connecting*; body on end = *connected*; body on body = *crossing*; else *isolated*. The first and last 5 % of a stroke count as its ends.
- Stroke border: a closed curve that shrinks onto the stroke; at contacts its pull towards the picture is weakened so that it does not follow the neighbour.
- Defects at contacts are repaired by "the removal of contours around defects and the connection with cubic Bézier curves" along the local directions.
- For moving strokes to a new skeleton one affine map per *connected group* is used; one map for the whole character averages out to nothing: it "becomes a trivial matrix, such as an identity matrix".

**4. SDNet + SegNet + ExtractNet** (AAAI 2023) — [arXiv 2307.04341](https://arxiv.org/pdf/2307.04341)
- Step 1 bends the reference strokes onto the target, but "constrains the transformation of a single stroke to be linear". Box overlap with the true stroke: 0.365 before, 0.637 after (calligraphy); thin-plate splines reach only 0.533–0.551, free deformation 0.609.
- Step 2 sorts the ink into seven classes of stroke types, chosen so that strokes of one class rarely cross. Step 3 cuts out one stroke after the other in the order of the reference.
- Data: 5,000 calligraphy characters; 28,080 handwritten ones by 17 writers. mIoU 0.924 / 0.917; PathMatchNet 0.692 / 0.654. **Without the reference strokes it falls to 0.567 / 0.556** – the reference is what makes it work.
- Stated limit: "excessive local structure differences between reference and target usually lead to large registration errors".

**5. EasyFont** (Lian et al., ACM TOG 2018, [doi 10.1145/3213767](https://doi.org/10.1145/3213767)) [excerpt]: "establishes correspondence between target and reference characters via a non-rigid point set registration approach"; "correct for more than 90% characters in the above-mentioned test set consisting of 639 characters". A ready library for this kind of registration is [`pycpd` 2.0.0](https://pypi.org/project/pycpd/) (MIT, NumPy only: rigid, affine and deformable Coherent Point Drift).

**6. MERL US 8,306,328** [excerpt] — [US8306328B2](https://patents.google.com/patent/US8306328B2/en): "the corresponding character from a uniform width stroke font initializes the stylized stroke character, which is then iteratively modified"; six steps: clean the outline, initialise, match strokes to outline regions, change the stroke bodies in the order of a tree, adjust the ends, choose the end shapes. Priority 2009; Google shows it as expired for an unpaid fee – to be checked before copying the method closely. **DynaLab US 6,661,417** [excerpt] finds key points and widths of an outline from "script sentences" of a similar basic glyph — [US6661417B1](https://patents.google.com/patent/US6661417B1/en).

**7. StrokeStyles** (Berio et al., ACM TOG 2022, [doi 10.1145/3505246](https://doi.org/10.1145/3505246)) [excerpt]: no reference; seven junction types (half, T, Y, L, stroke end, protuberance, null); "Two half-junctions covering the same forks form a simple crossing". Good as a second opinion about a junction. More in the project's `papers_computational_embroidery.md` (B88).

**8. CompVecFont, appendix B** (9 Dec 2026) — [arXiv 2612.14178](https://arxiv.org/pdf/2612.14178). Splits outlines into *components*, but the procedure is usable for strokes as it stands:
- three points just inside each outline piece look for the nearest skeleton piece; the connecting line "must not cross the glyph contour"; majority of the three decides;
- pieces without an answer are filled from both ends, always by the smoother continuation (smallest angle);
- pieces of one owner are joined end to start by distance and direction, with a straight line (skeleton given) or a smooth curve (mask given).
- Preparation by hand: 6,763 characters in 59 fonts got component skeletons.

**9. Others**
- CCSE (Mask R-CNN, one mask per stroke, no reference): Kaiti set 9,523 pictures with 112,024 strokes, handwriting set 7,628 with 56,722. Its mask score on Kaiti is low (44.89) because of "complex characters with many strokes that highly overlapped with each other". Trained on Kaiti and tested on handwriting it is "unable to deliver satisfactory performance" (box AP 11.27, mask AP 0.01). On Song and Hei typefaces the paper shows pictures and says "most of the results share the competitive performance", without figures. — [arXiv 2210.13826](https://arxiv.org/pdf/2210.13826)
- LVGM (Nov 2025): 907,267 stroke-separated glyph drawings, but "manual annotations are applied in stroke segmentation and order setting", because most calligraphy styles other than regular script "exhibit significant challenges in stroke segmentation due to merging and connectedness issues". — [arXiv 2511.11119](https://arxiv.org/pdf/2511.11119)
- PolyFit ([doi](https://doi.org/10.1145/3386569.3392401)) smooths pixel borders; Campbell & Kautz ([doi](https://doi.org/10.1145/2601097.2601212)) and FontCode ([doi](https://doi.org/10.1145/3152823)) work on whole outlines of many fonts. None of them finds strokes [excerpt].

**10. Hangul**
- Detecting stroke *elements* (8 kinds, e.g. ends and bends) with Faster R-CNN: trained on 1,088 pictures; on irregular display fonts the average precision drops to 33.70 % (regular fonts 60.54 %) [excerpt]. — [JKMS 2020](https://koreascience.or.kr/article/JAKO202024852036262.page), [Electronics 2023](https://www.mdpi.com/2079-9292/12/2/383)
- Splitting a syllable picture into initial / vowel / final with a segmentation network [excerpt]. — [Electronics 2025, 14(13), 2699](https://doi.org/10.3390/electronics14132699)
- A Lund master thesis separates strokes with a skeleton and about 300 hand-written rules [excerpt]. — [Lund University](https://lup.lub.lu.se/luur/download?func=downloadFile&recordOId=1492719&fileOId=1492720)
- Open programs found by the parallel task (`cjk_software_and_real_files.md` §1.4): *myembro* traces the centre line of Hangul outlines and gives every character one satin width; of 450 hard cases 432 were built and all 18 failures were in Nanum Myeongjo. *ShokujoDX* (GPL-3.0) cuts outlines between concave corners and lets the longer piece run through; against the punched kanji font "longer" is right in only 57 %, writing order in 87 %. Neither uses stroke data.
- KR 2004-0075466 (글씨미디어) goes the other way: it stores each jamo as a stroke graph with an allowed range of position ("variation span", 1024 × 1024) and thickens the strokes into a font [excerpt]. — [KR20040075466A](https://patents.google.com/patent/KR20040075466A/ko)

### Inferences – the method I would build

Everything below is my own combination of the cited parts; none of it has been tested here.

**Step 0, once, offline – reference records.** Per character: strokes in order (centre line, type if known, jamo or component it belongs to), and a small **relation table** for every pair of strokes: *crossing*, *end on body*, *end on end*, *apart* (Miyazaki's test on the reference). The table says, for 十, "1 × 2 cross"; for ㅏ, "2 stops at 1"; for 口, "1 and 2 share the top-left corner". This table, not the coordinates, is what decides the joints later.

**Step 1 – place the reference.** Fit the box of the whole character (thin-axis rule), then move each jamo or component onto its ink (three rounds, shift only), then allow a linear map per component and at last per stroke. Avoid free deformation: the published comparison shows linear-per-stroke beating splines. `pycpd`'s affine registration can do the component step.

**Step 2 – ink graph from the smooth outline** (tegaki steps 1–3). In Python the triangulation exists in SciPy (BSD, `scipy.spatial.Delaunay`) and in Shapely (BSD, `constrained_delaunay_triangles`); SciPy 1.18.1 and Shapely 2.2.0 with that function are already installed on this machine. The `triangle` package is LGPL and not needed. Keep for every triangle which outline point lies left and right: these two points become the two rails.

**Step 3 – name the pieces.** Give each piece of centre line the reference stroke that is nearest *and* runs the same way, with as few changes along the piece as possible. A change of name inside a piece is a split point (口, ㅁ, ㄷ, ㄹ); put it on the nearest real corner of the outline.

**Step 4 – solve each junction with two witnesses.** Geometry (cost in step 4 of tegaki) proposes who runs through; the relation table says who should. If they agree, done. If not, take the best pairing *that fits the table*; if its bend is over about 75°, mark the character as doubtful.

**Step 5 – rails across the gaps.** Where another stroke covers the edge: straight line if both edge pieces continue within 30° (the Brother rule, `stroke_decomposition_algorithms.md`), else a cubic curve along both directions. Where the stroke stops: end cut along the edge of the stroke that covers it. At an outer corner: run both edges on until they meet. These are four of the Fujitsu operators and they cover all relations in the table.

**Step 6 – check before use.** Same number of strokes; mean distance ≤ 0.15 of the diagonal; at least 99 % of the ink covered; the strokes found touch and cross in the same pairs as the reference. If it fails: try the other reference forms (2- or 3-stroke ㅈ; Japanese, Korean, Chinese form of the kanji), then the guided order, then hand the shape to the general splitter **and say so in the log**.

**What will probably need care, per style**

| Style | Expected difficulty | Suggested handling |
|---|---|---|
| gothic / sans | square corners make small side branches; in dense kanji the strokes are short compared with their width, so junction zones merge | ink-disk rule for side branches; cluster handling; name pieces before pairing |
| 명조 / 明朝 | horizontals much thinner than verticals; triangle at the right end (うろこ) and at the shoulder looks like a branch | measure distances in local stroke width; treat a free arm under 2.5 widths as part of the end; widen horizontals that fall under the satin minimum of 1 mm *after* the strokes are found (amounts in `letter_styles.md` §3.1) |
| rounded | no corners at the ends, so corner-based splitting finds nothing | triangulation does not need corners |
| brush | joined strokes, fewer pieces than the reference; rough edges | smooth the outline first; split joined pieces where the name changes; else guided order |
| outlined, shadowed or joined display letters | wrong topology | solve the letter body first, before this method |

**Why this and not something else.** (a) It works on the clean outline that the program already has and returns rails, not pixels. (b) It needs no training data and no graphics card. (c) An MIT-licensed implementation with published rates exists and can be ported or used as a test partner. (d) The best network needs the same reference anyway, and the one without a reference confuses overlapping strokes; its behaviour on 명조, gothic Hangul or brush is unknown. If the geometric method leaves too many characters unsolved, a network trained on our own drawings of the reference strokes in many fonts would be the second step, not the first.

**A cheaper first version for Hangul.** Give the jamo centre lines the stroke width measured in the drawing, build the union outline, and lay it on the drawn letter with the affine fit + time warping that already exists for Latin – the starting point of the MERL patent (uniform-width strokes, then fitted). `hangul-writer` already contains the function that thickens a centre line. It works only while the drawn jamo has the same number of outlines as the thickened one; when strokes touch differently, the ink graph is needed.

### Gaps

- No published rate for this kind of method on gothic, 명조/明朝 or heavy brush typefaces. This has to be measured on our own set (suggestion: 100 syllables, 100 kanji, all kana, in at least four free fonts per script).
- Papers only known by name because the publisher or university hosts were not reachable: Hersch & Betrisey 1991, Zongker et al. 2000, Suveeranont & Igarashi 2010, Lian & Xiao 2012, FlexyFont 2015, Balashova et al. 2019 (Latin, stroke-based model with fitting, [doi 10.1111/cgf.13540](https://doi.org/10.1111/cgf.13540)).
- Running times: none of the sources read gives a time per character.
- The repository of SDNet did not answer at the address of its readme; its licence is unknown.
- Whether any patent still in force covers the combination was **not** examined.

---

## B2. Embroidery patents: how strokes, blocks and overlaps are handled

Only the Fujitsu font patent above was read in full from the page itself. The patent site answered a second direct request with a refusal, and I did not retry; so everything marked **[excerpt]** below comes from the search tool's quotations of the patent pages. Older notes of this project are named where they already hold the full reading.

### Takeaway

- No embroidery patent was found that uses stroke data for kanji or Hangul, and none that states an overlap in millimetres for the strokes of letters.
- Patents that start from a font outline (VSM/Husqvarna 2002) or a scanned letter (Soft Sight 1998–2005) find the strokes **from the shape alone**: concave corners and skeleton nodes give cut lines or "singular" regions. That is the step where a known character helps.
- On overlaps the patents say *that* neighbouring blocks must overlap or a gap appears, and Brother protects both answers for crossing patterns: split one of them, or thin the stitches where they lie on each other.
- Taken together: "one stroke runs through, the other is shortened or split" is the common reading (Soft Sight's N, VSM's non-crossing cut lines, Brother's dividing line).

### Cited findings

| Patent | Start | How strokes are found | Where strokes meet or cross | Numbers |
|---|---|---|---|---|
| **VSM Group US 6,934,599** "Providing character data for use by an embroidery machine", priority 2002-04-22 [excerpt] — [link](https://patents.google.com/patent/US6934599) | scalable font (TrueType) → outline | contours are grouped into areas; cut lines start at "wide corners" and at nodes of the thinned bitmap; tried in the order wide–wide corner, wide–"utility" corner, wide corner–opposite edge | cut lines that are long "relative to the average width of the contour grouping" are dropped, and no cut lines may cross each other; so at a crossing one stroke stays whole and the other falls into two [inference]; parts abut, no overlap seen | wide corner: inner angle over 200°; utility corner: 95–200° but not 170–190°; quality limits 0.9, 0.98 and "direction" 0.7 |
| **Soft Sight** US 7,016,756 and family, 1998–2005 (read earlier, `stroke_decomposition_algorithms.md`) — [link](https://patents.google.com/patent/US7016756) | scanned picture | strokes are "regular regions joined by singularities present at points where strokes touch or intersect with each other" | "Reconstructing the required occluded boundaries … such that they may be sewn as a single continuous column or stroke". N: the diagonal "would be extended on either end", the uprights "shortened slightly at the area where they meet the diagonal" | no overlap amount |
| **Brother DE 41 01 123 A1**, 1990 (read earlier, same file) — [link](https://patents.google.com/patent/DE4101123A1/en) | outline | an area with branches is taken as several long shapes laid over each other; cut from an outer-bending vertex | the cut must continue the outline within 30° at both ends, nearest candidate first; parts abut | 30° |
| **Brother US 4,982,674** [excerpt] — [link](https://patents.google.com/patent/US4982674) | outline | "dividing segments parallel to the sewing direction that connect two points on the outline" | – | – |
| **Brother US 5,558,031**, 1994 [excerpt] — [link](https://patents.google.com/patent/US5558031) | stitch blocks | – | the usual manual cure for gaps is to change the data so that neighbouring blocks "overlap each other by a suitable distance as measured from the original boundary"; the patent does the enlarging automatically | the distance was not in the excerpts |
| **Brother JP H06-63256 A** [excerpt] — [link](https://patents.google.com/patent/JPH0663256A/en) | area divided in blocks | – | adjacent blocks "are sewn independently, so that a gap is generated between the adjacent blocks" | – |
| **Brother US 5,410,976** [excerpt] — [link](https://patents.google.com/patent/US5410976) | several patterns laid over each other | – | the overlap is judged by its hardness; one claim divides one of the two patterns into two blocks, another reduces the number of stitches or the stitch length in the overlap | not in the excerpts |
| **Janome JP H05-161768** 刺繍データ作成方法 [excerpt] — [link](https://jglobal.jst.go.jp/detail?JGLOBAL_ID=200903006183571749) | characters | – | not about crossings: a few straight stitches are laid before the start of the zigzag and covered by it; small lock stitches at the end of each character, so that nothing opens when the joining threads are cut | – |
| **Pulse US 5,343,401** [excerpt] — [link](https://patents.google.com/patent/US5343401A/en) | ready-made letters stored as outline + stitch instructions | none | "all the letters in the fonts are preferably punched with Satins and without Tatamis" | – |

Papers on kanji embroidery (not patents) [excerpt]:
- Takato et al., FIT 2019: thinning by a network that keeps 撥ね and 止め closer to the centre line than classic thinning, then a second network that marks each stroke, stitches per stroke, and a link from the end of one stroke to the nearest other stroke to save thread cuts; judged only by eye against a commercial program that filled the letter with tatami. — [PDF](https://val.cs.tut.ac.jp/PDF/FIT2019Takato.pdf)
- 渡部・栗山, IEICE 2019, D-11-14: parts that follow the strokes, stitches at right angles to the stroke direction, data without missing places (「欠損のない」). — [programme](https://ieice.org/publications/conferences/summary.php?ConfCd=2019G&ConfType=&id=CONF0000122942&session_num=D-11&year=2019)

### Inferences

1. The patents that work from the shape alone are the weak spot of today's programs for dense kanji and for touching Hangul. Knowing the character replaces their guess ("which concave corners belong together?") by a look-up.
2. VSM's angle limits are a cheap test for *candidate* cut points on a glyph outline: inner angle over 200° = certain; 95–170° and 190–200° = possible partner. They agree with the project's own concave-corner search.
3. Age: the patents in this table go back to 2005 or earlier, so the normal 20-year term should be over or nearly over. That is arithmetic on the dates seen, not a legal search; later members of the Soft Sight family (US 9,200,397) were not checked.

### Gaps

- No text found from Juki, Tajima, Barudan, Wilcom or Melco about strokes, crossings or overlap in letters (four searches in English and Japanese).
- The overlap distance of US 5,558,031 and the hardness limits of US 5,410,976 stand in the full texts, which could not be opened from here.
- No patent text with a lower or upper stroke width for letters was found; use the project's satin limits (`lettering_details.md`, rule 29).

---

## B3. Crossings, T-joints, corners, hooks, dots – what the evidence says for sewing

### Takeaway

- **十: one runs through, the other is split.** The stroke written *later* stays whole and lies on top; the earlier one becomes two arms that end at its edge. The one hand-made satin font with kanji that could be measured never lays two full columns over each other (0 of 495), and the later-written stroke runs through in 87 %.
- **Hangul has no crossing at all.** In the reference data every contact inside a jamo is a stop (ㅏ) or a shared corner (ㅁ). So for Hangul only the T-joint and the corner have to be right.
- **A corner inside one written stroke (ㄱ, ㄴ, the upper right of 口) is turned inside one column** (98 % in that font); at a corner between two strokes (upper left of 口, ㅁ) the upright fills the corner and the bar stops at its side.
- **Never three layers.** About one kanji in five has a point where three or more reference strokes meet (木, 本, 米): there one runs through and all others stop at its edge.

### Cited findings

**Stroke data and older notes**
- Both strokes of a crossing are drawn complete in the reference sets: in Make Me a Hanzi the two outlines of 十 overlap in the middle; KanjiVG has two uninterrupted lines (part A1).
- Wilcom: "Where a stroke crosses another stroke, such as in the letter t, one stroke is commonly broken into two parts", and "Try to avoid having more than two strokes on top of each other". — quoted in `글자 한 자씩 박는 법/letter_by_letter_west.md` §3.5 and `lettering_details.md` rule 23
- Japanese shop: "文字の重なり方に関しては、書き順に合わせるのが一般的" (overlaps normally follow the writing order), with deliberate exceptions. — [itonoho](https://itonoho.com/stitch-angle/), `lettering_details.md` rule 38
- Patents: Soft Sight keeps the diagonal of N whole and shortens the uprights; Brother protects both "split one pattern into two blocks" and "fewer stitches in the overlap" (B2).

**Measured on a real kanji satin font by a parallel research task** (`cjk_software_and_real_files.md` in this folder, rules K1–K9; font `honoka` of the Ink/Stitch library, 496 kana and kanji, SIL OFL 1.1; one font by one adapter; not measured by me)
- Crossings: 0 of 495 with two full columns; 468 clearly one through and one split; 27 undecided. The later-written stroke runs through in 408 of 468 (kanji 90 %, hiragana 80 %, katakana 56 % of only 25).
- Corners inside one written stroke stay in one column: 70–100° 527 of 537; 100–135° 92 of 95; over 135° 26 of 29.
- Corners between two strokes: the vertical fills the corner in 468 of 579; the earlier-written stroke fills it in 506 of 579.
- Stopping ends: 83 % of 2,422 are drawn within 0.05 mm of the other stroke's edge; the overlap comes from 0.3 mm pull compensation.
- The stopping piece is sewn before the one it stops at in 83 % (kanji) to 88 % – but the sewing order of this font comes partly from an automatic tool.
- Contrary example there: a font of ten kana lays both full columns over each other at all 8 crossings.

**Order by style** (parallel task, `letter_styles.md` §3.1): a punching company writes that for 明朝 the convenient order is fine, while 楷書 and 行書 look right only when punched in writing order.

**Counted by me on the reference data** (approximate: contact is judged from outlines and centre lines in a 1024 box)

| | Hangul (`hangul-writer`, basic jamo and all vowels, without the rings of ㅇ ㅎ) | Kanji (`hanzi-writer-data-jp`, every 12th = 512 characters) | Hiragana / katakana (same set) |
|---|---|---|---|
| Crossings | **0** | 951, in 391 characters (76 %) | 60 in 46 of 86 / 30 in 24 of 90 |
| Stops of one stroke on another | 45 | 3,778 | 31 / 66 |
| … of these, the *later* stroke is the one that stops | – | 2,669 (71 %) | – |
| Shared corners | 9 | mostly counted as stops | – |
| Characters with a point under three or more strokes | none seen; ㅈ comes close (both legs start within one stroke width of the bar) | 110 (21.5 %) | not counted |

(The kana set cuts looped strokes into pieces, so its figures include self-crossings. The parallel task found the same 71 % on the punched font: the later stroke is the one that stops in 981 of 1,388 contacts.)

**Who stops at whom in Hangul** (from the same data; numbers = writing order)

| Jamo | Contacts |
|---|---|
| ㄷ | 1 and 2 share the upper left corner |
| ㄹ | 1 and 2 share the right end of the middle bar; 2 and 3 share its left end |
| ㅁ | 1 and 2 share the upper left corner, 1 and 3 the lower left, 2 and 3 the lower right |
| ㅂ | middle bar (3) stops on both posts; bottom bar (4) shares both lower corners |
| ㅅ | 2 starts on 1, below its top |
| ㅈ / ㅊ (print form) | left leg starts on the bar, right leg on the left leg |
| ㅋ | bar (2) stops on ㄱ |
| ㅌ | 1 and 3 share the upper left corner; middle bar (2) starts on 3 |
| ㅍ | both posts run between the two bars and stop on them |
| ㅏ ㅑ ㅜ ㅠ | the later short stroke starts on the long one |
| ㅓ ㅕ ㅗ ㅛ | the earlier short stroke ends on the long one |
| ㅐ ㅒ | bars stop on both posts |
| ㅔ ㅖ | bars end on the first post; the second post stands free |
| ㅘ ㅙ ㅝ ㅞ ㅚ ㅟ | as their two parts |

### Inferences – sewing rules I would build

| Situation | Examples | Which column stays whole | The other one | Order |
|---|---|---|---|---|
| Crossing | 十 七 女, ナ, ヌ, お | the later-written stroke | two arms, each ending at the edge of the whole one plus 0.2–0.3 mm; ends cut parallel to that edge; a running stitch under the whole stroke joins the arms, so no trim | arms, then the whole stroke |
| Stop (T) | ㅏ ㅓ ㅗ ㅂ ㅍ, 丁 上 下 | the stroke that is hit in its body | ends at the edge plus 0.2–0.3 mm (0.6 mm if they meet at under 30°, rule 22) | the stopping stroke first; writing order for 楷書, 行書, brush |
| Corner inside one stroke | ㄱ ㄴ, second stroke of 口 and ㅁ, 乙 | one column, turned; spread the turn over about two stroke widths on each side (`letter_by_letter_west.md` §3.2) | – | – |
| Corner sharper than a right angle inside one stroke | フ 又 ス, two-stroke ㅈ, sharp hooks | still one column, as in the measured font (118 of 124); if the inner stitches would pile up on a wide stroke, cut there with a lap | – | – |
| Corner shared by two strokes | ㅁ 口 日 ㄷ ㅌ ㅂ | the upright runs the full height and fills the corner | the bar stops at the upright's side | no clear preference in the measured font; bar first |
| Sharp fork | ㅅ 人 大 | the earlier-written stroke | the other one starts on its edge, its end cut along that edge | as for a stop |
| Three or more at one point | 木 本 米 来 | the latest-written of the strokes that pass *through* the point (the upright in 木) | all others stop at its edge; never a third layer | all stopping pieces, then the whole stroke |
| Ring | ㅇ ㅎ | one closed column from the top, counter-clockwise, small lap (`lettering_details.md` rules 1–7) | – | – |
| Stroke that crosses itself | loop of あ お め す | one column runs round the loop, as in the measured font; strokes that cross it are cut | at the self-crossing the earlier passage is interrupted under the later one | along the stroke |
| Hook, sweep | ㇆ ㇚ ㇏ | part of its stroke, never a column of its own; free arm under 2.5 stroke widths; the width runs out to the tip | – | – |
| Dot | ㇔, ゛, short top stroke of ㅊ ㅎ | one short column along its longer side | – | as written |
| うろこ, serif | 명조 / 明朝 | belongs to the end of the bar: the rails widen there; a column of its own only if it is 1 mm or thicker (`letter_styles.md` §3.1) | – | – |
| Two jamo or components that only touch | 쌍자음, 과 | both | each ends at its own edge plus 0.2–0.3 mm | left before right, top before bottom |

**How to get one sewing order out of this.** Treat the rows as a partial order (stopping piece before the stroke it stops at; both arms before the stroke that runs through) and let the writing order decide everything that is left open. If the conditions form a circle, drop the one with the shortest contact.

**Three decisions for the coordinator**

1. **Stops: stopping stroke first, or writing order?** `lettering_details.md` rule 21 says the stopping stroke is sewn first, rule 38 says writing order. In 71 % of the kanji stops the *later* stroke is the one that stops, so the two rules contradict each other most of the time. My proposal: *writing order decides at crossings* (who lies on top), *rule 21 decides at stops* – that is what the measured kanji font (with the caveat above about the automatic tool) and the Latin fonts do, and the raw end is covered. For 楷書, 行書 and brush names use writing order everywhere, as the Japanese shops ask. With a lap of 0.2–0.3 mm the difference is hardly visible; with a deep lap (¼–⅓ of the covering stroke, as Western houses draw it for bold letters) the stopping stroke *must* go first.
2. **90° corners.** Rule 25 (turn only up to about 70°) is too strict for ㄱ ㄴ ㅁ 口. Both the kanji font (645 of 661) and most professional Western sources collected in `letter_by_letter_west.md` §3.2 turn them.
3. **Exceptions to "later stroke on top".** Keep a switch per character; the shop quoted above says professional fonts break the rule on purpose where it looks better, and the measured font breaks it in 13 %.

### Gaps

- No source states a stroke width from which two full layers at a crossing are too much. Other notes of this project found only layer limits, not widths.
- No professional source was found that shows a Hangul syllable stroke by stroke. The Hangul rows rest on the stroke data and on the kanji and Latin practice, not on a real Hangul satin font.

---

# Part C – what is missing, and how far to trust this file

**Not reachable from this machine.** To close the gaps, these hosts have to be allowed in the session's network settings (or the pages opened by a person):

| Host | What for |
|---|---|
| `glyphwiki.org` | the present licence text of the only copyleft-free kanji stroke set |
| `image-ppubs.uspto.gov` (or `patentimages.storage.googleapis.com`) | full text of US 5,558,031 (overlap distance), US 5,410,976 (thinning in the overlap), US 6,934,599 (font → embroidery) |
| `val.cs.tut.ac.jp` | Takato et al. 2019, the only full paper found on kanji strokes → stitches |
| `research.gold.ac.uk` | StrokeStyles, for its exact T/L/X junction measures |
| `www.icst.pku.edu.cn` | EasyFont, for the registration details |

`patents.google.com` answered one page and refused the next; it was not tried again.

**Not found at all**
- an official Korean page that fixes the stroke order of the jamo;
- a satin font or a stitch-by-stroke description for Hangul;
- published match rates on gothic, 명조/明朝 or heavy brush typefaces for any stroke-finding method;
- a stroke-width limit for two layers at a crossing;
- licence texts of ETL and the KAIST Hangul sets, and the exact CASIA wording.

**How far to trust it.** Package versions, dates, counts and data formats were read from the packages themselves on 27 Dec 2026. The algorithm of tegaki, the Fujitsu patent and the papers marked [read] were read in the original; everything marked [excerpt] is second-hand. The licence paragraphs quote the licence texts, but the conclusion "reference use does not reach the customer's file" is a reading by a non-lawyer. All tables headed "Inferences" are proposals that nobody has sewn yet.

---

