# Vendor courses, vendor blogs and supplier guides — what they teach about digitizing ("punching")

Read on 2026-12-25 by fetching each page (`curl` → text) or PDF (`pdftotext`). This file records rules, numbers, procedures and worked examples only; nothing is copied wholesale.

## 0. Scope, evidence tags, and what was actually reachable

**Tags**

- **[V]** — I read the statement on the fetched page/PDF; the source key links to the URL.
- **[V·R]** — read on the fetched page, but the page is a **retailer blog** (Hooping Station). Those articles are the shop's own "educational study note and commentary" on a third-party YouTube tutorial (the digitizer is named in each), with hoop marketing mixed in. Numbers may be the shop's gloss rather than the teacher's. Treat as secondary.
- **[S]** — search-excerpt only (not used for new findings in this file; appears only when quoting earlier notes).
- **[?]** — my inference.
- "skim" in the ledger = I extracted the rule/number paragraphs by keyword, not the whole page.

**Reach summary (plain)**

| Site | Result |
|---|---|
| blog.hatchembroidery.com | Reachable. 123 posts enumerated; 19 digitizing posts read in full. Posts are short; the detail is in embedded videos/login PDFs, so numbers are sparse. |
| hatchembroidery.com/resources/blog | Reachable. 218 posts enumerated; 14 read in full, 11 skimmed. |
| academy.hatchembroidery.com | **Login/purchase-walled.** Only course titles, meta descriptions and some lesson lists are visible. No lesson content read. |
| productblog.wilcom.com | **Unreachable.** Root redirects to wilcom.com (not an allowed host); article URL returned 404; no sitemap/feed. Nothing read. |
| embroiderylegacy.com / digitizingmadeeasy.com | **Refused.** HTTP 403 "Security Verification" bot challenge. Tried once; nothing read. |
| embrilliance.com | Reachable. 279 post titles enumerated; 13 posts + 4 product pages read. Mostly project posts pointing to videos; a few real lessons. |
| www.zsk.de | Reachable. 15 pages read/skimmed; two are genuinely detailed (small embroideries, fixing stitches). |
| www.madeirausa.com | Reachable. 14 PDFs (density guides + webinar slide decks) read as extracted text; slide images not seen. One image-only PDF (How to Use 3D) unreadable. |
| www.madeira.com | Reachable. 4 best-practice pages/PDFs + data sheets read. |
| hoopingstation.com (retailer) | Reachable for ~30 requests, then the site began answering 403 "Verifying your connection…". 29 articles read as rule/number extracts before that. 3,549 articles exist; 254 have "digitiz" in the slug. |
| embroideryhoopstore.com (retailer) | **Refused.** 403 "Verifying your connection…" on the first article. Nothing read. (3,561 article URLs enumerated from the sitemap only.) |

---

## 1. Takeaways

1. **Everyone teaches the same skeleton:** decide application and final size first → split into objects by depth → choose stitch type by local width → set angle → underlay before density → overlap instead of butt → route so travel is buried → sample → adjust. Vendors differ in numbers, not in the skeleton.
2. **Satin is governed by width.** Below ≈1–1.5 mm use run/finer thread; ≈2–7 mm is the satin zone; ≈7–9 mm needs split/auto-split; above that use fill. For 3D foam the window shifts to ≈3–10 mm.
3. **Complex satin is split, not stretched.** Sources agree: break a column into single-direction strokes, overlap the strokes (0.2–1.5 mm depending on source and size), cap or mitre corners, and order the pieces so the last stroke covers the joins and the connectors.
4. **Under a patchwork of textured/open fills, lay one light "global underlay" silhouette** (Hatch: tatami at 0.8–3 mm spacing, its own underlay off) and reduce each top object's underlay to edge run.
5. **Small text is a different regime:** thread #60/#75/#100, density tightened to match the thread, centre-run-only underlay, manual tiny tie-ins, no trims between letters, satin ≥ 1 mm.
6. **Trims are expensive** (≈6–10 s, or "≈120 stitches" each). Travel under later satin/fill; trim only across open fabric.
7. **Vendors are candid about auto-digitizing:** it needs clean, few-colour, crisp-edged art; it picks satin vs fill per colour area; photos, gradients and fine detail need rework; a sample sew-out is still required. Embrilliance declines to ship one at all.

---

## 2. Rules by topic

### T1. Planning, first questions, artwork analysis

- First question is the **application**: it "dictates your density, underlay, and pull compensation" (finished cap vs jacket vs polo). [V·R] [HS28]
- First steps listed by Madeira's panel: type of art, customer expectations, **size and location on the garment, hoop size**. [V] [M3]
- **Resize the artwork to the final sewn size before placing any stitch** (examples: 3.44 in → 2.25 in for a cap; 2.0 in → 1.5 in; "resize to 2.5 in before digitizing"). [V·R] [HS3] [HS28] [HS7]
- **Measure before choosing stitch types**: column widths, small openings, widest column, smallest stroke. [V] [M3]; worked measurement example: stroke 1.83–1.85 mm → standard satin; a 10.9 mm detail → fill; 0.75 mm text → run. [V·R] [HS9] [HS19]
- "Think in areas instead of lines and decide which parts become 3D." [V] [Z4]
- Simplify the art for embroidery: too many outlines → one satin outline; thin details → run stitch or drop; busy logo → simplify and avoid blends; small tag-line → enlarge, stack, or sew tone-on-tone. [V] [M4]
- "Read-out" (letting the garment show as one of the colours) needs a decision per garment colour; otherwise fill that colour with thread. [V] [M4]
- For performance wear: "Prepare art – simplify and remove excess detail." [V] [M3]
- Create lettering **first** at an embroidery-sensible size and fit the surrounding shape to it, not the reverse ("One of the biggest mistakes beginners make is drawing the outer shape … and only thereafter trying to squeeze lettering inside"). [V] [E3]
- Plan the assembly/sequence **before** digitizing (placement line, when material is added, which border finishes the edge). [V] [E3]
- Vector/SVG shapes are a starting point only: "the shapes in most SVG files are drawn for paper or vinyl cutting rather than embroidery" — keep, adjust, or redraw them as embroidery objects. [V] [E8]
- Fewer nodes: "More nodes are not necessarily better"; fewer nodes give smoother curves and cleaner stitching. [V] [E3]; same advice [V·R] [HS1] [HS10] [HS19]
- Hatch Academy syllabus (titles only, content not read): "Analyzing Artwork & Existing Designs … learning to think like a digitizer", "analyze a design from start to finish before you start", "12 Steps to Check an EMB File". [V, titles only] [HA]

### T2. Splitting artwork into objects and layers; stitch order

- Decide what is in front/behind; **digitize the back first, the top last** (or resequence afterwards). [V] [H3]
- "Think which parts are furthest from the viewer" → those first; **big background parts first, small decorative elements after**, on top. [V] [H17]
- A design with a lot of fill and stitches-on-stitches: add a **basting rectangle first** (single run, in a colour used nowhere else so it sorts first). [V] [H17]
- After digitizing everything, group by colour ("Optimize Color Changes"), then order the colour blocks; **same-colour objects that must sew at different stages need more than one block of that colour**; the large body object goes first. [V] [H13]
- **Colour-sorting trap:** "stitch order is structure" — moving an object only to merge colours can uncover travel runs and underlay that later objects were built to cover. Reorder in small moves and re-check. [V·R] [HS24]
- **Finish-as-you-go for outlined lettering/objects:** sew a letter, then its outline immediately; do not sew all fills and then all outlines (fabric shifts ≈1 mm → gap one side, overlap the other). Critical on caps. [V·R] [HS24]; Madeira's caps deck says the same thing as "Adding color changes". [V] [M7]
- Caps: centre → out and brim → up. [V] [M7] [M9]; [V·R] [HS3] [HS15] [HS28]
- Performance wear: "Sew from bottom up, inside out and avoid trapping material." [V] [M3]; "Work from the center of the design out, from the bottom up." [V] [M6]
- Centre-out on flat goods is "only necessary for larger fill areas of 3\" or more". [V] [M12]
- Patches: digitize the border first (as reference) but **sequence it last**. [V] [H18]
- Build all objects first, then add connectors ("Outside-In"): connecting as you go "locks in bad decisions" before you know where cover layers sit. [V·R] [HS17]
- Layer count is a quality signal: Embrilliance's density map marks spots with "six layers or more of thread, which undoubtedly will produce poor embroidery results". [V] [E16]

### T3. Stitch type by width and purpose

| Local width | Choice | Source |
|---|---|---|
| < 1 mm | Not satin with 40-wt. Run / triple (bean) run, or finer thread (#100 for satin < 1 mm) | [V] [Z1]; [V·R] [HS9] [HS26] |
| satin minimum | **≥ 1 mm** for #60 and #75 thread | [V] [Z1] |
| satin minimum (40-wt, retailer) | 1.5 mm ("Do not go below 1.5 mm") | [V·R] [HS1] [HS5] [HS10] |
| < 2 mm | run or triple run (one retailer's "consensus" table) | [V·R] [HS19] |
| 2–7 mm | satin "golden zone" (2.5–3.5 mm easiest) | [V·R] [HS19] [HS5] [HS1] |
| 7–9 mm | split satin / auto-split or heavy underlay | [V·R] [HS19] [HS5] |
| > 9 mm | tatami fill mandatory | [V·R] [HS19] |
| > 12 mm / 12.1 mm | a single satin stitch this long is converted to a jump by software/machines; "Never exceed 12 mm" | [V·R] [HS1] [HS12] [HS21] |

- Melco DesignShop applies two automatic thresholds: satin stitch lines **> 6 mm** (60 pt) get mid-column penetrations (patternless random fill, 5 mm stitch); fill stitch lines **< 2 mm** (20 pt) switch to satin (raise to 3 mm for cleaner narrow tips). Forcing tatami into a 1–1.5 mm width perforates the fabric. [V·R] [HS14]
- Hatch auto-split starts at about 7 mm. [V] [H9]
- Thin detail lines: simplified run stitch; finer thread; or delete. [V] [M4]
- Large blocks: tatami, because satin that wide snags. [V·R] [HS21]
- A patch of small grass on a cap is **not** one tatami fill ("dark smudge") but separate satin blades. [V·R] [HS28]
- A run-stitch border that looks "fuzzy and unattractive" or sits out of registration → change it to a satin border. [V] [M8]
- Satin is the only sensible stitch over 3D foam (fill "drives down the height"). [V] [M5] [H9] [Z4]

### T4. Stitch angles

- Satin: keep stitches roughly perpendicular to the column edges ("rails", "river banks"); wireframe rungs must never cross. [V·R] [HS7] [HS8]; 3D: "perpendicular to the edges", gentle transitions at corners. [V] [M5]
- Do not make a satin column turn more than **180° between two point pairs**. [V·R] [HS7]
- Too acute a stitch angle against the edge → needle deflection and thread shredding. [V·R] [HS7]
- Two adjacent satin columns with the same angle "blend together into a blob" — rotate one by 45° or 90°. [V·R] [HS1]
- Performance wear fills: "Fill stitches are angled 105 to 120 degrees. Avoid 45, 90, and 0/180 degrees." [V] [M12]; "Avoid fill stitch directions that challenge fabric bias"; "Avoid curved fills." [V] [M3]
- Background fill at 15° instead of the default 45° (so it does not fight the weave). [V·R] [HS19] [HS2]
- Many embossed/pattern fills all at one angle are "not ideal from a push-pull perspective" → add a global underlay. [V] [H3]
- Fur and feathers: angles follow the growth direction. [V] [HM1] [H1]
- Curved angle fields (Hatch "Florentine") make stitches follow the body curve for a 3D look; keep stitch length ≤ 4.00 mm with Florentine. [V] [H12] [H5]
- Two full layers of the same object: rotate the top layer **90°** "so the stitches of the top object don't sink into the stitches of the bottom one". [V] [HM11]
- Tatami underlay runs perpendicular (90°) to the top fill, never parallel. [V·R] [HS2]

### T5. Underlay

- "New digitizers might be tempted to increase stitch density, but it is much more effective to apply underlay." [V] [H7]
- Purposes: stabilise garment, loft/stop sinking in pile, clean edges, make top stitching look denser; chosen by fabric, top stitch and size. [V] [M3] [H7]
- "Larger areas and stretchy fabrics such as knits and pique generally need more underlay than smaller areas and firm fabrics like drill or leather." "On knits, edge runs are best." Tatami underlay for extra lift. [V] [H7]
- **By satin width** (retailer table): ≈2.5 mm → centre run only (run length ≈2.2 mm; 1.8 mm for text under 5 mm tall); ≈4 mm → add edge run; 6–8 mm+ → zigzag / double zigzag; column < 3 mm keep underlay light. [V·R] [HS2] [HS1]
- Small lettering: centre run, 1–2 passes. [V] [M3]; "even the thinnest satin stitch under 1 mm should include at least a single row of running stitches". [V] [Z1]; lettering < 4 mm: one retailer write-up says turn underlay off. [V·R] [HS25] — **disagrees with ZSK**, see §4.
- Edge-run inset: 0.35 mm standard; 0.6–0.7 mm on tight curves (fix for underlay peeking at corners). [V·R] [HS2]; underlay ≈0.5 mm inside the edge. [V·R] [HS13]
- Underlay run length on tight curves: 4 mm cuts the corner and shows; use ≈2.8 mm. [V·R] [HS13]
- Tatami underlay spacing ≈3–4 mm; double tatami = cross-hatch (45°). With a strong underlay, open the top spacing 0.40 → 0.42–0.45 mm. [V·R] [HS2]
- **Global underlay** (one light silhouette under many abutting objects): tatami spacing 3 mm (kangaroo, embossed fills), 1 mm (squirrel), 2 mm (chameleon tail), 0.80 mm (mammoth fur); its own underlay off; top objects reduced to edge run; colour chosen to blend with the fabric because open fills show it. [V] [H3] [H4] [H5] [H1]
- Objects sewn **on appliqué fabric**: tatami fills get no underlay; backstitch and satin details keep underlay "for durability and definition". [V] [HM1]
- A satin border lying on a tatami fill: the fill acts as underlay → lighten the satin's own underlay. [V·R] [HS2]
- Fur/satin shading layers: all underlays off. [V] [H1]
- Performance wear: "Use cross hatch underlay or layered fills to minimize fabric stress"; "2 layers of open, or Tatami, underlay with a small stitch length". [V] [M3] [M12]
- Badge base: outline → 3 underlay layers (2nd cross-hatch) → fill "to create fabric". [V] [M11]
- 3D foam: no normal underlay (it would flatten the foam). [V] [H9] [Z4]; Campbell: no edge runs; use caps and "planks" instead. [V] [M5]
- Terry/pile: knockdown/laydown stitch = a light global underlay extending "a few millimeters past the edge of the design"; bidirectional (mesh) for hard knits and high pile. [V] [E15] [HM6] [HM8]
- **Counter-view (Madeira, puckering):** "Minimise underlay stitches… Also try to reduce the stitch density." [V] [C1] — see §4.

### T6. Density (row spacing)

- Baseline for 40-wt: **0.40 mm** (51 satin stitches/cm). [V] [M1]; Hatch's default satin spacing is 0.36 mm. [V] [H9]
- By thread (Madeira guide, "rough guidelines"): 60-wt 0.35 mm; Polyneon 75 0.20 mm; Classic 30 0.50; Classic 12 0.80; Burmilana 12 0.90; metallic FS 40 0.40, FS 30 0.50, FS 20 0.80, CR 40 0.35–0.40; Supertwist 30 0.60; Frosted Matt 40 0.30–0.40; Luna 0.40–0.50; Reflect 0.45. [V] [M1] [M2]
- By thread for **small work** (ZSK): #60 0.30–0.25 mm; #75 0.25–0.20 mm; #100 0.20–0.10 mm (0.10 is the limit). "The smaller and narrower the shape, the less amount of stitches are needed." [V] [Z1]
- By fabric (retailer): 0.40–0.42 for soft T-shirts; unstable fabric: keep 0.40–0.42 and **add underlay rather than density**; caps 0.42–0.45; < 0.35 is the danger zone; > 0.45 sparse. [V·R] [HS9] [HS8]
- Curved satin swashes: 0.40–0.45 (0.30 too stiff). [V·R] [HS10]
- Tiny lettering (< 5 mm) often needs **opening** to 0.50–0.55 with 40-wt, large letters (> 20 mm) 0.40. [V·R] [HS29]
- Hatch lettering "automatically adjusts the stitch density to suit the width of the object". [V] [HM23]
- Shading layers: increase spacing "to various levels depending on the stitch angles and how dark or light" the shade should be. [V] [H4]
- Contour fill as a light second layer: spacing 4 mm, stitch length 3 mm. [V] [H5]
- A satin laid over a coloured global underlay: tighten to 0.3 mm so the underlay colour does not show. [V] [H5]
- 3D foam: ≈ double density — 0.16 mm (Hatch), 0.16–0.20 (ZSK), 0.17–0.25 (Campbell), 0.20–0.25 (Madeira caps deck). [V] [H9] [Z4] [M5] [M7]
- Performance wear: "Lighten densities as much as possible"; fill stitch length under 4 mm. [V] [M3]
- Global density scaling by percentage for a different fabric/thread (200 % spacing = half density). [V] [H8]
- Density-limit tools: limit by fabric + thread; ±25 % tuning at the same size; removing hidden stitches saves 15–30 % of stitches. [V] [E16]
- "More than three layers [of backing] indicates a design stitched too densely." [V] [Z8]; frequent thread breaks on one design → "check density first". [V] [Z13]

### T7. Push and pull compensation

- "Machine embroidery is not WYSIWYG." Stitches pull the fabric in along the stitch direction (gaps); fills push out at right angles to the stitch line. Amount depends on fabric, hooping, stabilizer, design size, fill type and underlay. [V] [H6]
- Experts compensate by **overlapping objects manually**; automatic pull compensation "overstitches" the outline on the sides where the needle penetrates. Different fills in different areas need different values; override per object. [V] [H6]
- "The firmer the fabric the less compensation is applied." [V] [HM25]
- Starting values (retailer write-ups): default 0.17–0.20 mm; woven 0.2–0.3; knit 0.35–0.5; fleece 0.40; corner gaps → +0.15 mm. [V·R] [HS1] [HS4] [HS9]
- Percentage systems: 110 % start; wovens 102–105 %; knits 108–115 %; percentage adds almost nothing to 1 mm columns, so small text needs an absolute minimum width (≈1 mm). [V·R] [HS27]
- Expect the machine to "steal" 10–20 % of satin width; test with a circle (1.0 in in file sewing at 0.9 in → more compensation). [V·R] [HS4]
- Satin caps/ends push **out**: pull a puff end-cap slightly inside the letter edge; "allow for push compensation" on end caps. [V·R] [HS23]; [V] [M5]
- Combining several solid designs in one hoop "may incur more pull compensation issues than … stitching out each design individually". [V] [HM14]

### T8. Overlaps, knock-outs and holes

- "Never digitize 'line to line'. If you want two shapes to touch, they must overlap." [V·R] [HS1]
- Overlap amounts quoted: abutting satin objects 1–1.5 mm; satin segments of one letter 0.2–0.4 mm (small) up to ≥ 1 mm; fill-to-fill joins ≈1 mm; a white satin letter over its background ≈1.5 mm; hole-fill overlap 0.4–0.8 mm for production. [V·R] [HS5] [HS7] [HS13] [HS3] [HS8] [HS20]
- A gap visible on screen "will be twice as big on real fabric". [V·R] [HS12]
- Fill meets border: build the border as the boundary; make the fill extend slightly past the **centre line** of the border. [V·R] [HS3]
- **Hole or no hole?** For a letter on a background fill at logo size, the write-up of a Wilcom lesson says stitch the letter **on top** rather than cut a letter-shaped hole (pull would open a gap around it). [V·R] [HS19]
- Remove overlaps where a large object sits on another: Hatch cuts a hole in the chameleon's head under the eye "to avoid having too many layers"; the patriotic star uses the top object as a "stamp" to "save a lot of thread and also stitching time" and avoid a "thick and rigid" design. [V] [H5] [H19]
- **Knock-out with a clear margin** for layered lettering: make a 5 mm offset of the top lettering, use the offset as the cutter, delete it, put the lettering back → 5 mm clear ring. [V] [HM4]
- "Remove Hidden Stitches… only removes stitches… completely covered… It doesn't create clear space around or 'knock out' elements"; and stitch editing "can't re-digitize the elements so that they stitch out in a different order, nor does it fix gaps or broken sequences in underlay and travel stitches". Therefore digitize the lower layer with the space left out: "if we don't want stitches to appear in a design, the best way… is not to fill those areas with stitches in the first place." [V] [E5]
- Appliqué overlaps: remove overlaps so only **one** layer of stitching exists where two appliqués overlap; "partial cover" removes only the cover stitch at the overlap and keeps placement/cut/tack. [V] [HM10]
- "Avoid multiple perforations in the same area." [V] [M11]
- Do not pile three layers of satin on a sharp curve. [V·R] [HS8]
- Hatch Academy has a course "All About Remove Overlaps… when, as well as when not to use it" (content not readable). [V, title only] [HA]

### T9. Complex satin — corners, junctions, splitting, overlapping

This is the topic the project owner asked for explicitly; the sources agree on the method even where numbers differ.

**Split or keep in one path?**

- Splitting is the default fix: "Sometimes, trying to do it all in one path causes ugly gaps" — for a capital **A**, the top cap is a separate element; a problem column is fixed by "Break the object into two overlapping segments." [V·R] [HS7]
- A letter **K** is built from separate column pieces so "overlaps blend instead of bulge"; order the pieces so the jump between piece 1 and piece 2 is covered by piece 3 (the vertical bar). [V·R] [HS19]
- An **M** with a messy top: weld the shapes, then slice a clean flat top cap; add angle lines at the open ends to force horizontal ends. [V·R] [HS15]
- Constant-width ("single-line"/steil) satin gives angles perpendicular to the line — fine for borders and block shapes; **serif and script letters need manually turned columns**. [V·R] [HS6]
- A satin wider than the limit is split (auto-split) or becomes fill (see T3). For 3D foam, splitting ruins the effect, so keep columns within the window. [V·R] [HS22]; [V] [H9]

**How much the pieces overlap**

- 0.2–0.4 mm between segments of a small letter; ≥ 1 mm between satin segments in a character-size design; 1–1.5 mm between separate satin objects. [V·R] [HS7] [HS13] [HS5]
- Closed satin loop: start and end overlap by about 3–5 stitches; or let the tool auto-close so start = end (no gap, no double-overlap lump). Put the seam on a straight run, not at a sharp corner. [V·R] [HS9] [HS6] [HS12]
- Too much overlap at a pivot gives a hard "pebble". [V·R] [HS9]

**Corners**

- In a sharp turn the inner stitches crowd and the outer ones fan. Two treatments: **cap** (flatten the turn) or **mitre** (a seam in the corner so the stitches change direction instead of stacking). "Avoid angles sharper than 30° without mitering"; enable one of them for anything sharper than 90°. [V·R] [HS6]
- Sharp points cannot be geometrically sharp (needle ≈0.75 mm): short-stitch the point or blunt the artwork slightly. [V·R] [HS19]; "Stitch shortening" is listed for 3D corners. [V] [M5]
- A point that sews blunt because the tool cuts the turn short: drag one side of the angle outward ≈0.5 mm. [V·R] [HS11]
- Use the straight-segment tool for spikes and the arc tool for curves; an arc tool rounds corners. [V·R] [HS13]
- Tools without auto-mitering stack stitches at V points → gaps or clumps. [V·R] [HS12]
- Squares that bunch at the corners → mitre (change the stitch angle in the corners) and slow down. [V·R] [HS4]

**Junctions (T, Y, column meeting column)**

- 3D: "in-column junctions – overlap and planks"; avoid tear-out and keep the interlace; angled points can be **tapered to a point** instead of capped. [V] [M5]
- 3D foam underlay elements are named "caps" (perforate/close the end of a stroke) and "joins" (keep the foam together in the middle of a letter, e.g. the bridge of an A). Connected letters get a connected, branched underlay. [V] [E10] [E9]
- Connector between strokes: leave from **inside the body** of the stroke (closest point), never along the bottom serif where the eye expects a clean edge; drop a run up into the leg of the next letter so its satin buries it. [V·R] [HS3] [HS15]

**Width variation and ends**

- A swash that varies 1.5–6 mm looks dynamic; a constant 3 mm "looks like a flat rope". Widest ≤ 7 mm unless split, thinnest ≥ 1.5 mm. [V·R] [HS10]
- Satin borders from a single centre line with a variable-width profile (taper/widen) and rounded or pointed ends. [V] [E2]
- Open ends of 3D columns must be closed (at 90° or 45°). [V] [Z4]
- Narrow satin (< 2 mm) sewn at a slant gives thinner edge coverage; keep small-letter end caps horizontal. [V·R] [HS15]
- Underlay/travel start points at a tip must sit 1–2 mm inside ("Underlay must always be narrower than the top stitch"). [V·R] [HS11]

### T10. Pathing, travel runs, trims, tie-ins/offs, colour order

- Travel stitch = a run from object to object "positioned so that they are completely covered by objects that stitch later"; benefits: faster, cleaner back with fewer tie-ins/offs, fewer nests, breaks and un-threadings after trims. [V] [E1]
- Same-colour objects that **touch**: put the end of A where B starts. Objects that **do not touch**: add a run ("walk") covered by a later object, and check that the run's colour will not show through the covering object. A solid block design with no gaps can reach zero jumps by planning colour-group order plus connecting runs. [V] [H3]
- "Apply Closest Join" minimises but does not eliminate jumps. [V] [H3]; "Closest point digitizing avoid trims for cleaner look." [V] [M3]
- Where travel is safe: under a future satin column; through the centre of a wide letter; along the perimeter where a satin border will sew (it becomes part of the border underlay). Unsafe: across open background — accept a trim. [V·R] [HS8] [HS17]
- Travel run stitch length: 2.5–3.0 mm (one source), 2.0–2.5 mm (another); < 1.5 mm chews the fabric, > 4–7 mm loops or snags. Keep it in the **centre** of the covering column. [V·R] [HS17] [HS18]
- Connect objects 2–4 mm apart; do not connect ones 10 cm apart. [V·R] [HS16]
- "If you can't hide it, feature it": turn the connector into a visible design line (shadow line, vein). [V·R] [HS17]
- Cost of a trim: 6–10 s (5–7 s in another write-up), or "up to 120 stitches of run time"; in the example (4,380 stitches, ≈36 trims) replacing trims with travel runs raised the stitch count by 116 yet shortened the run. [V·R] [HS5] [HS16] [HS21]
- Trim thresholds: jumps under ≈2 mm between small letters — no trim; force a trim when the jump exceeds ≈7 mm; Wilcom's auto-jump maximum length shown as 12.1 mm. [V·R] [HS9] [HS2] [HS21]
- Continuous sewing with no trims demands better stabilisation (the fabric never relaxes). [V·R] [HS16]
- Branching/auto-branching merges touching same-colour objects into one path with one start and one end. [V·R] [HS5]; Redwork does the same for outlines by sewing every line twice — lines must touch or cross; a complex outline is split into sections, each made Redwork, then joined by a travel run. [V] [HM24] [H4]
- Outline in one pass: one continuous triple-run line that retraces lines 2–3× where a heavier line is wanted. [V] [H2] [H5]
- **Tie-in (ZSK):** about 6 stitches of ≈0.7 mm in a line, then a back stitch and one more over the first. **Small objects:** stitches ≈0.4–0.5 mm placed in the centre as a small triangle so the first stitch is covered by the third, then small runs into the object's start. **Closed shapes** on slippery/elastic/thick material: a small-stitch line across the whole start/end corner. [V] [Z2]
- Tie-in "roughly 5" tiny overlapping stitches. [V·R] [HS1]
- Tiny letters: standard tie-ins are too large; begin with small manual stitches; "avoid the lockstitch on very small segments" (else 1–2 tie stitches); put the tie-and-trim "a few stitches up on the satin bar", not at the base or top; best is no machine trims between tiny letters. [V] [Z1]
- On vinyl/cork, move the start/stop of the finishing border to an inconspicuous place because the start tends to nest. [V] [E4]
- Colour order: group colours to cut thread changes, but accept extra colour changes where layering or registration requires them (caps). [V] [H13] [H17] [M7]
- Before sewing, check "sequence, size, stitches, trims and colours". [V] [Z7]
- Hatch Academy course title: "Mastering Connectors, Tie-In, Tie-Off, Trims, Auto Jumps" (content not readable). [V, title only] [HA]

### T11. Lettering and small text

- Each font has a valid height range; lowercase ≈ 70 % of uppercase height. Hatch examples: Run-stitch Block 4–6 mm; Tahoma, Times New Roman 6–40; Serif 1 6–30; Verdana 6–44; Comic 10–50; Edwardian Script 12–50; Typewriter 13–50; monogram fonts 18/25–100 mm. "Some fonts distort when they are resized outside of range." [V] [HM7]
- Never scale a standard font (built for 25–50 mm) down more than 10–15 %; use a small/micro font instead. [V·R] [HS26]
- **Thread by size (ZSK):** #60 by default for small work; #75 if details are not defined; satin ≥ 1 mm for both; #100 for satin under 1 mm or run elements; lettering down to 1.5 mm. Needles Nm 55–65. Speed ≈700 spm. Knit/piqué is a poor ground for small text. The machine's short-stitch clean-up filter (e.g. 0.5 mm) must be relaxed or it deletes needed stitches. [V] [Z1]
- Small lettering (Madeira): measure column widths and openings; centre-run underlay 1–2 passes; #60 or #75 with matching density; needles 60/8–70/10; "Put small lettering over fills for sharper lettering"; block fonts work best; closest-point joins, avoid trims. [V] [M3]
- Underlay by letter height (retailer write-up of a Hatch lesson): < 6 mm centre run only; 6–10 mm centre or edge run; > 10 mm heavier; 50 mm jacket-back letters need a heavy foundation. [V·R] [HS25]
- Minimum satin stitch length (column width) 1.0 mm hard stop with 40-wt; 0.5 mm fails. [V·R] [HS26]
- Letter spacing: add space, watch condensed type. [V] [M4]
- Small-letter designs are digitized "so that all letters are connected"; a dot of an i still connected to its stem needs a trim. [V] [M8]
- Connections between small letters go inside the next letter's body, not along the baseline. [V·R] [HS3]
- Script on caps: "Keep script fonts properly sequenced". [V] [M7]
- Judge small-text gaps at 1:1: "If a gap is invisible at 1:1, do not waste time fixing it." [V·R] [HS15]
- Filled (non-satin) lettering "work[s] best for lettering with even width". [V] [HM11]
- Uniform patch fonts come in mini and 60-wt versions. [V] [E17]
- Do not rely on auto-digitizing for text under 10 mm. [V·R] [HS26]

### T12. Outlines and borders

- Border width: 3–4 mm is the usual satin border (safe 3–5 mm); appliqué cover 2.5–3.5 mm, under 2.0 mm may not cover the raw edge; Hatch appliqué dog uses 2.5 mm. [V·R] [HS6] [HS11] [HS12]; [V] [HM1]
- A cap border reduced to 1 mm to avoid bulk, inset 100 % (wholly inside the traced edge). [V·R] [HS3]
- Width offset 75 % / 25 % puts three quarters of the border on the patch and a quarter over the edge. [V·R] [HS6]
- Outline objects are made from the fills (outline/offset tools or a copy of the fill switched to outline), then joined (Redwork). [V] [H4]
- "Too many outlines" in a logo → one satin outline; extra care on hats. [V] [M4]
- Patch/emblem edge: full-density satin, sewn last; placement line "a little more than 1 mm inside the outer edge of your border"; zigzag tack narrower than the cover. [V] [H18] [M10]
- "Too many stitches" is named as one cause of lost outline registration; too many stitches, wrong underlay, wrong stabilizer and no pull compensation "result in puckering and shaky lines". [V] [M8]

### T13. Blending and shading

- Variables to play with: stitch direction, density, stitch length, layers, closest join, colour. [V] [M3]
- Classic fur shading: "narrow patches of satin-style stitches with feathered sides", many colour changes, all underlays off, start/end points placed so no line shows behind objects. [V] [H1]
- Fill shading: open tatami layers blended "up to a density". [V] [H1]
- Six shades of one hue, one overlapping object per shade, feather edge + gradient fill. [V] [H2]
- Shade order for fur: "starting with the darkest shade of the coat", progressively lighter layers on top. [V] [HM1]; mammoth: lighter colours blended in gradually working upward on the body. [V] [H1]
- Two-colour blend: two colours, a blend profile, minimum and maximum spacing; several test sew-outs. [V] [H11]; multi-colour profiles in one object. [V] [HM5]
- Portrait built from "single layers of underlay, shadowing, top layers and highlight layers without creating thick bulletproof designs"; carving lines separate same-colour neighbours (neck vs hands). [V] [E11]
- Matt thread is suggested for shading; "avoid blends" when simplifying a busy logo. [V] [M4]
- With conventional thread a gradient "needs many colours and still shows visible steps". [V] [Z16]
- Hatch Academy runs a three-part shading course (fundamentals; "Lighter fills, fabric or black backgrounds, soft transitions, watercolor look"; creative) — titles only. [V, title only] [HA]

### T14. Texture, pattern and curved fills

- Embossed (carved-pattern) fill: for wide areas; reads as a solid field; the pattern grid can turn with the stitch angles for a 3D turning effect; shows the underlying colour, so density may need tightening (0.3 mm) and underlay spacing halved (2 → 1 mm). [V] [H10] [H5]
- One embossed fill with a turning pattern replaces digitizing individual wing feathers. [V] [H1]
- Tatami pattern choice changes surface: Hatch patterns 38/43 look "fuzzier" for fur/fine feathers. [V] [H1] [H4]
- Contour fill follows the outline (movement, light/shade); Ripple spirals from a movable centre; Florentine follows a guide line; Radial turns to a centre. [V] [H12]
- Radial bunching fixes: enlarge the centre hole, move the centre into a hole, feather the inner edge, spacing +≈20 %, avoid patterns with penetrations near the centre, edge-run underlay only for small objects; ring hole ≈20 % of the outer diameter. [V] [H12]
- Motif fills give open texture (e.g. bubbles). [V] [E4] [HM13]
- Hand-stitch effect (roughness, mass, randomness) plus feather edge for fur and water. [V] [HM12]
- Raised look: two tatami layers at 90°, no underlay; thick and rigid, for thick fabric. [V] [HM11]

### T15. Subject-specific treatment

- **Animals, two routes:** (A) appliqué for "animals with large areas of solid colour" — fabric body, stitched details; (B) fur — full silhouette base fill → hand-stitch effect + feathered edges → shading dark to light following fur growth → face last. Choose by purpose (garments vs display), or combine. [V] [HM1]
- **Face features last:** "eyes, nose, and mouth should be digitized as the final objects so they sit cleanly above all fur layers." [V] [HM1]
- **Eye:** satin + radial for the eye, hole cut in the head beneath it, tatami + radial pupil, white satin highlight on top. [V] [H5]
- **Feathers/wings:** embossed fill with pattern turned to the wing angle; fins in ripple fill, each fin part separately, duplicated in alternating colours for a delicate look. [V] [H1] [H2]
- **Fur body:** long narrow layered objects with both sides feathered over a 0.8 mm global underlay. [V] [H1]
- **Dark detail lines** on a creature: one continuous triple run; chin line in stem stitch with 3 strokes; small circles digitized individually then branched; zigzags single run on small parts, triple run on the body. [V] [H5]
- **Round/egg-shaped object:** curved (Florentine) fills for a 3D look. [V] [H17]
- **Flag:** tatami blocks with edge-run underlay; neighbouring bars overlap past the true line. [V·R] [HS21]
- **Grass tufts:** separate satin blades with planned entry/exit, not one fill. [V·R] [HS28]
- **String of lights / pumpkin ribs / vines:** connectors follow a line that a later satin border will cover; ribs as tapered satin borders. [V] [E1] [E2]

### T16. Fabric, garment and size adaptation

- Auto Fabric presets set spacing, pull compensation and underlay for four object groups — tatami/embossed fill, wide satin, narrow satin, lettering — plus a stabilizer recommendation. [V] [H8]
- "The fabric needs to be strong enough to hold the design"; loose fabrics hold thread less well. [V, skim] [HM18]
- **Knits/piqué:** more underlay, edge runs; cut-away; more pull compensation (0.35–0.5 mm); poor ground for small text; add topping on piqué. [V] [H7] [Z1] [Z8]; [V·R] [HS4]
- **Performance wear:** simplify art; lightest density; fill stitch length < 4 mm; no curved fills; fill angle 105–120°; cross-hatch or 2 open underlay layers; bottom-up, inside-out, never trap fabric; small/medium designs only — large or dense designs become a separate badge (21,177 stitches in the badge, 2,893 on the garment). [V] [M3] [M6] [M9] [M11] [M12]
- **Fleece:** topping; pull compensation ≈0.40 mm. [V] [M8]; [V·R] [HS4]
- **Terry/towels:** laydown/knockdown grid first; choose solid designs "because delicate or thin stitches will get lost in the towel's texture". [V] [HM8] [E15]
- **Caps:** centre-out, bottom-up; left-chest file must be altered (smaller, fewer stitches) before going on a cap; cap field 360 × 90 mm on ZSK; looser density (0.42–0.45); anything under 1 mm at final size disappears. [V] [M7] [M8] [Z5]; [V·R] [HS9] [HS28]
- **Leather/vinyl/cork:** firm fabrics (drill, leather) need less underlay than knits; on vinyl/cork hide the border's start/stop because the start tends to nest. [V] [H7] [E4]
- **Dark or striped fabric showing through:** double layer at 90° or a tear-away sheet floated under the underlay. [V] [HM11]
- **Stuffed toys/velvet:** laydown mesh first can replace topping; basting box; redwork outlines with backstitch. [V, skim] [HM21] [HM22]
- **Size:** "Design size is the key to thread weight"; a smaller version needs fewer stitches, not a scaled file. [V] [Z1] [M8]
- Hoop no larger than needed (12 cm correct vs 15 cm too large for the same design). [V] [M6]

### T17. Stabilizer, needle and thread where they change digitizing

- "The more stitches a design has, the heavier the backing required." Tear-away for wovens, cut-away for knits. [V] [H8]
- Same 10,000 stitches: a light, large, open design and a heavy, small fill-plus-satin design need different backing. [V] [M12]
- "The most common mistake…: tear-away on knits"; "there is no reliable formula linking weight to stitch count". [V] [Z8]
- Badge effect = backing too heavy for the garment. [V] [M6] [M8]
- Needles: 75 for everyday work, 60–65 for small lettering, 75–90 for 3D puff; ball point for knits. [V] [Z9]
- Finer thread distorts less: 60 or 75 wt for delicate/stretchy fabric. [V] [C1]
- Tension reference: one third bobbin thread visible on the back (Madeira) vs "about 60 %" (ZSK) — see §4. [V] [M1] [Z10]
- Thread use ≈5 m top + 3 m bobbin per 1,000 stitches. [V] [M1]
- Heavier bobbin thread helps hold fine top thread on thick/piqué fabric. [V] [Z1]

### T18. Special techniques

**3D puff (foam)**

- Satin only; no stitches landing inside the column; spacing ≈0.16–0.25 mm; no normal underlay; foam colour = thread colour. [V] [H9] [Z4] [M5] [M7]
- Width window: about 3–10 mm (ZSK); not much wider than 7 mm with auto-split off (Hatch); 4–10 mm, > 12 mm would need a split that ruins the effect (retailer). Lines under 3 mm, small or script lettering and fills stay flat. [V] [Z4] [H9]; [V·R] [HS22]
- **Order:** flat parts first, then 3D, bottom to top, no overlaps; underlay/outline before placing foam; program a stop after the outline. [V] [Z4] [M3] [M7] [C2]
- **Tack-down:** single run down the middle with 4 mm stitches (Hatch); zigzag tack (Madeira); very open tack 2–3 mm spacing (retailer). [V] [H9] [C2]; [V·R] [HS22]
- **Ends:** cap every open end — a short satin bar on the edge at 0.16–0.25 mm; Hatch feathers the cap inward; round ends optional, square ends mandatory; alternatively taper to a point. [V] [H9] [M5]; [V·R] [HS22]
- Holes inside letters: an inner perimeter run gives a preliminary cut. [V·R] [HS22]
- Poke-through: "Add zig-zag runs perpendicular to topstitching." [V] [M5]
- If the software cannot go dense enough, sew the column twice. [V·R] [HS23]
- Rounded fonts work better than sharp serifs. [V·R] [HS23]
- Foam 2–6 mm, 3 mm standard on caps; ≈650–700 spm; needle with long groove 75/11. [V] [Z4] [M7]
- Placement stitch as first colour shows where the foam goes; flat lettering sewn last without foam. [V] [E9]

**Appliqué**

- Four layers: placement line, cutting line, tack-down, cover. [V] [HM10]
- Placement run = "lazy stitch": long stitch length (hidden). Cut/tack line = short stitch length, because long stitches snag and pull out while trimming. [V] [E7]
- Hot-air-cut appliqué: fixing run ≈2 mm stitches inside the cut line; cut line ≈0.5 mm stitches; satin border covers the cut edge. [V] [Z15]
- Overlapping appliqués: one stitch layer at the overlap; combine/re-sequence all placements, cuts, tacks, covers. [V] [HM10]

**Patches and emblems**

- Two kinds: appliqué-based on a stable fabric, or thread-only where the sequence "builds the base 'fabric' of the patch first". [V] [M10]
- Thread-only base: outline → three underlay layers (2nd cross-hatched) → fill → design → satin edge. [V] [M11]
- The full-density satin edge runs **last**, otherwise it perforates the backing and the patch tears out early. [V] [H18]
- Faux-merrow edge as a programmed stitch; free-standing base on wash-away or vinyl. [V] [E17]

**Chenille**

- Moss stitch (loops, pile) for surfaces; chain stitch (flat) for outlines and lettering. Stitch length sets loop height: too long → loops pulled out (shorten, make denser); too short → compressed. ≤ 750 spm. [V] [Z11]

**Metallic and specialty threads**

- Punch with reduced density; avoid sharp angles; 650–750 spm; mind the thread's minimum and maximum stitch length. FS 40: stitch length 3–8 mm, density 0.4 mm. [V] [C3] [C4]
- Density by specialty thread in T6. [V] [M1]

**Free-standing lace / in-the-hoop**

- FSL fill plus FSL underlay acts as the "fabric"; the final border secures the backing. [V] [E3]

### T19. Test sew-outs, troubleshooting, digitizing fixes

| Fault seen | Digitizing fix taught | Source |
|---|---|---|
| Gap between objects that should touch / outline off the fill | raise pull compensation; overlap; sew outline right after its fill | [V] [H6]; [V·R] [HS24] |
| Fabric shows through a textured/open fill | tighten spacing (→ 0.3 mm), halve underlay spacing, or add global underlay in fabric colour | [V] [H5] [H3] |
| Puckering on stretch fabric | less density, shorter fill stitches, re-order to avoid trapped fabric, different fill angle | [V] [M3] [M6] |
| Puckering (Madeira.com list) | lower density, fewer underlay stitches, inside-to-outside, finer thread, lower tension | [V] [C1] |
| Circle sews as an oval | compensation along the stitch direction; check backing | [V] [Z8]; [V·R] [HS4] |
| Corners hard/bunched | mitre or cap; reduce overlap at the pivot; fewer nodes | [V·R] [HS6] [HS9] |
| Blunt points | widen the angle ≈0.5 mm at the tip | [V·R] [HS11] |
| Underlay or travel poking out | shorten underlay stitch (≈2.8 mm), inset further, move start point 1–2 mm inward, centre the travel | [V·R] [HS13] [HS11] [HS18] |
| Radial centre bunching | see T14 | [V] [H12] |
| Small letters closing up / thread breaks | finer thread + matched density, centre-run only, ≥ 1 mm columns, manual tie-ins | [V] [Z1] |
| Start loops | proper fixing stitches (T10) | [V] [Z2] |
| Frequent thread breaks on one design | check density first | [V] [Z13] |
| Patch tears from the backing mid-run | sequence the satin edge last | [V] [H18] |
| Foam shows at ends or through the top | caps; higher density; perpendicular zigzag runs | [V] [M5] |
| Running-stitch border fuzzy/out of register | satin border | [V] [M8] |
| Registration lost | "too many stitches" is one cause | [V] [M8] |

- Always sample: "Check the preview and stitch a sample before a production run." [V] [Z6]; several test sew-outs for a blend. [V] [H11]
- A density test chart (blocks and numerals at stepped spacings) on the real fabric with cut-away is a quick calibration. [V·R] [HS29]
- Keep a recipe log per garment (stabilizer, compensation, result). [V·R] [HS4]

### T20. Production efficiency

- Fewer trims, grouped colours, buried travel (T10). A density/hidden-stitch clean-up commonly saves 15–30 % stitches. [V] [E16]
- Remove-overlaps "save a lot of thread and also stitching time". [V] [H19]
- Appliqué instead of fill for large solid areas saves thread and time. [V] [HM1]
- Speed guidance tied to content: ≈700 spm for small lettering and puff; 650–750 for metallic. [V] [Z1] [Z4] [C3]
- Stitch count and cost statistics are part of the pre-sew check. [V] [Z7]

### T21. Resizing

- Resize artwork, then digitize; shrinking a stitch file 20 % raises density 20 % — "it is a new digitizing job". [V·R] [HS3]
- "Reduce the density in designs that were shrunk to fit a hoop." [V] [E16]
- Fonts have min/max ranges; outside them they distort. [V] [HM7]
- ZSK's software advertises "smart scaling" and "special settings for small lettering". [V] [Z7]
- A left-chest design must be altered, not just placed, on a cap. [V] [M8]

### T22. Beginner and auto-digitizer mistakes named by the sources

- Raising density instead of adding underlay. [V] [H7]
- Drawing the frame before the lettering. [V] [E3]
- Too many nodes. [V] [E3]
- Butting shapes edge to edge. [V·R] [HS1]
- Colour-sorting a finished file. [V·R] [HS24]
- Shrinking a normal font to micro size. [V·R] [HS26]
- Using cutting-machine SVG shapes unchanged. [V] [E8]
- Tear-away on knits. [V] [Z8]
- Erich Campbell on his first cap: "The fill stitches were too short, the sequence was bad, and the outlines weren't quite hitting the mark." [V] [E12]
- Auto tools: "force trims where a human would simply sneak under a satin column"; stack stitches at corners; miss white areas (treated as background). [V·R] [HS18] [HS12]; [V] [HM14]

### T23. How each vendor describes its auto-digitizing

| Vendor | What the tool decides | Artwork it needs | Stated limits |
|---|---|---|---|
| **Hatch (Wilcom)** | Converts bitmap/vector into objects by colour area; separate tools for fill, fill ignoring holes, **turning fill** ("recommended… with lettering and turning column shapes"), outline, centre line; colour reduction dialog first | "simple, clear image, few colors, not shaded colors, and crisp outlines" | Blurred lines/blends give inferior results; set Auto Fabric afterwards and edit objects; white areas may be skipped; recommended to combine auto with manual for detail. [V] [HM2] [HM3] [H15] [H16] [HM14] |
| **ZSK (BasePac ACE / online)** | "detects colours and areas, chooses a stitch type for each area"; cleans colours, creates outlines, "chooses satin or fill"; parameters from a material library | Vector, or PNG with transparent background cropped to the design | User sets width, merges/switches off colours, picks material; "Photos, colour gradients and very fine details are not suitable or need rework"; sample before production; complex designs on demanding materials "still depend on experience". [V] [Z6] [Z14] |
| **Embrilliance** | None offered | — | "StitchArtist is not a photo-to-stitch tool, nor is it an autodigitizing program… When we find a process that meets our standards, we'll produce it." Automation is limited to object-level helpers (3D-foam underlay, branching, knockdown, density repair). [V] [E14] [E13] |
| **Melco DesignShop** (via retailer write-up) | Automatic stitch-type switching by stitch-line length (6 mm / 2 mm thresholds) | — | Can produce texture shifts on curves; adjustable or off. [V·R] [HS14] |

---

## 3. Worked projects as decision logs

**W1. King parrot / mammoth (Hatch).** [V] [H1]
Artwork: realistic animal. → Mammoth: global underlay tatami 0.80 mm under everything → long narrow satin-like objects layered, both sides feathered, underlays off → lighter colours added working upward. Parrot body: tatami pattern 38 + curved angles (fuzzy fine feathers). Wing: one embossed fill, pattern turned by stitch angle (instead of single feathers). Reason given: traditional fur = narrow feathered satin patches; pattern choice imitates texture.

**W2. Seahorse (Hatch).** [V] [H2]
Six shades of one hue. Fins: each fin part its own ripple-fill object; the set duplicated and recoloured. Body: six overlapping block-digitized objects (point pairs, easy angle control), feather edge + gradient. Outline: one continuous triple run retracing lines for weight. Last: resequence to minimise colour changes; simulate.

**W3. Kangaroo, zero jumps (Hatch).** [V] [H3]
Patchwork of embossed-fill regions. Global underlay: silhouette tatami at 3 mm, own underlay off, in the fabric colour; top objects edge-run only. Order: by colour group, back first. Joins: touching → end = next start; non-touching → run hidden under a later object. Reason: one shared angle across embossed fills is bad for push/pull; gaps would open between regions.

**W4. Squirrel (Hatch).** [V] [H4]
Global underlay tatami 1 mm → body in tatami patterns 38/43 → shading by layering darker/lighter objects with opened spacing → curved angles → outlines generated from the fills → Redwork joins them (lines must touch).

**W5. Chameleon (Hatch) — full order.** [V] [H5]
1 body layer (tatami + curved) → 2 global underlay under the pucker-prone tail (tatami 2 mm) → 3 branch (satin) → 4 tail segments → 5 second body layer (contour fill, spacing 4 mm, length 3 mm) → 6 tail spiral satin 0.3 mm (so underlay colour stays hidden) → 7 head and legs in embossed fill → *test sew-out: fabric showed* → density 0.3 mm, underlay spacing 2 → 1 mm → 8 fingers satin → 9 eye satin + radial, hole cut in the head beneath it → 10 pupil, white highlight on top → 11 dark details as one triple run → 12 chin stem stitch → 13 small circles, branched → 14 zigzags → 15 crest satin.

**W6. Pineapple sequencing (Hatch).** [V] [H13]
93 objects digitized freely → group by colour → order blocks → split a colour into two blocks where layering needs it → large body first.

**W7. Easter egg class (Hatch).** [V] [H17]
Basting rectangle first → furthest/background parts → decorative parts on top → colours grouped → curved fills for roundness → simulate.

**W8. Hatch Patch (Erich Campbell).** [V] [H18]
Border digitized first as the size reference, sequenced last. Placement line just over 1 mm inside the border's outer edge → cut line or narrow zigzag tack → central design → full-density, well-underlaid satin edge. Reason: an early dense edge perforates the soluble backing and the patch tears out.

**W9. Patriotic star (Hatch).** [V] [H19]
Standard shapes duplicated/rotated; stripes = one rectangle duplicated; top shape used as a cutter ("stamp") to remove what lies beneath; small stars as raised satin; each rotated duplicate gets its angle re-adjusted.

**W10. One dog, two ways (Hatch).** [V] [HM1]
Appliqué: outline as pre-cut appliqué with 2.5 mm satin cover; fills on the fabric without underlay; line details with underlay. Fur: silhouette base → hand-stitch effect + feathered edges → darkest shade first, lighter on top, angles along fur → eyes, nose, mouth last.

**W11. Knock-out monogram (Hatch).** [V] [HM4]
Large letter (80 mm) + rotated script name overlapping it → 5 mm offset of the name used as cutter → name replaced → letter converted to appliqué. Reason: room for lettering, less bulk.

**W12. Raised lettering on dark stripes (Hatch).** [V] [HM11]
Two tatami layers, top rotated 90°, no underlay, default density → thick result acceptable on thick fabric; on thin fabric use density/underlay changes or a floated tear-away.

**W13. 3D cap logo on hot-air-cut appliqué (ZSK magazine).** [V] [Z15]
Fixing run (≈2 mm stitches) inside the cut line → cut line (≈0.5 mm stitches) → foam → dense 3D satin → satin border over the appliqué edge.

**W14. Thread-only badge for performance wear (Madeira/MFS).** [V] [M11]
Outline → 3 underlay layers (2nd cross-hatch) → fill as "fabric" → design → satin edge; attach with the final outline only: 21,177 stitches in the badge, 2,893 through the garment.

**W15. String-of-lights (Embrilliance).** [V] [E1]
Bulb bases joined by runs laid along the cord's path → satin-border cord sewn later hides them.

**W16. Layered "Thankful Blessings" (Embrilliance).** [V] [E5]
Lower block letters re-digitized with break lines so space is left for the script; hidden-stitch removal alone judged insufficient.

**W17. In-the-hoop gift tags (Embrilliance).** [V] [E3]
Lettering first → shape fitted to it → FSL fill/underlay as base → placement, backing step, final border.

**W18. Manual appliqué pumpkin (Embrilliance).** [V] [E7]
Long-stitch placement run → short-stitch cut line → cover.

**W19. 3D "Grill Master" (Embrilliance).** [V] [E9] [E10]
Placement stitch for foam → 3D satin colour 1 → tear foam → foam 2 → 3D colour 2 → flat lettering last; caps at stroke ends, joins inside letters, branched underlay for connected letters.

**W20. Retailer write-ups (secondary).** [V·R]
- *Cap logo with small text (John Deer lesson)* [HS3]: scale art to 2.25 in → letters centre-out → connectors into the next letter's leg → border first as boundary → fill overlapping past the border centre line → 1 mm inset border.
- *Bitcoin logo (Hatch)* [HS8]: 3 × 3 in; fill 0.36 mm; white B in satin overlapping the fill ≈1.5 mm; travel under future satin; trim across open ground.
- *Knicks K (Wilcom)* [HS19]: measure (10.9 mm detail → fill); background at 15°; letter sewn on top, no hole; K from column pieces ordered so the bar covers the joins; short-stitch the points.
- *Teddy (three satin tools)* [HS5]: ears as 2.5 mm constant-width satin, auto-branched; satin objects overlapped 1–1.5 mm; splits over 7 mm.
- *Monkey fix (Forte PD)* [HS13]: underlay stitch 4 → 2.8 mm; ugly segment deleted and re-digitized with ≥ 1 mm overlap; head → ear travel buried.
- *3D letter P (Wilcom)* [HS22]: tack → inner perimeter run at the hole → caps at top and at the serif foot (0.20–0.25) → final satin 0.20.

---

## 4. Disagreements (who says what)

| Question | Position A | Position B |
|---|---|---|
| Does underlay cure or cause puckering? | Hatch: apply underlay rather than density; underlay "reduces puckering" [H7]. Madeira USA: "Use underlay to help stabilize and fill" [M6]. | Madeira.com: "Minimise underlay stitches" and reduce density [C1]. [?] Reconcilable: light structural underlay yes, heavy stitch load no. |
| Underlay under tiny letters | ZSK: even satin under 1 mm gets one centre run [Z1]; Madeira: centre run 1–2 passes [M3]. | Retailer write-up of a Hatch lesson: under 4 mm turn underlay off [HS25]. |
| Density for tiny letters | ZSK/Madeira: finer thread **and tighter** spacing (0.30–0.10 mm) [Z1] [M1]. | Retailer write-ups with 40-wt: **open** to 0.45–0.55 mm [HS9] [HS29]. [?] Not a real conflict: the variable is thread weight. |
| Minimum satin width | ≥ 1 mm with #60/#75 [Z1]; 1.0 mm hard stop [HS26]. | 1.5 mm with 40-wt [HS1] [HS5]. |
| 3D foam spacing | 0.16 mm [H9]; 0.16–0.20 [Z4]. | 0.17–0.25 [M5]; 0.20–0.25 [M7] [HS22]. |
| 3D foam column width | "not much wider than 7 mm" [H9]. | 3–10 mm [Z4]; 4–10 mm [HS22]. |
| 3D tack-down | single centre run, 4 mm stitches [H9]. | zigzag tack [C2]; "zig-zag runs perpendicular" [M5]. |
| Global underlay spacing | 3 mm under embossed fills [H3]. | 2 mm, 1 mm, 0.8 mm in other Hatch projects [H5] [H4] [H1] — chosen per case, no stated formula. |
| Letter on a background: hole or on top? | Sew on top, no hole (logo-size letter) [HS19]. | Cut a hole/knock-out with margin for big layered lettering or to avoid many layers [HM4] [H5] [E5]. [?] Size-dependent. |
| Bobbin thread visible on the back | one third [M1] [C1]. | "about 60 %" in satin [Z10]. |
| Travel run length | 2.5–3.0 mm [HS17]. | 2.0–2.5 mm [HS18]. |
| Trim cost | 6–10 s [HS5]; 5–7 s [HS21]. | "120 stitches" equivalent [HS16]. |

---

## 5. Gaps

- **Wilcom product blog** (incl. the wine-bottle planning project) — not reachable; every earlier rule sourced to it stays unverified.
- **Embroidery Legacy / Digitizing Made Easy** — site refused; John Deer's rules appear here only through retailer write-ups of his videos.
- **Hatch Academy** — lesson content is behind login; only the syllabus is known.
- **Hatch blogs** — the text is thin; the step numbers live in videos and login-only PDFs. Nothing on tie-in lengths, corner settings or satin splitting was found in Hatch's own text.
- **Madeira slide decks** — text only; the before/after pictures that carry much of the teaching were not seen. `How to Use 3D.pdf` is image-only (unread).
- **Retailer blogs** — 29 of 254 Hooping Station digitizing articles extracted before the site's bot check; queued but unread: feather-edge fur, gradient fill, shoe layer order, Joker face, three auto-digitizing posts, leather jacket, PE-Design 11 manual. embroideryhoopstore.com: nothing.
- Topics with **no usable vendor text found**: chenille digitizing parameters (only machine-side advice), sequins, faces/portraits beyond one Embrilliance note, jacket-back workflow, canvas-specific settings.

---

## 6. Source ledger

"Full" = whole article text read. "Text" = PDF text layer read in full (slide images not seen). "Skim" = rule/number paragraphs extracted by keyword. "Extract" = number/rule lines extracted from a retailer article (not the whole article).

### Hatch blog (blog.hatchembroidery.com)

| Key | Page | Read |
|---|---|---|
| [H1] | Digitizing animals — king parrot | Full |
| [H2] | See a horse? It's a seahorse | Full |
| [H3] | Avoid the jump — kangaroo | Full |
| [H4] | Cyril the squirrel | Full |
| [H5] | Digitizing Carlo the chameleon | Full |
| [H6] | What you need to know about pull compensation | Full |
| [H7] | How to choose the right underlay | Full |
| [H8] | How to use Auto Fabric | Full |
| [H9] | How to digitize for 3D puffy foam | Full |
| [H10] | Add texture with embossed fills | Full |
| [H11] | Color blending | Full (thin) |
| [H12] | How to use curved fills | Full |
| [H13] | How to sequence your designs | Full |
| [H14] | Manual digitizing with Hatch | Full (links to videos only) |
| [H15] | Learn about Hatch auto-digitizing | Full (thin) |
| [H16] | How to create your own embroidery designs | Full (thin) |
| [H17] | Embroidery digitizing class with Kim | Full |
| [H18] | Hatch Patch by Erich Campbell | Full (step PDF is login-only) |
| [H19] | Digitizing the patriotic star | Full |

### Hatch main site (hatchembroidery.com/resources/blog)

| Key | Page | Read |
|---|---|---|
| [HM1] | Digitizing animals with Hatch — creative ways | Full |
| [HM2] | Feature focus: auto-digitizing tools | Full |
| [HM3] | Update 4: new improved auto-digitizing | Full |
| [HM4] | Create knockout designs | Full |
| [HM5] | Multi Blend | Full (marketing) |
| [HM6] | Laydown stitch | Full |
| [HM7] | Choosing the right size lettering | Full |
| [HM8] | Top 10 tips for towels | Full |
| [HM10] | Appliqué tool | Full |
| [HM11] | Raised machine embroidery | Full |
| [HM12] | Hand stitch effect | Full |
| [HM13] | Decorative stitch types | Full |
| [HM14] | Patriotic owl (auto-digitizing videos) | Full |
| [HM15]–[HM22] | Thread tension; stabilizers; needles; fabric; threads; felt; stuffed animals; velvet cushions | Skim |
| [HM23] | Hatch lettering is the best… | Skim |
| [HM24] | Redwork | Skim |
| [HM25] | How to customize your lettering | Skim |
| [HA] | Hatch Academy course pages | **Titles/meta only (login wall)** |

### ZSK (www.zsk.de)

| Key | Page | Read |
|---|---|---|
| [Z1] | How-to: small embroideries (Bonnie Nielsen, 12 tips) | Full |
| [Z2] | How-to: fixing stitches | Full |
| [Z4] | 3D puff embroidery on caps | First 9k of 12k characters |
| [Z5] | Cap embroidery | Full |
| [Z6] | Auto-digitizing workflow + FAQ | Most (9k of 13.8k + tail) |
| [Z7] | Embroidery digitizing software guide | 9k of 13.6k |
| [Z8] | Backing guide | Skim |
| [Z9] | Needles guide | Skim |
| [Z10] | Thread tension | Skim |
| [Z11] | Chenille guide | Skim |
| [Z13] | Thread-break detection | Skim |
| [Z14] | CARL magazine: AI in embroidery | Skim |
| [Z15] | CARL magazine: Vitor Digitizing (3D cap on appliqué) | Skim |
| [Z16] | Colour-gradient embroidery | Skim (hardware page) |
| — | Puncher resources; patch production; cutwork/appliqué; design placement | Read; no digitizing rules |

### Madeira USA (www.madeirausa.com)

| Key | Document | Read |
|---|---|---|
| [M1] | Digitizing Density Guide (PDF) | Text |
| [M2] | Madeira USA Threads — Digitizing (stitch density sheet) | Text |
| [M3] | Digitizers Forum webinar (Caroselli-Barnes, Medcraft, Elliot) | Text |
| [M4] | Translating Logos to Embroidery (Elliott) | Text |
| [M5] | Conquering 3D Embroidery (Erich Campbell) | Text |
| [M6] | Super Stretchy Performance Wear — Think Light | Text |
| [M7] | Embroidering on Caps (Campbell, Mini) | Text |
| [M8] | Running Right (Joyce Jagger) | Text |
| [M9] | 4 Fabrics in 40 Minutes | Text |
| [M10] | Step-by-step Emblem | Text |
| [M11] | MFS: Keep Badge Business in Your Shop | Skim |
| [M12] | Backing Blunders | Skim |
| — | "Substitute Specialty Thread into Stock Designs" deck (special-effect thread densities; same values as [M1]) | Skim — exact PDF URL not recorded, so it is not cited above |
| — | Heavy-weight threads deck | Garbled extraction; keywords only |
| — | How to Use 3D.pdf | **Unreadable (image-only)** |
| — | /education/5-common-mistakes-new-embroiderers-make | Page returned no article text |

### Madeira (www.madeira.com)

| Key | Page | Read |
|---|---|---|
| [C1] | How to avoid puckering (page + PDF) | Full |
| [C2] | Dimensional embroidery with 3D foam (page + PDF) | Full |
| [C3] | How to stitch metallic threads (page + PDF) | Full |
| [C4] | FS 40 how-to (multi-language PDF) | German section |

### Embrilliance (embrilliance.com)

| Key | Page | Read |
|---|---|---|
| [E1] | Joy to the World — Travel, Don't Jump | Full |
| [E2] | Cozy Pumpkin — creative satin borders | Full |
| [E3] | In-the-hoop gift tags — digitizing lessons | Full |
| [E4] | Monogram luggage tag how-to | Full |
| [E5] | Thankful Blessings knock-out design | Full |
| [E6] | Beginning digitizing class | Full (thin; video) |
| [E7] | Vintage pumpkin appliqué lesson | Full |
| [E8] | Perfect tiny patches | Full |
| [E9] | Grill Master 3D foam | Full |
| [E10] | 3D USA design | Full |
| [E11] | Photo-realistic embroidery (user project) | Full |
| [E12] | In defence of "sloppy" embroidery (Campbell) | First 4.8k of 6.3k |
| [E13] | How AI will change the future of embroidery (April Fool post) | Full |
| [E14] | StitchArtist product page | Skim |
| [E15] | Knockdown product page | Full |
| [E16] | Density Repair Kit product page | Skim |
| [E17] | PatchArtist product page | Skim |

### Hooping Station (hoopingstation.com) — **retailer, secondary**

All "Extract". Each is the shop's commentary on a named third-party video lesson.

| Key | Article (shortened) | Lesson by / software |
|---|---|---|
| [HS1] | Digitizing cheat sheet: density, underlay, pull comp, objects | "Romero" / Wilcom |
| [HS2] | Wilcom underlay settings | Wilcom |
| [HS3] | Flat vs cap digitizing | John Deer / Embroidery Legacy |
| [HS4] | Why circles turn into ovals | Joyce Jagger |
| [HS5] | 3 satin stitch tools | Embroidery Legacy software |
| [HS6] | DesignShop v10 single-line input | Melco |
| [HS7] | DesignShop v10 column-2 input | Melco |
| [HS8] | Bitcoin logo in Hatch | Hatch |
| [HS9] | Wilcom E4 manual logo digitizing | Wilcom |
| [HS10] | Elegant swashes in Hatch | "Sue" / Hatch |
| [HS11] | Stop chopped satin tips | Embird |
| [HS12] | SewArt satin borders | SewArt |
| [HS13] | Forte PD satin poke-through fix | Forte PD |
| [HS14] | DesignShop v10 top-stitching thresholds | Melco |
| [HS15] | Embroidery medic for tiny satin text | — |
| [HS16] | From 38 trims to 3 | John Deer |
| [HS17] | Zero-jump digitizing in Wilcom E4 | Sue / OML Embroidery |
| [HS18] | Maze pathing method (elephant) | manual punch |
| [HS19] | Wilcom 2025 branching + sequencing (Knicks K) | Wilcom |
| [HS20] | Hatch: digitize holes, overlap settings | Sue / Hatch |
| [HS21] | Canadian flag in Wilcom | Wilcom |
| [HS22] | 3D puff letter P in Wilcom | Wilcom |
| [HS23] | 3D puffy foam letters in PE-Design | "Kathleen" / PE-Design |
| [HS24] | DesignShop v11: colour order, puff ends, script outlines | "Samantha" / Melco |
| [HS25] | Hatch lettering underlay | Sue / Hatch |
| [HS26] | Why shrinking regular fonts fails | Kathleen / PE-Design |
| [HS27] | Push/pull compensation in Design Shop Pro | Melco |
| [HS28] | Small cap logo that actually runs | John Deer |
| [HS29] | Density 1.0–5.0 test | "Tracy" / Ricoma Chroma |

### Not reached

productblog.wilcom.com (redirect to a blocked host / 404); embroiderylegacy.com and www.digitizingmadeeasy.com (403 bot challenge); embroideryhoopstore.com (403 bot check); hoopingstation.com after ≈30 requests (403 bot check).

---

## 7. Corrections to earlier notes

Earlier rule numbers refer to `worked_examples.md` (R1–R32) and `pro_craft_and_quality.md` (#1–#40), where they were tagged [S]/[S~].

| Earlier rule | Status after reading the pages | Evidence |
|---|---|---|
| R1 depth order: back/large first, details, outlines last | **Confirmed** | [V] [H3] [H17] [HM1] |
| R2 fill first, extend fill under the satin outline by 25–50 % of its width | **Partly confirmed** (≈50 %: fill "slightly past the centre line" of the border). Original Embroidery Legacy page unreachable. | [V·R] [HS3] |
| R3 global underlay, tatami 0.8–3 mm, fabric-blending colour | **Confirmed with exact cases**: 3 mm (embossed patchwork), 2 mm, 1 mm, 0.8 mm (fur). **Add:** its own underlay off; top objects edge-run only. | [V] [H3] [H5] [H4] [H1] |
| R4 hole smaller than top object by 0.5–1.0 mm | **Not verified at source** (host not on my list). Consistent neighbour: hole-fill overlap 0.4–0.8 mm for production. A *clear* knock-out for lettering uses a 5 mm margin — a different operation. | [V·R] [HS20]; [V] [HM4] |
| R5 thin/small top object → no hole | **Consistent**: logo-size letter sewn on top of the fill, no hole. **Qualify:** for layered large lettering Embrilliance re-digitizes the lower layer with space left. | [V·R] [HS19]; [V] [E5] |
| R6 adjacent fills overlap 1–2 mm (0.5 min) | **Consistent** (≈1 mm; "aggressive" on piqué) | [V·R] [HS21] [HS13] |
| R7 stacked fills differ 30–90° | **Partly confirmed**: 90° for a doubled layer; 45°/90° for adjacent satin columns | [V] [HM11]; [V·R] [HS1] |
| R8 / #22 width thresholds (run < 1.0–1.3; satin to 7; then fill) | **Refine**: satin minimum is thread-dependent — 1.0 mm with #60/#75, 1.5 mm with 40-wt; one table puts run below 2 mm; 7–9 mm = split satin; > 9 mm = fill; Melco auto-switches at 6 mm and 2 mm. | [V] [Z1]; [V·R] [HS1] [HS19] [HS14] |
| R9 widen narrow satin to ≥ 1.5 mm | **Consistent** for 40-wt; ZSK allows ≥ 1 mm with finer thread | [V·R] [HS1]; [V] [Z1] |
| R10 triple run ≈3.0 mm | **Not verified** (article queued, site then refused) | — |
| R11 delete objects < 1 mm | **Consistent** | [V·R] [HS28]; [V] [M4] |
| R12 border widths | **Border part confirmed**: 3–4 mm (safe 3–5), appliqué cover 2.5–3.5, Hatch example 2.5. Cartoon outline 1.5–1.7 mm not seen. | [V·R] [HS6] [HS11]; [V] [HM1] |
| R13 closed outline with start = end | **Confirmed**; add: or overlap 3–5 stitches; seam on a straight run | [V·R] [HS6] [HS9] [HS12] |
| R14 auto two-pass outline | **Confirmed** for Hatch Redwork (lines must touch/cross) | [V] [HM24] [H4] |
| R15 satin angle ⟂ path | **Confirmed**; add: ≤ 180° turn between point pairs | [V·R] [HS7]; [V] [M5] |
| R16 cap/mitre for turns sharper than ≈60° | **Principle confirmed, threshold differs**: mitre for angles sharper than 30°, cap or mitre for anything sharper than 90°. Original page unreachable. | [V·R] [HS6] |
| R17 split into single-angle strokes, overlap 0.3–1.0 mm, butt for tiny text | **Principle confirmed**; overlaps read: 0.2–0.4 mm (small letters), ≥ 1 mm, 1–1.5 mm (separate objects). **"Butt for tiny text" not confirmed** — the lesson still overlaps small caps slightly. | [V·R] [HS7] [HS13] [HS5] |
| R18 closest join | **Confirmed** | [V] [H3] [M3] |
| R19 / #1 / #2 hidden 2.5–3.0 mm travel under a later cover, else trim | **Confirmed** (2.5–3.0 verbatim; another lesson 2.0–2.5) | [V] [E1]; [V·R] [HS17] [HS18] [HS8] |
| R20 merge touching same-colour objects (branching) | **Confirmed** | [V] [H5]; [V·R] [HS5] |
| R21 / #3 trim threshold ≈2 mm (to 4 mm); trim over 5 mm | **Wilcom source unreachable.** Retailer numbers: no trim under 2 mm; connect objects 2–4 mm apart; force trim above 7 mm. | [V·R] [HS9] [HS16] [HS2] |
| R22 group by colour, allow repeats | **Confirmed** | [V] [H13] |
| R23 eye order | **Partly confirmed** (eye base → hole beneath → pupil → highlight last) | [V] [H5] |
| R24 face features after fur | **Confirmed verbatim** | [V] [HM1] |
| R25 fur angle follows growth | **Confirmed** | [V] [HM1] |
| R27 / #27 darkest fur first | **Confirmed** for fur (Hatch); the Wilcom page stays unverified | [V] [HM1] |
| R30 fill underlay ⟂ top, ≈3 mm | **Confirmed** (3–4 mm; never parallel) | [V·R] [HS2] |
| R31 / #7 caps bottom→top, centre→out; performance wear bottom-up, inside-out, no trapped fabric | **Confirmed verbatim** | [V] [M7] [M3] [M6] |
| R31 centre-out on flats | **Qualify**: "only necessary for larger fill areas of 3\" or more" | [V] [M12] |
| R32 stitch-count sanity check | **Not verified** | — |
| #6 outline right after its fill on caps/unstable goods | **Confirmed** | [V·R] [HS24]; [V] [M7] |
| #9 script joined at closest points | **Confirmed** | [V] [M3] [M7] |
| #10 tie-off total ≈1–1.5 mm | **Different construction at ZSK**: ≈6 stitches of ≈0.7 mm in a line plus back stitches; small objects 0.4–0.5 mm stitches in a triangle. Not directly comparable; do not hard-code 1–1.5 mm. | [V] [Z2] |
| #11 tiny letters: manual small stitches, no lockstitch, tie/trim a few stitches up the bar | **Confirmed verbatim** | [V] [Z1] |
| #13 knock-out margin 0.5–1.0 mm | **Consistent** (0.4–0.8 mm) | [V·R] [HS20] |
| #15 no more than two full layers | **Supported in spirit**: "avoid too many layers"; six layers flagged as failure | [V] [H5] [E16] |
| #16 reduce/omit underlay on already-stitched ground | **Confirmed with a nuance**: fills on appliqué fabric — none; satin/backstitch details keep underlay | [V] [HM1]; [V·R] [HS2] |
| #17 underlay before density | **Confirmed verbatim** | [V] [H7] |
| #18 tatami ≤ 0.30 mm = over-dense | **Qualify**: true for 40-wt on plain ground (< 0.35 "danger zone"); legitimate exceptions are 0.3 mm over a coloured underlay/embossed fill and fine threads (#60–#100 at 0.30–0.10) | [V·R] [HS9]; [V] [H5] [Z1] |
| #19 abutting objects overlap ≥ 1 mm | **Confirmed** | [V·R] [HS5] [HS21] |
| #21 underlay grows with satin width | **Confirmed** with thresholds ≈2.5 / 4 / 6 mm | [V·R] [HS2] |
| #24 blend = 3 layers at ⅓ density | **Not found** in any vendor text read; Madeira lists the variables only | [V] [M3] |
| #33 performance wear fill 105–120°, avoid 45/90/0/180 | **Confirmed verbatim** — in Madeira's "Backing Blunders" deck | [V] [M12] |
| #34 never scale the stitch file | **Confirmed** | [V·R] [HS3]; [V] [M8] |
| #35 convert satin↔fill when scaling crosses limits | **Supported**: automatic thresholds at 6 mm and 2 mm | [V·R] [HS14] |
| #36 thin knit: light density, fill stitch < 4 mm, cross-hatch underlay | **Confirmed verbatim** | [V] [M3] |
| #37 small text → 60-wt (Madeira UK PDF) | **Source not on my host list; unread.** Related verified: #60 default, #75 next, #100 below 1 mm; lettering to 1.5 mm | [V] [Z1] [M3] |
| #39 filter stitches shorter than 0.4–0.5 mm | **Correct with an exemption**: fixing stitches and micro-lettering legitimately use 0.4–0.5 mm; ZSK says the machine's 0.5 mm clean-up must be relaxed for small work | [V] [Z1] [Z2] |
| #40 reduce density 10 % first when distorted | **Not found**; Madeira.com lists "reduce the stitch density" among puckering measures without a figure | [V] [C1] |
| Wilcom wine-bottle project rules (#21 source, R21, R27) | **Still unverified** — site unreachable | — |
| All rules sourced to embroiderylegacy.com | **Still unverified at source** — site refused | — |

---

## 8. Rules that could be automated directly

Thresholds are the values printed in the sources; where sources differ the stricter/safer one is given first. [V·R] rules rest on retailer write-ups and deserve a lower prior.

**Planning and object typing**

1. IF artwork size ≠ requested sewn size THEN scale the artwork first and derive all objects at final size; never scale stitches. [V·R] [HS3]
2. IF target = cap THEN apply cap profile (order centre→out, bottom→top; spacing 0.42–0.45 mm; reject details < 1 mm). [V] [M7]; [V·R] [HS9] [HS28]
3. IF target = performance knit THEN apply light profile: lowest density, fill stitch length < 4 mm, no curved fills, fill angle in 105–120°, cross-hatch underlay. [V] [M3] [M12]
4. IF design stitch count is high for a performance garment THEN propose a separate badge attached by its outline. [V] [M9] [M11]
5. IF lettering sits inside a frame THEN size the lettering first and fit the frame to it. [V] [E3]
6. IF an imported vector shape came from a cutting file THEN re-evaluate it as an embroidery object (keep / adjust / redraw). [V] [E8]

**Stitch type by width**

7. IF local width < 1.0 mm THEN run or bean stitch (or require #100 thread for satin). [V] [Z1]; [V·R] [HS26]
8. IF 1.0 ≤ width < 1.5 mm THEN satin only with #60/#75 thread; with 40-wt widen to 1.5 mm or use run. [V] [Z1]; [V·R] [HS1]
9. IF 2 ≤ width ≤ 7 mm THEN satin. [V·R] [HS19]
10. IF 7 < width ≤ 9 mm THEN split satin (auto-split) or heavy underlay. [V·R] [HS19]; auto-split point ≈7 mm [V] [H9]
11. IF width > 9 mm THEN tatami fill. [V·R] [HS19]
12. IF a fill region narrows below 2 mm THEN switch that part to satin. [V·R] [HS14]
13. IF any single stitch would exceed 12 mm THEN split it. [V·R] [HS12] [HS1]

**Angles**

14. IF object = satin column THEN set angle lines perpendicular to the rails; IF two consecutive angle lines differ by more than 180° THEN insert a split. [V·R] [HS7]
15. IF two adjacent satin columns share an angle THEN rotate one by 45°–90°. [V·R] [HS1]
16. IF the same object is sewn twice for coverage THEN rotate the upper layer 90° and remove underlay from both. [V] [HM11]
17. IF fill underlay is tatami THEN set it perpendicular to the top fill. [V·R] [HS2]

**Underlay**

18. IF coverage is poor THEN add underlay before tightening density. [V] [H7]
19. IF satin width ≈ ≤ 2.5–3 mm THEN centre run only; ≈4 mm THEN add edge run; ≥ 6 mm THEN zigzag/double zigzag. [V·R] [HS2] [HS1]
20. IF lettering height < 6 mm THEN centre-run underlay only (1–2 passes), run length ≈1.8 mm. [V] [M3]; [V·R] [HS25] [HS2]
21. IF satin < 1 mm wide THEN still add one centre run. [V] [Z1]
22. IF fabric = knit/piqué THEN prefer edge-run underlay and more of it. [V] [H7]
23. IF a figure is a patchwork of abutting objects with textured/open fills sharing one angle THEN add a silhouette tatami global underlay (spacing 3 mm; 1–2 mm for looser grounds; 0.8 mm under feathered fur), turn its own underlay off, set top objects to edge run only, colour = fabric colour. [V] [H3] [H4] [H5] [H1]
24. IF an object is a fill sewn on appliqué fabric THEN no underlay; IF it is a satin/backstitch detail there THEN keep underlay. [V] [HM1]
25. IF a satin border lies on a tatami fill THEN lighten the border's underlay. [V·R] [HS2]
26. IF underlay shows at corners or tight curves THEN increase edge inset from 0.35 to 0.6–0.7 mm and shorten underlay stitch length to ≈2.8 mm. [V·R] [HS2] [HS13]
27. IF ground = terry/high pile THEN add a laydown (knockdown) layer first, extending a few millimetres beyond the design; mesh (two directions) for the hardest pile. [V] [E15] [HM8]

**Density**

28. IF thread = 40-wt THEN spacing 0.40 mm; 60-wt 0.35; 75 0.20; 30-wt 0.50; 12-wt 0.80; metallic FS 40 0.40, FS 30 0.50, FS 20 0.80. [V] [M1]
29. IF small work with #60 THEN spacing 0.30–0.25; #75 THEN 0.25–0.20; #100 THEN 0.20–0.10 (never below 0.10). [V] [Z1]
30. IF an open/embossed fill or satin lies over a contrasting underlay colour THEN tighten to 0.30 mm. [V] [H5]
31. IF tatami spacing < 0.35 mm with 40-wt on plain ground THEN flag as over-dense. [V·R] [HS9]
32. IF more than ≈5 stitch layers coincide anywhere THEN flag and remove hidden stitches. [V] [E16] ("six layers or more")

**Compensation and overlap**

33. IF two objects are meant to touch THEN overlap them: ≥ 1 mm for fills and separate satin objects; 0.2–0.4 mm between strokes of a small letter. [V·R] [HS5] [HS13] [HS7]
34. IF fabric is woven THEN pull compensation 0.2–0.3 mm; knit 0.35–0.5 mm; fleece 0.40 mm; firmer fabric → less. [V·R] [HS4]; [V] [HM25]
35. IF a fill meets a satin border THEN extend the fill to just past the border's centre line. [V·R] [HS3]
36. IF a hole is refilled by another object THEN grow the infill by 0.4–0.8 mm. [V·R] [HS20]
37. IF top lettering must sit in a clear window in a lower object THEN cut the lower object with a 5 mm offset of the lettering. [V] [HM4]
38. IF a small or medium letter sits on a background fill THEN sew it on top without a hole. [V·R] [HS19]
39. IF two appliqué objects overlap THEN keep only one layer of stitching at the overlap. [V] [HM10]

**Complex satin**

40. IF a satin corner is sharper than 90° THEN apply cap or mitre; IF sharper than 30° THEN mitre. [V·R] [HS6]
41. IF a satin shape branches or reverses (A, K, M, E) THEN split it into single-direction strokes and order them so the last stroke covers the joins and the connectors. [V·R] [HS7] [HS19]
42. IF a satin outline is a closed loop THEN make start = end (or overlap 3–5 stitches) and place the seam on a straight section. [V·R] [HS6] [HS9] [HS12]
43. IF a satin point sews blunt THEN move one edge node outward ≈0.5 mm; IF a point is needle-thin THEN shorten stitches or blunt it. [V·R] [HS11] [HS19]
44. IF a swash/taper varies in width THEN clamp to 1.5–7 mm. [V·R] [HS10]

**Pathing, trims, ties**

45. IF consecutive same-colour objects touch THEN set exit of the first = entry of the next. [V] [H3]
46. IF they do not touch and a later object will cover the path THEN connect with a run (stitch 2.0–3.0 mm) centred under the cover; check the run colour will not show through. [V] [H3] [E1]; [V·R] [HS17] [HS18]
47. IF the path would cross open fabric THEN trim. [V·R] [HS8]
48. IF a satin border will be sewn later THEN route travels along its centre line. [V·R] [HS17]
49. IF a jump between small letters is < 2 mm THEN no trim; IF a jump is > 7 mm THEN trim. [V·R] [HS9] [HS2]
50. IF outline objects all touch or cross THEN merge them into one double-pass object; ELSE split into touching groups and join groups by a travel run. [V] [HM24]
51. IF an object needs a tie-in THEN ≈6 stitches of ≈0.7 mm in a line plus a back stitch; IF the object is small (≈2 mm wide) THEN 0.4–0.5 mm stitches in a triangle at its centre. [V] [Z2]
52. IF a segment belongs to a tiny letter THEN no lockstitch (max 1–2 tie stitches), tie/trim a few stitches up the bar, and no trims between letters. [V] [Z1]
53. IF grouping by colour would move an object that covers another object's travel or underlay THEN keep the order and accept the extra colour change. [V·R] [HS24]; [V] [H13]
54. IF an object has an outline and the target is a cap (or registration is at risk) THEN sew the outline immediately after its fill. [V·R] [HS24]; [V] [M7]

**Lettering**

55. IF requested font height is outside the font's min/max THEN choose another font (e.g. run-stitch block for 4–6 mm). [V] [HM7]
56. IF a standard font would be scaled down more than 10–15 % THEN switch to a small font. [V·R] [HS26]
57. IF small lettering lies on textured ground THEN place it over a fill. [V] [M3]

**3D foam**

58. IF an object is marked 3D THEN satin only, spacing 0.16–0.25 mm, no standard underlay, auto-split off. [V] [H9] [Z4] [M5]
59. IF a 3D column is < 3 mm or much > 10 mm wide THEN make it flat. [V] [Z4]
60. IF a 3D column has an open end THEN add a cap bar (0.16–0.25 mm) or taper it to a point; square ends always. [V] [H9] [M5]; [V·R] [HS22]
61. IF a design mixes flat and 3D parts THEN sew flat parts first, insert a stop, then 3D bottom-to-top. [V] [Z4] [C2]
62. IF 3D THEN add a foam tack (centre run with 4 mm stitches, or zigzag). [V] [H9] [C2]

**Appliqué and patches**

63. IF object = appliqué THEN emit placement run (long stitches) → cut/tack run (short stitches) → cover satin 2.5–3.5 mm. [V] [E7] [HM10]; [V·R] [HS11]
64. IF design = patch on soluble/film backing THEN sequence the full-density edge last; placement line just over 1 mm inside the border's outer edge. [V] [H18]
65. IF patch = thread-only THEN build base first: outline → 3 underlay layers (2nd cross-hatched) → fill → design → satin edge. [V] [M11] [M10]

**Specialty and checks**

66. IF thread = metallic THEN reduce density, avoid sharp angles, keep stitch length 3–8 mm. [V] [C3] [C4]
67. IF a radial fill bunches at the centre THEN enlarge the centre hole (≈20 % of outer diameter for rings) or widen spacing ≈20 %. [V] [H12]
68. IF curved (guide-line) fill THEN stitch length ≤ 4.0 mm. [V] [H12]
69. IF short-stitch filtering is applied THEN exempt tie-ins and micro-lettering stitches (0.4–0.5 mm). [V] [Z1] [Z2]
70. IF input to an auto-digitizer has gradients, photos, blurred edges or very fine detail THEN warn that rework is needed; prefer vector or cropped transparent PNG with few flat colours. [V] [Z6] [HM2]

---

## 9. Link definitions

[H1]: https://blog.hatchembroidery.com/digitizing-animals-with-hatch-embroidery-free-king-parrot-design/
[H2]: https://blog.hatchembroidery.com/see-a-horse-its-a-seahorse/
[H3]: https://blog.hatchembroidery.com/avoid-the-jump-kangaroo-free-design/
[H4]: https://blog.hatchembroidery.com/cyril-the-squirrel/
[H5]: https://blog.hatchembroidery.com/digitizing-carlo-the-chameleon-downloadable-free-design/
[H6]: https://blog.hatchembroidery.com/what-you-need-to-know-about-pull-compensation/
[H7]: https://blog.hatchembroidery.com/how-to-choose-the-right-underlay-for-your-machine-embroidery-designs/
[H8]: https://blog.hatchembroidery.com/how-to-use-auto-fabric-or-create-your-own-custom-fabric-settings/
[H9]: https://blog.hatchembroidery.com/how-to-digitize-for-3d-puffy-foam-machine-embroidery/
[H10]: https://blog.hatchembroidery.com/add-texture-to-your-embroidery-with-embossed-fills/
[H11]: https://blog.hatchembroidery.com/color-blending-is-really-easy-with-hatch-embroidery/
[H12]: https://blog.hatchembroidery.com/how-to-use-curved-fills-to-create-amazing-effects/
[H13]: https://blog.hatchembroidery.com/how-to-sequence-your-designs-with-hatch-embroidery/
[H14]: https://blog.hatchembroidery.com/manual-digitizing-with-hatch-embroidery/
[H15]: https://blog.hatchembroidery.com/learn-about-hatch-embroidery-auto-digitizing/
[H16]: https://blog.hatchembroidery.com/how-to-create-your-own-embroidery-designs/
[H17]: https://blog.hatchembroidery.com/embroidery-digitizing-class-with-kim/
[H18]: https://blog.hatchembroidery.com/hatch-patch-by-erich-campbell/
[H19]: https://blog.hatchembroidery.com/digitizing-the-patriotic-star-embroidery-design/
[HM1]: https://hatchembroidery.com/resources/blog/digitizing-animals-with-hatch-creative-ways
[HM2]: https://hatchembroidery.com/resources/blog/feature-focus-hatch-auto-digitizing-tools
[HM3]: https://hatchembroidery.com/resources/blog/update-4-new-improved-auto-digitizing-is-here
[HM4]: https://hatchembroidery.com/resources/blog/create-knockout-designs-with-hatch-embroidery
[HM5]: https://hatchembroidery.com/resources/blog/multi-blend-in-hatch-embroidery-create-color-depth-and-dimension
[HM6]: https://hatchembroidery.com/resources/blog/unlocking-the-power-of-laydown-stitch-for-perfect-embroidery
[HM7]: https://hatchembroidery.com/resources/blog/choosing-the-right-size-embroidery-lettering-for-your-project
[HM8]: https://hatchembroidery.com/resources/blog/top-10-tips-for-embroidering-on-towels
[HM10]: https://hatchembroidery.com/resources/blog/introducing-the-applique-tool-in-hatch-embroidery-digitizer
[HM11]: https://hatchembroidery.com/resources/blog/raised-machine-embroidery
[HM12]: https://hatchembroidery.com/resources/blog/crafting-artisanal-charm-with-the-hand-stitch-effect
[HM13]: https://hatchembroidery.com/resources/blog/feature-focus-decorative-stitch-types-in-hatch-embroidery
[HM14]: https://hatchembroidery.com/resources/blog/4th-of-july-patriotic-owl-with-tutorial-videos-free-designs
[HM15]: https://hatchembroidery.com/resources/blog/understanding-thread-tension
[HM16]: https://hatchembroidery.com/resources/blog/taking-the-headache-out-of-embroidery-stabilizers
[HM17]: https://hatchembroidery.com/resources/blog/choosing-the-right-needles-for-your-machine-embroidery-projects
[HM18]: https://hatchembroidery.com/resources/blog/choosing-the-right-fabric-for-your-embroidery
[HM19]: https://hatchembroidery.com/resources/blog/choosing-the-right-threads-for-your-machine-embroidery-projects
[HM20]: https://hatchembroidery.com/resources/blog/using-felt-for-machine-embroidery
[HM21]: https://hatchembroidery.com/resources/blog/machine-embroidery-on-stuffed-animals
[HM22]: https://hatchembroidery.com/resources/blog/embroidered-velvet-cushions
[HM23]: https://hatchembroidery.com/resources/blog/hatch-embroidery-lettering-is-the-best-and-we-can-prove-it
[HM24]: https://hatchembroidery.com/resources/blog/unleash-your-inner-embroidery-artist-with-redwork
[HM25]: https://hatchembroidery.com/resources/blog/how-to-customize-your-lettering-in-hatch-embroidery
[HA]: https://academy.hatchembroidery.com/courses/mastering-connectors-tie-in-tie-off-trims-auto-jumps
[Z1]: https://www.zsk.de/en/service/how-to-overview/small-embroideries/
[Z2]: https://www.zsk.de/en/service/how-to-overview/fixing-stitches/
[Z4]: https://www.zsk.de/en/service/embroidery-knowledge/3d-puff-embroidery-caps/
[Z5]: https://www.zsk.de/en/service/embroidery-knowledge/cap-embroidery/
[Z6]: https://www.zsk.de/en/applications/workflow/auto-digitizing/
[Z7]: https://www.zsk.de/en/service/embroidery-knowledge/embroidery-digitizing-software/
[Z8]: https://www.zsk.de/en/service/embroidery-knowledge/embroidery-backing-guide/
[Z9]: https://www.zsk.de/en/service/embroidery-knowledge/embroidery-needles-guide/
[Z10]: https://www.zsk.de/en/service/embroidery-knowledge/thread-tension/
[Z11]: https://www.zsk.de/en/service/embroidery-knowledge/chenille-embroidery-guide/
[Z13]: https://www.zsk.de/en/service/embroidery-knowledge/thread-break-detection/
[Z14]: https://www.zsk.de/en/service/carl-magazine/carl04-ai-embroidery/
[Z15]: https://www.zsk.de/en/service/carl-magazine/carl03-vitordigitizing/
[Z16]: https://www.zsk.de/en/applications/classic-embroidery/colour-gradient-embroidery/
[M1]: https://www.madeirausa.com/_resources/common/userfiles/file/Digitizing%20Density%20Guide.pdf
[M2]: https://www.madeirausa.com/_resources/common/userfiles/file/Thread/Misc%20thread/Madeira%20USA%20Threads_Digitizing.pdf
[M3]: https://www.madeirausa.com/_resources/common/userfiles/file/Digitizers%20Forum%20Webinar.pdf
[M4]: https://www.madeirausa.com/_resources/common/userfiles/file/Translating%20Logos%20to%20Embroidery%20Webinar.pdf
[M5]: https://www.madeirausa.com/_resources/common/userfiles/file/Conquering%203D%20Embroidery%20with%20Erich%20Campbell%20Webinar.pdf
[M6]: https://www.madeirausa.com/_resources/common/userfiles/file/Embroidering%20on%20Super%20Stretchy%20Performance%20Wear,%20Think%20Light.pdf
[M7]: https://www.madeirausa.com/_resources/common/userfiles/file/Meeting%20the%20Challenge%20Head%20On,%20Embroidering%20on%20Caps.pdf
[M8]: https://www.madeirausa.com/_resources/common/userfiles/file/Running%20Right%20Webinar.pdf
[M9]: https://www.madeirausa.com/_resources/common/userfiles/file/4%20Fabrics%20in%2040%20mins.pdf
[M10]: https://www.madeirausa.com/_resources/common/userfiles/file/Madeira_StepbyStep%20Emblem_WEB.pdf
[M11]: https://www.madeirausa.com/_resources/common/userfiles/file/MFS%20Keep%20Badge%20Business%20in%20Your%20Shop%20Slides.pdf
[M12]: https://www.madeirausa.com/_resources/common/userfiles/file/2019%20Q2%20Webinar_Backing%20Blunders.pdf
[C1]: https://www.madeira.com/embroidery-solutions/service/support/embroidery-best-practice/how-to-avoid-puckering-during-embroidery
[C2]: https://www.madeira.com/embroidery-solutions/service/support/embroidery-best-practice/dimensional-embroidery-with-3d-foam
[C3]: https://www.madeira.com/embroidery-solutions/service/support/embroidery-best-practice/how-to-stitch-metallic-threads
[C4]: https://www.madeira.com/fileadmin/user_upload/Downloads/HowTo/HowTo_FS40_MULTI_LANGUAGE.pdf
[E1]: https://embrilliance.com/archives/290653
[E2]: https://embrilliance.com/archives/285594
[E3]: https://embrilliance.com/archives/274210
[E4]: https://embrilliance.com/archives/165465
[E5]: https://embrilliance.com/archives/168516
[E6]: https://embrilliance.com/archives/96947
[E7]: https://embrilliance.com/archives/140066
[E8]: https://embrilliance.com/archives/131879
[E9]: https://embrilliance.com/archives/135727
[E10]: https://embrilliance.com/archives/109599
[E11]: https://embrilliance.com/archives/2633
[E12]: https://embrilliance.com/archives/3755
[E13]: https://embrilliance.com/archives/157005
[E14]: https://embrilliance.com/stitchartist
[E15]: https://embrilliance.com/knockdown
[E16]: https://embrilliance.com/density-repair-kit
[E17]: https://embrilliance.com/patchartist
[HS1]: https://hoopingstation.com/blogs/articles/the-ultimate-embroidery-digitizing-cheat-sheet-density-underlay-pull-comp-and-objects-explained-for-real-stitch-out-results
[HS2]: https://hoopingstation.com/blogs/articles/wilcom-underlay-settings-that-actually-stitch-clean-stop-egg-circles-wavy-satins-and-bulletproof-fills
[HS3]: https://hoopingstation.com/blogs/articles/flat-vs-cap-digitizing-a-practical-workflow-to-prevent-distortion-gaps-and-messy-small-text
[HS4]: https://hoopingstation.com/blogs/articles/why-your-embroidery-circles-turn-into-ovals-push-pull-compensation-explained-without-the-confusion
[HS5]: https://hoopingstation.com/blogs/articles/3-satin-stitch-tools-every-digitizer-should-know-and-how-to-stitch-them-out-cleanly
[HS6]: https://hoopingstation.com/blogs/articles/designshop-v10-single-line-input-clean-satin-borders-perfect-auto-closed-squares-and-corners-that-don-t-bunch
[HS7]: https://hoopingstation.com/blogs/articles/designshop-v10-column-2-input-method-clean-satin-columns-smarter-stitch-angles-and-fewer-why-did-it-sew-like-that-moments
[HS8]: https://hoopingstation.com/blogs/articles/digitizing-the-bitcoin-logo-in-wilcom-hatch-clean-satin-columns-smart-travel-stitches-and-gap-free-overlaps
[HS9]: https://hoopingstation.com/blogs/articles/wilcom-e4-manual-logo-digitizing-measure-first-build-clean-satin-geometry-and-hand-draw-text-that-stitches-sharp
[HS10]: https://hoopingstation.com/blogs/articles/digitize-elegant-swashes-in-hatch-the-thick-thin-satin-trick-that-stops-funny-looking-lettering
[HS11]: https://hoopingstation.com/blogs/articles/stop-chopped-satin-tips-in-embird-node-edits-that-make-applique-points-stitch-clean
[HS12]: https://hoopingstation.com/blogs/articles/sewart-satin-stitch-borders-that-actually-stitch-out-the-outline-center-line-method-plus-how-to-fix-those-corner-gaps
[HS13]: https://hoopingstation.com/blogs/articles/forte-pd-satin-poke-through-fix-clean-underlay-pathing-smarter-stitch-length-and-a-file-that-actually-runs
[HS14]: https://hoopingstation.com/blogs/articles/designshop-v10-top-stitching-thresholds-stop-satin-snags-prevent-fill-breaks-and-keep-your-logos-production-ready
[HS15]: https://hoopingstation.com/blogs/articles/embroidery-medic-for-tiny-satin-text-clean-up-connecting-stitches-fix-caps-and-stop-scissor-cleanup-for-good
[HS16]: https://hoopingstation.com/blogs/articles/from-38-trims-to-3-a-practical-digitizing-workflow-to-cut-embroidery-run-time-without-sacrificing-quality
[HS17]: https://hoopingstation.com/blogs/articles/zero-jump-stitch-digitizing-in-wilcom-e4-hidden-connections-that-sew-clean-even-on-applique
[HS18]: https://hoopingstation.com/blogs/articles/the-maze-pathing-method-in-manual-punch-clean-outlines-fewer-trims-and-faster-sew-outs-elephant-example
[HS19]: https://hoopingstation.com/blogs/articles/wilcom-2025-branching-sequencing-digitize-the-ny-knicks-k-so-it-stitches-clean-and-fast-on-a-multi-needle
[HS20]: https://hoopingstation.com/blogs/articles/hatch-tutorial-digitize-holes-fill-them-cleanly-and-control-gaps-with-overlap-settings
[HS21]: https://hoopingstation.com/blogs/articles/digitize-a-clean-canadian-flag-in-wilcom-embroiderystudio-tatami-underlay-and-the-no-gap-overlap-trick-that-actually-stitches-well
[HS22]: https://hoopingstation.com/blogs/articles/digitizing-a-clean-3d-puff-letter-p-in-wilcom-the-cut-line-capping-block-and-random-edge-moves-that-stop-foam-failures
[HS23]: https://hoopingstation.com/blogs/articles/digitizing-3d-puffy-foam-letters-in-pe-design-density-capping-sequencing-and-clean-cut-edges
[HS24]: https://hoopingstation.com/blogs/articles/designshop-v11-digitizing-that-actually-sews-clean-smarter-color-order-better-3d-puff-ends-and-script-outlines-without-holes
[HS25]: https://hoopingstation.com/blogs/articles/wilcom-hatch-lettering-underlay-when-to-trust-auto-underlay-and-when-to-override-it
[HS26]: https://hoopingstation.com/blogs/articles/why-shrinking-regular-fonts-fails-in-pe-design-next-small-text-density-and-the-1mm-stitch-length-reality-check
[HS27]: https://hoopingstation.com/blogs/articles/stop-egg-shaped-circles-and-mushy-micro-text-push-pull-compensation-that-actually-sews-clean-in-design-shop-pro
[HS28]: https://hoopingstation.com/blogs/articles/digitizing-a-small-cap-logo-that-actually-runs-manual-satin-pathing-smart-travel-and-cap-specific-underlay
[HS29]: https://hoopingstation.com/blogs/articles/embroidery-density-that-won-t-wreck-your-garments-the-1-0-5-0-test-on-a-ricoma-mt-1501
