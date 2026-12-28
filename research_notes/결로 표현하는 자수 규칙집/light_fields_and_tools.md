# Light on the thread, grain from a picture, and the tools that sew it

Research note, 2026-12-28. Three questions stand behind it: from which difference in direction are two neighbouring areas of the same thread seen as two; how is a direction found for every piece; how can it be sewn, by the big programs and by Ink/Stitch.

It builds on, and does not repeat, `자수 펀칭 판단 규칙집/` (`papers_computational_embroidery.md`, `papers_textile_science.md`, `patents_and_papers.md`, `special_techniques_and_styles.md`, `shading_photo_and_colour.md`, `fill_joins_borders_and_why.md`) and `자수 펀칭 자동화 프로그램 설계/vector_to_stitch_algorithms.md`. These are called "our notes". When experts use grain at all, and for which things, is in the other notes of this folder.

**Marks**
- **[V]** = page, paper or file read by me. **[V, plot]** = numbers read off a printed curve (about ±0.2 of the scale). **[V, code]** = Ink/Stitch source in `/home/user/inkstitch` read (GPL-3.0 or later: described here, never to be copied).
- **[V, photo]** = my own measurement on a published photo of sewn embroidery. Lamp and camera are unknown, the picture is a compressed web photo. Order of magnitude only.
- **[S]** = only the search engine's excerpt was seen. **[our notes]** = already recorded there. **[?]** = my own inference or calculation.
- "Grain" = the run of the threads (결). "Step" = difference in lightness L* (0 black, 100 white) between two touching areas of one thread. "Tilt of the lamp" = angle between the light and the upright on the cloth: 0° straight from above, 80° raking.

**Short answer**
1. Nobody has published lightness against stitch angle for embroidery. But silk satin in a glossmeter, polyester yarn under a camera and photos of sewn samples agree on the size: about 2–6 L* in soft light and 8–28 L* in directed light for threads 60–90° apart.
2. Most of the effect is reached at 45–60°. 90° is best, 30° is a gamble, 15° reads as one flowing surface except in hard light. This holds for flat areas. A narrow, arched satin column shows roughly half of the step (calculated).
3. For every pair of directions there is a lamp position at which the step vanishes. Direction alone is never a safe edge. It needs a second means (overlap with an edge, gap, other stitch type, V-shaped or curved grain).
4. A drawn line between two areas weakens the step the eye sees. This is measured on print, and it is a real argument for leaving the line out.
5. The best source of direction in an illustration is not the picture's shading but its own lines and shapes: inner lines with the same colour on both sides are the grain, the two sides of a piece are the rails.
6. Ink/Stitch sews a turning grain today with satin, S-stitch and ripple between two rails, and one gentle curve with guided fill. It has no fill with several angles, no two-guide fill, no ray fill, no rough fill edge and no fill underlay that follows the grain.
7. Two Brother patents on direction per pixel of a photo are listed as active until 2030 and 2031. One direction per piece from shapes and guide lines is a different thing [?].

## Key Question 1. Light: how much does the direction of the thread change how bright an area looks?

### Takeaway
The gap in our notes can be narrowed: the step is about 2–6 L* in soft light and 8–28 L* (extremes 4 and 42) in directed light between threads 60–90° apart, and seen straight on the threads lying across the light are the bright ones. No source gives a full curve of lightness against angle for embroidery itself, so the angle limits below are calculated from cloth, yarn and photos.

### Cited Findings

**Measured on cloth and yarn**

- **LT1** [V, plot] Silk in satin weave (beige, L* 79.4), lamp tilted 30°, sample turned in a glossmeter, field 4.5 × 4.5 cm. "Thread" is the warp, which I take to be the floating thread [?]. On the same scale white plain cotton (L* 94.2) reads 7.2–7.6 from above — [Shin & Kim 2002, fig. 6](https://koreascience.kr/article/JAKO200211921171356.page):

  | Seen from | thread along the light | at 45° | across the light |
  |---|---|---|---|
  | straight above | 4.9 | 8.5 | 8.0 |
  | 30° on the far side (mirror) | 11.1 | 8.5 | 7.2 |
  | 45° | 8.8 | 8.6 | 5.3 |
  | 60° | 5.3 | 8.6 | 4.0 |
  | 80° | 1.9 | 4.0 | 1.0 |

  My conversion with the white cotton as reference [?]: from above L* 80 / 100 / 97, so 17–19 L* between threads along the light and the other two. On the mirror side 112 / 101 / 94 (brighter than white): the order is reversed, the step is as large.
  A cloth of cotton and rayon with surface fibres goes further in the same test: from above 0.8 / 6.2 / 5.7, on the mirror side at 40° 8.3 / 4.8 / 2.9.

- **LT2** [V, plot] The same paper contradicts itself on the 45° value: in its microscope pictures (field 2.5 × 1.9 mm) the same satin seen from above is 183 along, 143 at 45° and 183 across (grey 0–255), the cotton-rayon cloth 200 / 176 / 198. So the small field does not show the dark value along the light. The authors explain such differences with the tiny field. — [same](https://koreascience.kr/article/JAKO200211921171356.page)
- **LT3** [V] Polyester filament yarn (50 denier, 24 filaments), mean grey of the shining spots, lamp tilted 30°. Seen from above: 101.6 horizontal, 48.7 at 45°, 49.2 vertical. Seen from the mirror side the order turns round: 81.9 / 113.3 / 213.2, and the sum of all shine is 3,877 / 157,136 / 444,995. Lamp at 45°, seen from above: 98.8 / 50.3 / 52.1. — [Jung, Kim & Jeon 2003, tables 4–5](https://koreascience.kr/article/JAKO200331559975206.pdf)
  Two cautions: the means only count pixels above a limit the authors chose per picture (100, 49, 50 …), so they show the order and a rough ratio, not luminance; and the paper does not say that "vertical" lies along the light. That is my reading [?]; it fits the mirror values and LT1.
- **LT4** [V] "When the direction of light source and the camera are parallel with the floating warp or filling yarns, reflection intensity becomes relatively stronger" (camera on the mirror side). Mean grey and scatter inside the picture: plain cotton 60.4 (19 %), silk satin 77.7 (35 %), polyester satin 94.6 (42 %). — [Kim 2002](https://koreascience.kr/article/JAKO200231559975421.pdf)
- **LT5** [V, plot] Weave and twist, lamp at 45°, seen from above: the mean shining spot is about 1050 for satin, 160 for twill, 70 for plain weave (same units); yarn with 0 or 400 turns per metre shines more than with 1200 or 2200. — [Shin & Kim 2002](https://koreascience.kr/article/JAKO200211921171356.page)
- **LT6** [V] Matt plain cloth, tilted by 45°: L* falls by 4–10, but tilting along the warp or along the weft differs by only 0.4–1.6 L* (red 42.00 / 40.76, navy 26.62 / 25.60). — [Lee 2006](https://koreascience.kr/article/JAKO200633063796256.pdf). Plain weave shows both thread directions at once, so this is the floor, not a value for embroidery [?].
- **LT7** [V] Turning a lustrous cloth under a fixed lamp and eye gives two peaks for the warp, 180° apart, and two for the weft, shifted by 90°. The ratio of highest to lowest reading runs from 1.30 (dull) to 20 (very shiny). — [GB 791,477](https://patents.google.com/patent/GB791477A/en)
- **LT8** [S] The nearest published study of L* against the turning angle of cloth used lamp 45° / camera −70° as its best geometry; the curve depends on yarn colour and weave. Its values were not seen. — [J. Textile Engineering 59(4):75, 2013](https://www.jstage.jst.go.jp/article/jte/59/4/59_75/_article)

**Measured by me on photos of sewn embroidery** (thread angle found by structure tensor)

- **LT9** [V, photo] One dark grey thread, one fill (3.5 mm stitches), only the angle changes from panel to panel: "Same thread", "Same fill type", "Completely different look". Photo 1, seven touching pairs 50–80° apart: steps 7.8, 7.9, 9.5, 9.8, 11.6, 13.6, 23.2 L*. Photo 2, harder light, seven pairs 57–86° apart: 4.2, 15.3, 17.4, 27.7, 28.7, 28.8, 41.6. In three of the dark panels the thread angle was hard to read. — [Embrilliance, saucer sample](https://embrilliance.com/archives/260606)
- **LT10** [V, photo] Heart patch in 40 wt polyester: face with threads near horizontal L* 81–88, side with threads near vertical L* 65–70, a step of about 17. That both use the same thread is assumed. — [Embrilliance, Campbell](https://embrilliance.com/archives/152372)
- **LT11** [V, photo] Red ribbon in tatami, soft light: L* 45.8 at 24°, 47.7 at 78°, 49.5 at 129°. Steps 3.7 for 75° apart, 1.5–2.3 for 40–65°. A ribbon sewn at one angle also scatters by 1.6, so the small steps are close to noise. The author only says the brightness looks "若干" (slightly) different. — [itonoho](https://itonoho.com/stitch-angle/)
- **LT12** [V, photo] Round satin border in diffuse light: whole range round the circle 5.6 L*. Parts 15° apart differ by 1.4 on average (at most 3.4), 30°: 1.6 (3.9), 45°: 2.2 (5.6), 90°: 2.0 (3.8). — [Embrilliance, round patch](https://embrilliance.com/archives/162060)

**What makers say, without numbers**

- **LT13** "This almost monochrome butterfly appears adorned with multiple colors thanks to the way light reflects off the embroidery from different angles." — [Ink/Stitch tutorial](https://inkstitch.org/tutorials/ripple_marif_butterfly/) [V]. "Every change in stitch direction produces a difference in tone, if not in tint" — [Day & Buckle, Art in Needlework](https://chestofbooks.com/crafts/needlework/A-Book-About-Embroidery/The-Direction-Of-The-Stitch.html) [S]. The Embird manual calls the row angle critical for "sheen" and for the stability of the design — [Embird fill parameters](https://www.embird.net/machine-embroidery-tutorials/studio-next/par_fill.htm) [V]. The thread maker Amann says the same of light and colour perception — [Amann wiki](https://www.amann.com/knowledgehub/amann-wiki/embroidery-stitch-types/) [S].
- **LT14** Damask is the old proof: pattern and ground are one yarn, only the direction of the floats differs, and how well the pattern shows depends on where the viewer stands. — [Wikipedia, Damask](https://en.wikipedia.org/wiki/Damask) [S]. Measured values of figure against ground were not found.

**Models and program previews**

- **LT15** [S] The simplest model treats the thread as a very thin cylinder. Its matt part follows the sine of the angle between thread and light: darkest when the thread points at the lamp, brightest when it lies across. — [lecture notes on fur](https://people.freedesktop.org/~idr/2008Q1-VGP352/20080212%20-%20Fur.pdf), [Marschner et al. 2003](https://en-cg-web.coecis.cornell.edu/pubs/2003/MJC+03.pdf). Embroidery itself has been drawn with such a thin cylinder, with the thread direction bent inside each stitch "to produce an illusion that the stitch is curved" — [Chen, McCool & Kitamoto, poster 2011](https://cgl.uwaterloo.ca/poster/xinling_SIGGRAPH11.pdf)
- **LT16** [V] Shima Seiki's simulation computes brightness from the angle thread–light (0–90°). A low lamp gives a big change with direction, a lamp nearly overhead a small one. — [US 7,054,709 B2](https://patents.google.com/patent/US7054709B2/en), listed as lapsed in 2018
- **LT17** [V] Vistaprint photographs real stitches while the lamp moves round in 16° steps, sorts them by length (0.5 mm classes) and picks the photo by "lamp angle minus stitch angle"; colour = a × matt picture + b × shine picture. — [US 8,818,773 B2](https://patents.google.com/patent/US8818773B2/en), listed as lapsed in 2022
- **LT18** [V] Width of the shine along the fibre in one cloth renderer: silk 1.0°, cotton 1.0°, gabardine 2.1°, fleece 7.2° (taken over from Khungurn et al., who matched photos of real cloth), polyester 5.2° (set by hand). A narrow shine flips from bright to dark within a small turn [?]. — [arXiv 2311.04061, table 3](https://arxiv.org/abs/2311.04061)
- **LT19** [V] Previews: Wilcom's TrueView lets the user set thread thickness and light source — [Design viewing options](https://docs.wilcom.com/embroiderystudio/27/en/OnlineHelp/Setup/settings/settings-13.htm). PE-DESIGN 11 has only thread width, contrast and brightness, no lamp — [manual p. 89](https://download.brother.com/welcome/doch101410/ped11_im02en.pdf). Neither says how true its sheen is.

**What the eye separates**

- **LT20** [V] 1,012 printed pairs, 19 observers. Pairs that touch without a line look more different in lightness than pairs with a hairline between them. In the authors' formula the lightness step is divided by 0.05·ΔE + 0.22, which is below 1 up to ΔE 15.6. — [Mirjalili et al., arXiv 1904.11293](https://arxiv.org/abs/1904.11293). The paper also reviews: a 3-inch gap makes pairs look about 11 % more alike than a hairline, on dyed cotton 8 %; a gap impairs the seeing of luminance differences.
- **LT21** [S] A texture like thread wound on a card raised the tolerance for lightness differences to almost double. — [Montag & Berns 2000](https://repository.rit.edu/article/777)
- **LT22** [S] Areas that differ only in the direction of their lines were seen as separate only when the contrast at the border "well exceeded the overall variation of line orientation". — [Nothdurft 1992](https://link.springer.com/article/10.3758/BF03206697). Smallest usable differences in line textures: 5–15°. — [Harrison & Keeble 2008](https://www.academia.edu/75618921/Within_texture_collinearity_improves_human_texture_segmentation)

### Inferences

- **LT-i1 [?] Which angle looks brightest.** Two views, two answers. Seen straight on (a worn chest, a picture on the wall) with the lamp outside the view: threads across the light are brighter, by a factor of about 1.6 (silk satin, LT1) to 2 (yarn, LT3), once 7 (cloth with surface fibres, LT1). Seen from the mirror side (cloth on a table against a window): threads along the light are brighter, by 1.5 to 2.6. With a lamp or sky above and the cloth upright, horizontal threads are the bright ones and vertical threads the dark ones. LT10 fits this, LT11 (soft light) does not.
- **LT-i2 [?] Size of the step between two flat areas, calculated** with formula NU5 (matt part after LT15 plus a sheen lobe). For satin columns see LT-i8. First number: mean over all lamp positions round the piece. In brackets: best position. Ranges: weak to strong sheen (0.1–0.3 of a white surface; LT1 gives 0.36, LT9 0.06–0.29), lamp tilted 30–60°, seen straight on.

  | Light and thread | 15° | 30° | 45° | 60° | 90° |
  |---|---|---|---|---|---|
  | directed, middle thread (L* 40) | 2–7 (4–24) | 4–13 (7–32) | 6–18 (10–35) | 7–21 (12–38) | 8–24 (14–42) |
  | directed, dark thread (L* 20) | 3–8 (5–32) | 6–16 (10–45) | 9–22 (14–47) | 10–27 (17–49) | 11–30 (19–52) |
  | directed, light thread (L* 80) | 2–6 (2–13) | 3–11 (5–18) | 4–15 (6–23) | 5–17 (8–28) | 5–20 (9–34) |
  | the silk satin of LT1 itself, tilt 30° | 3 (10) | 5 (17) | 6 (19) | 6 (19) | 6 (17) |
  | soft light (one fifth directed), middle thread | 0.4–1.5 (1–7) | 0.9–2.7 (2–9) | 1.2–3.6 (2–9) | 1.5–4.2 (2–9) | 1.6–4.6 (3–10) |

  The photos LT9–LT12 lie inside these ranges. In perfectly even light from all sides there is no step at all when seen straight on. The hardness and tilt of the light matter as much as the angle between the threads.
- **LT-i3 [?] The step can vanish.** If the lamp stands on the line that halves the angle between the two directions, both threads take the same light. Share of lamp positions with a usable step, middle thread:

  | | 15° | 30° | 45° | 60° | 90° |
  |---|---|---|---|---|---|
  | directed light, step of at least 5 L* | 0–54 % | 38–79 % | 51–84 % | 58–86 % | 58–90 % |
  | soft light, step of at least 2 L* | 0–33 % | 0–51 % | 12–62 % | 35–70 % | 38–76 % |

  By the mean step, 60° gives about 90 % or more of what 90° gives, 45° about 70–95 %, 30° about 50–80 %, 15° about 25–50 %. This supports FA-i1 in our notes (45° default, down to 30°) and moves the aim to 60–90° when no other means helps. Real files agree (`measured_grain_in_real_files.md`, 450 sample and hobby files): where direction alone parts two areas of one colour, half of the length differs by more than 51° and a quarter by less than 31°; under 20° a gap is mostly added. The small steps of 10–20° proposed for members of one family in `how_experts_decide.md` are mostly lost in soft light, so they always need the second means named there.
- **LT-i4 [?] What the eye needs.** On smooth surfaces about 1 L* is just seen. Thread texture about doubles that (LT21). Working limits: under 2 L* do not count on it, 2–4 faint, from 5 clear, from 8–10 it reads like a second colour. No study tested this on embroidery.
- **LT-i5 [?] Leave the line out.** From LT20: with no line between them, a step of 2 L* counts like about 6 with a hairline, a step of 5 like about 11, a step of 8 like about 13. This was on smooth print; on thread the gain will be smaller. A dark outline between two areas therefore replaces the light step instead of helping it. If the step is strong, let the areas touch. If it is weak, a hairline gap works as a drawn line, not as support for the step.
- **LT-i6 [?] Dark against light thread.** Sheen adds light. The same added sheen (0.1 of a white surface) lifts L* by 26 at L* 15, 19 at 27, 14 at 38, 10 at 52, 6–7 at 70 and 4 at 92. So direction should show best in dark and middle threads and least in white and pastel, if the sheen is equal. One excerpt disagrees: the effect of weave on gloss was clearer in white than in black silk — [Sen'i Gakkaishi 51(5):234, 1995](https://www.jstage.jst.go.jp/article/fiber1944/51/5/51_5_234/_article) [S]; our other note cites a professional who finds direction clearer in light, shiny thread (`how_experts_decide.md` 4.22). Open question; test both.
- **LT-i7 [?] Distance.** One row is as wide as the eye's limit (1 arc minute) at 0.86 m for 0.25 mm rows, 1.13 m for 0.33 mm and 1.38 m for 0.40 mm. Up to about half a metre the run of the threads itself is seen and helps. Beyond about 1 m only the lightness step is left.
- **LT-i8 [?] Satin against tatami.** No lightness values were found, and two effects pull against each other. Long floats shine more than short ones (LT5). But a satin column is arched, so some part of it always has the right slope to the lamp: the shine does not go out, it wanders as a line from the middle (thread across the light) to the edge (thread along the light). This is the bright middle with dark edges that Campbell describes (`plants_water_smoke.md` P9). Calculated for equal sheen, the mean step between two satins is about 80–95 % of that between two flat fills when the arch is 5 % as high as the column is wide, about half at 10 %, about a third at 15 %. Twice the sheen does not make up for it (about 60 % at 10 %). A height of 0.4 mm, one thread, is 10 % of a 4 mm column and 5 % of an 8 mm column.
  What follows: flat fills and wide, lightly padded satins carry direction best. On narrow satins the eye sees the break of the shine line at the border, which works close up but not from afar. Real files without lines still use satin for about 80 % of such seams (`measured_grain_in_real_files.md`), so the smaller step is good enough in practice or the break of the shine line does the work. "Satin beside tatami" stays a good second means when the angle is small.
  Formula for the preview: at place s (0–1) along the stitch the slope is u = arctan(4·h/w·(1 − 2s)); λ = arcsin(sin tilt · cos φ · cos u + cos tilt · sin u); Y = D·cos λ + S·exp(−(λ + u)²/2β²); then the mean over s. With u = 0 this is NU5.
- **LT-i9 [?] Things that bring their own step.** A V-shaped grain (feather, leaf) gives a step even when the axes are parallel: two touching halves differ by twice the angle of the barbs to the shaft. Barbs at 28° give 56°, at 45° the full 90°. Petals round a centre differ by 360°/number: 5 petals 72°, 6 60°, 8 45°, 12 30°, 16 22.5°. Up to about 8 petals direction can carry the edge, from about 10 it needs help. Strands that run side by side (hair, grass, calm water) differ by 0–15°: here direction shows the flow but not the edges.
- **LT-i10 Corrections to our notes.** (a) `shading_photo_and_colour.md` "no measured data on how much lightness difference an angle change produces": now LT1–LT12, though still not for embroidery in a laboratory. (b) TX9 there (two glossaries contradict each other on which direction looks lighter): both can be right, it depends on the view, see LT-i1. (c) `papers_textile_science.md` line 271 "no physical measurement of gloss or colour versus stitch direction": LT1–LT5 are such measurements for cloth and yarn. (d) FA-i1 in `fill_joins_borders_and_why.md`: confirmed in size, see LT-i3.

### Gaps
- No study of L* or luminance of embroidery against stitch angle. Searched in English, Korean, Japanese, Chinese, Turkish and German, in Crossref and arXiv.
- Nothing on Chinese silk embroidery with measured gloss by 丝理, no measured values for damask figure against ground, no direct comparison of viscose, polyester, silk and cotton embroidery thread by angle.
- No measured height of a satin column was found, so the arch in LT-i8 is a parameter, not a fact.
- The measured parameter tables of Sadeghi 2013, Irawan & Marschner 2012 and Khungurn 2015 were not seen (hosts blocked).
- A test plate would close the gap [?]: pairs at 0, 15, 30, 45, 60 and 90°, in satin and tatami, in one dark, one middle and one light thread; photographed straight on beside a grey card, lamp tilted 45°, the plate turned in 15° steps.

## Key Question 2. Direction from a picture: how is a grain for every piece computed?

### Takeaway
There are three sources: the picture's own texture (works for photos of fur and hair, noisy elsewhere), drawn strokes (every hair and sketch method that has them uses them as guides), and the shape of the piece. All good methods spread the few sure directions smoothly over the rest and keep the density by starting and stopping rows, not by squeezing them.

### Cited Findings

**From the picture's texture**

- **DF1** [our notes] EmbroiderAnything takes the direction across the strongest change (structure tensor on learned features plus lightness), smooths over 0.5 mm, fills flat areas from sure neighbours within 4 mm, and cuts the field at borders where one thing covers another. One angle per region instead of a field made the picture error 34 % worse and the cuts 60 % more. — `papers_computational_embroidery.md`
- **DF2** [V] Brother, photo stitch: direction per pixel from lightness differences in a 3 × 3 field, strength 0–100, example limit 10. Weak pixels take the strength-weighted mean direction of their 8 neighbours. The user can drag a path over the picture to impose a direction on an area. — [US 8,200,357 B2](https://patents.google.com/patent/US8200357B2/en). Google Patents lists it as **active, expiry 2031-04-13**.
- **DF3** [V] Brother, related: direction and strength per pixel → a short segment over every pixel → colours → order of sewing, where connecting segments are tested for cover, colour difference and angle difference. — [US 7,996,103 B2](https://patents.google.com/patent/US7996103B2/en). Listed as **active, expiry 2030-03-27**. Not in our notes so far. Two older Wilcom patents are reported as no longer in the way: curved line fills (US 6,587,745) lapsed in 2007, turning complex fills (WO 2005/061774) was never granted. — [OpenStitch, patents](https://github.com/cristianonescu/OpenStitch/blob/main/docs/research/beyond/patents.md)
- **DF4** [S] Edge tangent flow: direction along the edge, then a smoothing in which strong edges keep their direction and weak ones follow the neighbours. — [Kang, Lee & Chui, Coherent line drawing](https://profiles.umsl.edu/en/publications/coherent-line-drawing/)
- **DF5** Hair from photos: the strongest of many turned filters wins, with a value for how reliable it is — [Paris et al. 2004](https://people.csail.mit.edu/sparis/publi/2004/siggraph/Paris_04_Capture_of_hair_geometry.pdf) [S]; "We use filters 1 degree apart, for a total of 180 filters" — [Luo et al. 2012](https://gfx.cs.princeton.edu/pubs/Luo_2012_MHC/cvpr2012MVHC.pdf) [S]. The filters give a line without a sense (0–180°) and are noisy: mean error on photos 18.4° for the filters against 14.2° for a trained network; 12.3° for the network when the sense from root to tip is counted too — [HairStep, arXiv 2303.02700](https://arxiv.org/abs/2303.02700) [V].
- **DF6** [V] Stylised hair in games is built by artists from "hair cards": one ribbon per lock, each with its own path, width and facing, not one surface with one field. — [HairDeck, arXiv 2610.40599](https://arxiv.org/abs/2610.40599). A good model for drawn hair: one lock = one piece [?].
- **DF7** [V] EmbroMaster computes no field. It names a stitch type per region: animal fur gets long-short or crisscross stitch "to express directional thread textures". — [arXiv 2611.35475](https://arxiv.org/abs/2611.35475)

**From drawn strokes: guide or border?**

- **DF8** [V] SketchHairSalon asks for two kinds of line: "The colored lines indicate hair strokes, while the black ones represent nonhair strokes." The first steer the grain, the second do not. One stroke stands for one wisp. A smooth map of directions was not enough for them, because such maps "might wash away some global information, e.g., coherence and occlusion of hair wisps"; strokes were hard to trace automatically from photos of complex hairstyles. — [arXiv 2109.07874](https://arxiv.org/abs/2109.07874)
- **DF9** [V] DeepSketchHair keeps the outline (a mask) and the strokes (with a sense) as separate inputs. — [arXiv 1908.07198](https://arxiv.org/abs/1908.07198). In HairStep artists draw about 300 curves per picture, and the field between them is interpolated inside the hair mask. — [arXiv 2303.02700](https://arxiv.org/abs/2303.02700) [V]
- **DF10** Drawn curves as guides for a field that is interpolated between them — [BendFields 2015](https://hal.archives-ouvertes.fr/hal-01261456) [S]. The field follows the nearest drawn line and may hold two directions where lines cross or meet in a T; a T-junction means that one thing covers another — [PolyVector, arXiv 1801.01922](https://arxiv.org/abs/1801.01922) [V].
- **DF11** [S] Strokes can be sorted by the areas on their two sides into borders of the object or of a region, inner features, and suggestive lines. The exact tests were not seen. — [Olsen & Samavati 2010](https://diglib.eg.org/handle/10.2312/SBM.SBM10.009-016?show=full). The embroidery system of Chen et al. also splits a line drawing into regions, borders and details before it chooses stitches [our notes, B08].
- **DF12** Pen-and-ink drawing solved the same problem: keep the direction where it is sure, choose the smoothest one elsewhere — [Hertzmann & Zorin 2000](https://cs.nyu.edu/~dzorin/papers/hertzmann2000iss.pdf) [S]; or blend the lines between two user curves — [Philbrick & Kaplan 2022](https://cs.uwaterloo.ca/~csk/publications/Papers/philbrick_kaplan_2022.pdf) [S]. In embroidery the "directionality-aware" method needs 67–111 user strokes per design [our notes].

**Keeping the density even where the grain fans out or closes up**

- **DF13** [V] Angle lines across a piece (2 to 64): each row joins points at the same fraction of the two outline sides; where the inner side crowds, rows are left out in pairs. Design values: every second row out when the inner distance falls below 0.6 of the wanted one; aim for at least 0.5 inside and 0.9–1.1 outside. Two guides: row t = (1 − t) × guide A + t × guide B, the guides must not cross. — [OpenStitch design note](https://github.com/cristianonescu/OpenStitch/blob/main/docs/research/beyond/guided-fill-and-angle-maps.md) (the two-guide fill was not built when the note was written)
- **DF14** [S] Evenly spaced streamlines: a new line starts at the wanted distance from an old one and ends when it comes too close to a neighbour. — [Jobard & Lefer 1997, copy](https://www.cg.tuwien.ac.at/courses/Visualisierung1/2015W/exercises/Streamlines_Jobard&Lefer.pdf). EmbroiderAnything sews such lines at 0.25 mm [our notes].
- **DF15** Stripe patterns: stripes of one width along a field; where the field fans out new stripes appear at single points — [Knöppel et al. 2015](https://www.cs.cmu.edu/~kmcrane/Projects/StripePatterns/) [S]. In fibre laying this gave a "nearly equal hatching distance", which plain level lines do not — [arXiv 2410.16851](https://arxiv.org/abs/2410.16851) [V].
- **DF16** [V, project page] A printer draws pictures only by the direction of its lines. Input: closed shape, a grey picture of angles, and a second picture that says per place which rule holds: **parallel to the border, across the border, smoothest, or fixed**. Distance stays constant. — [anisotropic_appearance_fabrication](https://github.com/mfx-inria/anisotropic_appearance_fabrication)
- **DF17** [S] Fibre-laying machines meet the same limit: shifted copies of one curve leave gaps and overlaps, parallel copies keep the distance but the bends get tighter until they fail. No steering avoids both. — [DLR paper](https://elib.dlr.de/224251/1/Raps-ACM7-full-paper.pdf), [White Rose](https://eprints.whiterose.ac.uk/104178/7/Limitations.pdf)
- **DF18** [V] A line inside a piece can also stay without thread: rows get a needle point where they cross it ("carving"), so leaf veins and folds show as a crease. — [OpenStitch, carving](https://github.com/cristianonescu/OpenStitch/blob/main/docs/research/beyond/carving-and-knockdown.md)

**How many directions are allowed**

- **DF19** Fields are continuous. Region methods test 16 (Soft Sight) or 36 candidates (StitchFoundry), Brother's automatic mode uses four [our notes]. PE-DESIGN's "Auto" for satin and fill "Automatically varies the sewing direction according to the shape of the region" — [manual p. 384](https://download.brother.com/welcome/doch101410/ped11_im02en.pdf) [V].

**Open code**

| What it gives | Where | Licence |
|---|---|---|
| smoothest line field, field along borders, stripe pattern | [geometry-central](https://github.com/nmwsharp/geometry-central) | MIT [V] |
| lines with constant distance from an angle picture and a rule picture (about 250 s per figure) | [anisotropic_appearance_fabrication](https://github.com/mfx-inria/anisotropic_appearance_fabrication) | BSD-3-Clause [V] |
| evenly spaced streamlines | [evenlyspacedstreamlines on PyPI](https://pypi.org/project/evenlyspacedstreamlines) | MIT [V] |
| structure tensor, turned filters | [OpenCV](https://pypi.org/project/opencv-python-headless/), [scikit-image](https://pypi.org/project/scikit-image/) | Apache-2.0, BSD [V] |
| angle lines, carving, short stitches (Rust) | [OpenStitch](https://github.com/cristianonescu/OpenStitch) | MIT or Apache-2.0 [V] |
| streamline embroidery from strokes | embroidery-streamlines (Liu et al. 2023) | MPL-2.0 [our notes] |
| do not copy, ideas only | Ink/Stitch, PEmbroider (GPL-3.0); EmbroiderAnything (PolyForm Noncommercial) | [our notes] |

### Inferences

- **DF-i1 [?] Which source first.** For an illustration: inner lines of the piece, then its two long sides or its axis, then the picture's texture. The texture of a drawing is mostly outline and flat colour; a gradient method would only find the outline again.
- **DF-i2 [?] Is a drawn line a border or a guide?** Border: another colour on the other side, or it closes an area, or it ends in a T on the outline of something in front. Guide (grain): same colour on both sides and a free end inside the piece, or one of several lines running roughly alike. Crease: same colour on both sides and both ends on the outline (midrib, fold): the piece becomes two faces with mirrored grain, or one face with a carved line (DF18). DF8, DF10 and DF11 support the kinds; the tests are mine.
- **DF-i3 [?] One field per piece.** Never smooth across the border of two pieces. LT22 says why: the eye needs a jump at the border that is larger than the turning inside. So inside a piece the grain may turn, but close to a border it should be calm.
- **DF-i4 [?] Do not round the angles inside a piece; do control the step between pieces.** Natural things fix their own axis within about ±15°. Only free pieces (ground, plain cloth, sky) can be turned at will to win a step.
- **DF-i5 [?] When to split a piece.** When rows would crowd by more than 2 : 1 between the wide and the narrow side: leave rows out (DF13), open the centre (CP9), or split into two rings. When the grain must turn by more than about 90°: split at the natural fold.
- **DF-i6 [?] Patents.** DF2 and DF3 claim a direction and strength for every pixel of an image and segments drawn from it. One guide line or axis per vector piece does not read like that claim. Before a photo mode is sold in the USA a patent lawyer should look at it. Status lines on Google Patents are not legal advice.

### Gaps
- No paper found that decides from a field whether an outline can be left out, and none that treats drawn illustrations with line art for embroidery.
- How EmbroMaster, the hair methods or the filters behave on flat cartoon art is untested. Exact weights of edge tangent flow and the tests of Olsen & Samavati were not seen.

## Key Question 3. What do the professional programs offer for a grain, and what do their manuals say about when and how far?

### Takeaway
Nearly every program has the same two tools: one curved guide line for a wide area, and several straight angle lines for a turning area. The manuals are precise about geometry and stitch length but hardly ever say which subject a tool is for; only rough edges (fur), wave fills (plants and animals) and colour blends (sunset, wood grain) are tied to one.

### Cited Findings

| Program | one curved guide | two or more guides | several straight angle lines | rings and rays | rough edge |
|---|---|---|---|---|---|
| Wilcom EmbroideryStudio [V] | Florentine | Liquid (exactly two) | Complex Turning, Stitch Angles; no maximum stated | contour, spiral, radial, offset | Jagged Edge |
| Hatch [V] | Florentine | – | yes [S] | contour, ripple, radial | Feather Edge |
| BERNINA V9 [V] | Wave Fill | – | "as many stitch angles as required" | contour, ripple, Star Fill (rays) | Textured Edge |
| Brother PE-DESIGN 11 [V] | "Manual curve", one only | – | yes, must not cross; no maximum stated | concentric, radial, spiral | Feathered edge |
| Embird [V] | Wave | – | direction lines from edge nodes | spirals round a focus point | Random Broadening |
| Embrilliance [V] | curved fill | – | inclination lines for satin; one angle per fill | – | Feathering |
| mySewnet [S] | – | MultiWave, any number | angle follows shape in satin areas | radial, shape fills | Feathered Satin |
| Tajima DG / Pulse [S] | Wave | – | Angle Lines | radial, spiral | Fur Stitch |
| Melco DesignShop [S] | – | – | direction lines; splice lines cut a fill into regions | – | – |
| Stitch Era [S] | – | – | "turning areas" with added lines | radial | – |

A dash means: not found in the pages I could read, not that the program lacks it. Links are in the points below.

**One curve through the area**

- **CP1** [V] Wilcom Florentine: "The guideline must intersect both sides of the object, have at least three points, and must not overlap itself." It overrides the stitch angle. Stitch length 4.00 mm or less; with satin switch auto-split off; it works better with open stitching and together with Accordion Spacing. — [Florentine](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Decorative/curves/curves-10.htm). One guide can steer several objects: "All objects share the same curved line." — [several objects](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Decorative/curves/curves-14.htm)
- **CP2** [V] Two ways to measure length on a curve: average or longest stitch equals the setting. The longest-stitch way is smoother, costs more stitches and is meant for tight curves. — [curved fill settings](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Decorative/curves/curves-12.htm)
- **CP3** [V] BERNINA Wave Fill: one guide, even density, stitches of 4.00 mm or less; do not change stitch angles afterwards. — [Wave Fill](https://softwarehelp.bernina.com/en/MainHelp/PART_Decorative/effects/effects-4.htm)
- **CP4** [V] PE-DESIGN: "Only one curved sewing direction line can be specified"; curves "that twist cannot be specified"; for fill, programmable fill, piping and motif, not for satin; underlay is recommended for programmable fill on a curve. — [manual p. 62–63, 385](https://download.brother.com/welcome/doch101410/ped11_im02en.pdf)
- **CP5** [V] Embrilliance warns: "Hard turns will give you areas of low density on the angle, and high density as they straighten out"; ends of the curve past the shape, no loops. — [fill objects](https://embrilliance.com/Help/Platform%20Mac%201169/fillobjects.htm)

**Two or more curves**

- **CP6** [V] Wilcom Liquid: two guides outside the object, drawn in the same direction, at least three points each; stitches are spread evenly between them; the guides must not touch the outline. — [Liquid](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Decorative/curves/curves-11.htm)
- **CP7** [S] mySewnet MultiWave: as many lines as wanted, also outside the area, but they should not cross. — [MultiWave line](https://softwarehelp.mysewnet.com/MSW/140/Digitizing/Topics/Freehand_MultiWave_Line.htm)

**Several straight angle lines (turning fill)**

- **CP8** [V] Wilcom: every line must cross two sides; no maximum is stated; lines may meet over a hole; if they cannot be reconciled the fill "reverts to parallel stitching" at a nominal angle. — [Stitch Angles](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-4.htm), [free-form shapes](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/input/input-24.htm), [nominal angles](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/input/input-26.htm). BERNINA: "Enter as many stitch angles as required to create a turning fill effect"; they must not cross, and adding them removes Star or Wave. — [Add stitch angles](https://softwarehelp.bernina.com/fr/MainHelp/PART_Modifying/edit_objects/Add_remove_stitch_angles.htm). PE-DESIGN: both ends outside, lines "must not intersect within the pattern", not with hole sewing. — [manual p. 60](https://download.brother.com/welcome/doch101410/ped11_im02en.pdf). Embird: a line from an edge node across the area. — [direction lines](https://www.embird.net/machine-embroidery-tutorials/studio-next/hw_dirlines.htm)
  Letters: the same tool works per letter, by Ctrl-click on the outline. — [Wilcom, reshape letters](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Lettering/lettering_edit/lettering_edit-10.htm) [V]. An "elastic" change of angles for whole words was not found.

**Rays, rings, spirals**

- **CP9** [V] Radial fill against a crowded centre: larger hole, centre moved into a hole or outside the shape, jagged edge on the inside, spacing up by about 20 %, edge-run underlay for small ones. — [Wilcom radial](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Decorative/curves/curves-7.htm). BERNINA and Hatch say it looks best on rings: "The size of ring should be about 20% of the outer diameter." Whether that means the hole or the width of the ring is not explained; I read it as the hole [?]. — [Star Fill](https://softwarehelp.bernina.com/en/MainHelp/PART_Decorative/effects/effects-3.htm), [Hatch curved fills](https://blog.hatchembroidery.com/how-to-use-curved-fills-to-create-amazing-effects/)
- **CP10** [V] Contour: a "curved, light-and-shade effect"; the set spacing holds at the widest place and shrinks where the shape narrows. — [Contour settings](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Decorative/curves/curves-4.htm). Points of leaves, diamonds and stars should be cut off to avoid bunching. — [Contour](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Decorative/curves/curves-3.htm). Spiral is "useful when trying to emphasize movement", for simple shapes without holes. — [Spiral](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Decorative/curves/curves-6.htm)

**Rough edges, changing density, carved lines**

- **CP11** [V] Jagged Edge is for "rough edges, shading effects, or imitate fur and other fluffy textures": one side or both, roughness 1–10, on satin or tatami, not on contour. — [Wilcom](https://docs.wilcom.com/embroiderystudio/26/en/OnlineHelp/Decorative/specialty/Jagged_edges.htm). Embird: random shift "for creating effects such as fur", random broadening for "ragged edges". — [Embird](https://www.embird.net/machine-embroidery-tutorials/studio-next/par_fill.htm). Embrilliance: feathering "to create simple fur effects". — [fill objects](https://embrilliance.com/Help/Platform%20Mac%201169/fillobjects.htm). mySewnet recommends Feathered Satin for lifelike fur and feathers, one side or both. — [guide](https://softwarehelp.mysewnet.com/SampleGuides/100/mySewnetEmbroidery_DigitizingGuide_100.pdf) [S]. Tajima DG17: Fur Stitch, "Animal fur-like expression". — [brochure](https://www.tajima.com/wp-content/uploads/2024/12/DG17_202411_EN.pdf) [S]
- **CP12** [V] Accordion Spacing goes from dense to open within one object and gives "the illusion of depth"; best with tatami and without underlay. — [Accordion](https://docs.wilcom.com/embroiderystudio/26/en/OnlineHelp/Decorative/specialty/Accordion_spacing.htm). Colour blending lays two such objects over each other, "From sunsets to wood grains". — [Color blends](https://docs.wilcom.com/embroiderystudio/26/en/OnlineHelp/Decorative/specialty/Color_blends.htm)
- **CP13** [V] User-defined split: "digitizing lines of needle penetrations"; the line should be about at right angles to the stitches; most common on tatami and satin, auto-split off. — [User-defined splits](https://docs.wilcom.com/embroiderystudio/26/en/OnlineHelp/Decorative/patterns/User-defined_splits.htm). It is the program's way to keep a vein or fold without a line of thread.

**Crowding on the inner side of a turn**

- **CP14** [V] Fractional spacing: density measured at 0.33 of the width gives less bunching; 0.66 removes it but may leave the outside thin. — [Wilcom](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-14.htm). Short stitches: up to five in a row, best in a jagged pattern. — [Wilcom](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-15.htm)
- **CP15** [V] For turning areas Wilcom prefers satin with auto-split (7.00 mm keeps the satin look): "tatami is flat and can show unwanted patterns with tight curves". — [Split satin](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-17.htm)

**Subjects named**

- **CP16** Wave fill for a more realistic look of plant and animal designs — [Tajima DG16 catalogue](https://issuu.com/ajssalesteam/docs/dg16-catalogue_ltr-en_2019-04-09) [S]. Contour for movement against flatter fills — [Hatch](https://blog.hatchembroidery.com/how-to-use-curved-fills-to-create-amazing-effects/) [V]. Melco names no subject either: splice lines cut a fill into regions with their own direction, and several direction lines can be used — [DesignShop v9 help](https://www.melco-service.com/docs/DS_V9_090309/Digi_complex.htm) and the DS12 manual [S]. Stitch Era — [EduTech Wiki](https://edutechwiki.unige.ch/en/Stitch_Era_embroidery_software) [S].

### Inferences
- **CP-i1 [?]** The common rule set can be used as a check for our own guides: at least three points, crosses both sides, does not cross itself or another guide, no loop, longest stitch 4 mm.
- **CP-i2 [?]** Choice by shape. Two clear long sides: angle lines or satin. One wide area with one flow: one curve. Flow that differs at both sides (petal straight at the base, curled at the tip): two guides. Round thing with rays: radial with open centre. Hair and water: no manual names a tool; the curve tools with open spacing are the nearest.
- **CP-i3 [?]** "Works better with open stitching" (CP1) and "underlay does not follow" (IK8) point the same way: a curved grain is safest as a light layer over a calm, dense base.

### Gaps
- Barudan Punchant: nothing found in three searches. Tajima/Pulse, Melco, mySewnet and Stitch Era: only excerpts.
- No manual gives a largest number of angle lines, a smallest radius for a guide, or a density correction in numbers for a curved fill.
- No manual names petals, hair or water as a reason for a tool.

## Key Question 4. What can Ink/Stitch do?

### Takeaway
A grain that turns freely can be sewn today with satin columns, S-stitch and ripple stitch between two rails; a wide fill can follow one gentle curve. Everything that needs several angles at full density, rays, or an underlay that follows the grain has to come from us.

### Cited Findings

| Method | Can the grain turn? | Steered by | Limits |
|---|---|---|---|
| Tatami | no, one angle | angle | the only fill with pull compensation and gap filling |
| Guided fill, Copy (default) | one gentle curve | first guide line in the group; direction of shifting can be set | rows crowd where the curve is steep |
| Guided fill, Parallel Offset | one curve | same | distance stays, hollow side gets kinks |
| Guided fill, Buffer | rings round the guide | guide of several parts allowed | rings, not a flow |
| Contour fill | rings along the outline | outline | no free direction |
| Circular fill | arcs round a point | target point, may lie outside | arcs, not rays |
| Linear gradient, meander | no | – | – |
| Satin column | yes | two rails, rungs | no holes, width |
| S-stitch (a satin method) | yes, looks like a fill | two rails, rungs, longest stitch, split method | no holes; one thread per spacing |
| Ripple between two lines or along a satin guide | yes | two lines, or guide with rungs | light cover, holes ignored, no underlay |
| Manual stitch | anything | every node is a needle point | no parameters help any more |
| Pattern line (mark on a fill or satin) | adds a crease | line drawn across the rows | no thread, only needle points |

**Fills**

- **IK1** [V, code] Fill methods in our copy: tatami, circular, contour, cross stitch, guided, linear gradient, meander, tartan, legacy. There is no radial fill, no fill with several angles, no fill with two guides and no rough edge for fills. Defaults: rows 0.25 mm, longest stitch 4.0 mm, stagger 4. — `lib/elements/fill_stitch.py`
- **IK2** [V] Guided fill, Copy: shifted copies, which "will produce ovelaps or irregular coverage" depending on the line. Parallel Offset keeps the distance but sharp corners may appear. If a group holds several guides, "only one is effective". One guide can steer several fills of a group. — [Guided Fill](https://inkstitch.org/docs/stitches/guided-fill/)
- **IK3** [V, code] The copies are moved at right angles to the line between the two ends of the guide, or in a direction the user sets (`guided_fill_angle`). Without a usable guide the fill falls back to straight tatami. Pull compensation, gap filling and end row spacing do nothing in guided fill. — `lib/stitches/guided_fill.py`
- **IK4** [V, code] Random stitch length is recommended for closely spaced curved fills, against moiré. — `lib/elements/fill_stitch.py`

**Satin and S-stitch**

- **IK5** [V] At least three rungs are strongly recommended. — [Satin column](https://inkstitch.org/docs/stitches/satin-column/). S-stitch "is a satin column that looks like a curvy fill". — [S-stitch](https://inkstitch.org/docs/stitches/s-stitch/)
- **IK6** [V, code] Threads run **from rail to rail**. Spacing is measured on the longer side, so the short side crowds; there a point that lies closer than 0.25 mm to the last full-length one is pulled in by 15 % of the width (up to 50 % can be set). Satin lays two threads per spacing, S-stitch one. The width of each side can vary at random, separately per side, which makes a feathered edge. Underlay (contour, centre line, zigzag) follows the rails. — `lib/elements/satin_column/`

**Ripple**

- **IK7** [V, code] With two lines, or two rails and rungs, the lines between them are interpolated: the only built-in flow between two guides. Line distance, a density curve (exponent), stagger, a convergence point and clipping can be set. The source says it is meant for light, not dense stitching and that equal distance is not guarded. — `lib/stitches/ripple_stitch.py`

**Underlay and inner lines**

- **IK8** [V] "Underlay in Guided Fill doesn't follow the guide line". — [Guided Fill](https://inkstitch.org/docs/stitches/guided-fill/)
- **IK9** [V, code] A pattern line adds a needle point wherever a row crosses it (or at every n-th crossing); a pattern area takes needle points away but keeps row ends. Works on fills and satins. — `lib/patterns.py`, [Patterns](https://inkstitch.org/docs/stitches/patterns/)

**Sewn examples without outlines**

- **IK10** [V] Hummingbird: "Each feather is a satin guided ripple stitch". One version is sewn with a single thread. — [tutorial](https://inkstitch.org/tutorials/ripple-satin-humming-bird/). In its file I measured 79 ripples: smallest line distance 0.35 mm, stitch 4 mm, stagger 4. Each feather has two halves; each half repeats one S-shaped barb line (median 6.6 mm) along a two-rail guide (about 25 mm). Barbs stand at a median of 28° to the shaft (15–82°), so the halves form a V of about 56°.
- **IK11** [V] Iris petals as simple ripple between two lines: 11–25 lines, stitch 2–2.5 mm, exponent 0.8–2 — [ripple iris](https://inkstitch.org/tutorials/ripple-iris/). Bird with shading by stacked ripple copies in other colours — [ripple bird](https://inkstitch.org/tutorials/ripple-bird/). Crane feathers mainly as satin and E-stitch, spacing 1–2.5 mm — [crane](https://inkstitch.org/tutorials/crane/).

**Known problems (GitHub)**

- **IK12** [V] Gaps in guided fill, "needs room for the copies"; the developers' way round is a satin with longest stitch and random split, or splitting the area — [#3402](https://github.com/inkstitch/inkstitch/issues/3402). Holes in Parallel Offset at strong bends, repaired in May 2026 — [#4306](https://github.com/inkstitch/inkstitch/issues/4306), [#4392](https://github.com/inkstitch/inkstitch/pull/4392). Tiny stitches on curves: tolerance 0.2 and a small smallest stitch; 8 mm is too long for curves — [#4476](https://github.com/inkstitch/inkstitch/issues/4476). Still open: gap filling and pull compensation for guided fill [#4374](https://github.com/inkstitch/inkstitch/issues/4374), gradient in guided fill [#4437](https://github.com/inkstitch/inkstitch/issues/4437). Radial fill: satin with a longest stitch is the nearest thing — [#2155](https://github.com/inkstitch/inkstitch/issues/2155). "Infill with adaptive angle" was closed because S-stitch exists — [#1050](https://github.com/inkstitch/inkstitch/issues/1050).

### Inferences

- **IK-i1 [?] Crowding of Copy, calculated.** The row distance shrinks with the slope of the guide against its chord: density ×1.04 at 15°, ×1.15 at 30°, ×1.41 at 45°, ×2 at 60°. A bow 10 % as high as its chord is harmless (×1.08), 20 % gives ×1.35, 30 % ×2. Keep the steepest place under about 30°, or split the piece.
- **IK-i2 [?] Limit of Parallel Offset.** On the hollow side the rows end in a kink once the distance from the guide reaches its radius. For a 20 mm chord: bow of 2 mm → 26 mm, 4 mm → 14.5 mm, 6 mm → 11 mm. Put the guide on the tightest side of the piece, so that the rows grow outward from it.
- **IK-i3 [?] Rails for a grain along the petal.** Because threads run from rail to rail, the rails are then the base edge and the tip edge, and the rungs are drawn along the petal. Rails on the long sides give a grain across the petal.
- **IK-i4 [?] S-stitch settings.** Spacing 0.25 mm gives the cover of the normal fill (one thread each). The default limit for short stitches is also 0.25 mm, so at this spacing every second row on a slightly shorter side would be shortened. Lower the limit to about 0.15 mm. Use the staggered split method with 3.5–4 mm. To be tested.
- **IK-i5 [?] A base that fits.** Because fill underlay stays straight, give a guided fill its own base as a separate object: a sparse guided fill with a guide at right angles, own underlay off.

### Gaps
- No Ink/Stitch run was made for this note, so nothing here was sewn or simulated by me. IK-i1 to IK-i5 come from reading the source and from geometry.
- No tutorial or issue on hair, waves or smoke with guided fill or S-stitch was found.

## Numbers a program can use

| | Value | For what | From | How sure |
|---|---|---|---|---|
| **NU1** | step 2–6 L* (soft light), 8–28 L* (directed light) | same thread, touching, 60–90° apart | LT9–LT12 | order of size good, five photos from four pages only |
| **NU2** | 60–90° aim, 45° acceptable, 30° gamble, up to 15° = one surface (soft light) | step between two flat pieces that must be seen as two (satin: see NU16) | LT-i2, LT-i3, LT12 | fair; calculated, not tested |
| **NU3** | under 2 L* no, 2–4 faint, from 5 clear, from 8–10 second colour | judging a preview | LT-i4 | weak |
| **NU4** | sheen adds 0.1–0.3 of the brightness of a white surface in directed light, about 0.03 in soft light; across : along the light = 1.6 : 1 for light silk satin | sheen in our preview | LT1, LT9, LT11, LT12 | good for the order, fair for the size |
| **NU5** | Y = D·cos λ + S·exp(−λ²/2β²), λ = arcsin(sin tilt · cos φ) in degrees; D = luminance of the thread colour (0–1), φ = angle of the thread to the light, S 0.1–0.3, β 8–15°; for soft light mix one fifth of this with four fifths of its mean over all φ; L* = 116·Y^(1/3) − 16 | simple preview with a lamp, seen straight on, flat area; satin: LT-i8 | shape from LT15, sizes from LT1, LT9, LT11 | weak; replace after a test plate |
| **NU6** | twice the barb angle (28° → 56°); 360° / number of petals | own step of feathers, leaves, flowers | IK10, LT-i9 | geometry sure, 28° from one file |
| **NU7** | rows visible up to about 0.9 m (0.25 mm) or 1.1 m (0.33 mm) | viewing distance | LT-i7 | fair |
| **NU8** | longest stitch on a curve 4 mm; guide: 3 points, crosses both sides, no crossing | every curved fill | CP1, CP3, CP6, CP8 | good, several manuals agree |
| **NU9** | spacing +20 %, hole about 20 % of the outer diameter | rays, flower centres | CP9 | spacing good (vendors' advice), hole fair (wording unclear) |
| **NU10** | leave out every second row below 0.6 of the wanted distance; inside at least 0.5, outside 0.9–1.1 | fans and turning fills | DF13 | fair, design values of one project |
| **NU11** | satin split at 7 mm; up to 5 short stitches; density point at 0.33 of the width | turning satin | CP14, CP15 | good, vendor's defaults |
| **NU12** | slope of the guide under 30° (density ×1.15) | guided fill, Copy | IK-i1 | geometry sure |
| **NU13** | ripple barbs: distance 0.35 mm or more, stitch 4 mm, stagger 4 | feathers without outline | IK10 | one sewn example |
| **NU14** | smooth over 0.5 mm, fill flat parts from up to 4 mm away; ignore strength below 10 of 100 | direction from a photo | DF1, DF2 | good as starting values |
| **NU15** | expect an error of 12–18° | automatic direction of hair | DF5 | good, photos of real hair |
| **NU16** | mean step between two satins = 0.8–0.95 of that between flat fills at an arch of 5 % of the width, about 0.5 at 10 %, 0.35 at 15 % | judging two touching satins | LT-i8 | weak; calculated, height never measured |

## Ways to compute the direction of a piece, from simple to elaborate

- **WY1 One angle per piece.** Long axis (petal, strand) or a fixed angle to it (barbs). Free pieces are turned until the step to their neighbours is 60° or more.
- **WY2 Two sides as rails.** Split the outline at its two tips or at base and tip, set rungs at equal fractions, at least three. The grain turns with the shape. Sew as satin, S-stitch or ripple. **Best return for the effort.**
- **WY3 Middle line and V.** Midrib or shaft from a drawn line or from the middle axis; two halves with mirrored grain at 28–45° to it.
- **WY4 Drawn inner lines as guides.** Sort each line into border, guide or crease (DF-i2). One guide: shifted copies. Several: blend between neighbours (row t between guide A and B).
- **WY5 Smoothest field from a few sure directions.** Inside one piece, with four rules per place: along the border, across the border, smoothest, fixed (DF16). Then rows at even distance (DF14 or DF15).
- **WY6 Direction from the picture's texture.** Structure tensor or turned filters, weak places filled from sure neighbours, cut at the borders of pieces. Only for photos and painted texture. Mind DF2 and DF3.
- **WY7 Learned features** with borders by depth, as in EmbroiderAnything. Ideas only, its code is not free for business use.

## What Ink/Stitch can sew of it today, and what we would have to generate ourselves

**Today**
- **SW1** Petals, leaf halves, feathers, strands with two clear sides: satin up to 7–10 mm wide, S-stitch with staggered split beyond that. Underlay follows, feathered edge by random width.
- **SW2** Barbs, hair, waves, smoke as a light layer: ripple between two rails or along a satin guide, over a calm base of the same colour.
- **SW3** One wide area with one gentle flow (hill, cloth, calm water, big petal): guided fill, Copy, slope under 30°, stitch up to 4 mm, random length on.
- **SW4** Veins and folds without thread: pattern line on the fill or satin.
- **SW5** Scales, shells, eyes: circular fill round a point that may lie outside.

**To be generated by us**
- **GE1** The choice itself: which line is border, guide or crease; which direction every piece gets; whether the step to each neighbour is enough; which second means is added if it is not.
- **GE2** Rails and rungs from the outline (WY2). This is only drawing work, Ink/Stitch then sews it.
- **GE3** Fills with several angles, with two guides at full density, with rays, or with holes: own rows with rows left out where they crowd (NU10), handed over as manual stitch.
- **GE4** A base that follows the grain (IK-i5) and rough edges on fills (by shaping the outline or the row ends).
- **GE5** A preview with a lamp that can be moved (NU5), so that the program can check each border for three lamp positions instead of guessing.

**Hosts that would have been useful** (blocked in this session or not answering): www.jstage.jst.go.jp, www.cs.cornell.edu, research.cs.cornell.edu, escholarship.org, datarepo.eng.ucsd.edu, graphics.cs.yale.edu, diglib.eg.org, repository.rit.edu, link.springer.com, opg.optica.org, repository.lib.ncsu.edu, www.koreascience.or.kr, tokyo-kasei.repo.nii.ac.jp, soar-ir.repo.nii.ac.jp, www.pref.kyoto.jp, www.pref.yamanashi.jp, search.napstic.cn, www.gutenberg.org, www.amann.com, cgl.uwaterloo.ca, uwspace.uwaterloo.ca, xavierchermain.github.io, geometry-central.net, mrxstitch.com, impressionsmagazine.com, wilcom.com, softwarehelp.mysewnet.com, support.brother.com, www.melco-service.com, www.tajima.com, issuu.com, community.pulsemicro.com, forum.embroideres.com, edutechwiki.unige.ch (error 503).
