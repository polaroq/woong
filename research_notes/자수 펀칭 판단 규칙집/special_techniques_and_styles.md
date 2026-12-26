# Special embroidery techniques and styles: when a puncher chooses them, and the numbers

Scope: what the rulebook lacks — appliqué and tackle twill, patch borders beyond E1–E7, 3D puff, special threads, low-density and stylised looks, large-area strategy, techniques the run/satin/tatami program must decline, tone-on-tone. Rules already in the rulebook (patch order E1, border ≥ 3 mm E2, cut-line offset E4, thread-only mesh E6) and in `east_asia_primary_pages.md` §16 (foam last + own colour stop, ricoma 0.35–0.4, itonoho foam 1.5/3 mm, appliqué order) are not repeated; they are only pointed to where a new source agrees or disagrees.

Tags: **[V]** read on the primary page, manual, PDF or chart (pages were read through a fetch tool that summarises; short quotes are verbatim) · **[S]** second-hand: a search-result excerpt of a page that could not be opened, or a blog that re-tells a video · **[?]** my inference.

Rule form: **IF** condition / **THEN** technique and settings / **WHY** / source + tag.

Hosts that could not be opened in this session (network allow-list, bot refusal or empty page), so anything from them is [S] at best: wilcom.com blog, melco.zendesk.com, ignitiondrawing.com, asicentral.com, mrxstitch.com, abemblem.com, allstitch.com, amann.com, thestudio.com, urbanthreads.com, madeira.co.uk, parts.zsk.de, abdigitizing.com, softwarehelp.mysewnet.com, bernina.com, embroideryhooping.com, apliiq.com, stahls.com, forum.embroideres.com (403), edutechwiki.unige.ch (503), images-magazine.com (pages returned empty). YouTube search was rate-limited, so no video transcripts were read.

---

## 1. Appliqué and tackle twill: when does a large area become fabric, and how is the file built?

### Takeaway
Pros switch a big flat-colour area to fabric when the job is athletic-size (about 14 in / 355 mm wide) or when one region's fill dominates the stitch count; the file is then only run + zigzag/satin with machine stops, which this program can produce. No source gives an area threshold in cm²; the only hard numbers are stitch counts and border widths.

### Cited Findings

**AP1 — when to convert**
IF a design is athletic / jacket-back size and has large flat-colour areas with no shading inside / THEN replace those areas with appliqué pieces instead of fill; expect under 7,000 stitches for a 14-in full-front in tackle twill with zigzag, and under 15,000 for a multi-colour appliqué / WHY "corporate" left-chest density scaled up to athletic size makes stitch counts "get out of hand"; fabric covers the area with no stitches — [Embroidery Legacy, large designs with appliqué](https://embroiderylegacy.com/?p=14968) [V]. (The existing notes already hold a measured case, 4-in star 11,072 → 2,488 stitches, and a checklist trigger of about 20,000 stitches in one region: `mascot_and_large_design_benchmarks.md`.)

**AP2 — when not to convert**
IF the candidate areas are many small pieces, fine lines or small lettering / THEN keep them as thread; use fabric only for "broad shapes and bold letters" / WHY every piece adds a stop, a placement and a trim, which can take longer than stitching the fill; stitch count stops being a measure of job cost — [abdigitizing.com, search excerpt](https://abdigitizing.com/applique-embroidery-digitizing-when-to-use-fabric-instead-of-thread/) [S]; [ASI, search excerpt](https://members.asicentral.com/news/how-to/october-2019/how-to-reduce-stitch-count-without-jeopardizing-quality/) [S].

**AP3 — layers and stops**
IF an area is appliqué / THEN emit up to four layers in this order: guide (placement) run → optional cutting line → tack stitch → cover stitch; put a frame-out after the guide run and/or after the tack, coded as a **Stop** on multi-head machines and as a **Colour Change** on single-head machines; give placement, tack and cover separate colours so the machine halts / WHY the operator must lay the fabric after the placement line and trim after the tack; without a stop the machine sews straight through — [Wilcom ES help, tack stitch settings](https://docs.wilcom.com/embroiderystudio/26/en/OnlineHelp/Mixed/applique/Adjust_tack_stitch_settings.htm) [V]; [Wilcom ES help, appliqué settings](https://docs.wilcom.com/embroiderystudio/26/en/OnlineHelp/Mixed/applique/Adjusting_appliqu%C3%A9_settings.htm) [V]; [Ink/Stitch appliqué tutorial](https://inkstitch.org/tutorials/applique/) [V].

**AP4 — pre-cut versus trim-in-place**
IF the shop pre-cuts pieces (cutter, laser, die) / THEN add a cut-guide outline "about the size of the placement stitches but larger than the tackdown" and tack pre-cut pieces with zigzag; IF pieces are trimmed in the hoop / THEN the tack is a run close to the edge and the operator trims close to it before the cover stitch / WHY a pre-cut piece has no spare fabric, so the tack must straddle its edge; a trimmed piece needs a line to cut against — [Ink/Stitch appliqué tutorial](https://inkstitch.org/tutorials/applique/) [V]; [Erich Campbell, patches](https://www.erichcampbell.com/how-to-make-patches-embroidery-machine/) [V]; [Hatch blog, appliqué tool](https://hatchembroidery.com/resources/blog/introducing-the-applique-tool-in-hatch-embroidery-digitizer) [V].

**AP5 — tack stitch type and limits**
IF choosing the tack / THEN use run, E-stitch (blanket) or open zigzag — never a full-density satin; tack width must not exceed cover width; a negative tack offset moves it inward from the guide run / WHY a standard-density satin tack causes "puckering, bunching, and shifting"; a tack wider than the cover would show; a heavy tack makes the cover satin climb a ridge — [Wilcom ES help, tack stitch settings](https://docs.wilcom.com/embroiderystudio/26/en/OnlineHelp/Mixed/applique/Adjust_tack_stitch_settings.htm) [V]; [Bernina software help, appliqué](https://softwarehelp.bernina.com/en/MainHelp/PART_Special/applique/applique-8.htm) [V]; [Melco appliqué overview, search excerpt](https://melco.zendesk.com/hc/en-us/articles/360016187071-Appliqu%C3%A9-Overview) [S].

**AP6 — working numbers for the three layers (one author's values)**
IF no house standard exists / THEN start from: placement run stitch length 2.5 mm; zigzag tack 2.0 mm wide at 2.0 mm spacing; cover satin 3.0 mm wide at 0.40 mm spacing, widened to 3.5–4.0 mm for hand-trimmed pieces and 4.0 mm on pile fabric / WHY if the fabric is trimmed 1 mm too wide, "whiskers" poke through a narrow satin — [EmbroideryHoop, Hatch appliqué article, search excerpt](https://embroideryhooping.com/id/blogs/articles/hatch-embroidery-2-applique-digitizing-from-vector-shapes-to-clean-placement-tackdown-and-satin-cover) [S]; [Hooping Station, partial appliqué](https://hoopingstation.com/blogs/articles/stop-the-applique-bump-in-hatch-partial-applique-that-actually-stitches-flat-even-when-shapes-overlap) [S]. Agrees with: satin border "at least 3–4 mm", 2 mm gives poor quality, and a finishing zigzag should sit about 70 % on the appliqué and 30 % on the base fabric — [Marina Belova, forum.embroideres.com, search excerpt](https://forum.embroideres.com/articles.html/articles/traditional-patched-appliqu%C3%A9-manually-cut-in-the-hoop-r151) [S]. (Rulebook E3 already has itonoho's ≥ 2.5 mm.)

**AP7 — cover stitch alternatives**
IF the look is soft, vintage or for baby wear / THEN replace the satin cover with E-stitch (blanket) or open zigzag; Bernina's default cover offset is 0 for satin and −1.50 for blanket / WHY E-stitch is "a simple (and yet deceivingly strong) cover stitch" and softer on skin; the blanket's teeth must reach further into the piece — [Ink/Stitch E-stitch](https://inkstitch.org/docs/stitches/e-stitch/) [V]; [Bernina software help](https://softwarehelp.bernina.com/en/MainHelp/PART_Special/applique/applique-8.htm) [V]; [Wilcom ES help, cover stitch](https://docs.wilcom.com/embroiderystudio/26/en/OnlineHelp/Mixed/applique/Adjust_cover_stitch_settings.htm) [V].

**AP8 — overlapping pieces**
IF two appliqué pieces overlap / THEN sew the lower piece first, remove its cover satin where the upper piece covers it (keep its placement, cutting and tack lines), and make the overlap at least 2 mm (under 1 mm may not cut cleanly) / WHY two stacked satin borders make a hard "speed bump"; a small overlap opens a gap when fabric shifts — [Hatch blog, appliqué tool](https://hatchembroidery.com/resources/blog/introducing-the-applique-tool-in-hatch-embroidery-digitizer) [V]; [Hooping Station](https://hoopingstation.com/blogs/articles/stop-the-applique-bump-in-hatch-partial-applique-that-actually-stitches-flat-even-when-shapes-overlap) [S].

**AP9 — more than two fabric layers**
IF a design needs three or four stacked appliqué layers / THEN do not sew it in one pass on the garment: build it as a patch on a stiff non-woven, then apply that to the garment with a simple appliqué file / WHY sewing through three or four layers in one step risks "hard stitches and damaged goods" — [Embroidery Legacy](https://embroiderylegacy.com/?p=14968) [V].

**AP10 — other stitching on an appliqué design**
IF fills and columns sit on or beside appliqué fabric / THEN use less underlay and slightly lower density, and drop column outlines around fills where the look allows / WHY appliqué fabric is stable; excess density "promotes movement" — [Embroidery Legacy](https://embroiderylegacy.com/?p=14968) [V].

**AP11 — fabric decides the edge**
IF the piece is laser-cut poly/nylon twill / THEN zigzag or satin border (the singed edge must be hidden); IF felt / THEN bean or chain-look tack is enough; IF jersey / THEN expect exposed edges to curl after washing; IF cotton twill, canvas, denim / THEN raw edges fray — usable deliberately as a vintage look / WHY edge behaviour of each fabric — [Impressions, Break Away from Boring Embroidery](https://impressionsmagazine.com/process-technique/break-away-from-boring-embroidery/28578/) [V].

**AP12 — appliqué as a base on pile**
IF fine detail must sit on towel, fleece or fur / THEN an appliqué piece behind the design gives a smooth surface / WHY pile swallows stitches — [Erich Campbell, texture](https://www.erichcampbell.com/texture-machine-embroidery-towels-fleece-fur/) [V].

**TT1 — recognising a tackle-twill order**
IF the order is sports-jersey names and numbers, prep/collegiate lettering, or a team full-front / THEN tackle twill: pre-cut twill letters with a zigzag border (athletic look, twill edge slightly visible) or a satin border (formal look) / WHY sports jerseys are "the most popular appliqué form" — [Impressions, Break Away](https://impressionsmagazine.com/process-technique/break-away-from-boring-embroidery/28578/) [V]; "4 mm open zigzag column" — [MaggieFrame, search excerpt](https://maggieframestore.com/ko/blogs/maggieframe-news/twill-embroidery-techniques-and-applications-a-complete-guide) [S].

**TT2 — zigzag width by letter height**
IF twill letters are 1–3 in tall / THEN 2 mm zigzag; 4–9 in / THEN 3 mm; 10 in and up / THEN 4 mm; all at 15 stitches per inch (about 1.7 mm pitch) / WHY larger letters flex more and need a wider bite — [Stahls' Poly-Twill sewing sheet, 2012, search excerpt](https://assets.stahls.com/stahls/content/pdf/techsheets/HowToSew_POLY-Twill8_12.pdf) [S].

**TT3 — how to digitise the zigzag**
IF digitising a twill border / THEN draw it with the column (satin) tool at low density, not with an automatic zigzag tool, and double the stitches at points and at straight ends / WHY the zigzag tool "can miss corners and points"; doubled points survive wear — [Embroidery Legacy](https://embroiderylegacy.com/?p=14968) [V].

**TT4 — two-colour twill**
IF letters have a second twill colour behind them / THEN the foreground is sewn to the background first and the pre-sewn pair is then tacked to the garment / WHY registration between layers is fixed before the garment is involved — [Stahls', search excerpt](https://assets.stahls.com/stahls/content/pdf/techsheets/HowToSew_POLY-Twill8_12.pdf) [S].

**TT5 — split fronts**
IF a full-front goes on a button-front jersey / THEN a 14-in design is digitised as 15¾ in: right side 7¾ in including a ¾-in overlap, about 1 in left clear for the placket, left side 7 in; the fold-over at the seam is zigzagged by hand / WHY the two halves must read as one when buttoned — [Embroidery Legacy](https://embroiderylegacy.com/?p=14968) [V].

### Inferences
- [?] **Program trigger.** With no area threshold in any source, use stitch count: estimate the fill stitches of each flat region; offer appliqué when one region exceeds about 15,000–20,000 stitches or when the design is ≥ 250 mm wide and one colour covers more than about a third of it. The 15,000 figure is Embroidery Legacy's whole-design ceiling for multi-colour appliqué, reused here as a per-region alarm.
- [?] **Minimum piece size.** A piece must hold a 3–4 mm cover on both edges plus visible fabric; pieces narrower than about 10–12 mm are better stitched. Derived from AP6 widths; no source states it.
- [?] **Dobok / jacket back.** A 23–27 cm dobok back with large one-colour letters fits TT1–TT3 directly; a mascot with shading does not (only its flat base can be fabric).
- [?] The program can output appliqué with its existing stitch types (run, zigzag-as-open-satin, satin) provided it can write stop / colour-change commands and a cut-outline export.

### Gaps
- No source gives an area (cm² or in²) at which fill should become appliqué.
- Stahls' sheet, Melco's appliqué page and Bernina's appliqué e-book could not be opened; the width-by-height table is from a search excerpt only.
- Wilcom, Hatch and Bernina help pages name every appliqué setting but print no default numbers.
- Nothing found on martial-arts uniform backs specifically (same blank as the rulebook's clothing chapter).

---

## 2. Patches and emblems: border type, background, lettering, cutting, shrink

### Takeaway
The border type is decided by the outline shape and the finishing machine, not by the digitiser: merrow needs simple shapes and is added after embroidery; anything irregular gets a satin border in the file or a heat/laser cut. Twill showing through is the default background; a full fill is for multi-colour or exact-colour backgrounds.

### Cited Findings

**PA1 — merrow, satin or no border**
IF the patch outline is a stock shape (square, rectangle, circle, oval, triangle, shield) and the order says merrow / THEN the border is a 2–4 mm overlock added after embroidery on a separate machine; the file carries no border. IF the outline is irregular (animal, state, letter shapes) / THEN satin border in the file, or no border with a laser/heat-sealed edge / WHY the merrow machine wraps the edge and cannot follow tight or concave shapes; a satin border is thinner, flatter, equally durable and lets heat-seal adhesive reach the edge, which a merrow edge does not — [Impressions, Ordering the Perfect Embroidered Emblem](https://impressionsmagazine.com/build-your-business/ordering-perfect-embroidered-emblem/37029/) [V].

**PA2 — margins inside a patch**
IF placing artwork inside a patch / THEN keep embroidered detail at least 1/16 in (1.6 mm) from an overlock edge; a hot-cut embroidered border is at least 1/16 in thick, a merrow border about 1/8 in (3.2 mm) / WHY the overlock needle and the cut need clear fabric — [A-B Emblem design tips, search excerpt](https://abemblem.com/design-tips/) [S].

**PA3 — lettering on patches**
IF a patch carries text / THEN type "not go below 2 to 3 mm"; prefer sans-serif; dark on light reproduces better; one supplier sets 1/8 in (3.2 mm) measured on the lowercase / WHY small serif shapes close up — [Impressions, emblem ordering](https://impressionsmagazine.com/build-your-business/ordering-perfect-embroidered-emblem/37029/) [V]; [A-B Emblem, search excerpt](https://abemblem.com/design-tips/) [S].

**PA4 — text on an arc**
IF text runs round a circular patch / THEN build top and bottom arcs as one block, size the block so about 1/8 in (3 mm) stays clear to the border (example: 3-in patch, text block 2.75 in), and use a small sans-serif at about 6 mm height / WHY the border needs clearance and arc text loses legibility faster than straight text — [EmbroideryHoop, circular lettering article, search excerpt](https://embroideryhooping.com/blogs/articles/perfect-embroidery-pro-digitize-clean-circular-lettering-for-a-3-inch-patch-micro-fonts-sizing-and-a-bee-centerpiece) [S].

**PA5 — background: twill showing or full fill**
IF the background is one flat colour / THEN choose twill of that colour and embroider only the motifs ("50 %" = text only, "75 %" = simple design with twill showing); IF the background has several colours or must match a reference exactly / THEN full fill ("100 %") / WHY patches are priced by stitch count; too many stitches distort the design — [The/Studio, search excerpt](https://thestudio.com/blog/what-embroidery-coverage-should-i-choose) [S]; [Impressions, emblem ordering](https://impressionsmagazine.com/build-your-business/ordering-perfect-embroidered-emblem/37029/) [V]. A 4-in twill patch fill at 0.40–0.45 mm; 0.35 mm can make the patch curl — [search excerpt, source page not identified](https://embroideryhoopstore.com/blogs/articles/digitize-a-clean-pokeball-patch-in-wilcom-embroiderystudio-smooth-borders-smart-overlaps-and-the-satin-gap-fix-that-saves-your-stitch-out) [S].

**PA6 — why the border is last**
IF sequencing a patch / THEN central design before the full-density border / WHY the border's needle holes perforate the stabiliser; sewn early, the patch can pop out of film-type stabilisers before the centre is finished — [Erich Campbell, patches](https://www.erichcampbell.com/how-to-make-patches-embroidery-machine/) [V].

**PA7 — cut line**
IF the patch is hand-cut in the hoop / THEN stitch 1–3 passes of straight stitch to define the edge and cut close to it; hand-cut patches need a border "generally more than 3 mm" to capture the fibres / WHY the cut line is the guide and the wide border hides cutting error — [Erich Campbell, patches](https://www.erichcampbell.com/how-to-make-patches-embroidery-machine/) [V].

**PA8 — heat cut (hot knife)**
IF the edge will be heat-cut / THEN the base must be 100 % polyester or nylon (emb cloth, washable polyester felt, polyester twill — cotton twill and wool felt do not melt); the thread must not melt: rayon top and cotton bobbin are the safe pair, a polyester bobbin only when the satin is wide enough and tension is controlled; put a satin outline in the data to cut against; choose base fabric the same colour as the border / WHY the knife melts the base and seals it; melted residue stays on the patch side and shows when fabric and border colours differ — [itonoho, ヒートカット](https://itonoho.com/heat-cutting/) [V]; hot knife "leaves some residue at the edges" — [Erich Campbell, patches](https://www.erichcampbell.com/how-to-make-patches-embroidery-machine/) [V].

**PA9 — textured ("faux merrow") edge**
IF the customer wants a merrow look on an irregular shape / THEN build the border from a motif or textured satin instead of plain satin / WHY it imitates the overlock rope where a real one cannot run — [Erich Campbell, patches](https://www.erichcampbell.com/how-to-make-patches-embroidery-machine/) [V].

**PA10 — stiffness**
IF the patch must be stiff / THEN add stiff backing before the border is finished, do not stitch the whole design through a dense board; avoid coarse canvas / WHY dense material and coarse weave deflect the needle and roughen edges — [Erich Campbell, patches](https://www.erichcampbell.com/how-to-make-patches-embroidery-machine/) [V].

**PA11 — shrink and push at the border**
IF a fill meets the patch border / THEN on stable material expect a satin column to narrow by about 0.17–0.25 mm and to push 0.13–0.20 mm at its ends; stop a full-density element 0.17–0.20 mm short of the border in the push direction and extend it under the border in the pull direction / WHY pull shortens along the stitch, push lengthens across it — [Erich Campbell, Impressions, Digitizing Disasters Part 1](https://impressionsmagazine.com/?p=168424) [V].

**PA12 — whole-piece shrink depends on stitch type and backing**
IF estimating overall shrink / THEN expect more from satin than from step (tatami) stitch, more on knit than woven, more on pliable fabric, and less with a fused paper stabiliser than with film / WHY measured on six fabrics — [Chang & Park 2019, J. Korea Fashion & Costume Design Assoc.](https://koreascience.kr/article/JAKO201928862524018.pdf) [V] (abstract only read).

**PA13 — colours**
IF a patch order has more than about 15 thread colours / THEN flag it (base price usually covers six; 15 is a common ceiling) / WHY supplier limits — [Impressions, emblem ordering](https://impressionsmagazine.com/build-your-business/ordering-perfect-embroidered-emblem/37029/) [V].

### Inferences
- [?] **Shape test for PA1.** Treat an outline as "merrow-capable" when it is convex or near-convex with no inside corner sharper than about 90° and no radius under about 6 mm; otherwise force satin or heat-cut. No source gives these limits; they restate "simple stock shapes".
- [?] For a merrow order the program should leave a clear band (≥ 3.2 mm border width + 1.6 mm clearance ≈ 5 mm) between artwork and the cut edge.
- [?] No patch-specific percentage for whole-patch shrink was found; PA11's per-column figures plus the rulebook's general compensation are the only usable numbers.

### Gaps
- No digitising source for real merrow preparation (margin, cut size) was readable; A-B Emblem, The/Studio, World Emblem and Apliiq pages were all blocked.
- No verified rule for arc-text letter spacing or minimum arc radius.
- Korean 와펜 terms (메로/오버록, 풀자수/반자수, 열컷팅) returned only shopping pages.

---

## 3. 3D puff / foam: which shapes, what widths and density, how ends are closed

### Takeaway
Foam is a satin-only technique for bold columns roughly 3–10 mm wide, sewn at about half the normal spacing (0.15–0.20 mm), with every open end capped; everything else in the design stays flat and is sewn first. Sources disagree on underlay and on pull compensation.

### Cited Findings

**PF1 — eligible shapes**
IF an element is a bold satin-able stroke (block letters, thick outlines) / THEN it may be foamed; IF it is fine detail, a thin stroke, small text or a filled area / THEN keep it flat / WHY "foam is not for fine detail"; thin strokes come out flatter; foam "works best on large columned objects and text" — [Erich Campbell, Impressions, 3D foam](https://impressionsmagazine.com/?p=170457) [V]; [John Deer, Embroidery Legacy](https://embroiderylegacy.com/3d-puffy-foam-embroidery-digitizing-tutorial/) [V].

**PF2 — width window**
IF a foam column is under 3 mm wide / THEN it compresses the foam (2 mm "can work" at a loss of height); IF over about 7 mm (Hatch) or 10–12 mm (Wilcom webinar; Melco 11 mm) / THEN the satin is too long: it snags, and many machines trim or split at that length / WHY the stitch must bridge the foam in one span — [Hatch blog, 3D puffy foam](https://hatchembroidery.com/resources/blog/how-to-digitize-for-3d-puffy-foam-machine-embroidery) [V]; [Wilcom webinar Q&A, search excerpt](https://wilcom.com/resources/blog/qa-from-3d-puff-embroidery-webinar) [S]; [Melco 3D foam, search excerpt](https://melco.zendesk.com/hc/en-us/articles/202056099) [S].

**PF3 — stitch type**
IF an element is foamed / THEN plain satin with auto-split off; no tatami, no split satin / WHY satin is "the only one that has no stitches inside the object"; inside penetrations press the foam flat; "foam under fill areas is less effective" — [Hatch blog](https://hatchembroidery.com/resources/blog/how-to-digitize-for-3d-puffy-foam-machine-embroidery) [V]; [Madeira USA, 3D foam](https://www.madeirausa.com/resources/creating-3d-embroidery-with-3d-foam/) [V].

**PF4 — density**
IF satin goes over foam / THEN spacing 0.15–0.20 mm (Campbell starts at 0.18; Hatch says 0.16; Deer says 40–50 % of the normal value, i.e. more than double the stitches) / WHY the needle holes must perforate the foam so it tears away, and the thread must hide it — [Campbell](https://impressionsmagazine.com/?p=170457) [V]; [Hatch](https://hatchembroidery.com/resources/blog/how-to-digitize-for-3d-puffy-foam-machine-embroidery) [V]; [Deer](https://embroiderylegacy.com/3d-puffy-foam-embroidery-digitizing-tutorial/) [V]. Madeira USA prints "2.0 - 25" (a misprint, probably 2.0–2.5 points) — [Madeira USA](https://www.madeirausa.com/resources/creating-3d-embroidery-with-3d-foam/) [V].

**PF5 — underlay (sources disagree)**
IF choosing underlay under foam satin / THEN pick one school and test: (a) none, plus one centre run at 4 mm stitch length to tack the foam — [Hatch](https://hatchembroidery.com/resources/blog/how-to-digitize-for-3d-puffy-foam-machine-embroidery) [V]; (b) no edge "cutting run"; long zigzags across the column or a long centre run — [Campbell](https://impressionsmagazine.com/?p=170457) [V]; (c) an underlay run about 0.2 mm inside the column edge at 1 mm stitch length to pre-perforate — [Deer](https://embroiderylegacy.com/3d-puffy-foam-embroidery-digitizing-tutorial/) [V], and a 1 mm running-stitch outline — [Madeira USA](https://www.madeirausa.com/resources/creating-3d-embroidery-with-3d-foam/) [V] / WHY (a, b) any stitch inside flattens foam and an edge run "can pop through the covering stitches"; (c) a short-stitch run cuts the foam cleanly, but set too close to the edge it causes looping. (Existing notes: Barudan none, LCB tight edge run.)

**PF6 — capping open ends**
IF a foam column ends square (stitches do not turn round the end) / THEN add a cap: a small satin at cutting density, perpendicular to the column, sitting inside the end, straight on its outer edge and jagged/feathered on its inner edge, protruding about 0.5 mm beyond the last top stitch; sew caps before the columns / WHY satin perforates only along its two sides; an open end leaves foam showing and untorn; the 0.5 mm allows for push so top stitches do not "waterfall" off the end — [Campbell](https://impressionsmagazine.com/?p=170457) [V]; [Hatch](https://hatchembroidery.com/resources/blog/how-to-digitize-for-3d-puffy-foam-machine-embroidery) [V]; [Deer](https://embroiderylegacy.com/3d-puffy-foam-embroidery-digitizing-tutorial/) [V].

**PF7 — alternative end: taper or point**
IF a cap is unwanted / THEN taper the end to opposing corners, or close it with 3–8 manual stitches in an arrowhead whose tip sits no more than about 0.2 mm outside the last satin stitch / WHY the turning stitches cut the foam themselves; easier to digitise but can distort the letter shape — [Campbell](https://impressionsmagazine.com/?p=170457) [V].

**PF8 — angles and corners**
IF shaping foam satin / THEN keep stitches perpendicular to the column edges, ease angle changes through curves and corners, avoid stitches lying oblique to the edge, and lengthen the short inside stitches at corners (short-stitch function off) / WHY oblique stitches look loose and cut poorly; bunched short stitches lump and break thread — [Campbell](https://impressionsmagazine.com/?p=170457) [V]; [Deer](https://embroiderylegacy.com/3d-puffy-foam-embroidery-digitizing-tutorial/) [V].

**PF9 — joins**
IF two foam columns meet / THEN overlap them; bridge the join with a low-density jagged-edge "plank" under the top stitching and hold sharp corners with a manual zigzag perpendicular to the top stitching / WHY foam shows through any gap between columns — [Deer](https://embroiderylegacy.com/3d-puffy-foam-embroidery-digitizing-tutorial/) [V]; [Campbell](https://impressionsmagazine.com/?p=170457) [V].

**PF10 — pull compensation (sources disagree)**
IF compensating foam satin / THEN add slightly more than usual (Deer) or 5–15 % by element size (Madeira USA) / WHY the foam's height takes up thread length. Contradicted by ricoma.cn in the existing notes (pull compensation off) — [Deer](https://embroiderylegacy.com/3d-puffy-foam-embroidery-digitizing-tutorial/) [V]; [Madeira USA](https://www.madeirausa.com/resources/creating-3d-embroidery-with-3d-foam/) [V].

**PF11 — order and travel**
IF a design mixes flat and foam / THEN all flat elements first → stop → lay foam → tack from the inside out → foam columns; travel stitches under foam about 4 mm long / WHY the foot would crush foam if flat work came later; short travel stitches cut or flatten foam — [Deer](https://embroiderylegacy.com/3d-puffy-foam-embroidery-digitizing-tutorial/) [V]; [Madeira USA](https://www.madeirausa.com/resources/creating-3d-embroidery-with-3d-foam/) [V]; [Images magazine, search excerpt](https://www.images-magazine.com/raise-your-game/) [S].

**PF12 — fill over foam (advanced)**
IF a filled area must be raised / THEN fill at normal density but surround it with a cutting-density satin border; angle the fill 10–12° off the border's stitch angle; the border extends about 0.8 mm past the fill edge / WHY the fill cannot cut the foam; a fill parallel to the border splits it — [Campbell](https://impressionsmagazine.com/?p=170457) [V].

**PF13 — foam and colour**
IF specifying foam / THEN 2–3 mm high-density foam in the thread's colour; stacking to 6 mm is a machine risk / WHY dense foam tears cleanly and keeps height; colour match hides specks — [Deer](https://embroiderylegacy.com/3d-puffy-foam-embroidery-digitizing-tutorial/) [V]; [Hatch](https://hatchembroidery.com/resources/blog/how-to-digitize-for-3d-puffy-foam-machine-embroidery) [V].

**PF14 — raised look without foam**
IF the customer wants lift but no foam / THEN "raised satin": 3–4 stacked satin layers at 0.30 mm spacing on objects 7 mm wide or less, automatic underlay off / WHY layered satin pads itself; it "uses considerably more stitches" — [Wilcom ES help, raised satin](https://docs.wilcom.com/embroiderystudio/27/en/OnlineHelp/Digitizing/stitches/stitches-12.htm) [V].

**PF15 — expectation**
IF the program outputs a foam file / THEN label it "needs sew-out": expect three or four test runs and two or three edits / WHY stated by the author for professional work — [Deer](https://embroiderylegacy.com/3d-puffy-foam-embroidery-digitizing-tutorial/) [V].

### Inferences
- [?] **What a normal design must change for puff**: (1) classify each element flat or foam by PF1–PF2; (2) re-sequence so foam is last with a stop; (3) foam elements → plain satin, spacing 0.18 mm, split off, short-stitch off, edge-run off; (4) add caps or tapers at every open end; (5) overlap joins; (6) widen strokes under 3 mm or leave them flat; (7) split strokes over about 10 mm into two columns or leave them flat.
- [?] Default pick for PF5: no edge run, one centre tack run at 4 mm — three of five sources warn against stitches near the edge, and it is the simplest to generate.
- [?] Campbell's article as read gives foam thickness "0.30 to 0.40 mm" and "no higher than 0.60 mm", and "long (at least 0.4 mm) run stitches"; these are almost certainly unit slips for 3–4 mm, 6 mm and 4 mm (every other source uses 2–6 mm foam and 4 mm runs).

### Gaps
- Wilcom's webinar Q&A, Melco's foam guide, Madeira UK and ZSK foam pages could not be opened; width limits rest on Hatch [V] plus excerpts [S].
- No source gives a minimum gap between neighbouring foam columns or a minimum letter height.
- Korean 입체자수 punching pages: nothing beyond the Naver snippets already in the notes.

---

## 4. Metallic and special threads: which numbers change

### Takeaway
Thread weight maps directly to spacing and needle in Madeira's chart; fine thread (60/75 wt) tightens spacing to 0.35 mm and unlocks 2.5–3 mm lettering, thick thread (12 wt) opens to 0.8–0.9 mm with 3.5–4.5 mm run stitches, and metallic keeps 40-wt spacing or lighter but forbids short stitches, sharp corners and (except FS 50) letters under 5 mm.

### Cited Findings

**TH1 — Madeira density chart (spacing in mm / needle)**
IF the thread is known / THEN start from: Classic 60 → 0.35 / 60/8–65/9 · Classic 40 → 0.40 / 65/9–75/11 · Classic 30 → 0.50 / 75/11 · Classic 12 → 0.80 / 100/16 · Polyneon 60 → 0.35 / 60/8–65/9 · Polyneon 40 → 0.40 / 60/8–75/11 · FS metallic 50 → 0.35 / 65/9–75/11 · FS 45 → 0.40 / 80/12–90/14 · FS 40 → 0.40 / 65/9–75/11 · FS 35 → 0.45 / 80/12–90/14 · FS 30 → 0.50 / 80/12–90/14 · FS 20 → 0.80 / 100/16 · FS 15 and FS 12 → 0.90 / 100/16 (–110/18) · Supertwist 30 → 0.60 / 80/12–90/14 · Supertwist 12 → 0.80 / 100/16 · Burmilana 12 / BurmilanaCo → 0.90 / 100/16 · Frosted Matt 40 → 0.30 or 0.40 / 60/8–75/11 · Luna 40 (glow) → 0.40 or 0.50 / 75/11–80/12 · Fire Fighter 40 → 0.40 / 75/11–80/12 · Monolon → 0.35 / 65/9 / WHY "only the right combination of density and needle size" gives a satisfactory result; values are starting points — [Madeira USA, density settings chart (image)](https://www.madeirausa.com/resources/density-settings-for-various-threads.aspx) [V]. The chart's Polyneon 75 row (0.20) contradicts Madeira's own product page (3.5 = 0.35) and is treated as a misprint.

**TH2 — fine thread for small lettering**
IF letters are 3–5 mm tall / THEN 60 wt at 0.35 mm spacing, needle 65/9 or 70/10, lettering "down to 3 mm"; IF 2.5–3 mm / THEN 75 wt, needle 60/8, down to 2.5 mm / WHY thinner thread and a smaller needle hole keep counters open — [Madeira USA, Polyneon](https://www.madeirausa.com/polyneoninfo.aspx) [V]. Direction of the density change is disputed: Madeira tightens (0.40 → 0.35); "increase density by about 25 %" — [AllStitch, search excerpt](https://allstitch.com/pages/embroidering-with-60-weight-thread) [S]; "lighter density with fewer intersections" — [Deborah Jones, Impressions](https://impressionsmagazine.com/process-technique/special-effects-thread-options/16229/) [V] (wording ambiguous).

**TH3 — metallic: density**
IF a colour is metallic / THEN keep 40-wt spacing or go up to 10 % lighter; never denser; IF the file cannot be edited / THEN enlarge it 5–10 % with stitch processing off / WHY metallic "run[s] best with designs that are not too dense"; excess density piles thread into "blobs" — [Madeira, How to stitch with metallic threads (PDF)](https://www.madeira.com/fileadmin/user_upload/Downloads/HowTo/EN_Metallic_threads.pdf) [V]; [Steven Batts, Impressions](https://impressionsmagazine.com/process-technique/untangling-metallic-threads/16353/) [V].

**TH4 — metallic: stitch length and shape**
IF a colour is metallic / THEN no sharp angles; longer stitches in runs and fills; minimum stitch length about 3 mm for twisted metallic and about 2 mm for smooth; delete stitches under 0.5 mm; less underlay / WHY the foil wrap is stiff and abrades at tight bends and short stitches — [Madeira PDF](https://www.madeira.com/fileadmin/user_upload/Downloads/HowTo/EN_Metallic_threads.pdf) [V] ("do not have sharp angles"); [Deborah Jones, Impressions](https://impressionsmagazine.com/process-technique/special-effects-thread-options/16229/) [V] (longer stitches); [Wilcom blog, search excerpt](https://productblog.wilcom.com/?p=23949) [S] (3 mm / 2 mm); [Images magazine, search excerpt](https://www.images-magazine.com/power-up/) [S] (0.5 mm; attribution to this page uncertain); [ASI, search excerpt](https://members.asicentral.com/news/how-to/february-2016/how-to-embroider-with-metallic-thread/) [S] (less underlay).

**TH5 — metallic: small lettering**
IF metallic letters are under 5 mm tall / THEN only FS 50 (the finest) is allowed; otherwise refuse or switch that text to normal thread / WHY "letters under 5 mm in height should only be stitched with FS #50 metallic" — [Madeira USA, embroidering with metallic thread](https://www.madeirausa.com/resources/embroidering-with-metallic-thread/default.aspx) [V].

**TH6 — metallic: fills and angles**
IF a metallic fill is large / THEN lay a manual underlay in 40-wt polyester beneath it and vary stitch angles between metallic areas; flat (ribbon) metallic belongs in satin, not fill / WHY polyester underlay is faster and cheaper than metallic; angle variety makes the thread catch light; flat metallic "reflects light best on longer stitch types" — [Katie Wubben, Impressions](https://impressionsmagazine.com/process-technique/custom-commercial-embroidery-working-with-specialty-threads/170472/) [V]; [Jones](https://impressionsmagazine.com/process-technique/special-effects-thread-options/16229/) [V].

**TH7 — metallic: machine side (for the worksheet)**
IF metallic is used / THEN note on the worksheet: 650–750 spm, top tension 80–100 gf, bobbin 25 gf, new large-eye needle (FS 40 → 75/11 or 80/12, FS 30 → 90/14, FS 20 → 100/16) / WHY friction is the enemy — [Madeira PDF](https://www.madeira.com/fileadmin/user_upload/Downloads/HowTo/EN_Metallic_threads.pdf) [V]; [Madeira USA](https://www.madeirausa.com/resources/embroidering-with-metallic-thread/default.aspx) [V].

**TH8 — 12-wt wool / cotton / acrylic (Burmilana and similar)**
IF the order asks for a yarn-like, vintage or hand-stitched look in 12-wt thread / THEN spacing 0.9 mm or more, run stitch length 3.5–4.5 mm (instead of 2.0), stronger tie-in/tie-off, needle 100/16, slower speed / WHY the thread is roughly three times thicker; normal spacing piles up and breaks; wider spacing "gives a hand-stitched look", closer gives coverage with fewer stitches — [Wubben, Impressions](https://impressionsmagazine.com/process-technique/custom-commercial-embroidery-working-with-specialty-threads/170472/) [V]; [Jones](https://impressionsmagazine.com/process-technique/special-effects-thread-options/16229/) [V]; [Madeira chart](https://www.madeirausa.com/resources/density-settings-for-various-threads.aspx) [V]; [Madeira heavy-weight threads webinar](https://www.madeirausa.com/_resources/common/userfiles/file/Heavy%20Weight%20Threads%20Webinar%20.pdf) [V] (needle, speed, tension only).

**TH9 — matte thread**
IF the look must be non-shiny (tone-on-tone monogram, knock-down mesh on a matte fabric, workwear) / THEN matte polyester 40 at 0.30–0.40 mm; no shape restrictions / WHY no sheen means stitch angle no longer separates areas (see TN rules) but hides support stitching — [Madeira chart](https://www.madeirausa.com/resources/density-settings-for-various-threads.aspx) [V]; [Erich Campbell, texture](https://www.erichcampbell.com/texture-machine-embroidery-towels-fleece-fur/) [V].

**TH10 — glow-in-the-dark**
IF a colour is glow thread (40 wt) / THEN treat as normal 40 wt (spacing 0.40–0.50, needle 75/11); "any design suitable for 40 weight works" / WHY same construction as polyester 40 — [Jones](https://impressionsmagazine.com/process-technique/special-effects-thread-options/16229/) [V]; [Madeira chart](https://www.madeirausa.com/resources/density-settings-for-various-threads.aspx) [V].

**TH11 — variegated**
IF a colour is variegated / THEN prefer runs and satins; in fills randomise and layer to avoid striping / WHY regular fill rows turn the colour repeat into stripes — [Jones](https://impressionsmagazine.com/process-technique/special-effects-thread-options/16229/) [V]; [Wubben](https://impressionsmagazine.com/process-technique/custom-commercial-embroidery-working-with-specialty-threads/170472/) [V].

**TH12 — the order must say which thread**
IF any colour is a specialty thread / THEN the program needs it as an input per colour; default assumption is 40 wt / WHY "digitizers usually assume 40 wt"; few specialty threads run in stock designs unchanged — [Wubben](https://impressionsmagazine.com/process-technique/custom-commercial-embroidery-working-with-specialty-threads/170472/) [V].

### Inferences
- [?] Minimum satin width for metallic: no source states one. With a 2–3 mm minimum stitch length (TH4), a metallic satin narrower than about 2 mm violates the thread's own minimum, so treat 2 mm (smooth) / 3 mm (twisted) as the minimum column width and turn narrower metallic lines into a triple run of ≥ 2 mm stitches.
- [?] For 12-wt thread the minimum satin width follows the same logic: about 3 mm.
- [?] Where sources disagree on 60 wt, follow the thread maker (0.35 mm).

### Gaps
- Gunold, Isacord/Amann, Kingstar technical sheets: nothing readable (amann.com blocked; no result for the others).
- Madeira's metallic PDF tells the reader to mind the "minimum and maximum stitch length of the thread" but prints no numbers.
- No verified minimum column width or minimum radius for metallic.
- Reflective thread: only "challenging, follow the manufacturer" (Wubben) — no numbers.

---

## 5. Low-density and stylised looks: which style when, and its limits

### Takeaway
Each style has a recognisable trigger in the artwork (line-only, pixel grid, concentric shape, texture inside a flat colour) and a hard limit in the software manuals (lines must touch, spirals need hole-free shapes, radial fills bunch at the centre, open fills expose travel runs). Almost all of them can be produced with run stitches alone.

### Cited Findings

**ST1 — redwork / line art: when**
IF the artwork is outlines only, one colour, no filled areas / THEN redwork: run-stitch lines only / WHY "created with outline stitches, no filled objects", meant to mimic hand embroidery; designs with fills use branching instead — [Wilcom ES help, redwork](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Decorative/specialty/specialty-22.htm) [V]; [Hatch blog, redwork](https://hatchembroidery.com/resources/blog/unleash-your-inner-embroidery-artist-with-redwork) [V].

**ST2 — redwork: passes**
IF a line is redwork / THEN it gets exactly two passes or one bean (triple) — "no more and no less"; first pass a single run, second pass the visible type (single, triple, backstitch, stem); the whole object starts and ends at the same point / WHY one pass looks thin and uneven beside doubled lines; three passes look heavy — [Lindee Goodall, The truth about redwork](https://lindeegembroidery.com/blog/item/the-truth-about-redwork-designs-2) [V]; [Wilcom ES help](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Decorative/specialty/specialty-22.htm) [V].

**ST3 — redwork: lines must connect**
IF lines do not touch or cross / THEN connect, extend or enlarge them in the artwork first; each unconnected group becomes a separate run with a trim / WHY the sequencer needs a connected graph; tie stitches and trims "are more obvious on runs than on satins and fills" — [Hatch](https://hatchembroidery.com/resources/blog/unleash-your-inner-embroidery-artist-with-redwork) [V] ("Make sure the lines are touching, otherwise it will not work"); [Goodall](https://lindeegembroidery.com/blog/item/the-truth-about-redwork-designs-2) [V].

**ST4 — bean versus double run**
IF the fabric is quilted, thick or the runs are long / THEN bean stitch; a bean must start and end at opposite ends of its path — where it cannot, sew a single run out and a bean back / WHY a return pass misregisters on long runs and loops on thick batting; bean compresses fabric evenly — [Goodall](https://lindeegembroidery.com/blog/item/the-truth-about-redwork-designs-2) [V].

**ST5 — multi-colour line art**
IF line art has several colours / THEN build and sequence each colour separately and expect trims (22 in Goodall's example against 0 for the one-colour version) / WHY the path can no longer be continuous — [Goodall](https://lindeegembroidery.com/blog/item/the-truth-about-redwork-designs-2) [V]; [Wilcom ES help](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Decorative/specialty/specialty-22.htm) [V]. Benchmark: 466 objects, 6,414 stitches, no trims, at least 4 hours digitising plus as long redrawing.

**ST6 — run stitch length for the look**
IF lines must hug sharp curves / THEN about 1.8 mm; IF a hand-made look is wanted / THEN about 4.0 mm / WHY short stitches follow the line; long ones read as hand stitches — [Wilcom ES help, stitch length](https://docs.wilcom.com/embroiderystudio/26/en/OnlineHelp/Digitizing/stitches/Stitch_length_settings.htm) [V].

**ST7 — bean weight**
IF a bean line should read as one hand stitch row / THEN 2–3 passes; IF a chunky hand look / THEN 5–6 passes; use on thin script fonts and on outlines of chunky designs / WHY pass count sets line weight — [Impressions, Break Away](https://impressionsmagazine.com/process-technique/break-away-from-boring-embroidery/28578/) [V].

**ST8 — hand-stitch effect on satin and fill**
IF a satin or fill must look hand-worked ("long and short") / THEN randomise stitch length, angle and count; with satin turn auto-split off; turn underlay off on small objects; open the spacing as the count factor rises; avoid tatami (its split lines show) / WHY regularity is what reads as machine-made; high length values can create jumps — [Wilcom ES help, hand stitch effect](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Decorative/specialty/specialty-7.htm) [V].

**ST9 — faux chain, whip and loose satin**
IF the order asks for chain stitch on a lockstitch machine / THEN imitate with layered triangles; "whip" = satin with several passes in the same place; lofty loose satin is sewn over wash-away felt / WHY a true chain needs a chenille-type machine — [Impressions, Break Away](https://impressionsmagazine.com/process-technique/break-away-from-boring-embroidery/28578/) [V].

**ST10 — cross-stitch conversion**
IF the artwork is a pixel grid or the order says cross stitch / THEN place crosses on one grid shared by every object; a cell becomes a cross when the shape covers more than 50 % of it; add fractional crosses or expand the shape by about 0.2 mm at boundaries; switch off underlay and pull compensation; stitch angle is ignored; thread count 2, 4 or 6 passes sets bulk; maximum stitch length must exceed the cross diagonal; pixelise outlines to avoid jumps / WHY crosses that miss the common grid look wrong where colours meet; diagonally touching crosses otherwise separate — [Wilcom ES help, cross stitch fill](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Decorative/specialty/specialty-20.htm) [V]; [Ink/Stitch cross stitch](https://inkstitch.org/docs/stitches/cross-stitch/) [V]. Wilcom calls it "a low-stitch-count technique often combined with appliqué".

**ST11 — motif (pattern) fill**
IF a flat area should carry a repeated decorative pattern, or a solid fill needs a pattern on top / THEN motif fill: motifs repeated in rows; set size, row and column spacing, row offset; no automatic underlay; stitch angle has no effect / WHY it is open stitching — underlay would show through — [Wilcom ES help, motif fills](https://docs.wilcom.com/embroiderystudio/27/en/OnlineHelp/Decorative/motifs/motifs-7.htm) [V]; [Hatch blog, decorative stitch types](https://hatchembroidery.com/resources/blog/feature-focus-decorative-stitch-types-in-hatch-embroidery) [V].

**ST12 — programmed / embossed fill**
IF a flat colour shows a woven, tiled or embossed texture / THEN program split: needle penetrations arranged in a tile pattern inside satin or tatami; digitise the stitch angle at about 45° to the pattern / WHY "if stitch rows run parallel to the pattern lines, they rarely intersect, and the pattern may not show" — [Wilcom ES help, program splits](https://docs.wilcom.com/embroiderystudio/26/en/OnlineHelp/Decorative/patterns/Apply_program_splits.htm) [V]. On layered fills put the texture only in the top layer — [Impressions, Easy Embroidery Alignment](https://impressionsmagazine.com/process-technique/easy-embroidery-alignment/23375/) [V].

**ST13 — carved lines and stamps**
IF a satin or fill needs drawn detail without another colour (veins, creases, a logo pressed into a fill) / THEN user-defined split lines or a carving stamp: lines of needle penetrations inside the object, roughly perpendicular to the stitch angle; with satin turn auto-split off / WHY penetrations along the line make a groove; lines parallel to the stitches vanish — [Wilcom ES help, user-defined splits](https://docs.wilcom.com/embroiderystudio/26/en/OnlineHelp/Decorative/patterns/User-defined_splits.htm) [V].

**ST14 — contour fill**
IF a shape should show light and shade following its outline (petals, leaves, rings, borders) / THEN contour fill: "standard" keeps a constant number of lines (denser where the shape narrows), "even density" for varying widths, "spiral" only for closed shapes with two outlines (rings; for a solid disc digitise a ring with a tiny hole); cut the tips off pointed shapes / WHY stitches bunch at points; a spiral needs an inner boundary to end on — [Wilcom ES help, contour fills](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Decorative/curves/curves-3.htm) [V]. Ink/Stitch: "inner to outer" copes with bottlenecks, "single spiral" runs outside-in, "double spiral" starts and ends at the outer border; underlay does not follow the contour — [Ink/Stitch contour fill](https://inkstitch.org/docs/stitches/contour-fill/) [V].

**ST15 — spiral / circular fill**
IF the shape is simple, in one piece, with no holes or islands / THEN spiral fill is allowed; holes are ignored and long shapes spill outside the outline / WHY the spiral is generated from one centre — [Wilcom ES help, spiral fills](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Decorative/curves/curves-6.htm) [V]; Ink/Stitch's circular fill centres on the geometric centre and tolerates holes — [Ink/Stitch circular fill](https://inkstitch.org/docs/stitches/circular-fill/) [V].

**ST16 — radial fill**
IF the artwork radiates from a point (sun, flower centre, wheel, iris) / THEN radial fill on satin or tatami, and prevent centre build-up: enlarge the centre hole, or move the centre into an existing hole or outside the shape, or open spacing about 20 %, or jag the inner edge; on small objects use edge-run underlay only / WHY every stitch converges on the centre and bunches — [Wilcom ES help, radial fills](https://docs.wilcom.com/embroiderystudio/26/en/OnlineHelp/Decorative/curves/Radial_fills.htm) [V].

**ST17 — ripple**
IF a light, rhythmic concentric look is wanted on one simple closed shape (flower, bird, abstract) / THEN ripple: a run that spirals between outline and centre with a fixed number of lines and variable spacing; open paths ripple back and forth; use a single path without holes / WHY it is part running stitch, part fill; combined paths are not supported — [Ink/Stitch ripple stitch](https://inkstitch.org/docs/stitches/ripple-stitch/) [V]; [Hatch blog](https://hatchembroidery.com/resources/blog/feature-focus-decorative-stitch-types-in-hatch-embroidery) [V].

**ST18 — stipple, maze, meander**
IF a large area needs texture at very low stitch count (backgrounds, quilting look, soft garments) / THEN a wandering run fill: stipple (random wander, optional inset from the outline, run count for a heavier line), maze (double spiral following the contour that "never crosses itself", single run), or meander (quilting patterns, scale in %) / WHY these "add texture and keep stitch counts low on larger embroidered areas" — [Wilcom ES help, open stitching](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Decorative/specialty/specialty-10.htm) [V]; [stipple](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Decorative/specialty/specialty-12.htm) [V]; [maze](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Decorative/specialty/specialty-13.htm) [V]; [Ink/Stitch meander fill](https://inkstitch.org/docs/stitches/meander-fill/) [V]. A Wilcom example that swapped tatami and satin for contour, maze and stem stitch reports under a quarter of the stitches and 8 trims instead of 31 — [Wilcom blog, search excerpt](https://wilcom.com/resources/blog/high-impact-low-stitch-count-designs) [S].

**ST19 — open (light) tatami**
IF a tatami is opened up for a vintage, shaded or see-through look / THEN turn automatic underlay off and move travel runs to the object's edges (Wilcom "Trapunto") / WHY with wide spacing, underlay, travel runs and overlapping segments show through and "spoil the effect" — [Wilcom ES help, tatami density](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/stitches/stitches-14.htm) [V]; [trapunto](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Decorative/specialty/specialty-15.htm) [V].

**ST20 — knock-down / support mesh numbers**
IF a light mesh is wanted as a base or as a flattened field / THEN two passes at 2–3 mm spacing, 3–4 mm stitch length, 45° then 135° (about 370 stitches per square inch); the one-pass alternative is tatami at about 0.6 mm spacing, 3.5 mm length, 45°, extended a couple of millimetres past the design (about 725 stitches per square inch) / WHY holds pile down and supports fine run detail while staying pliable — [Erich Campbell, texture](https://www.erichcampbell.com/texture-machine-embroidery-towels-fleece-fur/) [V].

**ST21 — open borders**
IF an edge should be light rather than solid / THEN zigzag (sawtooth) or E-stitch (comb) border / WHY fewer stitches; standard for appliqué edges — [Wilcom ES help, decorative borders](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Decorative/specialty/specialty-11.htm) [V].

### Inferences
- [?] **Style detection from the picture**: (a) only strokes, one colour, no closed filled regions → ST1; (b) visible square pixel grid or ≤ ~60 × 60 cell artwork → ST10; (c) concentric bands inside a shape → ST14/ST17; (d) rays from a point → ST16; (e) regular texture inside one colour region → ST12; (f) explicit order words (스케치, 라인, 레드워크, 빈티지, 손자수 느낌, 십자수) override the picture.
- [?] Cross size: no source read gives millimetres. Hand cross-stitch 14-count cloth is 1.8 mm per cross; a machine cross needs a diagonal of at least about 2 mm to form, so 2.0–2.5 mm cells are a reasonable default to test.
- [?] All styles in this section except ST8, ST12 and ST13 are run-stitch paths; a run/satin/tatami program can generate them if it has the path planners (Eulerian double-run for redwork, spiral/offset generators for contour, ripple and maze).

### Gaps
- Candlewick (French-knot look): no source found.
- "Sketch style" as a named commercial product: only Wilcom's one-line "Freehand" description; no numeric recipe.
- No manual prints default spacing or stitch length for contour, spiral, maze, stipple or motif fills.
- Wilcom's hand-stitch blog post and Mr X Stitch's bean-stitch article could not be opened.

---

## 6. Large areas: sections, multi-hooping, fewer stitches, soft hand

### Takeaway
Large work is made lighter by changing structure, not by thinning a normal fill: fabric instead of thread, three thin fill layers instead of one dense one, open run fills, or leaving garment colour as part of the picture. Splitting across hoops is done between objects and colours, with an overlap for registration marks.

### Cited Findings

**LG1 — enlarging a chest design to a back**
IF a design is scaled from about 3.5 in to about 17 in / THEN run outlines must become satin columns, each fill needs a double tatami underlay at 90° to itself (a lattice), every column must sit on an edge-run under the fill it borders, and areas that would need split satin become fills with longer stitches / WHY a run that outlined a 9 cm logo is invisible at 43 cm; long satins must be split and lose their look — [Impressions, Easy Embroidery Alignment (Lee Caroselli-Barnes)](https://impressionsmagazine.com/process-technique/easy-embroidery-alignment/23375/) [V].

**LG2 — layered fill instead of a dense fill**
IF a large area must stay soft and flat / THEN three fill layers, each at one third of full density (the density of a first underlay), all at 0°: layer 1 top → bottom; layer 2 reversed with an edge-run underlay; layer 3 top → bottom; texture or pattern only in layer 3; no extra underlay or pull compensation / WHY a thin layer has almost no pull, so the three together do not distort; reported about 30 % fewer stitches and none of the "cardboard-like" feel — [Impressions, Easy Embroidery Alignment](https://impressionsmagazine.com/process-technique/easy-embroidery-alignment/23375/) [V].

**LG3 — fabric or open stitch for the biggest regions**
IF one flat region dominates the count / THEN appliqué (AP1) or an open run fill (ST18); IF the garment colour equals a picture colour / THEN leave that area unstitched and frame it with satin (embossing, TN4) / WHY fewest stitches, softest result; embossed designs are "light and production-friendly" — sources at AP1, ST18, TN4.

**LG4 — multi-hooping: where to split**
IF the design exceeds the sewing field / THEN split between objects and colour blocks, keep whole objects in one hooping, sew an overlapped object before the one that overlaps it, background before foreground, and aim for the fewest hoopings; objects that must be cut are split without adding needle penetrations and their underlay is recalculated / WHY every re-hooping adds registration error; continuous-path designs (mandalas, knots) split poorly — [Wilcom ES help, multi-hooping](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Production/multihoops/multihoops-3.htm) [V]; [Hatch blog, multi-hooping](https://hatchembroidery.com/resources/blog/multi-hooping-large-designs-with-hatch-embroidery) [V]; [EmbroideryHoop multi-hooping article, search excerpt](https://embroideryhooping.com/blogs/articles/hatch-multi-hooping-part-1-split-large-designs-for-small-hoops-without-alignment-nightmares) [S].

**LG5 — multi-hooping: overlap**
IF two hoopings adjoin / THEN their sewing fields must overlap so registration marks fit: at least 10 mm (Wilcom) to 30 mm (Bernina) / WHY with no overlap no marks can be placed — [Bernina and Wilcom help, search excerpts](https://softwarehelp.bernina.com/en/MainHelp/PART_Processing/hooping/hooping-9.htm) [S].

**LG6 — soft hand on stable fabric**
IF the base is stable (twill appliqué, heavy jacket) / THEN reduce underlay and density slightly and drop satin outlines around fills where the look allows / WHY stability comes from the fabric; extra stitches only add stiffness and movement — [Embroidery Legacy](https://embroiderylegacy.com/?p=14968) [V].

**LG7 — do not chase stitch count with long runs**
IF stitch count is cut by lengthening running stitches to 4 mm or more / THEN expect the machine to slow down / WHY machines reduce speed on long stitches, so time is not saved — [ASI, search excerpt](https://members.asicentral.com/news/how-to/october-2019/how-to-reduce-stitch-count-without-jeopardizing-quality/) [S].

**LG8 — size ceiling**
IF a jacket back is requested / THEN keep it to about 12–13 in (305–330 mm) on a roughly 15-in hoop / WHY hoop field limits — [truedigitizing.com, search excerpt](https://www.truedigitizing.com/blog/embroidery-digitizing-for-jackets) [S].

### Inferences
- [?] The 50–250 mm range of this program rarely needs multi-hooping on commercial machines; it matters for home machines with 100 × 100 or 130 × 180 mm fields. The program should take the hoop field as an input and, if the design does not fit, split by LG4–LG5 or decline.
- [?] LG2 is directly implementable with tatami only: three passes at spacing 3 × normal (about 1.2 mm), which also matches Campbell's light-mesh spacing range (ST20).

### Gaps
- No source read states how to choose section boundaries inside one hooping beyond the registration rules already in the rulebook (region-by-region completion).
- The Wilcom low-stitch-count blog and ASI stitch-reduction article were blocked; their numbers are excerpts.
- No measured stiffness or drape figures for "soft hand".

---

## 7. Techniques a run/satin/fill program must recognise and decline

### Takeaway
Chenille, sequins, cording/taping, boring and true merrow need machine hardware or functions that a lockstitch stitch file cannot express; free-standing lace is expressible but needs a guaranteed-connected structure. The program should detect the request from order words or picture features and say so.

### Cited Findings

**XX1 — chenille**
IF the order says chenille / varsity (letterman) letter / 샤닐 / 사가라 (相良), or the reference shows a fuzzy looped pile with a chain border on felt / THEN decline: needs a chenille machine / WHY chenille uses a hooked needle and a looper, no bobbin thread, and only two stitch types (moss loops for fills, chain for borders), sent as machine functions that only chenille or combination machines read; it "looks best at larger size", cannot do intricate detail, and small stitch clusters or sharp angles break yarn — [Wilcom Chenille Supplement (PDF)](https://docs.wilcom.com/embroiderystudio/28/en/downloads/ChenilleSupplement.pdf) [V]. Offer instead: felt appliqué with satin border, or the faux-chain of ST9.

**XX2 — sequins**
IF the order says sequin / 스팽글 or the reference shows rows of overlapping discs / THEN decline: needs a sequin device and a sequin-capable machine format; drops and fixing stitches are generated per sequin / WHY the sequin feed is a machine function — [Wilcom ES help, sequin runs](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Mixed/sequin_basics/sequin_basics-9.htm) [V].

**XX3 — cording, taping, coiling**
IF the reference shows a cord, braid or ribbon laid on the surface and couched down / THEN decline: needs a cording/taping attachment / WHY these are separate machine types or attachments — [Wilcom Chenille Supplement](https://docs.wilcom.com/embroiderystudio/28/en/downloads/ChenilleSupplement.pdf) [V] (lists machines "for taping, cording and sequins").

**XX4 — boring / eyelets / cutwork**
IF the reference shows holes through the fabric edged with satin (eyelets, broderie anglaise, cutwork) / THEN decline unless a borer or manual cutting step is accepted; the construction is: stabilising run round the hole → borer cuts (run length 1.0–1.5 mm, no tie-ins) → zigzag at about 3 mm stitch length → satin cover / WHY every penetration with the borer on is a knife cut — [Wilcom ES help, boring holes](https://docs.wilcom.com/embroiderystudio/26/en/OnlineHelp/Mixed/mixed/Digitize_boring_holes.htm) [V].

**XX5 — true merrow border**
IF the order says merrow / 메로 / overlock edge / THEN the program outputs no border and reports that the edge is made on a merrow machine after embroidery (see PA1) / WHY not part of the embroidery file — [Impressions, emblem ordering](https://impressionsmagazine.com/build-your-business/ordering-perfect-embroidered-emblem/37029/) [V].

**XX6 — free-standing lace**
IF the order is lace with no base fabric (water-soluble stabiliser only) / THEN decline unless every element is tied into a connected mesh; a thread-only piece needs a three-layer support mesh at opposing angles beneath it / WHY once the stabiliser dissolves, anything not interlocked falls apart — [Erich Campbell, patches](https://www.erichcampbell.com/how-to-make-patches-embroidery-machine/) [V] (mesh "resembles the support mesh in free-standing lace"); construction rules already in `east_asia_primary_pages.md` §16.

**XX7 — reflective and other difficult threads**
IF a colour is reflective thread / THEN warn rather than generate with default numbers / WHY a 30-wt reflective thread is "challenging and requires the manufacturer's specific recommendations" — [Wubben, Impressions](https://impressionsmagazine.com/process-technique/custom-commercial-embroidery-working-with-specialty-threads/170472/) [V].

### Inferences
- [?] Three-way answer the program should give: **can do** (flat run/satin/tatami, redwork, cross stitch, motif and open fills, patch with satin border, appliqué/twill files with stops, metallic and weight-adjusted threads); **can do with a sew-out warning** (3D puff, raised satin, heat-cut patches, multi-hooping); **cannot do** (chenille, sequins, cording/taping, boring, true merrow, free-standing lace without connectivity, reflective thread without maker data).
- [?] Picture-only detection of chenille or sequins is unreliable; order text and product type (letterman jacket, dance costume) are the dependable signals.

### Gaps
- Sequin sizes, cording widths and cutwork cut tolerances were not researched in depth (out of scope: decline only).
- No Korean-language source read for 사가라/체닐 terminology; the keywords above are from general usage, not a cited page.

---

## 8. Tone-on-tone and monochrome: separation with angle and stitch type only

### Takeaway
With one thread colour the only separators are light direction (stitch angle), sheen (stitch length and type), relief (satin over fill, pile through negative space) and gaps; matte thread removes the first two, so the design must then rely on relief and outlines.

### Cited Findings

**TN1 — angle is the colour**
IF two same-colour areas touch / THEN give them different stitch angles; layers stitched in the same direction "sink in and blend", a contrasting angle makes the upper layer stand out / WHY satins at different angles send different amounts of light to the eye and are "perceived as different" — [Impressions articles, search excerpts](https://impressionsmagazine.com/process-technique/design-manipulation-embroidery/23053/) [S]. (Rulebook G2 already uses 45°/135° for same-colour garment panels.)

**TN2 — sheen by stitch length**
IF one area should look brighter than its neighbour / THEN long stitches in one direction (satin, long-stitch fill) for gloss, short stitches for matte / WHY long floats reflect, short stitches scatter — [Impressions, Easy Embroidery Alignment](https://impressionsmagazine.com/process-technique/easy-embroidery-alignment/23375/) [V]; [Mr X Stitch, single-colour embroidery, search excerpt](https://www.mrxstitch.com/single-color-machine-embroidery-one-thread-many-qualities) [S].

**TN3 — keep fill and border from merging**
IF a satin border sits on a same-colour fill / THEN turn the fill 10–12° away from the border's stitch angle (or, for edge splitting, 15–20° off horizontal); where they must align, feather the inside of the border 0.2–0.4 mm or add a small zigzag under it / WHY parallel stitches fall between each other and the border disappears into the fill — [Campbell, Impressions, 3D foam](https://impressionsmagazine.com/?p=170457) [V]; [Campbell, Digitizing Disasters Part 1](https://impressionsmagazine.com/?p=168424) [V].

**TN4 — embossing on pile**
IF the garment is towel, fleece, velvet or fur and the order is tone-on-tone / THEN flatten a field with light fill and leave the motif as open negative space bordered by satin, so the pile "erupts" through; use a thick-stroked monogram or a simple shape with large openings; a 4 mm letter is swallowed by fine towelling without support / WHY the fabric's own texture is the contrast; small openings close up — [Erich Campbell, texture](https://www.erichcampbell.com/texture-machine-embroidery-towels-fleece-fur/) [V].

**TN5 — line styles on velvet**
IF the fabric is velvet and the look is engraved / THEN thread closely matched to the fabric, single-line styles only (backstitch via redwork, stem stitch, contour), standard 40 wt / WHY light lines sit in the pile and read as embossing; fills would crush it — [Hatch blog, velvet cushions](https://hatchembroidery.com/resources/blog/embroidered-velvet-cushions) [V].

**TN6 — line spacing in one colour**
IF parallel detail lines carry the drawing (engraving style) / THEN keep them 0.8 mm or more apart; under about 0.5 mm they read as solid fill; delete every second line if needed / WHY 40-wt thread width — [Campbell, Digitizing Disasters Part 2](https://impressionsmagazine.com/process-technique/preventing-embroidery-digitizing-disasters-part-2preventing-embroidery-digitizing-disasters-lettering-density-underlay-problems/169753/) [V].

**TN7 — small tone-on-tone text**
IF tone-on-tone text is small / THEN use a thread one shade lighter or darker than the garment / WHY keeps letters legible while hiding flaws — [Impressions, search excerpt](https://impressionsmagazine.com/process-technique/embroidery-thread-update/16371/) [S].

**TN8 — pattern as separator**
IF two same-colour areas cannot differ in angle (both must follow the same direction) / THEN give one a program-split pattern or carved lines (ST12–ST13), or change its stitch type (satin against tatami) / WHY needle-penetration patterns catch light differently from a plain fill — [Wilcom ES help, program splits](https://docs.wilcom.com/embroiderystudio/26/en/OnlineHelp/Decorative/patterns/Apply_program_splits.htm) [V].

### Inferences
- [?] Order of tools for a monochrome design: (1) angle difference ≥ 45° between touching areas; (2) stitch type change (satin beside tatami); (3) pattern/split in one area; (4) a 0.3–0.5 mm unstitched gap or a run outline; (5) only then a second shade.
- [?] With matte thread (TH9) steps 1 and 2 lose most of their effect; use relief (satin on top of fill), gaps and outlines.

### Gaps
- Erich Campbell's own single-colour and "digitizing dimension" articles (Mr X Stitch) could not be opened; TN1–TN2 rest partly on excerpts.
- No source gives a minimum angle difference in degrees for two same-colour fills to read as separate.
