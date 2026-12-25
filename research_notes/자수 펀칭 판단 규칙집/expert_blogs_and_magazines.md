# Expert blogs and trade magazines, read page by page: digitizing rules with numbers (전문가 블로그·업계 잡지 정독 노트)

**What this file is.** Unlike the earlier notes in this folder (which were built from search excerpts), the articles below were **fetched and read**: 72 posts enumerated on erichcampbell.com, 42 on Mr X Stitch ("Ghost in the Embroidery Machine"), 61 on Images magazine, 77 on Impressions magazine, 28 (of 305 enumerated) on Lindee G Embroidery. About 100 articles were read in full or near-full; the rest were skimmed with a keyword filter or found to be non-technical (the ledger marks which).

**Tags.**
- **[V]** = I read it on the fetched page. The bracketed key after the tag (e.g. `[MX-underlay]`) is a link to that page; all keys are defined at the bottom of the file and listed in the source ledger.
- **[S]** = search excerpt only (none of my own in this file; used only when referring to earlier notes).
- **[?]** = my inference, arithmetic, or a flag that the source text looks like a misprint.

**Reachability (state of each site on 2026-12-25).**

| Site | Result |
|---|---|
| www.erichcampbell.com | Reachable. `sitemap.xml` redirects to the home page; all 72 posts were enumerated and read through the site's own WordPress REST API. The blog is **thin as a rule source**: most posts are summaries pointing to his Printwear/GRAPHICS PRO articles on hosts that are not reachable. About 18 posts carry real technique. |
| www.mrxstitch.com | Reachable through the REST API on `www.` (the HTML category page redirects to the apex host, which I did not follow). 42 posts in Erich Campbell's column; the richest single source of numbers. Canonical article URLs are `https://mrxstitch.com/<slug>/`. |
| www.images-magazine.com | Reachable (sitemap + REST API). 61 embroidery articles downloaded. Rich: Campbell's column plus UK digitizers (Jamie Hood, Steve Gilbert, Madeira UK, Barudan, Wilcom). |
| impressionsmagazine.com | Article pages, on-site search and REST API reachable; `sitemap.xml` returned the site's own **403** (tried once, not worked around). 540 search hits enumerated, 77 technique articles downloaded. Rich for Campbell 2026, Lee Caroselli-Barnes, Jesse Elliott. Troubleshooting pieces are mostly machine-side and thin for digitizing. |
| lindeegembroidery.com | Reachable (Yoast sitemap, REST API). 305 posts; most are software how-to videos or product posts. Blog text is **thin on numbers** (her detailed rules live in a paid e-book and videos). 28 posts fetched. |
| ignitiondrawing.com | Home/sitemap reachable but **the blog is gone**: `/blog` and `/blog/corners-and-capping` both return 404 and the sitemap lists no blog pages. Not read. Its author (Jesse Elliott) published the same subjects in Impressions; those were read instead. |
| forum.embroideres.com | **Refused**: `sitemap.php` 403 and the one article URL tried returned a Cloudflare "Attention Required" 403. Not read; not worked around. |
| www.t-shirtforums.com | **Refused**: thread URL returned HTTP 202 with a proof-of-work bot challenge. Not read; not worked around. |

Authors, so disagreements can be attributed: **EC** = Erich Campbell (US commercial digitizer); **LCB** = Lee Caroselli-Barnes (Balboa Threadworks); **JE** = Jesse Elliott (Artwork Source / Ignition Drawing, Wilcom user); **JH** = Jamie Hood (David Sharp, UK); **SG** = Steve Gilbert (YES Ltd, UK); **AW** = Alice Wolf (Madeira USA); **DJ** = Deborah Jones; **JF** = Jeff Fuller; **DC** = Daniel Ceniceros; **LG** = Lindee Goodall.

Units: density is written as **spacing in mm** between stitch lines (smaller = denser). 1 "point" = 0.1 mm [V] [MX-density].

---

## 1. Planning and mapping before the first stitch

**Takeaway:** the experts plan by listing obstacles and opportunities, cutting the job into "sub-designs" that finish locally, and deciding size/fabric/garment first because every number depends on them.

- The fixed process EC teaches: **Analysis → obstacles and opportunities → solutions → parsing into workable pieces in sequence → execution → slow replay and revision → stitch and evaluate → repeat.** [V] [IM-daunting] [V] [EC-jackets] [V] [MX-demystified]
- Analysis questions: how many colours; could part be appliqué; where should the design and each element start and finish; what must be altered or removed. [V] [MX-demystified]
- Standard obstacle list: difficult gradients, overly dense detail, small elements, elements likely to distort, thin outlines needing tight registration. Standard opportunity list: simplify or appliqué large flat areas, symmetry/repeats (digitize once, mirror, then regroup colours and add connecting stitches), small text upscaled or dropped, details hinted rather than drawn. [V] [MX-demystified] [V] [IM-daunting]
- Three facts that must be known before digitizing: **finished size, fabric (weight, stretch, pile, texture, thread/garment contrast), garment type and construction.** Without them the digitizer produces a "universal" file that is heavier and has more stitches. Thread and needle dimensions dictate density, minimum/maximum stitch length and minimum distance between elements. [V] [EC-3things] [V] [IM-talk]
- The old "universal target" was a medium-weight cotton piqué polo; EC says this is no longer a good default for polyester performancewear. [V] [IM-talk]
- Define the simplification rule *before* starting when shrinking detailed art. Worked example: an engraving-style design was shrunk by "eliminating every other shading line" so darkness and density stayed right. [V] [IM-daunting]
- Print the art at 1:1 and keep it beside the monitor; zoomed-in views destroy the sense of scale (said for micro lettering, applies generally). [V] [IMP-micro]
- Sketch inside the software with "sacrificial" straight stitches in a contrasting colour to map structure and stitch direction, then delete them. [V] [MX-dimension]
- JE: map stitch direction first, using one rule — "vertical stitches look higher and horizontal stitches look flat" — plus depth order (background to foreground). [V] [IMP-animals]
- Have a consistent "philosophy": one fill pattern/angle family per kind of object (mountains vs. the object next to them). [V] [IMP-land]
- Conversion is not tracing: a vector file of 5 objects became 15 layered stitch objects plus 12 border objects plus travel runs. "This isn't 'conversion'." [V] [MX-prep]
- Judging rubric used in contests, useful as a planning checklist: fit to purpose, difficulty, placement, visual impact, and production-friendliness of the file (excess density → ripples/ridges, unnecessary colour changes, thread breaks); judges also "judge with our hands" — stiff and scratchy loses. [V] [EC-contests]

**Gap:** none of the reachable pages gives a quantified planning checklist (e.g. "object count per cm²"); the planning rules are procedural.

## 2. Splitting artwork into objects and layers

- Split along **real structures**, not along colour patches: person → arms/hands, torso, legs, head; vehicle → panels, bumpers, mirrors, wheels; tree → leaf masses, branches, trunk; animal → pelts, ears, eyes, paws, haunches, snout. [V] [MX-dimension] [V] [EC-dimension]
- Sequence in real depth, furthest object first ("pole before flag"), and include true over/under at knot-work junctions "even if one must sometimes torture the order". When an object is behind another, digitize it "minus the elements that will not show at all". [V] [MX-dimension] [V] [MX-trivial]
- Break one large fill into several fill objects with different angles on real break lines (car bonnet at a shallower angle than the wings; a horse's head and neck as several planes). [V] [MX-dimension]
- Split one soft element (drapery, a mane) into many satin objects with varying angles instead of one flat fill; vintage military patches are "nearly no fill, all turning satins layered and overlapped". [V] [EC-postcards] [V] [EC-vietnam]
- Landscape depth by parts: treat one cloud or one mountain range as several overlapping parts, each with its own direction or pattern. [V] [IMP-land]
- Faces are the exception: JE says **do not** split a face into planes with different fill types/directions unless the design is large and you are expert, because the parts stop reading as one unit. [V] [IMP-people]
- Leave room in early layers: "there are spaces made in underlying layers for top stitching wherever possible"; leave open room in initial layers for details, outlines and shading that will sit on top. [V] [EC-tech] [V] [MX-density]
- But do not over-cut: see section 8 (knock-outs under small details make things worse).
- Large multi-hoop designs: digitize as one master, then split at places that are easy to hide (layer edges, overlaps) and split by whole shapes, not through shapes; automatic split tools leave visible join lines. [V] [IM-splitting]

## 3. Stitch types: when to use which, and their size limits

**Run stitch**
- Long run stitches look shinier and smoother; short ones look pebbly and tight. Software shortens stitches automatically to track tight curves. [V] [MX-onlystitch]
- One run pass reads as a line about 0.4 mm thick; two passes about 0.8 mm. In line-art, pass each path exactly as many times as the line weight needs. [V] [MX-pathing]
- A longer stitch pulls in more; shorten run stitches in detail areas for control. [V] [IMP-pushpull15]
- Underlay run stitches must be short on curves so they do not poke out: "All stitches are straight." Small-text centre-run underlay about 1 mm stitch length. [V] [IMP-settings] [V] [IMP-caplet]
- Bean stitch = each stitch repeated an odd number of times (3/5/7) on the same penetrations; it gives a thick hand-sewn line and differs from a multiple-pass run, whose penetrations do not align. [V] [MX-bean] [V] [IM-artisan]

**Satin (column) stitch**
- Minimum reliable width with 40 wt thread: **about 1 mm** (EC, SG, JF all say 1 mm). Minimum gap between satins, or hole enclosed by satin: **0.8–1 mm**. [V] [IM-abc] [V] [IM-font] [V] [IMP-caplet]
- Maximum: use satin for "anything that's less than about a centimeter across"; machines "won't execute them over 12mm in width without slowing"; long satin stitches are loose, loopy and snag. Another practitioner (Medcraft, quoted) says satin lettering "should never go wider than 8mm". [V] [MX-onlystitch] [V] [IMP-outer]
- Wide column → use auto-split/random-split satin or layered satins; on thin materials or workwear use a split satin with a short maximum stitch length because long stitches carry more tension and snag. [V] [MX-dimension] [V] [IM-puckering] [V] [IM-tough]
- Satin suits roughly cylindrical things (arms, fingers, bridge of a nose, branches, pipes, single feathers). [V] [EC-dimension] [V] [MX-dimension]
- Satin looks loftier than fill; use that deliberately (noses of animals, cumulus clouds). [V] [IMP-land] [V] [IMP-animals]

**Fill (tatami)**
- Use for large flat expanses; flat and less shiny. JE: do not use fill on shapes narrower than about 5 mm — use satin there. [V] [MX-onlystitch] [V] [IMP-land]
- The standard "invisible" logo fill: 3 mm stitch length, each row offset by one third (1 mm), fourth row repeats the first — you see colour, not pattern. [V] [IM-textured] Wilcom default tatami: 4 mm length, offset fractions A 0.25 / B 0.25, random 0. [V] [IMP-animals]
- Longer fill stitches give more gloss but pull in more. [V] [IMP-pushpull15] Lengthening the fill stitch slightly on large areas gives a loftier, softer look. [V] [IMP-settings]
- "Fill stitched lettering with a short satin border is a lot tougher than an equivalent satin-stitched version" — the durable choice for bags and workwear. [V] [EC-bags] [V] [IM-tough]
- Over-reliance on single-angle flat fills produces flat, lifeless work; consider interlocked satins, curved fills, or random stitch length first. [V] [EC-postcards] [V] [MX-onlystitch]
- Surface quality: rough surfaces → random-length or layered stitches; shiny surfaces → longer, more regular stitches. [V] [EC-dimension]

## 4. Stitch angles

- **Default fill angle (EC, 2026):** nearly horizontal is the most common, because vertical fills fall into the vertical ribs of knits and the vertical seams of caps, causing show-through and warping. But a perfectly horizontal fill under a satin outline on a flat-topped or flat-bottomed shape gets its rows pulled apart by the satin (show-through), and 45° distorts shape because fabric stretches on the bias. "An angle as little as 15 to 20 degrees off the horizontal is generally enough." [V] [IMP-dis1]
- AW (Madeira USA): on performancewear avoid "too much density, a 45-degree stitch angle and high stitch count; any of these three factors can cause puckering". [V] [IMP-perf] [V] [IM-performance]
- LCB: place fills horizontally, "because the grain of most fabrics runs vertically; a horizontal angle will result in the best color with the fewest number of stitches". [V] [IMP-thin]
- EC on jersey tees: avoid vertical fills and fine vertical lines; a horizontal fill at the same half density looks loftier, more solid and cleaner-edged than a vertical one. [V] [IM-tee]
- Do not let stitch angles pull or push in the fabric's weakest (stretchiest) dimension; if the fill direction equals the fabric's primary stretch direction, change the direction. [V] [MX-puckering] [V] [IMP-settings]
- **Depth by angle (JE):** "vertical stitches have more loft than horizontal stitches." Background (sky, water, ground, distant mountains) near horizontal; "the closer the stitch is to the foreground, the more vertical it should be"; bushes 45°–90°. Water and ground stay flat even in the foreground; do not curve the angle on a river (curving adds loft). [V] [IMP-land] [V] [IMP-trees]
- Two faces of one mountain get opposite angles so neither looks in front; snowcaps take a similar angle to the mountain so they belong to it. [V] [IMP-land]
- Face fill about 45°, neck more horizontal so it recedes. [V] [IMP-people] (Compare the two warnings against 45° above — the face rule is an artistic choice on a small area, the warnings are about fabric distortion on large fills. [?])
- **Same angle sinks, different angle stands up.** Stitches laid over a fill in the same direction sink in and blend; "changing that angle even slightly will cause that layer to stand up". Use the same angle for blends and shading, a different angle for detail that must show (leaf veins, feather tips). [V] [IMP-blending] [V] [IMP-shading] [V] [IMP-pushpull15]
- A background fill run at a slight angle to the posts of letters lets the letters sit on top without extra underlay. [V] [IMP-fonts]
- Underlay angle: tatami underlay perpendicular (or at least opposed) to the top fill; mesh underlay = two layers each at 45° to the top fill's angle, i.e. 45° and 135° from it. [V] [MX-underlay] [V] [IMP-dis2]
- Satin angle should be about perpendicular to the column edges; in tiny letters angle the stitches slightly to get a longer throw rather than exactly 90° (prevents bunching). [V] [MX-foam] [V] [IMP-micro]
- Adjacent similar objects (feathers, pixels) should differ in angle: vary slightly feather to feather; pixel-art blocks alternate horizontal/vertical, 90° off every neighbour. [V] [IMP-animals] [V] [MX-pixel]
- Leaves: two halves with opposite angles (herringbone), overlapping slightly at the midrib. [V] [IMP-trees]

## 5. Underlay

**Functions:** attach fabric to stabilizer; give coverage; lift top stitching above texture or earlier stitching; hold the edge contour. "No predictor [is] more telling of how a piece will run than underlay." [V] [MX-underlay] [V] [LG-underlay]

**Types and when**

| Type | What it is | Use |
|---|---|---|
| Centre run (centre walk) | one or more run passes down the middle | very small/narrow columns and small text [V] [MX-underlay] [V] [LG-underlay] [V] [IMP-caplet] |
| Edge run (edge walk, contour) | run just inside each edge, a "rail" | holds a crisp edge, cures saw-toothed satin edges (especially outside of curves) and narrow-pulling columns [V] [MX-underlay] [V] [IMP-dis2] |
| Zigzag | widely spaced long stitches at a different angle from the top | lift for wider columns [V] [MX-underlay] |
| Double zigzag | two opposing zigzag passes | plush/lofty fabrics, piqué; loft for cap lettering [V] [IMP-settings] [V] [IMP-difficult] [V] [IMP-caplet] |
| "German" = edge walk + double zigzag | "planks over rails" | big free-standing satin elements on towels/fleece, satin patch borders [V] [EC-texture] [V] [EC-patches] |
| Tatami underlay | open fill under a fill | standard under fills [V] [MX-underlay] |
| Mesh / lattice / double tatami | two open fills crossing | unstable or textured fabric; lets top density drop [V] [MX-underlay] [V] [IMP-dis2] |
| Starburst / snowflake | run stitches from the centre out to the edges and back, before the design | stretchy performance fabric, large coverage [V] [MX-underlay] [V] [IM-puckering] |

**Numbers**
- Fill underlay recipe (EC 2026): inset at least **0.40 mm** from the edge; spacing **3.00–4.00 mm**; stitch length **3.00–4.00 mm**; angle perpendicular to the top fill. Mesh: the same twice, at 45° and 135° from the object's stitch angle. [V] [IMP-dis2]
- LG: typical underlay spacing "between 2 and 4 mm". [V] [LG-density]
- Properly structured underlay lets top density be reduced "sometimes up to 10%"; in one sample a mesh underlay allowed **25 % less top density** with less puckering. [V] [MX-underlay] [V] [MX-puckering]
- Micro lettering (DC): zigzag underlay at roughly **50 % of the top density**, then a light-to-moderate satin: "strong on the bottom, lighter on the top". [V] [IMP-micro]
- Cap lettering stack (JF): manual centre run (which also fixes the tie-in point) → contour/edge run → zigzag or double zigzag. [V] [IMP-caplet]
- Edge walk helps hold straight edges on lettering ½ inch (12.7 mm) or taller, combined with zigzag or double zigzag. [V] [IMP-settings]
- Sweatshirt fleece: underlay "almost doubled"; double zigzag under wider satins, double-layer tatami under fills. Polar fleece: double the normal satin underlay, and "edge run is less necessary". [V] [IMP-difficult]

**Rules**
- Fix sparse coverage, sinking letters and fibres poking through with underlay, not with density. [V] [MX-underlay] [V] [IMP-dis2] [V] [LG-density]
- Too dense and stiff? Lighten the top layer and increase the underlay to keep the same coverage with fewer stitches. [V] [IMP-settings]
- Escaped underlay (edge run showing like a misplaced outline): if the satin sewed thinner than intended, raise the **automatic** pull compensation; otherwise increase the underlay inset. Do not delete the edge run. Also reduce underlay stitch length so it hugs curves. [V] [IMP-dis2] [V] [IMP-settings]
- Underlay position is relative to the drawn shape edge; pull compensation pushes the top stitching outward away from it. So on fleece, when columns sew too thin, widen the *shape* as well as the compensation, or the underlay ends up too far inside to do its job. [V] [IMP-difficult]
- Edge-run position controls the final column profile: stitches pull in against the underlay and take its form. Narrow, centred underlay → rounded column; underlay near the edges → flat, glossy column; for a wide glossy letter add a tatami underlay as a second layer. [V] [IMP-pushpull15] [V] [IMP-fonts]
- Fur and natural textures: **no** edge-run underlay — an uneven edge is wanted; cheetah spots were digitized with no underlay at all. [V] [IMP-animals]
- Shading/highlight layers on top of a base: no underlay. [V] [IM-portraits] [V] [IMP-outer]
- Run-only designs (redwork, quilting) take no underlay (it could not be hidden); use a basting box instead. Avoid underlay on materials that perforate (leather, unbacked vinyl, paper). [V] [LG-underlay]
- "The best, most carefully structured underlay is often manually digitized": start at the element's first stitch point, plot out and back, and return to where the top stitching begins. [V] [MX-4skills]
- Underlay that looks random or scribbled is a sign of a poor file. [V] [LG-underlay]
- Auto underlay does not adapt to tapering mitred corners — you get double underlay in the corner; hand-build wide corners. [V] [IMP-corners]

**Disagreements:** small lettering — LCB says **no underlay** and no walking through the letter (it adds density and distorts); DC says zigzag underlay at 50 %; AW and JF say centre walk or edge walk. Foam — see section 18.

## 6. Density

- With 40 wt thread, **0.4 mm spacing is full coverage and should be treated as the densest setting**: "for almost all standard embroidery your density should be at .4mm or less (meaning further apart)"; "40wt thread should rarely have a density higher than 0.40 mm"; even in blended areas a good design "never goes tighter than .4mm". [V] [MX-density] [V] [IMP-dis2] [V] [EC-tech]
- LG: "a reasonably average value for density is .4 to .45"; 0.8 is "a nice value for shading layers or lighter backgrounds like skies"; 0.2 "should probably never be used". [V] [LG-density]
- (Flag: the Mr X Stitch density article once gives the thread thickness as ".2mm" and elsewhere as 0.4 mm; the 0.4 figure is the one its arithmetic uses. [?])
- How to measure density in an existing file: satin — at the edge, from one point where two stitches meet to the next; fill — from the centre of one row, skip the next, end on the third. [V] [MX-4skills] [V] [EC-giants]
- **2D vs 3D density (EC 2026).** Row spacing is "2D density"; the number and closeness of needle penetrations is "3D density". Knots and thread breaks come more often from tight clusters of penetrations than from stacked layers. "A single layer of satin stitches over a fully filled area is rarely problematic. However, even a small number of tiny stitches in a detail-packed 2.00 mm diameter area can become overly dense." [V] [IMP-dis2]
- Four things make a design too dense: short stitches, closely spaced rows, multiple layers, thread weight. [V] [LG-dense]
- Symptoms of too much density: stiff "bullet-proof" feel, rippling, threads rolling off each other, thread and needle breaks, **cupping/dishing** — the patch curls like a "taco" along the main fill angle, which means too much density in one angle; the fix is lower top density, fewer same-angle shading layers, and underlay. [V] [MX-density] [V] [IMP-dis2] [V] [LG-pucker]
- "Wobbly" letter posts mean too many stitches in the column — lighten the density. [V] [IMP-small] [V] [IMP-fonts]
- The narrower the column, the lighter the density (LCB and LG agree); at very small column sizes LCB runs 0.80 mm where the default is 0.40 mm. [V] [IMP-monograms] [V] [LG-density]
- Target the *least* density at the *longest* stitch length that still covers. [V] [LG-swatch]
- Low thread/fabric contrast allows much lighter work: tone-on-tone about 35–40 % lighter than full coverage, in one example about half the stitch count; white on black shows every flaw. Dark garments allow lighter densities. [V] [IM-tee] [V] [MX-puckering] [V] [IMP-outer]
- Thread weight changes the number: 60 wt is about 25 % thinner → about 25 % more density (and letters can be 25 % smaller); 30 wt → about one third less density; 12 wt covers at about 0.9 mm. Metallic: 0.38 mm tatami, 0.35 mm satin (JH's shop). [V] [MX-threads] [V] [IM-artisan] [V] [IM-negative]
- Fabric adjustments from JE: piqué — raise density "only slightly"; sweatshirt fleece — +10–15 %; "don't just try increasing your density, instead, increase your underlay and pull compensation". [V] [IMP-difficult]
- Thin fabrics (LCB): cut lettering density until the object has **75 % of its original stitch count**. [V] [IMP-thin]
- Light cloud / background fills: about half normal density. [V] [IMP-land]
- Detail lines: two run courses less than about **0.50 mm** apart read as a solid; doubled lines need **≥0.80 mm** between them to stay separate. [V] [IMP-dis2]
- Calibrate by sewing swatch grids (25 mm squares, density × stitch length, then × underlay × thread colour × fabric): EC found an 18 % stitch-count difference between settings with the same visual coverage. [V] [LG-swatch] [V] [EC-prod] [V] [IM-efficiency]

**Disagreement — single full-density layer vs. LCB's layered fill.** LCB builds every fill from **three layers at one third density, same angle** (about 300–500 stitches per square inch per layer, stitch length about 3.5 mm, an edge run under the second layer, alternating start/end), claiming no push/pull and no compensation needed. EC and others use one layer at ≤0.4 mm with structural underlay plus measured compensation. Both are [V]; nobody on these sites tests one against the other. [V] [IMP-pushpull13] [V] [IMP-thin]

## 7. Pull and push compensation

- **Pull** = a stitch shortens along its length, so columns and fills sew narrower along the stitch direction. On fairly stable fabric a satin thins by **0.17–0.25 mm**; fills pull too, less. [V] [MX-pull] [V] [IMP-dis1]
- **Push** = closely packed stitches spread toward the open ends of the column / perpendicular to the stitch angle: **0.13–0.20 mm** for a full-density 40 wt column. [V] [MX-push] [V] [IMP-dis1]
- "Stitches push out on their open ends and pull in along the sides where stitch direction reverses." [V] [LG-shrink]
- Compensate pull by drawing wider along the stitch angle; compensate push by stopping short. A satin or fill "should end at least 0.17 to 0.20 mm before the border in the angle of push". [V] [IMP-dis1]
- **Measure-and-move rule:** whatever the sample is off by, move by that much. "If you see a half millimeter of gap in your initial sample, you know you need at least that much compensation"; if the fill overshoots a run outline by 0.50 mm, pull its end back 0.50 mm. [V] [MX-pull] [V] [IMP-dis1] [V] [MX-4skills]
- A circle must be drawn as a slight oval: wider along the stitch angle, shorter across it. [V] [MX-push] [V] [IMP-dis1]
- On unstable fabric "some elements will be overlapped almost 100% with the width of their borders". [V] [MX-pull]
- Letter example: the vertical "I" must be drawn shorter (it grows by push) while the "E" is drawn taller/wider (its bars thin by pull); horizontals and verticals must "meet in the middle" at the baseline. [V] [MX-push] [V] [IM-abc]
- "Perfect alignment digitally results in poor alignment on the machine"; good files show "odd uneven bits, gaps, and weird angles" on screen. LG's test for a stock file: if run outlines sit exactly on the fill edges on screen, "don't even sew it out" — it has not been compensated. [V] [MX-truths] [V] [LG-outlines2]
- Two kinds of software compensation (DJ): **absolute/fixed** (same amount everywhere) and **percentage/proportional**. She prefers proportional for lettering (keeps script tapers), "about 15% does the trick" on small lettering; fixed for getting fills to meet outlines on stretchy fabric. [V] [IMP-settings]
- Pixel-art worked example: a 2.5 mm pixel is drawn about 2.1 × 2.8 mm (0.17–0.25 mm added per side along the stitch, trimmed across it); more compensation where a later pixel will cover the edge, less where all four neighbours are already sewn. [V] [MX-pixel]
- Performancewear lettering (AW): thicken columns by 10–15 % and shorten column ends by the same amount. [V] [IMP-perf]
- Sweatshirt fleece: pull compensation about **0.22–0.26 mm**. [V] [IMP-difficult]
- Caps and knits: increase pull compensation. [V] [IM-capsmadeira] [V] [IM-knits]
- Thin fabrics, letters under 0.22 inch (5.6 mm): delete underlay and **widen the column by 40 %** while lightening density (LCB). [V] [IMP-thin]
- Pull scales with stitch length: wider columns pull and push more; LCB's remedy is to lighten density so the stitches have room, rather than adding underlay. [V] [IMP-pushpull15]
- No single compensation works on every material: "digitizing is good if it performs as expected on the materials for which it was intended". A design tuned for stable fabric gaps on a lofty sweatshirt and must be re-compensated. [V] [IMP-dis1] [V] [MX-push]

## 8. Overlaps and knock-outs

- Default: larger areas "typically have a 'void' under the upper layer and only overlap along the edges to avoid unsightly gaps". [V] [LG-dense]
- But do not cut holes under small details. EC: "'Cookie cutter' removal of fill stitching under small, overlying areas ... can also lead to aligned edges of fill with areas of extreme 3D density at the same time they increase the number of traveling stitches"; a single satin layer over a full fill is rarely a problem. [V] [IMP-dis2]
- Never stack full-density elements (bullet-proof result, breaks); top layers over a base should be light. [V] [MX-density]
- Portraits (JH): on a large design cut holes in the skin fill for eyes and mouth "to prevent bulk"; a small chest-size face may not need it. [V] [IM-portraits]
- Border gap showing between fill and outline → extend the underlying element deeper under the border and/or add pull compensation. [V] [IMP-dis1]
- Thread-only patches on film/vinyl: overlaps must be "deep enough to prevent two elements from separating and making perforations", and the dense border runs last. [V] [MX-plastic]
- Adjacent satin teeth are each a separate satin and "overlapped slightly" because each pulls narrower. [V] [IM-portraits]
- Multi-layer blends: "use a little overlap to ensure the stitches don't pull apart". [V] [IM-fire]
- Lettering cut out of a patterned background: leave a 2.5 mm offset gap around the letters (Wilcom example). [V] [IM-amazing]
- Negative-space design (garment shows through as a colour) halves the work: 66,938 stitches / 19 trims / 115 min against 128,861 / 38 / 210 min for the filled version. The open letter must be bordered so it looks deliberate, and the gap must be wide enough or the material can split. [V] [IM-negative]
- Fill bordered by satin over foam: do not align the fill angle exactly with the border's stitch direction — tilt about 10–12°, or feather the inside of the border by 0.2–0.4 mm. [V] [IMP-foam26]

## 9. Complex satin: corners, junctions, splitting, overlapping

**Takeaway:** every author treats a complex satin shape as several strokes that are sequenced and overlapped, never as one outline that is filled. The choice at each corner/junction is among cap, overlap, and mitre, and it depends on size.

- **Think in strokes.** A letter or complex shape is drawn as a calligrapher would: separate strokes, each with its own angle, sequenced and overlapped. You cannot draw the outer edge and the counters and fill between them. Auto-digitized shapes show inconsistent angles, odd splitting at joints and no compensated overlap, so they gap. [V] [IM-abc]
- **Three corner/junction constructions (EC):**
  - **Cap** — a separate single satin object covering the place where two strokes meet. Best for small lettering; at large sizes its stitches get too long. [V] [IM-abc]
  - **Overlapped corner** — one stroke runs through, the other butts over it. Works small and large but builds density. [V] [IM-abc]
  - **Mitred corner** — both strokes taper to the corner. Sharpest point and least density; at extremely small sizes the point stitches become too small (they get filtered out). [V] [IM-abc]
- **JE's version, with thresholds:** thin borders (about **1.5 mm wide and smaller**) with obtuse corners (octagon) can simply be stitched corner to corner; better, add perpendicular angle lines near each corner so the border does not look bowed and the zone of widened spacing is limited; **acute corners (star points) require this**. For mitres, set the overlap larger on sweats and knits than on nylon or twill. For wide columns, hand-build the corner: keep the stitches perpendicular and end "just a stitch or two away from the corner" — it "will fill up the corner when sewn". Capping = two lines meeting as one solid section at the outer corner, with a partial split stitch to soften the change; "perfect for stitching a small capital A". [V] [IMP-corners]
- Why corners misbehave: at a corner the spacing widens toward the outer edge (more so the thicker the line), and pull compensation follows the stitch angle so the corner looks shorter. [V] [IMP-corners]
- **Inside curves and corners:** too many penetrations crowd the inner edge → needle cutting and breaks. Use the short-stitch function (a ratio of stitches stops short of the inside edge) or, better at high density, make the angle transition gradual and space out the inner points. [V] [IMP-settings] [V] [MX-foam] [V] [IMP-foam26]
- Avoid stitch angles that become too oblique to the column edge — they look loose and loopy. [V] [IMP-foam26]
- **Junctions where one satin crosses or meets another:** sequence real over/under (knot-work); where a later column must exit mid-way along an earlier one, bridge the meeting area (in foam work with a low-density "plank"; see section 18). [V] [MX-trivial] [V] [MX-foam]
- **When to split or replace a satin:**
  - wider than about 8–12 mm → split satin, layered satins, or fill; [V] [MX-onlystitch] [V] [IMP-outer]
  - on thin material → split satin, because long stitches carry more tension; [V] [IM-puckering]
  - where wide satins pinch the fabric at the specified size → "satin-edged fill" (fill body plus thin satin edge); [V] [IM-puckering]
  - for abrasion resistance → fill with a short stitch length plus thin tight satin edge for large text, split satin with a short maximum length for smaller text and thick borders; under both, dense structural underlay (edge walk plus one or two zigzag passes) so the extra penetrations do not show the ground. [V] [IM-tough]
  - for a serif on large text → a separate satin column perpendicular to the stroke, each at least about 1 mm thick; for small glyphs an integral flare. [V] [IM-abc]
- **Rows of interlocked or overlapped satins** are a legitimate fill for volume (vintage patch style), but "areas filled with overlapped satins will tend to have" a rippled texture — choose it when texture is wanted, fill when flatness is wanted. [V] [EC-postcards] [V] [MX-onlystitch]
- Overlapping satin feathers: a feather that is on top is never digitized first; 1 mm feathers overlapped by 1.5 mm satins are too many stitches — reduce the feather count instead. [V] [IMP-animals]
- Satin over fill in the same direction sinks and almost disappears; LCB uses this on purpose (a run under one side of a column only, the other side left to sink, to make a fine dark tip on a breast feather). [V] [IMP-pushpull15]
- Outline around satin lettering on caps: finish each letter with its outline before the next; around 3D-foam text sew the outline **first**. [V] [IMP-caplet]
- Split a long closed satin outline (e.g. around a large rectangle on a cap) into four parts so the fabric cannot move between the outline and its own underlay. [V] [IMP-lids]

**Gap:** no reachable page gives numeric corner thresholds (e.g. "mitre below N degrees") beyond JE's 1.5 mm width rule; the angle setting is left to the software's "smart corners" dialog.

## 10. Pathing, travel runs, trims, tie stitches, colour order

- Pathing = sequence + the start and end point of every element + the small hidden travel runs that join same-colour elements without a trim. [V] [MX-pathing]
- **The governing rule:** "Only jump, trim, or change colors when maintaining registration or properly layering elements requires it." [V] [EC-tech]
- **Pencil test:** print the design and colour each thread colour without lifting the pencil; every lift is a trim. Rules of the exercise: hide travel under later elements; mark unavoidable jumps; large areas first but back to front; a fill before its border; each colour as few times as possible. [V] [MX-pathing] [V] [EC-prod] [V] [LG-jumps]
- **Fabric wave / tablecloth rule:** stitching pushes a wave of loose fabric ahead of it — "loose material gathers in front of the apparent direction of the needle". Stitching toward an already-sewn element traps a ripple. So start near the centre and work outward, and "never stitch toward previously stitched areas", even at the price of extra travel or jumps: "the added stability is more than worth the lost efficiency". [V] [MX-pathing] [V] [IM-puckering] [V] [MX-puckering] [V] [IMP-dis2]
- **Colour order is second to registration.** "Sometimes you need to change colors and stay in one area of a design to avoid problems with registration." Complete an outline-over-fill area as a local **sub-design**, even if a colour must be revisited, because registration is lost "the longer and physically further away you stitch in the design between fill and outline, especially on unstable materials". LG: "Experienced digitizers will optimize a design first for precise placement and second for color change efficiency"; outlines sewn soon after the area they encircle register better than outlines sewn at the end. [V] [MX-pathing] [V] [MX-demystified] [V] [IM-daunting] [V] [LG-outlines2] [V] [LG-outlines1]
- Reasons a professional repeats a colour: layering (background to foreground), registration, flexibility. Automatic colour sorting removed 33 colour changes from one 42,937-stitch block but would have ruined outline registration. [V] [LG-dragon] [V] [LG-colorsort]
- Caps: sequence from bottom centre, up and out; letters from the centre seam outward; each shape with its own outline (shape 1 / outline 1, shape 2 / outline 2). [V] [EC-3things] [V] [IMP-caplet] [V] [IMP-lids]
- Large designs: re-sequence or split colour stops so an area completes all its colours before the machine moves on. [V] [IMP-dis2]
- "Back it up, then stack it up": after digitizing, save a copy, group same-colour objects into one "tour", then re-check layering and whether any travel stitch became exposed. [V] [IM-efficiency] [V] [EC-prod]
- Travel under what comes later: digitize small top-looking details earlier and connect them with a run that the later fill covers (ladybird spots on a design under 2 inches). If the detail must truly sit on top, accept the jumps. Short jumps of about a normal stitch length do not trigger trimmers. [V] [LG-jumps]
- Keep small letters close enough that a small connecting stitch is not noticed, and path each letter as it is written, leaving at the point nearest the next letter. [V] [IMP-details]
- Fur: keep jumps between spots in the direction the fill lies so they can stay untrimmed. [V] [IMP-animals]
- Symmetry: match start and end points of adjacent objects; in a mirrored design re-sequence and add connectors after mirroring. [V] [IM-daunting] [V] [MX-pixel]
- Trim cost: a jump-and-trim cycle takes about 10 seconds; trims are also the most likely place for a thread break or the tail pulling out of the needle; "the first/last few stitches of a colour change are where things go wrong". [V] [IM-efficiency] [V] [MX-pathing] (The article says a connector "of 17 or fewer stitches" beats a trim at 1,000 spm; 10 s at 1,000 spm is about 167 stitches, so "17" looks like a misprint or a deliberately cautious figure. [?])
- Redwork: one start = finish point, no segment sewn more than twice; one worked example went from 93 trims to 1. LG prefers a bean stitch because doubled runs often do not land on themselves; a bean must start and end at opposite ends of the path, otherwise single run out and bean back. [V] [IM-redwork] [V] [LG-redwork]
- Tie stitches: control where a letter starts by digitizing the tie-in manually with the centre-run underlay; satin columns unravel until they reach a short stitch or lock, so lock every column on workwear; do not set the small-stitch filter above its default or lock stitches get deleted. [V] [IMP-caplet] [V] [IM-tough] [V] [IMP-settings]
- Foam: do not use "closest join" — travel runs through the middle of a foam column cut it. [V] [IMP-faux]
- Slow replay after every edit: look for unneeded jumps/trims/colour changes, copy-paste duplicates, missing ties, and bad start/stop points. [V] [IMP-dis1] [V] [IM-daunting]

## 11. Lettering and small text

**Size limits**
- Smallest reliable satin letter with 40 wt: about **5 mm** tall, because the thinnest reliable satin is about 1 mm and the smallest gap 0.8–1 mm (a capital E is five rows of satin and gap). Three independent authors give the same figure. [V] [IM-abc] [V] [IM-font] [V] [IMP-caplet]
- Counters and apertures smaller than **0.80–1.00 mm** (about 1 mm²) close up or cut eyelets in the garment. [V] [IMP-dis2] [V] [MX-4skills]
- 60 wt thread with a 65/9 needle lets letters be about 25 % smaller; 75 wt takes a 60/8 needle (use 70/10 on caps). [V] [IMP-small] [V] [IMP-details] [V] [MX-threads]
- The very smallest letters are made of running stitch, never passing any part more than twice. [V] [IMP-small]
- Font choice for small sizes: bold block faces with little stroke variation; avoid script and roman serif; drop serifs; simplify curves. [V] [IM-font] [V] [IMP-details]

**Shape edits for small letters**
- "A": lower the crossbar; on a small A replace the satin crossbar with 2–4 passes of manual stitch (about 0.80 mm bar instead of the usual 1.00–1.20 mm satin). P/R: drop the lower half of the bowl or widen it. e/a/g: make room, remove end stitches. Round letters may be drawn slightly taller. [V] [IMP-dis2]
- LCB's small-letter font differs from a scaled-down normal font in these ways: wider columns, lighter density, opened counters, dropped crossbars, exaggerated (extended) corners, "O" sitting below the baseline (it pulls up), no centre-line underlay, no travel run through the letter, each letter started on its right-hand side to minimise travel. [V] [IMP-small]
- "The smaller the letter, the wider your column and the lighter the density" — in a tiny column the two rows of needle holes land almost on top of each other, leaving no fabric to hold the stitch. [V] [IMP-small] [V] [IMP-monograms]
- Quick fix for a keyboard font: shorten the letter height (which widens the columns relatively) and lighten density. [V] [IMP-small]
- Minimise changes of stitch direction inside a small letter; bulges appear where direction changes. Use fonts made for small sizes below ½ inch. [V] [IMP-micro] [V] [IMP-settings]

**Structure**
- Split letters into strokes, stroke order as handwritten; script letters in writing order. [V] [IM-abc] [V] [MX-dimension] [V] [IMP-details]
- Baseline optics: round letters overshoot baseline and cap height; base of "L" sits below the baseline on screen to allow for pull. [V] [IM-abc] [V] [MX-pull]
- Kern keyboard lettering by hand; fix ligatures and curves. [V] [MX-4skills] [V] [MX-trivial]
- Proofing loop for small text: wobbly posts → lighten density; a letter floats → move it; a letter closes → open it; re-run. Professionals run a line several times. [V] [IMP-small]

**Durable / large / special**
- Large text on workwear and bags: fill with short stitch length plus a thin tight satin edge. [V] [IM-tough] [V] [EC-bags]
- Fill letters on caps: outline with a satin at least 1 mm wide, one complete letter (fill + outline) at a time. [V] [IMP-caplet]
- Wide letters sew better than thin ones on caps (more underlay can anchor the fabric). [V] [IMP-caplet]
- On a centre-seam cap, if the edge of a satin would fall on the seam, change the kerning so the column sits fully over the seam or fully to one side. [V] [IMP-caplet]
- Text on towels/fleece/knit hats: put a light mesh or knock-down under it (section 16). [V] [EC-texture]

**Disagreement:** underlay in small letters (none — LCB; zigzag at 50 % — DC; centre or edge walk — AW, JF). Pull compensation for small text: DJ adds about 15 % proportional; LCB widens columns by 40 % and removes underlay; EC edits each glyph by hand.

## 12. Outlines and borders

- Realistic subjects: drop thin print-style outlines; "let stitch type and direction create detail". No satin outlines around muzzles. LG also dislikes run outlines, "especially black ones". [V] [IMP-trees] [V] [IMP-animals] [V] [LG-outlines1]
- Where a run outline is needed, sew it right after its fill (sub-design), and end the fill short of it by the measured push (≥0.17–0.20 mm). [V] [IMP-dis1] [V] [MX-demystified]
- Satin border over fill: fill angle 15–20° off horizontal so the border does not part the rows; extend the fill under the border. [V] [IMP-dis1]
- Satin borders on textured cap material need edge-run underlay or the edge is poor. [V] [IM-talk]
- A satin border must stay ≥1 mm wide (decorative "delicate 1 mm satin border" on cushions; ≥1 mm outline on cap letters). [V] [IM-cushions] [V] [IMP-caplet]
- LCB's layered-fill method lets a single running-stitch outline line up with no compensation (her claim). [V] [IMP-pushpull13]
- Clean up a soft blended object with a single run of the darkest colour around it. [V] [IMP-shading]
- Patch borders: see section 18.

## 13. Blending and shading

- Two physical rules (LCB): "You cannot put a stitch on top of a stitch" (the needle deflects into the gap), and same-angle layers sink in and blend while any change of angle makes the layer stand up. [V] [IMP-blending]
- **All blend layers follow one angle** — the direction of the gradient. [V] [IM-blends] [V] [IMP-blending]
- **Sum to full density, never above.** EC: work "with multiples of your .4mm spacing": 3 passes at 1.2 mm, or 2 at 0.8 mm; for a 25 % step use 1.6 mm. Partition a two-colour gradient into solid A, 75/25, 50/50, 25/75, solid B. [V] [MX-density] [V] [IM-blends]
- LCB: three layers at one third density each; per colour, layer 1 covers the most intense zone, layer 2 covers layer 1 and extends toward the neighbour, layer 3 extends further; insert a third, transitional thread colour (orange between red and yellow; cool grey between black and white; pale yellow between orange and white). [V] [IMP-blending] [V] [IMP-shading]
- Software gradient tools give either a near-full base plus blend (too dense) or show-through; penetrations of stacked light fills must be offset or a stepped brick pattern appears. [V] [MX-density] [V] [IM-blends]
- Production shortcut for "hints of blending": light shading on top of a complete fill, accepting the density. [V] [IM-blends]
- Shading layer numbers: 0.8 mm is a good shading-layer spacing (LG); cheekbone shading 1.7 mm with no underlay over 0.40 mm skin (JH); top layer of a three-layer blend at 0.8 (Wilcom example). [V] [LG-density] [V] [IM-portraits] [V] [IM-fire]
- Blend areas take no underlay, or only a light underlay in a mid tone of the blend. [V] [IMP-outer] [V] [IM-blends]
- Shading principle: darker recedes, lighter advances; dark at the edges, light at the centre, less dark on the lit side. Fur: darkest colour first, then progressively lighter. [V] [IMP-shading] [V] [IMP-animals]
- Colour choice: pick thread from pure hue bands and keep neighbours close; a yellow with a hint of orange blended with green goes brown. [V] [IMP-blending] [V] [IM-blends]
- Flame/glow effect: satin with four stacked blend layers red→yellow, each with variable ("accordion") spacing denser at the bright core. [V] [IM-fire]
- Variegated thread cannot give a controlled gradient. [V] [MX-threads]

## 14. Texture and pattern fills

- Random stitch length ("random" fill; Wilcom offset A/B plus Random %) removes the mechanical look for anything natural. Avoid an obvious repeat pattern in nature. [V] [IMP-land] [V] [EC-postcards]
- Jagged (feathered) edges for fur, pine needles, hedges (0.6 mm jagged edge on bushes), reflections in water. [V] [IMP-trees] [V] [IMP-land]
- Curved (contour/Florentine) fills describe convex or concave volume. [V] [MX-dimension] [V] [IM-cushions]
- Carved lines ("user-defined split", "stitch carving") draw detail inside a fill without another colour: dimples and nose in a face, scales on a dragon. Check them after any resize. [V] [IM-portraits] [V] [LG-dragon]
- Patterned fills (basket weave, zigzag, diagonals, circles) suit blocky shapes; keep patterns simple on small shapes. [V] [IM-textured]
- Low-stitch decorative fills and their savings: stipple at 2 mm spacing, offset fill at 1.3 mm; maze fill at 1 mm cut one design from 20,259 to about 12,000 stitches with no trims; cross-stitch fill 44,800 against 81,700 stitches for the same 27 cm design and needs no underlay (not for workwear logos). [V] [IM-cushions] [V] [IM-amazing] [V] [IM-reducing]
- Hand-worked look: bean stitch, triple-pass satin at 0.8 mm (same stitch count as single-pass 0.4 mm, less coverage, rougher edge), motif stitches, matte or thick thread. Previews cannot show these; sew a test. [V] [IM-artisan]
- Embossing on pile: flatten the background with fill or mesh and let the nap stand as the letter; keep negative spaces large and simple. [V] [EC-texture] [V] [LG-emboss]

## 15. Subject-specific treatment

**Landscapes (JE)** [V] [IMP-land]
- Order: sky → mountains → trees → foreground. Sky: horizontal fill. Wispy clouds: same direction as the sky, open fill at about half density. Cumulus: near-vertical split satin in overlapping billows (deliberately breaks the "background is flat" rule).
- Mountains: near-horizontal far away, steeper nearer; opposite angles on the two faces; snowcap as fill at a similar angle, or satin if under about 5 mm wide, with minimum density and underlay.
- Water and reflections: same direction and pattern as each other; jagged edge for ripples.

**Trees, leaves, grass (JE)** [V] [IMP-trees] [V] [IMP-land]
- Row of pines: near-vertical random fill (Wilcom offset A 0.5 / B 0, random 15–80 %), optionally several stacked rows; or satin with auto-split turned down from the standard 7 mm. Single pine: never one object per branch; if the gap between branch tiers exceeds 7 mm switch from split satin to tatami (A 1 / B 0, random) with a downward jagged edge.
- Leafy trees: never individual leaves. Either a more-vertical tatami (A 0 / B 1.00, random 80), or clumps in split satin with varied directions, or clumps in random tatami all in a similar direction.
- Grass: fill for the mass plus a few satin blades on top at reduced density. Bushes: tatami A 0.5 / B 1.00, random about 80 %, jagged edge 0.6 mm, angle 45–90°.

**Animals, fur, birds (JE; EC)** [V] [IMP-animals]
- Beginner palette for fur: main colour, one highlight, one shadow; keep black and white for eyes and nose.
- Short fur: 4 mm stitch, offset A 0.5 / B 0, random 50 %. Long fur: 4–6 mm, A 1 / B 0, random 70–90 %. No edge-run underlay; jagged edge. Markings are fur too (no underlay, minimal trims).
- Nose: simplified vertical satin (it is the nearest thing). No satin outline on the muzzle.
- Birds: feathers as individual satins when size allows, angle along the barb, slight angle change feather to feather, edge-run underlay, consistent over/under order; simplify the count when feathers would be about 1 mm.
- EC's structural list for animals: pelts, ears, eyes, paws, haunches, snout; a horse's mane as overlapping curving satins over a filled neck. [V] [MX-dimension]

**Faces and people** [V] [IM-portraits] [V] [IMP-people]
- JH's order: long hair base → neck → face → clothing and features → highlights/shading → loose hair strands over the face last (short hair: skin first, hair on top).
- Hair base tatami 0.50 mm (one object, or three or four with different directions); strands in 3 mm running stitch from the crown; about four hair colours. JE: one hair colour plus a highlight and a lowlight; avoid the "helmet".
- Skin tatami 0.40 mm; eyes: white tatami → iris tatami → black run outline and lashes (about 1.5 mm apart; they sew heavier than they look) → satin top lid and pupil joined to the outline to avoid trims.
- Mouth: inside at 0.6 mm tatami → each tooth a satin, slightly overlapped → lips last (tatami when large, satin when small). JE: never a black run between teeth; upper lip the same or darker than the lower; men's lips thin, often a run line.
- Nose: minimal — bottom lines plus a line down **one** side only, in a tone one or two shades darker than the skin (JH); for women break the line (JE). Eyes are trapezoids, not pinched ovals.
- Shading on faces: JE says keep it minimal or leave it out, highlights only on eyes and nose tip; JH adds light 1.7 mm shading. Both avoid heavy facial shading.
- Silhouettes: decide which limb is in front; arms/legs/head as separate satins, clothing as textured fills at contrasting angles. [V] [EC-postcards] [V] [IMP-people]

**Objects** [V] [EC-dimension] [V] [MX-dimension]
- Vehicles: panel by panel with differing angles; cylindrical parts (exhaust) in satin, doors in fill; shiny → long regular stitches.
- Flags: pole first, then the flag.

## 16. Adapting to fabric, garment and size

| Substrate | What changes in the file | Source |
|---|---|---|
| Jersey T-shirt | Avoid full multi-layer fills, vertical fills and fine vertical lines; structural underlay instead of density; tone-on-tone 35–40 % lighter; marry fabric to backing with underlay before the heaviest stitching | [V] [IM-tee] |
| Thin / tri-blend | Lettering at 75 % of original stitch count; letters under 0.22 in: no underlay, column +40 %; fills horizontal, three layers at one third density, stitch length −15 %; centre-out, bottom-up | [V] [IMP-thin] [V] [IMP-thin2] |
| Performance polyester | Low count and density; no 45° angle; columns +10–15 % wide, ends −10–15 %; work outward from centre; starburst underlay; split satin instead of long satin; one mesh cutaway sheet up to about 7,000 stitches | [V] [IMP-perf] [V] [IM-performance] [V] [IM-puckering] |
| Piqué | Density up only slightly; zigzag → double zigzag; topping | [V] [IMP-difficult] |
| Sweatshirt fleece | Pull comp 0.22–0.26 mm; density +10–15 %; underlay nearly doubled (double zigzag / double tatami) | [V] [IMP-difficult] |
| Polar / micro fleece | Double the satin underlay; edge run less needed; more pull comp and density; knock-down under small text (micro fleece: an ordinary fabric-coloured fill as the base); widen the shape as well as the compensation | [V] [IMP-difficult] |
| Terry towel, high pile | Knock-down: single tatami 0.6 mm spacing, 3.5 mm length, 45°, a couple of mm beyond the design (≈725 st/in²) — or EC's lighter two-pass mesh (≈370 st/in²); shape extends 1.5–2 mm (EC) or ≥1/8 in (JE) beyond; German underlay and extra pull comp for big satin monograms; garment-colour matte thread | [V] [EC-texture] [V] [IM-mesh] [V] [IMP-difficult] |
| Knit hats / ribbed knits | Underlay that crosses the rib valleys, offset from the top angle; light mesh under open text; replace a large solid logo with a patch or appliqué | [V] [EC-knithats] [V] [IM-hardhats] |
| Structured caps | Design under about 2.5 in tall × 6.5 in wide (military cap as little as 1.25 in); bottom-centre → up and out; each element with its outline; zigzag underlay bridging the centre seam; more pull comp; kerning adjusted around the seam; split long outlines | [V] [EC-headwear] [V] [IMP-caplet] [V] [IM-capsmadeira] [V] [IMP-lids] |
| Jackets, dark outerwear | Lighter densities on dark cloth; satin lettering not over 8 mm; blends without underlay; basting run of 9–10 mm stitches around a jacket-back design | [V] [IMP-outer] [V] [IMP-jacketback] |
| Bags, workwear, canvas | Edge-run/contour underlay to hold edges on coarse weave; fill + thin satin edge lettering; split satin with short max length; no long floating stitches; polyester thread | [V] [EC-bags] [V] [IM-tough] |
| Non-fabrics (leather, vinyl, paper) | Avoid underlay and dense perforation lines | [V] [LG-underlay] |

- EC's light mesh recipe, with its three published variants: two stacked tatami passes at 45° and 135°, stitch length 3–4 mm, spacing **2 mm** [V] [IM-hardhats] [V] [EC-knithats], **2–3 mm** [V] [EC-texture], or **3–4 mm** [V] [IM-mesh]; second pass starts where the first ended; optional edge walk on the first pass; no directional grain, so thin straight stitches at any angle stay on top. (The knit-hat article prints "15°" for the first pass where its companion pieces say 45°; treat 15° as a misprint. [?])
- Size changes the construction, not just the scale: a jacket-back design moved to a lighter garment can become a light fill over a same-colour appliqué; a tall narrow logo must be redesigned for a cap ("coordinate, don't replicate"; "legible at handshake distance"). [V] [IM-tough] [V] [EC-headwear]
- A knit-hat version and a tone-on-tone version of the same logo differ in elements, colour changes, sizing and sequence. [V] [IM-talk]
- Software "fabric recipes" (density, underlay, push/pull presets per material) should be tuned from your own tests and saved. [V] [IM-trousers]

## 17. Stabilizer, needle and thread where they change the digitizing

- A file that needs extra stabilizer to keep registration is a digitizing failure; never fix density, distortion or sequence with more backing, and sample with the production stabilizer at production speed. [V] [EC-tech] [V] [IM-efficiency] [V] [EC-prod]
- Fill-plus-outline designs need a backing that survives perforation: a light tearaway under a filled design on fleece was cut through and the outline missed; a no-show mesh cutaway fixed it with no file change. [V] [LG-outlines1] [V] [LG-outlines2]
- Thread weight → density and minimum size (section 6). Needle: 65/9 with 60 wt; 60/8 with 75 wt; 90/14 with 30 wt; 75/11 for foam work in one Madeira example; 70/10 on caps. [V] [MX-threads] [V] [IMP-details] [V] [IM-newdim]
- Polyester thread stretches and so puckers more than rayon; rayon is an option on thin fabric; polyester is required for workwear (bleach, abrasion). [V] [LG-pucker] [V] [MX-puckering] [V] [IM-tough]
- Metallic: light densities, no stitches under 0.5 mm, large-eye needle, lower speed and tension. [V] [IM-negative] [V] [MX-threads]
- Stitches shorter than the needle width add nothing and break thread. [V] [IMP-settings]
- Tension test piece: a satin "H" or "FOX"; the back should show one third top thread, one third bobbin, one third top. [V] [MX-threads]
- Digitizing does not change tension: "digitizing issues affect stitch placement and shape, they don't affect tension". [V] [IMP-dis1]

## 18. Special techniques

**3D foam (puff)**
- Agreed by all: bold satin columns, flat elements sewn first, foam colour matched to thread, ends closed so the foam is cut all round, about double density. [V] [MX-foam] [V] [IM-raise] [V] [IMP-faux] [V] [IMP-foam26]
- Density: 0.17–0.25 mm (EC 2010s), 0.15–0.20 mm with 0.18 mm as the start (EC 2026), 0.18 mm (Madeira UK), "closed up by at least 100 %" (Barudan), "about twice" (LCB). [V] [MX-foam] [V] [IMP-foam26] [V] [IM-newdim] [V] [IM-raise] [V] [IMP-faux]
- Art limits (Sharon Lee): strokes 3–12.7 mm wide; at least 3 mm between shapes and inside counters; rounded ends; small elements stay flat. [V] [IM-3d]
- EC's extra structures, all sewn in the underlay stage: **caps** (small cutting-density satin across each open column end, straight outer edge, jagged inner edge, protruding about 0.5 mm beyond the last top stitch), **points** (3–8 manual stitches in an arrowhead at pointed ends), **planks** (low-density jagged-edged bridge wherever two satin columns meet), **in-column planks** (where the exit is mid-column), **corner covers** (manual zigzag perpendicular to the top stitching at sharp corners). [V] [MX-foam] [V] [IMP-foam26]
- Column end alternatives: cap, or taper to a point (easier, but distorts and loosens stitches). [V] [IMP-foam26]
- Fills over foam: normal density is enough but a satin border must undercut the edge, extending about 0.8 mm beyond the fill; tilt the fill 10–12° relative to the border. [V] [IMP-foam26]
- Outline with foam text: outline first, foam second. [V] [IMP-caplet]
- Embossed variant: perforate with a very small triple run at 0.8 mm, raised satin at 0.18 mm, flat satin elsewhere at 0.35 mm. [V] [IM-newdim]
- Unit flags in the 2026 Impressions article: it prints foam thickness "0.30 to 0.40 mm", centre runs "at least 0.4 mm" and fill-underlay stitch length "0.5 mm"; Images sources give foam as 2–4 mm, so these look like mm/cm or decimal slips. Do not automate those three numbers. [?] [V] [IM-3d]

**Disagreement — underlay under foam.** Barudan: **no underlay at all**, short-stitch and fractional spacing off, travel stitches 4 mm. LCB: **only a very tight edge run**, stitch length about 1.0 mm, to perforate. EC: **no edge run** ("the bulk of the poor outcomes I've diagnosed" came from edge underlay falling off the cut foam and popping out) — long zigzags or central long runs instead. Sharon Lee: a single running stitch over the design to hold the foam. [V] [IM-raise] [V] [IMP-faux] [V] [IMP-foam26] [V] [IM-3d]

**Faux foam (no foam) — LCB** [V] [IMP-faux]
- Chain-link emblem: double zigzag underlay at full 0.40 mm density covering about 75 % of the column width, top satin opened to 0.75 mm → bright raised centre, shaded edges.
- Lettering: first double zigzag at 0.30 mm over 60 % of the width, second at 0.30 mm over about 80 %, top satin at 0.60 mm; never travel back through the letter.
- Raised satin by repetition: the satin passes over itself four times on light base layers (Wilcom example). [V] [IM-standing]

**Patches and emblems**
- Order: placement line → material → tack-down → **central design before the border** → full-density satin border last (the border perforates the backing; the design must run under it). [V] [EC-patches] [V] [IM-nocatch]
- Border: at least about 3 mm wide, full density, edge walk + double zigzag under it; outer edge at least 0.4 mm (up to just under 1 mm) outside the cut material; it must catch 2–3 mm of the material. [V] [EC-patches] [V] [IM-nocatch] [V] [MX-patches]
- Tack-down: zigzag (or e-stitch) just narrower than the final border for pre-cut pieces; one to three straight passes for cut-in-hoop. Placement run starts and ends at the top of the shape. [V] [EC-patches] [V] [IM-nocatch]
- Thread-only patch: three-layer underlay mesh at opposing angles under the main fill, on film or 20-gauge vinyl. [V] [EC-patches] [V] [MX-plastic]
- Keep the design clear of a merrowed edge so the presser foot does not rub it. [V] [IMP-patch2]
- Attaching a patch to a knit hat: doubled straight run inside the inner edge of a finished border; raw-edge piece: zigzag tack about 3 mm, then satin ≥3 mm. [V] [EC-knithats]

**Appliqué** — placement → loose tack-down → satin cover, kept together per piece (do not colour-sort them apart); a zigzag edge can skip the tack-down. Light fill over a same-colour appliqué imitates a full fill at a fraction of the stitches. [V] [IMP-applique] [V] [LG-colorsort] [V] [IM-tough]

**Sequins / chenille** — only case studies (a 250 mm dragon: 35,359 stitches + 524 sequins, sequins interleaved so some limbs pass over and some under; a 29 cm chenille macaw, 130,000 stitches). No rules. [V] [IM-dragon] [V] [IM-macaw]

## 19. Test sew-outs, evaluation and troubleshooting

- **File or machine?** A fault at the same place on every run is in the file (or a seam is there); a fault at random intervals is thread path or needle. Looping in an even fill or bobbin showing on satin is not caused by digitizing alone. [V] [IMP-dis1]
- Test protocol: closest-match fabric, production stabilizer, speed and hoop; watch the whole run with a printed preview and annotate it; measure deviations on both axes with a ruler; do not "baby" the sample. [V] [IMP-dis1] [V] [EC-prod] [V] [MX-push]
- Learn from good files: measure stitch length, satin width, border-to-fill gap, overlap and density in a known-good design, then compare with its sew-out. Keep a known-good reference design per substrate. [V] [EC-giants] [V] [MX-4skills]

| Symptom | Digitizing fix | Source |
|---|---|---|
| Gap between fill and border | more pull comp; extend the fill under the border; sew the border sooner after the fill | [V] [IMP-dis1] [V] [MX-pull] |
| Fill pokes past a run outline | end the fill short by the measured amount | [V] [MX-push] |
| Circle sews as an oval | wider along the angle, shorter across; edge run; more comp | [V] [IMP-dis1] [V] [IMP-lids] |
| Satin edges saw-toothed | add edge-run underlay | [V] [MX-underlay] |
| Letters sinking, sparse cover | underlay (edge walk + zigzag), topping — not density | [V] [MX-4skills] [V] [IMP-dis2] |
| Edge run peeking out | more auto pull comp or more inset; shorter underlay stitches on curves | [V] [IMP-dis2] [V] [IMP-settings] |
| Thread breaks at the same spot | remove tiny stitches (shorter than needle width); thin out penetration clusters; short-stitch on inside curves | [V] [IMP-settings] [V] [IMP-dis2] |
| Small counters closing | enlarge to ≥0.8–1 mm; move crossbars | [V] [IMP-dis2] |
| Cupping / "taco" along the fill angle | lower density in that angle; fewer same-angle layers; underlay | [V] [IMP-dis2] |
| Puckering | less density; structural underlay; centre-out sequence; avoid 45° and the stretch direction; split long satins | [V] [MX-puckering] [V] [IM-puckering] |
| Trapped ripple between elements | re-sequence so stitching moves away from sewn elements | [V] [IMP-dis2] |
| Registration lost late in a large design | sub-designs; split colour stops per area | [V] [IMP-dis2] [V] [IM-daunting] |
| Wobbly letter posts | lighten column density | [V] [IMP-small] |
| Detail lines merging | keep runs ≥0.5 mm apart; doubled lines ≥0.8 mm; delete repeats | [V] [IMP-dis2] |
| Stiff, bullet-proof | lighten top, raise underlay; never stack full-density layers | [V] [IMP-settings] [V] [MX-density] |

- Puckering is holistic: design, backing, hooping, tension, speed and thread all contribute, and some causes cannot be digitized away (thread displacement in microfibre, tight tension with polyester). [V] [LG-pucker] [V] [MX-puckering]
- Quality is achievable, perfection is not: ten runs of a top file under the same conditions still vary slightly. [V] [LG-outlines2]

## 20. Production efficiency

- Typical saving from re-pathing a finished design: 10–15 % of stitches. Worked example: 26,000 → 22,000 stitches, colour changes 12 → 6, trims 28 → 8, more than 5 minutes saved per run at 1,000 spm, 12-head output 204 → 250+ pieces per 8 hours. [V] [IM-efficiency] [V] [EC-prod]
- Efficient = minimum stitches, no wasted movement, no needless colour changes or returns, trims only when necessary. [V] [IM-efficiency]
- Efficiency never outranks stability or registration (tablecloth rule; sub-designs). [V] [IMP-dis2] [V] [MX-pathing]
- Stitch-count levers that keep the look: structural underlay in place of density; tone-on-tone lightening; negative space; appliqué for large flat areas; open decorative fills. [V] [MX-underlay] [V] [IM-negative] [V] [IM-daunting] [V] [IM-amazing]
- Same-colour objects sewn together where layering allows (a 12-colour, ~29,000-stitch bag design ran in 33 minutes). [V] [IM-textured]

## 21. File handling and resizing

- Resizing is a modification: re-test, and check special effects (carving, patterns) survived. One 125 % resize in a stitch-processing editor kept a carved scale pattern. [V] [LG-dragon] [V] [LG-outlines1]
- Scaling satin work down is not proportional: widen columns and lighten density as the size drops; first lighten the default by about 10 % because software re-interprets stock columns 10–15 % denser than the original. [V] [IMP-monograms]
- A file with only stitch-by-stitch editing should be run only at its supplied sizes. [V] [IMP-monograms]
- Stock-file density trick: enlarge about 10 % with the stitch processor off (same stitch count over a larger area), always from the original. [V] [LG-dense]
- Always edit a copy (`name_rev1`); colour-sort only on a copy and re-test. [V] [IMP-settings] [V] [LG-outlines1]
- Leave the small-stitch filter at its default; re-saving with it on removes harmful tiny stitches, raising it removes lock stitches. [V] [IMP-settings]
- Trim commands and tie stitches behave differently across machines (some trim on distance, commercial machines on explicit commands). [V] [LG-emboss]

## 22. Beginner and auto-digitizer mistakes named on these pages

- Too much density combined with overly short stitches — "one of [the] most common mistakes made by novice digitizers". [V] [LG-density]
- Raising density to fix coverage instead of adding underlay. [V] [MX-underlay] [V] [IMP-dis2]
- Trusting default density and the on-screen picture. [V] [IMP-thin] [V] [MX-truths]
- Outlines placed exactly on fill edges (no compensation). [V] [LG-outlines2]
- Tracing letter outlines instead of building strokes; no overlap at joints. [V] [IM-abc]
- Cookie-cutter holes under every small detail. [V] [IMP-dis2]
- Colour-sorting for the fewest changes; stitching all fills, then all outlines. [V] [LG-colorsort] [V] [IMP-lids]
- Too many jumps from unplanned sequence — but jumps as such are not proof of a bad file. [V] [LG-jumps]
- One flat fill at a default angle for everything; heavy black outline to hide the lack of structure. Auto-digitizing gives "a fairly flat looking design": every large area a default fill, every narrow area a satin; some programs stack layers on layers. [V] [LG-mailbag] [V] [EC-postcards]
- Duplicating every branch, leaf, blade of grass or feather. [V] [IMP-trees] [V] [IMP-animals]
- Re-using a flat-logo file for foam. [V] [IM-3d]
- "There's no process at this time capable of analyzing an image and creating a high-quality embroidery design that runs efficiently and keeps all outlines and shapes properly registered." (EC, 2025) [V] [IMP-101]

---

## Disagreements between authors (summary)

| Question | Position A | Position B |
|---|---|---|
| Is a 45° fill acceptable? | EC, AW: avoid on stretchy fabric (bias distortion, puckering) [V] [IMP-dis1] [V] [IMP-perf] | EC's own knock-down and mesh recipes use 45°/135°, and JE fills faces at 45° [V] [EC-texture] [V] [IMP-people] — the mesh is two crossing layers, so its pull cancels [?] |
| Horizontal fill? | LCB: horizontal is best [V] [IMP-thin] | EC: nearly horizontal, but 15–20° off when a satin border follows [V] [IMP-dis1]; JE: angle by depth, foreground toward vertical [V] [IMP-land] |
| Compensation | EC, DJ, JE: measure and compensate (0.17–0.25 mm; 15 %; 0.22–0.26 mm on sweats) | LCB: avoid the need — three one-third-density layers and lighter columns [V] [IMP-pushpull13] |
| Underlay in small letters | none (LCB) [V] [IMP-small] | zigzag at 50 % (DC) [V] [IMP-micro]; centre/edge walk (AW, JF) [V] [IMP-details] [V] [IMP-caplet] |
| Underlay under foam | none (Barudan) / no edge run, long zigzags (EC) | tight 1 mm edge run (LCB) — see section 18 |
| Fix for thin columns on fleece | raise pull comp (general advice) | JE: widen the shape too, or the underlay falls behind [V] [IMP-difficult] |
| Maximum satin width | about 10–12 mm (EC) [V] [MX-onlystitch] | 8 mm (Medcraft) [V] [IMP-outer]; foam strokes to 12.7 mm (Lee) [V] [IM-3d] |
| Light mesh spacing | 2 mm / 2–3 mm / 3–4 mm in three EC articles | — pick by pile height; test [?] |
| Facial shading | leave it out (JE) [V] [IMP-people] | light 1.7 mm shading layers (JH) [V] [IM-portraits] |
| Run outlines in realistic art | drop them (JE, LG) | needed on some designs; then sew locally (EC, LG) [V] [MX-demystified] |

## Gaps

- **Not read at all:** forum.embroideres.com (403), www.t-shirtforums.com (bot challenge), ignitiondrawing.com blog (404). Every earlier rule that cites only those pages remains [S].
- **Thin:** erichcampbell.com (summaries of off-site articles), lindeegembroidery.com (overviews; numbers are in a paid e-book), Impressions troubleshooting/caps/patch pieces (machine-side).
- **Not found on any reachable page:** numeric tie-in/tie-off recipes (stitch count and length), numeric corner-angle thresholds for mitre vs. cap, chenille rules, leather-specific digitizing numbers, stitch-length limits for jump vs. travel other than Barudan's 4 mm foam travel, and any head-to-head test of LCB's layered fill against a compensated single-layer fill.
- Skimmed only (keyword filter, not full read): about 45 of the 77 Impressions files, about 20 of the 61 Images files, 12 of the 28 Lindee G posts. Findings quoted from those are limited to the sentences actually seen.

---

## Source ledger

Read status: **full** = whole article text read; **partial** = read through a keyword filter (sentences containing numbers or technique terms) or only in part. All were fetched on 2026-12-25.

| Key | Site | Title | Read | URL |
|---|---|---|---|---|
| EC-tech | erichcampbell.com | Commercial Embroidery Digitizing – More than Meets the Eye | full | https://www.erichcampbell.com/commercial-embroidery-digitizing-technical-considerations/ |
| EC-prod | erichcampbell.com | How to Digitize Embroidery Designs for Productivity | full | https://www.erichcampbell.com/digitize-embroidery-designs-productivity/ |
| EC-giants | erichcampbell.com | From the Archive – On the Shoulders of Giants: Getting Your Digitizing to Measure Up to the Masters | full | https://www.erichcampbell.com/from-the-archive-on-the-shoulders-of-giants-getting-your-digitizing-to-measure-up-to-the-masters/ |
| EC-texture | erichcampbell.com | How to Machine Embroider on Towels, Fleece, & Fur – Taming Texture, Pt. 1 | full | https://www.erichcampbell.com/texture-machine-embroidery-towels-fleece-fur/ |
| EC-knithats | erichcampbell.com | How to Embroider on Knit Hats / Beanies – Taming Texture Pt. 2 | full | https://www.erichcampbell.com/taming-texture-how-do-i-embroider-knit-hats-beanies-caps/ |
| EC-patches | erichcampbell.com | How to Make Patches with any Embroidery Machine | full | https://www.erichcampbell.com/how-to-make-patches-embroidery-machine/ |
| EC-headwear | erichcampbell.com | Designing For (not Against) Headwear | full | https://www.erichcampbell.com/designing-headwear/ |
| EC-3things | erichcampbell.com | Three things you should always tell your Embroidery Digitizer | full | https://www.erichcampbell.com/three-things-you-should-always-tell-your-embroidery-digitizer/ |
| EC-dimension | erichcampbell.com | Dimensional Digitizing for Printwear Magazine | full | https://www.erichcampbell.com/dimensional-digitizing-for-printwear-magazine/ |
| EC-postcards | erichcampbell.com | Satin Stitches and Spanish Postcards | full | https://www.erichcampbell.com/satin-stitches-and-spanish-postcards/ |
| EC-contests | erichcampbell.com | How are Embroidery / Digitizing Contests Judged? | partial | https://www.erichcampbell.com/how-are-embroidery-digitizing-contests-judged/ |
| EC-vietnam | erichcampbell.com | Attention to Detail (or the lack thereof) – An Heirloom Emblem and Embroidery with less Ego | partial | https://www.erichcampbell.com/listening-to-our-veterans-vietnam-patch/ |
| EC-jackets | erichcampbell.com | Jumping on Jacket Backs – Conquering the Fear of Digitizing Daunting Designs | partial | https://www.erichcampbell.com/jumping-on-jacket-backs-conquering-the-fear-of-digitizing-daunting-designs/ |
| EC-bags | erichcampbell.com | Breaking (Down) Bags – Embroidering on Difficult Bags | full | https://www.erichcampbell.com/breaking-down-bags-embroidering-on-difficult-bags/ |
| MX-underlay | mrxstitch.com | Underlay – What Lies Beneath / Machine Embroidery | full | https://mrxstitch.com/underlay/ |
| MX-density | mrxstitch.com | Density Is Our Destiny / Machine Embroidery | full | https://mrxstitch.com/density/ |
| MX-pull | mrxstitch.com | Pull Distortion and Pull Compensation / Machine Embroidery | full | https://mrxstitch.com/pull-compensation/ |
| MX-push | mrxstitch.com | Push Distortion / Machine Embroidery | full | https://mrxstitch.com/push-distortion-in-digitizing/ |
| MX-pathing | mrxstitch.com | The Pathing Principle / Machine Embroidery | full | https://mrxstitch.com/pathing/ |
| MX-bean | mrxstitch.com | Extended Stitch Types in Machine Embroidery – Bean Stitch and Motif Stitching | full | https://mrxstitch.com/bean-stitch/ |
| MX-onlystitch | mrxstitch.com | The Only Stitch That Matters! / Machine Embroidery | full | https://mrxstitch.com/the-only-stitch/ |
| MX-demystified | mrxstitch.com | Digitizing Detailed Designs Demystified / Machine Embroidery | full | https://mrxstitch.com/digitizing-demystified/ |
| MX-dimension | mrxstitch.com | Digitizing With Dimension / Machine Embroidery | full | https://mrxstitch.com/digitizing-dimension/ |
| MX-proficient | mrxstitch.com | The 3 Steps To Proficient Digitizing / Machine Embroidery | full | https://mrxstitch.com/proficient-digitizing/ |
| MX-4skills | mrxstitch.com | 4 Basic Editing Skills to Save Machine Embroidery Designs | full | https://mrxstitch.com/4-basic-digitizing-skills/ |
| MX-puckering | mrxstitch.com | Preventing Puckering in your Machine Embroidery | full | https://mrxstitch.com/puckering/ |
| MX-foam | mrxstitch.com | Making 3D Foam Embroidery With Puffy Foam And An Embroidery Machine | full | https://mrxstitch.com/3d-foam-machine-embroidery/ |
| MX-trivial | mrxstitch.com | Three ‘Trivial’ Details that made the Difference in my Machine Embroidery | full | https://mrxstitch.com/three-trivial-details-that-made-the-difference-in-my-embroidery/ |
| MX-truths | mrxstitch.com | Beginning Machine Embroidery Digitizing – 3 Truths to Save your Sanity | full | https://mrxstitch.com/3-digitizing-truths/ |
| MX-pixel | mrxstitch.com | Making Pixel-Art Machine Embroidery | full | https://mrxstitch.com/making-pixel-art-machine-embroidery/ |
| MX-threads | mrxstitch.com | Specialty Threads for Machine Embroidery: Types, Tips, and Tricks | full | https://mrxstitch.com/specialty-thread-tips/ |
| MX-patches | mrxstitch.com | Embroidery Artistry: Transform Your Wardrobe with Custom Patches | full | https://mrxstitch.com/embroidery-patches/ |
| MX-plastic | mrxstitch.com | Embroidered Emblems and Patches from Plastic / Machine Embroidery | full | https://mrxstitch.com/embroidered-emblems-and-patches-from-plastic/ |
| MX-prep | mrxstitch.com | Prep and Punch: Drawing and Embroidery Digitizing / Machine Embroidery | full | https://mrxstitch.com/prep-and-punch-drawing-and-embroidery-digitizing/ |
| IM-blends | images-magazine.com | Perfect Blends (2017-04-22) | full | https://www.images-magazine.com/perfect-blends/ |
| IM-artisan | images-magazine.com | Automatic artisan (2018-08-03) | full | https://www.images-magazine.com/automatic-artisan/ |
| IM-abc | images-magazine.com | As easy as ABC (2019-07-16) | full | https://www.images-magazine.com/as-easy-as-abc/ |
| IM-hardhats | images-magazine.com | Hard hats (2019-08-21) | full | https://www.images-magazine.com/hard-hats/ |
| IM-efficiency | images-magazine.com | Efficiency in digitising (2017-08-24) | full | https://www.images-magazine.com/efficiency-in-digitising/ |
| IM-daunting | images-magazine.com | How to digitise daunting designs (2019-10-08) | full | https://www.images-magazine.com/how-to-digitise-daunting-designs/ |
| IM-portraits | images-magazine.com | Digitising embroidery portraits (2025-08-01) | full | https://www.images-magazine.com/digitising-embroidery-portraits/ |
| IM-tee | images-magazine.com | Tee is for tricky (2018-09-24) | full | https://www.images-magazine.com/tee-is-for-tricky/ |
| IM-textured | images-magazine.com | Getting creative with textured fills (2016-12-09) | full | https://www.images-magazine.com/getting-creative-with-textured-fills/ |
| IM-puckering | images-magazine.com | Time to stop puckering up (2018-01-05) | full | https://www.images-magazine.com/time-to-stop-puckering-up/ |
| IM-talk | images-magazine.com | It’s good to talk (2019-04-10) | full | https://www.images-magazine.com/its-good-to-talk/ |
| IM-tough | images-magazine.com | When the going gets tough… (2017-02-12) | full | https://www.images-magazine.com/when-the-going-gets-tough/ |
| IM-mesh | images-magazine.com | The light mesh fill: Rescuing designs on high-pile fabrics (2017-05-23) | full | https://www.images-magazine.com/the-light-mesh-fill-rescuing-designs-on-high-pile-fabrics/ |
| IM-3d | images-magazine.com | 3D Images (2016-05-14) | full | https://www.images-magazine.com/3d-images/ |
| IM-raise | images-magazine.com | Raise your game (2020-07-20) | full | https://www.images-magazine.com/raise-your-game/ |
| IM-newdim | images-magazine.com | New dimensions (2024-10-16) | full | https://www.images-magazine.com/new-dimensions/ |
| IM-negative | images-magazine.com | Negative space (2022-02-25) | full | https://www.images-magazine.com/negative-space/ |
| IM-reducing | images-magazine.com | Reducing stitch counts (2025-04-08) | full | https://www.images-magazine.com/reducing-stitch-counts/ |
| IM-font | images-magazine.com | Choosing the right font for small yet legible text on a school blazer (2017-03-25) | full | https://www.images-magazine.com/choosing-the-right-font-for-small-yet-legible-text-on-a-school-blazer/ |
| IM-capsmadeira | images-magazine.com | Cap embroidery tips from Madeira UK (2017-05-24) | partial | https://www.images-magazine.com/cap-embroidery-tips-from-madeira-uk/ |
| IM-performance | images-magazine.com | The art of embroidering on performancewear (2015-09-06) | full | https://www.images-magazine.com/the-art-of-embroidering-on-performancewear/ |
| IM-knits | images-magazine.com | Embroidery tips for knits (2016-10-27) | partial | https://www.images-magazine.com/embroidery-tips-for-knits/ |
| IM-cushions | images-magazine.com | Creative cushions (2023-11-03) | full | https://www.images-magazine.com/creative-cushions/ |
| IM-dragon | images-magazine.com | Anatomy of an embroidery: Chinese Dragon (2019-12-11) | partial | https://www.images-magazine.com/anatomy-of-an-embroidery-chinese-dragon/ |
| IM-macaw | images-magazine.com | Anatomy of an embroidery (2025-02-05) | partial | https://www.images-magazine.com/anatomy-of-an-embroidery-8/ |
| IM-trousers | images-magazine.com | Tips for trouser decoration (2016-06-13) | partial | https://www.images-magazine.com/tips-for-trouser-decoration/ |
| IM-redwork | images-magazine.com | Seeing red: step-by-step guide to redwork embroidery (2026-10-21) | full | https://www.images-magazine.com/seeing-red-step-by-step-guide-to-redwork-embroidery/ |
| IM-nocatch | images-magazine.com | No-catch patches (2017-03-13) | full | https://www.images-magazine.com/no-catch-patches/ |
| IM-fire | images-magazine.com | Playing with fire using the Wilcom Multi Blend Tool (2026-06-05) | full | https://www.images-magazine.com/playing-with-fire-using-the-wilcom-multi-blend-tool/ |
| IM-splitting | images-magazine.com | Splitting up (2022-11-08) | partial | https://www.images-magazine.com/splitting-up/ |
| IM-amazing | images-magazine.com | Amazing fills with minimum fuss (2020-08-10) | partial | https://www.images-magazine.com/amazing-fills-with-minimum-fuss/ |
| IM-standing | images-magazine.com | Standing out from the crowd (2022-04-22) | partial | https://www.images-magazine.com/standing-out-from-the-crowd/ |
| IMP-dis1 | impressionsmagazine.com | Preventing Embroidery Digitizing Disasters: Part 1 (2026-02-17) | full | https://impressionsmagazine.com/process-technique/isolating-embroidery-problems-digitizing-vs-execution-pull-push-distortion/168424/ |
| IMP-dis2 | impressionsmagazine.com | Preventing Embroidery Digitizing Disasters: Part 2 (2026-06-24) | full | https://impressionsmagazine.com/process-technique/preventing-embroidery-digitizing-disasters-part-2preventing-embroidery-digitizing-disasters-lettering-density-underlay-problems/169753/ |
| IMP-land | impressionsmagazine.com | Digitizing Realistic Designs, Part 1: Landscapes (2016-05-26) | full | https://impressionsmagazine.com/process-technique/digitizing-realistic-designs-part-1-landscapes/16289/ |
| IMP-trees | impressionsmagazine.com | Digitizing Realistic Designs, Part 2: Trees and Bushes (2016-07-11) | full | https://impressionsmagazine.com/process-technique/digitizing-realistic-designs-part-2-trees-and-bushes/16286/ |
| IMP-animals | impressionsmagazine.com | Digitizing Realistic Designs, Part 3: Animals (2016-07-29) | full | https://impressionsmagazine.com/process-technique/digitizing-realistic-designs-part-3-animals/16283/ |
| IMP-people | impressionsmagazine.com | Digitizing Realistic Designs, Part 4: People (2016-09-02) | full | https://impressionsmagazine.com/process-technique/digitizing-realistic-designs-part-4-people/16280/ |
| IMP-corners | impressionsmagazine.com | Embroidery Tips for Corners and Capping (2017-01-09) | full | https://impressionsmagazine.com/process-technique/embroidery-tips-for-corners-and-capping/16307/ |
| IMP-details | impressionsmagazine.com | Digitizing the Details (2016-02-11) | full | https://impressionsmagazine.com/process-technique/digitizing-the-details/16244/ |
| IMP-pushpull13 | impressionsmagazine.com | How to Work With Push-Pull Compensation (2013-06-25) | full | https://impressionsmagazine.com/process-technique/how-to-work-with-push-pull-compensation/16206/ |
| IMP-pushpull15 | impressionsmagazine.com | Anticipate ‘Push-Pull’ in Designs (2015-08-07) | full | https://impressionsmagazine.com/process-technique/anticipate-push-pull-in-designs/16265/ |
| IMP-small | impressionsmagazine.com | How to Digitize Small Lettering (2014-03-03) | full | https://impressionsmagazine.com/process-technique/how-to-digitize-small-lettering/16215/ |
| IMP-micro | impressionsmagazine.com | Mastering Micro Lettering (2017-03-13) | full | https://impressionsmagazine.com/process-technique/mastering-micro-lettering/16301/ |
| IMP-caplet | impressionsmagazine.com | Tips For Custom Embroidery Digitizing Lettering on Caps (2020-06-09) | full | https://impressionsmagazine.com/process-technique/digitizing-lettering-for-caps/29138/ |
| IMP-faux | impressionsmagazine.com | Puffy Letters: Foam vs. Faux Foam (2013-08-27) | full | https://impressionsmagazine.com/process-technique/puffy-letters-foam-vs-faux-foam/16256/ |
| IMP-foam26 | impressionsmagazine.com | Taking on the Challenge of 3D Custom Foam Machine Embroidery (2026-09-10) | full | https://impressionsmagazine.com/process-technique/how-to-3d-custom-foam-machine-embroidery/170457/ |
| IMP-shading | impressionsmagazine.com | How to Achieve Shading in Embroidery (2013-04-23) | full | https://impressionsmagazine.com/process-technique/how-to-achieve-shading-in-embroidery/16209/ |
| IMP-blending | impressionsmagazine.com | The Art of Successful Color Blending (2013-04-01) | full | https://impressionsmagazine.com/process-technique/the-art-of-successful-color-blending/16212/ |
| IMP-settings | impressionsmagazine.com | Use Software Settings for More Quality Embroidery (2013-04-23) | full | https://impressionsmagazine.com/process-technique/use-software-settings-for-more-quality-embroidery/16328/ |
| IMP-thin | impressionsmagazine.com | Digitizing for Thin Fabrics (2021-03-24) | full | https://impressionsmagazine.com/process-technique/digitizing-for-thin-fabrics/33806/ |
| IMP-thin2 | impressionsmagazine.com | Tips for Digitizing on Thin Fabrics (2021-02-08) | partial | https://impressionsmagazine.com/process-technique/tips-for-digitizing-on-thin-fabrics/30438/ |
| IMP-difficult | impressionsmagazine.com | Digitizing and Embroidering Difficult Fabrics (2019-06-27) | full | https://impressionsmagazine.com/process-technique/tips-for-digitizing-and-embroidering-difficult-fabrics/27324/ |
| IMP-lids | impressionsmagazine.com | Working with the Limitations of Lids (2016-05-02) | partial | https://impressionsmagazine.com/process-technique/working-with-the-limitations-of-lids/16235/ |
| IMP-monograms | impressionsmagazine.com | Scaling Stock Monograms (2019-03-26) | partial | https://impressionsmagazine.com/process-technique/scaling-stock-monograms/26857/ |
| IMP-fonts | impressionsmagazine.com | Font Secrets (2016-04-18) | partial | https://impressionsmagazine.com/process-technique/font-secrets/16238/ |
| IMP-perf | impressionsmagazine.com | How to Embroider on Performancewear (2015-03-13) | partial | https://impressionsmagazine.com/process-technique/how-to-embroider-on-performancewear/16374/ |
| IMP-outer | impressionsmagazine.com | High-Flying Outerwear Embroidery (2017-10-03) | partial | https://impressionsmagazine.com/process-technique/high-flying-outerwear-embroidery/23299/ |
| IMP-jacketback | impressionsmagazine.com | Tips for Easy Jacket Back Embroidery (2015-03-05) | partial | https://impressionsmagazine.com/process-technique/tips-for-easy-jacket-back-embroidery/16274/ |
| IMP-patch1 | impressionsmagazine.com | Custom Patch Embroidery (2017-03-31) | partial | https://impressionsmagazine.com/process-technique/custom-patch-embroidery/16298/ |
| IMP-patch2 | impressionsmagazine.com | Tips for Embroidering Patches (2017-02-13) | partial | https://impressionsmagazine.com/process-technique/tips-for-embroidering-patches/16304/ |
| IMP-applique | impressionsmagazine.com | Pointers for Appliqué (2016-10-03) | partial | https://impressionsmagazine.com/process-technique/pointers-for-appliqu/16277/ |
| IMP-101 | impressionsmagazine.com | A How-to Guide and Introduction to Custom Machine Embroidery Digitizing (2025-09-16) | partial | https://impressionsmagazine.com/process-technique/custom-machine-embroidery-digitizing-101-how-to/167083/ |
| LG-underlay | lindeegembroidery.com | Machine Embroidery Basics: Understanding Underlay (2009-06-27) | full | https://lindeegembroidery.com/blog/item/machine-embroidery-basics-understanding-underlay |
| LG-density | lindeegembroidery.com | Embroidery Basics: Understanding Density (2009-06-27) | full | https://lindeegembroidery.com/blog/item/embroidery-basics-understanding-density |
| LG-swatch | lindeegembroidery.com | Effects of Stitch Length & Density on Stitch Count (2009-07-14) | full | https://lindeegembroidery.com/blog/item/effects-of-stitch-length-density-on-stitch-count |
| LG-outlines1 | lindeegembroidery.com | Do Your Outlines Ever Look Like This? (2011-02-23) | full | https://lindeegembroidery.com/blog/item/do-your-outlines-ever-look-like-this |
| LG-outlines2 | lindeegembroidery.com | Why Are My Outlines Off on My Embroidery Design? (2009-08-11) | full | https://lindeegembroidery.com/blog/item/why-are-my-outlines-off-on-my-embroidery-design |
| LG-shrink | lindeegembroidery.com | Does Machine Embroidery Shrink Fabric? (2009-08-09) | full | https://lindeegembroidery.com/blog/item/does-machine-embroidery-shrink-fabric |
| LG-dense | lindeegembroidery.com | 7 Ways to Deal with Overly Dense Designs (2015-10-19) | partial | https://lindeegembroidery.com/blog/item/7-ways-to-deal-with-overly-dense-designs-2 |
| LG-jumps | lindeegembroidery.com | About Those Dreaded Jump Stitches! (2016-03-01) | partial | https://lindeegembroidery.com/blog/item/about-those-dreaded-jump-stitches-2 |
| LG-colorsort | lindeegembroidery.com | Why You Should Stop Color Sorting Every Design (2016-07-14) | partial | https://lindeegembroidery.com/blog/item/why-you-should-stop-color-sorting-every-design-2 |
| LG-redwork | lindeegembroidery.com | The Truth About Redwork Designs (2011-09-26) | partial | https://lindeegembroidery.com/blog/item/the-truth-about-redwork-designs-2 |
| LG-pucker | lindeegembroidery.com | Why Does My Embroidery Pucker? (2009-04-10) | partial | https://lindeegembroidery.com/blog/item/why-does-my-embroidery-pucker |
| LG-emboss | lindeegembroidery.com | EMBOSSED MONOGRAMS FOR TOWELS & OTHER LOFTY FABRICS (2017-07-30) | partial | https://lindeegembroidery.com/blog/item/embossed-monograms-for-towels-other-lofty-fabrics |
| LG-dragon | lindeegembroidery.com | Year of the Dragon (2012-10-17) | partial | https://lindeegembroidery.com/blog/item/year-of-the-dragon |
| LG-mailbag | lindeegembroidery.com | From the Mailbag: Questions About Digitizing (2009-09-28) | partial | https://lindeegembroidery.com/blog/item/from-the-mailbag-questions-about-digitizing-2 |
| LG-analyze | lindeegembroidery.com | How to Analyze an Embroidery Design (2009-08-08) | partial | https://lindeegembroidery.com/blog/item/how-to-analyze-an-embroidery-design |
| LG-test | lindeegembroidery.com | Why Test Embroidery Designs? (2009-03-15) | partial | https://lindeegembroidery.com/blog/item/why-test-embroidery-designs |
| LG-gotpuckers | lindeegembroidery.com | GOT PUCKERS? 9 PROFESSIONAL POINTERS FOR PUCKER PREVENTION (2017-09-25) | partial | https://lindeegembroidery.com/blog/item/got-puckers-9-professional-pointers-for-pucker-prevention |
| LG-learn | lindeegembroidery.com | How to Learn to Digitize Machine Embroidery (2020-06-05) | partial | https://lindeegembroidery.com/blog/item/how-to-learn-to-digitize-machine-embroidery |

**Fetched but not cited above** (enumerated and opened; either skimmed with the keyword filter and found to carry no digitizing rule, or business/news/product posts):

- **erichcampbell.com** (58 more): 6 Tips on Going Pro for Hobby Embroiderers – Erich at Mr. X ; Applique Any Way – 5 methods for Machine Embroiderers to App; Article – Get Creative: Specialty Threads in Machine Embroid; Article: Happy Hooping – A Primer on Machine Embroidery Hoop; Ask an Expert – How do I Judge my Business Performance for t; Beginning Machine Embroidery Digitizing – 3 Truths to Save y; Blue Dots – The Importance of Feedback; Charity and Humanity – A Philosophical Approach to Better Co; Craft vs. Industry – Erich and the 2 Regular Guys discuss th; Digitizing Basics and Setting up your Station; Embroidery 101 – From Choosing a Machine to a Pricing Primer; Erich Featured by Make: Magazine – Learn the Lingo, an Embro; Erich Talks Movie Prop Embroidery with 2 Regular Guys; Erich and the Printwear Shop Tune-Up!; Erich on Digitizing, eCommerce, Social Media & More w/the Pr; Erich on the Draw 21 Days challenge from Von Glitschka and L; Erich talks Customer Follow-Up and Automation on the #promoc; Erich talks E-Commerce on ASI Radio; Erich talks Embroidery Digitizing on the 2 Regular Guys Podc; Erich talks Embroidery, Digitizing, and the Printwear Tune-U; Faux Embroidery for Print; Friday with Erich ep. 2 – Business Software, Trendspotting, ; Get Creative – Stretch the Traditional Monogram’s Boundaries; Getting Down to (Improve your) Business: Success in the Seas; Ghost in the Embroidery Machine -Stitch Types in Embroidery ; Ghost in the Embroidery Machine – A new column by Erich for ; Heat Printing Expands your Embroidery Shop; How do I prevent mistakes in my embroidery shop? – The Appro; How to Ask for the Right Art Files – Printwear; In Continued Memory of Heroes; Jane Swanzy’s Tribal 3D Foam Heart Skirt; Madeira Thread Webinar: Mastering Small Letters & Intricate ; Navigating Novelty – A primer for logo embroidery on loud pr; New at GiTEM – Digitizing for Non-Digitizers – 4 Basic Editi; Niche Marketing Simplified: A Gift among Friends; Nontraditional Uniforms – A step-by-step guide; Patch it Up – How to get in on the Patch Trend; Pricing Embroidery Digitizing: Three Theories; Pricing Machine Embroidery for Profit – Math, Value, and Con; Seasonal Survival Guide – Handling Holiday Orders; Sharing Information as Marketing – Erich and Kristine’s retu; Specialty Threads improve your Designs and your Bottom Line; The Art of the Cross-Sell – Presentation & Providing Value; The Takeup – Working out Machine Embroidery on my Weekly Sho; The Value of Clear Communication: A Stunning Lack of Psychic; The first ‘Friday with Erich’ & Education Opportunities; Throwback Post: Buck the Sickness – Tips for Working Unwell; Tuning Up your Embroidery Shop’s Performance – It Takes Focu; Video: Erich talks Embroidery Technology with ZSK’s Andrea a; What I Learned while Teaching; What are Dad Hats? (Over)explaining the New (Un)cool; What’s the ‘Best’ Embroidery Machine and Software?; When Disaster Strikes – Avoid Machine Embroidery Problems wi; Why I Share and Teach; Why high-quality embroidery digitizing is a good investment; Worth: Increasing your Product’s Perceived Value; via mrxstitch.com – Ghost in the Embroidery Machine – Distor; via mrxstitch.com – Ghost in the Embroidery Machine – Embroi
- **mrxstitch.com** (22 more): 6 Tips on the Transition from Hobbyist to Pro Embroiderer | ; A Machine Embroidery Glossary for Makers at Make:; Before the Unboxing: Tips For Machine Embroidery First Timer; Call it Stabilizer – Why is Backing important for Machine Em; Can I Do Embroidery Digitizing At Home? (3 Reasons Why You C; Confessions from Commercial Machine Embroidery; Floating out of the Hoop: Securing Garments for Stable Machi; Ghost In The Embroidery Machine – Erich Campbell; Ghost in the Embroidery Machine – Meet Erich Campbell!; Machine Embroidery, Identity, Expression, and Memory; Make Do and Monogram – A Repair with Machine Embroidery; Making Memorable Monograms | Machine Embroidery; Puzzled by Patches – First Steps in Machine Embroidery; Selecting Stock Machine Embroidery Designs; Selling Stock Machine Embroidery Designs – Avoiding Three To; Single Color Machine Embroidery – One Thread, Many Qualities; The Watchers: Learning Machine Embroidery through Observatio; Three Top Tips for Embroidery Digitizers | Machine Embroider; What Is Embroidery Digitizing | Machine Embroidery; Which Embroidery Machine and Software is ‘Best’?; Why Are The Colors Wrong In My Machine Embroidery Design?; Why Can’t I Make My Embroidery Machine Work? – 3 Ways to Sto
- **images-magazine.com** (29 more): 20/20 Vision (2020-01-15); A byte of the action (2019-06-21); A single-thread solution (2018-10-09); Anatomy of a print and embroidery: Mixed-media piece (2020-0; Anatomy of an embroidery (2018-11-21); AskAdy… Jackets and gilets (2018-11-09); Beads and sequins embroidery by Vitor Digitizing (2021-10-05; Best in show (2020-03-04); Beyond Apparel (2019-12-18); Cutting edge decoration (2018-06-01); Fast track your way to digitising designs (2016-03-14); It’s art, but not as you know it (2022-01-12); Knitwear: Knowledge Base (2016-09-27); Luxury Lockstitch UK: Anatomy of an embroidery (2023-10-03); Mafalda de Moura Barreiros – Anatomy of an embroidery (2025-; Old school flair (2019-04-08); Sew it seams (2022-03-07); Sew on point (2019-11-21); Signature moves (2026-01-29); Snap decisions (2016-09-12); Squeezed Orange: Textured 3D cap motif (2025-08-29); Standing out from the printed crowds (2018-02-28); Steampunk squirrel stitched by Lotem Graphics (2025-09-01); Stitches for riches (2025-03-22); Sub-way threads (2023-12-13); The number of the beast (2023-01-20); The quoting queue (2020-01-15); Training: The rule of three (2018-08-10); Understanding file types (2019-09-07)
- **impressionsmagazine.com** (46 more): 5 Common Mistakes Made by Professional Embroiderers (2024-07; An Embroidery Stabilizer Selection Guide (2021-07-22); Appliqué the Easy Way (2013-11-21); Back to Basics (2016-05-17); Basic Embroidery Troubleshooting (2019-10-22); Best Practices For Digitizing Embroidery File Types, Formats; Break Away from Boring Embroidery (2020-03-10); Cap Embroidery Fundamentals (2025-07-14); Commercial Custom Machine Embroidery Tips, Tricks & Must Hav; Create Embroidery That Sells Itself (2013-01-10); Custom Commercial Embroidery: Working With Specialty Threads; Custom Machine Embroidery Advice for Apparel Decorating Newb; Demystifying (and Humanizing) Digitizing (2023-07-23); Design Manipulation for Embroidery (2017-09-05); Do Sweat the Small Stuff (2016-02-11); Embroidery Time-Savers (2018-03-27); Embroidery on Bulky Items (2021-10-07); Hat Tricks (2016-03-15); Headwear-Stitching Solutions (2021-04-17); How to Applique on Fleece (2012-08-28); How to Embroider on Denim (2013-10-29); How to Find Efficiencies in Your Embroidery Shop (2014-02-18; How to: No Need to Dread Metallic Commercial Embroidery Thre; Jacket Season: When, What, Where & How (2022-08-30); Machine Embroidery Needles 101 (2024-03-29); Making Impossible Embroidery Possible (2018-02-23); Monogramming on Fleece (2015-12-10); On Design: Animal Kingdom (2021-04-01); Perforate Athleticwear Properly (2017-03-30); Pointers for Appliqué (2016-09-07); Quality Control Starts Upfront (2015-10-20); Selecting the Correct Embroidery Backing (2023-08-10); Smooth Stitching (2019-08-23); Stitching the Changing Face of Fleece (2015-08-07); Success with Stock Designs (2015-04-15); The Facets of Fleecewear Embroidery (2017-07-06); The Lowdown on Logos (2015-09-22); Thread-Tension Troubleshooting (2022-01-31); Tips and Tricks for Better Embroidery (2018-08-29); Tips for Apparel Decorators on Embroidery Powers Plackets (2; Tips for Creating Eye-Catching Embroidery Artwork (2019-06-2; Top Tips for Creating Impactful Cap Designs (2021-04-30); Troubleshooting Common Embroidery Challenges (2024-02-08); Troubleshooting for Embroidery (2018-10-09); Understanding Alphabet and Font Options (2013-11-20); Untangling Metallic Threads (2014-02-25)
- **lindeegembroidery.com** (10 more): How to Resize Designs In Embrilliance Essentials (2011-07-26; So You Want to be a Digitizer (2010-09-06); Tips for Machine Embroidered Applique (2013-07-22); Understanding Jumps, Trims, & Connections in Embroidery Desi; What is Digitizing? (2009-08-06); Wilcom Hatch: Auto-digitizing—How to Convert artwork to an E; Wilcom Hatch: Beginner Digitizing with Auto Tools (2018-06-2; Wilcom Hatch: How to Create Separate Underlay (2019-07-27); Wilcom Hatch: How to Outline Lettering (2018-05-27); Wilcom Hatch: Knocking Off the Knockdown Stitch (2018-08-13)

**Tried and refused / missing (one attempt each, not worked around):**

| Site | URL tried | Result |
|---|---|---|
| impressionsmagazine.com | https://impressionsmagazine.com/sitemap.xml | 403 (site) — articles themselves readable |
| forum.embroideres.com | https://forum.embroideres.com/sitemap.php | 403 |
| forum.embroideres.com | https://forum.embroideres.com/articles.html/articles/quality-benchmarks-for-machine-embroidery-overlapping-r149/ | 403 Cloudflare "Attention Required" |
| www.t-shirtforums.com | https://www.t-shirtforums.com/threads/general-rules-of-thumb-for-digitizing.730609/ | 202 proof-of-work bot challenge page |
| ignitiondrawing.com | https://ignitiondrawing.com/blog and https://ignitiondrawing.com/blog/corners-and-capping | 404 (blog not in the site map any more) |
| www.mrxstitch.com | HTML category page | 301 to apex host, not followed; REST API on www used instead |
| www.erichcampbell.com | https://www.erichcampbell.com/sitemap.xml | redirects to home page; REST API used instead |

## Corrections to earlier notes

Earlier files in this folder cited many of these pages from search excerpts only ([S]). Status after reading the pages:

| Earlier rule (file → rule) | Status | What the page actually says |
|---|---|---|
| pro_craft 4 and 17 — remove trims/jumps/colour changes not required by layering or registration; underlay before density (Campbell) | **Confirmed [V]** | "Only jump, trim, or change colors when maintaining registration or properly layering elements requires it"; use underlay to lift top stitching. [EC-tech] |
| pro_craft 5 — group same-colour objects into one tour (Images, efficiency) | **Confirmed [V]**, with a condition | "Back it up, then stack it up" — on a copy, then re-check layering and exposed travel. [IM-efficiency] |
| pro_craft 6 — on large/unstable/cap designs sew each outline right after its fill (Images, daunting designs) | **Confirmed [V]** | Quote about completing an outlined area "as a unit" and lettering on an unstable hat letter by letter. [IM-daunting] Also [IMP-lids], [IMP-caplet]. |
| pro_craft 24 — blend with 3 layers at 1/3 density, same angle, stitch length −15 %, darkest first at the edge | **Confirmed [V]**, source corrected | All parts are in Lee Caroselli-Barnes's Impressions articles (the earlier note cited a Graphics PRO page I could not reach): thirds and same angle [IMP-blending]; dark edge → light centre [IMP-shading]; −15 % stitch length [IMP-thin]. Note she also uses the same three-layer build for *ordinary* fills, which other authors do not. |
| pro_craft 25 and 30 — satin for cylindrical forms, fill for flat; rough = random length, shiny = long regular (Campbell) | **Confirmed [V]** | [EC-dimension], [MX-dimension] |
| pro_craft 26 — foreground toward vertical, background toward horizontal | **Confirmed [V]** | "The closer the stitch is to the foreground, the more vertical it should be"; exceptions: water/ground stay flat, cumulus clouds vertical. [IMP-land] The earlier URLs (`/embroidery/process-techniques/...`) are not the live ones; live URLs are in the ledger. |
| pro_craft 27 — fur: short 4 mm, offset 0.5/0, random ~50 %; long 4–6 mm, offset 1/0, random 70–90 %; dark before light | **Confirmed [V]** exactly | Plus: no edge-run underlay, jagged edge, markings without underlay. [IMP-animals] |
| pro_craft 28 — feather or leaf: satin along barbs/veins | **Half confirmed, half corrected [V]** | Feather: satin angled along the barb, slight angle change between neighbours. [IMP-animals] Leaf: the page says two halves with *opposite* angles (herringbone) overlapping slightly — not "along the veins". [IMP-trees] |
| pro_craft 29 — realistic art: drop thin outlines | **Confirmed [V]** | [IMP-trees] |
| pro_craft 31 — eyes: "pupil first (overlapping the iris), highlight after" (Images portraits) | **Corrected [V]** for this page | The Images article's order is white of the eye → iris → black run outline and lashes → satin top lid **and pupil last**, joined to the outline to avoid trims. It says nothing about an eye highlight. The earlier wording may come from the other page cited with it (not reachable). [IM-portraits] |
| pro_craft 32 — faces: minimal shading, highlights only on eyes and nose tip; alternative view layered shading without underlay | **Confirmed [V]**, both views | JE [IMP-people]; JH 1.7 mm shading, no underlay [IM-portraits] |
| pro_craft 33 — avoid 45° on performancewear; "prefer 105–120°"; rotate 0°/90° fills off grain | **Partly confirmed [V]; partly unverified** | "Avoid ... a 45-degree stitch angle" is on the page. [IMP-perf] "105–120°" is not on any page I read. Campbell's 2026 figure is 15–20° off horizontal. [IMP-dis1] The forum part stays [S] (site refused). |
| pro_craft 10, 12, 19, 23, 40 — forum.embroideres.com "quality benchmarks" (tie-offs 1–1.5 mm, overlap ≥1 mm, ≥30° between touching fills, −10 % density) | **Not verifiable** | Site returned 403. They remain [S]. Nearest verified statements: overlap is set by measurement, up to about the full border width on unstable fabric [MX-pull]; density first, then underlay [IMP-dis2]. No verified numeric tie-off or minimum-angle-difference rule exists on the reachable sites. |
| pro_craft 21, 22 — T-ShirtForums: run below 1.3–1.5 mm, satin 1.3–6 (7–8) mm, fill above | **Not verifiable at source; numbers differ from verified authors** | Site returned a bot challenge. Verified figures: minimum reliable satin **1 mm** (three authors) [IM-abc] [IM-font] [IMP-caplet]; satin up to about 10–12 mm [MX-onlystitch] or 8 mm [IMP-outer]; fill not below about 5 mm wide [IMP-land]. Treat 1.3–1.5 mm as a more conservative forum figure. |
| pro_craft 11 — small letters: manual start, minimal ties placed a few stitches up the bar | **Not confirmed by the Impressions cap-lettering page** | That page only says the tie-in is digitized manually together with a centre-run underlay (stitch length about 1 mm) to control where the letter begins. [IMP-caplet] |
| curricula 26–27 — stack colours only if layering survives and no travel is exposed; pencil-lift = trim (Campbell) | **Confirmed [V]** | [EC-prod], [MX-pathing] |
| curricula 28 — letters under about 5 mm are unreliable | **Confirmed [V]** with the reason | 1 mm minimum satin + 0.8–1 mm minimum gap; a capital E is five rows. [IM-abc] |
| curricula 29 — build letters from strokes, do not trace outlines | **Confirmed [V]** | [IM-abc] |
| curricula 34 — same-spot defect = file; random = thread path/needle | **Confirmed [V]** | [IMP-dis1] |
| Earlier [S] citations of mrxstitch.com (/puckering/, /push-distortion/, /3-digitizing-truths/, /proficient-digitizing/, /digitizing-dimension/, /4-basic-digitizing-skills/) | **All read in full [V]** | Numbers now attached: pull 0.17–0.25 mm, push 0.13–0.20 mm, counters ≥ about 1 mm², mesh underlay → 25 % less density. |
| Earlier [S] citations of ignitiondrawing.com/blog (corners-and-capping, digitizing-animals, landscapes, trees, small-lettering guide) | **Source gone (404)**; content verified elsewhere | The same author's Impressions articles on the same subjects were read ([IMP-corners], [IMP-animals], [IMP-land], [IMP-trees]). Whether the texts are identical to the vanished blog posts is my assumption [?]. The small-lettering guide has no reachable equivalent. |
| Earlier [S] citations of lindeegembroidery.com (how-to-learn, how-to-analyze, why-test, got-puckers, year-of-the-dragon) | **Fetched; thin** | They contain checklists (outlines? underlay? compensation?), the reasons to repeat colours, and pucker causes, but almost no numbers. [LG-analyze] [LG-dragon] [LG-gotpuckers] |

## Rules that could be automated directly

Each rule is a threshold a program can apply or check. All are [V] at the linked page unless tagged otherwise. Where authors disagree, the rule names its author.

**Density and stitch limits**
1. IF thread is 40 wt THEN never generate satin or fill spacing below 0.40 mm in flat (non-foam) work; default 0.40–0.45 mm. [V] [MX-density] [V] [IMP-dis2] [V] [LG-density]
2. IF several layers overlap at the same angle THEN the *sum* of their densities must not exceed one 0.40 mm layer (e.g. 2 × 0.8 mm, 3 × 1.2 mm, 4 × 1.6 mm). [V] [MX-density] [V] [IM-blends]
3. IF thread is 60 wt THEN multiply stitch count by about 1.25 (spacing ≈ 0.32 mm) and allow minimum sizes 25 % smaller; IF 30 wt THEN about one third fewer stitches; IF 12 wt THEN spacing ≈ 0.9 mm; IF metallic THEN 0.38 mm fill / 0.35 mm satin and delete stitches under 0.5 mm. [V] [MX-threads] [V] [IM-artisan] [V] [IM-negative] (0.32 is my arithmetic [?])
4. IF thread and fabric are tone-on-tone THEN reduce coverage 35–40 % from full. [V] [IM-tee]
5. IF any stitch is shorter than the needle width THEN delete it, but never delete lock stitches. [V] [IMP-settings]
6. IF more than a handful of penetrations fall inside a 2 mm circle THEN flag as a knot/break risk regardless of row spacing. [V] [IMP-dis2] ("handful" unquantified in the source [?])
7. IF two parallel run lines are closer than 0.50 mm THEN they will read as solid — merge or delete one; IF a doubled line must stay double THEN keep ≥ 0.80 mm between. [V] [IMP-dis2]
8. IF column width shrinks (small lettering, scaled-down monogram) THEN lighten density progressively, reaching about 0.80 mm at the smallest columns (LCB). [V] [IMP-monograms]

**Stitch type by width**
9. IF local width < 1 mm THEN do not use satin (use 2–4 manual passes or a run); IF 1 mm ≤ width ≤ about 10 mm THEN satin; IF width > 8–12 mm THEN split satin or fill. [V] [IM-abc] [V] [IMP-dis2] [V] [MX-onlystitch] [V] [IMP-outer]
10. IF a fill region is narrower than about 5 mm THEN convert it to satin. [V] [IMP-land]
11. IF a gap or enclosed counter is under 0.8–1.0 mm THEN enlarge it to at least that, or it will close. [V] [IM-abc] [V] [IMP-dis2]
12. IF text is for workwear/bags and large THEN build letters as short-stitch fill + thin satin edge; IF smaller THEN split satin with a short maximum stitch length. [V] [IM-tough] [V] [EC-bags]
13. IF fabric is thin and a satin is long THEN use split satin. [V] [IM-puckering]

**Angles**
14. IF a fill will be bordered by satin running along its top/bottom THEN set the fill 15–20° off horizontal; never exactly parallel to the border's edge. [V] [IMP-dis1]
15. IF fabric is a knit or the item is a cap THEN do not use vertical fills or fine vertical run lines. [V] [IMP-dis1] [V] [IM-tee]
16. IF fabric is stretchy/performance THEN avoid a 45° single-layer fill. [V] [IMP-perf] [V] [IMP-dis1]
17. IF an object is background THEN bias its fill toward horizontal; IF foreground THEN toward vertical (JE); water and ground always near horizontal. [V] [IMP-land]
18. IF a top layer must blend into the layer below THEN use the same angle; IF it must stand out THEN use a different angle. [V] [IMP-blending]
19. IF two faces of one form (mountain, leaf halves) adjoin THEN give them opposite angles. [V] [IMP-land] [V] [IMP-trees]
20. IF neighbouring similar objects repeat (feathers, pixels) THEN vary the angle from one to the next (slightly for feathers; 90° for pixel blocks). [V] [IMP-animals] [V] [MX-pixel]

**Underlay**
21. IF object is a fill THEN underlay = tatami, inset ≥ 0.40 mm, spacing 3–4 mm, stitch length 3–4 mm, perpendicular to the top; IF fabric is unstable/textured THEN two such layers at ±45° to the top angle. [V] [IMP-dis2]
22. IF satin column is very narrow THEN centre run only (stitch length ≈ 1 mm on small text); IF wider THEN edge run; IF wider still or fabric lofty THEN edge run + zigzag/double zigzag. [V] [MX-underlay] [V] [IMP-caplet] [V] [IMP-settings]
23. IF lettering is ≥ 12.7 mm tall THEN include edge walk. [V] [IMP-settings]
24. IF coverage is sparse or letters sink THEN add/upgrade underlay before touching density; IF structural underlay is present THEN top density may drop up to 10 % (25 % with mesh in one test). [V] [MX-underlay] [V] [MX-puckering]
25. IF edge-run underlay shows outside the satin THEN raise automatic pull compensation or underlay inset, and shorten underlay stitch length on curves; do not delete it. [V] [IMP-dis2] [V] [IMP-settings]
26. IF object is fur/natural texture, a blend layer or a shading layer THEN no edge-run underlay (none at all for shading). [V] [IMP-animals] [V] [IM-portraits]
27. IF the design is run-stitch only THEN no underlay; add a basting box. [V] [LG-underlay]
28. IF fabric is stretchy and coverage large THEN prepend a centre-out starburst run underlay. [V] [MX-underlay] [V] [IM-puckering]
29. IF fabric is piqué THEN zigzag → double zigzag; IF sweatshirt fleece THEN double the underlay (double zigzag / double tatami); IF polar fleece THEN double satin underlay, edge run optional. [V] [IMP-difficult]

**Compensation**
30. IF satin on stable fabric THEN add 0.17–0.25 mm to width (total) along the stitch direction; IF sweatshirt fleece THEN 0.22–0.26 mm; IF caps/knits THEN more. [V] [MX-pull] [V] [IMP-difficult] [V] [IM-capsmadeira]
31. IF a satin or fill ends against a border in its push direction THEN stop it 0.17–0.20 mm short (push range 0.13–0.20 mm). [V] [IMP-dis1]
32. IF shape is a circle THEN pre-distort to an ellipse: wider along the stitch angle, shorter across it. [V] [IMP-dis1] [V] [MX-push]
33. IF a test sew-out shows gap g or overshoot o THEN change compensation by exactly g or o. [V] [MX-pull] [V] [IMP-dis1]
34. IF software offers proportional compensation and the object is small lettering THEN about 15 %. [V] [IMP-settings]
35. IF performancewear lettering THEN widen columns 10–15 % and shorten column ends 10–15 %. [V] [IMP-perf]
36. IF thin fabric and letter height < 5.6 mm (0.22 in) THEN delete underlay, widen columns 40 %, cut stitch count to 75 % (LCB). [V] [IMP-thin]
37. IF run outlines coincide exactly with fill edges in the file THEN flag "uncompensated". [V] [LG-outlines2]
38. IF fleece columns still sew thin THEN widen the shape, not only the compensation (keeps underlay near the edge). [V] [IMP-difficult]

**Overlap / knock-out**
39. IF a top object is a single satin layer over a fill THEN do not knock out the fill beneath; IF a large area lies fully under another large area THEN void it, leaving an overlap at the edges. [V] [IMP-dis2] [V] [LG-dense]
40. IF the fabric is unstable THEN let fills run under their borders by up to the full border width. [V] [MX-pull]
41. IF face design is large THEN cut holes in the skin fill for eyes and mouth; IF chest-size THEN not needed. [V] [IM-portraits]

**Corners and complex satin**
42. IF satin border ≤ 1.5 mm wide and corner obtuse THEN stitch corner to corner; IF corner acute THEN insert perpendicular angle lines near the corner (JE). [V] [IMP-corners]
43. IF lettering is small THEN join strokes with a cap; IF large THEN mitre (or overlap if the point stitches would exceed max length); IF mitre point stitches fall below the minimum stitch THEN use cap/overlap instead. [V] [IM-abc]
44. IF mitre overlap is set THEN larger on sweats/knits than on twill/nylon. [V] [IMP-corners]
45. IF inner radius of a satin curve is tight THEN enable short stitches or spread the angle transition. [V] [IMP-settings] [V] [MX-foam]
46. IF a closed satin outline is long and the item is a cap THEN split it into segments (e.g. four for a rectangle). [V] [IMP-lids]
47. IF large text has serifs THEN make each serif a separate satin ≥ 1 mm thick perpendicular to the stroke. [V] [IM-abc]

**Sequence and pathing**
48. IF item is a cap THEN order objects bottom-centre → up and out, letters from the centre seam outward, each fill followed by its own outline. [V] [EC-3things] [V] [IMP-caplet] [V] [IMP-lids]
49. IF fabric is unstable or the design large THEN order from the centre outward and never sequence an object so that it sews toward an already-sewn neighbour; accept extra travel/jumps. [V] [MX-puckering] [V] [IMP-dis2]
50. IF an outline must register on a fill THEN place it immediately after that fill (sub-design), even if a colour repeats. [V] [MX-demystified] [V] [IM-daunting] [V] [LG-outlines1]
51. IF colour grouping would break layering or expose a travel run THEN do not group. [V] [EC-prod] [V] [IM-efficiency]
52. IF two same-colour objects can be joined by a run hidden under a later object THEN travel instead of trimming; IF the detail is visually on top THEN jump. [V] [LG-jumps] [V] [MX-pathing]
53. IF a line-art path is traversed THEN never more than twice per segment; prefer bean stitch with start and end at opposite ends. [V] [IM-redwork] [V] [LG-redwork]
54. IF the object is foam THEN disable closest-join travel through columns. [V] [IMP-faux]
55. IF a flat element and a foam element coexist THEN flat first; IF foam text has an outline THEN outline first. [V] [MX-foam] [V] [IMP-caplet]
56. IF a patch THEN order = placement → tack-down → inner design → full-density border last. [V] [EC-patches] [V] [IM-nocatch]

**Fabric presets**
57. IF terry/high pile THEN add knock-down (0.6 mm spacing, 3.5 mm length, 45°, extend ≈ 2–3 mm) or light mesh (two passes 45°/135°, spacing 2–4 mm, length 3–4 mm, extend 1.5–2 mm) in garment-colour thread. [V] [EC-texture] [V] [IM-mesh]
58. IF ribbed knit THEN underlay must cross the ribs at an angle offset from the top stitching. [V] [EC-knithats]
59. IF cap front THEN design height ≤ about 63 mm (2.5 in) and width ≤ about 165 mm (6.5 in); if a satin edge would land on the centre seam THEN shift it fully on or off the seam. [V] [EC-headwear] [V] [IMP-caplet]
60. IF sweatshirt fleece THEN density +10–15 %; IF piqué THEN "slightly" more. [V] [IMP-difficult]

**Special techniques**
61. IF 3D foam THEN satin spacing 0.15–0.20 mm (start 0.18), close every open column end with a cap protruding ≈ 0.5 mm, add bridges ("planks") at every column junction and zigzag covers at sharp corners; stroke width 3–12.7 mm, gaps ≥ 3 mm. [V] [IMP-foam26] [V] [MX-foam] [V] [IM-3d]
62. IF fill over foam THEN add a satin border extending ≈ 0.8 mm beyond the fill and tilt the fill 10–12° off the border direction. [V] [IMP-foam26]
63. IF "faux foam" lettering THEN double zigzag 0.30 mm at 60 % width + double zigzag 0.30 mm at 80 % width + top satin 0.60 mm (LCB). [V] [IMP-faux]
64. IF patch satin border THEN width ≥ 3 mm, full density, edge walk + double zigzag underlay, outer edge 0.4–1 mm beyond the cut material, catching 2–3 mm of it. [V] [EC-patches] [V] [IM-nocatch] [V] [MX-patches]

**Subject presets**
65. IF short fur THEN tatami 4 mm, offset 0.5/0, random 50 %; IF long fur THEN 4–6 mm, offset 1/0, random 70–90 %; no edge run; darkest colour first. [V] [IMP-animals]
66. IF foliage mass THEN near-vertical random tatami (random ≈ 80 %) with a 0.6 mm jagged edge, never individual leaves. [V] [IMP-trees]
67. IF portrait THEN hair base 0.50 mm, skin 0.40 mm, mouth interior 0.60 mm, shading 1.7 mm without underlay, hair strands as 3 mm run, lashes ≥ 1.5 mm apart, nose line on one side only. [V] [IM-portraits]
68. IF wispy cloud or light background THEN about half density (≈ 0.8 mm). [V] [IMP-land] [V] [LG-density]

**Checks on a finished file**
69. IF a thread break repeats at the same stitch index across runs THEN classify as a file fault (short stitches / penetration cluster); IF random THEN machine. [V] [IMP-dis1]
70. IF the sewn piece cups along the dominant fill angle THEN reduce density in that angle and count same-angle layers. [V] [IMP-dis2]
71. IF trims > necessary pencil-lifts for the colour layout THEN re-path (typical saving 10–15 % of stitches). [V] [IM-efficiency]
72. IF a design is resized THEN re-test, and for satin work scale column width less than proportionally while lightening density. [V] [IMP-monograms] [V] [LG-outlines1]

<!-- link definitions for the source keys -->

[EC-tech]: https://www.erichcampbell.com/commercial-embroidery-digitizing-technical-considerations/
[EC-prod]: https://www.erichcampbell.com/digitize-embroidery-designs-productivity/
[EC-giants]: https://www.erichcampbell.com/from-the-archive-on-the-shoulders-of-giants-getting-your-digitizing-to-measure-up-to-the-masters/
[EC-texture]: https://www.erichcampbell.com/texture-machine-embroidery-towels-fleece-fur/
[EC-knithats]: https://www.erichcampbell.com/taming-texture-how-do-i-embroider-knit-hats-beanies-caps/
[EC-patches]: https://www.erichcampbell.com/how-to-make-patches-embroidery-machine/
[EC-headwear]: https://www.erichcampbell.com/designing-headwear/
[EC-3things]: https://www.erichcampbell.com/three-things-you-should-always-tell-your-embroidery-digitizer/
[EC-dimension]: https://www.erichcampbell.com/dimensional-digitizing-for-printwear-magazine/
[EC-postcards]: https://www.erichcampbell.com/satin-stitches-and-spanish-postcards/
[EC-contests]: https://www.erichcampbell.com/how-are-embroidery-digitizing-contests-judged/
[EC-vietnam]: https://www.erichcampbell.com/listening-to-our-veterans-vietnam-patch/
[EC-jackets]: https://www.erichcampbell.com/jumping-on-jacket-backs-conquering-the-fear-of-digitizing-daunting-designs/
[EC-bags]: https://www.erichcampbell.com/breaking-down-bags-embroidering-on-difficult-bags/
[MX-underlay]: https://mrxstitch.com/underlay/
[MX-density]: https://mrxstitch.com/density/
[MX-pull]: https://mrxstitch.com/pull-compensation/
[MX-push]: https://mrxstitch.com/push-distortion-in-digitizing/
[MX-pathing]: https://mrxstitch.com/pathing/
[MX-bean]: https://mrxstitch.com/bean-stitch/
[MX-onlystitch]: https://mrxstitch.com/the-only-stitch/
[MX-demystified]: https://mrxstitch.com/digitizing-demystified/
[MX-dimension]: https://mrxstitch.com/digitizing-dimension/
[MX-proficient]: https://mrxstitch.com/proficient-digitizing/
[MX-4skills]: https://mrxstitch.com/4-basic-digitizing-skills/
[MX-puckering]: https://mrxstitch.com/puckering/
[MX-foam]: https://mrxstitch.com/3d-foam-machine-embroidery/
[MX-trivial]: https://mrxstitch.com/three-trivial-details-that-made-the-difference-in-my-embroidery/
[MX-truths]: https://mrxstitch.com/3-digitizing-truths/
[MX-pixel]: https://mrxstitch.com/making-pixel-art-machine-embroidery/
[MX-threads]: https://mrxstitch.com/specialty-thread-tips/
[MX-patches]: https://mrxstitch.com/embroidery-patches/
[MX-plastic]: https://mrxstitch.com/embroidered-emblems-and-patches-from-plastic/
[MX-prep]: https://mrxstitch.com/prep-and-punch-drawing-and-embroidery-digitizing/
[IM-blends]: https://www.images-magazine.com/perfect-blends/
[IM-artisan]: https://www.images-magazine.com/automatic-artisan/
[IM-abc]: https://www.images-magazine.com/as-easy-as-abc/
[IM-hardhats]: https://www.images-magazine.com/hard-hats/
[IM-efficiency]: https://www.images-magazine.com/efficiency-in-digitising/
[IM-daunting]: https://www.images-magazine.com/how-to-digitise-daunting-designs/
[IM-portraits]: https://www.images-magazine.com/digitising-embroidery-portraits/
[IM-tee]: https://www.images-magazine.com/tee-is-for-tricky/
[IM-textured]: https://www.images-magazine.com/getting-creative-with-textured-fills/
[IM-puckering]: https://www.images-magazine.com/time-to-stop-puckering-up/
[IM-talk]: https://www.images-magazine.com/its-good-to-talk/
[IM-tough]: https://www.images-magazine.com/when-the-going-gets-tough/
[IM-mesh]: https://www.images-magazine.com/the-light-mesh-fill-rescuing-designs-on-high-pile-fabrics/
[IM-3d]: https://www.images-magazine.com/3d-images/
[IM-raise]: https://www.images-magazine.com/raise-your-game/
[IM-newdim]: https://www.images-magazine.com/new-dimensions/
[IM-negative]: https://www.images-magazine.com/negative-space/
[IM-reducing]: https://www.images-magazine.com/reducing-stitch-counts/
[IM-font]: https://www.images-magazine.com/choosing-the-right-font-for-small-yet-legible-text-on-a-school-blazer/
[IM-capsmadeira]: https://www.images-magazine.com/cap-embroidery-tips-from-madeira-uk/
[IM-performance]: https://www.images-magazine.com/the-art-of-embroidering-on-performancewear/
[IM-knits]: https://www.images-magazine.com/embroidery-tips-for-knits/
[IM-cushions]: https://www.images-magazine.com/creative-cushions/
[IM-dragon]: https://www.images-magazine.com/anatomy-of-an-embroidery-chinese-dragon/
[IM-macaw]: https://www.images-magazine.com/anatomy-of-an-embroidery-8/
[IM-trousers]: https://www.images-magazine.com/tips-for-trouser-decoration/
[IM-redwork]: https://www.images-magazine.com/seeing-red-step-by-step-guide-to-redwork-embroidery/
[IM-nocatch]: https://www.images-magazine.com/no-catch-patches/
[IM-fire]: https://www.images-magazine.com/playing-with-fire-using-the-wilcom-multi-blend-tool/
[IM-splitting]: https://www.images-magazine.com/splitting-up/
[IM-amazing]: https://www.images-magazine.com/amazing-fills-with-minimum-fuss/
[IM-standing]: https://www.images-magazine.com/standing-out-from-the-crowd/
[IMP-dis1]: https://impressionsmagazine.com/process-technique/isolating-embroidery-problems-digitizing-vs-execution-pull-push-distortion/168424/
[IMP-dis2]: https://impressionsmagazine.com/process-technique/preventing-embroidery-digitizing-disasters-part-2preventing-embroidery-digitizing-disasters-lettering-density-underlay-problems/169753/
[IMP-land]: https://impressionsmagazine.com/process-technique/digitizing-realistic-designs-part-1-landscapes/16289/
[IMP-trees]: https://impressionsmagazine.com/process-technique/digitizing-realistic-designs-part-2-trees-and-bushes/16286/
[IMP-animals]: https://impressionsmagazine.com/process-technique/digitizing-realistic-designs-part-3-animals/16283/
[IMP-people]: https://impressionsmagazine.com/process-technique/digitizing-realistic-designs-part-4-people/16280/
[IMP-corners]: https://impressionsmagazine.com/process-technique/embroidery-tips-for-corners-and-capping/16307/
[IMP-details]: https://impressionsmagazine.com/process-technique/digitizing-the-details/16244/
[IMP-pushpull13]: https://impressionsmagazine.com/process-technique/how-to-work-with-push-pull-compensation/16206/
[IMP-pushpull15]: https://impressionsmagazine.com/process-technique/anticipate-push-pull-in-designs/16265/
[IMP-small]: https://impressionsmagazine.com/process-technique/how-to-digitize-small-lettering/16215/
[IMP-micro]: https://impressionsmagazine.com/process-technique/mastering-micro-lettering/16301/
[IMP-caplet]: https://impressionsmagazine.com/process-technique/digitizing-lettering-for-caps/29138/
[IMP-faux]: https://impressionsmagazine.com/process-technique/puffy-letters-foam-vs-faux-foam/16256/
[IMP-foam26]: https://impressionsmagazine.com/process-technique/how-to-3d-custom-foam-machine-embroidery/170457/
[IMP-shading]: https://impressionsmagazine.com/process-technique/how-to-achieve-shading-in-embroidery/16209/
[IMP-blending]: https://impressionsmagazine.com/process-technique/the-art-of-successful-color-blending/16212/
[IMP-settings]: https://impressionsmagazine.com/process-technique/use-software-settings-for-more-quality-embroidery/16328/
[IMP-thin]: https://impressionsmagazine.com/process-technique/digitizing-for-thin-fabrics/33806/
[IMP-thin2]: https://impressionsmagazine.com/process-technique/tips-for-digitizing-on-thin-fabrics/30438/
[IMP-difficult]: https://impressionsmagazine.com/process-technique/tips-for-digitizing-and-embroidering-difficult-fabrics/27324/
[IMP-lids]: https://impressionsmagazine.com/process-technique/working-with-the-limitations-of-lids/16235/
[IMP-monograms]: https://impressionsmagazine.com/process-technique/scaling-stock-monograms/26857/
[IMP-fonts]: https://impressionsmagazine.com/process-technique/font-secrets/16238/
[IMP-perf]: https://impressionsmagazine.com/process-technique/how-to-embroider-on-performancewear/16374/
[IMP-outer]: https://impressionsmagazine.com/process-technique/high-flying-outerwear-embroidery/23299/
[IMP-jacketback]: https://impressionsmagazine.com/process-technique/tips-for-easy-jacket-back-embroidery/16274/
[IMP-patch1]: https://impressionsmagazine.com/process-technique/custom-patch-embroidery/16298/
[IMP-patch2]: https://impressionsmagazine.com/process-technique/tips-for-embroidering-patches/16304/
[IMP-applique]: https://impressionsmagazine.com/process-technique/pointers-for-appliqu/16277/
[IMP-101]: https://impressionsmagazine.com/process-technique/custom-machine-embroidery-digitizing-101-how-to/167083/
[LG-underlay]: https://lindeegembroidery.com/blog/item/machine-embroidery-basics-understanding-underlay
[LG-density]: https://lindeegembroidery.com/blog/item/embroidery-basics-understanding-density
[LG-swatch]: https://lindeegembroidery.com/blog/item/effects-of-stitch-length-density-on-stitch-count
[LG-outlines1]: https://lindeegembroidery.com/blog/item/do-your-outlines-ever-look-like-this
[LG-outlines2]: https://lindeegembroidery.com/blog/item/why-are-my-outlines-off-on-my-embroidery-design
[LG-shrink]: https://lindeegembroidery.com/blog/item/does-machine-embroidery-shrink-fabric
[LG-dense]: https://lindeegembroidery.com/blog/item/7-ways-to-deal-with-overly-dense-designs-2
[LG-jumps]: https://lindeegembroidery.com/blog/item/about-those-dreaded-jump-stitches-2
[LG-colorsort]: https://lindeegembroidery.com/blog/item/why-you-should-stop-color-sorting-every-design-2
[LG-redwork]: https://lindeegembroidery.com/blog/item/the-truth-about-redwork-designs-2
[LG-pucker]: https://lindeegembroidery.com/blog/item/why-does-my-embroidery-pucker
[LG-emboss]: https://lindeegembroidery.com/blog/item/embossed-monograms-for-towels-other-lofty-fabrics
[LG-dragon]: https://lindeegembroidery.com/blog/item/year-of-the-dragon
[LG-mailbag]: https://lindeegembroidery.com/blog/item/from-the-mailbag-questions-about-digitizing-2
[LG-analyze]: https://lindeegembroidery.com/blog/item/how-to-analyze-an-embroidery-design
[LG-test]: https://lindeegembroidery.com/blog/item/why-test-embroidery-designs
[LG-gotpuckers]: https://lindeegembroidery.com/blog/item/got-puckers-9-professional-pointers-for-pucker-prevention
[LG-learn]: https://lindeegembroidery.com/blog/item/how-to-learn-to-digitize-machine-embroidery
