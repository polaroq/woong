# Shading, veins, light rims and relief in machine files: how digitizers layer their threads, with settings

Written 2026-12-28. Meant for drawings of about 250 mm height, sewn in 40 wt thread on woven cloth. Where a source speaks of something else, the line says so.

**Tags.** [V] = I read the page myself. [V, fig] = read off a figure or screenshot on that page. [S] = only the excerpt the search engine shows; check the wording before quoting it. [M] = own measurement. [?] = own inference, not tested on cloth. (w) = a shop's write-up of somebody's lesson (embroideryhoopstore, hoopingstation, embroideryhooping): the method is the teacher's, many numbers were added by the shop, so one (w) number alone is only a start value.

**Not repeated here.** Older rules are only quoted by their codes: SH, TX (`../자수 펀칭 판단 규칙집/shading_photo_and_colour.md`), F, L, W, P (`../결로 표현하는 자수 규칙집/plants_water_smoke.md`), AF, AU, AS (`animals_and_hair.md` beside it). In this folder: NP (`western_needle_painting_and_couture.md`), SM, OM, FL, LM, RE (`algorithms_materials_limits.md`), C, R, X (`china_japan_silk_hand_embroidery.md`), HE (`what_makes_it_high_end.md`). My codes are DZ1 to DZ52 and, in the last section, DR1 to DR26.

---

## 0. Read first: the unit of every spacing, and what it says about our own fills

### 0.1 Three ways to give one spacing

- **P** = from one row to the next row *that runs the same way* (the row coming back lies between them). This is what digitizers mean by "0.40 mm".
- **N** = from one row to its direct neighbour. **N = P / 2.** This is what Ink/Stitch's row spacing and our own code count. (`algorithms_materials_limits.md` calls N "pitch" and P "written spacing".)
- **D** = rows per mm = mm of thread per mm² of cloth. **D = 1/N = 2/P.** D of layers lying on each other simply adds up. (The old rule 1/s₁ + 1/s₂ = 1/s says the same.)

| Setting | P | N | D |
|---|---|---|---|
| Full professional fill (Wilcom's tatami page) | 0.40 | 0.20 | **5.0** |
| BERNINA step fill, as pictured in its colour-blend page | 0.45 | 0.225 | 4.4 |
| Ink/Stitch default | 0.50 | 0.25 | 4.0 |
| Satin bands of BERNINA's needle-painted rose (DZ6) | 0.60 | 0.30 | 3.3 |
| **Our fills today** | **0.80** | **0.40** | **2.5** |
| "One third" (Barnes) | 1.20 | 0.60 | 1.7 |
| "One quarter" (Campbell, Images) | 1.60 | 0.80 | 1.25 |
| Open end of most ramps | 2.00 | 1.00 | 1.0 |

For **satin** every program, Ink/Stitch included, counts P (needle hole to needle hole on the same side). Nothing to convert there.

**Evidence.**
- Wilcom's drawing measures "Row spacing" from one downward row to the next downward row, with an upward row between; the panel shows 0.40 mm spacing, 4.00 mm length — [Tatami density](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/stitches/stitches-14.htm) [V, fig]. Wilcom's blog says the same in words: measured on every second row — [Stitch spacing or density](https://wilcom.com/resources/blog/stitch-spacing-or-density) [S].
- Embird's older manual: "Density 4.0 indicates that this distance will be 0.2 mm" — [Fill parameters](https://www.embird.net/studio/manual/3075par_fill.htm) [V].
- A Chinese Wilcom article defines tatami density as the distance of neighbouring lines of the *same direction* — [55xiu](https://www.55xiu.com/2148.html) [V].
- Caroselli-Barnes counts 939 stitches in a square inch at 3.5 mm stitch length and default density — [Push-pull compensation](https://impressionsmagazine.com/embroidery/design-digitizing/how-to-work-with-push-pull-compensation/) [V]. 645 mm² / (939 × 3.5 mm) = N 0.196 mm [?].
- [M] 984 public machine files, 513 of them with fills. Files from commercial programs show N 0.20 / P 0.40 (largest group, 98 files), 0.203 / 0.40 (31 files), 0.212 / 0.444 (21 files; fits Brother's 4.5 lines per mm, a unit that counts every row). N 0.25 / P 0.50 is Ink/Stitch and app generators (126 files). N 0.40 / P 0.80 occurs only in files of hobby generators.
- Two more, independent of the above: Madeira's leaflet gives 51 stitches per cm for "0.40 mm", one every 0.196 mm (LM1) [V]; and the thread per area in 220 commercial files is D 6.0 in the middle, underlay included [M]. One fill at N 0.40 with its underlay would give only about 3.

### 0.2 What this means for our program

- **DZ1.** `fill_row_spacing_mm` = 0.4 in `tools/rules.json` was copied from pages that count P, but it is handed to Ink/Stitch as N (`tools/punch.py`) and used as N in `tools/fan.py`. **Our fills therefore have half the thread of a professional fill** (D 2.5 against 5.0). Our satins are right (`satin_spacing_mm` 0.4 is P). [M, from the code and the files]
- [M] Measured in our DST files: long tatami rows lie N 0.39–0.40, P 0.79–0.80 apart (koi 743 pairs of rows, crane 666, eagle 1,237, peony 2,868).
- [M] **Not the whole file is thin, only its single layers.** Satins, lines and overlaps fill the rest up:

| D in 1.5 mm squares, underlay included | middle | 95 % are below | squares below D 3.5 |
|---|---|---|---|
| 220 commercial files | 6.0 | 12.0 | 2.7 % |
| our koi / crane | 6.1 / 6.8 | 10.3 / 10.1 | 25 % / 22 % |
| our camellia (two versions) / peony | 4.4, 3.4 / 3.6 | 11.2, 11.4 / 10.3 | 33 %, 53 % / 48 % |

  So `what_makes_it_high_end.md` (section 7) rightly calls the mean thickness normal, and the petals are still too thin. Snapshots of 28 December; the program is being changed.
- **What follows [?].** Rows at N 0.25 add D 1.5 wherever a fill lies. The densest 5 % of the koi would rise from 10.3 to about 12, the end of the usual range. So cut the ground under wide satins in the same step (DZ36).
- [M, model] Thread 0.35–0.40 mm wide, rows shifted at random by 0.03–0.06 mm: at N 0.40 between 4 and 16 % of the cloth stays bare, at N 0.25 at most 2 %, at N 0.20 under 1 %.
- N 0.40 is the base that Hatch's own digitizer lays UNDER shading objects ("0.80 mm", a light global base) — [King parrot](https://hatchembroidery.com/resources/blog/digitizing-animals-with-hatch-embroidery-free-king-parrot-design) [V]. So a second thread laid in the middle between our present rows does not make the file too dense; it brings the sum to the normal value.
- The same factor of two probably sits in other fill values taken from a page. `fill_underlay_spacing_mm` 3.0 is used as N, so P 6.0; BERNINA's workshop takes P 3.5 (DZ6) [?]. The notes `western_needle_painting_and_couture.md` and `china_japan_silk_hand_embroidery.md` also reckon with rows 0.4 mm apart and mean N; read it as 0.20–0.25 (section 10).
- **Not proven by a sew-out.** The numbers come from code, files and arithmetic. One 40 × 40 mm square each at N 0.40, 0.25 and 0.20 in the client's thread settles it.

### 0.3 The short answer

1. **Tone that changes along the grain needs ragged row ends, not opening rows.** Opening the rows shades only across the grain (DZ3). In a petal whose rows run from the foot to the rim, the step from a dark foot to a light rim lies along the grain.
2. **The most complete petal lesson found** (BERNINA's rose after a needle-painting pattern) uses one satin band per tone, P 0.60, fringed on one or both sides, turning with help angles, three to four tones, dark centre first, an open underlay sewn by hand choice (DZ6).
3. **Share the rows instead of stacking layers.** Three independent teachers give every colour a third or a quarter of the rows and end at one full layer (DZ7). For our own stitch code this is the easiest and flattest way.
4. **Ragged edge:** 3 mm is the default and the usual value; 1.5–5 mm is the range shown; fur needs 4 mm and more (DZ5).
5. **Fine light veins along the grain:** a run on top sinks in, say Barnes and Belova; it still shows when the contrast is strong, in two designs on sale. My proposal: leave one row of the ground empty and lay the vein there (DZ16, DZ17, DZ23).
6. **The light rim is a separate satin, lighter than the petal, sewn after the shading.** Turned-over edges come last (DZ27, DZ28).
7. **Thread budget [M]:** commercial files carry D 6.0 in the middle, 10 at the 90th percentile, 12 at the 95th. Keep shading zones at 5–7.5, never plan above 10–12 (DZ33).
8. **Relief belongs on narrow things** (rims, turnovers, scales, stamens, up to 7–10 mm). No source pads a whole wide petal in a machine file (DZ37, DZ40).
9. **Same angle or clearly different angle, nothing between.** Same rows blend; from about 25–30° on layers read as separate; small differences give stripes (DZ9, DZ10).
10. **Nobody publishes a complete file recipe for a koi, crane, dragon or tiger with settings.** Those recipes below are assembled from parts and marked so.

---

## 1. What the four drawings ask for, at 250 mm height [M]

| Part | Width | Distance to the next | Remark |
|---|---|---|---|
| Camellia, light veins on red petals | 0.24 mm (0.15–0.34) | 1.5 mm (1.0–2.3); lower petals 1.8 mm | 0.8 mm near the foot; most end before the rim, at different places |
| Camellia, veins on pink petals | 0.31 mm | 1.6 mm (0.8–3.8) | |
| Camellia, cream rim | 0.77 mm (0.53–0.81, ten places) | – | thin dark line about 0.2 mm outside it |
| Turned-over edges (pink camellia) | up to 4 mm, more than 10 mm long | – | cream |
| Petals | 28–40 mm wide, 21–45 mm from foot to rim | – | dark strip on the petal behind, beside the rim of the front one; tone changes little from foot to rim |
| Camellia leaf | side veins 0.31–0.33 mm, midrib about 0.65 mm tapering to 0.3 | about 5 mm in the wide part, 2–3 mm near the tip | measured across the veins; along the midrib it is 6–7 mm |
| Koi, tail rays (dark) | 0.52–0.62 mm | 3.3 mm (0.6–5.3) | |
| Koi, scales | 6–8 mm | – | cream arcs 0.74 mm (0.55–0.92) on the navy fish |
| Crane | contour 0.40 mm, plume barbs 0.37 mm | barbs 2.5 mm (0.6–5.6) | long feathers 5–7 mm wide, covering feathers 4–5 mm |
| Peony | veins 0.51 mm (0.25–0.92), tapered | 1.9–3.6 mm | flat colours, cream thin outlines |

Reading [?]: the grain here is direction plus fine lines. Real shading is small. So thread density, veins, rim and turnovers bring more than a long colour blend.

---

## 2. Question 1: two or more threads in one petal, feather or scale

### Takeaway

Four ways exist. Ramps are what the software sells, and they shade only across the rows. Ragged bands are what practitioners use on petals, leaves and feathers. Shared rows (thirds, quarters) are what the best-known blending teachers use on balls, apples and portraits. An open layer over a full ground is the quick way for a hint of shade. For a petal with a grain: ragged ends for tone along the grain, single rows of the second thread for streaks, ramps only from one flank to the other.

### Cited findings

**The four ways and who uses them**

- **DZ2. No source ranks the four for petals.** What can be shown is who uses what:

| Way | Used for | By |
|---|---|---|
| (a) ramps (one thins out, the other fills in) | flat backgrounds, sky, flames, lotus petal in one thread | Wilcom, Hatch, BERNINA, Medcraft, itonoho ([gradation](https://itonoho.com/gradation/) [V]) |
| (b) ragged, interlocking bands | rose, peony, fur; "petals, leaves, feathers" in Chinese (插针: two or more shades pushed into each other with a jagged satin or tatami) | [BERNINA rose](https://blog.bernina.com/de/2012/04/vom-bild-zum-stickmuster-teil-9-nadelmalerei/) [S], [E-Shishu Kobo, peony patch](https://misinsisyu.com/?p=729) [V], [Zhihu](https://zhuanlan.zhihu.com/p/572296996) [S] |
| (c) rows of the second thread between rows of the first | portraits, patches, ball, apple, small gradients | Campbell, Images, Barnes (DZ7), Ink/Stitch |
| (d) open layer on a solid ground | hints of shade, animals, faces | Deer (older note), Hatch animals, [portraits in Images](https://www.images-magazine.com/digitising-embroidery-portraits/) [S] |

- **DZ3. Direction decides.** IF the tone changes ACROSS the rows THEN ramps work. IF it changes ALONG the rows THEN they do not. WHY a ramp changes the distance between rows, and one row has one colour from end to end. "I always achieve a better tonal gradation in embroidery if it is made across the direction in which the stitches lie" — [Belova on Nielsen's method](https://forum.embroideres.com/articles.html/articles/an-interesting-method-of-using-gradients-to-blend-colors-in-machine-embroidery-r108) [V]. Campbell sets the rows square to the colour change — [Creating color gradients](https://graphics-pro.com/feature/creating-color-gradients-with-thread/) [S]. Wilcom recommends a two-colour blend on a RADIAL fill for "realistic shading on leaves, feathers, and waves"; the picture beside it shows only the ground of a round badge, open turquoise and white rays without any change from the centre to the rim — [Sample blends](https://docs.wilcom.com/embroiderystudio/28/en/ProductHelp/Decorative/blends/blends-9.htm) [V, fig].

**(a) Density ramps: settings**

- **DZ4.** Values that programs and lessons use. All P unless marked.

| Source | Dense end | Open end | Other settings | D at the ends / in the middle [?] |
|---|---|---|---|---|
| Wilcom ES 28, default | 0.40 | 2.00 | nine presets plus a free curve; stitch length 4.0; underlay off, travel at the edges on ([Accordion](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Decorative/specialty/specialty-14.htm), [Color blends](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Decorative/specialty/specialty-17.htm)) [V, fig] | two opposed layers: 6.0 / 3.3 if spacing runs linear |
| Wilcom ES 28, second layer pictured | 0.70 | 4.00 | same page [V, fig] | needs a ground |
| Wilcom e4 | 0.40 | 2.00 | bottom layer may stay CONSTANT, the top one ramps ([Color blends e4](https://docs.wilcom.com/embroiderystudio/e4/en/MainHelp/Decorative/specialty/Color_blends.htm)) [V] | 10 → 6 |
| BERNINA 9 | – | 2.00, both layers | step fill 0.45 / 4.00 mm; four pairs of profiles; underlay off; range 0.1–10 ([Apply color blending](https://softwarehelp.bernina.com/en/MainHelp/PART_Decorative/effects/effects-7.htm)) [V, fig] | |
| Hatch lesson | 0.40 | 2.00 and more | about 15°, never 0 or 90; underlay off; 600–750 stitches/min; on a solid fill or heavy cutaway ([gradient fill](https://embroideryhooping.com/blogs/articles/wilcom-hatch-gradient-fill-that-actually-looks-like-a-gradient-profiles-underlay-off-and-a-clean-reshape-angle)) (w) [S] | |
| Janome lesson | default | 0.12 in (3.0 mm) | second colour with the reversed profile, underlay off ([Gradient fill](https://www.janome.com/en/learn/software-lessons/digitizer-pro-mb/gradient-fill/)) [S] | |
| Deer (older note) | 0.45 on a full base 0.35 | 2.00 | same direction, same stitch length ([color blending](https://embroiderylegacy.com/embroidery-digitizing-color-blending/)) | 10.2 → 6.7 |
| Brother PE-Design 11 | 53 % | 5 % | steps 53/47/41/35/29/23/17/11/5 % of 6.0 lines per mm (every row counted); "Blend" gives the second colour the rest, so the sum stays 100 % ([manual](https://download.brother.com/welcome/doch101410/ped11_im02en.pdf)) [V, fig] | constant |
| mySewnet | one density for the whole fill | – | the rows are shared out among the colours; underlay switches itself off ([Pattern fill, density](https://softwarehelp.mysewnet.com/MSW/120/Digitizing/Topics/Pattern_Fill_%E2%80%94_Density.htm)) [S] | constant |

- Wilcom advises the same spacing values in both layers and opposite profiles "so that rows blend into one another", and names slightly different spacings or angles only as a cure for moiré — [Color blends](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Decorative/specialty/specialty-17.htm) [V]. Accordion ignores automatic and fractional spacing — [Accordion](https://docs.wilcom.com/embroiderystudio/28/en/ProductHelp/Decorative/blends/blends-3.htm) [V]. With curved fills (Liquid, Florentine) plus travel at the edges Wilcom promises "smooth, curved color blends" — [Trapunto](https://docs.wilcom.com/embroiderystudio/28/en/ProductHelp/Decorative/blends/blends-4.htm) [V].
- **Nielsen's three-colour method.** IF two colours contrast THEN two opposed ramps fail; take at least three colours, same direction everywhere: (1) the LIGHTEST at constant 0.40, on part of the area only; (2) the middle tone with a ramp; (3) the darkest with a ramp — [Belova](https://forum.embroideres.com/articles.html/articles/an-interesting-method-of-using-gradients-to-blend-colors-in-machine-embroidery-r108) [V]. Read off the pictures there [M]: layer 1 covers 0–73 % of the length from the light end, layer 2 from 15 to 88 %, layer 3 from 37 to 100 %. The ramp is steep at first: 275 % of the set density at 5 % of the way from the dense end, 163 % at 20 %, 115 % at 30 %, 79 % at 50 %, 46 % at 80 %, 19 % at the end. Even so the sewn square still shows faint lines where a layer starts.
- **Medcraft** (jacket back 10 in wide, 53,809 stitches, 40 wt rayon): "at least three colors", used four, darkest first, ramps, stitch length "changed … slightly" from layer to layer, no underlay — [High-flying outerwear](https://impressionsmagazine.com/process-technique/high-flying-outerwear-embroidery/23299/) [V].

**(b) Ragged, interlocking bands: settings**

- **DZ5.**

| Source, use | Depth of the ragged edge | Spacing | Sides, other |
|---|---|---|---|
| Wilcom, default | range 3.00 mm, roughness 2 (scale 1–10); pictures with 1.5, 4 and 5 mm | – | one side; satin or tatami, not contour; tatami with diagonal backstitch ([Jagged edges](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Decorative/specialty/specialty-8.htm)) [V, fig] |
| Chinese Wilcom course | half of the range falls inside, half outside the drawn edge; roughness 2–5 is usual | – | underlay off with open rows ([sina](https://blog.sina.com.cn/s/blog_6f97b6810100n7l8.html)) [V] |
| itonoho, cat (older note) | 3 mm | 0.5 | both sides; split at 4–7 mm; underlay off ([cat](https://itonoho.com/cat-embroidery/)) [V] |
| BERNINA rose | free; the strength of the fringe decides how the colours mix | 0.60, at most 0.50 | one side at the stem, both in the example ([part 9](https://blog.bernina.com/de/2012/04/vom-bild-zum-stickmuster-teil-9-nadelmalerei/)) [S] |
| Peony patch, PE-Design 11 | feathered edge ON | – | hand-punched blocks, underlay OFF (ぼかし縫い) ([E-Shishu Kobo](https://misinsisyu.com/?p=729)) [V] |
| Leaves in clumps | 0.6 mm, 80 % random | – | ([Elliott, trees](https://impressionsmagazine.com/?p=16286)) [V] |
| Fur (older notes) | 4 mm and more, tufts up to 10 mm wide, overlapping 20–30 % | about P 0.45, opened to 0.57 when stacked | one side; both only on top of fur |

- Brother cannot combine a gradation with a feathered edge — [manual, p. 382–383](https://download.brother.com/welcome/doch101410/ped11_im02en.pdf) [V]. Embroidery Legacy's program puts negative values inside the edge, positive outside — [user guide](https://embroiderylegacy.com/wp-content/uploads/2025/08/ELDUserGuide.pdf) [V].
- **DZ6. A complete petal lesson: BERNINA's rose** (German blog, workshop of 2012, parts 8–11, after a pattern by the needle painter Trish Burr; software V6; finished size not in the excerpts) [S]:
  1. first colour: a run along the outline, stitch 6–7 mm, to tie cloth, fleece and backing together;
  2. an underlay of one's own: step fill, stitch 2.5, spacing 3.5 mm, travel at the edges;
  3. three to four rose tones, three greens;
  4. from the middle outwards, clockwise, beginning with the DARKEST in the middle; there a little denser, because the first test had "white holes";
  5. every tone is a hand-placed satin block with help angles, spacing 0.60 as a guide value, sometimes 0.50; denser looks more plastic but puckers more;
  6. short units (the stem in three parts), so that the fringe can be stronger here and weaker there;
  7. overlap a little, above all where two petals meet, otherwise white flashes;
  8. leaf vein: triple run, stitch 2.5 mm;
  9. in places a salmon contour at the petal's edge, or instead a small, strongly fringed area at spacing 1 or wider;
  10. medium cotton, thin fleece, two layers of backing.
  — [part 9](https://blog.bernina.com/de/2012/04/vom-bild-zum-stickmuster-teil-9-nadelmalerei/), [part 10](https://blog.bernina.com/de/2012/04/vom-bild-zum-stickmuster-%E2%80%93-teil-10-nadelmalerei-mit-der-nahmaschine/), [part 11](https://blog.bernina.com/de/2012/04/vom-bild-zum-stickmuster-%E2%80%93-teil-11-malen-mit-der-nahmaschine/) [S]. Part 9 still switched the underlay off; part 10 takes that back.

**(c) Rows of a second thread between rows of the first**

- **DZ7. Thirds and quarters.**
  - *Thirds* (Caroselli-Barnes): every layer has a third of the default density (P 1.20), all at the same angle, best horizontal, three layers together 100 %. Each layer reaches further than the one before. Ball: two layers black at the edge, two blue-grey, three white, outline run last. Apple: maroon, red, orange, light yellow, a touch of white; one light layer of the red over all to unify — [How to achieve shading](https://impressionsmagazine.com/embroidery/design-digitizing/how-to-achieve-shading-in-embroidery/), [Color blending](https://impressionsmagazine.com/embroidery/design-digitizing/the-art-of-successful-color-blending) [V]. Later text: 1.2 mm, stitch 3.5 mm, all at 0° — [Blending & shading](https://graphics-pro.com/feature/blending-shading-in-embroidery/) [S].
  - *Quarters* (Campbell; Images): rows at 1.6 mm, each further pass shifted by one thread (0.4 mm); steps of 25 %; medium tone first; doubled rows show as "stripes"; one angle; light underlay in the MEDIUM tone, 2–4 mm; travel at the edge — [Creating color gradients](https://graphics-pro.com/feature/creating-color-gradients-with-thread/), [Perfect blends](https://www.images-magazine.com/perfect-blends/) [S]. On a patch of 3 in Campbell never goes tighter than 0.4 mm in total and leaves room in the layers below — [Technical considerations](https://www.erichcampbell.com/commercial-embroidery-digitizing-technical-considerations/) [V].
  - *Mind the unit* [M]: the excerpt derives 1.6 mm as a quarter of a full density of 0.4 mm, so it is P, and the rows that come back lie halfway, at 0.8 mm. Two passes shifted by 0.4 mm interlock evenly; a third one shifted by 0.8 mm would fall on the first and make just those doubled rows. Four passes need steps of 0.2 mm; three thirds work with 0.2 or 0.4. In our own code: lay one grid at N 0.20–0.25 and deal its rows out to the threads.
  - WHY it works: "the needle finds the void in the underlying layer" — [Push-pull](https://impressionsmagazine.com/embroidery/design-digitizing/how-to-work-with-push-pull-compensation/) [V]. About 30 % fewer stitches than a full fill with lattice underlay — [Easy alignment](https://impressionsmagazine.com/process-technique/easy-embroidery-alignment/23375/) [V].

**(d) Open layers on a solid ground**

- **DZ8.** IF only a hint of shade is wanted THEN one light layer over a finished fill is accepted — [Perfect blends](https://www.images-magazine.com/perfect-blends/) [S]. Spacings used: 1.7 mm on faces, no underlay, face itself 0.40 — [Portraits](https://www.images-magazine.com/digitising-embroidery-portraits/) [S]; 1.5–1.8 for car bodies, "a minimum of 2-3 layers" per shadow — [Understanding layers](https://forum.embroideres.com/articles.html/articles/understanding-layers-in-machine-embroidery-digitizing-r335) [V]; layers of 0.4, 0.8, 1.2 mm — [Belova, basic methods](https://forum.embroideres.com/articles.html/articles/basic-methods-of-color-blending-in-machine-embroidery-r119/) [V]. Animals: loose base 0.80–1.0 mm, then narrow satins fringed on both sides (Hatch, older notes), three to five shades of one family from dark to light — [Hatch animals](https://hatchembroidery.com/resources/blog/digitizing-animals-with-hatch-creative-ways) [V]. A research program sewed four patterns this way in 2026: ground N 0.25, open rows of the second thread in the same direction N 0.33 mm / share (SM1).
- Another look, not for our drawings: open layers as blots of different shapes that do not reach the outline (Nielsen, Niamh) — [Belova](https://forum.embroideres.com/articles.html/articles/one-more-method-of-color-blending-r164) [V]. Nielsen's own recent text: curved direction lines for large forms, changing stitch length, gaps that let the cloth show, several thread sizes — [AMANN](https://www.amann.com/knowledgehub/blog/how-viewing-distance-creates-depth-in-machine-embroidery/) [S].

**Angle, multiples, stitch length, order, underlay**

- **DZ9. Same angle to blend, other angle to stand up.** Layers at one angle "will sink in and blend, while changing that angle even slightly will cause that layer to stand up" — [Barnes](https://impressionsmagazine.com/embroidery/design-digitizing/the-art-of-successful-color-blending) [V]. So: blend = same rows; highlight or detail = other angle. Examples of the second: highlight 45° over a base of −10° on a 90 mm heart (w) (DZ41, table); two half-density fills in different directions are "far more stable" — [Embrilliance](https://embrilliance.com/Help/Platform%20Mac%201170/fillobjects.htm) [V].
- **DZ10. Whole-number ratios [?].** Belova's 0.4 / 0.8 / 1.2 "should be a multiple", Barnes' three identical copies, Campbell's and Images' 1.6 shifted by 0.4 all avoid the same fault. Two layers at one angle with spacings P₁ and P₂ beat with the period P₁·P₂ / (P₂ − P₁): 0.40 with 0.45 gives stripes every 3.6 mm. Two equal layers turned by a small angle beat with about N / angle: N 0.25 and 3° gives 4.8 mm, 10° gives 1.4 mm, 30° gives 0.5 mm. THEREFORE: one common row grid for all blended threads, or at least 25–30° between layers.
- **DZ11. Stitch length.** 3.5 mm in blending layers, 15 % shorter on thin cloth, long or patterned stitches only in the LAST layer — [Barnes, thin fabrics](https://impressionsmagazine.com/process-technique/digitizing-for-thin-fabrics/33806/), [alignment](https://impressionsmagazine.com/process-technique/easy-embroidery-alignment/23375/) [V]. Equal in base and overlay (Deer, older note); slightly different per layer (Medcraft). Aligned needle points give a brick pattern: change the offset or place them by hand ([Campbell](https://graphics-pro.com/feature/creating-color-gradients-with-thread/), [Images](https://www.images-magazine.com/perfect-blends/)) [S]; for soft surfaces Elliott takes 4–6 mm, offset A 0.5 / B 0 with 50 % random, or A 1 / B 0 with 70–90 % — [Animals](https://impressionsmagazine.com/process-technique/digitizing-realistic-designs-part-3-animals/16283/) [V].
- **DZ12. Order.** Dark first: Barnes, Medcraft, BERNINA, Elliott ("darkest color first"), Chinese rule 先深后浅 ([hch2008](http://www.hch2008.com/post/109.html) [S]). Light first: Nielsen, Ink/Stitch. Middle tone first: Campbell, Images, LindeeG. With shared rows nothing lies on anything, so the order hardly matters [?]. With stacked layers the last one wins: put the tone last that must stay clean (here the light one).
- **DZ13. Underlay.** Off under open layers: Wilcom, BERNINA 9, Hatch, Janome, mySewnet, itonoho, Medcraft. WHY it shows through. But the BERNINA workshop took that back after a test sew-out and lays its own open fill first (DZ6), Campbell and Images use a light underlay in the medium tone, Barnes puts an edge run under the SECOND of three layers.
- **DZ14. Number of threads.** Numbers found: contrast colours at least 3 (Nielsen, Medcraft); rose 3–4 tones, leaves 3 (BERNINA); rose of 128 × 160 mm: 3 per flower plus outline, 8 in all ([Realistic Rose 1](https://lindeegembroidery.com/shop/realistic-rose-1-detail) [S]); animals 3–5; Embird Sfumato typically 2–6 ([Studio Next guide](https://www.embird.net/file/studio_next_user_guide.pdf) [V]). By size nobody gives a rule.
- **DZ15. Colours between.** Red to yellow needs a real orange; green over maroon turns brown (used on purpose in the apple's stem); a yellow with orange in it makes a brownish green — [Barnes](https://impressionsmagazine.com/embroidery/design-digitizing/the-art-of-successful-color-blending) [V]. The less contrast, the smoother — [Campbell](https://graphics-pro.com/feature/creating-color-gradients-with-thread/) [S]. In one lesson the shadow had to be two shades darker than first chosen — [heart in Embird](https://embroideryhoopstore.com/blogs/articles/digitize-a-shaded-heart-in-embird-studio-without-bulletproof-bulk-overlaps-angles-and-the-knife-tool-trick) (w) [V].

### Inferences

- **[?] Recipe core for our code: one fan, shared rows.** Build the fan of the petal once at N 0.20–0.25. Every point of every row belongs to exactly one thread. Dark thread: from the foot to e_i on row i. Main thread: from e_i to the rim. e_i = border length + R · (frac(0.618 · i) − 0.5), R = 3–5 mm, so neighbours always differ by 1.1–3.1 mm. Let the two threads pass each other by 0.5–1 mm. D stays 4–5 everywhere, no moiré is possible, and no layer lies on another. `algorithms_materials_limits.md`, section 9, has two ways to compute this from the picture (A: shared rows, B: closed ground with open rows) and a simulation of both.
- **[?] For tone from flank to flank** give row i to the second thread by error diffusion on the wanted share (0 → 1), so the sum stays constant. Two opposed ramps with linear spacing do not do that: at 0.40 ↔ 2.00 the middle has only D 3.3.
- **[?] Number of threads per part:** under 10 mm long 1; 10–20 mm 2; 20–45 mm 2–3; larger 3–4. In the four drawings 2 per petal plus the vein/rim thread is enough, since the tone hardly changes.

### Gaps

No source gives a blending zone in mm for ramps, or a depth of the ragged edge as a share of the petal. Nothing by Walter Floriani, Steve Freeman or Kim Huynh on petals. Nielsen's own article could not be read, only Belova's account.

---

## 3. Question 2: fine veins, barbs and streaks

### Takeaway

Width and angle decide. A line that crosses the rows by a clear angle stands up as a run. A line along the rows sinks into them and works as a blend. Under 1 mm no reliable satin. Lines closer than about 1.2 mm from middle to middle are thinned out.

### Cited findings

- **DZ16. Along the rows a line sinks.** Detail "applied at the same angle as the underlying fill … would sink in, be virtually unseen" — [Barnes, shading](https://impressionsmagazine.com/embroidery/design-digitizing/how-to-achieve-shading-in-embroidery/) [V]. The same for whole columns: they "begin to disappear as they pull in the same direction as the fill" — [Anticipate push-pull](https://impressionsmagazine.com/embroidery/process-techniques/anticipate-push-pull-in-designs/) [V]. Belova: runs that do not follow the rows give a contour, runs along the rows a colour blend; only their length varies, so that they sink; John Deer paints whole blends with nothing but runs — [Basic methods](https://forum.embroideres.com/articles.html/articles/basic-methods-of-color-blending-in-machine-embroidery-r119/) [V].
- **DZ17. But strong contrast survives.** Ginkgo leaves (45 × 89 to 96 × 191 mm): fill radiating from the stalk, veins as "narrow darker runs sitting on top of it, following the same radiation" — [Ginkgo's Grace](https://forum.embroideres.com/files/file/4440-) [V, shop text]. Black dashed veins on cream petals whose rows also run lengthwise — [Golden Center Wildflower](https://forum.embroideres.com/catalog/design/4466-golden-center-wildflower-sketch-free-embroidery-design/) [V, shop text]. On fleece such runs "sink into the nap and vanish" without a film on top (Ginkgo page).
- **DZ18. Run, double, triple.** One long single stroke per highlight, sewn last (EmbroiderAnything, FL1). Leaf vein as triple run, stitch 2.5 mm (BERNINA, DZ6). Hibiscus: one freehand line per vein, out and back, triple run, no trims — [Hibiscus](https://embroideryhoopstore.com/blogs/articles/digitizing-hibiscus-hatch-embroidery) (w) [V]. Stamens and throat lines as single runs over a white fan — [Blue Wildflower Trio](https://forum.embroideres.com/files/file/4449-blue-wildflower-trio-free-embroidery-design) [V, shop text]. Visible run lines in 450 files: stitch 1.8 mm in the median (`run_line_stitch_mm`, older own data).
- **DZ19. Irregular starts and ends.** The veins "do not all begin at the same place" and "give up before they reach the tip". WHY "This is what makes it a sketch rather than a diagram" — [Golden Center Wildflower](https://forum.embroideres.com/catalog/design/4466-golden-center-wildflower-sketch-free-embroidery-design/) [V]. The camellia drawing does the same [M].
- **DZ20. What experts do against sinking:**
  1. cross the rows ("at an angle opposite the underlying fill", Barnes);
  2. support one side only: a run under ONE edge of the column keeps that edge, the other sinks; so Barnes gets the fine dark tips of pheasant feathers — [Anticipate push-pull](https://impressionsmagazine.com/embroidery/process-techniques/anticipate-push-pull-in-designs/) [V];
  3. leave room below: ground at 0.50–0.60 when something goes on top — [cheat sheet](https://hoopingstation.com/blogs/articles/the-ultimate-embroidery-digitizing-cheat-sheet-density-underlay-pull-comp-and-objects-explained-for-real-stitch-out-results) (w) [S]; a layered fill "easily accepts detail" ([Barnes, alignment](https://impressionsmagazine.com/process-technique/easy-embroidery-alignment/23375/)) [V];
  4. thinner thread: 60 wt is 25–30 % thinner, needs about 25 % more stitches and a 65/9 needle; 75 wt a 60/8 — [Wolf, Digitizing the details](https://impressionsmagazine.com/embroidery/design-digitizing/digitizing-the-details/) [V];
  5. water-soluble film on pile;
  6. no thread at all: needle points along the vein (P7, L4 family). IF a carved vein does not show THEN change the angle of the satin — [BERNINA, leaves](https://blog.bernina.com/en/2019/09/lesson-23-bernina-embroidery-software-v8-leaves-with-veins-different-methods/) [S]. Embird builds carved lines wider than 0.2 mm from short strokes in the fill's direction — [guide](https://www.embird.net/file/studio_next_user_guide.pdf) [V].
  Nobody names a crossing angle in degrees, an offset in mm or an empty row in the ground.
- **DZ21. Satin.** From 1.5 mm on as tapered satin (L7, older). Between 0.8 and 1.5 mm satin at 1.0 mm or more, spacing by width: 1.0 mm → 0.49, 1.5 → 0.47, 2 → 0.46, 3 → 0.42, 4 → 0.40, 5 → 0.37, 6 → 0.36, 7–8 → 0.34 mm (P); thicker thread +0.01 to +0.03, thinner −0.03 to −0.06 — [Wilcom, automatic satin spacing](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/stitches/stitches-10.htm) [V, fig].
- **DZ22. Distance.** Lines need 0.8 mm of room; closer than 0.5 mm they read as one surface (40 wt) — [Campbell](https://impressionsmagazine.com/?p=169753) [V]. With a thread of 0.4 mm that makes 1.2 mm from middle to middle.

### Inferences

- **DZ23 [?] The empty row.** IF a vein runs within about 10° of the rows THEN leave one row of the ground empty and sew the vein there AFTER the ground. WHY no thread lies at that place, so the vein is held by its two neighbours instead of sinking between them, and the sum of thread stays the same. It is DZ7 with one row in six to eight dealt to the vein's thread (1.5 mm at N 0.20–0.25). **Do not snap a drawn vein to a finished row:** in a trial that broke 17 veins into 23 pieces (FL-i2). Turn it round: the traced veins ARE rows of the fan, and round(d / N) − 1 ground rows go between two veins at distance d. Two other notes reached the same idea from other sides (NP26, FL-i3). **No source shows it; it must be sewn once.**
- **[?] How wide it will look.** Sewn after the ground, a row shows about its own width: 40 wt 0.35–0.4 mm, 60 wt 0.25–0.3 mm. Out and back in the same holes: about a third more. Sewn BEFORE the ground, the neighbours cover its edges and only 2N − thread, about 0.1–0.15 mm at N 0.25, stays visible. So order can be used to make faint streaks and strong veins with one thread.
- **[?] Too wide a line needs a weaker colour.** Drawn vein 0.24 mm, sewn 0.40–0.45 mm. To keep the tone of the petal at viewing distance, choose the vein's thread about (drawn width / sewn width) of the way from the ground colour to the drawn line colour. For the red camellia that is a salmon or pink, and the pink of the second flower is already in the design. BERNINA's accent on the rose is salmon, too.

### Gaps

Barbs on feathers as separate lines with settings; the width at which an expert changes from run to satin on a petal; any test of runs along the rows against runs across them with photographs and numbers.

---

## 4. Question 3: the light rim of a petal and turned-over edges

### Takeaway

The rim is a satin of its own, in a thread lighter than the petal, sewn after the shading. A turned-over edge is a part of its own with its own direction, sewn last. No source gives a width or an overlap for the rim of a petal.

### Cited findings

- **DZ24. Own object, lighter.** "The petal rim is a separate satin, and it reads lighter than the fill." IF unsure about the thread THEN go paler, not darker. WHY a darker rim turns the lit edge into an outline — [Blue Wildflower Trio](https://forum.embroideres.com/files/file/4449-blue-wildflower-trio-free-embroidery-design) [V, shop text; 53.6 × 89 to 114.5 × 191 mm]. The leaves of the same design get the opposite: a dark olive satin edge round a lime fill, because they should look drawn.
- **DZ25. No heavy border.** A satin border round every petal gives a "coloring book" look; white and pale pink go on the *curled* edges only — [Couture jacket rose](https://embroideryhooping.com/blogs/articles/couture-jacket-embroidery-that-doesn-t-warp-template-placement-tricot-fusing-and-a-realistic-rose-stitch-out-on-a-15-needle-machine) (w) [S]. BERNINA's rose has a salmon contour only in places, or instead a small, strongly fringed salmon area at P 1 or wider (DZ6) [S].
- **DZ26. Changing width.** Hibiscus: the outline is a satin of changing width with several stitch angles, fringed on both sides, one shade DARKER than the petal — [Hibiscus in Hatch](https://embroideryhoopstore.com/blogs/articles/digitizing-hibiscus-hatch-embroidery) (w) [V].
- **DZ27. After the shading.** Order of Hatch's rose course: stem and leaves, basic petals, highlights, shading, folded-over edges — [Digitizing the Rose, Part 3](https://academy.hatchembroidery.com/courses/digitizing-the-rose-shading-part-3) [V, lesson titles only].
- **DZ28. Turned-over edges come last** of the petal (same course), as an own shape. By hand the same: own shades, own direction (R2, X10 in `china_japan_silk_hand_embroidery.md`). The rim itself is done differently by hand: no extra stitch at all, it is the visible outer part of the palest row, 3–4 mm deep (R1, X9).
- **DZ29. Support decides the form.** A run near both edges gives a flat, glossy column; a narrow run in the middle a rounded one; a run under ONE edge keeps that edge sharp and lets the other sink — [Anticipate push-pull](https://impressionsmagazine.com/embroidery/process-techniques/anticipate-push-pull-in-designs/) [V].
- **DZ30. Overlap.** A little, above all where two petals meet, or white flashes appear (DZ6) [S]. Numbers exist only for other things: 1.0–1.5 mm between base and shadow of a 90 mm heart (w) (DZ41) [V]; petal over petal 1.5–2 mm, small parts 0.3–0.5 mm (F12).
- **DZ31. Shade beside a front petal.** The petal behind is darker along the border (drawing [M]; hand books, C5/X8). No machine lesson describes it as a step of its own.

### Inferences

- **[?] At the tip of a petal the rim's satin lies along the petal's rows, at the flanks across them.** So at the tip it would sink (DZ16). Therefore a run under the rim everywhere, and petal rows that end unevenly 0–1 mm under it.
- **[?] Width.** The camellia's rim is drawn 0.53–0.81 mm. Program a 1.0 mm satin: it sews narrower. Drawn under 0.5 mm: triple run, stitch 1.8 mm. Where the drawn rim fades out, let the sewn one stop too.
- **[?] Melting inside, sharp outside:** put the run under the outer edge only (DZ29).
- **[?] Do not pad the rim** beyond its run. Pad the turned-over edge (DZ38): it is the part that comes toward the eye.

### Gaps

Width, overlap and spacing of a rim in professional flowers. I found no commercial file with a light rim to measure.

---

## 5. Question 4: the layer budget

### Takeaway

Commercial files spend little: half of all sewn places carry at most 6 mm of thread per mm², 95 % at most 12. Two colours lie on each other in only 3 % of the places. Open the ground when another open layer follows, cut it out when a closed part follows.

### Cited findings

- **DZ32. How open a ground may be when something follows.**

| What follows on top | Ground, P (N; D) | Source |
|---|---|---|
| a second full fill | 0.50–0.60 (0.25–0.30; 3.3–4) instead of 0.40 | [cheat sheet](https://hoopingstation.com/blogs/articles/the-ultimate-embroidery-digitizing-cheat-sheet-density-underlay-pull-comp-and-objects-explained-for-real-stitch-out-results) (w) [S] |
| narrow shading satins, fringed on both sides | 0.80–1.0 (0.40–0.50; 2–2.5) | Hatch parrot and squirrel, older notes [V] |
| two more layers of the same kind | 1.20 (0.60; 1.7) each, same angle | Barnes, DZ7 [V] |
| a graded overlay | full, 0.35–0.40 | Deer (older), Wilcom e4 (DZ4) [V] |
| the same area again in another direction | half density each | [Embrilliance](https://embrilliance.com/Help/Platform%20Mac%201170/fillobjects.htm) [V] |
| one satin, letters, a contour | leave the ground as it is | Campbell, LM10 in `algorithms_materials_limits.md` [V] |

- **DZ33. [M] Thread per area in 220 commercial files** (all layers and underlay, squares of 1.5 mm):

| Share of sewn squares below | 5 % | 25 % | 50 % | 75 % | 90 % | 95 % | 99 % |
|---|---|---|---|---|---|---|---|
| D, mm per mm² | 4.1 | 5.2 | 6.0 | 7.5 | 10.1 | 12.0 | 16.6 |
| needle points per cm² | – | – | 178 | 356 | 533 | 667 | 1,022 |

  Two colours together: 2.9 % of the squares, lower layer 5.5 + upper 5.0, sum 9.9 in the middle and 14.9 at the 90th percentile; angle between them 39° in the middle, 36 % within 10°. Real spacing ramps: practically none. So these files show what cloth takes, not how to shade.
- **What the known build-ups cost [M, arithmetic], D without underlay:** shared rows 5.0; two opposed ramps 6.0 at the ends, 3.3 in the middle; full base plus ramp 10.2 → 6.7; Hatch's loose base plus overlapping satins about 8.5–9; padded turnover 7–11; raised satin 20–27.
- **DZ34. Number of layers.** Two to three as the usual limit, "no clear rule" — [itonoho, overlap](https://itonoho.com/overlap/) [V, my translation]. Three and more stacked fills make the machine "thump" — [Hatch, bulletproof](https://embroideryhoopstore.com/blogs/articles/stop-bulletproof-stitching-in-hatch-embroidery-3-layering-stitch-angles-and-digitize-holes-that-actually-sew-clean) (w) [V]. Six or more "undoubtedly will produce poor embroidery results" — [Embrilliance, Density Repair Kit](https://embrilliance.com/Help/Platform%20Mac%201180/productdensityrepairkit.htm) [V].
- **DZ35. Thinner thread on top.** 60 wt: 25–30 % thinner, about 25 % more stitches, needle 65/9; 75 wt: 60/8 — [Digitizing the details](https://impressionsmagazine.com/embroidery/design-digitizing/digitizing-the-details/) [V]. Small motifs in fine thread: P 0.20–0.25 — [AMANN](https://www.amann.com/knowledgehub/learn/deep-dives/machine-embroidery/how-to-create-small-embroidery-designs/) [S]. No lesson uses thinner thread for the veins of a petal; the idea is plausible, not shown.
- **DZ36. Cutting the ground out.** IF a closed part lies on a ground THEN cut the ground and leave a margin of 1.0 mm. WHY otherwise the needle goes through four to five layers — [heart in Embird](https://embroideryhoopstore.com/blogs/articles/digitize-a-shaded-heart-in-embird-studio-without-bulletproof-bulk-overlaps-angles-and-the-knife-tool-trick) (w) [V]. Faces: holes for eyes and mouth — [Portraits](https://www.images-magazine.com/digitising-embroidery-portraits/) [S]. Removing hidden stitches saves 15–30 % of the thread (Embrilliance, same page) [V].

### Inferences

- **[?] Budget rule for our program:** plan D 5–7.5; up to 10 where tones overlap; stop at 12. Raised satins up to 7 mm wide are the only exception.
- **[?] Never cut the ground** under open layers, runs and rims narrower than about 2 mm: they need it as a bed, and the cut edges would show.

### Gaps

No source ties a limit to mm of thread per mm², to a cloth or to a backing.

---

## 6. Question 5: relief

### Takeaway

Relief in machine files is made on narrow parts: satins up to 7 mm (foam up to 10). For whole petals the lessons use direction, light and dark, not padding.

### Cited findings

- **DZ37. Recipes.**

| Way | Settings (P) | For widths | D [M] | Source |
|---|---|---|---|---|
| Raised satin | 3–4 satins on each other at 0.30, automatic underlay off | up to 7 mm | 20–27 | Wilcom (older) [V]; BERNINA: "0.30mm manual" with four layers — [Quilting techniques](https://softwarehelp.bernina.com/en/MainHelp/PART_Special/raised_embroidery/raised_embroidery-3.htm) [V] |
| **"Faux foam", narrow** | double zigzag 0.40 at 75 % of the width, top satin 0.60 | seen on lines of 3.5 mm | 7–11 | [Barnes](https://impressionsmagazine.com/embroidery/process-techniques/puffy-letters-foam-vs-faux-foam/) [V] with top 0.75; [Belova's test](https://forum.embroideres.com/articles.html/articles/adding-volume-to-the-embroidery-with-the-help-of-the-underlay-r231) [V]: 0.75 looks jagged, 0.6 "works splendidly" |
| **"Faux foam", wide** | two double zigzags 0.30, at 60 % and 80 % of the width, top 0.60 | letters | 13–22 | same |
| Foam | top 0.16, one run of 4 mm stitches down the middle, no underlay, ends capped with 0.16, loose upper thread | up to about 7 mm; shown on a tulip | 12.5 | [Hatch, puffy foam](https://hatchembroidery.com/resources/blog/how-to-digitize-for-3d-puffy-foam-machine-embroidery) [V] |
| Foam, other recipe | edge run 1 mm, double zigzag 1.5–2, top 0.2–0.3, pull compensation +5–15 % of the width | from 5 mm | 7–10 | [Belova](https://forum.embroideres.com/articles.html/articles/adding-volume-to-the-embroidery-method-2-r140) [V] |
| Plump satin | zigzag or double zigzag underlay, its margin decides the look | any satin | – | [itonoho](https://itonoho.com/overlap/) [V] |
| Same colour twice | tatami ground, thinner satin of the SAME colour on it, longer stitches where it should shine | muscles of a horse | – | [itonoho](https://itonoho.com/overlap/) [V] |

  D for "double zigzag" is a range because the texts do not say whether the spacing holds for one of its two passes or for both.
- **DZ38. Why the open top works.** The dense middle reflects light, the loose edges take it in and read as shade, so no outline is needed (Barnes). Padding and top run at the same angle. In the test it was much flatter than foam, with nearly the same number of stitches (12,455 against 11,700) (Belova).
- **DZ39. Trapunto means two things.** In Wilcom's effects it only moves the travel lines to the edges of an open fill. Real stuffing: a test with 5 mm polyester batting under calico raised petals only a little, gave thread loops and shifts; on knit cloth the petals did rise — [Belova](https://forum.embroideres.com/articles.html/articles/testing-the-trapunto-technique-r57) [V]. Not usable for a dense picture.
- **DZ40. Relief without thread.** Vertical rows have more loft than horizontal ones; the nearer the part, the steeper its rows; two sides of one thing get opposite angles; water stays flat and horizontal — [Elliott, landscapes](https://impressionsmagazine.com/embroidery/process-techniques/digitizing-realistic-designs-part-1-landscapes) [V]. Rows square to the eye shine, others are dark, so a fan of rows makes a flat leaf look bent — [Ginkgo's Grace](https://forum.embroideres.com/files/file/4440-) [V, shop text]. Long stitches only in the last of three thin layers: "no pull or push", but gloss — [Anticipate push-pull](https://impressionsmagazine.com/embroidery/process-techniques/anticipate-push-pull-in-designs/) [V].

### Inferences

- **[?] In our four pictures pad only:** turned-over petal edges (camellia), the largest koi scales, foam lobes, stamen heads, the shoulder of the crane's wing. Everything else gets its relief from direction and from the dark strip beside the part in front.
- **[?] Wilcom's raised satin sends its travel lines along the edge of every layer; they can stick out** ([itonoho](https://itonoho.com/overlap/) [V] warns of it). In our own code run them down the middle.

### Gaps

No recipe with numbers for padding a whole petal. Heights in mm: only the few in RE1–RE5.

---

## 7. Question 6: worked examples

### Takeaway

Only one flower is documented step by step with settings (BERNINA's rose, DZ6). For the rest there are orders of sewing and single settings. For koi, dragon, tiger, eagle, lily, orchid and peony there is no public recipe.

### Cited findings

**DZ41. What was sewn, and how**

| Subject | Size, stitches | Build | Source |
|---|---|---|---|
| Rose, needle-painted | 3–4 rose tones, 3 greens | fringed satin bands P 0.60, dark centre first, own underlay | DZ6 [S] |
| Rose | 128 × 160 mm, 28,930 st., 8 colours | medium base, dark shading second, light highlights; the few outlines guide the shading and hide the travel | [LindeeG](https://lindeegembroidery.com/shop/realistic-rose-1-detail) [S] |
| Rose | – | order in DZ27; one underlay for the whole flower is digitized last and sewn first | [Hatch Academy](https://academy.hatchembroidery.com/courses/digitizing-the-rose-shading-part-3) [V, titles] |
| Rose on a jacket | – | shades layered, no borders; if stiff, P 0.40 → 0.45 | (w), DZ25 [S] |
| Peony patch | – | shown as the result; the settings are demonstrated on one block: hand-punched, fringed edge on, underlay off, then density, length and profile adjusted (PE-Design 11) | [E-Shishu Kobo](https://misinsisyu.com/?p=729) [V] |
| Hibiscus | two pinks | each petal one closed shape, drawn slightly outside the line, contour stitch; veins one line out and back, triple run; satin outline (DZ26); stamen in blocks | (w), DZ26 [V] |
| Blue wildflowers | 53.6 × 89 to 114.5 × 191 mm | curved fill, lighter satin rim; white fan in the throat with single olive runs on it | DZ24 [V] |
| Daisy-like sketch flower | 89 to 191 mm | one lengthwise fill per petal, dashed black veins, even black satin rim; depth only from two staggered rings of satin anthers | [Golden Center](https://forum.embroideres.com/catalog/design/4466-golden-center-wildflower-sketch-free-embroidery-design/) [V] |
| Ginkgo spray | 45 × 89 to 96 × 191 mm | radiating fill, finer second pass of darker veins, darker rim, stems 2–3 mm satin | [Ginkgo's Grace](https://forum.embroideres.com/files/file/4440-) [V] |
| Iris | – | closer rows darken a petal without a second thread | [shop text](https://forum.embroideres.com/forums/topic/33065-whimsical-purple-iris-free-embroidery-design/) [S] |
| Lotus | – | one thread per petal, spacing ramp | [itonoho](https://itonoho.com/gradation/) [V] |
| Small ripple flower | 65 mm, 2,576 st. | five long ovals; rings 2.0 mm apart, stitch 3.5–4; centre moved sideways by at most 25 %, so the crowded side reads as shade; fails under 25 mm | [Ripple fill](https://hoopingstation.com/blogs/articles/wilcom-hatch-ripple-fill-move-the-center-point-and-turn-flat-fills-into-shaded-3d-flowers) (w) [V] |
| Heart (reads like one petal) | about 90 mm, 40 wt | base −10°; shadow two shades darker, overlap 1.0–1.5 mm; hole under the highlight with 1.0 mm margin; highlight at 45°; if threads break, highlight 10 % looser | DZ36 (w) [V] |
| Crane | – | branch, pale feather base, grey and charcoal shading, line art of wing and tail, beak, eyes | [shop text, birds](https://forum.embroideres.com/files/category/40-birds/) [S] |
| Two cranes, free-motion | 7 thread changes | silver ground of body and wings, green, dark brown feathers, WHITE over the plumage, beak, red crown; lower bird first | [Crane tutorial](https://embroideryhoopstore.com/blogs/articles/crane-machine-embroidery-tutorial) (w) [V] |
| Pheasant breast | – | dark column in the SAME direction as the fill, run under one edge only: shows as a hairline tip | DZ29 [V] |
| Koi | within 150 mm | looked good on screen; after the first sew-out the scales had to be redone because of their density | [E-Shishu Kobo](https://misinsisyu.com/?p=19746) [V] |
| Dragon on a festival coat | large patch, four files | no auto-digitizing; made as a patch and applied; the coat became quite heavy | [E-Shishu Kobo](https://misinsisyu.com/?p=27375) [V, my translation] |

**DZ42. Orders that several people share**
1. Things farthest behind first; then from the centre out and from the bottom up. WHY else one fill pushes into the next — [Medcraft](https://impressionsmagazine.com/process-technique/high-flying-outerwear-embroidery/23299/) [V].
2. Finish one flower before the next, even if threads repeat. WHY large hoops hold badly in the middle. One poppy: 9 colours, 12 changes; sorting the whole design by colour would save 33 changes and spoil the outlines (42,937 stitches, about 200 mm) — [LindeeG](https://lindeegembroidery.com/blog/item/why-you-should-stop-color-sorting-every-design-2) [V].
3. Lines, contours, eyes, beak last (Barnes, both cranes).

**DZ43. How many stitches detailed pieces have.** Long tables are in HE4, HE14 and HE15. Additional shop figures [S; stitches per cm² of the bounding box are my arithmetic]: [blossom tree and crane, panel](https://emblibrary.com/products/japanese-garden-panel-scene-blossom-tree-and-crane) 298 × 99 mm, 104,903 stitches = 356; [Japanese crane scene](https://emblibrary.com/products/japanese-crane-scene) 219 × 228 mm, 98,412 = 197; [koi panel, stained-glass style](https://urbanthreads.com/products/stained-glass-koi-panel) 298 × 140 mm, 86,306, 15 colours = 207; [magnolia](https://emblibrary.com/products/soft-magnolia-bloom) 247 × 175 mm, 55,764, 18 colours = 129; [rose](https://emblibrary.com/products/rose-bloom) 198 × 133 mm, 50,408 = 191; [tiger and panther](https://urbanthreads.com/products/yin-yang-tiger-panther) 174 × 197 mm, 50,317 = 147.
  Of 22 such pieces the middle one has 149; pictures full of feathers or scales have 200–360. Ours [M]: koi 99 (212 × 250 mm, 52,651 stitches), crane 94 (234 × 250 mm, 55,024), eagle 208 (136 × 176 mm, 50,043).

### Gaps

Lessons with settings for camellia, peony, lily, orchid, sunflower, eagle, tiger, koi, dragon, great wave. The courses that could hold them (Hatch Academy, Embroidery Legacy, LindeeG) are paid or closed to this session.

---

## 8. Question 7: faults, causes, cures

### Takeaway

Most faults come from three things: too much thread on one spot, two sets of rows that do not fit each other, and detail that runs with the grain.

### Cited findings

| Code | Fault | Cause | Cure | Source |
|---|---|---|---|---|
| **DZ44** | Stiff "bulletproof" patch | full fills on each other | share rows (DZ7); cut the ground (DZ36); D ≤ 10, stop at 12 | (w) [V]; DZ33 [M] |
| **DZ45** | Stripes, "cornrows" | two rows of one colour side by side; needle points in line; layers with unlike spacing at one angle | one row grid for all threads; irregular needle points; or turn the fill by 15° | Campbell, Images [S]; heart (w) [V]; DZ10 [?] |
| **DZ46** | Moiré | small angle or small spacing difference between layers | Wilcom: "slightly adjust" one of them. By my arithmetic that only changes the width of the stripes; use the same grid or at least 25–30° | [Color blends](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Decorative/specialty/specialty-17.htm) [V]; DZ10 [?] |
| **DZ47** | Muddy colour | opposite hues mixed row by row; too many fringes on small parts | a real between-colour; one fringed side; under 10 mm one thread | Barnes [V]; fur lessons (older) |
| **DZ48** | Veins vanish | run along the rows, or in pile | empty row or crossing line, film on pile (DZ20, DZ23) | Barnes [V]; Ginkgo [V] |
| **DZ49** | Puckering of a blend | open layers without underlay; spacing under P 0.60 in every band; one angle over a large area | own open underlay and a basting run first; the third layer has the long stitches | DZ6 [S]; Barnes [V] |
| **DZ50** | White flashes between petals | butt joints | small overlap; back petal reaches under the front one | DZ30 |
| **DZ51** | Line where a layer starts | all rows of the layer begin on one line | ragged start, 3 mm; even Nielsen's sewn sample shows such lines | DZ4 [M]; DZ5 |
| **DZ52** | "White holes" in the dark centre | rows too open in the darkest place | darkest thread a little denser there; for us first of all N 0.40 → 0.25 | DZ6 [S]; DZ1 [M] |

### Gaps

No source gives a measured limit (thread per area, contrast, angle) at which one of these faults begins, and none shows failed petals.

---

## 9. Where the sources contradict each other

| Question | One side | Other side | What I would do [?] |
|---|---|---|---|
| Which tone first | dark: Barnes, Medcraft, BERNINA, Elliott, Chinese | light: Nielsen, Ink/Stitch; medium: Campbell, Images, LindeeG | with shared rows it does not matter; else last = the one that must stay clean |
| Angle of the layers | same: Barnes, Nielsen, Campbell, Deer | crossed: Hatch 0/90, heart −10/45, Embrilliance | same for tone, crossed for highlights and lines |
| Against moiré | Wilcom: change spacing or angle slightly | whole-number ratios, one grid (Belova, Campbell, arithmetic) | one grid |
| Sum of the layers | constant (Barnes, Campbell, Brother, mySewnet) | full base plus overlay (Deer, Wilcom e4); opposed ramps that thin out in the middle (Wilcom ES 28) | constant |
| Does layering avoid pull? | "no pull or push" with three thirds (Barnes) | shading layers "also cause push and pull effect" (Belova) | plan for pull, sew a test |
| Underlay under open layers | off (Wilcom, Hatch, Janome, itonoho, Medcraft) | own open underlay (BERNINA part 10, Campbell, Images) | on, in the medium tone, across the rows |
| Runs along the rows | sink, "virtually unseen" (Barnes, Belova) | sold and visible: ginkgo, daisy sketch | empty row; strong contrast helps |
| Rim, colour | lighter (wildflower, rose, BERNINA) | darker (hibiscus, leaves) | as drawn |
| Rim, way | own satin after the shading (machine lessons) | no extra stitch, only the visible part of the palest row (Chinese hand books, X9) | satin; try the other on one petal |
| Veins | out and back, or triple run (BERNINA, hibiscus) | one long single stroke, last (EmbroiderAnything, FL1) | single where the thread can go on without a cut, else out and back |
| One layer or two | shared rows (Barnes, Campbell, Brother) | closed ground plus open rows (EmbroiderAnything, Deer); `algorithms_materials_limits.md` prefers this for petals over 20 mm, because the ground stays whole | sew both (12.7); see recipe A |
| Top of the padded satin | P 0.75 (Barnes) | too open, 0.60 (Belova, sewn) | 0.60 |
| How dense is "full"? | P 0.40 (Wilcom, Hatch lessons, Campbell) | P 0.50 (Ink/Stitch default), 0.60 for painted satin bands (BERNINA) | N 0.25 = P 0.50 for shaded parts, N 0.20–0.22 for one-thread parts on contrasting cloth |

---

## 10. Corrections to our notes

1. **`fill_row_spacing_mm` 0.4** is half the trade's density (DZ1). FP-i1 is confirmed, now by files, by a makers' leaflet (LM1) and by Wilcom's drawing.
2. **If the rows move to 0.25 mm, `fill_min_stitch_mm` 0.3 will delete the turns again**, the fault described in its own remark. [M] In 151 commercial files with rows 0.20 mm apart (6,155 turns) the turning stitch is oblique: 0.18 mm across the rows, 0.50 mm along them, 0.54 mm long. In 105 files with rows at 0.25 mm (mostly Ink/Stitch) it is 0.32 mm long, so a filter of 0.3 would still hit many of them. Copy the oblique turn, or lower the filter.
3. **Hatch's "0.80 mm" and "1 mm" bases** in the older notes are P, so N 0.40–0.50. Our present fill is that base.
4. **`china_japan_silk_hand_embroidery.md`** calls the literal 8/10 cover "far too thick" (2.5 layers of threads 0.4 mm apart). That is D 6.3 and 104–156 stitches per cm²; the middle of 220 commercial files is D 6.0 and 178 needle points per cm². The book's proportion is affordable; the proposed "cover 1.25" is D 3.1, thinner than 95 % of commercial places. The tables there "with 0.4 mm rows" inherit the same factor.
5. **`western_needle_painting_and_couture.md`**, column "With 0.4 mm rows": same factor of two; halve the spacings.
6. **Wilcom's defaults exist after all:** ramp 0.40–2.00 mm; jagged edge 3.00 mm, roughness 2; half of the range inside the drawn edge, half outside.
7. **L8, TX7 "a run must cross the fill"** holds for lines on top. It does not fit veins that *are* the grain; for them DZ23.
8. **Ragged edges of 2–4 mm** (older) are confirmed for petals by the 3 mm default.

---

## 11. Not found, and hosts that would have been useful

- **Not found:** any test of runs along rows against runs across them; a crossing angle or offset in mm against sinking; rim widths; blend width as a share of the petal; settings for peony, camellia, lily, orchid, sunflower, eagle, koi, tiger, dragon, great wave; anything on petals by Walter Floriani, Steve Freeman or Kim Huynh; Nielsen's method in their own words; a Japanese or Russian petal recipe with spacings (Russian: only the advice to lay three overlapping parts of different density in small areas, [forum](https://embroideryforum.org/viewtopic.php?f=35&t=448) [S]).
- **Blocked or empty here:** blog.bernina.com (the rose, parts 8–11: open this first, it has pictures of every step), graphics-pro.com (Campbell, Barnes), images-magazine.com (answered with errors), embroiderylegacy.com articles, wilcom.com, embroideryhooping.com, zhuanlan.zhihu.com, softwarehelp.mysewnet.com, www.amann.com, janome.com, emblibrary.com, urbanthreads.com, embroideryforum.org, broidery.ru, www.embroidery-school.com, matsubunbl.exblog.jp, minoda.co.jp, note.com, learntodigitize.net, allstitch.com, kimberbell.com, mrxstitch.com, asicentral.com, shop.coldesi.com.
- **Limits of this note:** nothing was sewn. Measurements are of machine files and drawings. Excerpts [S] may be shortened by the search engine.

---

## 12. Rules a program can use

**How sure:** A = several independent sources or measured in files; B = one good source; C = my inference, sew it first. N = distance to the neighbouring row, P = professional figure (2 N), D = mm of thread per mm².

### 12.1 Table

| Nr. | If the picture or the order shows | Sew | Value | Source | Sure |
|---|---|---|---|---|---|
| DR1 | any closed fill, 40 wt | rows closer than now | N 0.20–0.22 with one thread on contrasting cloth; N 0.25 where a second thread or vein lies in the same rows | DZ1, LM1 | A |
| DR2 | a part that another closed part will cover | ground open or cut out | N 0.25–0.30 if covered by a fill; hole with 1.0 mm margin if the cover is closed and over 2–3 mm wide | DZ32, DZ36 | B |
| DR3 | a petal, leaf or feather with a grain | one open underlay by hand choice | across the rows, N 1.75 (P 3.5), stitch 2.5, medium tone; edge run 0.4–0.5 mm inside at crisp edges only | DZ6, DZ13 | B |
| DR4 | tone changes ALONG the rows (foot to rim) | each row changes its thread once; neighbours at different places | spread 3 mm; parts under 10 mm 1.5–2; over 40 mm up to 5; fur 4 and more; the two threads pass each other by 0.5–1 mm | DZ3, DZ5 | A for the way, C for the overlap |
| DR5 | tone changes ACROSS the rows (flank to flank, wave, sky) | share of rows from 0 to 1, or two opposed ramps on one grid | sum constant: D 4–5; if ramps: P 0.40 → 2.00, spaced so that D, not the distance, runs evenly | DZ3, DZ4, DZ7 | A |
| DR6 | only a hint of shade | open rows of the darker thread exactly between the ground rows | N 0.5–0.85 (P 1.0–1.7), same direction, no underlay between | DZ8 | B |
| DR7 | two tones far apart (more than about 10 L*) | a third thread between them | at least 3 threads; red to yellow over orange | DZ4, DZ14, DZ15; the 10 L* from OM-i1 | A for the rule, C for the number |
| DR8 | part under 10 / 10–20 / 20–45 / over 45 mm long | 1 / 2 / 2–3 / 3–4 threads | flat drawing: one less | DZ14 | C |
| DR9 | darkest place (foot, under a front petal) | sew it first, a little denser | N 10 % smaller | DZ6 | B |
| DR10 | stitches inside blends | medium length, irregular needle points | 3.5 mm (3.0 in bends); never the same offset in neighbouring rows; longer only in the last layer | DZ11 | A |
| DR11 | two layers on one place | same rows, or clearly crossed | 0° or at least 25–30°, nothing between | DZ9, DZ10 | A for same/other, C for the number |
| DR12 | fine line crossing the rows by 25° or more | run on top, after the fill | double or triple, stitch 1.8–2.5 | DZ16, DZ18 | A |
| DR13 | fine line within about 10° of the rows | empty row, line sewn into it after the ground | one row empty per line; run out and back. Until that is tested: double run on top, it shows if the contrast is strong (DZ17) | DZ23 | C |
| DR14 | fine line at 10–25° | bend the rows until they follow the line, then DR13; else DR12 | – | – | C |
| DR15 | line width as drawn | under 0.3 mm single or double run; 0.3–0.5 double or triple; 0.5–0.8 triple or 1.0 satin; from 0.8 satin at least 1.0; from 1.5 tapered satin | satin P by width: 1.0 → 0.49, 1.5 → 0.47, 2 → 0.46, 3 → 0.42, 4 → 0.40, 5 → 0.37, 6 → 0.36 | DZ18, DZ21 | A for satin, C for runs |
| DR16 | lines closer than 1.2 mm from middle to middle | end every second one | toward the foot of the petal | DZ22 | B |
| DR17 | dozens of veins | ends at different places | 2–5 mm before the rim, neighbours at least 1 mm apart | DZ19, [M] | B |
| DR18 | sewn line wider than drawn | tone its thread down toward the ground colour | share = drawn width / sewn width (0.24 / 0.40 = 60 %) | section 3, OM-i3 | C |
| DR19 | light rim on a petal | satin of its own, lighter than the petal, after shading and veins | 1.0 mm for 0.5–0.8 mm drawn, P 0.49, run below, 0.3–0.5 mm on the petal, petal rows end unevenly 0–1 mm under it; stops where the drawing stops | DZ24–DZ30 | A for the way, C for mm |
| DR20 | turned-over edge | own shape, stitches across the fold, last | padded: double zigzag P 0.40 at 75 % of the width, top P 0.60; up to 7 mm wide | DZ28, DZ37 | B |
| DR21 | petal behind another petal | darker rows along the border, reaching under the front petal | strip 3–5 mm, every second row dark; front petal overlaps 0.5–1.5 mm | DZ30, DZ31, X8 | B |
| DR22 | flower in the foreground, round narrow part | padding | widths 2–7 mm; one padded thing next to flat ones; never whole petals | DZ37, DZ40 | A |
| DR23 | several flowers | finish one before the next | back to front, centre outward | DZ42 | A |
| DR24 | finished file, every 1.5 mm square | check D | below 3.5: too thin; above 10: look; above 12: change; above 16 only in raised satin | DZ33 | A for the statistics, C as a limit |
| DR25 | finished file | check stitches per cm² of the box | 130–360 for pictures with feathers, scales, petals | DZ43 | B |
| DR26 | cloth with pile | film on top before fine lines | always | DZ17 | A |

**About the five recipes.** Each step comes from the source in its last column, but nobody has sewn these combinations: all five are C as a whole [?]. Sew the tests in 12.7 first.

### 12.2 Recipe A: wide petal with dozens of light veins and a light rim

Camellia: 21–45 mm from foot to rim, 28–40 mm wide, veins 0.24 mm wide and 1.5 mm apart, rim 0.77 mm. Threads: dark red, main red, salmon or pink for the veins, cream. 40 wt, woven cloth.

| Step | Sew | Direction | Spacing | Stitch and ends | From |
|---|---|---|---|---|---|
| A.0 | nothing yet: trace the veins and make them rows of the fan; between two veins at distance d lay round(d / N) − 1 ground rows; where d is under 1.2 mm, end every second vein | – | N 0.25 | – | DZ22, DZ23, FL-i2 [?] |
| A.1 | underlay in main red, 1 mm inside; edge run 0.4–0.5 mm inside on the rim side | across the rows | N 1.75 (P 3.5) | 2.5 | DZ6 |
| A.2 | dark red from the foot to about 1/3 of the length; also every second row in a 3–5 mm strip beside the petal in front | along the rows | N 0.25 (P 0.50, D 4.0), one grid for both reds | 3.5; 3.0 in bends; ends spread 3 mm, up to 5 | DZ5–DZ7 |
| A.3 | main red in all remaining stretches; it starts 0.5–1 mm before the dark thread ends; vein rows stay empty | same | same grid | outer ends uneven by 0–1 mm under the rim | DZ7, [?] |
| A.4 | veins in the empty rows, from the foot out and back through the same holes | same | one row each | 2.0–2.5; ends 2–5 mm before the rim, no two alike | DZ18, DZ19, DZ23 |
| A.5 | branches that cross the rows: double or triple run on top | own line | – | 2.0–2.5 | DZ16 |
| A.6 | rim, cream: satin 1.0 mm over a run near its outer edge; under 0.5 mm drawn a triple run | across the rim | P 0.49 (D 4.1) | reaches 0.3–0.5 mm onto the petal; stops where drawn | DZ24–DZ30 |
| A.7 | turned-over edge: double zigzag at 75 % of the width, satin on top; from 3 mm width cut the reds below, margin 1.0 mm | across the fold | P 0.40, top P 0.60 | up to 7 mm wide | DZ28, DZ36, DZ37 |
| A.8 | the petal in front, 0.5–1.5 mm over this one | – | – | – | DZ30 |

- **Thread:** underlay 0.6 + rows 4.0 + veins 0.7 = **D 5.3**; about 9 to 10 in the 1 mm strip of the rim.
- **Why shared rows here, although the sister note prefers ground plus rows for large petals [?]:** the tone changes only once along each row, so a petal gets about one extra change of thread per row (100–150), not some 500 thread ends as in its method A; and the rim still has to go on top.
- **Simple version** if rows cannot be shared yet: main red closed at N 0.25; dark red over the foot third at N 0.50, exactly between the ground rows, ends spread 3 mm (D 6.0 there); veins as traced double runs on top; rim as above. This is Deer's and EmbroiderAnything's build (SM1), sewn by others.
- **In 60 wt:** veins only, needle 65/9 for the whole design (LM-i5).

### 12.3 Recipe B: leaf with midrib and side veins

Camellia leaf: side veins 0.3 mm wide and 5 mm apart, midrib 0.65 mm tapering. Threads: dark, middle, pale green, vein green, cream.

| Step | Sew | Direction | Spacing | Stitch and ends | From |
|---|---|---|---|---|---|
| B.1 | underlay in middle green in each half; edge run 0.4–0.5 mm inside | across the rows | N 1.75 | 2.5 | DZ6 |
| B.2 | first half: dark green from the midrib over 1/3 of the half, middle green to the edge | parallel to the drawn side veins | N 0.25, one grid | 3.0–3.5; spread 3 mm, at most a quarter of the half's width | DZ5–DZ7, L1; [?] |
| B.3 | second half the same way, 0.3–0.5 mm over the first at the midrib | parallel to its own side veins | same | same | L3, F12 |
| B.4 | only where the leaf bends to the light: pale green, strongly fringed, sparse | same rows | P 1.0 or wider | – | after DZ6 |
| B.5 | side veins: in empty rows if parallel to the rows, else triple run on top | along the vein | – | 2.5; end 1–1.5 mm before the edge | DZ18, DZ23 |
| B.6 | midrib: satin 1.0–1.2 mm, tapering to a double run in the last quarter, over the roots of the side veins | across | P 0.49 | – | DZ21 |
| B.7 | cream serrated contour: triple run, or satin 1.0 where it is thicker | along the edge | P 0.49 | 1.8 | drawing [M] |

- **Thread:** D 5–5.5. **Leaf under 20 mm:** one green, no side veins (L6), midrib as a run or as the seam of the two halves.

### 12.4 Recipe C: long feather

Crane: primaries 5–7 mm wide and 40–60 mm long, coverts 4–5 mm, contour 0.40 mm, plume barbs 0.37 mm wide and 2.5 mm apart. Threads: feather, grey, dark.

| Step | Sew | Direction | Spacing | Stitch and ends | From |
|---|---|---|---|---|---|
| C.0 | feathers farthest behind first, the whole wing in one sense | – | – | – | Elliott, [Animals](https://impressionsmagazine.com/process-technique/digitizing-realistic-designs-part-3-animals/16283/) [V] |
| C.1 | edge run 0.4–0.5 mm inside | along the edge | – | 2.5 | Elliott [V] |
| C.2 | up to 5 mm wide: one satin. Wider: two vanes, one on each side of the shaft | like the barbs, 35–45° to the shaft, toward the tip | P by stitch length: 4 mm 0.40, 5 mm 0.37, 6 mm 0.36 | width / sin(angle) at most about 7 mm: 5 mm at 45° = 7.1; a 3.5 mm vane at 35° = 6.1 | Elliott [V]; DZ21; angle [?] |
| C.3 | next feather, turned a few degrees | 5–10° against its neighbour | same | – | "vary the angle slightly" (Elliott) [V]; degrees [?] |
| C.4 | grey from the shaft outwards: every third or fourth row of the vane | same rows | sum unchanged | ends spread 1–1.5 mm | DZ7; [?] |
| C.5 | dark tip as a hairline: dark satin in the SAME direction, a run under its outer edge only; up with the run, back with the satin | same rows | as C.2 | – | DZ29 [V] |
| C.6 | shaft: triple run, or 1.0 mm satin tapering | along the shaft | – | 2.5 | DZ18 |
| C.7 | drawn contours and plume barbs: run out and back | along the line | 2.5 mm apart as drawn | 1.8 | [M] |

- Outer edge clean, as in the drawing; a fringe of about 0.6 mm only for soft birds. Feathers overlap "pretty deeply" (AF15), nobody gives a number; start with 20–30 % as in fur tufts, and sew the covered foot of the lower feather at P 0.6–0.8 [?].
- **Thread:** D 5–8.

### 12.5 Recipe D: koi scale

Scales 6–8 mm, cream arc 0.74 mm (0.55–0.92) on the navy fish.

| Step | Flat version (use this first) | Raised version (only the 10–20 largest scales on the back) | From |
|---|---|---|---|
| D.1 | body in one closed fill along the body, N 0.22–0.25, with its underlay | body ground opened to N 0.40 (P 0.80, D 2.5) under these scales | DZ1; DZ32 |
| D.2 | – | from the tail to the head, each scale as its own satin or curved fill, spreading toward the free edge | X21, AS rules |
| D.3 | – | padding: double zigzag P 0.40 at 75 % of the width; top P 0.60 | DZ37 |
| D.4 | dark root: open rows of the darker thread over 1/3 of the scale, between the body rows, N 0.50, spread 1.5–2 mm | dark thread takes the inner third of the top rows, spread 1.5–2 mm | DZ5, DZ8 |
| D.5 | arc: cream satin 1.0 mm, P 0.49; where thinner than 0.5 mm triple run, stitch 1.8 | same, last | DZ21 |
| D.6 | smaller and simpler toward belly and tail; under 3 mm only arcs (X22) | – | X22 |

- **Thread:** flat D 5–7; raised about 10, up to 13 if both passes of the zigzag have that spacing. **Fish shorter than 150 mm:** flat version only; at that size a professional had to redo the scales because of their density (DZ41).

### 12.6 Recipe E: wave crest

Navy water, cream stripes, cream foam with a drawn contour.

| Step | Sew | Direction | Spacing | Stitch and ends | From |
|---|---|---|---|---|---|
| E.1 | body in navy with open underlay; leave it out under the foam except for 1.0–1.5 mm | along the flow, bending with the wave; flat water horizontal | N 0.20–0.25 | 3.5–4 | DZ40, W1, W3 |
| E.2 | lighter blue toward the crest. Here the tone changes ACROSS the rows, so shares or ramps work: 0 → 50 % of the rows | same rows | one grid, D constant; or P 0.40 → 2.00 against 2.00 → 0.40 | ends ragged where the tone stops along a row | DZ3, DZ4 |
| E.3 | cream stripes from 1.0 mm: tapered satin; narrower: two to four empty rows filled with cream runs | satin across the stripe | P by width (DR15) | – | DZ21, DZ23 |
| E.4 | foam lobes one by one, back to front, overlapping, each a split satin | near vertical, changing from lobe to lobe | up to 7 mm: double zigzag P 0.40 at 75 %, top P 0.45–0.60; larger: fill N 0.25 | split at 7 mm or shorter | clouds in [Elliott](https://impressionsmagazine.com/embroidery/process-techniques/digitizing-realistic-designs-part-1-landscapes) [V]; DZ37 |
| E.5 | contours as drawn, last | along the line | – | 1.8 | DZ42 |
| E.6 | drops: satin from 1.5 mm; smaller ones leave out | – | P 0.47 | – | DZ21 |

- **Thread:** body D 5–6, foam 7–11.

### 12.7 Sew these first

1. Three squares of 40 mm: N 0.40, 0.25, 0.20, same thread, on the client's cloth. Decides DR1.
2. One vein strip: single and double run (a) on top along the rows, (b) on top crossing at 30°, (c) in an empty row; each in 40 and 60 wt. Decides DR12 to DR14; no published test exists.
3. One camellia petal: today's file; one thread at N 0.25 with veins; recipe A; the simple version of A. Look at it from 0.5, 1 and 2 m.
4. A 40 mm strip of turned-over edge: 3, 5 and 7 mm wide, with and without the zigzag, top P 0.60.
