# Decision tables from the collected cases and from real machine files: which way (W1-W9) is used for which grain, and a decision tree a program can run

**Date:** 2026-12-29 (UTC). **Kind of study:** data study on evidence the project already holds; no new web pages were read.

**What was read and how**

- `[P]` Three case files of sewn pieces that earlier viewers of this project saw in photographs or software previews: `grain_cases.json` (396 zones on 137 pages; called **A** below), `cases_animals_water.json` (141 pieces, 301 parts; **B1**) and `cases_flowers_leaves.json` (117 pieces, 206 petal or leaf records; **B2**). Together **903 zones** (one zone = one thing with a grain in one sewn piece). I did not look at the photographs again. I read the fields and the note of every record of A and of B1 and gave each zone one way: by rule (`01_unify.py`) and, where the rule misread the record, by hand (`overrides.py`: 427 of 903 zones; all 301 parts of B1). B2 is coded by rule only and was spot-checked.
- `[F]` 507 paths of machine files that lie in the scratchpad (public files, most from code repositories; quality unknown): 451 could be read, 357 designs after removing copies, 85 of them with a bird, fish, plant, animal, figure or water. Measured with my script `04_layers.py`, which stands on the project's own column finder `stitchsat.py`; 18 files were also looked at as pictures.
- `[M]` my own counts, tables and measurements on the four test paintings; `[?]` inference.
- Every table can be made again: scripts in `/tmp/claude-0/s/364799766322/scratchpad/objects/decision_tables_from_cases/scripts/` (`01_unify.py`, `overrides.py`, `02_crosstab.py`, `03_layer_tables.py`, `04_layers.py`, `05_separate.py`, `06_keynumbers.py`, `07_paint_crops.py`, `09_tree_support.py`, `08_build_note.py`); the unified zone table is the data file next to this note (`decision_tables_from_cases.json`).

**What the data cannot show (valid for every number below)**

1. Each case file was judged by ONE viewer from photographs or previews. 288 of the 903 zones are software previews or renderings (A 202, B 86), not thread.
2. The marks 1-5 exist only in B1 and B2 and are one person's judgement of "looks alive". File A has no mark.
3. One studio (E-Shishu Kobo, Japan) supplies 255 of the 767 machine zones, Embroidery Legacy 108, Ignition Drawing 66. Where it matters the tables are repeated without the first.
4. The same piece can be in A and in B: 34 pages occur in both (166 A zones, 119 B zones). A and B are therefore shown side by side and are not independent samples.
5. Nothing here is a random sample. A was collected to study "line or grain", B to study pieces that look alive. A share says what occurs in THESE collections, not in the trade.
6. The intervals in brackets are 95 % Wilson intervals of a share. They only cover the chance of drawing; they do not cover points 1-5.
7. The public machine files are of unknown quality (many are hobby or automatic work). They are kept in their own section and are never added to the tables of professional work.

## Short answer

1. `[M]` **The choice is two decisions that depend on different things.** (a) *Is a thread line sewn between the pieces?* This follows the artwork: where the artwork draws lines between the pieces, 104 of 137 zones (76 %, 68-82) keep a thread line; where it draws none, 6 of 42 (14 %) get one. Pen drawings and cartoons keep the line in 83-85 %, Japanese-print styles in 55 % (11 of 20), logos in 45 % (5 of 11). Piece width, family, design size, cloth and maker say nothing about it (50-58 % right against 55 % by guessing). (b) *Does each piece get its own stitched body, or do the pieces share one fill?* This follows what the thing is: long feathers 58-67 %, petals 74 %, leaves 75 %, foam 60-73 % own body; small feathers and down 7-19 %, scales 18-19 %, fins 14-17 %, fur 5-7 % (machine work). The family alone is right in 73 % of zones of makers it has not seen (54 % by guessing).
2. `[M]` **There is no sharp width at which "satin per piece" gives way to "fill with lines".** Both occur from 1.5 mm to 15 mm (W2: 1.75-24 mm, median 5.5; W1 cells: 1.15-14.5 mm, median 4.5). The best single cut (2.5 mm) is right in 61 % against 55 %. What width does decide is the STITCH of an own body: satin in 68 of 81 own-body zones of 1.5-8 mm (84 %), in 4 of 12 at 8-15 mm, in 0 of 7 above 15 mm.
3. `[M]` **The wider the piece, the more often its line is kept**: among zones with an own body per piece the line is sewn in 16 % at 1.5-3 mm, 34 % at 3-5 mm, 50 % at 5-8 mm, 69 % at 8-15 mm. Narrow satins are parted by bare cloth or a plate instead (17 of 27 lineless ones at 1.5-3 mm).
4. `[M]` **A plate in the line colour (W5) is rare: 16 of 903 zones**, 10 of them from one US studio for team logos and mascots with bold black lines. In Japanese-print styles it occurs once in 135 zones. A LIGHT plate under dark pieces occurs once. For a light line between dark pieces makers put a light satin or run ON TOP of the dark fill.
5. `[M]` **A void (W4) is the common lineless way for small pieces**: 61 of 767 machine zones, median piece width 2.9 mm (quartiles 2.0-4.1), 48 % of lineless own-body zones on dark or coloured cloth against 38 % on light cloth (intervals overlap).
6. `[M]` **The marks do not prefer a way.** Flat pieces in B machine: W1 3.7, W2 4.0, W3 3.5, W6 3.9. What goes with high marks is the number of thread tones in a piece (1 tone 3.4; 2 tones 3.8; 3 or more 4.1) and not dropping the pieces (W8: 2.5). The lowest-marked feather pieces use the same ways as the best ones, but with an even-width line and one direction for all.
7. `[M]` **Line colour follows style and thing**: dark in 82-83 % of pen and cartoon zones, in 2 of 15 botanical ones; petals get an own-colour or light line more often than a dark one (48 of 75); waves get a light line (13 of 22).
8. `[F]` **Public machine files (unknown quality)**: 357 designs measured (85 with a bird, fish, plant, animal, figure or water). Between neighbouring narrow satins of one colour the border is touching for 66-72 % of its length, bare cloth for 14-20 %, a line on top for 6-7 %, a fill showing from below for 3-4 % (and that is mostly lettering): the plate is all but absent. Cloth between pieces goes with near-parallel pieces (32 % of groups under 15 degrees, 3 % at 45 degrees and more). Satin pieces are narrow (quartiles 1.6-2.7 mm); from about 4 mm cells between lines on a shared fill are commoner.
9. `[?]` **Tree** (section 4): first the body from the arrangement and width of the pieces, then the line from the artwork, the style and the width, then (only for lineless own bodies) touch, void or plate. Applied by hand (section 5) it gives for the crane: coverts and small body feathers W1 (one cream fill per area, navy scallop lines on top; the strongest branch, and the owner's own reading of the neck); flight feathers one satin per feather, with a tapering part line (W2) or, if the lines may go, touching and raised (W3); tail plumes two satin halves per plume with the contour on top; navy feather bands and wave stripes with the cream line sewn ON TOP of the navy. Both koi: scales and fins as shared fills with the net and the rays on top. Peony and camellia: a fill per petal and leaf, light lines on top.
10. `[M]` **What the data cannot decide**: whether the drawn contour lines stay on own bodies of 3-6 mm in a print-like picture. The Japanese studio that supplies most print-style cases leaves its own satins lineless (line in 3 of 25 own-body zones), the other makers of the style add a line (15 of 21), pen and cartoon work keeps lines (83 of 98), and the marks of long feathers do not separate the three builds (W1 3.7, W2 3.5, W3 3.9). That is a question for the customer. Rope, cloud-shaped foam and hairlines inside a piece have no cases at all.

## 0. How the fields were mapped onto the ways

### Takeaway

Every zone got two codes read from the record: the **body** (does each piece have its own stitched object, or do the pieces share one fill, or is nothing filled) and the **border** (what lies between two neighbouring pieces). The way follows from the pair. One way had to be added: **W9, lines only** (nothing is filled; close to W1 without the fill).

### Cited findings

| Way | Body | Border between pieces | Read from (A) | Read from (B1) | Read from (B2) |
|---|---|---|---|---|---|
| W1 lines on a shared fill | one fill or one field of strokes for several pieces | thread line (run or narrow satin) on top | `pieces`, `stitch`, `line_between_pieces_sewn` = yes or partly | `fine_lines` sewn as run, satin or couched thread on a part whose `stitch_dir` is one angle for the area | (does not occur: the file describes one petal or leaf) |
| W2 own body per piece + line | one satin or one fill per piece | thread line on top or beside | the same, `pieces` = "one ... per ..." | the same on a part whose direction is given per piece | `outline` = dark, own colour, light or gold |
| W3 own body, no line, pieces touch | one satin or fill per piece | nothing: angle, relief, tone step, raised edge | `separated_by` begins with angle, relief, edge, shade or colour | no fine line between pieces, direction per piece, 1-2 threads | no outline, 1-2 threads, or only a rim in another tone |
| W4 void | one satin or fill per piece | strip of bare cloth | `separated_by` begins with gap | `fine_lines` "open cloth" between pieces | outline text names a cloth line or gaps |
| W5 plate | pieces on a fill in the LINE colour | the plate shows between them | `sewn_line_colour` = dark plate showing; notes | notes ("on a black patch", "navy fill first, bars on top") | - |
| W5g (my addition) | pieces on the fill of ANOTHER thing (sky, body) | that fill shows between them | notes | - | - |
| W6 shared fill with shading | one fill or strokes | nothing: tones, turning rows | no line, body not per piece | no fine line between pieces, 2 or more threads, ragged or layered joins | no outline, 3 or more threads or ragged join |
| W7 pattern | one fill | pieces are formed by needle points or split lines | `separated_by` begins with split | `fine_lines` "needle line" | - |
| W8 left out or merged | one flat fill | pieces not shown | notes | notes ("no feather borders", "cartoon") | - |
| W9 lines only (new) | nothing filled | the line is all there is | `pieces` = lines only | runs on bare cloth, lace, couched lines | - |

- `[M]` Counts: A 396 zones, B1 301, B2 206. Set by hand: A 126, B1 301, B2 0. Six zones could not be coded (W?).
- `[M]` "Own body" below means W2-W5; "line sewn" means W1, W2 or W9. For B2 the question "own body or shared fill" cannot be asked (one record = one petal), so petals and leaves are counted from A only for that question.
- `[M]` In B1 a shaft, a rib or a vein INSIDE a piece does not make the zone W1 or W2; only a line BETWEEN pieces does. Veins and shafts are kept as their own field.

### Gaps

The width field of A is free text. In about 60 records it gives a line width, a stitch length or the width of a whole field; those were corrected by hand or taken out (`overrides.PW`), which leaves 186 machine zones with a usable piece width (A 160, B1 26). B2 has no piece widths.

## 1. Cross-tables: where does the way change?

### Takeaway

The way changes with the **family** (own body or shared fill) and with the **artwork** (line or no line), hardly with the piece width, the design size, the cloth or the class of maker. Width decides three smaller things: satin or fill inside an own body (cut near 8 mm), whether the line of an own body is kept (rises from 16 % to 69 %), and whether lineless pieces are parted by cloth (below about 2.5 mm).

### Cited findings

**T1 Way by group of data**

| | W1 | W2 | W3 | W4 | W5 | W5g | W6 | W7 | W8 | W9 | W? | n |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | 86 | 59 | 54 | 52 | 12 | 3 | 57 | 15 | 23 | 32 | 3 | 396 |
| Bm | 59 | 79 | 50 | 9 | 4 | . | 134 | 2 | 11 | 20 | 3 | 371 |
| Bh | 6 | 42 | 33 | 6 | . | . | 34 | 1 | . | 14 | . | 136 |
| all | 151 | 180 | 137 | 67 | 16 | 3 | 225 | 18 | 34 | 66 | 6 | 903 |

**T2 Family by way: A (machine, file 1)**

| | W1 | W2 | W3 | W4 | W5 | W5g | W6 | W7 | W8 | W9 | W? | n |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| long_feathers | 8 | 3 | 7 | 6 | 2 | . | 1 | . | 1 | 3 | . | 31 |
| small_feathers_down | 7 | . | . | 1 | 1 | . | 13 | . | 5 | . | . | 27 |
| scales | 7 | 1 | 2 | . | . | . | 1 | 3 | 1 | 1 | 2 | 18 |
| fins | 5 | 1 | 1 | . | . | . | 2 | 1 | . | 2 | . | 12 |
| petals | 5 | 17 | 18 | 16 | 1 | . | 4 | . | 3 | 6 | 1 | 71 |
| leaves | 5 | 23 | 13 | 21 | 3 | 1 | 3 | 4 | 1 | 7 | . | 81 |
| hair | 17 | 4 | 3 | 1 | 1 | . | 5 | 1 | 8 | 4 | . | 44 |
| fur | 11 | . | 1 | . | 1 | . | 18 | 2 | 2 | 2 | . | 37 |
| flames | . | 2 | 1 | 2 | . | . | 1 | . | . | . | . | 6 |
| rope | . | . | 1 | . | . | . | . | 2 | . | . | . | 3 |
| waves | 6 | 3 | 1 | 2 | . | . | 2 | . | . | 3 | . | 17 |
| foam | 2 | . | 3 | . | . | . | . | . | . | . | . | 5 |
| clouds_smoke | 2 | 1 | 1 | 3 | . | 2 | 3 | . | 1 | . | . | 13 |
| folds | 6 | 3 | 2 | . | 1 | . | 2 | 1 | 1 | 2 | . | 18 |
| wood | 2 | . | . | . | 1 | . | 2 | . | . | 2 | . | 7 |
| insect_wings | 3 | 1 | . | . | 1 | . | . | . | . | . | . | 5 |
| other | . | . | . | . | . | . | . | 1 | . | . | . | 1 |
| all | 86 | 59 | 54 | 52 | 12 | 3 | 57 | 15 | 23 | 32 | 3 | 396 |

**T2 Family by way: Bm (machine, files 2 and 3)**

| | W1 | W2 | W3 | W4 | W5 | W6 | W7 | W8 | W9 | W? | n |
|---|---|---|---|---|---|---|---|---|---|---|---|
| long_feathers | 6 | 8 | 8 | 1 | 1 | . | . | 1 | 2 | 2 | 29 |
| small_feathers_down | 11 | 1 | 4 | 1 | 2 | 19 | . | 5 | . | . | 43 |
| scales | 19 | 6 | 1 | . | . | 6 | 2 | 2 | 2 | 1 | 39 |
| fins | 6 | . | 2 | . | . | 4 | . | . | 2 | . | 14 |
| petals | . | 35 | 7 | 4 | . | 29 | . | . | . | . | 75 |
| leaves | . | 21 | 15 | . | . | 27 | . | . | . | . | 63 |
| hair | 3 | 2 | 4 | 1 | . | . | . | . | 4 | . | 14 |
| fur | 4 | . | 2 | . | 1 | 33 | . | 1 | 1 | . | 42 |
| flames | . | 1 | . | . | . | 1 | . | . | . | . | 2 |
| waves | 6 | 2 | 1 | 1 | . | 4 | . | 1 | 4 | . | 19 |
| foam | 2 | 2 | 6 | . | . | . | . | . | 1 | . | 11 |
| clouds_smoke | . | . | . | 1 | . | 5 | . | . | 3 | . | 9 |
| other | 2 | 1 | . | . | . | 6 | . | 1 | 1 | . | 11 |
| all | 59 | 79 | 50 | 9 | 4 | 134 | 2 | 11 | 20 | 3 | 371 |

**T2 Family by way: Bh (hand and hand-guided)**

| | W1 | W2 | W3 | W4 | W6 | W7 | W9 | n |
|---|---|---|---|---|---|---|---|---|
| long_feathers | . | 3 | 6 | 1 | 2 | . | 1 | 13 |
| small_feathers_down | 1 | 1 | 2 | . | 5 | . | . | 9 |
| scales | 2 | 1 | 2 | . | 2 | 1 | 1 | 9 |
| fins | 1 | . | . | . | . | . | 1 | 2 |
| petals | . | 18 | 4 | 5 | 9 | . | . | 36 |
| leaves | . | 10 | 13 | . | 9 | . | . | 32 |
| hair | 1 | . | . | . | 1 | . | 4 | 6 |
| fur | . | . | . | . | 3 | . | . | 3 |
| waves | . | 5 | 2 | . | . | . | 5 | 12 |
| foam | . | 1 | 2 | . | . | . | 1 | 4 |
| clouds_smoke | . | 3 | 2 | . | 3 | . | 1 | 9 |
| other | 1 | . | . | . | . | . | . | 1 |
| all | 6 | 42 | 33 | 6 | 34 | 1 | 14 | 136 |

**Rules read from these tables** (IF ... THEN ... WHY - sources - numbers):

- **C1** `[M]` IF the things are fur THEN one field of strokes in tones without lines (W6), not a body per tuft. WHY tufts are too many and too fine. - A 18 of 37 W6 and 11 W1; B machine 33 of 42 W6; own body 2 of 37 and 3 of 42 (5-7 %). Contradicting: `ig_tiger` (W5: satin per tuft on a black plate), `IG-TIGER-LOGO`, `ek_white_tiger` stripes.
- **C2** `[M]` IF the things are small feathers or down THEN a shared fill: W6 without lines (A 13 of 27, B machine 19 of 43) or W1 where the artwork draws them (7 and 11). Own body per feather only 2 of 27 and 8 of 43 (7-19 %). Contradicting: `EK-CRANES` coverts and `EK-PHOENIX-CORAL` (one thread, own satins 1.0-1.3 mm), `UK-EAGLE-MS` shoulder, `EK-ROOSTERS` saddle feathers 0.55-1.0 mm as free satins, `X55-2050` (white C-shaped satins on black, preview).
- **C3** `[M]` IF the things are scales THEN one fill for the body with the net on top (W1): A 7 of 18, B machine 19 of 39; own body 18-19 %. The pieces with mark 5 do it differently: `EL-KOI` shades each red scale (W2) and sews the dark scales as a dark fill with a light rim satin (W1, light line); `IG-YINYANG` raises each scale as its own satin of 3.1-4.5 x 5-6.8 mm in one thread (W3).
- **C4** `[M]` IF the things are long feathers THEN an own body per feather in 58 % (A, 18 of 31), 67 % (B machine, 18 of 27) and 77 % (hand, 10 of 13). With line W2 (A 3, B 8), without W3 (7 and 8) or W4 (6 and 1); shared fill with lines W1 (8 and 6). Every way occurs between 1.5 and 8 mm (table T3 below; per family in `out/tables.md`, T3f).
- **C5** `[M]` IF the things are petals or leaves THEN an own body (A: petals 52 of 70, leaves 61 of 81). Petals: line 28 of 70 (A) and 35 of 75 (B machine); leaves: 35 of 81 and 21 of 63. Lineless leaves are parted by cloth more often than petals (A: W4 21 against W3 13; petals 16 against 18).
- **C6** `[M]` IF the things are hair THEN in cartoons one fill with strand lines (A 17 of 44 W1) or the hair as a plain patch (8 W8); locks drawn as ribbons become own satins (`it_pegasus_mane` 3-5 mm, `ek_fire_dragon_mane`, `UK-COLOREEL-DRAGON` 2.5-3.5 mm wide and 30-60 mm long with a light contour, mark 5, `EK-SHISHI` with slits of navy cloth, mark 5).
- **C7** `[M]` IF the things are waves THEN a fill with lines on top (W1: A 6 of 17, B machine 6 of 19) or lines only on the cloth (W9: 3 and 4); the line is light in 13 of 22 line zones. Hand work sews a satin per band with a pale cord between (W2 5 of 12: `KR-ROBE-WAVES`, `KR-BADGE-2CRANES`, `KR-SPOONCASE`, `KR-PILLOW-RED`).
- **C8** `[M]` IF the things are foam claws or curls THEN one raised satin per claw without a line (W3: A 3 of 5, B machine 6 of 11; `EK-GREATWAVE260` thread band 1.35-1.75 mm, `bl_greatwave98` 0.9-1.4 mm wide and 3-5 mm long).

**Width of one piece** (machine zones with a usable width; mm at sewing size):

**T3 Width of one piece (mm) by way: machine, flat pieces**

| | W1 | W2 | W3 | W4 | W5 | W5g | W6 | W7 | W8 | W? | n |
|---|---|---|---|---|---|---|---|---|---|---|---|
| <1.5 | . | . | 1 | 3 | . | 1 | 2 | 1 | . | . | 8 |
| 1.5-3 | 4 | 5 | 7 | 11 | 2 | . | . | . | . | 1 | 30 |
| 3-5 | 11 | 12 | 11 | 8 | 2 | . | 1 | . | 1 | 1 | 47 |
| 5-8 | 7 | 10 | 5 | 4 | . | . | 1 | 1 | 2 | . | 30 |
| 8-15 | 4 | 7 | 3 | 1 | . | . | 2 | 1 | . | . | 18 |
| 15+ | . | 5 | 1 | 1 | . | . | 1 | 1 | 2 | . | 11 |
| all | 26 | 39 | 28 | 28 | 4 | 1 | 7 | 4 | 5 | 2 | 144 |

**T4 Transitions by width (machine, all families but "other")**

| width of one piece mm | own stitched body per piece (W2-W5) among all with a width | own body among those WITH a sewn line (W2 of W1+W2) | line sewn among those with an own body (W2 of W2-W5) | void or plate among own body without line (W4, W5 of W3-W5) |
|---|---|---|---|---|
| <1.5 | 6/11 = 55 % (28-79) | 0/1 = 0 % (0-79) | 0/6 = 0 % (0-39) | 4/6 = 67 % (30-90) |
| 1.5-3 | 32/39 = 82 % (67-91) | 5/11 = 45 % (21-72) | 5/32 = 16 % (7-32) | 17/27 = 63 % (44-78) |
| 3-5 | 41/59 = 69 % (57-80) | 14/27 = 52 % (34-69) | 14/41 = 34 % (22-49) | 11/27 = 41 % (25-59) |
| 5-8 | 22/37 = 59 % (43-74) | 11/21 = 52 % (32-72) | 11/22 = 50 % (31-69) | 6/11 = 55 % (28-79) |
| 8-15 | 13/25 = 52 % (33-70) | 9/15 = 60 % (36-80) | 9/13 = 69 % (42-87) | 1/4 = 25 % (5-70) |
| 15+ | 7/12 = 58 % (32-81) | 5/5 = 100 % (57-100) | 5/7 = 71 % (36-92) | 1/2 = 50 % (9-91) |

- **C9** `[M]` IF a piece gets its own body THEN satin up to about 8 mm and a fill above. - A, own-body zones: satin 23 of 26 at 1.5-3 mm, 30 of 34 at 3-5 mm, 15 of 21 at 5-8 mm, 4 of 12 at 8-15 mm, 0 of 7 above 15 mm. The four satins above 8 mm are pieces split into two halves (`es_daisy_petals` 8-9 mm = 4 mm per half, `ek_hydrangea_leaf` 10-12 mm per half with open rows) or mixed sets (`ek_cherry_petals` 6-12 mm, `bt_hf_plum` 5-20 mm).
- **C10** `[M]` IF a piece has its own body THEN keep its line the more often the wider it is: 5 of 32 at 1.5-3 mm (16 %, 7-32), 14 of 41 at 3-5 mm (34 %), 11 of 22 at 5-8 mm (50 %), 9 of 13 at 8-15 mm (69 %), 5 of 7 above. WHY (inference) a sewn line is 0.6-1.1 mm wide and eats a third of a 3 mm satin (`es_sunflower_petals`: "hairlines grew to about 1 mm and eat a quarter of the 4 mm petals, but were kept"). Best single cut 7 mm: right in 73 % against 64 %.
- **C11** `[M]` IF pieces have own bodies and no line THEN bare cloth or a plate between them below about 2.5 mm (16 of 23) and touching above (30 of 54 touch). Median width W4 2.9 mm (quartiles 2.0-4.1, n = 33), W3 3.5 mm (2.5-4.7, n = 37).
- **C12** `[M]` Smallest separate satins on record: 0.55-1.0 mm (`EK-ROOSTERS` saddle feathers, 15-20 mm long, ends free on the cloth), 0.8-1.6 mm (`EL-CRANE-GOLD` primaries), 0.9-1.4 mm (`bl_greatwave98` claws), 1.0-1.3 mm (`EK-PHOENIX-CORAL` secondaries). Below about 1 mm the records show lines (W9) or merged pieces (W8), never bodies.
- **C13** `[M]` Contradicting a width rule in both directions: lines on one fill at 1-3 mm (`bt_hf_crane`, `pf_bluebird_wing`) and at 5-8 mm (`es_greenowl_feathers`: "feathers of 5-8 mm each are drawn with lines on one single fill"); own satin plus line at 1.5-3 mm (`bt_hf_yellowwing`, `bt_hf_bamboo` halves 1.5-2 mm) and at 8-9 mm (`es_daisy_petals`). The same maker and the same bird with both answers: `pf_phoenix_wing` (W1, bands 4-7 mm) and `pf_phoenix_tail` (W4, 2.9 mm).

**Design size, style, maker, cloth**

- **C14** `[M]` The design size moves the shares only slowly: among flat pieces lineless own bodies (W3, W4) fall from 27 of 80 below 80 mm to 6 of 62 above 300 mm, and shading (W6) rises from 11 of 80 to 29 of 62. Large designs are mostly previews of pattern shops (55xiu, 318-1244 mm), so size and source cannot be told apart here.
- **C15** `[M]` Pieces are left out (W8, 34 zones) in small designs: all 13 A cases with a known size are 25-96 mm on the longest side. In B the left-out zones carry the lowest marks (mean 2.5, n = 8 for flat pieces; `EL-EGRET-ORD` 1, `EL-DOLPHIN-ORD` 1).

**T11 Lines in the artwork by way: A, artwork seen**

| | W1 | W2 | W3 | W4 | W5 | W5g | W6 | W7 | W8 | W9 | n |
|---|---|---|---|---|---|---|---|---|---|---|---|
| all edges | 51 | 33 | 5 | 6 | 6 | . | 2 | 3 | 5 | 11 | 122 |
| inner lines | 5 | 1 | 1 | 1 | 1 | . | 1 | 2 | . | 3 | 15 |
| silhouette | 2 | 1 | 2 | . | 2 | . | 1 | . | 4 | . | 12 |
| none | 3 | 2 | 6 | 6 | 1 | 2 | 15 | 1 | 5 | 1 | 42 |
| all | 61 | 37 | 14 | 13 | 10 | 2 | 19 | 6 | 14 | 15 | 191 |

**T11b Style by way: A, artwork seen and lines drawn between the pieces**

| | W1 | W2 | W3 | W4 | W5 | W6 | W7 | W8 | W9 | n |
|---|---|---|---|---|---|---|---|---|---|---|
| asian_print | 8 | . | 3 | 3 | . | 1 | 1 | 1 | 3 | 20 |
| cartoon_mascot | 15 | 7 | 1 | . | 1 | . | . | 3 | 3 | 30 |
| emblem_logo | 2 | 3 | 1 | . | 4 | . | 1 | . | . | 11 |
| flat_graphic | . | 1 | . | . | 1 | 1 | . | . | . | 3 |
| pen_line_art | 29 | 21 | 1 | 4 | 1 | 1 | 2 | 1 | 8 | 68 |
| photo_painting | 1 | 2 | . | . | . | . | 1 | . | . | 4 |
| realistic_botanical | 1 | . | . | . | . | . | . | . | . | 1 |
| all | 56 | 34 | 6 | 7 | 7 | 3 | 5 | 5 | 14 | 137 |

- **C16** `[M]` IF the artwork draws lines between the pieces THEN a thread line is sewn in 104 of 137 zones (76 %, 68-82; without E-Shishu Kobo 32 of 43 = 74 %). By style: pen drawing 58 of 68 (85 %), cartoon 25 of 30 (83 %), Japanese print 11 of 20 (55 %, 34-74), logo 5 of 11 (45 %). IF it draws none THEN a line is added in 6 of 42 (14 %; `es_amabie_flat_hair`, `bt_butterfly`, `ms_line_flower`, `bt_em_carousel_mane`, `it_horse_trace`, `bt_timmy_skirt`).
- **C17** `[M]` Where the drawn line is NOT sewn, what takes its place depends on the style: in prints own satins that touch or cloth (`ek_greatwave_foam`, `ek_kiku_thick`, `ek_kiku_spider`, `bl_eel_weed`, `bl_greatwave98`, `g_matoi_leaves`); in logos a plate (`ig_bandit_scarf`, `ig_panda_laurel`, `ig2_fuego_stalks`, `ig2_owl_face`); in pen drawings cloth between small satins (`bt_hf_wisteria_buds` 1.5-2.5 mm, `bt_hf_riceblade` 1-4 mm, `bt_hf_pine`, `bt_hf_tail`) while the animals of the same card series keep their lines (`bt_hf_crane`, `bt_hf_cuckoo`, `bt_hf_warbler`).
- **C18** `[M]` The weight of the drawn line changes little: hairlines are sewn in 20 of 28 zones (W1, W2, W9), thin lines in 58 of 74; bold lines become a plate in 3 of 9.

- **C19** `[M]` Makers differ, but each larger maker uses several ways. E-Shishu Kobo: flat pieces with line ways 55, lineless own bodies 36, lineless shared fills 16. Ignition Drawing 6, 12, 7 and 10 of the 16 plates. Embroidery Legacy almost never leaves pieces lineless with own bodies (W3 and W4: 5 of 108) and shades instead (W6 36, W1 28, W2 27). The class of maker (studio, pattern shop, hobby) tells the way no better than guessing (section 3).

- **C20** `[M]` Cloth: on dark or coloured cloth lineless pieces are parted by cloth in 15 of 31 zones (48 %, 32-65), on light cloth in 19 of 50 (38 %, 26-52). The difference is inside the intervals. A sewn line is light in 7 of 21 zones on dark cloth against 4 of 50 on light cloth. Cloth is unknown for 161 of 396 A zones and for all of B.

**Marks (B files only, one viewer)**

**T9b Mean mark by way and family group (B machine; n in brackets)**

| | W1 | W2 | W3 | W4 | W5 | W5g | W6 | W7 | W8 | W9 |
|---|---|---|---|---|---|---|---|---|---|---|
| flat pieces | 3.7 (42) | 4.0 (71) | 3.5 (37) | 3.7 (6) | 3.3 (3) | . | 3.9 (85) | 4.0 (2) | 2.5 (8) | 3.7 (6) |
| strands | 3.6 (7) | 4.7 (3) | 3.5 (6) | 5.0 (1) | 3.0 (1) | . | 4.0 (34) | . | 2.0 (1) | 4.2 (5) |
| bands | 3.9 (8) | 4.0 (4) | 3.6 (7) | 3.0 (2) | . | . | 3.8 (9) | . | 1.0 (1) | 4.4 (8) |

- **C21** `[M]` No way is marked clearly higher: flat pieces W1 3.7 (n = 42), W2 4.0 (71), W3 3.5 (37), W6 3.9 (85). Only W8 is clearly lower (2.5, n = 8).
- **C22** `[M]` Thread tones in one piece go with the mark: 1 tone 3.39 (n = 115; ways mostly W3 36, W1 18, W9 17, W2 16), 2 tones 3.79 (n = 87), 3 or more 4.11 (n = 169; ways W6 92, W2 48, W1 25). The viewer judged "alive", so this is partly built into the mark.
- **C23** `[M]` Petals without any line and without shading are the lowest group among flowers (W3 2.9, n = 7), petals with a line 4.0 (n = 35), shaded without line 4.0 (n = 29).
- **C24** `[P]` Low and high marks inside one way, long feathers: `EL-CRANE-ORD` (mark 2): one angle over the wing, even line 0.6-0.8 mm every 3-4 mm; `EL-EAGLE-ORD` (mark 2): padded satin per feather with an even outline 0.8-0.9 mm; against `EL-OK9-SWALLOW` (mark 5): fill slanted 20-30 degrees to each feather axis, three tones, line 0.8-1.1 mm tapering to 0.3 mm at both ends; `EL-OK1-CRANE` (mark 4): charcoal line only on the leading edge and tip of each white primary, 1.0-1.1 mm tapering to 0.4 mm, bare cloth between the tips; `EL-PARROT` (mark 5): herringbone 25-35 degrees to the shaft. The way is the same (W1 or W2); the line (even against tapering and partial), the direction (one for all against one per feather) and the tones differ.

**Colour of the sewn line**

**T10 Colour of the sewn line by family (W1 and W2, all groups)**

| | dark | own | light | unknown | n |
|---|---|---|---|---|---|
| long_feathers | 20 | 2 | 6 | . | 28 |
| small_feathers_down | 13 | 3 | 4 | . | 21 |
| scales | 20 | 6 | 10 | . | 36 |
| fins | 8 | . | 5 | . | 13 |
| petals | 27 | 29 | 19 | . | 75 |
| leaves | 32 | 15 | 8 | . | 59 |
| hair | 21 | 3 | 1 | 2 | 27 |
| fur | 14 | 1 | . | . | 15 |
| flames | 2 | . | 1 | . | 3 |
| waves | 4 | 4 | 13 | . | 22 |
| foam | 5 | 2 | . | . | 7 |
| clouds_smoke | 2 | 1 | 3 | . | 6 |
| folds | 4 | 4 | 1 | . | 9 |
| wood | 2 | . | . | . | 2 |
| insect_wings | 3 | . | 1 | . | 4 |
| other | . | 2 | 2 | . | 4 |
| all | 177 | 72 | 74 | 2 | 331 |

- **C25** `[M]` By style (A): dark in 56 of 68 pen-drawing zones (82 %) and 29 of 35 cartoon zones (83 %), in 2 of 15 botanical zones (13 %), 7 of 12 print zones. By group: B machine dark 49 % (67 of 138), own tone 25 %, light 27 %; hand dark 38 %, light 52 % (gold and pale cords).
- **C26** `[M]` Among B machine line zones the share of dark lines falls with the mark: 64 % at mark 2 (7 of 11), 52 % at 3, 50 % at 4, 39 % at 5 (15 of 38). Small numbers; the intervals overlap.

### Inferences

- `[?]` The two decisions are close to independent because they have different causes: the line is a question of likeness to the artwork (a customer who sends a line drawing expects lines), the body is a question of what the needle can do with the shape (a strip of 2-8 mm is a natural satin, a field of 300 scales is not 300 objects worth trimming).
- `[?]` That W1 and W2 overlap over the whole width range fits the owner's own reading of the crane: the neck feathers "merge into a wide area", so the area decides, not the single feather.
- `[?]` The low share of plates may partly be a blind spot of photographs: a plate that shows only as a hairline between touching satins looks like a sewn line. The machine files (section 2) do not have this blind spot.

### Gaps

- No piece length in the case files (only 12 records give one), no count of pieces that a program could use (the `piece_count` of A counts sewn objects, so it follows from the way).
- Rope: 3 zones in all (`ek_dragonround_rope` and `bt_hf_rope`: one band with slanted grooves or stripes, W7; one W3). Flames: 8. Folds: 18, all in A. No rule can stand on these.
- B2 gives no piece widths; B1 gives them for 30 of 301 parts.

## 2. Real machine files (public, unknown quality; kept apart from everything above)

### Takeaway

In the public files neighbouring narrow satins of one colour mostly just TOUCH (72 % of the border length in the subject designs, 66 % in all): direction alone parts them. Bare cloth between them is the second state (14-20 %), a thread line on top the third (6-7 %); a fill of another colour showing between them (the plate) is almost absent (3-4 %, and most of what the program flags is lettering on a label). Satins that are parted by cloth run nearly parallel; satins at 45 degrees and more to each other touch in 94-97 % of the groups. Pieces sewn as their own satin are narrow (half of them 1.6-2.7 mm); from about 4 mm upward a cell between lines on a shared fill is the commoner form.

### Cited findings

**What was measured and how.** `[F]` `scripts/04_layers.py` (read with `python3 -I`, nothing executed from the folders of the files) reads every path of `travel/uniq.txt` with the project's `stitchsat.columns`, draws the stitches at 10 px per mm in sewing order, and looks at every border between two satin columns of ONE colour that are 1.2-8.0 mm wide ("pieces") and come closer than 1.6 mm over at least 2 mm. Each border point gets one state: the pieces touch (W3), bare cloth (W4), a run or a satin under 1.2 mm of another colour sewn later (W2), a fill of another colour sewn earlier that shows (W5), a fill of another colour sewn later ("inlay"). Three or more linked pieces form a group; a group gets the way that holds half of its border or more, else "mixed". Separately it finds every fill of 40 mm2 or more that carries at least 8 mm of visible later lines of another colour and measures the cells between the lines (largest circle that fits; cells of 2 mm2 and more). 507 paths listed, 451 read, 56 not read (52 with fewer than 300 stitches, one with 220,000 stitches, above my limit of 150,000, and 3 that ran out of memory under the 3 GB limit). Copies of one design in other formats and sizes are counted once: 357 designs. Of these, 85 show a bird, fish, flower, plant, animal, figure with hair or folds, or water; I picked them by eye on contact sheets and by file name (`scripts/03_layer_tables.py` holds the list). **Quality unknown: most come from public code repositories, several are automatic conversions, and none is known to be the work of a professional digitizer. Nothing in this section is evidence of what experts do; it shows what is common in files that circulate.**

**L1 Subject designs by class (public files, unknown quality)**

| class | designs | with groups of 3 or more satin pieces | groups W2 line over | W3 touch | W4 void | W5 plate | inlay | mixed | designs with a fill that carries lines of another colour (W1) | such fills |
|---|---|---|---|---|---|---|---|---|---|---|
| bird | 13 | 5 | 1 | 43 | 2 | 1 | 1 | 5 | 10 | 46 |
| fish, sea animal | 4 | 4 | 0 | 5 | 0 | 1 | 0 | 1 | 4 | 19 |
| flower | 17 | 5 | 3 | 16 | 7 | 0 | 0 | 2 | 6 | 33 |
| leaf, plant | 15 | 10 | 1 | 27 | 8 | 1 | 0 | 3 | 6 | 15 |
| animal | 25 | 16 | 15 | 33 | 6 | 2 | 1 | 5 | 18 | 53 |
| figure with hair or folds | 9 | 4 | 3 | 1 | 2 | 0 | 0 | 0 | 7 | 46 |
| water, steam | 2 | 1 | 0 | 30 | 0 | 0 | 0 | 0 | 1 | 3 |
| all subject designs | 85 | 45 | 23 | 155 | 25 | 5 | 2 | 16 | 52 | 215 |
| every design read (copies removed) | 357 | 157 | 47 | 407 | 71 | 14 | 19 | 30 | 124 | 420 |

subject designs with BOTH a group of satin pieces and a fill with lines: 32; with neither: 20

**L2 Groups of neighbouring satin pieces of one colour: subject designs**

| way of the group | groups | designs | pieces | satin width mm, median of groups (quartiles) | length mm | open gap mm, median (quartiles) | angle between neighbours, degrees | pairs sewn one after the other | pieces lying on an earlier fill of another colour |
|---|---|---|---|---|---|---|---|---|---|
| W2 | 23 | 12 | 129 | 2.7 (2.2-3.2) | 8.2 | 1.3 (0.9-1.3) n=5 | 51 (24-58) | 0.5 | 0.0 |
| W3 | 155 | 34 | 1067 | 2.0 (1.7-2.6) | 7.9 | 0.9 (0.8-1.1) n=61 | 40 (23-53) | 0.6 | 0.0 |
| W4 | 25 | 10 | 125 | 2.2 (1.9-2.8) | 9.1 | 0.9 (0.8-1.2) n=25 | 28 (16-37) | 0.5 | 0.0 |
| W5 | 5 | 5 | 19 | 1.9 (1.6-2.4) | 8.7 | 0.9 (0.9-1.1) n=5 | 15 (12-33) | 0.7 | 1.0 |
| inlay | 2 | 2 | 9 | 2.5 (1.8-3.3) | 9.2 | - (---) n=0 | 40.0 (33-47) | 0.7 | 0.5 |
| mixed | 16 | 10 | 94 | 2.5 (2.2-3.7) | 7.2 | 1.0 (0.9-1.2) n=8 | 32.5 (20-52) | 0.6 | 0.3 |

**L4 What lies on the border between two neighbouring satins of one colour (share of border length; subject designs / every design)**

| | border mm | touching | bare cloth | later line of another colour | earlier fill of another colour shows | later fill of another colour | other |
|---|---|---|---|---|---|---|---|
| subject designs | 12644 | 72 % | 14 % | 7 % | 4 % | 2 % | 0 % |
| every design | 32006 | 66 % | 20 % | 6 % | 3 % | 4 % | 0 % |

**L9 Groups of lineless satin pieces: share parted by bare cloth (W4) among W3 + W4, by angle between neighbours and by satin width**

| | subject designs: W4 of W3 + W4 | every design: W4 of W3 + W4 |
|---|---|---|
| angle between neighbours 0-15 | 6 of 21 (29 %, 14-50) | 25 of 77 (32 %, 23-44) |
| angle between neighbours 15-30 | 8 of 51 (16 %, 8-28) | 23 of 104 (22 %, 15-31) |
| angle between neighbours 30-45 | 7 of 41 (17 %, 9-31) | 16 of 90 (18 %, 11-27) |
| angle between neighbours 45-91 | 4 of 67 (6 %, 2-14) | 7 of 207 (3 %, 2-7) |
| satin width mm 1.2-1.6 | 2 of 32 (6 %, 2-20) | 18 of 103 (17 %, 11-26) |
| satin width mm 1.6-2.0 | 8 of 56 (14 %, 7-26) | 15 of 119 (13 %, 8-20) |
| satin width mm 2.0-3.0 | 10 of 71 (14 %, 8-24) | 28 of 187 (15 %, 11-21) |
| satin width mm 3.0-8.1 | 5 of 21 (24 %, 11-45) | 10 of 69 (14 %, 8-25) |

**L6 Width of satin pieces in groups against width of cells between lines on a fill (subject designs)**

| width mm | satin pieces in groups (all ways) | of them W2 / W3 / W4 / W5 | cells between lines on a fill |
|---|---|---|---|
| 1.2-2 | 646 | 26 / 551 / 37 / 11 | 186 |
| 2-3 | 551 | 64 / 388 / 46 / 5 | 140 |
| 3-4 | 161 | 18 / 101 / 27 / 1 | 102 |
| 4-5 | 57 | 13 / 20 / 10 / 1 | 75 |
| 5-6.5 | 28 | 8 / 7 / 5 / 1 | 98 |
| 6.5-8 | 0 | 0 / 0 / 0 / 0 | 48 |
| 8-15 | 0 | 0 / 0 / 0 / 0 | 98 |
| 15-40 | 0 | 0 / 0 / 0 / 0 | 26 |

satin pieces in groups: 1443; quartiles 1.6 / 2.1 / 2.7 mm; cells: 837; quartiles 1.8 / 3.3 / 5.9 mm

- **F1** `[F]` **Touching is the rule between narrow satins of one colour.** 155 of 226 groups in the subject designs (69 %) and 407 of 588 in all designs touch along half of their border or more; by border length 72 % and 66 % (L4). Bare cloth: 25 groups (11 %) and 71 (12 %). A line of another colour on top: 23 (10 %) and 47 (8 %).
- **F2** `[F]` **The plate is nearly absent.** The program flags 5 groups in the subject designs and 14 in all (2 %). I looked at pictures of the 5: two are the letters of a label lying on the label's fill, one is a row of dark bars on a red fill (bars on a fill, the same build as `UK-EAGLE-MS`), one is a fin part of a goldfish lying on the body fill, one is a leaf whose dark underlayer shows at the midrib and the rim (the only one that works as a plate, and it is in a darker tone of the leaf, not in an outline colour). So no public file here builds feathers, petals or scales on a plate in the outline colour.
- **F3** `[F]` **Cloth between pieces goes with parallel pieces, touching with turned pieces** (L9, all designs): W4 among W3 + W4 is 25 of 77 groups (32 %, 23-44) when the neighbours' stitch directions differ by less than 15 degrees, 23 of 104 (22 %) at 15-30, 16 of 90 (18 %) at 30-45 and 7 of 207 (3 %, 2-7) at 45 and more. Subject designs alone: 29 %, 16 %, 17 %, 6 %. Median angle between neighbours: touching groups 40 degrees (quartiles 23-53), groups with cloth between 28 (16-37).
- **F4** `[F]` **The satin width does not decide between touch and cloth in these files**: W4 share 17 %, 13 %, 15 %, 14 % at 1.2-1.6, 1.6-2, 2-3 and 3-8 mm (all designs). This does NOT repeat the width effect of the case files (C11).
- **F5** `[F]` **Width of the open gap** in groups parted by cloth: median 0.9 mm, quartiles 0.8-1.2 mm (25 groups; all designs 0.9, 0.8-1.1, 71 groups). The measure cannot see gaps above 1.6 mm (wider apart they do not count as neighbours), so this is the width of NARROW gaps, not of all gaps.
- **F6** `[F]` **Satins that carry a line on top are wider**: median of the groups 2.7 mm (2.2-3.2; all designs 3.0, 2.7-3.7) against 2.0 mm (1.7-2.6) for touching groups and 2.2 mm for groups parted by cloth. Same direction as C10 in the case files (the line is kept more often on wider pieces).
- **F7** `[F]` **Own satin for narrow pieces, shared fill with lines for wider cells.** 1,443 grouped satin pieces in the subject designs: quartiles 1.6 / 2.1 / 2.7 mm, 94 % under 4 mm, none above 6.5 mm (the limit of the measure is 8 mm). 837 cells between lines on fills: quartiles 1.8 / 3.3 / 5.9 mm. Below 3 mm satin pieces outnumber cells 1,197 to 326; at 4-5 mm cells lead 75 to 57; at 5-6.5 mm 98 to 28 (L6). Per design, so that no file dominates (table L10 in `out/layers_tables.md`): median satin width 2.0 mm (quartiles of the designs 1.8-2.6, 45 designs), median cell 4.4 mm (2.7-6.8, 51 designs). Four files hold 36 % of the grouped pieces (a sea painting 168, a snowman scene 153, a laurel crown 107, a golf laurel 90).
- **F8** `[F]` **Lines on fills are mostly single runs and mostly darker than the fill**: narrow satin makes half of the line length or more in 24 of 215 fills (11 %; all designs 37 of 420); where the file names its thread colours the line is darker than the fill in 107 of 137 fills (78 %) and lighter in 24 (18 %); all designs 215 and 80 of 304 (71 % and 26 %).
- **F9** `[F]` **By subject** (L1): leaves and plants are sewn as satin pieces in 10 of 15 designs (27 touching groups, 8 with cloth between; a laurel leaf = two touching satin halves 1.4-2.3 mm wide at 20-63 degrees to each other, leaves parted by cloth). Birds: 10 of 13 designs have fills with lines, and a satin per feather occurs in 2 (a peacock tail: satins 2.9 mm wide and 82-97 mm long at 6-11 degrees to each other, touching or parted by cloth; a group of crows, satins 2.0 mm, touching). The other bird groups are leaves round the bird. Fish: all 4 designs have fills with lines (goldfish tail: red fill with dark ray lines, cells 1.6-1.7 mm). Figures with hair or folds: 7 of 9 have fills with lines, 4 have satin groups. A sea painting (an automatic conversion, 250 x 176 mm) is 30 touching groups of satins about 2.1 mm wide.
- **F10** `[F]` **Sewing order**: in a typical group 50-70 % of the neighbouring pairs are sewn one right after the other (median of the groups 0.6 for touching, 0.5 with cloth between or a line on top); a later line is by definition sewn after both pieces.

### Inferences

- `[?]` F3 gives the tree's branch N4 a second, independent leg: where the pieces of a zone can be turned against each other by 30-45 degrees or more, let them touch; where they must run parallel (stripes, parallel plumes), part them by cloth or by a line. The case files say the same in words (means of separation "angle" against "gap"), the files in numbers.
- `[?]` F7 and C9 agree on the upper limit of the single satin (case files: satin in 68 of 81 own bodies of 1.5-8 mm, 4 of 12 at 8-15 mm) and F7 adds that in everyday files the satin piece is typically only 2 mm wide. A 3-6 mm crane flight feather is inside the satin range but at its wide end.

### Gaps

- The program sees "pieces" only when they are satin columns 1.2-8 mm wide. A petal sewn as its own fill counts as a fill; a fill with "lines" may carry veins, folds or facial features and not borders between pieces. The count of fills with lines is therefore an upper bound for W1.
- Whether a thing is a feather, a leaf or a letter is not known to the program. I looked at pictures of 18 files only (10 in a test, 8 in a check); two of the five flagged plates turned out to be lettering.
- Thread colours are missing in DST and EXP files (there "colour" is the number of the colour change), so darker or lighter is known for about two thirds of the fills.

## 3. Which inputs separate the ways best?

### Takeaway

For "line or no line" the artwork (lines drawn, style) is the only input that helps (73-75 % right on unseen makers against 55 %). For "own body or shared fill" the family is (73 % against 54 %); width adds a little. Maker, class of maker, cloth, design size and photo-or-preview add nothing that holds on unseen makers.

### Cited findings

`[M]` Method (`05_separate.py`): for each input the information it shares with the target (bits), the same after shuffling the target 200 times (what chance alone gives with so many values), and a look-up test: the table "most frequent answer for this value" is built WITHOUT the maker of the tested zone and then asked. File A is used because only it has all inputs.

**A: machine, file 1 (396 zones, all inputs present); target: line sewn between pieces (W1, W2, W9) or not; n = 393; entropy of the target 0.99 bits**

| input | values | information (bits) | the same by chance (mean of 200 shuffles) | gain above chance | right with makers left out | right by always saying the most frequent |
|---|---|---|---|---|---|---|
| style + lines in the artwork | 28 | 0.32 | 0.06 | 0.26 | 75 % | 55 % |
| family group + style + lines in artwork | 64 | 0.39 | 0.15 | 0.25 | 75 % | 55 % |
| style of the artwork | 8 | 0.22 | 0.01 | 0.21 | 73 % | 55 % |
| family + style | 92 | 0.40 | 0.21 | 0.19 | 69 % | 55 % |
| family group + lines in artwork + width | 58 | 0.31 | 0.13 | 0.18 | 65 % | 55 % |
| lines in the artwork (A only) | 5 | 0.17 | 0.01 | 0.17 | 73 % | 55 % |
| weight of the drawn line (A only) | 25 | 0.20 | 0.06 | 0.14 | 69 % | 55 % |
| maker | 7 | 0.04 | 0.01 | 0.03 | 55 % | 55 % |
| cloth (A only) | 4 | 0.03 | 0.01 | 0.03 | 52 % | 55 % |
| family | 17 | 0.05 | 0.03 | 0.02 | 58 % | 55 % |
| photo or preview | 2 | 0.02 | 0.00 | 0.02 | 49 % | 55 % |
| longest side of the design | 5 | 0.03 | 0.01 | 0.02 | 52 % | 55 % |
| family + width | 65 | 0.16 | 0.15 | 0.02 | 57 % | 55 % |
| class of maker | 6 | 0.02 | 0.01 | 0.01 | 48 % | 55 % |
| width of one piece | 7 | 0.02 | 0.01 | 0.01 | 50 % | 55 % |
| number of pieces (A only) | 5 | 0.01 | 0.01 | 0.00 | 52 % | 55 % |
| family group | 4 | 0.01 | 0.01 | -0.00 | 54 % | 55 % |

**A: machine, file 1 (396 zones, all inputs present); target: own stitched body per piece (W2-W5) or not; n = 393; entropy of the target 0.99 bits**

| input | values | information (bits) | the same by chance (mean of 200 shuffles) | gain above chance | right with makers left out | right by always saying the most frequent |
|---|---|---|---|---|---|---|
| family + width | 65 | 0.38 | 0.15 | 0.24 | 73 % | 54 % |
| family + style | 92 | 0.44 | 0.22 | 0.23 | 68 % | 54 % |
| family | 17 | 0.25 | 0.03 | 0.22 | 73 % | 54 % |
| family group + style + lines in artwork | 64 | 0.26 | 0.15 | 0.11 | 60 % | 54 % |
| family group + lines in artwork + width | 58 | 0.24 | 0.13 | 0.11 | 52 % | 54 % |
| number of pieces (A only) | 5 | 0.11 | 0.01 | 0.10 | 67 % | 54 % |
| family group | 4 | 0.08 | 0.01 | 0.08 | 64 % | 54 % |
| width of one piece | 7 | 0.09 | 0.01 | 0.07 | 63 % | 54 % |
| style of the artwork | 8 | 0.08 | 0.01 | 0.07 | 61 % | 54 % |
| style + lines in the artwork | 28 | 0.13 | 0.06 | 0.07 | 62 % | 54 % |
| lines in the artwork (A only) | 5 | 0.01 | 0.01 | 0.01 | 52 % | 54 % |
| cloth (A only) | 4 | 0.01 | 0.01 | 0.00 | 57 % | 54 % |
| weight of the drawn line (A only) | 25 | 0.06 | 0.06 | 0.00 | 50 % | 54 % |
| photo or preview | 2 | 0.00 | 0.00 | 0.00 | 50 % | 54 % |
| longest side of the design | 5 | 0.01 | 0.01 | 0.00 | 56 % | 54 % |
| maker | 7 | 0.01 | 0.01 | 0.00 | 54 % | 54 % |
| class of maker | 6 | 0.01 | 0.01 | -0.00 | 52 % | 54 % |

- **S1** `[M]` Line or no line: style + lines in the artwork 75 %, style alone 73 %, lines in the artwork alone 73 %; width of one piece 50 %, family 58 %, cloth 52 %, design size 52 %, maker 55 %; guessing 55 %.
- **S2** `[M]` Own body or shared fill: family 73 %, family + width 73 %, width alone 63 %, style 61 %, lines in the artwork 52 %; guessing 54 %. ("Number of pieces" reaches 67 % but counts the SEWN objects, so it is not an input.)
- **S3** `[M]` All four classes at once (W1, W2, lineless own body, lineless shared fill): family + style 50 %, style 47 %, style + lines 46 %, family 44 %; guessing 34 %. In B machine the number of thread tones in a piece is the best single input (51 % against 42 %): three or more tones go with W6 and W2, one tone with W3.
- **S4** `[M]` The drawn line's width is recorded only as a word (hairline, thin, bold): 22 % right for the nine ways with 25 spellings; as a three-step scale it moves the plate only (bold: 3 of 9 plates). The contrast of the line against the piece and against the cloth is in no case file.

### Inferences

- `[?]` A program cannot read "family" directly, but the families that get own bodies share a geometry it can measure: few, separate, long pieces (flight feathers, leaves, petals, claws, tongues), against a tiling of many small look-alike pieces inside one colour field (scales, coverts, down) or a mass without closed pieces (fur, hair). Section 4 uses this in place of the family.
- `[?]` With the best inputs about half of the zones are still told wrongly (50 % for four classes). The tree is therefore a default with stated support, not a law; the wrong half is the reason for the customer questions in section 6.

### Gaps

Width of the drawn line in mm, contrast of line and piece, contrast against the cloth, piece length and zone area are not in the case files. Their place in the tree rests on the machine files (section 2), on the measured models named in C24 and on stitch physics, not on counts.

## 4. A decision tree a program can run

### Takeaway

The tree asks three things: own body or shared fill (from the arrangement and width of the pieces), line or no line (from the artwork, the style and, for own bodies, the width), and, only for lineless own bodies, touch, void or plate. Each branch carries its support; where the support is weak the tree names a default and the question to ask. On makers it has not seen, the two main decisions are each right in about three of four zones, all four classes together in about half (section 3).

### Cited findings

**Inputs a program can compute for one zone** (a zone = one thing or one part of a thing with pieces of one kind; all lengths in mm at the SEWN size):

| Input | How to get it | Stands in for |
|---|---|---|
| `LINE_DRAWN` | share of the borders between neighbouring pieces that carry a drawn line of another colour (0 to 1) | "lines in the artwork" of the case files |
| `LINE_W`, `LINE_LIGHTER` | median width of that line; is it lighter than the piece. A stripe of another colour up to about 1.6 mm counts as a LINE, from 2 mm as a piece | weight and colour of the drawn line |
| `STYLE` (whole picture) | `pen` (lines, little or no fill), `cartoon` (flat colours, even dark line round everything), `print` (flat colours, thin contour lines, few colours, woodblock look), `logo` (few flat colours, thick lines or none, lettering), `painting` (gradients, no lines), `botanical` (soft shading, lines absent or in the colour of the thing) | style field of A |
| `PIECE_W`, `ELONG` | median narrow width of one piece; `ELONG` = length / width | piece width; family |
| `N`, `ZONE_W` | number of pieces in the zone; narrow width of the zone | family |
| `TILING` | mean share of a piece's border that it shares with pieces of the same kind: scales, coverts, down 0.7 and more; flight feathers and stripes about 0.5; leaflets, florets, claws 0.3 and less | family |
| `FREE_TIPS` | share of the pieces that end in a tip of their own (the outer contour of the zone has one notch per piece): feathers, blades, locks high; fin rays, folds, stripes low | family |
| `SAME_COLOUR` | neighbouring pieces have the same fill colour | means of separation |
| `TONES` | thread colours allowed for the thing (order; default = colours drawn in it) | thread colours in one piece (B) |

**The tree**

```
N0  size
    PIECE_W < 1.0                         -> no body per piece: go to N1 "shared"; drawn lines thinner
                                             than 0.3 mm or closer than 1.5 mm: every second one as a
                                             single run, or left to the stitch direction                 [weak]
N1  BODY: own stitched body per piece, or one shared fill?
    a  no closed pieces (fur, hair mass, down without drawn feathers)
                                          -> SHARED (own body 5-7 % for fur)                             [strong]
    b  TILING >= 0.7 and N >= 20 and ZONE_W >= 3 x PIECE_W   (scales, coverts, small body feathers)
                                          -> SHARED (own body 7-19 % small feathers, 18-19 % scales)     [strong / medium]
       exception: TONES >= 3 and PIECE_W >= 5 and STYLE not (pen, cartoon)
                                          -> OWN, each piece shaded root to rim (EL-KOI, X55-672)        [weak]
    c  ELONG >= 3, FREE_TIPS low: the pieces end on one common edge or are only lines inside
       one shape (fin rays, wave stripes, folds, wood grain)
                                          -> SHARED (fins own body 4 of 26; with drawn lines W1 4 of 4;
                                             waves W1 5 of 7)                                            [medium]
    d  ELONG >= 3, FREE_TIPS high, 1.2 <= PIECE_W <= 8   (flight feathers, plumes, blades, ribbon locks)
                                          -> OWN, satin (long feathers 58-77 % own; with drawn lines
                                             6 of 12)                                                    [medium]
    e  TILING <= 0.3 and 1.2 <= PIECE_W <= 8   (leaflets, florets, claws, tongues)
                                          -> OWN, satin (petals 74 %, leaves 75 %, foam 60-73 %)         [strong]
    f  8 < PIECE_W <= 15                  -> OWN, fill, or two satin halves split at the midrib
                                             (satin in 4 of 12)                                          [medium]
    g  PIECE_W > 15                       -> OWN, fill, shaded if TONES >= 2 (satin in 0 of 7)           [medium]
    none of these (rope strands, cloud lobes)  -> no evidence: default SHARED, lines on top              [none]
N2  LINE: is a thread line sewn between the pieces?
    a  LINE_DRAWN < 0.2                   -> NO  (36 of 42 without a drawn line stay lineless)           [strong]
    b  STYLE in (pen, cartoon)            -> YES (83 of 98)                                              [strong]
    c  STYLE = logo and LINE_W >= 1.0     -> plate candidate, see N4c; else YES (5 of 11 line, 4 plate)  [weak]
    d  STYLE = print or sukajan   (119 machine zones in both files: one Japanese studio 62,
                                    other makers 57)
         SHARED body                      -> YES: W1 is the commonest way of the style (A 10 of 37,
                                             B machine 31 of 82; scales W1 17 of 26)                     [medium]
         OWN body                         -> line kept in 18 of 46, and the makers split: the Japanese
                                             studio leaves own satins lineless (line in 3 of 25), the
                                             others add one (15 of 21). ASK Q1. Without an answer:
                                             pieces of 3 mm and more get a part line that tapers (P25),
                                             narrower ones none (N2f)                                    [weak]
    e  STYLE in (painting, botanical)     -> NO dark line; an own-colour or light rim is allowed
                                             (botanical: dark line 2 of 15 line zones)                   [medium]
    f  OWN body and PIECE_W < 3 and STYLE not (pen, cartoon)
                                          -> NO  (line kept in 5 of 32 at 1.5-3 mm)                      [medium]
N3  WAY
    LINE yes + SHARED -> W1      LINE yes + OWN -> W2
    LINE no  + SHARED -> W6 if TONES >= 2, else W7 (pattern or split lines) or W8 (only in designs
                         under about 100 mm; W8 carries the lowest marks)
    LINE no  + OWN    -> N4
N4  lineless own bodies: what lies between them?
    a  neighbours differ in colour, or their stitch directions can differ by 30 degrees or more,
       or padding is allowed              -> W3, pieces touch (machine files: touch in 94-97 % of
                                             groups at 45 degrees and more)                              [medium]
    b  SAME_COLOUR and near-parallel, or the pieces lie free on the cloth
                                          -> W4, bare cloth 0.3-1.2 mm between (case files: 16 of 23
                                             below 2.5 mm; machine files: 32 % under 15 degrees)         [medium]
    c  STYLE = logo or mascot, bold dark line that is also the outline of the whole figure,
       pieces are many small tufts, spikes or bars
                                          -> W5, plate in the line colour (10 of 16 plates are from
                                             one studio; none in the public files)                       [weak]
    d  the pieces lie on another thing that is filled anyway (stamens on a petal, claws on water)
                                          -> W5g: sew that fill first, pieces on top                     [weak]
N5  colour and build of a sewn line
    STYLE in (pen, cartoon)               -> as drawn, dark (82-83 %)                                    [strong]
    LINE_LIGHTER                          -> light thread ON TOP of the dark body, sewn last
                                             (never a light plate: 1 case of 903)                        [medium]
    botanical; petals and leaves          -> darker tone of the piece or a light rim (dark 2 of 15)      [medium]
    else                                  -> ASK Q5; default as drawn
```

**TS1 File A, zones whose artwork draws lines between or inside the pieces: way by family**

| family | zones | line sewn | own body | W1 | W2 | W3 | W4 | W5 | W5g | W6 | W7 | W8 | W9 | W? |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| long_feathers | 12 | 9 | 6 | 6 | 3 | . | 1 | 2 | . | . | . | . | . | . |
| small_feathers_down | 4 | 3 | 0 | 3 | . | . | . | . | . | . | . | 1 | . | . |
| scales | 8 | 6 | 1 | 5 | 1 | . | . | . | . | . | 1 | 1 | . | . |
| fins | 4 | 4 | 0 | 4 | . | . | . | . | . | . | . | . | . | . |
| petals | 18 | 13 | 12 | 3 | 7 | 2 | 2 | 1 | . | . | . | . | 3 | . |
| leaves | 28 | 20 | 21 | 3 | 14 | 1 | 4 | 2 | . | . | 1 | . | 3 | . |
| hair | 19 | 15 | 3 | 10 | 2 | 1 | . | . | . | 1 | 1 | 1 | 3 | . |
| fur | 10 | 9 | 0 | 8 | . | . | . | . | . | . | . | 1 | 1 | . |
| waves | 7 | 6 | 1 | 5 | 1 | . | . | . | . | 1 | . | . | . | . |
| foam | 3 | 1 | 2 | 1 | . | 2 | . | . | . | . | . | . | . | . |
| clouds_smoke | 3 | 3 | 1 | 2 | 1 | . | . | . | . | . | . | . | . | . |
| flames | 2 | 2 | 2 | . | 2 | . | . | . | . | . | . | . | . | . |
| folds | 9 | 7 | 3 | 3 | 2 | . | . | 1 | . | . | . | 1 | 2 | . |
| rope | 1 | 0 | 0 | . | . | . | . | . | . | . | 1 | . | . | . |
| wood | 5 | 4 | 0 | 2 | . | . | . | . | . | 1 | . | . | 2 | . |
| insect_wings | 3 | 2 | 2 | 1 | 1 | . | . | 1 | . | . | . | . | . | . |
| other | 1 | 0 | 0 | . | . | . | . | . | . | . | 1 | . | . | . |
| all | 137 | 104 | 54 | 56 | 34 | 6 | 7 | 7 | . | 3 | 5 | 5 | 14 | . |

**TS2b Print or sukajan style in all machine zones (A and B machine; 34 pages lie in both files, so the two blocks are not independent): way by maker**

| file | maker | zones | W1 | W2 | W3 | W4 | W5, W5g | W6 | W7, W8 | W9 | W? | own body | own body WITH a line |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | E-Shishu Kobo | 35 | 10 | 1 | 7 | 5 | 3 | 3 | 2 | 4 | . | 16 | 1 |
| A | all other makers | 2 | . | 1 | . | . | . | . | . | . | 1 | 1 | 1 |
| B machine | E-Shishu Kobo | 27 | 9 | 2 | 6 | 1 | . | 1 | . | 8 | . | 9 | 2 |
| B machine | Embroidery Legacy | 19 | 12 | 4 | . | . | . | 3 | . | . | . | 4 | 4 |
| B machine | 55xiu | 16 | 7 | 5 | . | . | . | 3 | . | 1 | . | 5 | 5 |
| B machine | all other makers | 20 | 3 | 5 | 6 | . | . | 2 | 1 | 2 | 1 | 11 | 5 |

own bodies in print style, machine: E-Shishu Kobo line in 3 of 25; all other makers line in 15 of 21; together 18 of 46
other makers' own bodies without a line: `LK-SHORI` W3, `IG-YINYANG` W3, `IG-YINYANG` W3, `ITO-DRAGON` W3, `ITO-DRAGON` W3, `ITO-DRAGON` W3
other makers' own bodies with a line: `CN02`, `CN05`, `EL-KOI-WAVES-ORD`, `EL-KOI`, `EL-OK6-GEISHA`, `FO05`, `UK-COLOREEL-DRAGON`, `UK-DRAGON-SEQ`, `X55-2032`, `X55-672`, `yk_waves`
B machine, print or sukajan style, by family: scales W1 17, W2 4, W3 1, W6 1, W8 1, W9 1, W? 1; fins W1 5, W3 1, W6 4, W9 1; waves W1 3, W2 1, W3 1, W6 1, W9 4; foam W1 2, W2 2, W3 5, W9 1; hair W1 2, W2 2, W3 3, W4 1, W9 1

**TS3 Long feathers: way and mark, all three collections**

| collection | zones | W1 | W2 | W3 | W4 | W5 | W6 | W8 | W9 | W? | mean mark W1 / W2 / W3 (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A (machine, 31) | 31 | 8 | 3 | 7 | 6 | 2 | 1 | 1 | 3 | . | - / - / - |
| B machine | 29 | 6 | 8 | 8 | 1 | 1 | . | 1 | 2 | 2 | 3.7 (6) / 3.5 (8) / 3.9 (8) |
| B hand | 13 | . | 3 | 6 | 1 | . | 2 | . | 1 | . | - / 3.7 (3) / 3.8 (6) |

long feathers of A whose artwork draws lines: `ig_duck` W5; `es_parrot_wing` W2 (4-6 mm); `es_phoenix_char` W1 (3-6 mm); `es_greenowl_feathers` W1 (5-8 mm); `bt_hf_crane` W1 (1-3 mm); `bt_hf_cuckoo` W1; `bt_hf_tail` W4 (6-9 mm); `bt_hf_yellowwing` W2 (1.5-3 mm); `bt_hf_phoenix` W2 (2-8 mm); `bt_pic_crane` W1 (2-6 mm); `ig2_owl_face` W5; `g_crane_wing` W1

- **D1** `[M]` Support behind N1: C1-C8, S2 (family alone 73 % on unseen makers) and TS1. The geometric stand-ins for the family (`TILING`, `ELONG`, `FREE_TIPS`, `N`) are my translation and were NOT tested on the cases: the case files do not hold these numbers.
- **D2** `[M]` Support behind N2: C16-C18, S1 and TS1 (with drawn lines 104 of 137 zones keep a line: W1 56, W2 34, lines only 14; a lineless own body in 20). N2 uses the artwork, the style and the width of own bodies because nothing else helped: family 58 %, cloth 52 % against 55 % by guessing.
- **D3** `[M]` **In print and sukajan styles the line on own bodies is a habit of the maker** (TS2b; T11b for the zones whose artwork was seen). The Japanese studio behind most of these zones sews shared fills with lines (W1 10 of 35 zones in A, 9 of 27 in B machine) and narrow own satins WITHOUT a line: of its 25 own-body zones 3 carry one, and where the artwork is seen to draw lines none of 6 does (0.9-6 mm wide). Its print-style birds are satins per feather without a line (`ek_crane_feathers`, `ek_hawk_feathers` 2.6-4.5 mm, `ek_seaeagle_feathers` 4.0-5.4 mm), while from pen drawings of cranes it sews one fill with lines (`bt_hf_crane`, `bt_pic_crane`, `g_crane_wing`). The other makers (six named ones and several small ones) put a line on own bodies in 15 of 21 zones (`EL-KOI`, `UK-COLOREEL-DRAGON`, `X55-672`, `EL-OK6-GEISHA`); their lineless own bodies are raised scales and dragon parts in one thread (`IG-YINYANG`, `ITO-DRAGON`, `LK-SHORI`).
- **D4** `[M]` **Long feathers have three professional answers with the same marks** (TS3): W1 mean mark 3.7 (6 zones), W2 3.5 (8), W3 3.9 (8) in B machine; over all collections W3 21, W2 14, W1 14, W4 8 of 73 zones. The two mark-5 pieces are W2 with a tapering line (`EL-OK9-SWALLOW`, `EL-PARROT`).
- **D5** `[M]` Support behind N4: C11, C20, F2, F3; plates: `ig_duck`, `ig_tiger`, `ig_lindbergh_eagle`, `ig_bandit_scarf`, `ig_panda_laurel`, `ig_arch_trees`, `ig2_fuego_stalks`, `ig2_owl_face`, `IG-TIGER-LOGO`, `IG-LINDBERGH`; outside that studio `ek_perch`, `ek_lion_mane`, `bt_hf_paulownia_flower`, `bt_hdd_monarch_wings`, `UK-EAGLE-MS`, `X55-2050`.
- **D6** `[P]` What raises the mark INSIDE a way (C22-C24) is added to every branch as a setting, not as a branch: two or three tones where the order allows; a line that tapers and may stop (0.8-1.1 mm at the tip to 0.3-0.4 mm) in place of an even outline; one direction per piece or per row in place of one for the whole bird.
- **D7** `[P]` The cut between a LINE and a PIECE (a stripe up to 1.6 mm is sewn as a line on top, from 2 mm as a piece) is read from two sewn pieces only: `EK-GREATWAVE260` (light satin stripes 1.3-1.6 mm on the navy fill, mark 5) and `UK-EAGLE-MS` (charcoal bars 2.0-2.8 mm). Weak.

### Inferences

- `[?]` The owner's readings of the crane are all in the tree: "outline every feather" is N2 = yes; "a satin per feather shown by grain" is N1d with N2 = no (the habit of the Japanese print-style studio); "the neck feathers merge into a wide area, so tatami" is N1b (the strongest branch of the tree); "tatami in the outline colour with satin feathers on top" is N4c, which the cases support only for bold-line logos and the public files not at all.
- `[?]` Where N2d has to guess, a part line is the cautious default for a customer's picture: a missing line is seen at once against the artwork, a thin tapering line costs little. This is my reasoning, not a count.
- `[?]` A line that runs parallel to the stitches of a satin sinks between them. Where drawn inner lines (barbs, hairlines on petals) run along the wanted stitch direction, the direction itself or a seam between two satin segments has to show them. No case file records this; it follows from how a satin is built.

### Gaps

The thresholds 0.7 and 0.3 for `TILING`, 3 for `ELONG`, 20 for `N` and "high or low" for `FREE_TIPS` are set by eye from the shapes of the families and need a test on pictures with known answers. The case files cannot test them. Rope and cloud lobes have no branch (3 rope zones in all).

## 5. The tree applied by hand to the four test paintings

### Takeaway

All four pictures are in the print-like style (flat colours, thin contour lines), the style in which the makers split on the line of own bodies (the Japanese studio 3 of 25, the others 15 of 21). The tree is sure about the bodies (shared fill for scales, coverts, small feathers, fins; own body for flight feathers, plumes, petals, leaves) and unsure about the lines on own bodies of 3-6 mm, which is exactly the crane's flight feathers. Three kinds of zone have no branch at all: the twisted rope, hairline strokes inside petals and plumes, and cloud-shaped foam.

### Cited findings

**How it was done.** `[M]` I looked at the four pictures locally (they are private and went nowhere) and read sizes off crops with a 5 mm grid (`07_paint_crops.py`), taking each design as 250 mm on its long side (crane: 0.198 mm per pixel, as in the brief; peony 0.191; koi 0.185; camellia 0.163). Sizes of the crane's zones are the brief's; koi scales, fin rays and plume barbs are from the earlier measurement note; the rest is read by eye to about 1 mm or 20 %. "Path" names the branches of section 4. No zone was segmented by a program, so `TILING`, `FREE_TIPS` and `N` are estimates by eye.

**Crane with moon** (cream bird, navy lines 0.3-0.6 mm, navy feather bands, navy and cream waves, ochre moon)

| Zone | Inputs (mm) | Path | Way and settings | Support; where unsure |
|---|---|---|---|---|
| Long flight feathers of both wings | piece 3-6 x 30-60, own tips, about 20-25 per wing, navy line on every border | N1d own, satin; N2d own under 6 mm | **W2 with a part line**: one cream satin per feather, slanted to the shaft, angle turning from feather to feather; navy line only on the leading edge and round the tip, 1.0-1.1 mm tapering to 0.4 mm (`EL-OK1-CRANE`, white primaries 3.0-3.5 mm). If the customer lets the lines go: **W3**, the same satins touching, raised by an edge underlay (`EK-CRANES`, 3.4-3.9 mm) | body medium; line weak. **Unsure: this is Q1.** The Japanese studio sews no line here, the other makers of the style add one (D3: 3 of 25 against 15 of 21 own-body zones); marks do not separate the builds (D4) |
| Scalloped coverts | piece 4-7, tiling, about 40-50 per wing, band 20-30 wide | N1b shared; N2d shared | **W1**: one cream fill per band of coverts, direction along the feathers, turned band by band; scallops as a navy line on top, satin 0.6-0.7 mm at the rim thinning to a run at the sides (`EL-OK1-CRANE` coverts: grey scalloped satin 0.6-0.7 mm every 4 mm) | body strong (C2), line weak. At 4-7 mm a satin per scallop is possible; no case shows it for coverts |
| Small feathers on neck base, breast, back | piece 2-3, areas 15-40 wide | N1b shared; N2d shared | **W1**: one fill, scallop net as a single or bean run 0.3 mm. If lines may go: **W6** with two cream tones | body strong. This is the owner's reading |
| Navy feather bands in the wings | navy piece 4-6 x 15-20, own tips, cream line 0.5-1.0 between | N1d own; N5 lighter line | **W2 with a light line**: navy satin per feather, cream satin 0.8-0.9 mm on top, sewn last. Equal alternative: one navy fill with cream edge lines (W1; `EL-OK1-CRANE` black secondaries, every 4 mm) | medium. NOT cream under navy satins (1 case of 903) |
| Neck, head, body without drawn feathers | no pieces | N1a; N2a | plain cream fill along the neck; navy neck stripe, crest, beak, legs as satins | not a grain zone |
| Tail plumes, cream | plume 8-12 x 50-80; barb hairlines 0.2-0.3 every 2.3-4.6 | N1f own; N2d own from 6 mm; N0 for the barbs | **W2**: two satin halves per plume split at the shaft, 4-6 mm each, slanted along the barbs (`EL-PARROT` herringbone); navy contour tapering; barbs: the slant carries them, every second or third barb as a single run or as a seam between satin segments | body medium; barbs none. **Unsure: how many barb lines survive** (inference on sinking lines, section 4) |
| Navy plumes and streaks between them | navy 3-6 wide, cream stripe 0.5-1.0 | N1d own; N5 | navy satin, cream line on top (W2, light line) | medium |
| Waves | navy bands 3-5, cream stripes 1-2 (brief: 1.5-3) | N1c shared; N5 | **W1 with a light line**: navy fill or satin band, cream satin 1.0-1.6 mm on top (`EK-GREATWAVE260`: 1.3-1.6 mm every 3.8-4.9 mm); cream stripes of 2 mm and more as their own satin beside the navy (W3 by colour) | medium (C7) |
| Foam curls | cream lobes 15-25, navy hollows 2-4, navy contour | no branch (cloud lobes) | cream fill per curl following the curl, navy hollows as satins on top, contour kept | none: the foam of the cases is finger-shaped claws 0.9-1.75 mm (C8), not lobes. Contour is needed on light cloth (Q3) |
| Moon | ochre, up to 20 wide, no lines | N1g; N2a | one fill | not a grain zone |

**Two koi** (one cream with ochre patches and navy lines, one navy with cream lines; fins, waves, ginkgo leaves)

| Zone | Inputs (mm) | Path | Way and settings | Support; where unsure |
|---|---|---|---|---|
| Scales of the cream koi | piece 7.5-8 x 5.5, about 55, tiling, navy line 0.5-0.7, two flat colours | N1b shared; N2d shared | **W1**: cream and ochre fills along the body, navy net on top as satin 0.5-0.7 mm, heaviest at the middle of each rim | medium (C3; TS1 W1 5 of 8). **Unsure**: at 7.5 mm and with three tones the mark-5 pieces shade each scale (`EL-KOI`): needs Q2 |
| Scales of the navy koi | same size, cream line 0.8-1.0 | N1b shared; N5 | **W1 with a light line**: navy fill, cream rim satin 0.8-0.9 mm on top, sewn last (`EL-KOI` dark scales) | medium |
| Fins and tails | rays 3.4-5.4 apart in the middle, 1.3-2.1 at the root, one common edge | N1c shared; N2d shared | **W1**: cream fill running along the rays, navy ray lines on top; where rays come closer than 1.5 mm every second one stops | medium (fins W1 11 of 26; 4 of 4 with drawn lines) |
| Ginkgo leaves | one piece 28 wide, radial hairlines, navy contour | N1g own; N2d own from 6 mm | **W2**: ochre fill fanning from the stalk, contour navy, veins as single runs, thinned where closer than 1.5 mm | medium (leaves W2 14 of 28 with drawn lines) |
| Waves, foam | as in the crane | | as in the crane | as in the crane |

**Peony with belt** (dark red, pink and cream petals; charcoal, pink and cream leaves; black belt)

| Zone | Inputs (mm) | Path | Way and settings | Support; where unsure |
|---|---|---|---|---|
| Petals | piece 15-40, neighbours mostly of another colour; cream line 0.5-0.8 on dark red, dark red line 0.4-0.6 on pink and cream; few crease lines | N1g own; N2d own from 6 mm; N5 | **W2**: one fill per petal running from its base; cream lines as satin on top of the dark red, sewn last; dark red lines on the light petals; where two colours meet without a drawn line they just touch | medium (own bodies over 15 mm: fill in 7 of 7, all families; petals with drawn lines: own body 12 of 18). **Unsure**: flat as drawn or shaded in 2-3 tones (Q2: marks 3.4 against 4.1) |
| Stamens | cream tufts, lobes 1-2 wide, on the dark red centre | N1e, N0; N4d | small cream satins sewn on the dark red fill of the centre (W5g); lobes under 1.2 mm merged into one satin per tuft | weak |
| Charcoal leaves | 30-50 x 12-20; cream midrib and veins 0.4-0.6, tapering; part rim lines | N1f/g own; N5 | **W2 with light lines**: two halves split at the midrib, slanted along the side veins (satin up to 8 mm, else fill); veins and rim in cream on top, sewn last, tapering | medium (leaves own body 21 of 28 with drawn lines) |
| Pink and cream leaves | same size, dark red veins and contour | N1f/g; N2d | the same with dark red lines | medium |
| Belt | black, 14-16 wide, cream piping line 0.6-0.8 inside each edge, folds at the knot | N1c shared | one black fill per stretch of belt, direction changed at each fold; cream lines on top | weak (folds: W1 6 of 18, own body 6 of 18) |

**Camellia with rope** (red and pink flowers, dark green leaves, black twisted rope, red tassels; almost every line is LIGHTER than its piece)

| Zone | Inputs (mm) | Path | Way and settings | Support; where unsure |
|---|---|---|---|---|
| Red petals | piece 35-50, same red, cream rim 0.8-1.2, radial hairlines 0.2-0.3 every 1.5-3 | N1g own; N2d; N5; N0 for the hairlines | **W2 with a light line**: shaded fill per petal, stitches radial from the centre in 2-3 reds (the hairlines become direction and a lighter red, not single lines); cream rim satin 0.8-1.2 mm on top, sewn last | body medium; hairlines none |
| Pink petals | cream rim BAND 1.5-3 | N1g; band is a piece (from 2 mm) | pink shaded fill, cream satin band along the rim touching it (W3 by colour) | medium |
| Stamens | filaments 0.6-0.8 x 10-18, about 30; anthers 2.5-3 | N0; N1e | filaments as cream narrow satin or triple run on top of the petals; anthers as yellow satin dots, their outline dropped (under 3 mm) | weak |
| Leaves | 40-55 x 20-28, cream veins 0.3-0.5, cream contour 0.3-0.4, toothed edge | N1g own; N5 | **W2 with light lines**: two halves split at the midrib, fill slanted along the veins; veins as cream runs on top; contour as a cream run on dark cloth | medium. Contour depends on the cloth (Q3) |
| Rope | black, 5-6 thick, cream twist lines 0.8-1.2 every 5-7 | no branch | default: black satin across the rope with the stitches slanted at the twist angle, cream S-shaped satin lines 0.8-1.0 mm on top, sewn last | **none**: 3 rope zones in the cases (2 patterned fills, 1 satin per strand), none with a contrast line |
| Tassels | red, strands 2-3 wide, darker red lines 0.3-0.5, own tips | N1d own; N2f under 3 mm no line; N4b | **W4** on dark cloth: one red satin per strand, 0.3-0.5 mm of cloth between; on light cloth **W1**: one red fill along the strands with dark red runs | weak. **Unsure: the cloth decides** (Q3); for hair-like strands the cases prefer the shared fill (W1 17 of 44) |
| Dark glow behind the motif | not a thing | | not sewn; ask whether it is only the picture's background | Q3 |

- **H1** `[M]` **Where the tree is sure**: shared fill for the crane's coverts and small feathers and for both koi's scales and fins (N1b, N1c: strong or medium); own body for flight feathers, plumes, petals and leaves; a light line always ON TOP of the dark piece (navy feathers, navy koi, charcoal and green leaves, rope, red petals: 6 kinds of zone in these four pictures).
- **H2** `[M]` **Where it is unsure**: (1) line or no line on the crane's flight feathers (3-6 mm own bodies in print style); (2) shared fill or a shaded piece per scale for 7.5 mm koi scales; (3) flat or shaded petals; (4) hairlines inside plumes and petals; (5) tassel strands, which flip with the cloth; (6) rope and foam lobes, which have no cases.
- **H3** `[M]` **Size moves the result.** At half size (125 mm) the crane's flight feathers are 1.5-3 mm (line dropped, N2f; satins stay), its coverts 2-3.5 mm and small feathers 1-1.5 mm (shared fill; the net of the small feathers falls under N0), the wave stripes under 1 mm (lines only); koi scales about 4 mm stay W1.

### Inferences

- `[?]` For the crane the tree puts the owner's two alternatives side by side and cannot rank them from the data: with lines the best-supported build is own satins with a tapering part line (W2), without lines satins that touch and are raised (W3). Both are documented on sewn cranes at this feather width (3.0-3.9 mm).
- `[?]` The light-line pictures (camellia, navy koi) are where a plate would be most tempting for a program (sew cream first, dark on top). The cases say the opposite order is the trade's habit.

### Gaps

Nothing here was sewn. The zone inputs are read by eye; a program's own measures of `TILING` and `FREE_TIPS` may put the navy feather bands or the wave stripes on the other side of a threshold.

## 6. What cannot be decided from the picture and must be asked

### Takeaway

Seven answers change the way; the picture holds none of them. The first (keep the drawn lines or not) flips the result for every own-body zone of a print-like picture; the second and third (tones, cloth) decide between the remaining lineless ways.

### Cited findings

| Ask | Why the picture cannot say | What changes | Evidence |
|---|---|---|---|
| Q1. Shall the drawn contour lines stay visible as lines, or may the thread direction and tone replace them? | In print-like artwork the line is kept in 11 of 20 zones; on own bodies the makers split (one studio 3 of 25, the others 15 of 21) | W2 against W3 or W4 for flight feathers, petals, blades; W1 against W6 for scales and small feathers | C16, C17, D3, D4 |
| Q2. How many thread colours per thing (one, two, three or more)? | The artwork is flat colour; shading is added by the maker | one tone: W3/W4 with relief; three or more: shaded W2 or W6; marks 3.4 against 4.1 | C22 |
| Q3. Which cloth (colour, tone)? | Not in the artwork | void needs a cloth that reads as the line; white pieces on light cloth need a line or relief; light lines on dark cloth | C20; `ek_lotus_dark_rim`, `bt_hf_rabbit` |
| Q4. Final size on the garment? | The file has pixels, not millimetres | piece widths: satin up to 8 mm, line kept more often from 5 mm, pieces dropped under about 1 mm | C9-C12, C15 |
| Q5. Lines as drawn (navy, black) or softened to a darker tone of the piece? | Makers recolour: of 110 A zones whose drawn inner lines were sewn, 18 are recoloured, 15 thickened, 4 thinned | line colour; with marks: dark 64 % at mark 2, 39 % at mark 5 | C25, C26 |
| Q6. May parts stand up (padding, raised satin), and is the piece worn and washed? | Use is not in the picture | long satins over 7-8 mm and raised claws snag; W3 by relief needs padding | C8, C9 |
| Q7. Which things are the main things? | Makers keep lines on the animal and drop them on plants and water of the same card | per-zone line decision | C17 (`bt_hf_crane` against `bt_hf_pine`) |

### Gaps

No case records what the customer was asked. The questions are read backwards from where the makers split.

## Contradictions between sources

- **Earlier note against this count.** `grain_cases_seen.md` gives "at 6 mm and below 46 of 68 zones run across or slanted", read as "narrow pieces get satins". My tables agree on the stitch (C9) but not on the step to a rule "under 6 mm: satin per piece": between 1.5 and 8 mm one fill with lines occurs 22 times and an own body with line 27 times (T3).
- **Same maker, same subject, both answers** (not errors of coding): `pf_phoenix_wing` W1 and `pf_phoenix_tail` W4; `ek_lion_peony_red` (line in silver) and `ek_lion_peony_white` (bare cloth); `ec_polis_eagle_red` (white run round the red eagle) and `ec_polis_eagle_gold` (none: "yellow on dark blue needs no contour"); `bt_hf_redcloud` (one field, curls as line) and `bt_hf_cloud2` (own fan of stitches per curl, line kept).
- **Marks against frequency.** For scales W1 on one flat fill is the most frequent way (26 of 57 machine zones) and also holds the lowest-marked koi (`EK-KOI-RED` 2); the two mark-5 pieces go another way (`EL-KOI`, `IG-YINYANG`). Frequent is not the same as best.
- **Cloth.** `grain_cases_seen.md` counts "gap or ground" as a means of separation in 48 % of lineless zones; counting only the MAIN means (first named) I get 52 voids in 121 lineless own-body zones of A (43 %), and a plate in 12.
- **Case files against public machine files.** (1) Lineless own bodies touch in 104 of 184 machine zones of the case files (57 %; cloth between in 61, a plate in 19), but in 83-84 % of the lineless groups of the public files (cloth 12-14 %). Possible causes, none tested: the case files were collected to show grain; a photograph cannot tell a hairline of cloth from the shadow at a seam; my measure of the files does not count pieces more than 1.6 mm apart as neighbours. (2) The case files show cloth between pieces mostly below 2.5 mm (C11); the public files show no effect of the width (F4) and an effect of the angle instead (F3). (3) A plate in the line colour: 16 zones in the case files, none that holds on inspection in 357 public designs.
- **One maker, one bird, two answers.** E-Shishu Kobo sews its print-style birds as satins per feather without a line (`ek_crane_feathers`, `ek_hawk_feathers`, `ek_seaeagle_feathers`) and cranes drawn in pen as one fill with lines (`bt_hf_crane`, `bt_pic_crane`, `g_crane_wing`). Embroidery Legacy's crane keeps a part line on own satins (`EL-OK1-CRANE`). The artwork's style, not the bird, goes with the difference; the customer's wish is not recorded.
- **A against B for hair.** Own body 9 of 44 in A against 7 of 14 in B machine: A holds many cartoons with drawn strands, B holds dragons and lions with ribbon locks.

## Rules a program can use

Strength: **strong** = 30 zones or more behind it, holds without the largest maker, interval clear of one half; **medium** = 10-30 zones or intervals that touch one half; **weak** = under 10 zones, one maker, or my translation of a family into geometry; **none** = no case. Widths are of ONE piece at the sewn size unless "design" is written.

| # | IF | THEN (way and settings) | WHY | Strength | Sources |
|---|---|---|---|---|---|
| P1 | the artwork draws no line between the pieces | sew no line; part the pieces by tone, direction, cloth | a line is added in 6 of 42 zones only | strong | C16; `es_amabie_flat_hair`, `it_horse_trace` add one |
| P2 | lines drawn AND style is pen drawing or cartoon | sew the line (W1 or W2), dark as drawn | kept in 83 of 98 zones; dark in 82-83 % | strong | C16, C25 |
| P3 | lines drawn AND style is print-like or sukajan | pieces on a SHARED fill: sew the line (W1). OWN bodies: ASK; without an answer a part line that tapers (P25) for pieces of 3 mm and more, none below (P13) | W1 is the commonest way of the style (A 10 of 37 zones, B machine 31 of 82); own bodies carry a line in 18 of 46, and the makers split: the Japanese studio 3 of 25, the others 15 of 21 | shared medium; own bodies weak | D3, TS2b, C16, C17 |
| P4 | lines drawn AND logo or mascot with bold line (1 mm and more) round small tufts, spikes, bars | plate in the line colour first, satins on top with the plate showing (W5) | 4 of 11 logo zones, 3 of 9 bold-line zones; 10 of 16 plates from one studio; no true plate in 357 public designs | weak | `ig_duck`, `ig_tiger`, `ig_bandit_scarf`, `ig_panda_laurel`, `ig2_owl_face` |
| P5 | fur, or hair as a mass, or down without drawn feathers | one field of strokes in 2 or more tones (W6); in cartoons one fill with strand lines (W1) | own body 5-7 % (fur) | strong | C1, C6 |
| P6 | many small pieces tiling an area: coverts, small body feathers (piece 2-7 mm, area at least 3 pieces wide) | one fill for the area, pieces drawn by lines on top (W1), or by tone only (W6) if no line is wanted | own body 7 % (A, 2 of 27) and 19 % (B, 8 of 43) | strong | C2; `EL-OK1-CRANE` coverts, `es_vulture_wing`, `es_owl_tufts` |
| P7 | scales | one fill shaded along the body, net on top (W1); net as one run 0.25-0.4 mm or satin 0.5-0.8 mm | W1 in 26 of 57 machine zones; own body 18-19 % | medium | C3; `EL-OK2-KOI`, `X55-317`, `ek_dragon_scales` |
| P8 | scales 5 mm and more, 3 tones allowed, not a cartoon | each scale its own shaded piece, line last (W2); dark scales: dark fill and a light rim satin 0.8-0.9 mm | the two mark-5 koi and dragon pieces | weak | `EL-KOI`, `IG-YINYANG`, `X55-672` |
| P9 | long narrow pieces with tips of their own: flight feathers, tail plumes, blades, ribbon locks, 1.2-8 mm wide | own body per piece, satin across or slanted; neighbours at different angles | own body 58 % (A), 67 % (B), 77 % (hand), 6 of 12 where lines are drawn; satin in 68 of 81 own bodies of 1.5-8 mm; public files: grouped satins 1.6-2.7 mm (quartiles), none above 6.5 mm | medium | C4, C9, D4, F7 |
| P10 | separate small pieces: leaflets, florets, claws, tongues, 1.2-8 mm | one satin per piece (W3 or W4; W2 if P2) | petals 74 %, leaves 75 %, foam 60-73 % own body | strong | C5, C8 |
| P11 | own body, piece 8-15 mm | fill, or two satin halves split at the midrib | satin in 4 of 12 | medium | C9; `es_daisy_petals`, `ek_hydrangea_leaf` |
| P12 | own body, piece over 15 mm | fill with shading (long-and-short), 2-4 tones | satin in 0 of 7 | medium | C9; `ek_peony_pink_rim`, `CN01`, `CN03` |
| P13 | own body, piece under 3 mm, style not pen or cartoon | drop the drawn line | line kept in 5 of 32 | medium | C10 |
| P14 | own body, piece 5 mm and more, line drawn | keep the line (W2) | kept in 11 of 22 at 5-8 mm, 14 of 20 above | medium | C10 |
| P15 | lineless own bodies of one colour that run near-parallel, or lie free on the cloth, or are under 2.5 mm wide | bare cloth between them (W4), 0.3-1.2 mm | case files: void or plate in 16 of 23 below 2.5 mm, W4 median width 2.9 mm; public files: cloth between in 32 % of groups under 15 degrees against 3 % at 45 degrees and more, narrow gaps 0.9 mm (0.8-1.2); width shows no effect there | medium | C11, F3, F4, F5 |
| P16 | lineless own bodies that differ in colour, or can differ in angle by 30 degrees or more, or may be padded | let them touch (W3) | case files: 30 of 54 touch at 2.5 mm and above; public files: touching is 66-72 % of all border length and 94-97 % of groups at 45 degrees and more | medium | C11, F1, F3; `EK-CRANES`, `ek_hawk_feathers` |
| P17 | a LIGHT line between DARK pieces | dark fill first, light satin or run on top, sewn last (W1 or W2, light line) | light plate under dark pieces: 1 zone of 903 | medium | `EL-OK1-CRANE` (white edge 0.8-0.9 mm on black), `EL-KOI`, `EK-GREATWAVE260`, `EK-SENNIN` |
| P18 | waves as bands or stripes | fill with lines on top, line light (W1); hand manner: satin per band with a pale line between (W2) | W1 12 of 36 machine wave zones, light line 13 of 22 | medium | C7 |
| P19 | foam claws, curls | one raised satin per claw, 0.9-1.75 mm wide, no line (W3) | 9 of 16 machine foam zones | medium | C8 |
| P20 | petals, leaves in botanical or painted style | no dark line; darker tone of the piece or a light rim, or none | dark in 2 of 15 botanical line zones; petals own or light line 48 of 75 | medium | C25 |
| P21 | piece under 1 mm | no body: single run, texture of the fill, or left out | smallest satins on record 0.55-1.0 mm | weak | C12 |
| P22 | design under about 100 mm and pieces under 2 mm | pieces may be merged (W8) | all 13 sized W8 cases are 25-96 mm; marks lowest (2.5) | weak | C15 |
| P23 | 3 or more thread tones allowed for a thing | shade it (W6, or W2 with shaded pieces) | mean mark 4.1 against 3.4 with one tone | medium (one viewer) | C22 |
| P24 | only one thread colour for a thing | own satins parted by angle, relief or cloth (W3, W4) | W3 in 36 of 115 one-tone zones, W1 18, W9 17 | medium | C22; `EK-CRANES`, `EK-PHOENIX-CORAL` |
| P25 | any sewn line between feathers in a piece meant to look alive | taper it (about 1 mm to 0.3-0.4 mm) and let it stop; not an even outline | marks 4-5 against 2 inside the same way | weak (5 pieces, one viewer) | C24 |
| P26 | long cells that end on ONE common edge or are only lines inside one shape: fin rays, folds, wood grain, stripes | one fill running along the rays, lines on top (W1); where rays come closer than 1.5 mm every second one stops | fins: own body 4 of 26, W1 11 of 26, with drawn lines W1 4 of 4; public files: all 4 fish designs | medium | TS1, F9; `ek_kuniyoshi_fish`, `g_raft_fins` |
| P27 | drawn lines thinner than 0.3 mm or closer than 1.5 mm inside one piece (barbs of a plume, hairlines on a petal) | do not sew each: run the stitches along them, blend a second tone, keep every second or third as a single run or as a seam between satin segments | a line parallel to satin stitches sinks; no case records this | none (inference) | section 4, Inferences |
| P28 | twisted rope; cloud-shaped lobes of foam | no evidence. Default: one body with lines on top (rope: satin across with stitches slanted at the twist angle, twist lines on top; lobes: fill following the curl, contour kept) | 3 rope zones (2 patterned fills, 1 satin per strand); foam cases are finger-shaped claws | none | `ek_dragonround_rope`, `bt_hf_rope` |

## What could not be opened or done

- No web page was needed; none was opened. Unclear fields were settled from the notes inside the case files.
- The photographs behind the case files were not looked at again, so every `[P]` here is the earlier viewer's eye, re-read by me.
- Not done: no zone of the four paintings was segmented by a program (inputs read by eye on a 5 mm grid); the geometric inputs of the tree (`TILING`, `FREE_TIPS`, `ELONG`) were not tested on cases with known answers; nothing was sewn. In the machine files only 18 of 357 designs were checked on pictures; 3 files could not be read within the 3 GB memory limit and 53 were outside the stitch-count limits (300 to 150,000).

## Sources

Case files (local): `/home/user/woong/research_notes/결로 표현하는 자수 규칙집/grain_cases.json` and its note `grain_cases_seen.md`; `/home/user/woong/research_notes/결을 살리는 고급 자수 기법/cases_animals_water.json` with `cases_animals_water.md`; `cases_flowers_leaves.json` in the same folder; earlier measurement note `/home/user/woong/research_notes/결로 표현하는 자수 규칙집/measured_grain_in_real_files.md`. Machine files: the 507 paths in `/tmp/claude-0/s/364799766322/scratchpad/travel/uniq.txt` (public files; their origin is listed in the earlier measurement note).

Case ids named in this note (110), with the file they come from ([A] `grain_cases.json`, [B1] `cases_animals_water.json`, [B2] `cases_flowers_leaves.json`), the maker and the page each was seen on. **(!)** marks pages of embroiderylegacy.com: that site carries a card-stealing script on its checkout pages; the pages were read as text by the earlier viewers, nothing was run, and nobody should buy there.

- `bl_eel_weed` [A] E-Shishu Kobo: https://eshisyu.com/?p=37569
- `bl_greatwave98` [A] E-Shishu Kobo: https://eshisyu.com/?p=49584
- `bt_butterfly` [A] Bernina: https://softwarehelp.bernina.com/en/MainHelp/PART_Automatic/automatic/automatic-8.htm
- `bt_em_carousel_mane` [A] Erich Campbell: https://embrilliance.com/archives/3755
- `bt_hdd_monarch_wings` [A] HDD (GitHub): https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/mariposa2.svg
- `bt_hf_bamboo` [A] E-Shishu Kobo: https://eshisyu.com/?p=22074
- `bt_hf_cloud2` [A] E-Shishu Kobo: https://eshisyu.com/?p=22074
- `bt_hf_crane` [A] E-Shishu Kobo: https://eshisyu.com/?p=22021
- `bt_hf_cuckoo` [A] E-Shishu Kobo: https://eshisyu.com/?p=22053
- `bt_hf_paulownia_flower` [A] E-Shishu Kobo: https://eshisyu.com/?p=22133
- `bt_hf_phoenix` [A] E-Shishu Kobo: https://eshisyu.com/?p=22133
- `bt_hf_pine` [A] E-Shishu Kobo: https://eshisyu.com/?p=22021
- `bt_hf_plum` [A] E-Shishu Kobo: https://eshisyu.com/?p=22033
- `bt_hf_rabbit` [A] E-Shishu Kobo: https://eshisyu.com/?p=22088
- `bt_hf_redcloud` [A] E-Shishu Kobo: https://eshisyu.com/?p=22074
- `bt_hf_riceblade` [A] E-Shishu Kobo: https://eshisyu.com/?p=22088
- `bt_hf_rope` [A] E-Shishu Kobo: https://eshisyu.com/?p=22021
- `bt_hf_tail` [A] E-Shishu Kobo: https://eshisyu.com/?p=22120
- `bt_hf_warbler` [A] E-Shishu Kobo: https://eshisyu.com/?p=22033
- `bt_hf_wisteria_buds` [A] E-Shishu Kobo: https://eshisyu.com/?p=22053
- `bt_hf_yellowwing` [A] E-Shishu Kobo: https://eshisyu.com/?p=22120
- `bt_pic_crane` [A] E-Shishu Kobo: https://eshisyu.com/?p=23037
- `bt_timmy_skirt` [A] Atelier Chimiko: https://misinsisyu.com/?p=21169
- `ec_polis_eagle_gold` [A] Erich Campbell: https://www.erichcampbell.com/how-to-make-patches-embroidery-machine/
- `ec_polis_eagle_red` [A] Erich Campbell: https://www.erichcampbell.com/how-to-make-patches-embroidery-machine/
- `ek_cherry_petals` [A] E-Shishu Kobo: https://eshisyu.com/?p=13088
- `ek_crane_feathers` [A] E-Shishu Kobo: https://eshisyu.com/?p=51439
- `ek_dragon_scales` [A] E-Shishu Kobo: https://eshisyu.com/?p=61883
- `ek_dragonround_rope` [A] E-Shishu Kobo: https://eshisyu.com/?p=51316
- `ek_fire_dragon_mane` [A] E-Shishu Kobo: https://misinsisyu.com/?p=27375
- `ek_greatwave_foam` [A] E-Shishu Kobo: https://eshisyu.com/?p=61883
- `ek_hawk_feathers` [A] E-Shishu Kobo: https://eshisyu.com/?p=38182
- `ek_hydrangea_leaf` [A] E-Shishu Kobo: https://eshisyu.com/?p=38141
- `ek_kiku_spider` [A] E-Shishu Kobo: https://eshisyu.com/?p=38102
- `ek_kiku_thick` [A] E-Shishu Kobo: https://eshisyu.com/?p=38085
- `ek_kuniyoshi_fish` [A] E-Shishu Kobo: https://eshisyu.com/?p=37431
- `ek_lion_mane` [A] E-Shishu Kobo: https://misinsisyu.com/?p=25675
- `ek_lion_peony_red` [A] E-Shishu Kobo: https://misinsisyu.com/?p=25675
- `ek_lion_peony_white` [A] E-Shishu Kobo: https://misinsisyu.com/?p=25675
- `ek_lotus_dark_rim` [A] E-Shishu Kobo: https://eshisyu.com/?p=12886
- `ek_peony_pink_rim` [A] E-Shishu Kobo: https://eshisyu.com/?p=12850
- `ek_perch` [A] E-Shishu Kobo: https://eshisyu.com/?p=51416
- `ek_seaeagle_feathers` [A] E-Shishu Kobo: https://eshisyu.com/?p=38182
- `ek_white_tiger` [A] E-Shishu Kobo: https://misinsisyu.com/?p=25675
- `es_amabie_flat_hair` [A] E-Shishu Kobo: https://eshisyu.com/?p=25733
- `es_daisy_petals` [A] E-Shishu Kobo: https://eshisyu.com/?p=25791
- `es_greenowl_feathers` [A] E-Shishu Kobo: https://eshisyu.com/?p=26747
- `es_owl_tufts` [A] E-Shishu Kobo: https://eshisyu.com/?p=25733
- `es_parrot_wing` [A] E-Shishu Kobo: https://eshisyu.com/?p=25733
- `es_phoenix_char` [A] E-Shishu Kobo: https://eshisyu.com/?p=26747
- `es_sunflower_petals` [A] E-Shishu Kobo: https://eshisyu.com/?p=25808
- `es_vulture_wing` [A] E-Shishu Kobo: https://eshisyu.com/?p=26713
- `g_crane_wing` [A] E-Shishu Kobo: https://eshisyu.com/?p=22378
- `g_matoi_leaves` [A] E-Shishu Kobo: https://eshisyu.com/?p=37602
- `g_raft_fins` [A] E-Shishu Kobo: https://eshisyu.com/?p=37408
- `ig2_fuego_stalks` [A] Ignition Drawing: https://ignitiondrawing.com/Digitizing
- `ig2_owl_face` [A] Ignition Drawing: https://ignitiondrawing.com/Digitizing
- `ig_arch_trees` [A] Ignition Drawing: https://ignitiondrawing.com/Digitizing
- `ig_bandit_scarf` [A] Ignition Drawing: https://ignitiondrawing.com/Digitizing
- `ig_duck` [A] Ignition Drawing: https://ignitiondrawing.com/Digitizing
- `ig_lindbergh_eagle` [A] Ignition Drawing: https://ignitiondrawing.com/Sewoutsample
- `ig_panda_laurel` [A] Ignition Drawing: https://ignitiondrawing.com/Digitizing
- `ig_tiger` [A] Ignition Drawing: https://ignitiondrawing.com/Digitizing
- `it_horse_trace` [A] Itonoho: https://itonoho.com/photo-trace/
- `it_pegasus_mane` [A] Itonoho: https://itonoho.com/wp-content/uploads/2026/03/service02.jpg
- `ms_line_flower` [A] ms'STUDIO: https://misinsisyu.com/?p=10876
- `pf_bluebird_wing` [A] maker not named: https://github.com/w4g3n3r/embroidr
- `pf_phoenix_tail` [A] maker not named: https://github.com/w4g3n3r/embroidr
- `pf_phoenix_wing` [A] maker not named: https://github.com/w4g3n3r/embroidr
- `yk_waves` [A] unknown Japanese workshop: https://misinsisyu.com/?p=27375
- `EK-CRANES` [B1] E-Shishu Kobo: https://eshisyu.com/?p=51439
- `EK-GREATWAVE260` [B1] E-Shishu Kobo: https://eshisyu.com/?p=61883
- `EK-KOI-RED` [B1] E-Shishu Kobo: https://eshisyu.com/?p=51103
- `EK-PHOENIX-CORAL` [B1] E-Shishu Kobo: https://eshisyu.com/?p=51439
- `EK-ROOSTERS` [B1] E-Shishu Kobo: https://eshisyu.com/?p=51439
- `EK-SENNIN` [B1] E-Shishu Kobo: https://misinsisyu.com/?p=11654
- `EK-SHISHI` [B1] E-Shishu Kobo: https://misinsisyu.com/?p=25675
- `EL-CRANE-GOLD` [B1] Embroidery Legacy: https://embroiderylegacy.com/product/embroidery-design-crane-flying/ **(!)**
- `EL-CRANE-ORD` [B1] Embroidery Legacy: https://embroiderylegacy.com/product/embroidery-design-crane/ **(!)**
- `EL-DOLPHIN-ORD` [B1] Embroidery Legacy: https://embroiderylegacy.com/product/embroidery-design-dolphin-playing-in-waves-br-3-87w-x-4-99h/ **(!)**
- `EL-EAGLE-ORD` [B1] Embroidery Legacy: https://embroiderylegacy.com/product/embroidery-design-eagle-br-6-95w-x-4-89h/ **(!)**
- `EL-EGRET-ORD` [B1] Embroidery Legacy: https://embroiderylegacy.com/product/embroidery-design-egret-and-bull-rushes-br-2-52w-x-3-82h/ **(!)**
- `EL-KOI` [B1] Embroidery Legacy: https://embroiderylegacy.com/product/embroidery-design-embroidery-art-japanese-koi-3-sizes/ **(!)**
- `EL-KOI-WAVES-ORD` [B1] Embroidery Legacy: https://embroiderylegacy.com/product/embroidery-design-koi-waves-and-flowers-br-9-64w-x-5-62h/ **(!)**
- `EL-OK1-CRANE` [B1] Embroidery Legacy: https://embroiderylegacy.com/product/embroidery-design-okinawa-1-crane/ **(!)**
- `EL-OK2-KOI` [B1] Embroidery Legacy: https://embroiderylegacy.com/product/embroidery-design-okinawa-2-koi-fish/ **(!)**
- `EL-OK6-GEISHA` [B1] Embroidery Legacy: https://embroiderylegacy.com/product/embroidery-design-okinawa-geisha-girl/ **(!)**
- `EL-OK9-SWALLOW` [B1] Embroidery Legacy: https://embroiderylegacy.com/product/embroidery-design-okinawa-bird-with-bamboo/ **(!)**
- `EL-PARROT` [B1] Embroidery Legacy: https://embroiderylegacy.com/product/embroidery-design-parrot-with-drink-5-sizes/ **(!)**
- `IG-LINDBERGH` [B1] Ignition Drawing: https://ignitiondrawing.com/Sewoutsample
- `IG-TIGER-LOGO` [B1] Ignition Drawing: https://ignitiondrawing.com/Digitizing
- `IG-YINYANG` [B1] Ignition Drawing: https://ignitiondrawing.com/Awards
- `ITO-DRAGON` [B1] Itonoho: https://itonoho.com/embroidery-work/
- `KR-BADGE-2CRANES` [B1] unknown: https://koreascience.kr/article/JAKO202428457648488.pdf
- `KR-PILLOW-RED` [B1] unknown: https://koreascience.kr/article/JAKO201013363798333.pdf
- `KR-ROBE-WAVES` [B1] unknown: https://koreascience.kr/article/JAKO201336447760505.pdf
- `KR-SPOONCASE` [B1] unknown: https://koreascience.kr/article/JAKO201013363798333.pdf
- `LK-SHORI` [B1] Love Kimono Shishu: https://misinsisyu.com/?p=7946
- `UK-COLOREEL-DRAGON` [B1] Mafalda de Moura Barreiros: https://www.images-magazine.com/mafalda-de-moura-barreiros-anatomy-of-an-embroidery/
- `UK-DRAGON-SEQ` [B1] Pete Tarrant: https://www.images-magazine.com/anatomy-of-an-embroidery-chinese-dragon/
- `UK-EAGLE-MS` [B1] Master Stitch: https://www.images-magazine.com/anatomy-of-an-embroidery-4/
- `X55-2032` [B1] 55xiu: https://www.55xiu.com/2032.html
- `X55-2050` [B1] 55xiu: https://www.55xiu.com/2050.html
- `X55-317` [B1] 55xiu: https://www.55xiu.com/317.html
- `X55-672` [B1] 55xiu: https://www.55xiu.com/672.html
- `CN01` [B2] 55xiu: https://www.55xiu.com/1411.html
- `CN02` [B2] 55xiu: https://www.55xiu.com/439.html
- `CN03` [B2] 55xiu: https://www.55xiu.com/230.html
- `CN05` [B2] 55xiu: https://www.55xiu.com/464.html
- `FO05` [B2] forum gallery: https://forum.embroideres.com/photos/photo/5322-embroidered-towel-with-beautiful-rose-design/
