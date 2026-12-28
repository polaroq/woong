# Shading with several threads: methods a program can compute, and what thread, needle, cloth and machine allow

Written 2026-12-28. Motif size assumed everywhere: 250 mm high.

**Marks.** [V] = page or paper read by me. [S] = only the search engine's excerpt seen. [M] = my own calculation, measurement or simulation. [?] = my inference, not tested on cloth.

**Words.** *Row* = one thread line. *Pitch* = distance from one row to the next, every row counted. *Written spacing* = the number in thread makers' charts and commercial programs; it counts every second row, so "0.40 mm" written is a pitch of 0.20 mm (LM1). *Ground* = the closed layer. *Overlay* = open rows on top of it. *Share d* = the part of the surface that the lighter thread should show. *Thread per area* = mm of thread per mm², which is 1 divided by the pitch. *Covered width* = how broad a thread lies on the cloth.

My codes: SM methods, OM mixing, FL fine lines, LM limits, RE relief, PT patents. Codes SH, TX, FP, DF, NU, LT belong to older notes. In this folder NP belongs to `western_needle_painting_and_couture.md`, HE to `what_makes_it_high_end.md` and DZ to `digitizing_shading_and_layers.md`; `china_japan_silk_hand_embroidery.md` is called "the silk note" here.

---

## 0. Short answer

1. **Our petal fills are far too open. A second thread has room.** The trade's "0.40 mm" counts only every second row, so one thread lies every 0.2 mm (LM1) [V]; commercial files confirm it (DZ, section 0). In our newest camellia file the rows of the red petals lie 0.34 mm apart (median) and carry 3.4 mm of thread per mm², underlay included. Our own satins lie 0.17–0.18 mm apart and carry 7 to 8.5. If a thread covers 0.33 mm, 13 % of the red petals stays bare (LM-i7) [M]. In a model petal such gaps shift the mean colour by 36 ΔE on ivory cloth and by 6 on black; rows every 0.25 mm leave only 0.2 % bare (LM-i3) [M].
2. **The best-documented method** is EmbroiderAnything (2026): a closed ground at 0.25 mm pitch, a second thread on top in the same direction with rows 0.33 mm / d apart, and highlights thinner than a thread as single long strokes at the end (SM1, FL1) [V]. Four subjects were sewn at 99 mm, a zebra at three sizes. The paper gives all values; its code may not be used commercially (licence taken from our older note).
3. **One layer is enough.** Whole stretches of rows can go to one thread or the other. In my simulation of one petal this showed the shading and the veins with 4.8 mm of thread per mm², less than a normal trade fill (5.1) [M] (section 8). The gains came in this order: closing the ground, tracing the veins, the second shade.
4. **Random-needle embroidery has been computed for machines.** Two Nanjing University patents describe it from picture to needle points, a third the choice of colours; all have lapsed (SM3–SM5) [V]. It crosses its stitches, so it destroys the grain. Its error correction is worth taking.
5. **Distance decides between shade and stripe.** Two threads 8 L* apart, laid one by one at 0.25 mm pitch, melt into one tone from a little over 1 m, at 0.40 mm pitch from about 2 m. One light row among two or three dark ones shows as a line up to 1.5–2 m (OM-i1) [M].
6. **A light thread counts more than its share.** 10 % cream on dark red lifts the mean lightness from 28 to 41, 25 % to 54 [M]. Dozens of cream veins turn a red petal pink. Take a rose 10–14 L* above the ground.
7. **Colour cannot be predicted from shares alone.** Such models missed woven mixes by 12 to 27 ΔE (OM2) [V]. Nobody has published a measurement for embroidery. A sewn strip per thread pair is needed.
8. **A vein is one thread.** On the trial petal the drawn veins are 0.2–0.3 mm wide at half height [M]. They need 0.8 mm between them to stay separate (FL5) [V]; read as free room, that is 1.2 mm from middle to middle (DZ22). So nearer than about 7 mm (at 0.8) or 12 mm (at 1.2) to the foot every second one has to end.
9. **Limits.** 4 to 7 mm/mm² has been sewn in layers (SM1). Public designs carry 5.0 to 8.8 over their covered cloth, our four pictures 5.3 to 6.0 (LM-i7). Two full trade fills are 10; in commercial files 95 % of all places carry less than 12 (DZ, section 0). Raised satin reaches 20 to 27, but only in columns up to 7 mm wide. No source gives a threshold for puckering or thread breaks.
10. **Relief.** A second, crossed fill layer added 0.39 mm (RE1) [V, M]. Foam is 1.5–3 mm.
11. **Patents.** Brother's basic photo method is free since 2021. Sixteen newer US patents of Brother run until 2028–2040. Closest to our plans: US 8,867,795, US 8,065,030, US 9,080,268, US 8,897,909 and, in Japan, JP 4915434 (section 6).

### What the client's pictures ask for [M]

| Part (without outline and rim) | Lightness L* (10 / 50 / 90 % of the area) | Light streaks |
|---|---|---|
| Camellia, red petals, 48 cm² | 32 / 36 / 40 | 3.6 % of the area stands more than 10 L* above its surroundings (mean L* 50), 8.5 % more than 5 (L* 44) |
| Camellia, pink petals, 10 cm² | 59 / 64 / 73 | 7.9 % more than 10 (L* 78), 19 % more than 5 (L* 73) |
| One red petal (upper left, the trial petal), 9.7 cm² | 33 / 36 / 41 | 5.0 % more than 10 (L* 50), 10 % more than 5 (L* 45) |
| Peony, dark red, 30 cm² | 24 / 25 / 26 | 2.2 % more than 10 (L* 65): single lines on a flat colour |

On the trial petal one colour axis carries 95 % of the colour variation in linear light (72 % in Lab), so two threads can carry its shading. The two shades are only 8.6 ΔE apart; the veins stand about 14 L* above the ground beside them.

Koi, crane and peony are flat colours with single contrasting lines. They need section 3 more than section 1.

---

## 1. Published methods for shading with several threads (question 1)

### Takeaway
Two families exist. One keeps a closed ground and varies the spacing of a second thread in the same direction; it keeps the grain and fits the client's pictures. The other crosses many short stitches in passes and corrects the remaining colour error each time; only its error correction is useful here.

### Cited Findings

| Code | Method | From colours to threads | Share of each thread at a place | Against piling up | Stitch, direction, order | Really sewn; code |
|---|---|---|---|---|---|---|
| **SM1** | [EmbroiderAnything](https://arxiv.org/abs/2612.17744), 2026 [V] | two threads per region: 10th and 90th percentile on the main colour axis (in CMY); one thread if they differ ≤ 8 ΔE; nearest spool by CIEDE2000 | d = position of the pixel between the two ends | same direction; top rows at 0.33 mm / d on a ground at 0.25 mm; needless strokes removed | ≥ 0.7 mm; along a direction field; ground first, then top | yes: 4 subjects at 99 mm, a zebra at 50, 99 and 145 mm, home machine, kit of 96 spools, 37–41 spool loads per piece; code PolyForm Noncommercial (older note) |
| **SM2** | [Liu Zhenyuan et al.](https://doi.org/10.1111/cgf.14770), 2023 [S] | person draws regions and directions; two threads per region | as SM1, which took it from here | streamlines optimised for smoothness and connection | 0.4 mm thread | several patterns sewn; code MPL-2.0, a research prototype that writes files for a Bernina B590 (older notes) |
| **SM3** | Nanjing Univ., [CN101859335](https://patents.google.com/patent/CN101859335A/zh), 2010 [V] | 6 threads (one per needle) out of 454 DMC colours by a genetic algorithm | each window takes the thread that best repairs the remaining error | ground covers only 10–30 % (example 20 %); windows > 90 % covered are skipped | crossing stitches θ ± β; windows start at 5–20 px and halve each pass (example 8, 4, 2 px); length 1–1.5 windows | written for computer embroidery machines; picture of a lotus, no measurements; lapsed 2015 |
| **SM4** | Nanjing Univ., [CN103294864B](https://patents.google.com/patent/CN103294864B/zh), 2013 [V] | below 10 % cover the nearest thread, above it the thread solved back from the area-weighted mix | fitness = colour (weighted by importance) + stitch length + cover + angle | density per region (0–1) found by a genetic algorithm (20 individuals, 20 generations) | N crossings as ground, N as fine layer; mean length 10–30 px; direction 0.2 × region + 0.8 × local; important threads last so nothing hides them | needle points = pixels × thread width; lapsed 2018 |
| **SM5** | Nanjing Univ., [CN104063562B](https://patents.google.com/patent/CN104063562B/zh), 2014 [V] | snap to 454 threads in Lab, keep colours up to 80 % cumulative, cluster into a given number, graph cut, merge regions < 0.5 % | – | – | – | colour step only; lapsed 2024 |
| **SM6** | [MasterSu](https://www.mdpi.com/2071-1050/14/12/7094), 2022 [V] | K-means (example 3 colours) | layers are stages: start, transition, finish | – | long/short pairs, start lengths l·(n−j+1)/n; person draws the curves | only a drawing program's picture; nothing sewn, no mm |
| **SM7** | [Ma & Sun 2022](https://link.springer.com/10.1007/s00371-021-02195-2), [Ma 2018](https://www.aminer.org/pub/5bbacb3717c44aecc4eabae4/stitches-generation-for-random-needle-embroidery-based-on-markov-chain-model), [Zhu 2022](https://www.jcad.cn/article/doi/10.3724/SP.J.1089.2022.18962) [S] | – | crossings of a layer spread as evenly as possible, so that a layer acts as one colour | new stitches relaxed against the layer below | Markov chain for the stitches | not seen |
| **SM8** | Softfoundry, [EP1102881A1](https://patents.google.com/patent/EP1102881A1/en), 1998 [V] | nearest thread | shorter stitches where darker | – | grain from a local Fourier transform: one peak → parallel, two → crossing stitches; 1–5 mm; thin curves last on top | product of its time; free |
| **SM9** | Brother, [US 6,629,015](https://patents.google.com/patent/US6629015B2/en), 2000 [V] | nearest thread to a computed colour | the colour of a segment is solved so that it and its two flanking areas average to the picture | a counter per pixel; covered segments removed | short segments along the local angle; weak pixels take it from strong neighbours | sold in their software; expired 2021 |
| **SM10** | Brother, [US 8,473,090](https://patents.google.com/patent/US8473090B2/en), 2011 [V] | single threads or two-thread mixes 1:1 or other | gradual areas in steps (example 16) | parallel rows of equal spacing | gradual areas at one angle first, abrupt areas along the pixel angle | shown as expired for fees |
| **SM11** | DRAWstitch, [US 10,132,018](https://patents.google.com/patent/US10132018B2/en) [V] | 0.6 mm pixels, 10–15 threads by median cut | – | polylines joined up to 2.5 mm, short ones absorbed | along the Sobel angle; dark → light or the reverse, by cloth | product; active to 2037 |
| **SM12** | [CN101333740B](https://patents.google.com/patent/CN101333740B/zh), 2007 [V] | yellow, magenta, cyan, black (+ white) | stitches per 2 × 2 mm cell from the grey value (example 4) | each colour has its own direction | yellow → magenta → cyan → black | lapsed 2014 |
| **SM13** | [Wilcom Multi Blend](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Decorative/specialty/specialty-18.htm) [V], [Color PhotoStitch](https://docs.wilcom.com/embroiderystudio/27/en/OnlineHelp/Automatic/automatic_photos/automatic_photos-11.htm) [V], [PE-DESIGN photo stitch](https://www.manualsdir.com/manuals/377019/brother-pe-design-ver5.html?page=193) [S] | Wilcom: 5–6 greys, 7–10 threads simple, 14–16 complex, ≤ 20 | Multi Blend: 2, 3 or more layers with opposite density profiles (SH10) | underlay off | PE-DESIGN: stitches 2–10 mm, at most 2.5–5 lines/mm | commercial; no spacings published |
| **SM14** | [Automatic thread painting](https://arxiv.org/abs/1802.04706), 2018 [V] (string pictures, not embroidery) | one thread | all possible lines are weighted at once by least squares, then picked one after another | each picked line passes its error on to its neighbours | straight chords | drawn; a user study preferred it to greedy picking |
| **SM15** | Language models asked for stitch lines, a test in the appendix of [SM1](https://arxiv.org/abs/2612.17744) [V] | the model chooses; 12–14 colours, SM1 321 | "shade with a few flat bands at most" | – | each part one block of parallel rows | scored, not sewn: the two best models cover 82–86 % of the object, two small ones 2–7 %; a program written by a model covers 96 % |

**Details worth coding**
- **SM1, how it connects** [V]: a hop is allowed if it stays on the object, moves at most 0.4 mm off the stitch direction, and is either shorter than about 1.5 mm or within 10° of the direction and at most 4 mm. If no hop is allowed, the thread runs back over rows it has already sewn, into the same holes. On one picture this cut the time from 162 to 74 minutes and the cuts from 729 to 276.
- **SM1, what it removes** [V]: a stroke under 5 mm goes if the tone (cover blurred at 1.5 thread widths) changes by at most 0.02, or in the ground if at most 20 % of its place becomes bare.
- **SM1, cost** [V]: at 800 stitches per minute and 12 s per cut, cuts are 72 % of the time (median). Median pattern: 62 minutes, 215 cuts, 98.5 % covered. The zebra took 36 minutes at 50 mm and 188 at 140 mm.
- **SM1, thread sets** [V]: colour error (root mean square, in 8-bit levels) with the best 8, 28 and 96 spools 30.8, 22.6 and 19.0; with the maker's sets of the same size 47.3, 29.4 and 21.7. With 28 spools a red phone box came out magenta.
- **SM1, what people liked** [V]: direction smoothed over 0.5 mm, not 2 mm. An optimiser that made the rows 11 % less curved but cover less was liked least.
- **SM1, under thread** [V]: the white bobbin thread showed "in places on the front" and changed the colours slightly. The authors suggest matching it to the needle thread.
- **SM3, step by step** [V]: (1) choose as many threads as the machine has needles (genetic algorithm: 100 individuals, 500 generations, crossover 0.8, mutation 0.15). (2) Ground: blocks of at least 100 px, crossings at θ ± β, 10–30 % cover. (3) Fine passes with windows of 8, 4 and 2 px, moved by half a window; skip a window that is over 90 % covered. (4) Take the thread nearest to the repair colour (next point); under 20 % cover simply the one nearest to the picture. (5) Split stitches over 20 px, join ends of one colour closer than 3 px. (6) Pixels × thread width = mm.
- **SM3, repair colour** [V]: thread colour = nearest to α × missing colour + (1 − α) × picture colour, α = 0.5. A larger α looks better from afar.
- **SM9, the same idea, free** [V]: choose each segment so that segment and surroundings together average to the picture.
- **Feathered edge, free** [V]: [Brother CN1044504A](https://patents.google.com/patent/CN1044504A/zh) (1988, expired) moves needle points in or out along an edge, by up to 20 % of the stitch length in its example, in repeating groups (3 normal, 2 moved) or at random.
- **"Elongated zigzag"** [V]: a digitizer draws the sides of a fill as long points, "that make the tips a progressively lighter density" ([Impressions](https://impressionsmagazine.com/embroidery/design-digitizing/on-design-mighty-shot/)).

### Inferences
- **SM-i1 [?]** Our rows already do what the streamlines of SM1 do, and they follow the drawn veins better than a generic field would. What is missing is closer rows and the last step: which thread sews which stretch.
- **SM-i2 [?]** SM3, SM9 and SM14 use the same principle independently: decide a stretch, then pass on what it got wrong. SM3 has lapsed, SM9 is expired, SM14 is a paper. This is the safest and simplest way to spread threads over rows.
- **SM-i3 [?]** Genetic algorithms (SM3, SM4) are not needed for a petal with one colour axis.

### Gaps
- No neural network found whose output is stitches; SM15 shows what general language models do when asked. [EmbroMaster](https://arxiv.org/abs/2611.35475) and [a customisation method](https://arxiv.org/abs/2509.18948) make pictures only.
- Only one code under a free licence blends two threads along a curved field: SM2. MPL-2.0 asks that changed files stay open. Regions and directions have to be drawn by hand. Not tested by us.
- Nobody has measured the colour of sewn shading against the target.

---

## 2. Optical mixing (question 2)

### Takeaway
Measurements exist for woven yarns, not for embroidery: a mix is seen as its average colour only roughly, and models based on area shares miss by 12 ΔE or more. Whether rows look like shade or like stripes depends on pitch, lightness step and distance, and can be estimated.

### Cited Findings
- **OM1** [V] 21 woven satins, yarns 0.125 mm wide, mixed from cyan, magenta and yellow. Twelve people compared each with a plain patch of the same measured colour at 50 cm. They saw a mean difference of 4.8 ΔE*ab (2.2–7.4). One-colour cloth came out at 3.5, mixed cloth higher, with no difference between two and three colours. The yarns stayed visible at 50 cm — [Chae 2019](https://koreascience.kr/article/JAKO201920461984500.page).
- **OM2** [V] 140 fabrics, yarn 0.175 mm. Mean error of colour models that know only the area shares: Kubelka–Munk with linear averaging of K/S 27.0, logarithmic 14.5, exponential 11.9 ΔE_CMC(2:1). Models with the three-dimensional yarn structure: 8.6 on average, best 5.0. Double layers looked darker and less saturated than single ones, because of shadows — [Chae 2018](https://koreascience.kr/article/JAKO201821464985834.page).
- **OM3** [S] Other woven models: about 5 ΔE*ab with geometry plus logarithmic mixing ([Mathur et al. 2009](https://vufind-test.katalog.k.utb.cz/SummonRecord/FETCH-LOGICAL-c4044-173290b6fc0101eb467599b22442bcf6f2509969ef645c1445bfb553f80d1ef73)); woven against plain 5.7 ([2020](https://link.springer.com/doi/10.1007/s12221-020-9369-y)); 240 two-colour stripes predicted within 2.5 ΔE_CMC ([PolyU thesis](https://theses.lib.polyu.edu.hk/handle/200/8478)).
- **OM4** [V] Coloured-yarn wovens: a* and b* do not change linearly with the yarn share, and thread density alone shifts the colour by 1.5–11.8 ΔE_CMC — [Polymers 10/783](https://www.mdpi.com/2073-4360/10/7/783), [10/146](https://www.mdpi.com/2073-4360/10/2/146).
- **OM5** [V] Tufted carpet in two colours: hue difference below 30° blends; 30–60° looks like dots of colour; 60–120° like a mosaic; above that a mottled heather. 43 of 45 pairs fitted. The authors give no lightness limit and no viewing distance — [Fibers 13/126](https://www.mdpi.com/2079-6439/13/9/126).
- **OM6** [V] Eye resolution, 18 people, 100 cd/m²: 94 pixels per degree for light–dark, 89 for red–green, 53 for yellow–violet — [Ashraf et al.](https://arxiv.org/abs/2410.06068). One light plus one dark line needs two pixels, so 47 pairs per degree.
- **OM7** [V] In two-colour 3-D prints lines 0.7 mm apart make grey tones through the visible width of each colour. The authors did not calibrate the tone people see — [Kuipers et al.](https://arxiv.org/abs/1805.01375).
- **OM8** [S] Printed lines coarser than 100 per inch (0.25 mm) show at reading distance ([US 5,283,140](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5283140)). Narrow stripes pull neighbouring colours towards each other more than wide ones ([study](https://escholarship.org/content/qt45b04280/qt45b04280.pdf)).
- **OM9** [V] Interleaved threads look less saturated than the picture. SM1 therefore raises the chroma of both threads by 15 %, but only in patterns with free colours, not in those sewn with real spools.

### Inferences

**OM-i1 [M] Shade or stripe.** Smallest lightness step between the two threads that is seen as lines, on a ground of L* 35. First number from [Barten's model](https://arxiv.org/abs/1304.1419), second from the resolution model in OM6. They differ up to tenfold up close, so read them as a range. "–" = never seen as lines.

| Rows | 0.5 m | 1 m | 1.5 m | 2 m | 3 m |
|---|---|---|---|---|---|
| 1 light, 1 dark, pitch 0.20 mm | 0.3–1.8 | 14–21 | – | – | – |
| 1 light, 1 dark, pitch 0.25 mm | 0.2–1.2 | 2.4–7.3 | – | – | – |
| 1 light, 1 dark, pitch 0.40 mm | 0.1–0.6 | 0.3–1.8 | 1.7–5.7 | 14–21 | – |
| 1 light, 2 dark, pitch 0.25 mm | 0.1–0.7 | 0.4–2.4 | 2.7–7.8 | about 30 | – |
| 1 light, 3 dark, pitch 0.25 mm | 0.1–0.7 | 0.3–1.6 | 0.8–3.9 | 3.3–9.2 | – |
| a vein every 2 mm, pitch 0.25 mm | 0.1–0.8 | 0.2–1.2 | 0.3–1.9 | 0.5–2.9 | 1.5–6.7 |

- For shading: two threads at most 8–10 L* apart, pitch 0.25 mm. Laid one by one they melt from a little over 1 m; one light row among two or three dark ones only from 1.5–2 m. For veins: at least 10 L* above the ground, which shows as far as 3 m.
- Even at full contrast alternating rows vanish at 1.35 m (pitch 0.25) or 2.15 m (pitch 0.40). With equal lightness and only a yellow–violet difference, at 0.76 m and 1.2 m.
- "Seen" is not "disturbing". The threads have a relief of their own (2–6 L* in soft light, LT notes), and streaks weaker than that should read as sheen [?].

**OM-i2 [M] Average in linear light, not in L*.** Mean lightness when the lighter thread shows 10 / 25 / 50 %:

| Dark L* | Light L* | 10 % | 25 % | 50 % |
|---|---|---|---|---|
| 28 | 88 (cream) | 41 | 54 | 69 |
| 28 | 60 (rose) | 33 | 40 | 48 |
| 35 | 55 | 38 | 41 | 47 |

**OM-i3 [M] A thread is wider than the drawn vein, so tone it down.** Luminance of the vein thread = ground + (drawn vein − ground) × drawn width / thread width. On the trial petal the veins (L* 48 on 34, drawn 0.2–0.3 mm wide, sewn 0.33 mm wide) become L* 43–47. In the simulation, veins toned down to 60 % of the contrast kept most of their match (0.67–0.75 instead of 0.73–0.76) and the colour error fell by 0.4–0.5 ΔE. A 60 wt thread in the full drawn colour kept a match of 0.71–0.76 and lowered the error by 0.2–0.3 ΔE (LM-i5).

**OM-i4 [?] Shine and direction.** Threads lying in one direction take the same shine, so the shares stay as planned. White shine is added to both and brings them closer: streaks fade in the glare and are clearest in soft light. A matte thread beside a shiny one would change places with it as the piece turns. Use one kind of thread for ground and veins.

**OM-i5 [?] Calibrate.** Per thread pair sew 0, 25, 50, 75 and 100 %, on the ground really used, scan, average in linear light. Use this curve instead of a formula.

### Gaps
- No measured mix for embroidery, in English, Chinese or Korean searches. No Neugebauer model for thread.
- No published contrast limit between shading and stripes. The table is my calculation.

---

## 3. Fine lines as part of the grain (question 3)

### Takeaway
One published method sews lines thinner than a thread as single continuous strokes on top of the fill. The rest is known only in parts: error diffusion over lines, minimum lengths and minimum distances. Needle points cannot draw veins that run along the rows.

### Cited Findings
- **FL1** [V] SM1's ridge threads: a whisker is 0.15–0.30 mm wide, "narrower than one thread". A ridge is where the edge strength peaks across the stitch direction and stands ≥ 0.1 (on a 0–1 scale) above the median within six thread widths. Ridges are thinned to lines. Every branch longer than 1.5 mm becomes one stroke in the colour of the picture beneath it, over the fill, sewn together with the top thread of that colour. Effect on the median pattern: no extra time, 2 % fewer cuts — [EmbroiderAnything, A.8](https://arxiv.org/abs/2612.17744).
- **FL2** [V] In the same work a row changes thread only where the new colour holds for at least 2 mm.
- **FL3** [V] The 1998 method sews thin curves last, on top (SM8). The Nanjing method sews important threads late (SM4). Brother's US 9,080,268 does the reverse: high-contrast lines first, the rest around them (section 6).
- **FL4** [V] Error diffusion over lines (SM14): a picked line's error is spread evenly over the lines within 2 px. The result keeps more detail than picking the best line each time.
- **FL5** [V] Two courses of thread less than about 0.50 mm apart "may start to look like a solid fill"; doubled lines need "0.80 mm or more between them". Whether he measures from middle to middle or the free room is not clear; as free room it is 1.2 mm from middle to middle (DZ22). My trial used 0.8 mm from middle to middle. The same author advises to "reduce layering if you are shading in the same angle as the primary fill" — [Campbell](https://impressionsmagazine.com/?p=169753).
- **FL6** [V] Lines made of needle points should cross the stitches at about a right angle — [Wilcom, user-defined splits](https://docs.wilcom.com/embroiderystudio/26/en/OnlineHelp/Decorative/patterns/User-defined_splits.htm). They serve for ribs across a feather, not for veins along a petal.
- **FL7** [S] Even a smooth direction field, used directly as a phase, gives large unwanted changes of spacing — [Hölder Dither](https://arxiv.org/abs/2611.39169). Rows must be added and dropped, as our fans already do.

### Inferences
- **FL-i1 [M]** Distance between drawn veins on the trial petal: 1.1–1.2 mm at 15–21 mm from the centre of the fan, 1.4–1.85 mm at 24–30 mm, about 2.1 mm at 33–36 mm. At a pitch of 0.25 mm that is every 4th to 8th row. The other note found 0.8 mm at 7 mm from the foot and 1.9–2.0 mm near the rim (NP section 1), which agrees.
- **FL-i2 [M]** A drawn vein wanders from row to row. Bound to one row, the veins of the trial petal broke into 23 pieces of 6.5 mm (median). Traced along their own line they became 17 strokes of 13 mm. Trace them.
- **FL-i3 [?]** A run laid along the rows sinks between them (NP26). Three ways out, none tested on cloth: (a) replace the row beneath, so that the vein is part of the layer, best by making the traced veins rows of the fan with round(d / pitch) − 1 ground rows between two veins at distance d (DZ23); (b) let the vein drift slightly across the rows, which tracing does by itself; (c) a groove: the neighbouring rows stay 0.30 mm from the middle of the vein, which runs out and back in it (NP, rule 11). At a pitch of 0.25 mm (a) and (c) are nearly the same: the vein takes the place of one row.
- **FL-i4 [?]** Path without cuts: out along one vein, back along the next, linked at the foot under the stamens or along the rim. The rim has the colour of the veins, so there the link may show.

### Gaps
No source gives single rows of a fill to another thread as a drawn vein. No source says how veins should merge where they crowd.

---

## 4. Limits of thread, needle, cloth and machine (question 4)

### Takeaway
The trade's spacing counts every second row, in satins and in fills, so our petal fills are about half as dense as intended. Thread makers agree on 40 wt and 60 wt but not on 75 wt. Nobody publishes how much thread per area or how many layers a cloth stands; the usable limits are what others have really sewn.

### Cited Findings

**LM1 — Two ways of counting** [V]. Trade numbers count a forward and a return thread together. *Satin:* Madeira's [density leaflet](https://www.madeirausa.com/_resources/common/userfiles/file/Resources/TH.Reads/Density.pdf) gives both the spacing and the satin stitches per cm; "0.40 mm" is 51 stitches per cm, so the threads lie 0.196 mm apart. *Fill:* Wilcom's help says of its spacing field: "For tatami this is the distance between two forward rows of stitches, for satin, the distance between each forward stitch" ([program split settings](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Decorative/patterns/patterns-9.htm)). Every second tatami row is a return row ([help](https://docs.wilcom.com/embroiderystudio/27/en/OnlineHelp/Digitizing/stitches/stitches-15.htm)). The page on [tatami density](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/stitches/stitches-14.htm) says only "the distance between each row of stitches", which hides this. Campbell measures fills "over three" lines (FP12), and [Wilcom's blog](https://wilcom.com/resources/blog/stitch-spacing-or-density) agrees and names 0.38 mm as usual [S]. Ink/Stitch fills, SM1 and Brother's lines per mm count every row (FP-i1).

**LM2 — Madeira's figures** [V] from the data sheets of [Classic 40](https://www.madeira.com/fileadmin/user_upload/Downloads/Data_Sheets/Data_Sheet_Classic_40__EN.pdf), [Polyneon 40](https://www.madeira.com/fileadmin/user_upload/Downloads/Data_Sheets/Data_Sheet_POLYNEON_40__EN.pdf), [Classic 60](https://www.madeira.com/fileadmin/user_upload/Downloads/Data_Sheets/Data_Sheet_Classic_60__EN.pdf), [Polyneon 60](https://www.madeira.com/fileadmin/user_upload/Downloads/Data_Sheets/Data_Sheet_POLYNEON_60__EN.pdf), [Polyneon 75](https://www.madeira.com/fileadmin/user_upload/Downloads/Data_Sheets/Data_Sheet_POLYNEON_75__EN.pdf), [Frosted Matt 40](https://www.madeira.com/fileadmin/user_upload/Downloads/Data_Sheets/Datenblatt_Frosted_Matt_40__DE_.pdf), [its flyer](https://www.madeira.com/fileadmin/user_upload/Downloads/Flyer/Frosted_Matt_30_40_Flyer_EN_WEB.pdf), [FS 40](https://www.madeira.com/fileadmin/user_upload/Downloads/Data_Sheets/Data_Sheet_FS_No_40__EN.pdf) and the leaflet in LM1. The last two columns are [M].

| Thread | dtex | Needle | Breaks at, stretch | Shrinks (boiling) | Written spacing → pitch | mm/mm² | g/m² |
|---|---|---|---|---|---|---|---|
| Classic 40, viscose | 135 × 2 | 65/9–75/11 | 580 cN, 18 % | 1–2 % | 0.40 → 0.196 | 5.1 | 138 |
| Polyneon 40, polyester | 135 × 2 | 60/8–75/11 | 1200 cN, 25 % | 1 % | 0.40 → 0.196 | 5.1 | 138 |
| Classic 60, viscose | 84 × 2 | 60/8–65/9 | 350 cN, 18 % | 1–2 % | 0.35 → 0.175 | 5.7 | 96 |
| Polyneon 60, polyester | 84 × 2 | 60/8–65/9 | 770 cN, 22 % | 1 % | 0.35 → 0.175 | 5.7 | 96 |
| Polyneon 75, polyester | 55 × 2 | 60/8 | 700 cN, 18 % | 1 % | 0.20 → 0.106 (see LM3) | 9.4 | 103 |
| Frosted Matt 40, matte polyester | 90 × 2 | 60/8–75/11 | 680 cN, 28 % | < 1 % | 0.30–0.40 → 0.15–0.20 | 5.0–6.7 | 90–120 |
| Frosted Matt 30 | 175 × 2 | 70/10–80/12 | – | – | 0.50–0.60 | – | – |
| FS 40, metallic | 220 | 65/9–75/11 | 480 cN, 35 % | – | 0.40 | – | – |
| Classic 30 / Classic 12 | – | 75/11 / 100/16 | – | – | 0.50 → 0.244 / 0.80 → 0.40 | 4.1 / 2.5 | – |

Leaflet, further: about 5 m of upper and 3 m of under thread per 1000 stitches; about a third of the under thread should show on the back.

- **LM3** 75 wt, one maker, three numbers: 0.20 (leaflet) [V], 0.27 ([Madeira UK](https://www.madeira.co.uk/?p=156)) [S], "3.5" = 0.35 ([Madeira USA](https://www.madeirausa.com/polyneoninfo.aspx)) [S]. Scaled from 40 wt by thickness it would be 0.25 [M].
- **LM4** 60 wt: Madeira UK sees "little to no" need to adjust a 40 wt design ([page](https://www.madeira.co.uk/?p=5912)) [S]. Wolf counts on 25–30 % thinner thread, about 25 % more stitches and a 65/9 needle ([Impressions](https://impressionsmagazine.com/?p=16244)) [V].
- **LM5** Other makers [S]: AMANN No. 40 = Tex 27, needle 65–90 ([brochure](https://www.amann.com/fileadmin/user_upload/anwendungen/embroidery/AMANN_Embroidery_Brochure_EN_Web.pdf)); Gunold POLY 40 = dtex 125 × 2, POLY 60 = 78 × 2 ([card](https://issuu.com/ajssalesteam/docs/colour_card_poly)); Gütermann Rayon 40 = 134 × 2, needle 70–90 ([page](https://consumer.guetermann.com/en/products/rayon-40/)); Robison-Anton 120/2, needle 65/9–75/11 ([brochure](https://cdn.shopify.com/s/files/1/0489/5686/6711/files/AE-RA-Embroidery-Brochure.pdf)); Fujix King Star (Japan) 120/2 = No. 40, 75/2 = No. 60 ([list](https://fjx.co.jp/business/pdf/list-new_2603.pdf)); a Chinese 120D/2 = Tex 27, stretch 14–26 %, needle 75/11 (from a search answer that cites several pages of mh-chine.com); Aurifil cotton 80 wt, needle 70/10 or 80/12, no spacing ([FAQ](https://www.aurifil.com/aurifil-thread-faq)); Gunold Cotty 12 written spacing 0.8–1 mm, no stitch under 1.5–2 mm ([review](https://forum.embroideres.com/articles.html/articles/thick-12-cotton-threads-r123)).
- **LM6** [V] "40wt thread should rarely have a density higher than 0.40 mm" ([Campbell](https://impressionsmagazine.com/?p=169753)). This is the written number, that is 0.20 mm pitch.
- **LM7** Covered width of a 40 wt thread: 0.33 mm in SM1, "because a stitch spreads under tension" [V]; 0.40 mm in SM2 [V, quoted in SM1]; 4 threads fill 1.0 mm, so 0.25 mm, in a density-checking patent ([US 6,732,008](https://patents.google.com/patent/US6732008B2/en)) [V].
- **LM8** [V] The same patent counts per 0.25 mm cell +1 for every thread and +2 for every needle point. A design is acceptable if under 10 % of its area scores above 5; 6 and more is high.
- **LM9** [S] mySewnet's checker: up to 10 needle points per mm² light, up to 17 dense, up to 25 very dense. Only extensive areas above that may break thread and needles; single spots rarely need a change — [Density Advisor](https://softwarehelp.mysewnet.com/MSM/100/StitchEditor/Topics/Density_Advisor.htm).
- **LM10** [V] Breaks come from clusters of points, for example many tiny stitches within 2 mm, rather than from layers. Warping comes from "excessive density packed into a single angle". One satin over a full fill is rarely a problem — [Campbell](https://impressionsmagazine.com/?p=169753).
- **LM11** [V] Worst case for the cloth: a **barbed** 0.5 mm needle in 0.2 mm polyester cloth. 50 holes per cm² left 78 % (weft) and 32 % (warp) of the strength — [Textiles 6/131](https://www.mdpi.com/2673-7248/6/4/131). An embroidery needle has no barbs; no such test was found for one.
- **LM12** [V] Conductive thread on 0.7 mm denim, 400 stitches per minute, 4 mm stitches: best at 4 lines per mm (0.25 mm). Above that the needle holes hurt the contact patches of conductive cloth, and the stiffer of the two threads broke more often — [Sensors 24/6961](https://www.mdpi.com/1424-8220/24/21/6961). A second group kept to one layer because further layers raise the risk of "needle-induced damage to previously embroidered yarns" — [Sensors 25/6097](https://www.mdpi.com/1424-8220/25/19/6097).
- **LM13** Speed: Coats runs rayon at about 600 stitches per minute at most, trilobal polyester above 800 ([page](https://coats.com/en/?p=13298)) [S]. Dense photo designs 600–800 ([blog](https://embroideryhoopstore.com/blogs/articles/from-dog-photo-to-wow-that-looks-real-palette-11-photo-stitch-1-baby-lock-altair-settings-that-actually-stitch-clean)) [S].
- **LM14** [V] Wilcom's automatic satin spacing adds 0.03 mm for thick thread (about 30) and takes off 0.03 (about 80) or 0.06 (about 100) — [Satin auto spacing](https://docs.wilcom.com/embroiderystudio/26/en/OnlineHelp/Digitizing/stitches/Satin_auto-spacing.htm).
- **LM15** Stiffness: density raises it most ([Dutta & Chatterjee](https://fashionandtextiles.springeropen.com/articles/10.1186/s40691-020-00225-6)) [S]. On one knit embroidery cut air permeability from 569 to 188 mm/s but hardly changed the drape (50.9 → 49.9 %) — [Textiles 4/13](https://www.mdpi.com/2673-7248/4/2/13) [V].
- **LM16** [S] Coats lists trilobal polyester and viscose together as high-lustre threads, without gloss values ([page](https://coats.com/en/?p=13298)).

### Inferences

**LM-i1 [M] How much thread different build-ups lay** (40 wt; cover = covered width 0.33 mm ÷ pitch, summed over layers):

| Build-up | mm/mm² | Cover | g/m² on top | Standing |
|---|---|---|---|---|
| our fills now, one row per 0.40 mm | 2.5 | 0.8 | 68 | cloth shows (with underlay: LM-i7) |
| Ink/Stitch default, SM1 ground, pitch 0.25 | 4.0 | 1.3 | 108 | sewn |
| normal trade fill, written 0.40 | 5.1 | 1.7 | 138 | makers' advice |
| SM1 ground + overlay, d = 0.5 / 1 | 5.5 / 7.0 | 1.8 / 2.3 | 149 / 190 | sewn, patterns of 50–145 mm |
| Deer's blend SH9, written 0.35 + 0.45 → 2.0 | 10 → 6.7 | 3.4 → 2.2 | 274 → 181 | taught; heavy at its dense end |
| two full trade fills | 10 | 3.3 | 270 | "bulletproof" (FP11) |
| foam cover, written 0.16 | 12.5 | 4.1 | 340 | columns ≤ 7 mm only |
| Wilcom raised satin, written 0.30, 3–4 layers | 20–27 | 6.6–8.8 | 540–720 | columns ≤ 7 mm only |

The under thread adds roughly 3/5 of these lengths.

- **LM-i2 [M]** Cross-check of LM1 with stitch counts. One embroiderer's working values for fills, 110 / 130 / 160 stitches per cm² for promotional, standard and premium work (HE13) [S], mean rows 0.23–0.26 / 0.19–0.22 / 0.16–0.18 mm apart with stitches of 3.5–4 mm. The 1,000–1,500 per square inch of the older note [S] mean 0.11–0.18 mm. Neither fits 0.40 mm. The DZ note measured it in 513 public files with fills: rows from commercial programs lie 0.20–0.21 mm apart, and 0.40 mm occurs only in files of hobby generators.
- **LM-i3 [M]** Bare cloth on the trial petal for a covered width of 0.25 / 0.33 / 0.40 mm: at a pitch of 0.40 mm 31 / 14 / 4 %, at 0.25 mm 3 / 0.2 / 0 %. With 0.33 mm, a pitch of 0.30 leaves 1 % and 0.35 leaves 6 %. The harm depends on the cloth: the mean colour shifts by 7, 22 and 36 ΔE on ivory at 0.30, 0.35 and 0.40 mm, by 1, 3 and 6 on black. Cloth or underlay in the petal's own colour hides the gaps. Measure the real width: sew patches at 0.20–0.40 mm, dark on white, and scan them.
- **LM-i4 [M]** Needle points in the fan of the trial petal, 3.5 mm stitches: pitch 0.25 gives 2.2 per mm² on average, at most 6 in any mm². That is far below LM9.
- **LM-i5 [M]** A 65/9 needle suits both 40 and 60 wt. So veins in 60 wt on a 40 wt ground are possible without changing needles. By thickness 60 wt covers about 0.26 mm, close to the drawn 0.2–0.3 mm. Prefer polyester: 60 wt viscose breaks at 350 cN.
- **LM-i6 [M]** Red petals of the camellia (48 cm²): one row per 0.40 mm takes 14 m of thread and 3,900 stitches; proposal A 23 m and 6,600; proposal B 29 m and 8,300. At 700 stitches per minute 6, 9 and 12 minutes, plus thread changes and cuts.

**LM-i7 [M] What our own files carry.** Newest file of each picture on 28 December, only closed windows of 3 × 3 mm, underlay included. Distance = from a thread to the next parallel one of the same colour block. Bare = cloth left open inside the closed area, all threads of the file drawn 0.33 mm wide (0.40 mm in brackets).

| File, block | Distance: median (10–90 % of the length) | mm/mm²: median (10–90 % of the area) | Bare |
|---|---|---|---|
| Camellia, red petals (46 cm²) | 0.34 mm (0.19–0.44) | 3.4 (2.8–4.3) | 13 % (6 %) |
| Camellia, pink petals (12 cm²) | 0.29 mm (0.14–0.42) | 3.7 (3.1–5.0) | 12 % (5 %) |
| Camellia, leaves, mostly satin (35 cm²) | 0.18 mm (0.13–0.36) | 7.4 (3.2–9.3) | 5 % (2 %) |
| Peony, its three largest blocks (150 cm²) | 0.38–0.39 mm | 3.0–3.1 (2.7–3.9) | 8–13 % (2–4 %) |
| Koi and crane, largest block, mostly satin (35, 47 cm²) | 0.18 mm | 7.1, 7.3 (3.0–8.9) | not measured |

HE section 7 measured whole designs with another method: our four pictures 5.3–6.0 mm/mm², 24 public designs 5.0 / 6.5 / 8.8 (10 / 50 / 90 %), converted from its "thread depth". It calls our files normal, on the light side. Both are true: the mean hides dense satins beside open petals.

### Gaps
- No threshold in mm/mm², points or layers for stiffness, puckering or thread breaks. No shrinkage figure for layered fills.
- No gloss values for viscose, trilobal polyester, silk or matte embroidery thread, along or across. No spacing for silk machine thread.
- No Korean maker with technical data. No measured width of a sewn 40 or 60 wt thread.

---

## 5. Relief (question 5)

### Takeaway
Measured heights are few. A second crossed fill layer adds about 0.4 mm, three plies in a small dot reach 0.4 mm, foam gives 1.5–3 mm.

### Cited Findings
- **RE1** [V] Sensor pads on a ZSK machine: 1.974 mm total thickness with one fill layer, 2.367 mm with two crossed layers. The second layer adds 0.39 mm [M]. Spacing not given — [Biosensors 13/728](https://www.mdpi.com/2079-6374/13/7/728).
- **RE2** [V] Three knits grew from 0.86, 0.94 and 0.88 mm to 2.42, 2.69 and 3.31 mm, interlining included; density not given — [Sensors 21/4789](https://www.mdpi.com/1424-8220/21/14/4789). A thick knit became **thinner**, 1.71 → 1.35 mm — [Textiles 4/13](https://www.mdpi.com/2673-7248/4/2/13).
- **RE3** [V] Braille by embroidery: at least 0.4 mm with three plies, a star-shaped base, a cover and an interlaced cover — [CA2817025](https://patents.google.com/patent/CA2817025A1/en). Standard machines allow about 1 mm of height; up to 30 sheets of rice paper give just under 1 mm — [EP0823502B1](https://patents.google.com/patent/EP0823502B1/de).
- **RE4** [V] Wilcom raised satin: written spacing 0.30 mm, 3 or 4 layers, columns up to 7 mm, no underlay; no height given — [raised satin](https://docs.wilcom.com/embroiderystudio/27/en/OnlineHelp/Digitizing/stitches/stitches-12.htm).
- **RE5** Foam: written spacing 0.16 mm (0.36 is too open), columns up to 7 mm, a tack-down run of 4 mm, no underlay — [Hatch](https://hatchembroidery.com/resources/blog/how-to-digitize-for-3d-puffy-foam-machine-embroidery) [V]. Foam 1.5–3 mm thick — [guide](https://www.embpunch.com/blog/step-by-step-guide-to-3D-puff-digitizing) [S]. Narrowest column 3 mm — [Wilcom](https://wilcom.com/resources/blog/qa-from-3d-puff-embroidery-webinar) [S].

### Inferences
- **RE-i1 [M]** One flat 40 wt thread is about 0.1 mm high (27 tex, 0.33 mm wide). 0.39 mm for a layer therefore holds a lot of air and stands on the crossing below. Expect less from open padding.
- **RE-i2 [?]** Light and shadow from direction (LT notes) will show more on a petal than 0.2–0.4 mm of height. Pad only the outer third (NP30), small round parts and the front petals.

### Gaps
No height for edge, zigzag or crossed underlay, nor for padding in 40 wt. A thickness formula for Chinese crêpe embroidery (Journal of Silk 2024, 61(7)) exists but its numbers were not reachable.

---

## 6. Patents (question 6)

First overview, not legal advice. Status as shown by Google Patents, which calls it an assumption. All [V], but for numbers marked ° only the abstract or summary was visible, not the claims. US 7,996,103 (to 2030-03-27) and US 8,200,357 (to 2031-04-13) were known.

### Takeaway
The basic method (short segments along the picture's direction, colour corrected against the neighbours) has been free since 2021. Brother protects many refinements in the USA until 2028–2040. For Europe only two Swedish patents on dyeing one thread were found, status not shown; for Korea nothing relevant.

### Cited Findings

**In force and near to our plans**

| No. | Owner | Until | What is claimed |
|---|---|---|---|
| [US 8,867,795](https://patents.google.com/patent/US8867795B2/en) | Brother | 2033-06-07 | weak pixels get a direction from their neighbours **combined with a preset direction**; one line segment per pixel |
| [US 9,080,268](https://patents.google.com/patent/US9080268B2/en) | Brother | 2034-10-15 | segments at high-contrast pixels first and **sewn first**; the others placed without overlapping them |
| [US 8,897,909](https://patents.google.com/patent/US8897909B2/en) | Brother | 2033-07-03 | chooses the threads by counting how often single threads **and mixes of two** occur in the reduced picture |
| [US 8,903,536](https://patents.google.com/patent/US8903536B2/en) | Brother | 2034-04-03 | joins segments by a priority table of distance, angle difference and connecting angle |
| [US 8,065,030](https://patents.google.com/patent/US8065030B2/en) | Brother | 2030-06-15 | the end at which the next segment joins is decided by the distance between the ends **and the angle between the two segments**; claim 1 gives no numbers |
| [US 8,271,123](https://patents.google.com/patent/US8271123B2/en) | Brother | 2031-04-22 | first segments hand their angle on to the pixels they cross; further segments run through pixels of similar angle; those of one colour are joined |
| [JP 4915434](https://patents.google.com/patent/JP4915434B2/ja) | Brother | 2029-05-28 | each region gets candidate threads, each line segment one of them by its pixel; connecting stitches; sewing order |
| [US 10,132,018](https://patents.google.com/patent/US10132018B2/en) | DRAWstitch | 2037-06-03 | photo → 0.6 mm pixels → polylines along the Sobel angle |
| [CN108193401B](https://patents.google.com/patent/CN108193401B/zh) | individuals | 2038-03-14 | two-sided machine embroidery in layers, turned 2–10° against each other |

**In force, further away**

| No. | Owner | Until | What is claimed |
|---|---|---|---|
| [US 9,003,985](https://patents.google.com/patent/US9003985B2/en)° | Brother | 2033-10-11 | thread choice by groups and frequency |
| [US 9,043,009](https://patents.google.com/patent/US9043009B2/en) | Brother | 2034-04-24 | number of skin threads from the face area |
| [US 10,731,280](https://patents.google.com/patent/US10731280B2/en)°, [US 11,851,793](https://patents.google.com/patent/US11851793B2/en) | Brother | 2039-02-16, 2040-12-15 | thread sets by colour mode; harmonising candidates |
| [US 8,090,466](https://patents.google.com/patent/US8090466B2/en)° | Brother | 2030-11-02 | user picks a thread for a region, pixels are shifted towards it |
| [US 7,946,235](https://patents.google.com/patent/US7946235B2/en)°, [US 7,693,598](https://patents.google.com/patent/US7693598B2/en)° | Brother | 2030-03-23, 2028-10-13 | angle strength for blurred photos; angles taken from a separate copy |
| [US 8,335,583](https://patents.google.com/patent/US8335583B2/en)° | Brother | 2031-05-21 | cross-stitch cells |
| [US 8,798,781](https://patents.google.com/patent/US8798781B2/en) | Vistaprint / Cimpress | 2031-11-11 | every pixel takes the nearest colour of a reduced set, then pairs of colours are merged by likeness and edges down to a maximum number |
| [US 12,091,797](https://patents.google.com/patent/US12091797B2/en)° | Tajima Software | 2043-01-28 | colour transition with a thread printer |
| [CN107012601B](https://patents.google.com/patent/CN107012601B/zh) | Soochow Univ. | 2037-03-15 | thread dyed while sewing |
| [JP 7088692](https://patents.google.com/patent/JP7088692B2/ja), [JP 6980427](https://patents.google.com/patent/JP6980427B2/ja) | Janome | 2038-03-01, 2037-06-26 | grouping equal threads; border length |
| [SE 545806](https://patents.google.com/patent/SE545806C2/en), [SE 546813](https://patents.google.com/patent/SE546813C2/en) | Coloreel | not shown (filed 2022, 2023) | dyeing one thread from picture data |

**Free** (expired or lapsed): US 6,629,015 (SM9); US 6,370,442 / EP1102881 (SM8); CN1044504A (feathered edge); US 6,732,008 (LM8); EP0823502B1; the Nanjing patents (SM3–SM5); CN101333740B. Shown as expired for unpaid fees, possibly revivable: US 8,473,090° (SM10), [US 8,655,474](https://patents.google.com/patent/US8655474B2/en)° (see-through layers), [US 10,113,256](https://patents.google.com/patent/US10113256B2/en) (Janome, shades of one colour).

### Inferences
- **PT-i1 [?]** Keep away from the claims: choose threads by percentiles on the colour axis (SM1), not by counting mixes; sew veins **last**; work with continuous rows, not one segment per pixel. Connect the pieces in the order in which the fan was built. A search for the next piece by distance and angle, such as SM1's hop rule, comes near US 8,065,030.
- **PT-i2 [?]** Our direction field pulls weak places towards a default ray direction. US 8,867,795 claims neighbour direction and preset direction **combined**; each of the two alone already stands in US 6,629,015, which is expired. Ask a patent attorney before selling in the USA. For Japan ask about JP 4915434, because giving each stretch of a region one of two threads comes close to it.

### Gaps
US counterparts of JP 4915434 not checked. Claims behind ° not read. Two searches for Korea and one for Europe do not prove absence. No patent found claims a second thread with graded row spacing over a closed ground.

---

## 7. Corrections and contradictions

1. **Spacing convention.** FP-i1 suspected that 0.40 mm counts pairs. Madeira's leaflet proves it for satin, Wilcom's help for tatami (LM1), and the DZ note finds it in commercial files. `tools/rules.json` gives `fill_row_spacing_mm` the same 0.40 mm as the satins, but that value counts every row. Our satins are right; our fills and fans have about half the intended density (measured: LM-i7). The other notes of this folder also reckon with rows 0.40 mm apart. Their geometry holds, their rows should be closer: the overlapping stitch 散套 of the silk note (1.25 layers) then carries 5.0 instead of 3.1 mm/mm², still within a normal trade fill.
2. **No conflict between SM1 and Campbell.** SM1's 0.25 mm pitch is 0.50 mm written, lighter than Campbell's 0.40.
3. **Eye resolution.** LT-i7 uses 1 arc minute per row and lets 0.40 mm rows vanish at 1.38 m. Measured resolution is finer (OM6): alternating rows at full contrast vanish at 2.15 m. Plain rows of one thread have far less contrast and vanish earlier.
4. **Random-needle papers.** `papers_computational_embroidery.md` says nothing there addresses machines. The papers do not, the patents of the same university do.
5. **75 wt.** 0.20 mm (`fabric_product_and_size.md`) is Madeira's leaflet; the same maker also prints 0.27 and 0.35 (LM3). Start at 0.25.
6. **dtex of 40 wt.** "135 × 2" was unconfirmed in `stitch_parameters_and_physics.md`; the data sheets confirm it.
7. **Air permeability.** `papers_textile_science.md` says penetrations raise it; LM15 measured a drop to a third. Thread cover probably outweighs the holes [?].
8. **Thickness.** Embroidery thickened three knits and thinned one (RE2).
9. **Dark or light first.** Most say dark first (SH17), Ink/Stitch says light first. SM1 sews the thread that covers more first. With one layer it does not matter.
10. **Speed.** Coats keeps rayon to about 600; SM1's time model uses 800 for polyester.
11. **Veins on top or in a groove.** FL1 sews them on top. NP26 expects a run along the rows to sink and proposes a groove. With rows 0.25 mm apart both come to the same: the vein takes the place of one row (FL-i3). Only a sew-out decides.
12. **"Not tighter rows".** HE says that premium work means more parts, tones and directions, not tighter rows. That holds for work that starts at the trade's density. Ours does not yet (LM-i7).

---

## 8. Trial on one petal [M]

Simulation only: flat threads 0.33 mm wide, no shine, no pull, ivory cloth. Petal: upper left red petal of the camellia, 9.7 cm². Rows from our own fan generator with the veins as direction marks. Thread colours free, not snapped to spools. "Match" = correlation of lightness with the picture, 2 mm inside the edge: shading blurred at 1.5 mm, veins between 0.2 and 1.2 mm.

| Variant | mm/mm² | Pieces (dark / light / vein) | Match of shading | Match of veins |
|---|---|---|---|---|
| one thread, pitch 0.40 (the value set today) | 2.8, 14 % bare | 154 | none | none |
| one thread, pitch 0.25 | 4.6 | 246 | 0.1 | 0 |
| the same + traced veins on top | 4.8 | 246 / – / 17 | 0.16 | 0.76 |
| A without veins, pieces ≥ 5 mm | 4.6 | 250 / 227 / – | 0.86 | 0.56 |
| A, veins as rows of the layer | 4.6 | 260 / 218 / 23 | 0.96 | 0.71 |
| **A, veins traced, on top** | **4.8** | 257 / 234 / 17 | 0.93 | 0.74 |
| B without veins | 5.9 | 246 / 154 / – | 0.60 | 0.32 |
| **B, ground + light rows + veins** | **6.1** | 246 / 163 / 17 | 0.84 | 0.75 |
| B on a ground of pitch 0.40 | 4.4, cloth shows | 154 / 129 / 17 | none | none |

- Pieces of at least 5 mm look as good as 2 mm (shading 0.86 both) with a quarter fewer pieces. 10 mm loses the fine streaks (0.34 against 0.56).
- The mean colour error (ΔE*ab, blur 0.5 mm) is 35 for the open rows, 4.4 for one closed thread and 3.9 to 4.9 for every other closed variant. The second thread hardly lowers it, because the two shades are only 8.6 ΔE apart. Its gain is in the pattern.
- Ragged ends come by themselves from the error diffusion. No extra pattern was needed.
- Cuts: the 234 light pieces of A need about 41 cuts if the thread only moves forward by SM1's hop rule, and none if it may run back over its own rows. The 17 veins form 5 groups, one group with 3 mm hops at the foot.
- The ground must be closed by itself. Light rows do not hide the gaps of a 0.40 mm ground.

---

## 9. Methods a program can use

### Steps common to all

| Step | What to do | Source |
|---|---|---|
| P1 rows | pitch 0.25 mm between neighbouring rows (0.20 for strong contrast to the cloth); underlay in the thread of the ground; under thread in its colour below dark petals. With rows 0.25 mm apart `fill_min_stitch_mm` 0.3 would delete the turning stitches (DZ, section 10), so change both | SM1, LM1, LM-i3 |
| P2 sample | every 0.5 mm along each row, picture in linear light | [M] |
| P3 threads | main colour axis of the petal, without the outline; dark = mean of the pixels at 5–15 %, light = at 85–95 %; one thread if ≤ 8 ΔE; nearest spool by CIEDE2000; if both hit one spool, the end that loses less takes its second-nearest | SM1; means instead of points because points can fall outside real colours [M] |
| P4 level | position v on the axis: 0 = dark thread, 1 = light thread. Where the drawing is flat but shade is wanted, build v from the distance to rim and foot instead; which end is light: tables C1–C5 of the silk note. Such shade is an addition to the picture, so ask the client | SM1; [?] |
| P5 vein map | v minus its median in a 4 mm window. Seeds from the strongest place down. Trace along the row direction in 0.5 mm steps, re-centre by up to 0.15 mm per step, bridge gaps up to 3 mm, keep lines ≥ 5 mm with a mean ≥ 0.8. Close 0.8 mm on both sides to other veins (1.2 mm to be safe, FL5) | idea FL1; distance FL5; numbers [M] |
| P6 vein thread | mean colour of the vein pixels, toned down by OM-i3 if drawn thinner than a thread, or 60 wt in the full drawn colour (LM-i5); at least 10 L* above the ground | OM-i1, OM-i3 [M] |
| P7 connect | next row in the order in which the fan was built; small gaps by SM1's hop rule (for the USA see PT-i1); otherwise back over sewn rows of the same thread; otherwise cut | SM1, [?] |
| P8 check | simulate at 0.33 mm width: bare cloth ≤ 1 %; ≤ 7 mm/mm²; ≤ 10 needle points in any mm² | SM1, LM9, [?] |

### A. One layer, rows share two threads (simplest, lightest)
1. Take the rows side by side, from one flank to the other.
2. For each row the wanted level is v + 0.6 × error of the last row + 0.4 × error of the row before, at the same distance from the foot. Add a random ±0.15 against patterns. [idea SM9, SM14; weights M]
3. Choose dark or light along the row by dynamic programming: least squared deviation, price 1 per change of thread, shortest piece 5 mm (2 mm is SM1's floor). [M]
4. Pass the error on, limited to ±1.5. Rows that begin or end keep the error of the nearest row at that distance. This also staggers the ends where the tone changes along the grain, the only way to shade in that direction (NP36). [M]
5. Where the thread changes within a row, let the two pieces pass each other by 0.5–1 mm (NP3). Do not use the same hole [?].
6. Veins: single strokes on top (FL1), or make them rows of the fan before step 2 (FL-i3).
7. Order: dark, light, veins, rim. Usual open underlay across, rows 3–4 mm apart.
8. **Thread: 4.6–4.8 mm/mm² in one layer.** Weak point: some 500 thread ends inside a petal, each a possible gap when the cloth pulls [?].

### B. Closed ground, open light rows on top (proven by others on cloth)
1. Ground: the thread that covers more, pitch 0.25 mm, unbroken rows. [SM1]
2. Overlay places: the lines half-way between ground rows, so that no moiré can arise [?].
3. Wanted share d = level blurred at 0.2 mm, without veins. One overlay row in every place counts 0.33 / 0.25 = 1.32. Choose places and stretches as in A, steps 2–4, pieces ≥ 5 mm. This gives the spacing 0.33 mm / d of SM1.
4. Where d stays above 0.5 over a large zone, swap the threads there. [SM1 decides per region]
5. Nothing between the layers, no second underlay. [SH15]
6. Order: ground, light rows, veins, rim.
7. **Thread: 4.0 + 3.0 × d; 6.1 mm/mm² on the trial petal, about 7 at most (7.2 with veins).** Same-direction rows sink into the ground, so the real share may be smaller than d. Correct it with the strip (OM-i5). All this thread runs one way, and Campbell names density packed into a single angle as a cause of warping (LM10). So put an open underlay across the grain beneath the ground.

### C. Three threads and relief (elaborate; not simulated)
1. Threads: dark, middle, light, neighbours 8–15 L* apart, all real spools (SH6, SH7); a fourth for the veins. Choose dark and light slightly beyond the extremes of the petal, so that their share stays at 0.6 or less. [?]
2. Ground in the middle thread, pitch 0.25 mm. Below the middle level only dark rows are laid on it, above it only light rows. No place carries both, so there are never more than two layers plus a vein. [?]
3. Shares by linear light between neighbouring threads; rows chosen as in B. [?]
4. Relief: under the outer third of front petals open rows about 2 mm apart across the grain, 1 mm inside the rim (NP30). Small round parts: 3–4 satin layers (RE4).
5. Accents: a few light rows turned 5–15° stand on top instead of sinking (Caroselli-Barnes in the older notes; 2–10° in CN108193401B). Few, because crossing rows cut the grain. [?]
6. Order: padding, ground, dark, light, veins, rim, next petal.
7. Then simulate the picture (blur 0.5 mm). Take away pieces under 5 mm whose loss changes the tone by at most 0.02 [SM1]. Add pieces where the tone is further off than that [?].
8. **Thread: 4.0 + up to 1.8 + up to 0.5 for veins + 0.5 padding = at most 6.8 mm/mm².** [M]

### Which first
Sew one petal four times on the client's cloth: as now, one thread at 0.25 mm with traced veins, A, B. Judge at 0.5, 1 and 2 m and scan it. In the simulation the closed ground brought most, then the veins, then the second shade. A matches the shading better than B (0.93 against 0.84) with a fifth less thread. B keeps its ground whole, and others have sewn it. I would start with **B for petals over about 20 mm** and **A for small parts and thin cloth**, where the lighter layer counts more [?]. For the flat koi, crane and peony one thread at 0.25 mm with traced lines is enough.

---

## 10. Hard limits

| Quantity | Value | Material, context | Source | How sure |
|---|---|---|---|---|
| Pitch for full cover, 40 wt | 0.196 mm (written 0.40) | Madeira viscose and polyester, satin | LM1 | high |
| Pitch, 60 wt | 0.175 mm (written 0.35) | Madeira | LM1 | high |
| Pitch, 75 wt | 0.10–0.175 mm, start at 0.125 | Madeira, three figures | LM3 | low |
| Written spacing, matte 40 / matte 30 / 30 wt / 12 wt | 0.30–0.40 / 0.50–0.60 / 0.50 / 0.80 mm | Madeira | LM2 | high |
| Densest single layer, 40 wt | written 0.40 = pitch 0.20 | garments | LM6 | medium |
| Widest pitch that still closes | 0.25 mm (0.2 % bare); 0.30 mm (1 %); at 0.40 mm 14 % is bare | 40 wt, width 0.33 mm | LM-i3 | medium; measure |
| Stitches per cm² of fill | 110 / 130 / 160 (promotional / standard / premium) | US trade, 1990 | HE13 | low, excerpt |
| Covered width, 40 wt | 0.25–0.40 mm, working value 0.33 | three sources | LM7 | low; measure |
| Layered thread that was sewn | 4–7 mm/mm² | patterns of 50–145 mm, home machine | SM1 | high for that case |
| Thread over the covered cloth of whole designs | 5.0 / 6.5 / 8.8 mm/mm² (10 / 50 / 90 %) | 24 public files; ours 5.3–6.0 | LM-i7 | medium |
| Thread at one place (1.5 mm squares, underlay included) | middle 6.0, 95 % below 12 mm/mm² | 220 commercial files | DZ, section 0 | medium |
| Where it gets heavy | about 10 mm/mm² (two full fills) | garments | FP11, LM-i1 | medium |
| Heaviest advised | 12.5 (foam), 20–27 mm/mm² (raised satin) | columns ≤ 7 mm | RE4, RE5 | medium |
| Layers | 2–3; reduce every layer above the first | any | SH16, FP11 | medium |
| Needle points | ≤ 10 per mm² light, ≤ 25 upper end for extensive areas | mySewnet | LM9 | low, excerpt |
| Clusters | avoid many tiny stitches within 2 mm | any | LM10 | medium |
| Lines per mm with the best result | 4 (pitch 0.25); more breaks and needle damage above | conductive thread, 0.7 mm denim | LM12 | medium, other thread |
| Needle | 65/9 for 40 and 60 wt; 60/8 for 75 wt | Madeira | LM2 | high |
| Breaking force | 40 wt 580 (viscose), 1200 cN (polyester); 60 wt 350, 770 cN | Madeira | LM2 | high |
| Shrinkage of thread | 1–2 % viscose, 1 % polyester | boiling water | LM2 | high; cloth pull is larger |
| Shortest stitch | 0.7 mm; 1.5–2 mm for 12 wt | SM1; Gunold | SM1, LM5 | medium |
| Shortest piece of a thread within a row | 2 mm; 5 mm advised | 40 wt | FL2; trial | medium |
| Shortest separate line on top | 1.5 mm | 40 wt | FL1 | medium |
| Distance of fine lines | ≥ 0.80 mm, or 1.2 mm from middle to middle if he means free room; < 0.50 mm looks filled | 40 wt | FL5 | medium |
| Hop without a cut | ≤ 1.5 mm, or ≤ 4 mm within 10° and ≤ 0.4 mm aside | same thread on its own area | SM1 | medium |
| Time per cut | 12 s | BERNINA B 770 | SM1 | high for it |
| Speed | rayon ≤ 600, polyester 800; dense work 600–800 per minute | – | LM13 | low, excerpts |
| Two threads melt | ≤ 8–10 L* apart, pitch 0.25: one by one from a little over 1 m, 1 among 2–3 from 1.5–2 m | rows side by side | OM-i1 | medium, calculated |
| Vein visible to 3 m | ≥ 10 L* above the ground | one row every 2 mm | OM-i1 | medium, calculated |
| Colour error of share models | 12–27 ΔE_CMC | woven, 0.175 mm yarn | OM2 | high for woven |
| Hue difference that blends | < 30° | tufted carpet | OM5 | low for embroidery |
| Height of a second crossed layer | + 0.39 mm | HC 40 conductive thread, ZSK | RE1 | medium, one test |
| Height of three plies / foam | ≥ 0.4 mm / 1.5–3 mm | Braille dot / foam | RE3, RE5 | medium / low |

---

## 11. Hosts that would have been useful

Not reachable from this session: link.springer.com, pmc.ncbi.nlm.nih.gov, www.nature.com, jstage.jst.go.jp, theses.lib.polyu.edu.hk, escholarship.org, diglib.eg.org, infoscience.epfl.ch, visualcomputing.ist.ac.at, misop.github.io, epubl.ktu.edu, fashionandtextiles.springeropen.com, opaj.napstic.cn, bunka.repo.nii.ac.jp, www.amann.com, cdn.coats.com, industry.guetermann.com, www.madeira.co.uk, www.tajima.com, www.melco-service.com, wilcom.com, softwarehelp.mysewnet.com, forum.embroideres.com, oesd.com, image-ppubs.uspto.gov. edutechwiki.unige.ch answered "503" every time.

Most useful to open first: link.springer.com (random-needle papers, woven colour models), www.amann.com and www.madeira.co.uk (thread data), wilcom.com (usual spacings of tatami).

Trial code and pictures were scratch files and are not in the repository.
