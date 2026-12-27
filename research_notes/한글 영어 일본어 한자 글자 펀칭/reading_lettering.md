# Finding and reading lettering in a picture (Hangul, Latin, kana, kanji), character by character

Researched and tried out on 27 December 2026. Marks: **[R]** read at the source, **[S]** seen only in a search summary, **[M]** own measurement, **[I]** own inference.
Neighbouring notes: what to do with a character once it is known is in `stroke_data_and_methods.md`, `letter_styles.md` and `cjk_software_and_real_files.md`.

---

## 1. Recommendation

**Short answer.** Do not give the whole picture to a text reader. We already have the flat shapes, so: group shapes that stand on one line or ring, roll that line out straight as black letters on white, read it with two small readers, and hold every character against drawings of it from open fonts. On the 15 real patches this read 30 of 30 lines; the same reader on the whole picture got 17 of 30. On 240 rendered Latin, kana and kanji words it raised the share read exactly right from 52 % to 95 %. **Hangul is the weak spot**: 69 % with the best reader I could install, because the better Korean model sits on hosts that are blocked here. [M]

| Step | Use | Measured here [M] |
|---|---|---|
| **1. Find** | Shapes of one colour, similar height, small gaps, on one ring round the badge centre (tops outward, tops inward) or on one line. Second finder for what this misses: PP-OCRv6 detection on the picture and on the rolled-out ring | 15 patches: all 30 lines found. 28 held exactly the letters; one also held a star ornament, one had two letters touching |
| **2. Straighten** | Roll the shapes out along each candidate line (level, tilted, ring, free circle), 96 px high. Fill hollow letters as a second version. Keep the line that reads best | steps 1 and 2 together: 52 → 95 %, the biggest gain of all |
| **3. Read** | Latin, kana, kanji: **PP-OCRv6 small** through **RapidOCR**. Hangul: **korean_PP-OCRv5_mobile_rec**, as soon as its host is allowed (not tried). Until then EasyOCR `korean_g2` and Tesseract `kor` together | Latin 98, kana 91, kanji 95 % of words; 23 ms a line. Hangul 69 % (EasyOCR), 60 % (Tesseract), 78-80 % when the check picks between them |
| **4. Second reader** | EasyOCR (`english_g2`, `japanese_g2`) and Tesseract on the same strip; one of them giving the same text is enough | where that was so, 0 of 214 words were wrong |
| **5. Check** | Each character, turned upright, against drawings of all characters of its script from 34-99 open fonts; no training | right character first: Latin 95.7, kana 95.6, kanji 95.5, Hangul 82.1 %. It may flag a character and break ties. It must **not** overrule the reader: that made results worse |
| **6. Give shapes to characters** | Cut the strip by "little ink here" and usual letter widths; whole shapes stay whole | right shapes: Hangul 96, Latin 86, kana 99, kanji 95 % of characters |

**When to be sure.** Decide per line, one of three:

- **sure**: two readers agree, *and* the first is at least 0.95 confident or the shapes fit (mean likeness ≥ 0.85 and no other character fits better on average). Covers 213 of 320 test words with **0 wrong**; on the patches 29 of 30 lines and **0 of 37** groups that were only drawing. (With 213 words, up to about 1.4 % errors remain possible at 95 % confidence.)
- **ask**: anything else that reads as text. Show the reading filled in, up to three alternatives, a field to type, and "this is a drawing". Typed text goes through steps 5 and 6 as well.
- **shapes**: no text, or no answer. Sew the shapes as drawn. Never put another letter in their place.

A looser rule (from 3 characters: one reader ≥ 0.95 and shapes fit) covers 247 of 320 but lets 3 wrong words through: 떡볶이→적볶이, ラーメン→ラーメニ, 武士道→武土道.

### Licences for a commercial web service

| Part | Code | Weights or data | Verdict |
|---|---|---|---|
| RapidOCR with PP-OCRv6 small (in the PyPI wheel) | Apache-2.0 | Apache-2.0, "without exception" for every model it lists ([MODEL_LICENSES](https://raw.githubusercontent.com/RapidAI/RapidOCR/main/python/MODEL_LICENSES.md)) | **use** |
| korean_PP-OCRv5_mobile_rec (in RapidOCR's list) | Apache-2.0 | Apache-2.0, same statement | **use once reachable** |
| Tesseract with kor, jpn, eng, chi_tra | Apache-2.0 | Apache-2.0 ([tessdata](https://raw.githubusercontent.com/tesseract-ocr/tessdata_fast/main/README.md)) | **use** as second reader |
| EasyOCR readers | Apache-2.0 | released in the same repository; no separate statement on the weights found | use for now, replace for Hangul |
| CRAFT (letter finder) | MIT, © NAVER Corp. | offered with the code; no separate statement | reserve |
| Fonts for the check (@fontsource) | – | OFL-1.1; three are Apache-2.0 (Kosugi Maru, Luckiest Guy, Permanent Marker) | **use**, list them on the licence page |
| Surya | Apache-2.0 | own licence: free only under $5M funding or revenue, no competing use | **avoid** |
| KanjiVG / makemeahanzi / cjkvi-ids | – | CC BY-SA 3.0 / LGPL and Arphic / GPLv2 | see `stroke_data_and_methods.md` |

Keep copyright lines and licence texts on the service's licence page. RapidOCR's notice does not cover its character lists and fonts. This is a reading of the texts, not legal advice.

### Decisions and open steps

1. **Korean weights.** Allow `www.modelscope.cn` (RapidOCR's own host) or `huggingface.co`, or place the file by hand. RapidOCR publishes its SHA-256: `cd6e2ea50f6943ca7271eb8c56a877a5a90720b7047fe9c41a2e541a25773c9b`. Then rerun the 80 Hangul words. A third-party npm package says it carries the same file; I did not use it because it is not an official source.
2. **Real pictures** with drawn Hangul, Japanese and Hanja lettering (10-20). Everything non-Latin here is rendered from fonts.
3. **Outside picture readers** (Gemini, GPT and similar): default no. The customer's picture would leave the server. In the one comparison I found, by PP-OCRv6's maker, they were worse at artistic text (Gemini 63, GPT 53, PP-OCRv6 medium 71 %) and far worse at finding turned text (22 and 10 against 94) (3.2).

---

## 2. What the judgement step hands over

One record per line of lettering. The numbers are an example.

```json
{
  "kind": "lettering", "decision": "sure | ask | shapes", "source": "read | typed | vector text",
  "text": "FIRST ROUND", "script": "latin | hangul | kana | kanji | mixed", "language": "en | ko | ja | zh | null",
  "alternatives": [{"text": "FIRST BOUND", "reader": 0.31, "likeness": 0.88}],
  "colour": 3, "shapes": [12, 13, 14], "ornaments": [40],
  "baseline": {"type": "arc", "centre": [450, 450], "radius": 318, "from": -61, "to": 58, "tops": "out"},
  "height_mm": 6.4,
  "style": {"class": "sans", "stroke_mm": 1.4, "hollow": false, "outline_shapes": [], "shadow_shapes": [], "slant": 0, "squeeze": 1, "joined": false},
  "confidence": {"reader": 1.0, "second_reader_agrees": true, "likeness": 0.97, "margin": 0.02},
  "characters": [{
    "char": "F", "shapes": [12], "part_of_shape": null, "turn_deg": -59.6, "centre": [173, 291], "upright_box": [48, 63],
    "reader": 1.0, "likeness": 0.97, "margin": 0.03, "alternatives": ["P"], "parts": []
  }]
}
```

Why these fields [I]:

- **`script` and `language`**: the same kanji has Japanese, Korean and Chinese forms and stroke orders. The language decides which stroke data the lettering module opens. Take it from the neighbours (Hangul beside it means Korean) or ask.
- **`shapes`, `part_of_shape`**: letters that touch, or joined script, are one shape. Then a cut-out mask is handed over instead of a shape number.
- **`turn_deg`, `upright_box`, `slant`, `squeeze`**: the first placement of the reference character.
- **`ornaments`**: shapes on the line that no character claims (stars, dots). They go back to the drawing.
- **`outline_shapes`, `shadow_shapes`**: they belong to the lettering but are not read.
- **`parts`**: jamo or kanji parts with their masks (3.5).
- **`source`**: text that is real text in an SVG or PDF needs no reading at all.

Look-alikes do little harm when the strokes match (士/土, 八/ハ, 口/ロ), because the edges always come from the customer's shape. They do harm when strokes are missing (떡 read as 적, が as か). So also demand that **every shape of the group is used by some character**. [I]

---

## 3. Evidence by question

### 3.1 Which engines and models?

**Takeaway.** Only PP-OCR covers Latin, kana, kanji and (as a separate model) Hangul with a clean licence, a small size and CPU speed. No ready-made engine gives reliable outlines per character; positions along the line are enough once we own the shapes.

| Engine | Licence code / weights | Our scripts | Box per character | Turned, curved, stylised | Size, CPU speed | Install; weights from |
|---|---|---|---|---|---|---|
| **PP-OCRv6 small** via RapidOCR 3.10 | Apache-2.0 / Apache-2.0 | Latin, kana, kanji; **no Hangul** | yes, option `return_single_char_box` | finder: rotated 93.7, artistic 65.3; reader: artistic 68.4 (maker's numbers) | 9.9 + 21.2 MB; 0.51 s a picture, 23 ms a line [M] | PyPI; inside the wheel |
| **korean_PP-OCRv5_mobile** | same | Hangul (all 11,172 syllables in its list [M]), English; no Hanja | same | not stated | about 13.5 MB (third-party statement) | modelscope.cn, bcebos.com, huggingface.co: all refused here |
| **EasyOCR 1.7.2** (Sept 2024) | Apache-2.0 / not stated | all four, one model each; `korean_g2` knows only 913 syllables (no 벨, 궤) [M] | words only | weak on arcs | 14-17 MB a reader; 15 ms a line [M] | PyPI (needs PyTorch); GitHub releases |
| **Tesseract 5.3.4** | Apache-2.0 / Apache-2.0 | all four | yes, `hocr_char_boxes` | poor on display kanji | 1.7-4.1 MB a language; 45-226 ms a line [M] | apt |
| **docTR 1.2 / OnnxTR 0.10** | Apache-2.0 | Latin; the multilingual set is "all the scripts … except Chinese, Japanese and Korean" | words only | rotated pages | 0.60 s a page (OnnxTR, i7-14700K) | PyPI |
| **MMOCR 1.0.1** (July 2023) | Apache-2.0 | README names no Korean or Japanese model | word polygons [I] | has ABCNet, SPTS for curved text | needs PyTorch | PyPI |
| **CRAFT** | MIT | finds letters of any script ("Eng + MLT") | letter blobs | good on logos (3.2) | 83 MB as ONNX [M] | Google Drive; EasyOCR's GitHub release |
| **DBNet** (original) | no licence file found | finder only | no | curved | – | use the versions inside PaddleOCR, docTR, EasyOCR |
| **TrOCR** | MIT | all test sets are English | no | – | 62-558 million parameters | Microsoft blob, Hugging Face |
| **manga-ocr 0.1.16** | Apache-2.0 | Japanese | no | many fonts, vertical | about 400 MB | PyPI; Hugging Face |
| **meikiocr 0.3.5** | Apache-2.0, weights "permissive" | Japanese (game text) | characters listed | – | small, CPU | PyPI; Hugging Face |
| **Surya 0.24** | Apache-2.0 / restricted | many languages | no longer (blocks) | documents | 689 million parameters, 1.4 GB | PyPI; Hugging Face |
| **Kraken 7.3** | Apache-2.0 | historical scripts; own models needed | "character cuts" | – | – | PyPI; Zenodo |
| **PaddleOCR-VL** 0.9B | Apache-2.0 (project) | 109 languages | text lines, irregular boxes since v1.5 | stamps | slow on CPU [I] | PyPI; bcebos, Hugging Face |
| **Qwen3-VL** 2B-235B | Apache-2.0 (repository) | 32 languages | none known to be reliable [I] | see 3.2 | graphics card [I] | Hugging Face |

**Cited findings**
- PP-OCRv6 reads "50 languages": Simplified and Traditional Chinese, English, Japanese and 46 Latin-script languages. Korean is not among them. Small and medium have 7.7 and 34.5 million parameters; a picture takes 0.61 s (small) and 0.22 s (tiny) with ONNX Runtime on a Xeon 8350C. [Document](https://raw.githubusercontent.com/PaddlePaddle/PaddleOCR/main/docs/version3.x/algorithm/PP-OCRv6/PP-OCRv6.en.md), [paper](https://arxiv.org/html/2606.13108) [R]
- The Korean PP-OCRv5 model scores "88.0" on "5,007 Korean text images". [Document](https://raw.githubusercontent.com/PaddlePaddle/PaddleOCR/main/docs/version3.x/algorithm/PP-OCRv5/PP-OCRv5_multi_languages.en.md) [R]. Its [character list](https://raw.githubusercontent.com/PaddlePaddle/PaddleOCR/main/ppocr/utils/dict/ppocrv5_korean_dict.txt) has 11,946 entries, 11,172 of them Hangul syllables and no Hanja. [M]
- RapidOCR: "All models registered … are licensed under the Apache License, Version 2.0 … without exception", copyright of the weights "held by Baidu and/or the applicable PaddleOCR rights holders". [Source](https://raw.githubusercontent.com/RapidAI/RapidOCR/main/python/MODEL_LICENSES.md) [R]
- EasyOCR's own example returns box, text and confidence per word or line. [README](https://raw.githubusercontent.com/JaidedAI/EasyOCR/master/README.md) [R]
- docTR: the [vocabulary file](https://raw.githubusercontent.com/mindee/doctr/main/doctr/datasets/vocabs.py) leaves Chinese, Japanese and Korean out of "multilingual"; [speeds](https://raw.githubusercontent.com/felixdittrich92/OnnxTR/main/README.md) [R]
- [CRAFT](https://raw.githubusercontent.com/clovaai/CRAFT-pytorch/master/README.md) works "by exploring each character region and affinity between characters". [R]
- [TrOCR](https://raw.githubusercontent.com/microsoft/unilm/master/trocr/README.md) ([MIT](https://raw.githubusercontent.com/microsoft/unilm/master/LICENSE)), [MMOCR](https://raw.githubusercontent.com/open-mmlab/mmocr/main/README.md), [Kraken](https://raw.githubusercontent.com/mittagessen/kraken/main/README.rst), [meikiocr](https://raw.githubusercontent.com/rtr46/meikiocr/main/README.md) [R]
- [manga-ocr](https://raw.githubusercontent.com/kha-white/manga-ocr/master/README.md) "always attempts to recognize some text on the image, even if there is none" and "might even 'dream up'" sentences. That rules it out as a judge of whether something is text. [R]
- [Surya](https://raw.githubusercontent.com/datalab-to/surya/HEAD/README.md): weights "free for research, personal use, and startups under $5M in funding or revenue", not for competing use. [R]
- [PaddleOCR-VL](https://raw.githubusercontent.com/PaddlePaddle/PaddleOCR/main/docs/version3.x/pipeline_usage/PaddleOCR-VL.en.md): "109 languages"; v1.5 "supports irregular-shaped bounding box localization". [Qwen3-VL](https://raw.githubusercontent.com/QwenLM/Qwen3-VL/main/README.md): "Supports 32 languages". [R]

**Gaps.** Not run: docTR, MMOCR, TrOCR, manga-ocr, meikiocr, Surya, Kraken, any vision language model, and CRAFT as a finder. Licences of the training data were not looked into. For Kraken I did not search its model store.

### 3.2 What is published on logos, stylised and curved lettering?

**Takeaway.** On artistic English words the readers of 2022 got 47-71 %; in a 2026 test general engines and picture-language models got mostly 70-80 %, a specialised model of 26 million parameters 90 %. On curved street signs the best system gets 85 %, or 90 % with a word list. I found nothing for Korean or Japanese display lettering.

**Cited findings**

| Test | Result | Source |
|---|---|---|
| WordArt, 1,511 English words (2022) | CRNN 47.5, ASTER 57.9, ABINet 67.4, CornerTransformer 70.8 % | [arXiv 2208.00438](https://arxiv.org/abs/2208.00438) [R] |
| WordArt-Bench (June 2026) | best general model with language 78.36, best OCR one 81.54, Qwen3-VL-8B 72.01, **WATERec 90.40 %** (about 26 million parameters) | [arXiv 2606.24484](https://arxiv.org/abs/2606.24484) [R] |
| 101 Chinese artistic words | Qwen3-VL-8B 82.77, WATERec 92.08 % | same [R] |
| Total-Text, curved, no word list / full list | TiCLS 84.6 / 90.4, DeepSolo 83.6 / 89.6, ABCNet 70.4 / 78.1 | [arXiv 2602.04030](https://arxiv.org/html/2602.04030) [R] |
| CTW1500, curved lines | TiCLS 66.2 / 88.1, DeepSolo 64.2 / 81.4 | same [R] |
| Finding text, maker's own table | rotated: PP-OCRv6 medium 93.8, Gemini 3.1 Pro 22.1, GPT-5.5 10.0, Qwen3-VL-235B 2.1 | [PP-OCRv6](https://raw.githubusercontent.com/PaddlePaddle/PaddleOCR/main/docs/version3.x/algorithm/PP-OCRv6/PP-OCRv6.en.md) [R] |
| Reading artistic text, same table | PP-OCRv6 medium 71.2, Gemini 63.1, GPT-5.5 53.0, Qwen3-VL-235B 69.6 | same [R] |

- WATERec's code is Apache-2.0; its [models](https://raw.githubusercontent.com/YesianRohn/WATER/main/README.md) are on Hugging Face only. It is the first thing to try if Latin display lettering turns out weak. [R]
- What fails: words whose decoration looks like letters (WordArt paper), "severe deformations, diverse styles, and complex layouts" (WATER paper). [R]
- Logos: a study ran CRAFT over company logos: it "can detect the texts in logos very accurately", even decorated and rotated ones, but "in logo designs, the border between texts and illustrations is very ambiguous"; it missed a calligraphic M and an o drawn as a picture. 4 % of the logos were pure text, 26 % pure symbol, 70 % both. [arXiv 2104.00327](https://arxiv.org/abs/2104.00327) [R]
- Test sets worth asking for: TextLogo3K, 3,470 text logos with pixel masks, boxes and character labels [S, [page](https://service.tib.eu/ldmservice/dataset/textlogo3k)]; ATTW, 16,627 artistic words, on request [S, [page](https://core.uit.edu.vn/datasets/attw)].

**Inferences.** These tests are photographs. Our input is cleaner (flat colours), which is why 91-98 % is reachable once the arc is removed. The vendor's numbers for its rivals should be read with care.

**Gaps.** No accuracy on a logo reading benchmark, no results for ArT or Inverse-Text, none for Hangul or kana display type.

### 3.3 From a word to its characters

**Takeaway.** We do not need boxes from a network. Roll the shapes out, read, then cut the strip between characters and take whole shapes.

**Cited findings**
- PaddleOCR ships a pipeline for round stamps, the closest published relative of a round patch: finders for "curved seal text" with Hmean 98.40 (109 MB) and 96.36 (4.7 MB, 50 ms on CPU). [Source](https://raw.githubusercontent.com/PaddlePaddle/PaddleOCR/main/docs/version3.x/pipeline_usage/seal_recognition.en.md) [R]. Weights on bcebos.com, so not tried.
- Per-character boxes exist in RapidOCR (`return_single_char_box`) and Tesseract (`hocr_char_boxes`), both as options of the installed versions. [M]

**What worked in the trial [M]**
1. *Grouping:* shapes of one colour whose band across the line lies within ±22 % of the seed shape's height; gaps up to 1.1 × height.
2. *Line candidates:* level; the thinnest band between −60 and 60°; the ring round the badge centre, tops out and tops in; the thinnest free ring. The best reading decides.
3. *Hollow letters:* fill by depth of nesting and read both versions.
4. *Cutting:* dynamic programming over columns with little ink and usual letter widths; a shape that lies more than 80 % in one cell goes there whole, otherwise it is cut.
5. *Ornaments:* the reader reports where along the strip each character stands. A shape with no character near it is not a letter. This removed the star beside NO-GI RADIO and lifted its likeness from 0.868 to 0.976.
6. *Uprighting:* take each character from the picture as a rigid piece and turn it back by its own angle. Pieces cut from the bent strip matched worse.

**Gaps.** Vertical columns (common for 空手道 and the like) were not tried. Proposal [I]: cut the column into characters, set them side by side, then read. Mirrored, wavy and perspective lines were not tried either.

### 3.4 Recognising one clean character by comparing it with fonts

**Takeaway.** It works well without any training, and new characters are added by drawing them. Hangul needs the reader's help, because many syllables differ by one short stroke.

**Cited findings**
- EffOCR treats reading "as an image retrieval problem" against "digital font renders from readily available fonts (13 for Japanese and 14 for English)", and new characters can be added "at inference time". Its best error rate on horizontal Japanese was 0.6 %, against 3.2 (PaddleOCR, fine-tuned) and 8.2 (EasyOCR, fine-tuned). [arXiv 2304.02737](https://arxiv.org/html/2304.02737v2) [R]
- "Adaptive text recognition through visual matching" reads unknown alphabets "simply by providing a new glyph exemplar set": 1.8 % character errors with and 7.9 % without a language model, on made-up lines of unseen scripts. [arXiv 2009.06610](https://arxiv.org/abs/2009.06610) [R]
- Hangul: predicting jamo instead of whole syllables gave 73.6 % on syllables never seen in training, whole-syllable output 0.0. [arXiv 2208.06079](https://arxiv.org/abs/2208.06079) [R]
- Kanji never seen in training: matching with printed templates gained 28.37 % on average over an earlier method. [CCR-CLIP](https://arxiv.org/pdf/2309.01083) [R]
- Hangul Fonts Dataset: 35 fonts × 11,172 syllables. [arXiv 1905.13308](https://arxiv.org/abs/1905.13308) [R]

**Own result [M]:** table in 4.4.

**Inferences.** A small network trained on such drawings should beat the hand-made features, above all for Hangul, but training was outside this task. For speed, compare only the reader's alternatives and known look-alikes instead of all 2,350 syllables; not tried.

### 3.5 Jamo of a syllable, parts of a kanji

**Takeaway.** Hangul: solved well enough for gothic faces, without training. Some open fonts build their syllables from separate jamo drawings, so the pieces come with their names. Lay such a font on the customer's syllable and every point takes the name of the nearest piece. Kanji: use the stroke reference described in `stroke_data_and_methods.md`; its groups give the parts.

**Own trial [M].** Gothic A1 Black (OFL) laid on 400 syllables each of fonts whose own pieces served as the truth:

| Target font | Jamo touch in at least | Points right | Jamo right | Whole syllable right |
|---|---|---|---|---|
| Single Day | 9 % | 98.6 | 94.9 | 91.8 |
| Nanum Gothic ExtraBold | 15 % | 98.4 | 95.3 | 91.2 |
| Nanum Myeongjo ExtraBold | 80 % | 95.6 | 86.3 | 72.2 |
| Nanum Pen | 7 % | 95.2 | 77.9 | 61.5 |
| Nanum Brush | 9 % | 93.9 | 73.1 | 55.0 |

("right": overlap with the truth of at least 0.85. The syllable was known and upright.) The regular weight of the same font did worse, so choose a reference of similar weight. Fonts with composed syllables: Gothic A1 and Single Day fully; Nanum Gothic, Myeongjo, Pen and Brush partly. In a sample of their files the other 26 Hangul fonts had none.

**Cited findings**
- Stroke finding for kanji by laying a reference on the character: 0.924 and 0.917 mean overlap on two data sets, best earlier method 0.692 and 0.654. [arXiv 2307.04341](https://arxiv.org/abs/2307.04341) [R]
- Part data: [KanjiVG](https://raw.githubusercontent.com/KanjiVG/kanjivg/master/README.md) CC BY-SA 3.0; [makemeahanzi](https://raw.githubusercontent.com/skishore/makemeahanzi/master/COPYING) dictionary LGPL, drawings Arphic licence; [cjkvi-ids](https://raw.githubusercontent.com/cjkvi/cjkvi-ids/master/README.md) GPLv2 for most files. [R]

**Gaps.** No published method for finding jamo inside display lettering. Kanji parts were not tried here.

### 3.6 What do digitizing programs do with text in a picture?

**Takeaway.** Every document I read treats letters in a picture as shapes, or expects the user to type them again with an embroidery font. A search for text recognition in embroidery software found none. This function would be new. [I]

**Cited findings**
- *Wilcom EmbroideryStudio:* auto-digitizing will "attempt to classify image colors as fills or details". The page does not mention text. [Source](https://docs.wilcom.com/embroiderystudio/27/en/OnlineHelp/Automatic/automatic/automatic-10.htm) [R]
- *Wilcom, live text:* a CorelDRAW text object becomes embroidery lettering; then "change to a native embroidery font". To keep the exact look, "try converting to curves first and then to plain embroidery". [Source](https://docs.wilcom.com/embroiderystudio/27/en/OnlineHelp/Lettering/lettering_create/lettering_create-2.htm) [R]
- *BERNINA* (same family): text objects become lettering "if the text is not enveloped and does not have an outline", otherwise "Non-lettering". [Source](https://softwarehelp.bernina.com/en/MainHelp/PART_Lettering/special_lettering/special_lettering-3.htm) [R]
- *Wilcom's web service:* "uses AI to reduce colors, define objects, and choose stitch types"; it "removes tiny shapes as 'noise'"; "over 90% of commercial embroidery orders are simple logo-style designs". Nothing on reading text. [Source](https://help.wilcom.com/portal/en/kb/wilcom-international/embroidery-web-api/faqs/articles/unsuitable-image-uploads) [R]
- *Hatch:* of its ten [auto-digitizing tools](https://hatchembroidery.com/features/auto-digitizing) none reads text; the page mentions text once, as something to trace: the centre-line tool is "ideal for thin lines, text outlines, and decorative elements". Its hand-made fonts "will always stitch more cleanly than converted TrueType fonts". [FAQ](https://hatchembroidery.com/faq/features) [R]
- *Brother 刺しゅうPRO 11:* オートパンチ suits pictures with "色数が少なく、色のはっきりしたイラスト" (few, clear colours), p. 143. A search of the whole manual found no function that reads letters in a picture. [Manual](https://download.brother.com/welcome/doch102049/pro11im01ja.pdf) [R]
- *Advice from digitizers:* "Tracing a JPEG of text will almost always result in a closed-up, illegible mess"; "Always use pre-digitized embroidery fonts for small text"; trouble below 0.25 inch (6.4 mm). [Source](https://hoopingstation.com/blogs/articles/stop-trusting-auto-digitize-how-embird-studio-s-magic-wand-turns-logos-into-messy-stitches-and-what-to-do-instead) [R]

**Gaps.** Nothing found for Pulse and Floriani, and no online digitizer that says how it treats text. Melco's page was refused. Not finding a statement does not prove the function is missing.

### 3.7 Handing over, and not being sure

**Takeaway.** Section 2 and the three-way decision in section 1. Nothing published fits this case; the rule comes from the trial.

- *Which script?* The best PP-OCRv6 reading against the best Korean reading, each held against its own font drawings: Hangul right in 97.5, Latin 100, kana 98.8, kanji 100 % of words. By reader confidence alone 95, 92.5, 95 and 95 %. PP-OCRv6 turns Hangul into confident nonsense (도장 → 豆 at 0.90), so the Korean reader must always run too. [M]
- *Is it text at all?* On the patches 4 of 37 drawing groups were read with at least 0.95 confidence (米 0.998, 小 0.978). Confidence alone is not enough; a second reader or the shape check removes them. [M]

---

## 4. The trial in numbers [M]

### 4.1 Material
320 words: 20 per script × 4 layouts (straight, tilted 12-35°, arc with tops out, arc with tops in), 59 open fonts from heavy gothic to brush, 60 % plain, 21 % outlined, 10 % hollow, 9 % with shadow, randomly squeezed (0.82-1.15) and slanted, 720 px pictures. Plus the 15 real patches (30 lines, all Latin, all on rings), read only on this machine. Everything on 2 CPU threads.

### 4.2 Words exactly right / characters right, %

| Script (80 words each) | Whole picture, PP-OCRv6 | Straightened, PP-OCRv6 | Straightened, EasyOCR | Straightened, Tesseract |
|---|---|---|---|---|
| Latin | 61 / 74 | **98 / 99** | 65 / 87 | 71 / 83 |
| Kana | 31 / 37 | **91 / 97** | 71 / 83 | 52 / 70 |
| Kanji | 64 / 67 | **95 / 98** | 60 / 68 | 25 / 38 (jpn), 31 / 41 (chi_tra) |
| Hangul | 0 (not in its alphabet) | – | **69 / 85** | 60 / 77 |

By layout, straightened (straight, tilted, tops out, tops in): PP-OCRv6 100, 100, 92, 87; EasyOCR Hangul 75, 75, 65, 60; Tesseract Hangul 80, 75, 60, 25. Whole picture on arcs with tops out: Latin 20, kana 10, kanji 60.
PP-OCRv6 misses: か for が (at confidence 1.0), ニ for ン, パ for バ, 土 for 士 (at 1.0), 桑 for 柔, 帶 for 帯; mostly in striped, three-dimensional or very heavy fonts.

### 4.3 Real patches, 30 lines

| Way | Lines right |
|---|---|
| Whole picture, own finder and reader | 17 (top arcs 6 of 15, bottom arcs 11 of 15), and about 9 readings inside the drawings |
| Whole ring rolled out, same engine | 29 |
| Shapes grouped, rolled out, reader | **30**, confidence 0.995-1.0, 0.4-1.2 s a patch |

After dropping the ornament, mean likeness of the 30 lines was 0.917-0.976 and 201 of 219 letters matched their own character first. This is an easy set: one brand's lettering, rings centred on the badge. It does not show that other patches will do as well.

### 4.4 One character against drawings of all characters, its own font family left out

| Script | Characters, fonts | First | Among first five | Turned 5° | Slanted 0.15 | Squeezed 0.75 | Middle font |
|---|---|---|---|---|---|---|---|
| Latin | 65, 99 | 95.7 | 99.1 | 95.0 | 92.2 | 94.4 | 98.5 |
| Kana | 168, 40 | 95.6 | 99.7 | 94.7 | 94.1 | 94.6 | 97.0 |
| Hangul | 2,350, 40 | 82.1 | 94.2 | 74.2 | 69.6 | 76.5 | 91.7 |
| Kanji | 6,356, 34 | 95.5 | 97.1 | 93.2 | 93.2 | 94.5 | 99.3 |

It fails on faces built of lines or solids (Moirai One 7 %, Rampart One 3 %) and is weak on rough brush Hangul (East Sea Dokdo 36, Dokdo 53 %).

### 4.5 Shapes given to the right character (text known)
Overlap of at least 0.9 / 0.7: Hangul 95.7 / 97.9, Latin 86.1 / 93.7 (joined script fonts), kana 99.3 / 100, kanji 95.1 / 98.9 % of characters.

### 4.6 Reader and shape check together
- Hangul words: EasyOCR 69 %. Picking between EasyOCR and Tesseract by likeness 78 % (characters 89). Picking among the readings of all candidate lines 80 % (92). A right reading was among them in 86 %.
- Shapes alone, without a reader: 45 (Hangul), 36 (Latin), 68 (kana), 66 % (kanji) of words.
- Letting the shapes overrule PP-OCRv6 when another character fits better by 0.05: Latin 98 → 69, kana 91 → 89, kanji 95 → 91 %.
- As a flag for wrong Hangul characters it is good: it separates right from wrong with an area under the curve of 0.957 (391 right, 60 wrong). The other scripts had 1 to 5 wrong characters, too few to judge.

### 4.7 How far "sure" can be trusted

| Rule | Hangul | Latin | Kana | Kanji | Wrong | Patch lines taken | Drawings taken |
|---|---|---|---|---|---|---|---|
| Reader ≥ 0.95 | 62 % | 98 % | 89 % | 94 % | 9 of 274 | 30 of 30 | 4 of 37 |
| Two readers agree, and ≥ 0.95 or shapes fit (**recommended**) | 49 % | 81 % | 72 % | 64 % | **0 of 213** | 29 of 30 | **0 of 37** |
| That, or from 3 characters one reader ≥ 0.95 and shapes fit | 59 % | 86 % | 89 % | 75 % | 3 of 247 | 29 of 30 | 0 of 37 |

It also holds for words of one or two characters (도장, 初心, 福): two readers agreed on 57 of 90, none wrong.

### 4.8 Limits
Rendered fonts, not drawn lettering. The same 20 words per script return in four layouts, so the 80 are not independent. In the rendered words the letters' colour was known and nothing else had it; grouping was tested only on the patches. No photographs, no warped or wavy text, no vertical text, no mixed scripts within a word. The thresholds were set on the same data they are reported on. The project's own Latin matcher (`tools/letters.py`) was not measured on this set; it could serve as one more check for Latin.

---

## 5. Refused or not found
- **Refused by this session's network rules:** huggingface.co, unpkg.com, cdn.jsdelivr.net, fonts.google.com, paddleocr.bj.bcebos.com (named in the task); also www.modelscope.cn, paddle-model-ecology.bj.bcebos.com, download.pytorch.org, www.paddleocr.ai, webdev.apsipa.org, core.uit.edu.vn, service.tib.eu, www.melco-service.com. PaddleOCR's documents were read from its official GitHub files instead.
- **Not read for that reason:** the 2025 study of picture-language models on artistic text ([APSIPA 2025](https://webdev.apsipa.org/proceedings/2025/papers/APSIPA2025_P399.pdf)); the ATTW and TextLogo3K pages.
- **Not found:** accuracy on Korean or Japanese display lettering; a logo reading benchmark with scores; text recognition in any embroidery program; a statement on the licence of EasyOCR's weights; a licence for the original DBNet code.

## 6. Files and changes
- Trial folder: `/tmp/claude-0/s/364799766322/scratchpad/ocr_trial/` with `scripts/`, `data/`, `fonts/`, `out/`. Useful as a start: `scripts/lines.py` (candidate lines, rolling out, hollow letters), `patches.py` (grouping), `readers.py`, `cells.py`, `match.py`, `fuse2.py` (uprighting, likeness), `jamo.py`, `patch_final.py`. Trial code, not reviewed. The folder is temporary.
- Installed system-wide with apt: Tesseract 5.3.4 with Korean, Japanese, Chinese and English data.
- No picture left this machine. No other project file was changed; nothing was committed.
