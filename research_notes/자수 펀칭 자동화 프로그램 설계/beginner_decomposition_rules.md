# Beginner digitizing ("punching") decision rules for splitting artwork into objects and layers

Scope: what beginner courses, software manuals and tutorials teach about **decomposition before stitches** — cleaning the artwork into shapes, deciding what is one object, what goes under what, merge vs split. Stitch parameters (density, compensation values, underlay types) are deliberately left out; see `pro_digitizer_workflow.md` and `stitch_parameters_and_physics.md`.

## How to read this file

Evidence tags on every rule:

- **[V]** read on the fetched page itself.
- **[S]** taken from a search-result excerpt only (the page itself was not opened).
- **[?]** my own inference or background knowledge, not sourced.

**Evidence status of this file: 0 rules are [V].** Every page fetch in this session failed (all tried hosts were outside the session's network allowlist: embroiderylegacy.com, edutechwiki.unige.ch, docs.wilcom.com, forum.embroideres.com, inkstitch.org, embroideryhoopstore.com). Everything sourced below is therefore **[S]**: it comes from search-engine excerpts, which are partly paraphrased by the search tool. Wording in quotation marks is "as rendered in the excerpt" and should be re-checked against the page before being quoted anywhere. Numbers are starting points taught to beginners, not standards.

Source-quality notes:

- Vendor help (Wilcom, BERNINA, Brother, mySewnet, Embird, Ink/Stitch) = most reliable for "what the tool does".
- Embroidery Legacy (John Deer), Hatch blog, Wilcom blog, Impressions, Ignition Drawing = teaching material by working digitizers.
- EduTech Wiki (Univ. of Geneva) = long hobbyist/academic tutorials for Stitch Era and Ink/Stitch; several years old.
- forum.embroideres.com "Quality benchmarks" = translated articles by Marina Belova; about 10 years old.
- hoopingstation.com / embroideryhoopstore.com / embroideryhooping.com = retailer blogs that re-write video tutorials; treat as secondary. "(attr. approx.)" means the excerpt did not tie the statement unambiguously to one URL.

---

## 1. Artwork analysis / planning: what to look at first, what counts as one object

- Plan before digitizing: "It is good practice to analyze and plan design shapes and stitching sequence in advance." [S] — [Wilcom help: Sequencing embroidery objects](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Modifying/combine/combine-12.htm); same text in [BERNINA help](https://softwarehelp.bernina.com/en/MainHelp/PART_Modifying/combine_objects/combine_objects-10.htm)
- First question taught: which objects are in front and which are behind. "You need to decide which objects are going to be in the front and which in the back"; then either digitize back objects first or resequence afterwards. [S] — [Hatch blog: Avoid the JUMP (kangaroo)](https://blog.hatchembroidery.com/avoid-the-jump-kangaroo-free-design/)
- Same rule from a forum article: a digitizer should look at a design and determine what is background and what is foreground, because that sets which thread sequence is laid down first. [S] — [Embroideres: Understanding layers](https://forum.embroideres.com/articles.html/articles/understanding-layers-in-machine-embroidery-digitizing-r335/)
- "With manual digitizing, you want to start with objects in the background and work toward objects in the foreground. It helps to develop a plan." [S] — [MyBERNINA DesignerPlus Mastery workbook](https://www.bernina.com/Bernina/media/BoA/Learn%20and%20Create/ebooks/2021/MyBERNINA-DesignerPlus-Mastery-111621.pdf) (attr. approx. — one of the MyBERNINA workbooks)
- "Find the objects that are furthest back in the design and start there." [S] — [Embroidery Legacy: monogram guide](https://embroiderylegacy.com/how-to-use-monogram-embroidery-design-fonts/)
- Mental model taught to beginners: a **sandwich / stack of stickers** — what you see on top is stitched last, what is at the bottom is stitched first; the first sticker placed gets covered by the rest. A practical variant ("backsequence"): digitize in the order you *see* (front to back), then reverse the sequence in one step. [S] — [ABDigitizing: Backsequence method](https://abdigitizing.com/backsequence-method-wilcom/) (commercial service blog)
- For complex designs the first step is "breaking the complete design into manageable layers". [S] — [Embroidery Legacy: How to Simplify Complex Designs (course page)](https://embroiderylegacy.com/?p=379211) (course description only; contents are paid)
- What the plan has to cover (Wilcom project write-ups): garment and fabric, colour sequence, desired look, most stitch-efficient path; and per project: sequence, tool choice, stitch type, connecting runs, underlay. [S] — [Wilcom blog: Planning a design (wine bottle)](https://productblog.wilcom.com/planning-a-designwine-bottle-project/); [Wilcom blog: Coffee cup project](https://wilcom.com/resources/blog/coffee-cup-project)
- Set the artwork to the final stitch size *before* any decision, and judge at 100 % / moderate zoom; "the smaller the size of the design, the less detail you can put into it". [S] — [Embroidery Legacy: logo guide](https://embroiderylegacy.com/how-to-digitize-a-logo-for-embroidery-step-by-step-guide/); [Embroidery Legacy: artwork](https://embroiderylegacy.com/embroidery-digitizing-artwork/)
- What an "object" is: an area for which stitches are generated according to one set of parameters (stitch type, density, fill settings). [S] — [EduTech Wiki: Concepts of computerized embroidery](https://edutechwiki.unige.ch/en/Concepts_of_computerized_embroidery)
- How commercial auto-digitizing frames the decomposition (useful as a template for our pipeline): (1) remove or keep background — background is omitted by default; (2) identify and trace objects; (3) choose stitch type per object; (4) set stitch directions; (5) reduce colours. Each image **colour** is classified as *fill*, *detail* or *omit*, and fills are sequenced first, details last. [S] — [Wilcom KB: Understanding auto-digitizing](https://help.wilcom.com/portal/en/kb/articles/autodigitizing-concept); [Wilcom help: Auto-digitize entire designs](https://docs.wilcom.com/embroiderystudio/27/en/OnlineHelp/Automatic/automatic/automatic-10.htm)
- "Trace by colour" starting rule: each shape should be a single solid colour and large enough to stitch (about 1 sq mm or more per the excerpt). [S] — [Wilcom help: Choosing suitable artwork](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Automatic/bitmaps/bitmaps-2.htm)
- Order of attention inside one design: "Large filled areas should be digitized first", then small regions, thin features, outlines last. [S] — [Embird Studio: Trace tool tutorial](https://www.embird.net/studio/manual/0800trace_tut.htm)
- For organic masses (a tree): outline the whole mass and mark the large areas first; choose one texture; do not attempt individual leaves. [S] — [Embroidery Legacy: Tree embroidery](https://embroiderylegacy.com/embroidery-digitizing-trees/)
- For portraits: pick "two or three things that help to define the subject"; less is more. [S] — [Embroidery Legacy: portrait guide](https://embroiderylegacy.com/embroidery-digitizing-people-portrait/)
- Beginner mistake named in several lists: skipping planning, and "stitching foreground elements before the background is established, which leads to overlapping problems". [S] — [Patreon: Top mistakes beginners make](https://www.patreon.com/posts/top-mistakes-157798745)

Not found: any source that states the "cut paper / construction paper" analogy verbatim (sandwich and sticker analogies were found instead).

---

## 2. When to MERGE shapes into one object vs SPLIT one shape into several

### Split

- **Split where a satin cannot be described by two rails.** In Ink/Stitch each satin must have exactly two rail sub-paths; letters like "A" and "B" cannot, so they are broken into two or more objects. Rails must point the same way; every rung must cross both rails once. [S] — [EduTech Wiki: InkStitch design letters](https://edutechwiki.unige.ch/en/InkStitch_-_design_letters); [EduTech Wiki: InkStitch satin columns](https://edutechwiki.unige.ch/en/InkStitch_-_satin_columns)
- **Split at sharp corners.** For letters with sharp turns, split the shape at the corner and give each stroke its own angle; a single block fans the satin around the corner and causes bulky "bunching". [S] — hoopingstation.com Wilcom lettering articles, e.g. [Digitizing sports logos in Wilcom](https://hoopingstation.com/blogs/articles/digitizing-sports-logos-in-wilcom-cleaner-letters-fewer-trims-and-better-stitch-outs-steelers-cardinals-falcons-dolphins) (attr. approx.)
- **Split where the stitch direction should change.** In the Wilcom wine-bottle project, separate red objects were made so the glass at the top and at the bottom of the bottle could have different stitch angles. [S] — [Wilcom blog: wine bottle](https://productblog.wilcom.com/planning-a-designwine-bottle-project/)
- Why splitting is needed for direction: a plain complex fill has one fixed stitch angle; several directions in one object are generally only possible in satin / turning-stitch objects (Wilcom "Complex Turning", "Fusion Fill" are the exceptions that handle branches as one object). [S] — [Embroideres: Digitizing complex shapes](https://forum.embroideres.com/articles.html/articles/quality-benchmarks-digitizing-complex-shapes-tips-and-tricks-r150/); [Wilcom help: Digitize free-form shapes](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/input/input-24.htm)
- **Leaf rule:** split a leaf into two halves along the midrib, one stitch-angle line per half; leaving a small gap between the halves lets pull form the vein without extra stitches. [S] — [HoopingStation: Wilcom leaf digitizing](https://hoopingstation.com/blogs/articles/wilcom-embroiderystudio-input-a-leaf-digitizing-clean-satin-stems-smooth-curves-and-zero-gap-veins)
- **Landscape rule:** break a mountain range into layers, separated either by a change of stitch direction or of stitch pattern. [S] — [Ignition Drawing: Digitizing landscapes](https://www.ignitiondrawing.com/blog/Learn-from-the-Pros/PgrID/385/PageID/3/artmid/384/articleid/6)
- **Split off the thin parts of a filled region.** In the Embird smiley example the white of the eyes was deliberately left out of the fill pass "because they will look better as columns than fills". [S] — [Embird: Trace tool tutorial](https://www.embird.net/studio/manual/0800trace_tut.htm)
- **Too wide for satin → redesign.** Above about 8–10 mm satin stitches may be loose; use a pattern, *overlapping satin columns*, or a satin/fill area instead. A too-large satin design is converted to "fill + satin borders". [S] — [mySewnet help: Satin column](https://softwarehelp.mysewnet.com/MSW/100/Digitizing/Topics/Satin_Column.htm); [EduTech Wiki: from satin columns to fills with satin borders](https://edutechwiki.unige.ch/en/InkStitch_-_from_satin_columns_to_fills_with_satin_borders)
- Tool support for splitting satin shapes exists in pro software (Tajima "Auto Breakup" slices a satin-path segment and adds angle lines). [S] — [Embroidery Legacy / Tajima user guide](https://embroiderylegacy.com/wp-content/uploads/2025/08/ELDUserGuide.pdf)

### Merge / keep as one

- **Keep separate when colour, angle or properties differ; merge only when they are identical.** Hatch flower example: overlap the petals slightly and answer "No" to the merge prompt so each petal keeps its own colour, angle and properties. [S] — [Hatch blog: Digitizing without artwork](https://hatchembroidery.com/resources/blog/digitizing-without-artwork-is-easy-with-hatch-embroidery) (attr. approx.)
- **Do not model every small repeated element; merge the cluster into one textured region.** One texture for foliage instead of individual leaves; an embossed pattern fill that turns with the stitch angle instead of digitizing each wing feather. [S] — [Embroidery Legacy: trees](https://embroiderylegacy.com/embroidery-digitizing-trees/); [Hatch blog: King Parrot](https://blog.hatchembroidery.com/digitizing-animals-with-hatch-embroidery-free-king-parrot-design/)
- **Delete, don't repair, the tiny pieces.** "Do not try to repair every vector! Simply kill smaller and badly shaped ones"; delete all tiny vectors and simplify the rest before generating stitches. [S] — [EduTech Wiki: Stitch Era complex vector images](https://edutechwiki.unige.ch/en/Stitch_Era_-_digitizing_complex_vector_images); [Stitch Era complex bitmap images](https://edutechwiki.unige.ch/en/Stitch_Era_-_digitizing_complex_bitmap_images)
- Keep the number of segments inside one fill object low; put start and finish points on opposite sides of the shape. Wilcom adds: with entry and exit opposite each other, the stitch angle should be perpendicular to the line joining them to minimise travel runs. [S] — [Embroideres: Digitizing complex shapes](https://forum.embroideres.com/articles.html/articles/quality-benchmarks-digitizing-complex-shapes-tips-and-tricks-r150/); [Wilcom help: free-form shapes](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/input/input-24.htm)
- Reduce the number of overlaps to one per object where possible. [S] — [Embroideres: Digitizing complex shapes](https://forum.embroideres.com/articles.html/articles/quality-benchmarks-digitizing-complex-shapes-tips-and-tricks-r150/)
- A satin with both wide and narrow sections can stay one object (handled with edge-walk underlay); it does not have to be split just because width varies. [S] — [mySewnet help](https://softwarehelp.mysewnet.com/MSW/100/Digitizing/Topics/Satin_Column.htm) (attr. approx.)
- Boundaries inside one complex shape must not overlap or intersect (a hard validity rule for any object). [S] — [Wilcom help: free-form shapes](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/input/input-24.htm)
- Same-colour objects that touch or overlap are joined into one continuously sewn group ("branching") — already covered in `pro_digitizer_workflow.md` §6.

Not found: an explicit beginner rule for splitting a satin at a T- or Y-junction (which branch is continuous, which one butts in), and any numeric threshold for "merge tiny piece into neighbour" other than the Wilcom ~1 sq mm figure and the POD minimum widths in §4.

---

## 3. What goes UNDER what: continuous background vs. cut hole; overlap; max layers

### Leave it layered, or cut a hole?

- **Stacking limit (sources disagree on the number, agree on the principle):**
  - "Don't use more than 2 layers of full density stitches"; remove the underlay of areas stitched on top of others. [S] — [EduTech Wiki: Stitch Era complex bitmap images](https://edutechwiki.unige.ch/en/Stitch_Era_-_digitizing_complex_bitmap_images)
  - "After 3–4 dense layers, the embroidery will become bullet-proof, you may get a nest, or you could damage the needle"; stacked vector graphics are "not stitchable" until flattened. [S] — [EduTech Wiki: Stitch Era complex vector images](https://edutechwiki.unige.ch/en/Stitch_Era_-_digitizing_complex_vector_images)
  - Never embroider more than two *wide* layers; for small features (eyes, mouth, necklace) at most two overlapping layers. [S] — [EduTech Wiki: InkStitch emoji embroidery](https://edutechwiki.unige.ch/en/InkStitch_-_emoji_embroidery)
  - Opposite practice: a Janome representative quoted in a forum thread "rarely if ever removes overlaps. Unless you are getting past three layers of fill type stitching, it is not necessary." [S] — [Embroideres forum thread](https://forum.embroideres.com/forums/topic/2742-wilcom-digitizer-v5-noob-need-help/) (single user report, attr. approx.)
- **Count layers including underlay.** Each object has an underlay plus a top layer, so four stacked objects can mean eight layers. First remedy: drop the underlay of the upper objects ("our first layer can function as our foundation"), preferably with tatami; second remedy: lower the density of the layers. [S] — [Embroidery Legacy: performance wear](https://embroiderylegacy.com/how-to-embroider-on-performance-wear/); [Embroidery Legacy: pathing](https://embroiderylegacy.com/pathing-design-embroidery-digitizing/)
- **Do not cut holes under small things.**
  - Cutting holes in the base for lettering is called a common mistake: it destabilises the foundation ("pulling bricks out") and creates more stitches. [S] — [Embroidery Legacy: pathing](https://embroiderylegacy.com/pathing-design-embroidery-digitizing/)
  - "Cookie cutter" removal of fill under small overlying stitching lines up fill edges with spots of extreme 3D density and adds travel stitches; prefer lower top density, less layering, underlay instead of density. [S] — [Impressions: Preventing digitizing disasters, part 2](https://impressionsmagazine.com/process-technique/preventing-embroidery-digitizing-disasters-part-2preventing-embroidery-digitizing-disasters-lettering-density-underlay-problems/169753/)
  - "Place a fill of tatami stitches under the text to support the overlying satin stitches, and the result is better." [S] — [PI World: designs with letters](https://www.piworld.com/embroidery-digitizing-tips-on-creating-designs-with-letters/all)
  - Thin openings in a traced fill ("too thin for practical embroidery") are simply deleted, i.e. the fill runs continuously under the thin detail. [S] — [Embird: Trace tool tutorial](https://www.embird.net/studio/manual/0800trace_tut.htm)
- **Do cut when a large area fully covers another large area.**
  - Brother: "By specifying hole sewing, the stitching in overlapping regions will not be sewn twice"; only possible when one region completely encloses another. Taught in Tutorial 1, step 3 of the PE-DESIGN 11 manual. [S] — [Brother PE-DESIGN 8 manual p.170](https://www.manualowl.com/m/Brother%20International/PE-DESIGN-8/Manual/606333?page=170); [PE-DESIGN 11 manual](https://support.brother.com/g/s/hf/htmldoc/ped/im/ped11/en/PED11_EN)
  - Wilcom/Hatch/BERNINA "Remove Overlaps": the top object is the "cutter"; a *cutting overlap* is always kept between cut object and cutter to prevent gaps and is adjusted per fabric. [S] — [Wilcom help: Removing underlying stitching](https://docs.wilcom.com/embroiderystudio/27/en/OnlineHelp/Quality/quality/quality-2.htm)
  - Back-to-front flattening with the Difference operation (duplicate the top object, subtract it from the one beneath), then outset some paths slightly so pieces still overlap. [S] — [EduTech Wiki: InkStitch emoji embroidery](https://edutechwiki.unige.ch/en/InkStitch_-_emoji_embroidery)
  - Embrilliance FAQ: digitize only the parts of objects that will be stitched; where elements overlap, skip the parts that will not show. [S] — [Embrilliance StitchArtist FAQ](https://www.embroidery.com/FAQ-Digitize-from-artwork-StitchArtist)
- **Built-in exceptions in the commercial "remove overlaps" logic** (i.e. when the tool itself refuses to cut — good default rules):
  - stitches under *narrow sections* of the cutter are not removed; a "minimum object width" setting excludes borders and details from acting as cutters; [S]
  - cutters with stitch spacing over 1.00 mm, and see-through fills (pattern, lacework, gradient…) do not cut what is below them; [S]
  - lettering cannot be cut (but can cut); a "minimum fragment" size removes slivers left after cutting. [S]
  - — [Wilcom help: Removing underlying stitching](https://docs.wilcom.com/embroiderystudio/27/en/OnlineHelp/Quality/quality/quality-2.htm); [BERNINA help: remove overlaps](https://softwarehelp.bernina.com/en/MainHelp/PART_Modifying/edit_objects/edit_objects-18.htm)
- Auto-digitized files usually contain *no* overlaps, so they must be added back. [S] — [Univ. of Illinois: Editing a digitized embroidery file](https://art.illinois.edu/tutorial-editing-a-digitized-embroidery-file/)

### How much overlap

- Touching without overlap is bad in two ways: many stitches land on the shared border (stiff), and gaps open; "some overlap is usually better", particularly in the pull direction. [S] — [EduTech Wiki: Stitch Era vector images](https://edutechwiki.unige.ch/en/Stitch_Era_-_creating_embroidery_from_vector_images)
- Usual advice: overlap neighbouring objects by at least 1–2 mm; when joining two objects by hand, no less than 1 mm; expressed in stitches: at least 2 rows for fills, at least 2 stitches for satins. [S] — [Embroideres: Overlapping of neighbouring objects](https://forum.embroideres.com/articles.html/articles/quality-benchmarks-overlapping-of-the-neighboring-objects-r149/)
- Embird worked example uses an overlay of 0.3 mm for small traced regions and shrinks the holes of the base fill slightly (Offset > Expand). [S] — [Embird: Trace tool tutorial](https://www.embird.net/studio/manual/0800trace_tut.htm)
- Wilcom's default overlap for Flatten/Divide shaping operations is 0.50 mm (range 0–5 mm). [S] — Wilcom help, shaping/overlap page (attr. approx.; default for the Remove Overlaps "cutting overlap" itself was not found)
- A retailer tutorial raises the Remove Overlaps buffer to 0.80–1.00 mm when gaps appear between fill and border. [S] — hoopingstation.com (attr. approx.)
- Fill under a satin outline: "place a lighter fill under the outline, then overlap the fill slightly under the satin edge". [S] — [Embroidery Legacy: anime guide](https://embroiderylegacy.com/embroidery-digitizing-how-to-anime-designs/). (30–40 % of the satin width is already recorded in `pro_digitizer_workflow.md` §7.)
- Direction-dependent exception: if two touching objects have stitches running the *same* direction, leave a gap of at least 2 rows instead of an overlap (push closes it); if directions are perpendicular no such deformation occurs. [S] — [Embroideres: Overlapping of neighbouring objects](https://forum.embroideres.com/articles.html/articles/quality-benchmarks-overlapping-of-the-neighboring-objects-r149/)
- Which side goes under: the earlier-sewn object is extended under the later one; choose the order so the **lighter colour is sewn first and the darker one covers the overlap**. [S] — [Wilcom blog: wine bottle](https://productblog.wilcom.com/planning-a-designwine-bottle-project/)
- Use the layers in front to hide travel runs and connections between same-colour objects ("connections between yellow objects can be hidden beneath red objects when yellow is sewn first"). [S] — [Embird: mask tutorial](https://www.embird.net/studio/manual/0450mask.htm); [Embroideres: Understanding layers](https://forum.embroideres.com/articles.html/articles/understanding-layers-in-machine-embroidery-digitizing-r335/)

### Extra bottom layers that are added on purpose

- A light open fill under the whole design (knockdown / laydown / "global underlay") for pile or textured fabric: slightly larger than the design, fabric-coloured, open spacing; less useful under an already fully filled design. [S] — [Ignition Drawing: Why a knockdown stitch](https://www.ignitiondrawing.com/blog/why-a-knockdown-stitch); [Echidna: Knockdown stitches explained](https://www.echidnasewing.com.au/article/digitizing/knockdown-stitches-explained/); Ink/Stitch has this as a tool: [Ink/Stitch fill tools](https://inkstitch.org/docs/fill-tools/)

---

## 4. Simplifying artwork for embroidery

### Colours

- Reduce colours **before** vectorizing; reduce to at most about twice the number of colours you plan to stitch, then merge down to the real thread colours; "be as aggressive as you can". [S] — [EduTech Wiki: Stitch Era complex bitmap images](https://edutechwiki.unige.ch/en/Stitch_Era_-_digitizing_complex_bitmap_images)
- Image clean-up steps in order: remove anti-aliasing, noise and dithering → merge shades into solid blocks → sharpen outlines. For "outlined images", every area enclosed by a black outline becomes one colour. [S] — [Wilcom help: Image preparation techniques](https://docs.wilcom.com/embroiderystudio/27/en/OnlineHelp/Automatic/bitmaps/bitmaps-3.htm); [Wilcom help: Prepare bitmaps](https://docs.wilcom.com/embroiderystudio/27/en/OnlineHelp/Automatic/automatic/automatic-4.htm)
- Target colour counts: POD services allow up to 6 thread colours per design; Wilcom photo guidance: 5–6 grey shades, 7–10 colours for a simple colour photo, 14–16 for complex, ceiling about 20 "because every thread change counts". [S] — [Printful](https://support.printful.com/hc/en-us/articles/41396531405457); [Wilcom help: Preparing photos](https://docs.wilcom.com/embroiderystudio/26/en/OnlineHelp/Automatic/automatic_photos/Preparing_photos_for_auto-digitizing.htm)
- Unify similar colours and sort objects by colour (single-needle machines). [S] — [EduTech Wiki: InkStitch emoji embroidery](https://edutechwiki.unige.ch/en/InkStitch_-_emoji_embroidery)
- Good auto-digitizing input: "simple, clear image, few colors, not shaded colors, and crisp outlines". [S] — [Hatch blog: Auto-digitizing tools](https://hatchembroidery.com/resources/blog/feature-focus-hatch-auto-digitizing-tools)

### Small details, thin lines, gaps

- "If a detail only reads when zoomed in, it likely won't survive being stitched." Remove micro-details; thicken hairline strokes; keep stroke thickness consistent; avoid tightly stacked micro-elements. [S] — [Embroidery Legacy: artwork](https://embroiderylegacy.com/embroidery-digitizing-artwork/)
- Intake minima used by POD vendors: line/shape thickness ≥ 0.05" (≈1.27 mm; Inkthreadable 1.25 mm), shape thickness up to 0.5" (12.7 mm), text height ≥ 0.25" (6.35 mm); smaller elements "may be automatically enlarged or simplified", or "removed entirely". [S] — [Printify](https://help.printify.com/hc/en-us/articles/4483608843921); [Printful](https://support.printful.com/hc/en-us/articles/41396531405457); [Inkthreadable](https://help.inkthreadable.co.uk/en/articles/598083-embroidery-design-guidelines)
- Tiny gaps / thin negative spaces used to separate details "may fill in or merge during stitching" → close them (fill with solid colour) or widen them. [S] — [Printful](https://support.printful.com/hc/en-us/articles/41396531405457); [CustomCat guidelines](https://customcat.com/wp-content/uploads/2021/03/Design-Guidelines-Best-Practices-Embroidery-3-1-21.pdf)
- Vector clean-up: delete every tiny vector (thousands of little vectors are "a nightmare"); remember that a "remove holes" pass does not remove small *areas* — do both. Ink/Stitch's fill-repair tool deletes pieces too small to embroider and (v3.3) removes elements and holes below a threshold. [S] — [EduTech Wiki: Stitch Era complex bitmap images](https://edutechwiki.unige.ch/en/Stitch_Era_-_digitizing_complex_bitmap_images); [Ink/Stitch fill tools](https://inkstitch.org/docs/fill-tools/)
- Korean vendor wording (same rule): putting complex elements into a small size makes "선이 붙고 글자가 흐려집니다"; remove thin lines and small ornaments and keep only the core shape. [S] — [미소 블로그: 자수 로고 크기 정하기](https://miso.kr/blog/thread/%EC%9E%90%EC%88%98-%EB%A1%9C%EA%B3%A0-%ED%81%AC%EA%B8%B0-%EC%A0%95%ED%95%98%EA%B8%B0-%EA%BF%80%ED%8C%81)

### Gradients, shadows, backgrounds

- Remove textures, shadows, gradients and clutter behind the subject. [S] — [Embroidery Legacy: artwork](https://embroiderylegacy.com/embroidery-digitizing-artwork/)
- Gradients, blends and subtle shading "can't be stitched accurately" → flatten to solid colours. [S] — [Printful](https://support.printful.com/hc/en-us/articles/41396531405457)
- If shading is kept: reduce it to about three shades (light / medium / dark) laid as layers at roughly one-third of normal density each; "100 % density on each layer will not work". Hatch pet guide: 3–5 shades of one colour family, dark base first, lighter on top. [S] — [GRAPHICS PRO: colour gradients with thread](https://graphics-pro.com/?p=95632) (attr. approx.); [Hatch blog: Digitizing animals](https://hatchembroidery.com/resources/blog/digitizing-animals-with-hatch-creative-ways)
- Image background is omitted by default. [S] — [Wilcom help: Auto-digitize entire designs](https://docs.wilcom.com/embroiderystudio/27/en/OnlineHelp/Automatic/automatic/automatic-10.htm)

### Outlines and text

- Treat artwork outlines as their own layer: trace all black outlines at once, as the last step, and keep them at the top of the sewing order. [S] — [Embird: Trace tool tutorial](https://www.embird.net/studio/manual/0800trace_tut.htm)
- Outlines are generated only for the visible (top) parts of shapes; hidden parts are ignored. [S] — [Embird: Auto outline](https://www.embird.net/studio/manual/0900autooutline.htm)
- A border too narrow for a satin column becomes a backstitch/run line. [S] — [Wilcom blog: wine bottle](https://productblog.wilcom.com/planning-a-designwine-bottle-project/)
- For organic subjects the drawn outline may be removed altogether (tree: remove outlines, add only the visible branches as a 2 mm steil). [S] — [Embroidery Legacy: trees](https://embroiderylegacy.com/embroidery-digitizing-trees/)
- In cartoon/patch style the black satin outline is what defines the look and hides slightly messy fill edges underneath. [S] — [EmbroideryHoopStore: cartoon patch (toad)](https://embroideryhoopstore.com/blogs/articles/digitizing-a-cartoon-patch-in-wilcom-building-clean-tatami-fills-and-crisp-satin-outlines-toad-case-study)
- Small text: a similar built-in embroidery font usually stitches better than tracing thin artwork type; connect letters where possible to avoid trims. [S] — [Embroidery Legacy: logo guide](https://embroiderylegacy.com/how-to-digitize-a-logo-for-embroidery-step-by-step-guide/)

---

## 5. Fill vs satin vs run by what the object is / its shape

- Shape classes used by Wilcom's own tools (a ready-made taxonomy):
  - large areas → tatami fill (with or without holes);
  - narrow column shapes → turning satin;
  - narrow lines → centerline run;
  - boundaries of shapes → outline run. [S] — [Wilcom help: Auto-digitize individual shapes](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Automatic/automatic/automatic-11.htm)
- Manual input tools map to shape classes too: Column A = columns of varying width and stitch angle; Column B = asymmetrical columns whose two sides differ; Column C = borders/columns of fixed width; Complex Fill = free shapes with one fixed angle; Complex Turning = free shapes with turning angles. [S] — [Wilcom help: Digitizing irregular columns](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/input/input-19.htm); [free-form shapes](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/input/input-24.htm)
- Two-way split taught in a university beginner tutorial: **Fill** for large colour shapes; **Detail** for line work, small text, outlines. [S] — [Univ. of Illinois: sample embroidery project](https://art.illinois.edu/about/resources-for-current-students/facilities/digital-labs/tutorials-templates/tutorial-start-here-sample-embroidery-project/)
- Outlines / borders: satin for heavier borders of even thickness; run for fine lines; a weak run outline is strengthened by a second or third pass; too narrow for satin → backstitch/run. Cartoon/anime outlines → satin (1–7 mm on wearables). [S] — [BERNINA help: outlines with satin](https://softwarehelp.bernina.com/en/MainHelp/PART_Digitizing/stitches/stitches-9.htm); [Wilcom blog: wine bottle](https://productblog.wilcom.com/planning-a-designwine-bottle-project/); [Embroidery Legacy: anime](https://embroiderylegacy.com/embroidery-digitizing-how-to-anime-designs/)
- Lettering: satin, no fills. [S] — [EduTech Wiki: InkStitch design letters](https://edutechwiki.unige.ch/en/InkStitch_-_design_letters)
- Fill stitch on narrow/thin areas (small letters, thin lines) causes puckering and thread build-up → satin or run there. [S] — [Patreon: Top mistakes beginners make](https://www.patreon.com/posts/top-mistakes-157798745)
- Thin regions inside a face/fill (eye whites) → column rather than fill. [S] — [Embird: Trace tool tutorial](https://www.embird.net/studio/manual/0800trace_tut.htm)
- Small details and hidden connections → run. [S] — [Embroidery Legacy: anime](https://embroiderylegacy.com/embroidery-digitizing-how-to-anime-designs/)
- Fur / foliage → tatami with randomised offsets (so no regular pattern shows); short fur ≈ 4 mm stitch length, long fur 4–6 mm; "fuzzier" tatami patterns for squirrel/parrot bodies. [S] — [Impressions: Realistic designs pt 3, animals](https://impressionsmagazine.com/process-technique/digitizing-realistic-designs-part-3-animals/16283/); [Ignition Drawing: landscapes](https://www.ignitiondrawing.com/blog/Learn-from-the-Pros/PgrID/385/PageID/3/artmid/384/articleid/6); [Hatch blog: Cyril the squirrel](https://blog.hatchembroidery.com/cyril-the-squirrel/)
- Feathers → overlapping satin objects (order matters); edges of fur/feather objects → feathered/jagged satin edge rather than a clean edge. [S] — [Ignition Drawing: Digitizing animals](https://www.ignitiondrawing.com/blog/digitizing-animals) (attr. approx.); [Hatch blog: Digitizing animals](https://hatchembroidery.com/resources/blog/digitizing-animals-with-hatch-creative-ways)
- Face features: eye glimmer/highlight → small satin on top of the pupil; lid creases → single run lines; lip creases → bean stitch; line around lips → single run, kept light. [S] — [Embroidery Legacy: facial features](https://embroiderylegacy.com/embroidery-digitizing-realistic-facial-features/); [Embroidery Legacy: pet portrait](https://embroiderylegacy.com/embroidery-digitizing-pet-portrait/)
- Round / curled forms (chameleon tail tip, body) → contour, spiral or radial fill instead of a straight tatami. [S] — [Hatch blog: Carlo the chameleon](https://blog.hatchembroidery.com/digitizing-carlo-the-chameleon-downloadable-free-design/)
- Stitch-saving substitution ladder when a design is too heavy: run instead of satin, satin instead of tatami, and ask whether the detail is needed at all. [S] — [Embroidery Legacy: performance wear](https://embroiderylegacy.com/how-to-embroider-on-performance-wear/)

---

## 6. Stitch direction tied to the object's form

- Satin: stitches perpendicular to the outline/column; 90° between stitch and outline is "classical". [S] — [Univ. of Illinois: sample project](https://art.illinois.edu/about/resources-for-current-students/facilities/digital-labs/tutorials-templates/tutorial-start-here-sample-embroidery-project/); [Embroideres: Digitizing complex shapes](https://forum.embroideres.com/articles.html/articles/quality-benchmarks-digitizing-complex-shapes-tips-and-tricks-r150/)
- Depth rule: "vertical stitches look higher and horizontal stitches look flat" → background fill closer to horizontal, foreground subject angled / near-vertical; "the closer to the foreground, the more vertical the stitch". [S] — [Impressions: animals](https://impressionsmagazine.com/process-technique/digitizing-realistic-designs-part-3-animals/16283/); [Ignition Drawing: landscapes](https://www.ignitiondrawing.com/blog/Learn-from-the-Pros/PgrID/385/PageID/3/artmid/384/articleid/6)
- Fur: stitch angles follow the direction of fur growth ("consider how the fur lays"). [S] — [Hatch blog: Digitizing animals](https://hatchembroidery.com/resources/blog/digitizing-animals-with-hatch-creative-ways); [Impressions: animals](https://impressionsmagazine.com/process-technique/digitizing-realistic-designs-part-3-animals/16283/)
- Feathers: satin angle follows the barb of the feather; vary the angle slightly from one feather to the next. [S] — [Ignition Drawing: Digitizing animals](https://www.ignitiondrawing.com/blog/digitizing-animals) (attr. approx.)
- Leaves and petals: angle toward the growth point (leaf: the base at the stem; petals fan from the base). [S] — [Needle 'n Thread](https://www.needlenthread.com/2009/09/long-and-short-stitch-shading-lesson-6.html) (hand-embroidery source, attr. approx.); machine version = two halves with one angle line each, see §2.
- Trees/bushes: leafy tree fill more vertical; hedges and bushes 45°–90° "to give it loft". [S] — [Ignition Drawing: trees, leaves, grass and bushes](https://www.ignitiondrawing.com/blog/Digitizing-Trees-Leaves-Grass-and-Bushes)
- Curved bodies: bend the fill along the form (Hatch "Florentine effect" on squirrel and chameleon; "turn pattern based on stitch angle" on a wing). [S] — [Hatch blog: Cyril the squirrel](https://blog.hatchembroidery.com/cyril-the-squirrel/); [Hatch blog: King Parrot](https://blog.hatchembroidery.com/digitizing-animals-with-hatch-embroidery-free-king-parrot-design/)
- **Adjacent objects should not share an angle:**
  - same angle in adjacent fills → stitches interleave and the shared edge goes jagged; [S] — [Embird: digitizing tutorial 2](https://www.embird.net/machine-embroidery-tutorials/studio-next/hw_digitize_2.htm)
  - a different angle makes adjacent same-coloured objects read as separate and adds apparent volume; [S] — [Embroideres: Controlling the stitch angle](https://forum.embroideres.com/articles.html/articles/quality-benchmarks-controlling-the-stitch-angle-r177/)
  - two large touching colour blocks with the same angle "blend together visually". [S] — hoopingstation.com cartoon workflow (attr. approx.)
  - Conversely, regions meant to read as one surface share an angle (already in `pro_digitizer_workflow.md` §5).
- Don't let the software pick the angle by default — named as a beginner mistake. [S] — [Patreon: Top mistakes](https://www.patreon.com/posts/top-mistakes-157798745)
- Large fills: all stitches in one direction make the fabric buckle; angles at 45° or perpendicular to the fabric stretch are suggested. [S] — hoopingstation.com (attr. approx.)
- Lettering: many fills at exactly 45° or 90° reportedly pucker; shifting a few degrees helps. [S] — [Embroideres: Controlling the stitch angle](https://forum.embroideres.com/articles.html/articles/quality-benchmarks-controlling-the-stitch-angle-r177/) (low confidence — excerpt was indirect)
- Shading can be changed *without* changing direction by using blends (keeps the surface reading as one). [S] — [Ignition Drawing](https://ignitiondrawing.com/awards)

Not found: beginner rules for **hair** specifically (only fur and anime outlines), and nothing at all for **fabric folds / drapery**. No numeric minimum angle difference between neighbours.

---

## 7. Sequencing (only where it affects layer splitting)

- Background → foreground; fills first, details last (this is also the default of Wilcom's auto-digitizer). [S] — [Wilcom help: Auto-digitize entire designs](https://docs.wilcom.com/embroiderystudio/27/en/OnlineHelp/Automatic/automatic/automatic-10.htm)
- Logo: background fills first, then borders and text. [S] — [Embroidery Legacy: logo guide](https://embroiderylegacy.com/how-to-digitize-a-logo-for-embroidery-step-by-step-guide/)
- Fixed ends, flexible middle: keep the base fill at the very bottom and the black outlines at the very top of the order; reorder everything in between to minimise colour changes. [S] — [Embird: Trace tool tutorial](https://www.embird.net/studio/manual/0800trace_tut.htm)
- "If your border stitches first, the fill will push against it and cause a gap." [S] — hoopingstation.com (attr. approx.)
- Face details (eyes, nose, mouth) are the final objects so they sit cleanly above all fur layers. [S] — [Hatch blog: Digitizing animals](https://hatchembroidery.com/resources/blog/digitizing-animals-with-hatch-creative-ways)
- Colour-value order — two rules for two situations (not a real conflict, but they point opposite ways):
  - shading layers: darkest first, lighter on top (Hatch); "work from dark to light" (Embroidery Legacy trees); [S]
  - plain overlap between two solid areas: lighter first, so the darker covers the overlap (Wilcom wine bottle). [S]
- Spatial order: digitize from one side of the design to the other; bottom-up where possible; centre-out on unstable fabric. [S] — [Wilcom blog: simple tutorial](https://wilcom.com/resources/blog/simple-embroidery-digitizing-tutorial); [Wilcom blog: wine bottle](https://productblog.wilcom.com/planning-a-designwine-bottle-project/); [Embroideres: fleece](https://forum.embroideres.com/articles.html/articles/understanding-fleece-r194/)
- Registration vs colour changes: finish one section before jumping to another; for outlined letters, fill *and* border each letter before starting the next — "this adds color changes but allows less movement in the design and better registration". [S] — [Embroidery Legacy: problems](https://embroiderylegacy.com/embroidery-digitizing-problems-how-to-avoid/); [ASI: Edit away your embroidery issues](https://members.asicentral.com/news/how-to/february-2018/edit-away-your-embroidery-issues/)
- Within one colour, one vendor's order of stitch types: satin, then fill, then outlines. [S] — [mySewnet digitizing guide](https://softwarehelp.mysewnet.com/SampleGuides/100/mySewnetEmbroidery_DigitizingGuide_100.pdf) (attr. approx.)
- Ink/Stitch: stitch order = SVG stacking order (bottom of the list first); adjacent same-colour objects must be made adjacent in the SVG because the tool does not merge colours for you; goal while ordering is fewer jumps and fewer colour changes. [S] — [Ink/Stitch: workflow transcript](https://inkstitch.org/tutorials/resources/beginner-video-tutorials/08-workflow-transcript); [EduTech Wiki: InkStitch tips](https://edutechwiki.unige.ch/en/InkStitch_-_tips_and_trouble_shooting)
- Consequence for layer splitting [?]: the layer stack is a partial order (A covers B ⇒ B before A), and the colour grouping is only free *between* those constraints — exactly the Embird "fixed bottom, fixed top, reorder the middle" recipe.

---

## 8. Worked examples (object-by-object breakdowns)

All [S]; step lists are incomplete where the excerpt was cut.

1. **Smiley face — Embird Trace-tool tutorial** ([link](https://www.embird.net/studio/manual/0800trace_tut.htm)). (a) Trace the large yellow face fill first. (b) Look at each opening left in it: openings "too thin for practical embroidery" (e.g. the chin line) are deleted; thick parts of others are kept by node editing. (c) Shrink the remaining openings slightly (Offset > Expand) so the base fill overlaps what will sit in them. (d) Trace the small grey/white/red regions in "add" mode with ~0.3 mm overlay. (e) The whites of the eyes are left out of the fill pass and made as columns. (f) Trace all black outlines at once, last. (g) Re-order: yellow fill at the bottom, black outlines at the top, others grouped by colour.
2. **Wine bottle — Wilcom blog, John Wright** ([link](https://productblog.wilcom.com/planning-a-designwine-bottle-project/)). Work bottom-up (so the file can also go on a cap). Label (lighter) first, wine (darker) after, so the darker covers the overlap. Label and wine = Complex Fill / tatami. Glass at top and bottom = separate objects so they can have different stitch angles. Thin border round the label = backstitch, because it is too narrow for a satin column. Gaps between objects are bridged with run stitches to avoid trims.
3. **Coffee cup — Wilcom blog** ([link](https://wilcom.com/resources/blog/simple-embroidery-digitizing-tutorial)). Whole design from two tools: Single Run outline and Column A; planning points: sequence, tool choice, stitch type, connecting runs (travel under later objects), underlay; digitize from one side to the other.
4. **Furry dog — Hatch blog** ([link](https://hatchembroidery.com/resources/blog/digitizing-animals-with-hatch-creative-ways)). (a) Whole silhouette as one tatami base layer. (b) Shading objects on top in stages, darkest coat tone first, progressively lighter; 3–5 shades of one family; angles follow fur growth; feathered edges. (c) Eyes, nose, mouth last.
5. **Squirrel / chameleon / parrot — Hatch blog** ([squirrel](https://blog.hatchembroidery.com/cyril-the-squirrel/), [chameleon](https://blog.hatchembroidery.com/digitizing-carlo-the-chameleon-downloadable-free-design/), [parrot](https://blog.hatchembroidery.com/digitizing-animals-with-hatch-embroidery-free-king-parrot-design/)). Squirrel: global underlay → body outline as tatami with open spacing → larger body objects in fuzzy tatami patterns → darker and lighter shading objects → curved angles. Chameleon: global underlay under the pucker-prone tail → first body layer, branch, tail segments in tatami with curved angles → second body layer built from block (column) objects → contour fill, spiral at tail tip, satin, embossed texture for head and legs; single and triple run for lines. Parrot: fuzzy tatami body; wing as one pattern fill turned by stitch angle instead of separate feathers.
6. **Oak tree — Embroidery Legacy** ([link](https://embroiderylegacy.com/embroidery-digitizing-trees/)). Outline the mass and mark large areas → one foliage texture, dense fills vs open space → separate colour layers worked dark to light, objects overlapping so it reads as a tree "rather than a cluster of grapes" → remove outlines → branches and trunk last, only the visible branches, as 2 mm steil. Pines: define the darkest colour (the centre) first.
7. **Face features — Embroidery Legacy** ([link](https://embroiderylegacy.com/embroidery-digitizing-realistic-facial-features/), [pet eyes](https://embroiderylegacy.com/embroidery-digitizing-pet-portrait/)). Eye: eyelid opening → iris circle → pupil (overlapping the iris colour) → highlight after the pupil, off-centre, as satin → lid creases as run lines. Nose: main ridges; three values, light over the whole nose, then medium, then dark; black inside nostrils. Lips: neutral fill around/under the lips → shadows and highlights in three colours → creases in bean stitch → light single-run line round the lips.
8. **"Princess" emoji — EduTech Wiki, Ink/Stitch** ([link](https://edutechwiki.unige.ch/en/InkStitch_-_emoji_embroidery)). Take the SVG stack; go back to front; subtract each top object from what is beneath it (Difference); outset some paths so pieces overlap slightly; allow at most two overlapping layers for the small features; unify similar colours and sort by colour; optional: replace fills with satins, add contours, optimise jumps.
9. **Logo — Embroidery Legacy** ([link](https://embroiderylegacy.com/how-to-digitize-a-logo-for-embroidery-step-by-step-guide/)). Import and set final size (left chest 2.5–4" wide) → fabric settings → main shapes (satin for bold elements ≥ 1 mm, run for small details) → text (built-in font, 1–1.3 mm minimum stroke, join letters) → background fills before borders and text → test stitch.
10. **Leaf — Wilcom, via HoopingStation** ([link](https://hoopingstation.com/blogs/articles/wilcom-embroiderystudio-input-a-leaf-digitizing-clean-satin-stems-smooth-curves-and-zero-gap-veins)). Left half, right half, one angle line each; gap in the middle forms the vein; satin stem.
11. **Cartoon toad patch — Wilcom, via EmbroideryHoopStore** ([link](https://embroideryhoopstore.com/blogs/articles/digitizing-a-cartoon-patch-in-wilcom-building-clean-tatami-fills-and-crisp-satin-outlines-toad-case-study)). Tatami fills for cap, face, clothing; black satin outline traced last with a column tool and covering the fill edges. (Step order beyond that not visible.)

Not found: a full beginner walkthrough of a sports **mascot** specifically, with every object listed.

---

## 9. Checklists, worksheets, "digitizing plan" templates

- **Artwork go/no-go checklist** (Embroidery Legacy, "How to spot bad embroidery artwork"): clean outlines; limited tiny details; strong contrast; simple shapes; text legible at final size; consistent stroke thickness; few tightly stacked micro-elements; checked at intended dimensions. "If you can't confidently say yes to most of these, expect to clean up the art first." [S] — [Embroidery Legacy: artwork](https://embroiderylegacy.com/embroidery-digitizing-artwork/)
- **Terms-of-reference checklist** (Marina Belova): the image; its size; the material; placement on the item; number of colours; thread type and thickness; stabilisers; customer preferences; deadline. [S] — [Embroideres: Checklist of a machine embroidery design creator](https://forum.embroideres.com/articles.html/articles/checklist-of-a-machine-embroidery-design-creator%C2%A0-r211/)
- **Digitizing 101 cheat sheet** (Embroidery Legacy; free PDF): sections = what digitizing is, the 3 stitch types, density, underlay, distortion, registration, pathing/mapping, colour changes and trims. It is a theory summary, not a per-design planning form. [S] — [PDF](https://embroiderylegacy.com/wp-content/uploads/2025/09/Digitizing-101-Cheat-Sheet-2025.pdf)
- **Per-project plan headings** used in Wilcom's beginner projects: sequence; tool choice; stitch type; connecting runs; underlay. [S] — [Wilcom blog: Coffee cup project](https://wilcom.com/resources/blog/coffee-cup-project)
- **Workflow chapter list** of the Ink/Stitch beginner series: create a vector image → convert to embroidery vectors → plan stitch order → attach commands → visualise → save → test sew. [S] — [Ink/Stitch workflow transcript](https://inkstitch.org/tutorials/resources/beginner-video-tutorials/08-workflow-transcript)
- Other titles seen but not readable: "10 things to do before you start digitizing" ([HoopingStation](https://hoopingstation.com/blogs/articles/10-things-to-do-before-you-start-digitizing-embroidery-so-you-don-t-lose-work-or-waste-stitch-time)); Pat Williams "Digitizing Steps to Success" video series. [S]

Not found: any downloadable worksheet or form on which a beginner writes down the object list / layer stack for one design. The planning step is taught verbally, not with a template.

---

## Rules that could be automated directly

Each line is an if–then a program can evaluate on vector shapes at final size. Numbers are the taught starting values; all source-backed rules are [S] (see sections above for links); [?] marks my own glue.

1. **Final size first.** Scale artwork to the real stitch size before any other test; all thresholds below are in mm at that size. [S] §1
2. **Background removal.** If a region is the image background, omit it by default (user can keep it). [S] §1
3. **Colour quantisation.** Before tracing, reduce to ≤ 2 × the target thread-colour count, then merge nearest colours down to the target (default target ≤ 6; hard ceiling ≈ 15–20). Remove anti-aliasing/dither colours by merging them into the neighbouring solid colour. [S] §4
4. **One region = one colour.** If an area is enclosed by a dark outline, make it a single flat-colour region and treat the outline as a separate layer. [S] §4
5. **Tiny region.** If a region's area is < ~1 mm² (or it cannot hold the minimum width in rule 6), delete it and let the neighbour/under-layer take the space. Do not try to repair it. [S] §1, §2, §4
6. **Thin feature.** If a line or shape is narrower than ~1.0–1.3 mm: either thicken to the minimum, convert to a run/backstitch centerline, or delete. [S] §4, §5
7. **Thin gap.** If the negative space between two elements is narrower than about one minimum width, close it (merge the shapes) or widen it. [S] §4
8. **Thin hole in a fill.** If an opening in a fill is too thin to embroider, delete the hole; the fill runs continuously and any detail there is sewn on top. [S] §3
9. **Gradient / shadow.** If a region is a gradient or shadow: flatten to a solid colour; optionally keep ≤ 3 value steps as separate shading objects at reduced density laid on one base. [S] §4
10. **Shape class → stitch type.** Large area → tatami fill; narrow column-like shape → satin with turning angle; narrow line → run on the centerline; boundary line → run outline; lettering → satin; thin region inside a fill (e.g. eye white) → column. [S] §5
11. **Too-wide satin.** If a satin shape is wider than ~7–10 mm, turn it into fill + satin border, or overlapping satin columns. [S] §2
12. **Split for rails.** If a satin shape cannot be described by exactly two rails (branches, closed counters as in A/B, strokes meeting at a sharp corner), split it into several two-rail objects at the junction/corner and overlap them. [S] §2
13. **Split for direction.** If one fill region needs two stitch directions (two halves of a leaf, top and bottom of a curved object, overlapping ridges), split it into separate objects along the natural seam. [S] §2
14. **Don't merge across differences.** Merge touching shapes into one object only if colour, stitch type and stitch angle are all the same; otherwise keep them separate and overlap them. [S] §2
15. **Cluster → texture.** If many small similar shapes form a mass (leaves, feathers, fur tufts), replace them with one region carrying a texture/pattern fill. [S] §2
16. **Layer order.** Build the stack back to front: base fills first, details later, outlines and face features (eyes, nose, mouth, highlights) last. Keep bottom fill and top outlines fixed; reorder the middle to minimise colour changes without violating "covered object first". [S] §7
17. **Extend, don't abut.** If two objects touch, extend the earlier-sewn one under the later one: ≥ 1 mm (1–2 mm usual; small pieces ~0.3–0.5 mm), or roughly 2 fill rows / 2 satin stitches. Never leave them merely touching. [S] §3
18. **Which one goes under.** If both orders are possible, sew the lighter colour first and let the darker one cover the overlap. [S] §3, §7
19. **Cut or keep the under-layer.** Count full-density layers (underlay counts) at each point. If a *large, wide* object fully covers another → cut the lower one, keeping the cutting overlap of rule 17. If the upper object is *small or narrow* (text, thin lines, borders, small details) → do not cut; keep the fill underneath as support. Target ≤ 2 full-density layers; treat ≥ 3 as an error. [S] §3 (the 2-vs-3 limit is where sources disagree)
20. **Upper layers lose their underlay.** If an object is sewn entirely on top of another filled object, remove or lighten its underlay. [S] §3
21. **Cutter exceptions.** Never let an open/see-through fill (row spacing > 1 mm) or a narrow object act as a cutter; never cut lettering; delete slivers left after cutting below a minimum fragment size. [S] §3
22. **Hide travel.** If a same-colour connection can be routed under an object sewn later, route it there instead of trimming. [S] §3
23. **Angle of neighbours.** If two adjacent fills would get the same angle, change one (unless they are meant to read as one surface). [S] §6
24. **Angle by depth and form.** Background fills closer to horizontal; foreground subject angled/near-vertical; satin perpendicular to the column; fur/feather/leaf/petal angles follow growth direction toward the growth point. [S] §6 (needs a semantic label per object — [?] this is the part that needs a vision model or user tagging)
25. **Pile fabric.** If the fabric has pile/texture and the design is not already a solid fill, add one light open fill slightly larger than the design as the bottom layer. [S] §3

---

## What was not found / open gaps

- **Korean-language teaching material: essentially nothing.** Searches for 자수 펀칭 기초/교육/순서/겹침/레이어/윌컴 강좌/NCS 학습모듈 returned punch-needle craft pages, Brother Korean manuals, Kmong listings and the two KoreaScience papers already cited in `pro_digitizer_workflow.md` §10. Only one usable Korean statement was found (miso.kr on simplifying small logos). The search engine used is US-only and indexes Naver blogs/cafés poorly; Korean 펀칭 know-how may exist there but could not be reached. No Korean source on Hangul minimum sizes.
- No page could be opened, so the paid-course structure (Hatch Academy "How to Digitize – A Beginners Workshop", 40 lessons; Embroidery Legacy "Digitizing Made Easy" / planning-and-pathing masterclass) is known only by title.
- Erich Campbell and Lee Caroselli articles specifically on object decomposition were not found; the Impressions "digitizing disasters" piece is the closest (author not confirmed).
- No rule found for: hair; fabric folds; satin T/Y-junction handling; numeric minimum angle difference between neighbours; a numeric "merge small piece" threshold beyond ~1 mm² / ~1.3 mm; default value of Wilcom's Remove Overlaps cutting overlap.
- Disagreements recorded, not resolved: maximum layers (2 vs 3–4 vs "only past three fill layers"); "digitize only what shows" (Embrilliance FAQ, Brother hole sewing) vs "keep the base intact under small details" (Embroidery Legacy, Impressions, PI World); overlap size (0.3 mm Embird example … 1–2 mm Belova).
- To upgrade [S] → [V], these hosts would need to be allowed in the session's network settings: embroiderylegacy.com, docs.wilcom.com, edutechwiki.unige.ch, forum.embroideres.com, inkstitch.org, www.embird.net, hatchembroidery.com / blog.hatchembroidery.com, productblog.wilcom.com, impressionsmagazine.com, ignitiondrawing.com, softwarehelp.bernina.com.
