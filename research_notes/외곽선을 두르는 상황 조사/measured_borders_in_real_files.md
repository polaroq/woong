# Borders around fills, measured in real design files

_Question: where do people who digitize by hand finish the edge of a fill with a satin (or zigzag, or running-stitch) border, and where do they leave it without one? Measured on 2026-12-27 from files on disk. No web source is used._

**Where each number comes from.** All scripts are in `/tmp/claude-0/s/364799766322/scratchpad/border_measure2/` (scratch folder, not kept with the project). Tags in brackets:

| Tag | Output | Command (run in that folder) |
|---|---|---|
| R§n | `out/report.txt`, section n | `python3 -I run_corpus.py out/data 0.5`, then `python3 -I report.py out/data > out/report.txt` |
| X-A … X-F | `out/extra.txt`, section A … F | `python3 -I extra.py out/data > out/extra.txt` |
| Y1 … Y5 | `out/extra2.txt`, section 1 … 5 | `python3 -I extra2.py out/data > out/extra2.txt` |
| M | printed | `python3 -I check_machine.py` |
| B | printed | `python3 -I blackparts.py` |
| P | pictures in `out/ov/` | `python3 -I overlay.py out/data out/ov/main 6 4 330 main`, `python3 -I jagview.py out/data out/ov/jag.png 3,275,28` |

A number after a design name, as in wolf (30), is its number in the design list at the end, where the full path stands.

## Short answer

1. **Outlining is a style of the whole design.** Of 62 designs with area fills, 19 have a satin on at least 90% of all fill edges and 24 have practically none (6 of these 24 use a running-stitch outline instead). 19 are mixed. [R§5]
2. **An outlined design is outlined everywhere:** toward bare cloth, toward other colours, between two fills of equal colour, and around every spike. Of 37 designs that have both a silhouette and inner joints, 11 border both, 13 border neither, and 4 border the whole silhouette but not all inner joints. [X-A]
3. **A dark fill that is its own silhouette is mostly left without a border.** Of 99 dark fills, 65 have nothing, 10 have a satin in their own colour, 8 have a satin in another colour. The median design has 0%. Where no contrasting line is sewn, an own-colour satin covers 13% of the edge, for dark and for other fills alike. [X-E, R§2, Y5]
4. **A satin in the fill's own colour exists, but in special places:** small round parts (eyeballs, irises, dots, discs), a patch ring, lace, and designs that have only one thread colour. It is found on 53 fills in 13 designs, and 41 of the 53 have no sharp corner at all. [Y2]
5. **Spiky edge plus own-colour satin: not one example.** Spiky edges carry a drawn line in another colour (5 designs) or no satin (7 designs; two of these have a running stitch on part of the spikes). One more design has an own-colour hairline of 0.25 mm. [R§4, Y5]
6. **A shade next to a similar shade is mostly left without a border:** 72.8% of 1,092 mm has nothing. [R§1]

These are frequencies in hobby and community work. They show what people did, not what sews best. See "What these numbers cannot support".

## Corpus and method

### Takeaway

64 designs, one file per artwork, 33 of them by two authors. The sewing objects are known exactly, because the files are Ink/Stitch SVGs.

### Cited findings

**Corpus**
- 64 main designs, plus 18 further versions of the same artworks. The versions are used only in section 8. [`python3 -I corpus.py`]
- By source: OttiKarotti/Stitch 22, manderly/embroidery 11, Ink/Stitch website 24, others 7 (kube, trotro, sloth, eyes, pvps, badum, hackaday). [R§0]
- 573 fills of 10 mm² or more. 106 of them are "line-like" (thin bands used as lines), which leaves 467 area fills. [R§0]
- Outer edge of these fills: 39,047 mm. 3,987 mm (10.2%) lies hidden under a later object. Visible: 35,060 mm, of which 28,884 mm belongs to area fills. **The tables use these 28,884 mm unless they say otherwise.** [R§0]

**Method**
- The outer edge of every fill is walked in steps of 0.1 mm on the exact vector shape. The task asked for a raster of 10 px/mm; this is the same step without pixel noise.
- *Beyond the edge:* bare cloth means no other object within 0.6 mm beyond the edge, or beyond the border where there is one.
- *Border:* a satin column or zigzag stroke counts when its band touches the edge within 0.5 mm and runs within 35° of the edge direction. A running stitch counts within 1.0 mm. "Run only" means a running stitch and no satin.
- *Not a border:* satin wider than 4.5 mm, and short thick satin shapes (2.5 mm or wider, shorter than 6 widths). These are areas.
- *Same colour:* CIE76 ΔE below 10. *Dark:* luma below 0.25 (Rec. 601 on the sRGB values).
- *Sharp corner:* a turn of more than 55° within 2 mm. *Jagged stretch:* at least 4 sharp corners in a row that alternate between tip and notch, with tips no more than 12 mm apart.
- A border on a joint between two fills counts for both fills.

**Checks**
- A drawing with known answers passes (`python3 -I test_synthetic.py out/synthetic.svg`). A border reads about 1.5 mm too long where it turns a corner.
- The classification was drawn over all 64 designs and looked at once. 20 designs were looked at again after the last changes. [P]
- In old files (Ink/Stitch version 0) a zigzag is not written down; it follows from a rule of the program. The machine files saved next to those SVGs confirm it: in 11 of 13 files the strokes are stitched as zigzag, with 4.3 to 10.2 crossings per mm. Exceptions: two strokes of erica are missing in its machine file, and two files (trinth 73, ears 91) differ in size from their SVG and could not be compared. [M]
- Other tolerances hardly matter. Total satin share with 0.2 / 0.5 / 1.0 mm: 32.2 / 33.1 / 33.7%. Counting fills from 1 mm² instead of 10 mm²: 32.5%. [`report.py out/data_t02`, `out/data`, `out/data_t10`, and `report.py out/data 1`]

**Left out**
- Pure parameter demos, hoop templates, documentation graphics, cross stitch, lettering, and about 20 near-identical butterflies (one is kept, 212).
- SVGs without any Ink/Stitch attribute and without a machine file, because nothing shows how they were meant to be sewn.
- In `border_measure/dl/`: `borisnimcevic_credit_card_embroidery` and `scharss_inkstitch` (packaging, icons, one card-sized single fill).

## 1. How much fill edge carries a border: toward bare cloth, toward another fill?

### Takeaway

One third of the visible fill edge carries a satin or zigzag, 13% a running stitch, and a little over half nothing. Whether bare cloth or another fill lies beyond makes no difference.

### Cited findings

| Edge toward | mm | satin / zigzag | run only | nothing | satin share per design: mean / median (designs) | designs ≥80% / 5–80% / <5% |
|---|---|---|---|---|---|---|
| **all** | 28,884 | **33.1%** | 13.1% | 53.8% | 44.8 / 28.2 (62) | 21 / 17 / 24 |
| **bare cloth** | 17,689 | **32.5%** | 11.5% | 56.0% | 45.5 / 28.3 (61) | 23 / 13 / 25 |
| **another fill** | 10,700 | **32.5%** | 16.0% | 51.5% | 48.5 / 41.8 (37) | 15 / 8 / 14 |
| – of the same colour | 5,710 | 33.3% | 17.4% | 49.3% | 61.2 / 99.7 (25) | 15 / 2 / 8 |
| – of a similar shade (ΔE 10–30) | 1,092 | 18.6% | 8.6% | 72.8% | 37.8 / 1.1 (8) | 3 / 0 / 5 |
| – of a clearly different colour | 3,898 | 35.1% | 16.0% | 48.9% | 42.7 / 13.7 (25) | 9 / 5 / 11 |
| a satin object | 496 | 70.1% | 8.5% | 21.4% | 43.5 / 13.7 (5) | 2 / 1 / 2 |
| _apart: line-like fills_ | 6,176 | 28.5% | 8.6% | 62.9% | 42.2 / 36.7 (28) | 9 / 6 / 13 |
| _apart: holes in area fills_ | 2,262 | 46.5% | 2.1% | 51.4% | 48.0 / 42.3 (19) | 7 / 5 / 7 |

[R§1]

**The author matters far more than the edge** [R§1]

| Source | bare cloth: satin (run), median design | another fill: satin (run), median design |
|---|---|---|
| OttiKarotti | 52.5% (4.8%), 100% | 52.5% (8.6%), 99.9% |
| manderly | 53.2% (0%), 52.1% | 75.2% (0%), 89.8% |
| Ink/Stitch website | 12.5% (21.3%), 0% | 10.2% (29.7%), 0% |
| others | 44.8% (0%), 50.0% | 9.0% (0.5%), 0.4% |

- **Hairlines.** 15.1% of the satin length is drawn less than 0.4 mm wide, nearly all of it in three designs: hobel (11) 734 mm, eyes (39) 454 mm, bdkj (5) 252 mm. Without them the satin share is 28.1% (bare 27.0%, another fill 28.2%). [R§1, X-D, Y5]
- **Picture-like designs only** (cartoon, animal, figure, patch: 46 designs, 19,734 mm): contrasting satin 23.9%, own colour 12.8%, hairline 2.3%, run 8.4%, nothing 52.6%. [Y3]

### Inferences

- What lies beyond the edge does not trigger a border.
- Pooled lengths are dominated by a few large designs. The per-design columns are the safer ones.

### Gaps

- The original artwork is not in the files. Whether a line was drawn there, or added by the digitizer, cannot be told.

## 2. Own colour or contrasting? Dark fills against other fills

### Takeaway

Two thirds of the borders contrast with the fill, one third has the fill's own colour. Dark fills are bordered clearly less often than other fills.

### Cited findings

**By edge length** [R§2]

| Fills | mm | contrasting satin | own-colour satin | run only | nothing | median design | designs ≥80% / 5–80% / <5% |
|---|---|---|---|---|---|---|---|
| **dark, all** | 6,689 | 15.4% | 11.0% | 2.1% | **71.5%** | 0% (27) | 7 / 4 / 16 |
| dark, toward bare cloth | 5,108 | 12.2% | 12.7% | 1.9% | 73.1% | 0% (25) | 7 / 3 / 15 |
| dark, toward another fill | 1,334 | 16.4% | 5.3% | 2.4% | 75.8% | 0% (12) | 4 / 0 / 8 |
| **others, all** | 22,195 | 25.3% | 9.9% | 16.4% | **48.4%** | 48.9% (51) | 21 / 10 / 20 |
| others, toward bare cloth | 12,580 | 25.4% | 10.2% | 15.4% | 49.0% | 65.2% (51) | 24 / 6 / 21 |
| others, toward another fill | 9,366 | 24.4% | 9.6% | 17.9% | 48.1% | 54.0% (34) | 14 / 7 / 13 |

With "dark" as linear luminance below 0.05 instead, "nothing" for dark fills is 69.7%.

**Where no contrasting satin is sewn, how often is there one in the fill's own colour?** [Y5]

| Edge without a contrasting satin | mm | own-colour satin | without hairlines | run only | nothing |
|---|---|---|---|---|---|
| all fills | 22,239 | **13.1%** | 12.0% | 17.0% | 69.8% |
| dark fills | 5,659 | **13.0%** | 13.0% | 2.5% | 84.5% |
| – of these toward bare cloth | 4,483 | 14.5% | 14.5% | 2.2% | 83.3% |
| other fills | 16,581 | 13.2% | 11.7% | 22.0% | 64.8% |
| joints between similar shades | 1,055 | 15.8% | 15.8% | 8.9% | 75.3% |
| jagged stretches | 1,010 | 5.2% | 0.5% | 21.5% | 73.3% |

**By number of fills** (treated means at least 80% of the visible outer edge) [X-E]

| Treatment | 99 dark fills (28 designs) | 350 other fills (51 designs) |
|---|---|---|
| nothing | **65** (66%), 18 designs | 128 (37%), 22 designs |
| contrasting satin | 8, in 4 designs: cowboys, chicken, eyes, creeper | 82 (23%), 20 designs |
| own-colour satin | 10, in 3 designs: panda 1, grubeyes 4, fsl 5 | 42 (12%), 10 designs |
| running stitch | 2, siebtraeger | 28, 8 designs |
| hairline | 1, hobel | 10, bdkj and hobel |
| mixed or partly | 13, 5 designs | 60, 20 designs |

- Dark fills with nothing: sloth (eye patches, nose), grumpycat (the whole cat), claws, prisma, boat, kegel, wolf (nose), bear (nose), istlogo, poppy, announce, inkscape (part), and the brows and eyeliner of all doll faces that are large enough to count. [X-E]
- Of the contrasting borders, 71.0% are dark and 83.3% are darker than their fill. 30.6% of all border length has the fill's own colour. [R§2]
- **Inside one design.** 17 designs have at least 15 mm of dark and 15 mm of other fill edge [R§2]:
  - 5 treat both alike: sloth and kegel (nothing), hobel and chicken (all), siebtraeger (run).
  - 7 border the others (49 to 100%) and leave the dark fills at 0%: wolf (30), baht (71), erica (72), trinth (75), vince (83), demondog (90), goblin (94).
  - 2 give the others a running stitch and the dark fills nothing or almost nothing: bear (156), poppy (260).
  - 2 border both in part: eyes (39), announce (120).
  - 1 does the opposite: inkscape (229), dark 35.8%, others 2.3%.
- **A joint between two colours, seen from the darker fill:** contrasting 14.4%, own colour 18.5%, run 12.2%, nothing 54.9% of 2,430 mm. If the darker fill is really dark (luma below 0.25): nothing 88.9% of 691 mm. [R§2]
- **Similar shades next to each other (ΔE 10–30), design by design** [X-C]: nothing in sloth (179 mm), wolf (231), poppy (345), blumen (46). A running stitch in siebtraeger (94). The black line in chicken (31). An own-colour zigzag in vince (95) and baby (73), where a pale blue iris lies on a white eyeball.

### Inferences

- A dark area without a drawn line is normally left as a plain fill.
- The seven designs that treat their own fills differently are the best sign of a real choice, because the author clearly knew how to make a border. Six of the seven are doll faces from one template by one author, so this is about two independent cases.

### Gaps

- **No example of a black area inside a black-outlined cartoon.** 13 designs have a black satin outline (doll faces not counted). Together they contain two black fills, of 2 and 3 mm². The nearest case is one dark grey fill of 116 mm² in hobel (11), which gets the black hairline like all others. Solid black parts are satin there, for example the pupils of trotro (2), 4.6 mm wide and 7 mm long, and they have no border. [B, X-B]

## 3. Every case of a satin in the fill's own colour

### Takeaway

It is used as a clean rim on small round parts, as a patch ring, as the skeleton of lace, or because the design has only one thread colour. In several other files a line of the same colour only happens to touch the fill.

### Cited findings

Fills of 10 mm² and more; at least 5 mm of contact. "Centre" is the distance of the border's centre line from the fill edge, positive outside. [R§3; what it is: P, X-F, Y2, Y4]

| Design, file | Fills, colour | mm of outer edge | Width mm | Centre | What was done |
|---|---|---|---|---|---|
| erica (72) `faces/Erica/face-erica.svg` | 9: white, brown `#6d4c2a`, red `#b33434` | 237.0 of 265.3 | 2.00 (1.05–2.00) | 0.00 | One zigzag object per eyeball, iris, catchlight and mouth part, directly after its fill. Brows and eyeliner have none of their own |
| vince (83) `faces/Vince/face-vince.svg` | 9: white, pale blue, red | 255.8 of 278.7 | 1.05 | 0.00 | same template |
| goblin (94) `faces/goblin/goblin-face.svg` | 9: white, orange, yellow, red | 252.0 of 278.0 | 1.50 | 0.00 | same template |
| baby (87) `faces/baby/face-baby-normal.svg` | 9: white, pale blue, red | 204.6 of 219.0 | 0.84 | 0.00 | same template |
| demondog (90) `faces/demon/demon-dog-face.svg` | 3: pale pink, red | 103.0 of 117.9 | 1.02 | 0.00 | same template, eyeballs and one mouth part |
| trinth (75) `faces/Trinth/face-trinth-fix-paste.svg` | 5: white, red | 81.0 of 130.4 | 1.05 | −0.08 | same template; the dark green irises have a light green zigzag instead |
| baht (71) `faces/Baht/face-baht-d.svg` | 1: red | 12.1 of 29.7 | 1.17 | 0.00 | one mouth part |
| ears (91) `faces/ear_fill.svg` | 2: pink | 188.2 of 202.2 | 2.45 | 0.00 | one-colour file; zigzag after each ear |
| grubeyes (96) `grubs/baby_grub_eyes.svg` | 4: **black** | 62.8 of 62.8 | 1.20 | 0.00 | one-colour file; four dots of 5 mm, each with a black zigzag |
| sunflower (269) `samples/contour-fill-sunflower.svg` | 1: blue | 122.6 of 122.6 | 2.01 | 0.00 | the 37 mm disc, against the petals, after all fills |
| announce (120) `40c3/announcement.svg` | 1: pale green | 29.0 of 29.0 | 1.00 | +0.11 | a round shape of 9 mm |
| friends (126) `40c3/friends.svg` | 3: green | 247.4 of 247.4, and 104.0 of holes | 1.00 | 0.00 | one-colour file; diamond, square, triangle and their eye holes. The circle has a running stitch |
| fsl (254) `samples/Bfly FSL.svg` | 5: near black | 475.6 of 475.6 | 1.17 | 0.00 | one-colour free-standing lace |
| panda (19) `Panda/Panda_Aufnäher.svg` | 1: **black** | 150.0 of 179.4, and 40.3 of holes | 2.50 | +0.99 | patch ring, sewn **before** the fill |
| bdkj (5) `BDKJ-Limburg/BDKJ-Limburg.svg` | 2: green | 256.5 of 256.5 | **0.25** | 0.00 | a hairline, after all fills. The only own-colour line on a jagged edge (52 mm) |
| cable (124) `40c3/cable.svg` | 4: green | 86.6 of 330.2 | 1.98 | +0.89 | one-colour line drawing; its lines touch the fills |
| luckycat (127) `40c3/luckycat.svg` | 1: green | 93.5 of 234.9 | 2.00 | +0.05 | same |
| inkscape (229) `inkscape-splash-1.4/inkscape_logo.svg` | 5: dark blue, beige | 40.7 of 366.7 | 1.71 | +0.33 | neighbouring satin strands of the same colour touch the fill |
| poppy (260) `samples/Pavot.svg` | 2: green | 13.6 of 236.8 | 1.70 | +0.49 | stem or vein touches the leaf |
| organize (135) `patch-blank/patch_organize.svg` | 2: **black** | 11.8 of 68.7 | 0.90 | +0.45 | satin before the fill, touches it |

- The 18 further versions repeat this: own-colour zigzag also in 73, 74, 77, 78, 79, 81, 86, 93 (doll faces) and 235 (Ink/Stitch logo). [R§3, R§7]
- **Size and shape.** Own-colour satin on at least half of the edge, hairlines not counted: 53 fills in 13 designs. Median thickness 9.0 mm (all area fills: 6.9). 41 of the 53 have no sharp corner (all area fills: 63 of 467). Jagged edge among them: 0 mm. [Y2]
- **Who.** 36 of the 53 are parts of doll faces, 14 are in one-colour files, 3 are single cases (panda, announce, sunflower). [Y2, Y4]

### Inferences

- In a file with several colours, an own-colour border was a choice only in the doll faces, sunflower, announce and panda. That is about four independent decisions (the hairline of bdkj not counted).
- The use fits "a round shape needs a clean rim", because tatami rows end in small steps on a curve. The files do not state the reason.

### Gaps

- No own-colour border was found on a dark cartoon area such as hair, a patch of fur or a shadow.

## 4. Jagged against smooth edges, and what covers the tips

### Takeaway

Spikes do not change the decision. A design with outlines keeps the line on its spikes; a design without outlines leaves them plain. Where a line follows spikes, one single column turns around each tip.

### Cited findings

| Stretch | mm | satin (own colour) | run only | nothing | designs ≥80% / 5–80% / <5% |
|---|---|---|---|---|---|
| jagged, outer edges | 1,197 | 20.0% (4.4%) | 18.2% | 61.8% | 5 / 0 / 6 |
| not jagged, outer edges | 27,687 | 33.7% (10.4%) | 12.9% | 53.4% | 21 / 17 / 24 |
| jagged, with holes | 1,521 | 21.1% (3.4%) | 14.3% | 64.6% | 6 / 0 / 7 |
| not jagged, with holes | 29,624 | 34.8% (10.2%) | 12.2% | 53.0% | 20 / 19 / 23 |

[R§4] Without hairlines, own-colour satin covers 0.4% of the jagged outer edge: 4.6 mm, one short contact in bdkj. [X-D, Y5]

| Sharp corners per 10 mm of edge | mm | satin | of that, own colour | nothing |
|---|---|---|---|---|
| none | 16,981 | 33.7% | **13.9%** | 52.3% |
| 1 | 7,974 | 32.8% | **6.3%** | 55.2% |
| 2 | 2,816 | 31.0% | **1.7%** | 59.7% |
| 3 or more | 1,114 | 32.0% | **1.4%** | 50.4% |

[R§4] (own colour is given as a share of the edge)

**Jagged stretches design by design** [R§4]

| | Design: mm of jagged edge (satin there / in the rest of the design) |
|---|---|
| Contrasting line on the spikes | trotro 37 (100 / 89%), otter 31 (100 / 100%), shrimp 75 (99 / 100%), strauss 83 (99 / 92%), chicken 45 (100 / 100%) |
| Own-colour hairline | bdkj 52 (100 / 100%) |
| No satin | sloth 242, grumpycat 310, lady 47, prisma 26, blumen 13 (nothing); poppy 538 (run on 36%), inkscape 23 (run on 64%) |

**Tips** [R§4]
- 1,375 tips in 58 designs; 890 have no satin on either side.
- Where satin runs on both sides, the tip point is covered in 90% of 434 cases.
- Satin columns only (371 tips): one column turns around the tip in 30%, two columns meet there in most others. The border reaches 0.9 mm beyond the tip, 1.29 times its width (medians).
- **In jagged stretches** (35 tips with satin): one column turns in 86%, all tips are covered, the reach is 0.8 mm or 1.14 times the width. In the notches one column turns in 97%.

### Inferences

- The denser the corners, the rarer the own-colour border (13.9% down to 1.4%), while the contrasting line even rises (19.8% to 30.6%, the difference of the two columns). An own-colour rim belongs to smooth edges.
- If a program puts a line on a spiky edge, a single continuous column around each tip is the common construction here.

### Gaps

- Only 13 designs have jagged stretches. That nobody here put an own-colour satin on spikes does not prove that it would not work.

## 5. All or nothing in each design? What is left without?

### Takeaway

Mostly all or nothing (43 of 62). In mixed designs the parts left without are inner features, dark brows, noses, and parts that touch bare cloth inside a patch.

### Cited findings

- **All, at least 90% (19):** kube, bdkj, bialetti, cowboys, hobel, otter, shrimp, strauss, teebeutel, wurm, chicken, dackel, kaffeefilter, weinglas, baby, ears, grubeyes, creeper, fsl. In 14 of them the border is a contrasting line. [R§5, R§6]
- **None, below 5% (18):** sloth, blumen, meerkat, kegel, lilie, prisma, claws, badum, hackaday, bigcat, boat, snail, istlogo, sfd, grumpycat, peacock, papillon, lady. [R§5]
- **No satin, but a running-stitch outline (6):** siebtraeger, bep, bear, butterflydemo, fringe, poppy. [R§5]
- **Some (19), and what is left without** [R§5, P]:

| Design | Left without a satin |
|---|---|
| trotro (2) | part of the muzzle, toward the face |
| wolf (30) | inner ears, nose, mouth, closed eyes, edge of the white face mask. Only the silhouette and the forelock have the line |
| panda (19) | the inner edges toward the white parts, which are bare cloth |
| sandfang (21) | inner colour joints; they have a running stitch |
| erica, vince, goblin, demondog, trinth, baht | brows, eyeliner ends, slit irises, fangs; in baht also the eye whites |
| eyes (39) | nearly everything inside; the outer edge has only a red hairline of 0.13 mm |
| friends (126) | the circle (running stitch) |
| sunflower (269) | the petals |
| cable, luckycat, announce, organize, inkscape | most of the edge; lines touch the fills only in places |
| applique (252) | one fill, an eye white; a brown satin sewn earlier shows along 64% of its edge |

- **Silhouette against inner joints** (37 designs with at least 15 mm of both) [X-A]:

| | inner joints ≥80% | 5–80% | <5% |
|---|---|---|---|
| silhouette ≥80% | 11 | 3 (trotro, sandfang, wolf) | 1 (eyes, hairline) |
| silhouette 5–80% | 4 (erica, vince, goblin, inkscape) | 4 | 0 |
| silhouette <5% | 0 | 1 (sunflower) | 13 |

- In outlined designs the line also runs between two fills of the **same** colour: hobel 375 mm, chicken 463, bialetti 132, teebeutel 130, wurm 83, shrimp 73, dackel 31, at 99.7 to 100%. There the line is an inner drawing line and the fill is split under it. [X-C]

### Inferences

- "Outline the silhouette only" is rare here: wolf is the one clear example with a real satin.

### Gaps

- Designs with no satin may simply be unfinished or quick work. A plain fill is what the program gives when nothing is decided.

## 6. Width, position, order

### Takeaway

About 1 to 1.6 mm wide, sewn after its fill, either centred on the fill edge or placed entirely outside it.

### Cited findings

**Width** [R§6]
- Median design 1.17 mm, middle half 0.99 to 1.59 mm (39 designs). By edge length the median is 1.05 mm.
- Contrasting 1.27 mm (30 designs), own colour 1.19 mm (20). Toward bare cloth 1.20 mm (37), toward another fill 1.00 mm (23).

**Position** [R§6]
- Two habits:
  - *Outside:* the inner rail lies exactly on the fill edge, so the centre is half a width outside. bialetti 0.99 / +0.50 mm, otter 0.50 / +0.25, strauss 0.70 / +0.35, teebeutel 0.70 / +0.35, wurm 1.00 / +0.49, dackel 1.72 / +0.89, cowboys 1.38 / +0.72 (width / centre).
  - *Centred:* half of the width on the fill. All doll faces, creeper, friends, fsl, sunflower, kaffeefilter, weinglas.
- Median overlap on the fill: 0.20 mm, or 31% of the width; middle half 0.01 to 0.60 mm.
- Fills are rarely widened to meet the line: trotro 0.15 mm, one fill of strauss 0.1 mm. In chicken they are even reduced by 0.2 mm. [Y1]

**Order** [R§6]
- 93.5% of the border length is sewn after its own fill, 64.5% after the last fill of the design.
- Doll faces sew each rim right after its fill, or after a pair of fills. Line-art designs sew all lines at the end.
- Exceptions are mainly patch rings, which are the first border sewn: panda (2.5 mm), shrimp (2.5 mm), dackel (1.7 mm). The ring of kube (2.9 mm) comes after the fill. [R§6, Y5]

### Inferences

- A drawn outline is one last layer. An own-colour rim belongs to its fill and comes right after it.

### Gaps

- Whether the "outside" habit leaves gaps on cloth cannot be seen in a file.

## 7. Cases in words

- **strauss (28), ostrich, 29 × 50 mm.** Grey body with ragged feathers. A black satin of 0.7 mm follows every feather tip as one column. Everything is outlined. [R§4, R§6, P]
- **chicken (33), hen, 65 × 70 mm.** Every feather scale has the black line (0.53 mm), also between scales of equal colour. The dark brown neck and the red comb get the same line. [R§2, X-C, P]
- **trotro (2), cartoon donkey, 69 × 87 mm.** Dark line of 1.3 mm around everything, including the spiky tuft of hair. The muzzle is open toward the face in part. The pupils are plain satin shapes. [R§5, B, P]
- **wolf (30), cartoon head, 52 × 67 mm.** One grey-violet satin of 1.5 mm around the silhouette and the forelock. Inner ears, face mask, mouth and the dark nose are plain fills. Joints between similar shades: 97.9% nothing. [X-C, P]
- **sloth (3), sloth head, 66 × 66 mm.** Spiky brown fur in two shades, dark eye patches, black nose: fills only, no border anywhere, with a machine file next to it. The closest match to "dark patch and spiky fur without a drawn line". [R§4, X-A, P]
- **grumpycat (275), black cat, 120 × 105 mm.** One black fill is the whole body. Its ragged outline, 310 mm of it jagged, has no satin. Satin is used only for eyes and nose. [R§4, Y5, P]
- **meerkat (10), 46 × 76 mm.** Flat colour areas side by side without outlines. The only satins are two mouth lines of 0.3 mm. [R§5, Y5]
- **panda (19), patch, 58 × 37 mm.** Black fill, white is bare cloth. A black ring of 2.5 mm runs around the outside and is sewn first. The black eye patch inside has no border. [R§3, P]
- **shrimp (22) and dackel (35), patches, 57 × 57 and 97 × 50 mm.** Every edge has a black line. Shrimp: outer ring 2.5 mm, sewn before the fills, inner lines 1.5 mm after them. Dackel: outer ring 1.7 mm first, inner lines 0.8 mm after. [Y5, P]
- **Doll faces (71, 72, 75, 83, 87, 90, 94), 71 to 96 mm wide.** In most of them eyeballs, irises, catchlights and mouth parts each get a zigzag in their own colour. The brows (black, in trinth brown) lie on bare cloth, have pointed ends and get none, in all seven faces. [X-B, X-F, P]
- **grubeyes (96).** Four black dots of 5 mm, each with a black zigzag of 1.2 mm. The only small dark parts with a rim in their own colour. [R§3]

## 8. Versions of one artwork

- **creeper:** the main version (98) has a green or yellow zigzag of 1.10 mm around black squares; the plain version (99) has none; in the small version (97) the border is a larger fill behind the black one. [R§7, P]
- **cowboys:** plain fill (8) and with a white satin of 1.38 mm (9). [R§7]
- **shrimp:** as a patch (22) ring 2.5 mm and inner lines 1.5 mm; without patch (23) 1.72 mm throughout. **dackel:** plain (34) 0.86 mm; as a patch (35, 36) ring 1.7 mm and inner lines 0.8 mm. [R§7, Y5]
- **sloth** (3, 4) and **lilie** (14, 15): no border in any version. [R§7]

The same author offers both, which again points to style and purpose and not to a technical need.

## What this supports for a rule

| Situation | What people did here | How strong |
|---|---|---|
| A. The artwork has a drawn line along the edge | Satin on every edge where the line runs: silhouette, inner joints, between equal colours, around spikes | Good within this corpus: 14 fully lined designs |
| B. Dark area without a line, its own silhouette | No border: 65 of 99 fills; 16 of 27 designs below 5%. Own-colour satin on 11% of the dark edge | Fair. Many designs, but "nothing" is also the program's default |
| C. Small round part that needs a clean rim (eye, dot, disc) | Zigzag in the fill's own colour, 1 to 2.5 mm, centred on the edge, directly after the fill | Weak to fair: 42 fills, but only about 4 independent artworks |
| D. Edge of a patch | Ring of 1.7 to 2.9 mm, in own or other colour; sewn first in 3 of 4 | Weak: panda, shrimp, dackel, kube |
| E. Shade next to a similar shade, no line | No border | Weak to fair: 4 of 8 designs; the others have a line, a run, or an iris rim |
| F. Spiky edge without a line | No satin; never one in the fill's own colour | Fair for "no satin" (7 designs). "Never" is only missing evidence |
| G. Spiky edge with a line | One continuous column that turns around each tip, reaching about 1.1 to 1.3 widths beyond it | Fair: 5 designs, 35 tips |

**Direct answer to the open question.** When an edge has no contrasting line, these digitizers usually do not add a satin: 13% of such edge has one in the fill's own colour, 70% has nothing (dark fills: 13% and 85%). Doing so in the fill's own colour is an exception for small round parts and for construction (patch ring, lace). For dark areas and shadows, and above all for spiky ones, the files give no support for adding it.

## What these numbers cannot support

- **Professional practice.** This is hobby, community and tutorial work. As far as the repositories show, no commercial studio file is included.
- **Independent opinions.** 33 of 64 designs come from two authors, and seven doll faces share one template. Even if the designs were independent, "16 of 27 designs leave dark fills plain" would only mean 41 to 75% (95% interval).
- **Quality.** No sewn result was seen. A missing border may look worse on cloth than a present one.
- **Intention.** A plain fill is what the program gives by default. Many "nothing" cases may be the easy way and not a judgement.
- **The artwork.** "Drawn line" is inferred from a contrasting satin; the source pictures are not available.
- **Black area inside a black-outlined cartoon.** There is no example, so the numbers say nothing direct about it.


## Design list

Satin and run: share of the visible outer edge of the area fills (10 mm² or more). Width and centre: medians along that edge. [R§5, R§6, Y4]

| No. | Name | Type | Size mm | satin | run | toward cloth | toward fill | width / centre mm | own colour | File |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | kube | logo-patch | 50 x 48 | 100% | 0% | 100.0% | - | 2.91 / +0.46 | 0% | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/BarthV_my-inkstitch/repo/projects/kubernetes-logo-5cm/kube.svg` |
| 2 | trotro | cartoon-animal | 69 x 87 | 89% | 0% | 100.0% | 66.2% | 1.30 / +0.03 | 0% | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/BarthV_my-inkstitch/repo/projects/trotro-8cm/trotro.svg` |
| 3 | sloth | animal | 66 x 66 | 0% | 0% | 0.0% | 0.0% | – | – | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/Fauli_embroidery/repo/.attachements/sloth-head-colored.svg` |
| 5 | bdkj | logo | 100 x 80 | 100% | 0% | 100.0% | 100.0% | 0.25 / -0.00 | 100% | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/OttiKarotti_Stitch/repo/BDKJ-Limburg/BDKJ-Limburg.svg` |
| 6 | bialetti | object | 32 x 40 | 100% | 0% | 100.0% | 100.0% | 0.99 / +0.50 | 0% | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/OttiKarotti_Stitch/repo/Bialetti/Bialetti.svg` |
| 7 | blumen | flower | 94 x 54 | 0% | 0% | 0.0% | 0.0% | – | – | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/OttiKarotti_Stitch/repo/Blumen/Blumen.svg` |
| 9 | cowboys | logo | 68 x 64 | 100% | 0% | 100.0% | - | 1.38 / +0.72 | 0% | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/OttiKarotti_Stitch/repo/Dallas Cowboys/Dallas_Cowboys_Satin.svg` |
| 10 | meerkat | animal | 46 x 76 | 0% | 0% | 0.0% | 0.0% | – | – | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/OttiKarotti_Stitch/repo/Erdmaennchen/Erdmaennchen.svg` |
| 11 | hobel | object | 64 x 56 | 100% | 0% | 100.0% | 100.0% | 0.21 / +0.11 | 0% | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/OttiKarotti_Stitch/repo/Hobel/Hobel.svg` |
| 12 | kegel | object | 79 x 55 | 0% | 0% | 0.0% | 0.0% | – | – | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/OttiKarotti_Stitch/repo/Kegel/Kegel.svg` |
| 15 | lilie | logo | 36 x 36 | 0% | 0% | 0.0% | 0.0% | – | – | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/OttiKarotti_Stitch/repo/Lilie/Lilie_Regenbogen.svg` |
| 16 | otter | animal | 51 x 51 | 100% | 0% | 100.0% | 100.0% | 0.50 / +0.25 | 0% | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/OttiKarotti_Stitch/repo/Otter/Otter.svg` |
| 19 | panda | animal-patch | 58 x 37 | 84% | 0% | 83.6% | - | 2.50 / +0.99 | 100% | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/OttiKarotti_Stitch/repo/Panda/Panda_Aufnäher.svg` |
| 20 | prisma | logo | 99 x 70 | 0% | 0% | 0.0% | 0.0% | – | – | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/OttiKarotti_Stitch/repo/Prisma/Prisma-Logo.svg` |
| 21 | sandfang | object | 84 x 14 | 27% | 73% | 94.1% | 7.1% | 1.00 / +0.50 | 0% | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/OttiKarotti_Stitch/repo/Sandfang/Sandfang.svg` |
| 22 | shrimp | animal-patch | 57 x 57 | 100% | 0% | 100.0% | 100.0% | 1.50 / +0.65 | 0% | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/OttiKarotti_Stitch/repo/Shrimp/Shrimp.svg` |
| 26 | siebtraeger | object | 76 x 65 | 0% | 100% | 0.0% | 0.0% | – | – | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/OttiKarotti_Stitch/repo/Siebträger/Siebträger.svg` |
| 28 | strauss | animal | 29 x 50 | 98% | 0% | 100.0% | 100.0% | 0.70 / +0.35 | 0% | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/OttiKarotti_Stitch/repo/Strauß/Strauss.svg` |
| 29 | teebeutel | cartoon-object | 79 x 65 | 100% | 0% | 100.0% | 100.0% | 0.70 / +0.35 | 0% | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/OttiKarotti_Stitch/repo/Teebeutel/Teebeutel.svg` |
| 30 | wolf | cartoon-animal | 52 x 67 | 52% | 0% | 100.0% | 23.6% | 1.53 / +0.49 | 0% | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/OttiKarotti_Stitch/repo/Wolf/Wolf.svg` |
| 31 | wurm | cartoon-animal | 41 x 36 | 100% | 0% | 100.0% | 100.0% | 1.00 / +0.49 | 0% | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/OttiKarotti_Stitch/repo/Wurm/Wurm_V3.svg` |
| 33 | chicken | animal | 65 x 70 | 100% | 0% | 100.0% | 99.8% | 0.53 / +0.17 | 0% | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/OttiKarotti_Stitch/repo/chicken/chicken2.svg` |
| 35 | dackel | animal-patch | 97 x 50 | 100% | 0% | 100.0% | 100.0% | 1.72 / +0.89 | 0% | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/OttiKarotti_Stitch/repo/dackel/dackel_aufnäher.svg` |
| 37 | kaffeefilter | object | 55 x 62 | 100% | 0% | 100.0% | - | 1.23 / -0.01 | 0% | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/OttiKarotti_Stitch/repo/kaffeefilter/kaffeefilter.svg` |
| 38 | weinglas | object | 20 x 42 | 100% | 0% | 100.0% | - | 1.00 / -0.01 | 0% | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/OttiKarotti_Stitch/repo/weinglas/weinglas.svg` |
| 39 | eyes | cartoon-face | 369 x 249 | 44% | 1% | 100.0% | 0.9% | 0.13 / +0.00 | 0% | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/aracat_plushcraft/repo/eye embroidery 120mm/eyes.svg` |
| 69 | pvps | badge | 77 x 78 | no area fill | | | | – | – | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/kuperov_pvps-embroidery/repo/pvps.svg` |
| 71 | baht | cartoon-face | 92 x 50 | 22% | 0% | 24.9% | 13.7% | 2.50 / +0.00 | 15% | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/manderly_embroidery/repo/faces/Baht/face-baht-d.svg` |
| 72 | erica | cartoon-face | 93 x 54 | 69% | 0% | 52.3% | 100.0% | 2.00 / -0.00 | 75% | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/manderly_embroidery/repo/faces/Erica/face-erica.svg` |
| 75 | trinth | cartoon-face | 96 x 54 | 43% | 0% | 28.9% | 65.2% | 1.50 / -0.00 | 30% | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/manderly_embroidery/repo/faces/Trinth/face-trinth-fix-paste.svg` |
| 83 | vince | cartoon-face | 91 x 54 | 71% | 0% | 52.1% | 100.0% | 1.05 / -0.00 | 76% | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/manderly_embroidery/repo/faces/Vince/face-vince.svg` |
| 87 | baby | cartoon-face | 71 x 41 | 100% | 0% | 100.0% | 100.0% | 0.84 / -0.00 | 81% | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/manderly_embroidery/repo/faces/baby/face-baby-normal.svg` |
| 89 | claws | cartoon-face | 93 x 21 | 0% | 0% | 0.0% | - | – | – | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/manderly_embroidery/repo/faces/demon/demon-claws.svg` |
| 90 | demondog | cartoon-face | 91 x 49 | 44% | 0% | 50.4% | 31.2% | 1.17 / -0.00 | 55% | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/manderly_embroidery/repo/faces/demon/demon-dog-face.svg` |
| 91 | ears | cartoon-face | 91 x 46 | 93% | 0% | 93.1% | - | 2.45 / -0.00 | 100% | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/manderly_embroidery/repo/faces/ear_fill.svg` |
| 94 | goblin | cartoon-face | 92 x 50 | 68% | 0% | 51.5% | 89.8% | 1.50 / -0.00 | 77% | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/manderly_embroidery/repo/faces/goblin/goblin-face.svg` |
| 96 | grubeyes | cartoon-face | 70 x 65 | 100% | 0% | 100.0% | - | 1.20 / -0.00 | 100% | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/manderly_embroidery/repo/grubs/baby_grub_eyes.svg` |
| 98 | creeper | cartoon-face | 49 x 46 | 100% | 0% | 100.0% | - | 1.10 / +0.00 | 0% | `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/manderly_embroidery/repo/minecraft-creeper-face/minecraft-creeper-face-with-borders.svg` |
| 114 | badum | cartoon | 198 x 275 | 0% | 0% | 0.0% | 0.0% | – | – | `/home/user/kantoniak/ba-dum-tshirt/embroidery/tshirt-rev1-export.svg` |
| 118 | hackaday | logo | 16 x 15 | 0% | 0% | 0.0% | 0.0% | – | – | `/home/user/kantoniak/supercon-x-bandana/logo-hackaday.svg` |
| 120 | announce | mixed | 260 x 136 | 22% | 7% | 23.7% | - | 1.11 / +0.13 | 32% | `/tmp/claude-0/s/364799766322/scratchpad/ghp/site/assets/files/40c3/announcement.svg` |
| 121 | bep | cartoon | 34 x 41 | 0% | 100% | 0.0% | - | – | – | `/tmp/claude-0/s/364799766322/scratchpad/ghp/site/assets/files/40c3/bep.svg` |
| 122 | bigcat | animal | 57 x 65 | 0% | 0% | 0.0% | 0.0% | – | – | `/tmp/claude-0/s/364799766322/scratchpad/ghp/site/assets/files/40c3/bigcat.svg` |
| 124 | cable | figure | 58 x 147 | 22% | 0% | 18.0% | 41.8% | 1.98 / +0.89 | 100% | `/tmp/claude-0/s/364799766322/scratchpad/ghp/site/assets/files/40c3/cable.svg` |
| 126 | friends | cartoon | 145 x 46 | 74% | 26% | 73.9% | - | 1.00 / +0.00 | 100% | `/tmp/claude-0/s/364799766322/scratchpad/ghp/site/assets/files/40c3/friends.svg` |
| 127 | luckycat | cartoon-animal | 119 x 140 | 30% | 0% | 28.3% | - | 2.00 / +0.05 | 100% | `/tmp/claude-0/s/364799766322/scratchpad/ghp/site/assets/files/40c3/luckycat.svg` |
| 129 | boat | patch | 62 x 62 | 0% | 0% | 0.0% | 0.0% | – | – | `/tmp/claude-0/s/364799766322/scratchpad/ghp/site/assets/files/kielux2025/patch-blank/patch_boat.svg` |
| 133 | school | patch | 62 x 62 | no area fill | | | | – | – | `/tmp/claude-0/s/364799766322/scratchpad/ghp/site/assets/files/kielux2025/patch-blank/patch_open_source_school.svg` |
| 135 | organize | patch | 62 x 62 | 17% | 6% | 18.0% | 0.0% | 0.90 / +0.45 | 100% | `/tmp/claude-0/s/364799766322/scratchpad/ghp/site/assets/files/kielux2025/patch-blank/patch_organize.svg` |
| 140 | snail | animal | 50 x 42 | 0% | 28% | 0.0% | 0.0% | – | – | `/tmp/claude-0/s/364799766322/scratchpad/ghp/site/assets/files/workshops/medienzentren/202606/02-Grundsticharten/Schnecke.svg` |
| 156 | bear | cartoon-animal | 39 x 39 | 0% | 94% | 0.0% | 0.0% | – | – | `/tmp/claude-0/s/364799766322/scratchpad/ghp/site/assets/images/docs/fill-stitch.svg` |
| 212 | butterflydemo | animal | 65 x 44 | 0% | 94% | 0.0% | 0.0% | – | – | `/tmp/claude-0/s/364799766322/scratchpad/ghp/site/assets/images/stitch-type-butterflies/tatami/01_tatami_fill_simple.svg` |
| 229 | inkscape | figure | 198 x 198 | 26% | 11% | 15.7% | 82.2% | 1.15 / -0.01 | 15% | `/tmp/claude-0/s/364799766322/scratchpad/ghp/site/assets/images/tutorials/inkscape-splash-1.4/inkscape_logo.svg` |
| 234 | istlogo | patch | 100 x 87 | 0% | 0% | 0.0% | - | – | – | `/tmp/claude-0/s/364799766322/scratchpad/ghp/site/assets/images/tutorials/logo/InkStitch_Logo_QR_Code_Patch.svg` |
| 252 | applique | cartoon-animal | 86 x 61 | 64% | 0% | 65.2% | - | 1.24 / -0.80 | 0% | `/tmp/claude-0/s/364799766322/scratchpad/ghp/site/assets/images/tutorials/samples/Applique Color Change.svg` |
| 254 | fsl | animal | 97 x 61 | 100% | 0% | 100.0% | 100.0% | 1.17 / +0.00 | 100% | `/tmp/claude-0/s/364799766322/scratchpad/ghp/site/assets/images/tutorials/samples/Bfly FSL.svg` |
| 257 | fringe | animal | 47 x 44 | 0% | 100% | 0.0% | - | – | – | `/tmp/claude-0/s/364799766322/scratchpad/ghp/site/assets/images/tutorials/samples/Fringe Example.svg` |
| 260 | poppy | flower | 157 x 227 | 1% | 63% | 2.4% | 0.0% | 1.65 / +0.64 | 55% | `/tmp/claude-0/s/364799766322/scratchpad/ghp/site/assets/images/tutorials/samples/Pavot.svg` |
| 264 | sfd | logo | 102 x 108 | 0% | 0% | 0.0% | 0.0% | – | – | `/tmp/claude-0/s/364799766322/scratchpad/ghp/site/assets/images/tutorials/samples/SoftwareFreedomDayFilledSun.svg` |
| 269 | sunflower | flower | 100 x 100 | 19% | 0% | 0.8% | 73.1% | 2.01 / +0.00 | 49% | `/tmp/claude-0/s/364799766322/scratchpad/ghp/site/assets/images/tutorials/samples/contour-fill-sunflower.svg` |
| 275 | grumpycat | cartoon-animal | 120 x 105 | 0% | 2% | 0.0% | 0.0% | – | – | `/tmp/claude-0/s/364799766322/scratchpad/ghp/site/assets/images/tutorials/samples/grumpycat.svg` |
| 280 | peacock | animal | 83 x 245 | 0% | 0% | 0.0% | 0.0% | – | – | `/tmp/claude-0/s/364799766322/scratchpad/ghp/site/assets/images/tutorials/samples/paon.svg` |
| 281 | papillon | animal | 168 x 166 | 0% | 19% | 0.0% | 0.0% | – | – | `/tmp/claude-0/s/364799766322/scratchpad/ghp/site/assets/images/tutorials/samples/papillon_marif.svg` |
| 283 | lady | figure | 90 x 129 | 0% | 0% | 0.0% | 0.0% | – | – | `/tmp/claude-0/s/364799766322/scratchpad/ghp/site/assets/images/tutorials/samples/ripple-lady.svg` |

Further versions of the same artworks (section 8 only):

- 4 sloth: `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/Fauli_embroidery/repo/.attachements/sloth-head.svg`
- 8 cowboys: `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/OttiKarotti_Stitch/repo/Dallas Cowboys/Dallas_Cowboys.svg`
- 14 lilie: `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/OttiKarotti_Stitch/repo/Lilie/Lilie.svg`
- 23 shrimp: `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/OttiKarotti_Stitch/repo/Shrimp/Shrimp_2.svg`
- 34 dackel: `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/OttiKarotti_Stitch/repo/dackel/dackel.svg`
- 36 dackel: `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/OttiKarotti_Stitch/repo/dackel/dackel_aufnäher_verlauf.svg`
- 73 trinth: `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/manderly_embroidery/repo/faces/Trinth/face-trinth-2.svg`
- 74 trinth: `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/manderly_embroidery/repo/faces/Trinth/face-trinth-3.svg`
- 77 trinth: `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/manderly_embroidery/repo/faces/Trinth/face-trinth_try_fix_1.svg`
- 78 vince: `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/manderly_embroidery/repo/faces/Vince/face-vince-blush-sad.svg`
- 79 vince: `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/manderly_embroidery/repo/faces/Vince/face-vince-blush.svg`
- 81 vince: `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/manderly_embroidery/repo/faces/Vince/face-vince-eyes-up.svg`
- 84 baby: `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/manderly_embroidery/repo/faces/baby/face-baby-crying.svg`
- 86 baby: `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/manderly_embroidery/repo/faces/baby/face-baby-happy.svg`
- 93 vince: `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/manderly_embroidery/repo/faces/face-test-2.svg`
- 97 creeper: `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/manderly_embroidery/repo/minecraft-creeper-face/minecraft-creeper-face-with-borders-small.svg`
- 99 creeper: `/tmp/claude-0/s/364799766322/scratchpad/border_measure/dl/manderly_embroidery/repo/minecraft-creeper-face/minecraft-creeper-face.svg`
- 235 istlogo: `/tmp/claude-0/s/364799766322/scratchpad/ghp/site/assets/images/tutorials/logo/InkStitch_Multi_Color.svg`
