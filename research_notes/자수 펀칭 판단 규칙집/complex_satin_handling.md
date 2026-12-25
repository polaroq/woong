# Complex satin shapes: when to keep one column, split, overlap, layer or convert

Scope: how professional digitizers and their software handle a satin area that is not a simple column — junctions, corners, width changes, tight curves, branching shapes, crossings, satin against fill, underlay and travel — written as rules that a generator of Ink/Stitch satin columns (two rails + rungs) can apply.

**Evidence tags.** **[V]** = read by me on a fetched page, in source code, or in a file (URL or path given). **[S]** = seen only as a search-result excerpt; the page itself was not read. **[?]** = my inference, not stated by any source.

**Angle convention.** "Corner angle" below is the *included (interior) angle between the two arms* — 180° is straight, small is sharp. Wilcom's help uses "sharp corners" for small angles and "cap below 20°", which fits this reading, but the help never defines the angle explicitly [?].

**Sources that could not be read** (see Gaps in each section): no video transcripts were available (the transcript folder was empty); impressionsmagazine.com returned 403 and forum.embroideres.com a Cloudflare block (not worked around); edutechwiki.unige.ch did not connect; mySewnet, Melco, Pulse and retailer blogs are outside the reachable hosts, so they appear only as [S].

Shorthand for the two most-used manuals: **Wilcom** = EmbroideryStudio 2026 online help (v28); **Bernina** = BERNINA Embroidery Software V9 help (same engine family as Wilcom and Hatch).

---

## 1. Junctions (T, Y, X, star): which stroke runs through, how the others end, order, hiding the join

### Takeaway
A junction is never sewn as three or four columns that all stop at the node. One stroke runs through as a single column and is sewn **last**; every other stroke stops at it, is sewn **first**, and its end is pushed a short way **under** the through stroke. The underlap is small: Wilcom says about one third of the stroke width or less (up to half for thin strokes); Embrilliance says "a few stitch points" and "keep it minimal". Never stack more than two strokes at one spot. A true crossing is handled by cutting one of the two strokes into two pieces that each underlap the other — unless both are thin, when one simply crosses over. The project's current rule (extend *every* branch end by 0.8 × width) is larger than any sourced figure and stacks three layers at a three-way node.

### Cited Findings
- [V] Wilcom, digitizing custom letters: "Create an 'underlap' to bind two strokes together. Underlaps should be about a third of the stroke width or less, but may be half for thin strokes." "Try to avoid having more than two strokes on top of each other as this causes thread buildup and can lead to thread breaks." "Sometimes it is helpful to angle the ends of underlaps so that a few stitches are 'caught' by the overlapping stroke." "Where a stroke crosses another stroke, such as in the letter t, one stroke is commonly broken into two parts. For thin objects, you may digitize the above stroke in one piece, crossing over or under the other." — [Wilcom: Digitize custom letters](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Lettering/lettering_custom/lettering_custom-10.htm); context in [lettering_custom-9](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Lettering/lettering_custom/lettering_custom-9.htm)
- [V] Wilcom, script fonts: "The join edge should be approximately perpendicular to the slope. No need for overlap on narrow strokes as pull compensation will provide sufficient overlap." — [Wilcom: custom fonts, script lettering](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Management/custom_fonts/custom_fonts-23.htm)
- [V] Wilcom, font digitizing: "create sufficient underlap to bind letter strokes together"; strokes "are digitized in the sequence they will be stitched out". — [Wilcom: custom fonts](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Management/custom_fonts/custom_fonts-12.htm)
- [V] Wilcom's TrueType-to-embroidery converter has a *Create Overlaps* option with **separate values for 'T' junctions and 'O' junctions**, i.e. the software treats a stroke ending on another stroke (T) differently from a closed loop meeting itself (O). Numeric defaults are not printed in the help. — [Wilcom: convert TrueType fonts](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Management/custom_fonts/custom_fonts-5.htm)
- [V] Embrilliance, right-angle joins: where one column meets another at a right angle a gap opens because the first column has parted the fabric; fix by stretching the *later* object slightly over the earlier one — "you only need a few stitch points of overlap". An optional small underlay object at the same angle as the earlier column can be placed under the join. For a T: sew the vertical first, exit at its top, and make the entry of the top bar match; tie-offs are nested in the inside corner. — [Embrilliance: Satin Column Joining](https://embrilliance.com/Help/Platform%20Mac%201170/satincolumnjoininglevel2.htm)
- [V] Embrilliance, acute joins (the arm of a "k"): do not turn the joining column; "keep the angle constant, and overlap the joint"; ideal order is the acute-angle column sewn *before* the straight one. — [Embrilliance: Satin Column Joining](https://embrilliance.com/Help/Platform%20Mac%201170/satincolumnjoininglevel2.htm)
- [V] Embrilliance, fonts: "Two satin strokes that touch may have a slight gap, or a slight overlap, both of which may not look right." "Underlaps are needed more on small letters than large ones. As a letter is enlarged, you may see underlap build up a loft. Thus we recommend having overlap, but keep it minimal. You do not want to perfectly butt-join objects, but rather prefer a minimal intersection, as necessary." Letters such as X and k are "normally digitized with extra pieces to accommodate overlap". — [Embrilliance: Automatic Branch / Good practice](https://embrilliance.com/Help/Platform%20Mac%201169/automaticbranch.htm)
- [V] Embrilliance, layering in a letter A: with fully digitized satin columns the digitizing order is kept as the layering order — the crossbar "should appear underneath both the left and right vertical strokes regardless of the branch exit". — [Embrilliance: Branching](https://embrilliance.com/Help/Platform%20Mac%201169/branchinglevel3.htm)
- [V] Embrilliance, Celtic knots (over/under crossings): the travel across the "over" column may be an exposed connective stitch laid at a similar angle to the satin; acceptable when shorter than 3 mm. — [Embrilliance: Satin Column Joining](https://embrilliance.com/Help/Platform%20Mac%201170/satincolumnjoininglevel2.htm)
- [V] Embird, letter A: three columns and two connections; the connection between columns is "V"-shaped and hidden under the next column; columns overlap adjacent areas to compensate for pull. — [Embird: Lettering tutorial](https://www.embird.net/machine-embroidery-tutorials/studio-next/letteringtutorial.htm); [Embird Studio manual: manual lettering](https://www.embird.net/studio/manual/0375man_lettering.htm)
- [V] Ink/Stitch *Fill to Satin*: the user draws rungs and, at intersections, "bridges" that say which arms continue into each other; "Unbridged intersections simply leave a gap". So Ink/Stitch itself adds no underlap at a junction — the through stroke is whatever the bridge connects. — [Ink/Stitch: Satin tools](https://inkstitch.org/docs/satin-tools/); code: `/home/user/inkstitch/inkstitch/lib/extensions/fill_to_satin.py`
- [V] Ink/Stitch *Auto-route satin* joins columns at nearest points and adds jumps/underpaths; it adds **no** extension or overlap at joins. — `/home/user/inkstitch/inkstitch/lib/stitches/auto_satin.py`, `/home/user/inkstitch/inkstitch/lib/stitches/utils/autoroute.py`
- [S] mySewnet font digitizing: an "underlay bar" — a small satin column placed where overlapping satin columns meet, stitched before either, at an angle roughly matching the top stitches; useful at large sizes and wide overlaps. — [mySewnet: Overlaps and Underlay Bars](https://softwarehelp.mysewnet.com/MSW/120/FontDigitizing/Topics/Overlaps_and_Underlay_Bars.htm)
- [S] Embroideres forum "Quality benchmarks": "Reduce the number of overlaps to 1 per object where possible"; overlap "at least 1–2 rows wide"; neighbouring objects overlap 1–2 mm. — [Embroideres: overlapping of neighbouring objects](https://forum.embroideres.com/articles.html/articles/quality-benchmarks-overlapping-of-the-neighboring-objects-r149/)
- [S] Retailer blog, letter A in Hatch: the crossbar starts inside the left leg and ends inside the right leg; one blog says to digitize the crossbar last. — [EmbroideryHooping: manual lettering with Digitize Blocks](https://embroideryhooping.com/blogs/articles/machine-embroidery-digitizing-tutorial-manual-lettering-with-digitize-blocks-in-hatch)

**Disagreement.** (a) *Crossbar of A*: Embrilliance [V] puts the crossbar **under** both legs (sewn first); a retailer blog [S] says crossbar **last**. Both keep the rule "the piece that ends on another piece goes underneath" only in Embrilliance's version; the vendor manual outranks the blog. (b) *Overlap amount*: Wilcom ≤ ⅓ width (½ for thin) [V]; Wilcom script fonts — none for narrow strokes [V]; Embrilliance — a few stitch points, minimal, more on small letters than large [V]; forum — 1–2 mm between neighbouring objects in general [S].

### Inferences
- [?] "A third of the stroke width" does not say *which* stroke. The reading that makes geometric sense: the stopping stroke's end is extended into the through stroke by ≤ ⅓ of the **through stroke's width** (so it never reaches the far edge and never shows), ½ when the through stroke is thin (≲ 2 mm).
- [?] Choosing the through stroke at a Y or star: no source states a rule outside lettering. Derived rule: take the pair of arms with the smallest direction change (most collinear) and, on a tie, the widest/longest pair; all remaining arms are "stopping" strokes. This matches every letter example (T bar, A legs, k stem).
- [?] Star junction (4+ arms): pair collinear arms into through strokes; at most **one** through stroke may pass uncut; the other pair is cut into two stopping pieces (Wilcom's "broken into two parts"), giving two layers maximum at the node.
- [?] Replace "extend every end by 0.8 × local width" with: extend only stopping ends, by min(⅓ × through width, 1.5 mm), floor 0.4 mm (one stitch spacing ≈ "a few stitch points"); through stroke not extended at all.
- [?] "Angle the end of the underlap": make the last rung of the stopping stroke parallel to the through stroke's *stitch direction* is wrong — it should be oblique to it, so several of the through stroke's stitches cross the buried end instead of one stitch falling in the seam.

### Gaps
- No source gives a rule for Y or star junctions in artwork outlines (only letters).
- Wilcom's numeric defaults for 'T' and 'O' junction overlaps are not in the help text.
- The mySewnet underlay-bar page and the embroideres articles were not readable; their numbers stay [S].

---

## 2. Corners: continuous turn vs mitre / cap / lap, and sharp points

### Takeaway
Shallow bends are simply turned with the stitches fanning. As the corner sharpens the column is broken: around a right angle a mitre (two pieces meeting on the bisector) is the usual choice; very sharp corners get a cap (a third small piece across the tip) or an overlap/lap (two pieces, one laid over the other). Software thresholds exist: Wilcom caps below 20°, mitres below 45° (with a documented variant of mitre below 75° and cap below 45°), laps below 110°. A cap whose stitches would be too long is converted to a mitre. The sources disagree on the exact bands, so the thresholds are tunable defaults, not laws.

### Cited Findings
- [V] Why: sharp corners "cause bunching" → hard spots that "may damage the fabric or needle". Smart Corners applies to Column A and Column C objects. — [Wilcom: Controlling corner stitching](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-8.htm)
- [V] Definitions: *no corner* — stitches curve around; *Mitre* — two segments joining in a sharp point; *Cap* — an extra segment whose stitching stays parallel to the column; *Lap* — corner broken into two segments, one lapping the other; *Rounded corner* — one segment turning; *Rounded cap* — three segments. — [Wilcom: Corner handling methods](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-9.htm)
- [V] When: "Mitre Corners… Use it primarily for corner angles of 20° to 45°. Cap Corners is suitable for very sharp corners as it generates fewer stitches. Lap Corners is suitable for 'Tidori' style stitching." — [Wilcom: Apply smart corners](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-10.htm)
- [V] Thresholds and settings: cap below **20°** by default; cap *Overlap* = number of overlapping rows where cap sections join; *Max length* of cap stitches — caps exceeding it become mitres, which "prevents long and short stitches appearing next to each other". Mitre below default **45°** (the help text misprints "lap below 45°"); mitre *Overlap* = distance the stitches overlap in the centre of the corner; tip: "a corner less than 75° to be mitred but less than 45° to be capped". Lap below default **110°**; full overlap (Max Extension = extension of the corner point as % of width; 0 = blunt) or split overlap (selectable overlap); scalloped shapes are always lapped; Lap cannot be combined with Mitre or Cap. — [Wilcom v28: Adjust smart corner settings](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-11.htm); same numbers in [Wilcom e4: Adjust smart corner settings](https://docs.wilcom.com/embroiderystudio/e4/en/MainHelp/Quality/quality/Adjust_smart_corner_settings.htm)
- [V] Column C (fixed-width outline) *corner fraction*: raising it spreads the turn over more stitches. — [Wilcom: Column C](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/input/input-17.htm)
- [V] Bernina offers the same three choices for automatic corners: default (curve), mitre, cap. — [Bernina: corners](https://softwarehelp.bernina.com/en/MainHelp/PART_Digitizing/quality/quality-9.htm)
- [V] Embrilliance, four techniques: **turning** — "most of the time, professionals prefer to simply turn corners", leaning the inclination lines into the turn; **capping** — three columns (entry, cap, exit); the cap overlaps the entry column by "barely a stitch" and the exit column sits snug against the cap; **overlapping** — when too tight to turn, break in two and overlap, "satin stitches sew quite well even when overlapped"; **mitering** — "work well for corner angles at 90 degrees… Hard turns cause longer miters, which have too many small stitches, and shallow turns do not need mitering". — [Embrilliance: Satin Column Cornering](https://embrilliance.com/Help/Platform%20Mac%201170/satincolumncorneringlevel2.htm)
- [V] Embrilliance, acute turns in fonts (V, N, M, W): "our advice is, 'Don't.'" A simple turn-around is the worst of three methods — "long stitches and high density (even with short-stitching)". An overlap keeps "the stitch lengths… at the width of the columns". A cap with two strokes that only "kiss" (touch without overlapping) is best for branching because it "will look the same, no matter which way the letter runs"; downside: the cap is wide, so narrow it (example: cap set to 7 mm). Four join types listed: Turn; Parallel to Point (risk of knots and needle breaks); Parallel with Underlap (preferred for large letters); Shallow turn with Underlap. Be consistent across M, N, W, V. — [Embrilliance: Digitizing tips for font creation](https://embrilliance.com/Help/Platform%20Win%201169/digitizingtipsforfontcreation.htm)
- [V] Embird: "Very sharp or asymmetrical corners… should not be created using a single column"; use a roof, folded or split corner "formed by separate columns and the connection objects between them". Letter A apex is "too sharp for a single continuous column" → stop the column at the peak. Its *Auto Corners* parameter "automatically splits or folds too sharp corners". — [Embird: Objects](https://www.embird.net/machine-embroidery-tutorials/studio-next/objects.htm); [Embird: Lettering tutorial](https://www.embird.net/machine-embroidery-tutorials/studio-next/letteringtutorial.htm); [Embird manual: common parameters](https://www.embird.net/studio/manual/3125par_cmn.htm)
- [V] Ink/Stitch sample file of four edge treatments, with its own captions: **Simple** — "Do not use for sharp edges"; **Cap Joint** — "For small edges. Depending on the fabric, you might need a pull compensation for the 'cap'"; **Miter Joint** — "For wide edges. The last stitch should point to the top"; **Overlap Joint** — "This method interlocks the edges. The stitch angle needs to be equal for best results." — [Ink/Stitch sample: satin-edges.svg](https://inkstitch.org/assets/images/tutorials/samples/satin-edges.svg), linked from [Satin Stitch Edges tutorial](https://inkstitch.org/tutorials/satin-edges/)
- [V] Ink/Stitch: "Please avoid sharp corners. As with normal satins, it is better to split up the path at sharp corners." Its stroke-to-satin code does not treat corners at all: rails are plain offset curves with the SVG join style, rungs are placed *away* from sharp corners, and the corner is "left to bend automatically". — [Ink/Stitch: Satin tools](https://inkstitch.org/docs/satin-tools/); `/home/user/inkstitch/inkstitch/lib/elements/utils/stroke_to_satin.py`
- [V] Wilcom font converter: *Break Angle* — "if the stroke bends sharply, like the letter A or V, it will be split or capped"; separate *Corner Detection Angle* and *Corner Fraction*. — [Wilcom: convert TrueType fonts](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Management/custom_fonts/custom_fonts-5.htm)
- [S] Impressions: overlap at corners depends on fabric — "sweats and knits will need more overlap than nylon or twill". — [Impressions: corners and capping](https://impressionsmagazine.com/process-technique/embroidery-tips-for-corners-and-capping/16307/)
- [S] Melco: "larger corners should not be capped". — [Melco: Design Corners](https://melco-service.com/source1/Design_Corners.htm)

**Disagreement.** (a) *Where mitre belongs*: Wilcom v28 "primarily 20°–45°"; Wilcom e4 summary page says "primarily for corner angles of 75° to 90°" ([e4: Smart corners](https://docs.wilcom.com/embroiderystudio/e4/en/MainHelp/Summary/summary_-_create/Smart_corners.htm), [V]); Embrilliance says mitre works at 90° and hard turns make mitres too long. (b) *Turn or not*: Embrilliance's cornering page says professionals usually just turn; its font page says never turn an acute angle. These fit together as "turn when shallow, break when acute", but the boundary is not given. (c) *Overlap vs kiss* at an acute join: overlap keeps stitch length constant; kiss + cap is direction-independent.

### Inferences
- [?] Working bands (included angle θ): θ ≥ 135° turn in one column; 110° ≤ θ < 135° turn with short stitches; 60° ≤ θ < 110° mitre (or lap for a flat look); 20° ≤ θ < 60° overlap/lap of two straight-ended pieces, or cap if tip width ≤ 7 mm; θ < 20° cap or blunt the tip. The 135° figure is mine (no source); 110°, 45°–75° and 20° are Wilcom's defaults.
- [?] Cap length limit: Wilcom's "max length of cap stitches" has no printed default; Embrilliance's worked example narrows a cap to 7 mm, which equals the general long-stitch limit, so use 7 mm.
- [?] Mitre in Ink/Stitch = two columns whose shared end rung lies on the corner bisector, each column's stitches shortening toward the outer point ("the last stitch should point to the top").

### Gaps
- No source gives the angle at which a turn starts to need short stitches, or a minimum inside radius.
- Impressions' corners-and-capping article (the most likely place for fabric-specific overlap numbers) could not be read.

---

## 3. Width changes: one column, split, or fill / split-satin; minimum and maximum widths

### Takeaway
A column may vary in width freely as long as every stitch stays inside the workable band: about 1–1.5 mm minimum and about 7 mm for an unbroken satin stitch. Between 7 mm and roughly 10–12 mm the satin is kept but each long stitch gets extra needle penetrations (Wilcom Auto Split, Ink/Stitch maximum stitch length). Beyond that the wide part becomes a fill, with the narrow parts staying satin and joined smoothly to it. Automatic tools use exactly this split: constant width → satin line, varying width → turning satin fill, large → tatami.

### Cited Findings
- [V] Wilcom: too-wide columns give loose stitches and poor cover; too narrow gives excessive density and needle damage; *Auto Spacing* changes spacing with column width. — [Wilcom: Satin stitch](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/stitches/stitches-7.htm); [stitches-8](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/stitches/stitches-8.htm); [stitches-9](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/stitches/stitches-9.htm)
- [V] Wilcom *Auto Split*: breaks long satin stitches with needle penetrations; "Use a length of 7.00 mm to preserve the satin effect"; it is an alternative to tatami that "works well with turning stitches", whereas tatami "is flat and can show unwanted patterns with tight curves". *Auto Jump* instead keeps the long stitch by turning it into jumps. — [Wilcom: Optimizing long satin stitches](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-16.htm); [Split satin stitches](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-17.htm); [Preserve long stitches](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-18.htm)
- [V] Bernina *Satin Special*: splits long stitches; an alternative to Step fill for wide shapes. — [Bernina: satin special](https://softwarehelp.bernina.com/en/MainHelp/PART_Digitizing/stitches/stitches-14.htm)
- [V] Wilcom *Column A* with "Continuous add": a narrow satin section is joined to a larger tatami section as separate, smoothly joined objects — the manual's own example of one shape changing stitch type where it widens. *Column B* is for shapes whose two sides differ. — [Wilcom: Column A](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/input/input-20.htm); [input-21](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/input/input-21.htm); [Column B](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/input/input-22.htm)
- [V] Bernina auto-digitizing detail types: *Centerline* for thin lines, *Satin line* for constant width, *Satin fill* for varying width — "applied automatically if width varies". — [Bernina: auto-digitizing details](https://softwarehelp.bernina.com/en/MainHelp/PART_Automatic/automatic/automatic-7.htm)
- [V] Wilcom auto-digitizing: narrow shapes → *Turning Satin Object*; thinner still → *Centerline Run*; details as Satin / Column C / Double Run. — [Wilcom: automatic-10](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Automatic/automatic/automatic-10.htm); [automatic-11](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Automatic/automatic/automatic-11.htm)
- [V] Embird vector import: thin elongated objects get auto-column, wider ones a column with pattern, large ones tatami; satin longer than 8–10 mm suffers in washing; 12.7 mm is a machine limit; satin maximum 10–12 mm. — [Embird: FAQ](https://www.embird.net/machine-embroidery-tutorials/studio-next/faq.htm); [Embird: Objects](https://www.embird.net/machine-embroidery-tutorials/studio-next/objects.htm)
- [V] Embrilliance: "A minimum column width of 1.5mm is typical. A maximum width of 7, 8 or even 9mm is about the most you will want to use." If a glyph has 7 mm and 2 mm sections, "make the font stroke thickness more regular". — [Embrilliance: Digitizing tips for font creation](https://embrilliance.com/Help/Platform%20Win%201169/digitizingtipsforfontcreation.htm)
- [V] Wilcom lettering: letter columns should be "of similar width, without tight curves or sharp corners, or very fine, very wide, or curved serifs". — [Wilcom: lettering_custom-9](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Lettering/lettering_custom/lettering_custom-9.htm)
- [V] Ink/Stitch: at least 1.5 mm "is nice"; "more than 7 mm wide and there is a risk of brittleness, and beyond 12 mm many machines are unable to handle it"; "recommended to only use satins wider than 1mm"; a stroke under 0.3 mm is not a satin at all. *Maximum stitch length* turns on split stitches with methods default / simple / staggered (stagger cycle default 4). — [Ink/Stitch: Font creation](https://inkstitch.org/tutorials/font-creation/); [Preferences](https://inkstitch.org/docs/preferences/); [Params](https://inkstitch.org/docs/params/); `/home/user/inkstitch/inkstitch/lib/elements/satin_column/satin_column.py`, `…/validation_models.py`
- [V] Wilcom *Raised Satin*: best at ≤ 7 mm, 0.30 mm spacing, 3–4 layers, automatic underlay off. — [Wilcom: Raised satin](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/stitches/stitches-12.htm)
- [S] mySewnet: satin 8–10 mm at most; for wider areas overlap satin columns or use a satin area; edge-walk underlay for columns with wide and narrow sections. EduTechWiki: 5–6 mm. Melco: 6–7 mm. — [mySewnet: Satin Column](https://softwarehelp.mysewnet.com/MSM/140/Digitizing/Topics/Satin_Column.htm); [EduTechWiki](https://edutechwiki.unige.ch/en/InkStitch_-_from_satin_columns_to_fills_with_satin_borders); [Melco: Design Corners](https://melco-service.com/source1/Design_Corners.htm)

### Inferences
- [?] Decision by local width w along the skeleton: w < 1.0 mm → running/bean stitch; 1.0–1.5 mm → satin only if short, else run; 1.5–7 mm → satin; 7–10 mm → satin with split stitches (max stitch length 7 mm, staggered); > 10–12 mm → fill, optionally with a satin border.
- [?] A bulge with thin tails: cut the shape where w crosses the upper limit, make the bulge a fill and the tails satin, tails sewn after the fill and underlapped into it (Wilcom's "continuous add" pattern). If the bulge peaks below ~10 mm, keep one column with split stitches instead of cutting.
- [?] Where a column's width ratio (max/min) is large but within limits, use contour (edge) underlay rather than centre-walk so the wide part is supported (follows from the mySewnet [S] note and the width table in section 8).

### Gaps
- No source states a maximum allowed rate of width change along a column.
- Pulse "Complex Fill vs Steil" guidance was not found on any reachable host.

---

## 4. Curves: tight curves, short stitches, splitting, fanning the angle

### Takeaway
On a curve the stitch spacing is held on the outside edge, so the inside bunches; the tighter the curve and the wider the column, the worse. The standard cure is short stitches on the inside (alternate stitches stop short of the inner edge) plus, in Wilcom, moving the spacing reference toward the middle (fractional spacing). Stitch direction is steered by rungs at about every quarter circle, pointing at the centre of curvature. When the curve is too tight even for that, the column is broken in two and overlapped, exactly like a corner.

### Cited Findings
- [V] Wilcom: spacing is computed at the outside edge, so stitches bunch on the inside of sharp curves and cause thread breaks; "the longer the stitches, the worse". *Fractional spacing* offset: 0.00 = outside, 1.00 = inside; 0.33 gives fewer stitches and less bunching; 0.66 removes inside bunching but may not cover the outside. *Stitch shortening*: applied when spacing falls below a set % of nominal; up to 5 consecutive short stitches; lengths as % of the original; a jagged or randomized pattern hides the line of short ends. Recommended to combine both. — [Wilcom: quality-13](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-13.htm); [quality-14](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-14.htm); [quality-15](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-15.htm)
- [V] Embrilliance: place an inclination line about every quarter circle; think of the lines as rays from the centre of the curve; density is kept on the outside of the turn; short-stitching is automatic. — [Embrilliance: Satin Column Input](https://embrilliance.com/Help/Platform%20Mac%201170/satincolumninputlevel2.htm)
- [V] Embrilliance: when a bend is too tight to turn, "break the column into two and overlap". — [Embrilliance: Satin Column Cornering](https://embrilliance.com/Help/Platform%20Mac%201170/satincolumncorneringlevel2.htm)
- [V] Embird: automatic shortening on curves; *Perpendicular Stitches* option; sharp corners must be separate columns. — [Embird: Objects](https://www.embird.net/machine-embroidery-tutorials/studio-next/objects.htm); [Embird manual: common parameters](https://www.embird.net/studio/manual/3125par_cmn.htm)
- [V] Ink/Stitch code: the number of stitches is set by the **longer** rail (spacing held on the outside of the curve); a stitch end is pulled in when its distance to the previous kept end on the same rail is below *short stitch distance* (default **0.25 mm**); the pull-in is *short stitch inset* (default **15 %** of stitch length, each value capped at 50 %; several values may be listed to stagger consecutive short stitches). Default satin spacing 0.4 mm. Converging rails (a V shape) get a spacing correction with up to 2 retries. — `/home/user/inkstitch/inkstitch/lib/elements/satin_column/satin_column.py`, `/home/user/inkstitch/inkstitch/lib/elements/satin_column/rails.py`; documented in [Ink/Stitch: Params](https://inkstitch.org/docs/params/) and [Satin Column](https://inkstitch.org/docs/stitches/satin-column/)
- [V] Wilcom: Auto Split "works well with turning stitches" where tatami shows patterns on tight curves — i.e. for a wide *and* curved area prefer split satin to fill. — [Wilcom: Split satin stitches](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-17.htm)
- [V] Wilcom Complex Turning: taper angle default 22.5° (range 15–90°); segment overlap in rows (1 = none, 2 = one extra row). — [Wilcom: input-27](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/input/input-27.htm)

### Inferences
- [?] Geometric trigger: with spacing s on the outer rail and column width w on a centre-line radius R, the inner spacing is s·(R − w/2)/(R + w/2). With Ink/Stitch defaults (s = 0.4, trigger 0.25) short stitches start when R < about 2.2·w. When R ≤ w/2 the inner rail degenerates to a point — that is the "too tight to turn" case; split there.
- [?] Rungs: one at each end, one at every curvature maximum, and one per ~90° of accumulated turning; each rung joins mutually nearest rail points.
- [?] For curves with R between 0.5·w and 1·w use two inset values (for example "15 30") so consecutive short stitches end at different depths — the Ink/Stitch equivalent of Wilcom's jagged pattern.

### Gaps
- No vendor states a minimum radius-to-width ratio; the 2.2·w and 0.5·w figures above are arithmetic, not craft sources.

---

## 5. Branching shapes (hands, feathers, antlers, flames, stars; letters K M W R E)

### Takeaway
A branching shape is drawn as an ordered set of simple strokes of similar width, not as one outline. The digitizer decides which stroke overlaps which and draws them in that order; the software's branching tool then works out entry/exit points and the hidden travel runs, sews all underlay first and the cover satin afterwards, keeping the drawn order as the layering. Wilcom's own description of the tool uses "the fingers of a hand" and "sections of a custom letter" as the examples.

### Cited Findings
- [V] Wilcom *Branching*: "digitize like objects – e.g. the fingers of a hand, sections of a custom letter – without having to think about the most efficient stitching sequence and joins"; it joins touching or overlapping objects, resequences them, minimizes connectors and gives a single entry and exit; works with Run, Column A/B/C, Complex Fill and Complex Turning. Bernina has the same tool with the same wording. — [Wilcom: Branching](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/connectors/connectors-20.htm); [connectors-21](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/connectors/connectors-21.htm); [Bernina: Branching](https://softwarehelp.bernina.com/en/MainHelp/PART_Digitizing/connectors/connectors-12.htm)
- [V] Wilcom lettering: Closest Join / Bottom Join apply automatic branching, which "determines where each stroke starts and ends, adding travel runs as necessary"; "digitize strokes in the direction they are most likely to be stitched in… specify the stroke order as this is maintained"; reference letter height generally 20–40 mm. Closest join is recommended to minimize trims. — [Wilcom: lettering_custom-9](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Lettering/lettering_custom/lettering_custom-9.htm); [lettering_custom-10](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Lettering/lettering_custom/lettering_custom-10.htm); [lettering_custom-12](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Lettering/lettering_custom/lettering_custom-12.htm)
- [V] Wilcom font converter: cuts glyph shapes into Column A/B strokes, detects overlaps and stroke order. *Match Ends* — stitch angle made parallel to the stroke end for the short slanted strokes of K, X, Y (normally the end is perpendicular to the stroke). *Separate Serifs* when serifs exceed 0.8 mm. After conversion: "use the Knife tool to cut objects into smaller overlapping strokes for better stitchability", then apply Closest Join. — [Wilcom: custom_fonts-3](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Management/custom_fonts/custom_fonts-3.htm); [custom_fonts-5](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Management/custom_fonts/custom_fonts-5.htm); [custom_fonts-7](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Management/custom_fonts/custom_fonts-7.htm)
- [V] Wilcom auto-digitizing: "Tag Fill as Turning Satin… produces a branched object"; details produced by auto-digitizing are branched objects. — [Wilcom: automatic-6](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Automatic/automatic/automatic-6.htm); [automatic-10](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Automatic/automatic/automatic-10.htm)
- [V] Embrilliance: nearest-connection-point letters are satin columns only, no runs — branching creates the runs; "Lay the satin columns in the order you would normally, as if you were digitizing for a single sew-out"; for letters normally built with extra overlap pieces (X, k) "don't break those strokes down. The branching engine will do that"; objects must touch to branch; do not branch single runs. Serifs: "consider sequencing those over the strokes that connect to them". — [Embrilliance: Automatic Branch](https://embrilliance.com/Help/Platform%20Mac%201169/automaticbranch.htm); [Branching](https://embrilliance.com/Help/Platform%20Mac%201169/branchinglevel3.htm); [Nearest point](https://embrilliance.com/Help/Platform%20Win%201165/nearestpoint.htm)
- [V] Embird: A = 3 columns + 2 connections; R = column, connection, column; end points are placed so the next column starts at the nearest point; alternative *Auto-Column* fill, which "divides complex shapes into sections automatically" from an outline with holes. — [Embird: Lettering tutorial](https://www.embird.net/machine-embroidery-tutorials/studio-next/letteringtutorial.htm); [Embird: Groups](https://www.embird.net/machine-embroidery-tutorials/studio-next/groups.htm); [Embird: Objects](https://www.embird.net/machine-embroidery-tutorials/studio-next/objects.htm)
- [V] Ink/Stitch fonts: lettering runs Auto-route satin on every glyph with **preserve order on and trims off** (`auto_satin(elements, preserve_order=True, trim=False)`), so the glyph author's stroke order is the layering order. "Often, a good routing allows for the embroidery of a connected letter without any jump"; start bottom-left and end bottom-right; keep tie stitches off the tips of columns. — `/home/user/inkstitch/inkstitch/lib/lettering/font.py` (line 638); [Ink/Stitch: Font creation](https://inkstitch.org/tutorials/font-creation/)
- [V] Ink/Stitch routing tutorial: order the columns carefully by hand, then Auto-route with *preserve order*, otherwise "you do not have control of which parts of the satins are on top and which ones are underneath". — [Ink/Stitch: Routing tutorial](https://inkstitch.org/tutorials/routing/)
- [S] Erich Campbell (via existing project notes): lettering is an "ordered, overlapping set of strokes".

### Inferences
- [?] Decomposition for a hand / feather fan / antler / flame: (1) hub or spine = one stroke (palm → fill if wide; antler beam → satin); (2) each finger / barb / tine / tongue = one tapered column from tip to hub; (3) every branch stops at the hub and is underlapped into it; (4) sew branches first, hub last, so the hub's edge hides all branch ends. For a spine with branches on both sides (feather), sew branches then the rachis on top.
- [?] Where no hub exists (a star of equal arms), sew arms as mitred wedges meeting at the centre, or pick one through pair and stop the rest (section 1).
- [?] Letters as test cases: K — stem last, the two arms first, lower arm underlapped into the upper arm or stem at constant angle; M/W/N — strokes meet in acute joins: overlap ("parallel with underlap") or cap + kiss; R — bowl is one turning column whose end underlaps the stem, leg sewn before the stem; E — three bars first, stem last.
- [?] Similar-width requirement: if branch width < 1.5 mm at the base, the branch becomes a run/bean stitch feeding into the hub rather than a satin.

### Gaps
- No readable source walks through a hand, feather, antler or flame step by step; all non-letter decomposition above is inferred from the letter rules and the branching-tool description.
- No transcripts of digitizing videos were available to check against practice.

---

## 6. Overlap vs split vs layer: deliberate layering and what is adjusted at crossings

### Takeaway
Small overlaps are wanted; full double layers are tolerated once; three layers are avoided. Satin "sews quite well even when overlapped", so digitizers overlap rather than butt, but they cut away or thin whatever lies underneath when the overlap is large. The sources give structural adjustments (cut the under stroke, remove underlying stitches leaving a set margin, shorten the cap stitches) rather than a numeric density reduction at a satin-over-satin crossing.

### Cited Findings
- [V] Wilcom: not "more than two strokes on top of each other" — thread build-up and thread breaks. — [Wilcom: lettering_custom-10](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Lettering/lettering_custom/lettering_custom-10.htm)
- [V] Embrilliance: "satin stitches sew quite well even when overlapped"; but enlarged letters "build up a loft" at underlaps, so "keep it minimal". — [Embrilliance: Satin Column Cornering](https://embrilliance.com/Help/Platform%20Mac%201170/satincolumncorneringlevel2.htm); [Automatic Branch](https://embrilliance.com/Help/Platform%20Mac%201169/automaticbranch.htm)
- [V] Wilcom / Bernina *Remove Overlaps*: removes underlying stitching to cut stitch count and build-up; a **cutting overlap** is kept between cut object and cutter "to prevent gaps forming" and "can be adjusted for different fabric types"; valid cutters need spacing ≤ 1.00 mm (satin outlines qualify); "Stitches underlying narrow sections of objects are not removed"; minimum object width for cutters is a setting. — [Bernina: Removing overlaps](https://softwarehelp.bernina.com/en/MainHelp/PART_Modifying/edit_objects/edit_objects-18.htm); [Bernina: overlap removal options](https://softwarehelp.bernina.com/en/MainHelp/PART_Basics/setup/setup-14.htm); [Wilcom: Remove overlaps](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-2.htm)
- [V] Wilcom *Flatten / Divide* shaping: overlap added between the resulting adjoining objects, range 0.00–5.00 mm, **default 0.50 mm**. — [Wilcom: Split vector & embroidery objects](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Modifying/reshape/reshape-19.htm)
- [V] Wilcom smart-corner overlaps are tiny and counted in rows: cap *Overlap* = number of overlapping rows; segment overlap in Complex Turning: 1 row = none, 2 = one extra row. — [Wilcom: quality-11](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-11.htm); [input-27](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/input/input-27.htm)
- [V] Wilcom ES 2025 release note on bound (branched) groups: fixes so that travel runs no longer lie on top of cover stitching, no gaps appear in satin stitching, and layering is preserved after branching — these are the three faults a branching engine must avoid. — [Wilcom ES 2025 release notes](https://docs.wilcom.com/embroiderystudio/27/en/OnlineHelp/Release/rn-27-notes/rn-27-notes-21.htm)
- [V] Ink/Stitch: stacking order is stitch order; with overlaid satins keep the order during auto-routing. Ink/Stitch has no automatic density reduction where satins overlap. — [Ink/Stitch: Routing tutorial](https://inkstitch.org/tutorials/routing/); `/home/user/inkstitch/inkstitch/lib/stitches/auto_satin.py`
- [S] "Reduce the number of overlaps to 1 per object where possible"; overlap "at least 1–2 rows wide". — [Embroideres: quality benchmarks](https://forum.embroideres.com/articles.html/articles/quality-benchmarks-overlapping-of-the-neighboring-objects-r149/)
- [S] "don't use more than 2 layers of full density stitches" (attribution approximate, from existing project notes). — [Embroideres: understanding layers](https://forum.embroideres.com/articles.html/articles/understanding-layers-in-machine-embroidery-digitizing-r335)
- [S] Impressions: thinning satin spacing in layered areas, 0.17–0.25 mm adjustments (context not read). — [Impressions: digitizing section](https://impressionsmagazine.com/s/digitizing)

### Inferences
- [?] Three-way choice by overlap size: overlap ≤ ⅓ of the upper stroke's width → plain underlap, nothing else changes; overlap a full crossing of two satins ≥ 2 mm wide → cut the under stroke into two pieces that each underlap by ≤ ⅓; both strokes < 2 mm wide → let one cross whole (two thin layers are acceptable per Wilcom).
- [?] Because no source gives a crossing-density number, do not thin cover density at crossings; instead drop the *underlay* of the upper stroke over the crossing zone (the lower stroke already supports it).
- [?] "Narrow sections are not cut" (Remove Overlaps) implies a floor: never cut a hole in the under layer narrower than about 1–1.5 mm; leave it whole.

### Gaps
- No readable source states a density or spacing change for satin crossing satin.
- Hatch-specific pages (Break Apart, Reshape, Remove Overlaps defaults) were not read; Hatch shares the Wilcom/Bernina engine, so behaviour is assumed the same [?].

---

## 7. Satin on fill vs satin beside fill

### Takeaway
The fill is sewn first and extended under the satin; the satin is sewn last and lies partly on the fill, partly on bare fabric. Because the side resting on fill pulls in less than the side on fabric, professional software lets the two sides be compensated separately. Verified numbers: a default 0.5 mm overlap between divided neighbouring objects, pull compensation 0.2–0.4 mm by fabric. The frequently quoted "fill reaches 30–40 % under the satin" and "satin overlaps fill 0.3–0.5 mm" come only from retailer blogs.

### Cited Findings
- [V] Wilcom double-sided pull compensation: separate values for Side 1 and Side 2, "especially helpful when one side of an object sits directly on the fabric. This tends to pull in more. The other side sits on top of an embroidery fill, which pulls less." Indicative pull compensation: drill/cotton 0.20 mm, T-shirt 0.35 mm, fleece/jumper 0.40 mm, lettering 0.2–0.3 mm. — [Wilcom: Apply automatic pull compensation](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/stabilizing/stabilizing-17.htm); [Pull compensation](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/stabilizing/stabilizing-16.htm)
- [V] Wilcom default overlap between objects produced by Flatten/Divide: 0.50 mm. — [Wilcom: reshape-19](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Modifying/reshape/reshape-19.htm)
- [V] Bernina satin outline: stitches centred on the digitized line by default or *offset* to one side — "This can be important for controlling overlaps when applying a satin border to filled objects." — [Bernina: Adjust satin width & offset](https://softwarehelp.bernina.com/en/MainHelp/PART_Digitizing/stitches/stitches-11.htm)
- [V] Remove Overlaps keeps underlying stitches beneath narrow sections — a narrow satin outline over a fill leaves the fill intact underneath. — [Bernina: Removing overlaps](https://softwarehelp.bernina.com/en/MainHelp/PART_Modifying/edit_objects/edit_objects-18.htm)
- [V] Wilcom: run connectors are visible "unless another object is digitized to cover them" — the satin border is what hides the fill's edge travel. — [Wilcom: connectors-5](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/connectors/connectors-5.htm)
- [V] Ink/Stitch: pull compensation widens each stitch pair outward and accepts two values for an asymmetric effect; default 0. — [Ink/Stitch: Params](https://inkstitch.org/docs/params/); `/home/user/inkstitch/inkstitch/lib/elements/satin_column/satin_column.py`
- [S] Retailer blogs: fill should extend under a covering satin "at least 30–40% of the satin width"; satin border overlaps its fill by 0.3–0.5 mm; pull compensation 0.2–0.4 mm. — [Hooping Station: Wilcom digitizing basics](https://hoopingstation.com/blogs/articles/wilcom-embroiderystudio-digitizing-basics-clean-text-smart-shapes-and-overlap-free-logos-that-actually-stitch-well); [EmbroideryHoopStore: Stop the Gaps](https://embroideryhoopstore.com/blogs/articles/stop-the-gaps-dialing-in-push-pull-compensation-in-pe-design-so-your-fills-and-satins-actually-meet-the-outline)
- [S] Impressions: set the fill angle 15–20° off the satin border's stitch direction so border stitches do not sink between fill rows. — [Impressions: digitizing section](https://impressionsmagazine.com/s/digitizing)
- [S] East-Asian sources in existing project notes: fill under satin border 0.7–2 mm (CN); general overlap 1–3 mm (JP). — see `/home/user/woong/research_notes/자수 펀칭 판단 규칙집/east_asia_sources.md`

### Inferences
- [?] Outline network over colour fills (the eagle case): every fill is grown to the outline's centre line (≈ 50 % under the satin, satisfying the 30–40 % blog rule with margin) or by 0.5 mm, whichever is larger but never past the outline's far edge; outline satins sew last in one colour block.
- [?] At an outline junction lying on fill, the junction rules of section 1 still apply unchanged; the fill only changes the pull numbers: use the lower pull value on a side lying on fill and the fabric value on a side lying on bare fabric.
- [?] Satin beside fill with no outline between: overlap the later object onto the earlier by 0.5 mm (Wilcom default), the fill first.

### Gaps
- No readable vendor page gives the fraction of a satin border that should rest on the fill.
- Impressions' border articles could not be read (403).

---

## 8. Underlay and travel in multi-piece satin

### Takeaway
For a group of touching satin pieces the craft is: all underlay for the whole group first, then the cover stitching, with travel hidden under stitching that comes later. Travel inside a satin is a run down the middle that the satin then covers ("run out, satin back"), and a column's entry and exit are chosen at the points nearest its neighbours. Underlay type follows column width. Ink/Stitch's Auto-route satin implements the run-out/satin-back idea literally, but it does not do group-wide underlay and it adds no overlaps.

### Cited Findings
- [V] Wilcom branching: "If component objects are touching or overlapping, the underlay is first stitched out for the whole branched object followed by the cover stitch." — [Wilcom: connectors-23](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/connectors/connectors-23.htm)
- [V] Wilcom underlay *By shape* vs *By segment*: normally underlay is sewn segment by segment; "By shape" is the default for lettering and is used for Complex Turning and branched objects — it "reduces bunching, travel runs, and overall stitch count", but "registration issues may come into play" on large objects. — [Wilcom: stabilizing-8](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/stabilizing/stabilizing-8.htm)
- [V] Embrilliance branching: joins the underlay of multiple satin columns; underlay for all objects is sewn before any top stitching. — [Embrilliance: Branching](https://embrilliance.com/Help/Platform%20Mac%201169/branchinglevel3.htm)
- [V] Underlay by width — Wilcom: Center Run for narrow columns 2–3 mm; Edge Run for larger shapes like letters; Zigzag / Double Zigzag for wide columns; Tatami for large fills. Lettering: under 5 mm high no underlay; 6–10 mm center run; over 10 mm edge run; large letters a second underlay or double zigzag; most lettering is ≤ 15 mm with columns under 3 mm. — [Wilcom: stabilizing-7](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/stabilizing/stabilizing-7.htm); [stabilizing-10](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/stabilizing/stabilizing-10.htm); [stabilizing-12](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/stabilizing/stabilizing-12.htm); [lettering_advanced-22](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Lettering/lettering_advanced/lettering_advanced-22.htm)
- [V] Underlay by width — Ink/Stitch tutorial: centre line for 1–2 mm; contour for 2–3.5 mm (inset 0.4–0.6 mm); zigzag plus contour above 4 mm. Code defaults: contour underlay stitch 3 mm, inset 0.4 mm; centre-walk 3 mm, 2 repeats, position 50 %; zigzag underlay spacing 3 mm; order centre-walk → contour → zigzag → cover. — [Ink/Stitch: Underlay tutorial](https://inkstitch.org/tutorials/underlay/); `/home/user/inkstitch/inkstitch/lib/elements/satin_column/satin_column.py`
- [V] Wilcom, joining two columns: "use a negative value [underlay margin] at the joining end. The underlay will extend outside the cover stitching, allowing for smooth joining of the columns." — [Wilcom: stabilizing-9](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/stabilizing/stabilizing-9.htm)
- [V] Wilcom entry/exit at a join: finishing a column with Enter keeps the last stitch, Spacebar omits it so the exit is on the opposite side — chosen "to achieve a smoother join or shorter connecting stitches". *Closest Join* is on by default; it is not recalculated after later edits. — [Wilcom: input-20](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/input/input-20.htm); [Keeping or omitting last stitches](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/connectors/connectors-15.htm); [Minimizing connectors](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/connectors/connectors-16.htm); [Closest join limitations](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/connectors/connectors-19.htm); Bernina equivalent: [input_methods-7](https://softwarehelp.bernina.com/en/MainHelp/PART_Digitizing/input_methods/input_methods-7.htm)
- [V] Embird connections: hidden under objects sewn later; routed 2–3 mm inside the boundary, or through the centre for small objects; *Smart Connection* follows centre line or contour. — [Embird: Connection](https://www.embird.net/machine-embroidery-tutorials/studio-next/connection.htm)
- [V] Ink/Stitch Auto-route satin, as coded: every satin is diced into 1 mm pieces to make a graph; missing links are added as jumps between nearest points (minimum total jump length); the route is the shortest path from start to end plus depth-first side trips that retrace each branch; "If a satin section appears twice in the path, we'll sew the first occurrence as running stitch. It will later be covered by the satin stitch" — the run goes along the centre line; a jump is trimmed only if more than 1 mm of it lies outside both shapes; centre-walk repeats are forced even where needed; default start is the left-most point and end the right-most; satins may be cut where the route needs it. — `/home/user/inkstitch/inkstitch/lib/stitches/auto_satin.py`, `/home/user/inkstitch/inkstitch/lib/stitches/utils/autoroute.py`; [Ink/Stitch: Satin tools](https://inkstitch.org/docs/satin-tools/)
- [V] Ink/Stitch centre-walk underlay repeats: "Odd number: stitches will end at the end of the path. Even number: stitching will return to the start of the path. Odd numbers of repeats will reverse the stitch direction of the satin column, causing it to start and end at the same position." — [Ink/Stitch: Satin Column](https://inkstitch.org/docs/stitches/satin-column/)
- [V] Ink/Stitch font tutorial: keep tie stitches away from column tips "as that's where they are most visible"; avoid jumps inside a letter. — [Ink/Stitch: Font creation](https://inkstitch.org/tutorials/font-creation/)
- [V] Embrilliance: denser underlay with a lighter top is an accepted trade; edge-run inset about half a needle width. — [Embrilliance: Satin column objects](https://embrilliance.com/Help/Platform%20Mac%201170/satincolumnobjects.htm)

### Inferences
- [?] Ink/Stitch sews each column's underlay immediately before that column's cover. To approximate "underlay for the whole group first", generate one separate running-stitch path along the skeleton of the whole network (doubling back on branches), sewn before any satin, and disable centre-walk underlay on the pieces; keep contour/zigzag underlay per piece where width requires.
- [?] Because Auto-route cuts satins and adds nothing at joins, the generator must add the underlaps itself *before* auto-routing and must run it with preserve order on, otherwise the through stroke may be sewn before the stopping strokes.
- [?] Group-wide underlay is safe only for small groups; Wilcom's registration warning suggests splitting very large outline networks (say over 80–100 mm across) into sub-networks, each with its own underlay-then-cover pass. The size figure is mine.

### Gaps
- No source gives the size at which "underlay by shape" starts causing registration trouble.
- Whether professionals put underlay under the buried underlap end of a stopping stroke is not stated (Wilcom's negative underlay margin suggests yes).

---

## 9. Software behaviour as encoded craft knowledge

### Takeaway
The tools show the same decisions as the manuals: corners are classified by angle and rebuilt as cap / mitre / lap; curves get short stitches below a spacing threshold; long stitches are split at about 7 mm; groups of touching pieces are branched with shared underlay and preserved layering; font converters cut glyphs into strokes and add different overlaps at T and O junctions. Ink/Stitch provides the low-level operations (cut, route, convert) but leaves corner handling, overlaps and layering order to whoever prepares the paths.

### Cited Findings
| Tool | What it does | Defaults / thresholds | Source |
|---|---|---|---|
| Wilcom Smart Corners | Cap, Mitre, Lap, Rounded | cap < 20°; mitre < 45° (example 75°/45°); lap < 110°; cap → mitre when cap stitches exceed max length | [V] [quality-11](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-11.htm) |
| Wilcom Fractional Spacing | moves spacing reference from outside edge inward | 0.33 less bunching; 0.66 no inside bunching, may not cover | [V] [quality-14](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-14.htm) |
| Wilcom Stitch Shortening | short stitches when spacing < % of nominal | up to 5 consecutive; jagged / random | [V] [quality-15](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-15.htm) |
| Wilcom Auto Split / Auto Jump | splits or jumps long satin stitches | 7.00 mm keeps the satin look | [V] [quality-17](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-17.htm) |
| Wilcom Branching / Closest Join | resequences touching objects, single entry/exit, shared underlay, drawn order kept | underlay first for whole group | [V] [connectors-20](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/connectors/connectors-20.htm), [connectors-23](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/connectors/connectors-23.htm) |
| Wilcom font converter | cuts glyphs into strokes; Match Ends, Break Angle, Separate Serifs, Create Overlaps (T / O junctions) | serifs separated above 0.8 mm; overlap defaults not printed | [V] [custom_fonts-5](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Management/custom_fonts/custom_fonts-5.htm) |
| Wilcom Remove Overlaps / Flatten-Divide | cuts under layers, keeps margin | cutter spacing ≤ 1.00 mm; default overlap 0.50 mm | [V] [quality-2](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-2.htm), [reshape-19](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Modifying/reshape/reshape-19.htm) |
| Bernina Automatic Corners, Satin Special, Branching, Block | same engine family as Wilcom | curve / mitre / cap | [V] [quality-9](https://softwarehelp.bernina.com/en/MainHelp/PART_Digitizing/quality/quality-9.htm), [stitches-14](https://softwarehelp.bernina.com/en/MainHelp/PART_Digitizing/stitches/stitches-14.htm), [connectors-12](https://softwarehelp.bernina.com/en/MainHelp/PART_Digitizing/connectors/connectors-12.htm) |
| Embird Column / Auto-Column | auto corners (split or fold), auto shortening, auto underlay choice, gap at column start and end "to prevent stitches from bulging" | satin max 10–12 mm | [V] [objects](https://www.embird.net/machine-embroidery-tutorials/studio-next/objects.htm), [par_cmn](https://www.embird.net/studio/manual/3125par_cmn.htm) |
| Embrilliance branching | joins underlay, keeps digitizing order, breaks X/k strokes itself | objects must touch | [V] [branching](https://embrilliance.com/Help/Platform%20Mac%201169/branchinglevel3.htm), [automatic branch](https://embrilliance.com/Help/Platform%20Mac%201169/automaticbranch.htm) |

Ink/Stitch tools (all [V], from the docs page [Satin tools](https://inkstitch.org/docs/satin-tools/) and the code under `/home/user/inkstitch/inkstitch/lib/`):
- **Cut satin column** (`extensions/cut_satin.py`, `elements/satin_column/satin_column.py` `split()`): cuts at the stitch pair nearest the cut point or cut line; both halves keep parameters and rungs; pieces shorter than the stitch spacing are dropped.
- **Auto-route satin** (`stitches/auto_satin.py`): see section 8; options *preserve order*, *trim jump stitches*, *keep originals*; removes live path effects; adds no overlap.
- **Stroke to satin** (`elements/utils/stroke_to_satin.py`): rails are offsets at ± half the stroke width with the SVG line-join; a self-intersecting path is halved recursively (depth limit 20); rungs are kept away from sharp corners, at least 2 mm apart, drawn 1.2 × the width; no corner treatment.
- **Fill to satin** (`extensions/fill_to_satin.py`): needs user-drawn rungs; bridges decide which arms join at an intersection; *start/end at rung* drops the open end sections — "you want your satin to cut short as it pushes out towards the ends"; options for pull compensation and the three underlays.
- **Zigzag line to satin** (`extensions/zigzag_line_to_satin.py`): square / sawtooth / zigzag patterns, smoothing, optional rung reduction.
- **Convert satin to stroke** (`extensions/satin_to_stroke.py`): replaces a satin by its centre line (simplified at 0.05) as a dashed running stitch; option to keep the satin — the direct way to turn a too-thin column into a run.
- **Flip satin rails** (`extensions/flip.py`): swaps the two rails, which changes the side the column starts on.
- **Parameters** (`elements/satin_column/satin_column.py`): method satin / E-stitch / S-stitch / zigzag; spacing 0.4 mm; short-stitch inset 15 %, distance 0.25 mm; split method default / simple / staggered when a maximum stitch length is set; reverse rails automatic; swap rails; start and end at nearest point on; pull compensation (two values allowed); **push compensation** — "shortens the column… at start and/or end", two values allowed, "Negative values lead to the opposite effect".
- **Push compensation as an underlap tool** (`elements/satin_column/compensation.py`): a negative value *extends* the rail's first or last segment in a straight line by that amount; a positive value trims it; no change if the trims would leave less than 0.5 px of rail.
- **Lettering** (`lettering/font.py`): glyphs are auto-routed with preserve order on and trims off.
- **Validation** (`elements/satin_column/validation_models.py`): warns below the minimum satin width; recommends at least 3 rungs.

### Inferences
- [?] The junction underlap can be produced in Ink/Stitch without redrawing rails: give the stopping column a negative push compensation at its junction end (straight-line extension), positive at a free tip. This only extends straight, so on a curved approach extend the rails geometrically instead.
- [?] Ink/Stitch has no Smart-Corners equivalent, so corner classification (section 2) must happen in the generator, before columns are written.

### Gaps
- Hatch pages for Break Apart / Reshape / Branching were not read; Pulse (Steil vs Complex Fill) not found; Wilcom blog "faux chenille" (satin border with Shortening, Fractional Spacing, Mitre and Cap all on) is [S] only — the page returned no readable text.

---

## 10. Typical faults and their stated fixes

### Takeaway
Nearly every fault at a complex satin shape is one of four things: a gap (too little overlap or pull compensation), a lump (too many layers or a turned acute corner), a distorted end (push not allowed for, point too thin), or visible travel (connector not covered). Each has a named fix in the manuals.

### Cited Findings
| Fault | Stated cause | Stated fix | Source |
|---|---|---|---|
| Gap where one column meets another at a right angle | first column has parted the fabric | extend the later column a few stitch points over the earlier; optional underlay piece at the earlier column's angle | [V] [Embrilliance joining](https://embrilliance.com/Help/Platform%20Mac%201170/satincolumnjoininglevel2.htm) |
| Gap or visible seam between touching strokes | butt join, registration | minimal intersection instead of butt; underlap ≤ ⅓ width | [V] [Embrilliance automatic branch](https://embrilliance.com/Help/Platform%20Mac%201169/automaticbranch.htm); [Wilcom lettering_custom-10](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Lettering/lettering_custom/lettering_custom-10.htm) |
| Thread build-up, thread breaks at a junction | more than two strokes stacked | break one stroke in two; limit to two layers | [V] [Wilcom lettering_custom-10](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Lettering/lettering_custom/lettering_custom-10.htm) |
| Loft (raised lump) at joins of enlarged letters | underlap grows with scale | keep overlap minimal; rework for large sizes | [V] [Embrilliance automatic branch](https://embrilliance.com/Help/Platform%20Mac%201169/automaticbranch.htm) |
| Hard spot, damaged fabric or needle at a sharp corner | bunching of stitches | cap / mitre / lap by angle | [V] [Wilcom quality-8](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-8.htm) |
| Long stitches and high density at an acute turn | column simply turned around | overlap two pieces, or cap + kiss | [V] [Embrilliance font tips](https://embrilliance.com/Help/Platform%20Win%201169/digitizingtipsforfontcreation.htm) |
| Knots, needle breaks at a "parallel to point" join | stitches converge on one point | parallel with underlap instead | [V] [Embrilliance font tips](https://embrilliance.com/Help/Platform%20Win%201169/digitizingtipsforfontcreation.htm) |
| Long and short stitches side by side at a cap | cap too long | max cap stitch length → falls back to mitre; narrow the cap to ~7 mm | [V] [Wilcom quality-11](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-11.htm); [Embrilliance font tips](https://embrilliance.com/Help/Platform%20Win%201169/digitizingtipsforfontcreation.htm) |
| Thread breaks on the inside of a curve | spacing held at outside edge | stitch shortening + fractional spacing | [V] [Wilcom quality-13](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-13.htm) |
| Loose, snagging stitches in a wide part | stitch too long | Auto Split at 7 mm / Satin Special; fill beyond ~10–12 mm | [V] [Wilcom quality-17](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-17.htm); [Embird objects](https://www.embird.net/machine-embroidery-tutorials/studio-next/objects.htm) |
| Stressed, hole-making point at a taper | stitches under ~1 mm | clip the point so the last stitch is ≥ 1–1.5 mm; chisel (angle the stitches into the point) | [V] [Embrilliance joining](https://embrilliance.com/Help/Platform%20Mac%201170/satincolumnjoininglevel2.htm) |
| Column end bulges past the artwork | push along the column | stop short: Ink/Stitch push compensation / "start-end at rung"; Embird leaves a small gap at column start and end | [V] [Ink/Stitch push-pull tutorial](https://inkstitch.org/tutorials/push-pull-compensation/); [Ink/Stitch satin tools](https://inkstitch.org/docs/satin-tools/); [Embird objects](https://www.embird.net/machine-embroidery-tutorials/studio-next/objects.htm) |
| Narrow satin misses its neighbour | narrow columns register worse | widen and overlap | [V] [Embrilliance joining](https://embrilliance.com/Help/Platform%20Mac%201170/satincolumnjoininglevel2.htm) |
| Travel run visible on top of satin; gaps after branching; layering lost | branching engine faults (fixed in ES 2025) | travel under cover, preserve order | [V] [Wilcom ES 2025 release notes](https://docs.wilcom.com/embroiderystudio/27/en/OnlineHelp/Release/rn-27-notes/rn-27-notes-21.htm) |
| Wrong stroke on top after auto-routing | routing reordered columns | Auto-route with preserve order | [V] [Ink/Stitch routing tutorial](https://inkstitch.org/tutorials/routing/) |
| Gap at an intersection after Fill to Satin | intersection not bridged | draw a bridge | [V] [Ink/Stitch satin tools](https://inkstitch.org/docs/satin-tools/) |
| Visible tie knots | ties at column tips | move ties off the tips (end-position command) | [V] [Ink/Stitch font creation](https://inkstitch.org/tutorials/font-creation/) |
| One edge of a border gaps, the other overlaps | side on fabric pulls more than side on fill | double-sided pull compensation | [V] [Wilcom stabilizing-17](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/stabilizing/stabilizing-17.htm) |
| Sharp points sew badly at speed | — | slow to 600–700 stitches/min; taper the point to one side | [S] retailer blogs (see existing notes) |

### Inferences
- [?] These faults map onto checks a generator can run on its own output: count layers at every junction (≤ 2), measure underlap depth (≤ ⅓ of the covering width), measure every stitch (1.0–7 mm), check that each stopping stroke precedes its through stroke, and check that no travel run lies outside later cover.

### Gaps
- Fault lists from the trade press (Impressions) and the embroideres forum could not be read; nothing here comes from sew-out photographs or transcripts.

---

## Decision table for complex satin

Included angle θ as defined at the top. "Under" = the piece that stops and is sewn first; "over" = the piece sewn last. Width w in mm.

| Situation | Keep one column | Split and butt | Split and overlap (amount) | Layer | Convert to fill or run | Sewing order | Source + tag |
|---|---|---|---|---|---|---|---|
| **T-junction** (stem ends on a bar) | Bar stays one column | No — a butt join gaps; only acceptable for narrow strokes where pull compensation supplies the overlap | Stem end extended under the bar by ≤ ⅓ of stroke width (½ if thin); "a few stitch points" minimum | Two layers max at the node | Stem < 1 mm wide → run | Stem first, bar last; exit of stem and entry of bar at nearest points | Wilcom lettering_custom-10 [V]; Wilcom custom_fonts-23 [V]; Embrilliance joining [V]; which width the ⅓ refers to [?] |
| **Y-junction** (three arms, none collinear) | The most collinear pair is merged into one column | No | Third arm underlapped ≤ ⅓ width, end cut oblique so stitches catch it; at an acute meeting keep the arm's stitch angle constant | Two layers max | — | Third (acute) arm first, through pair last | Embrilliance joining (k) [V]; Wilcom [V]; choice of through pair [?] |
| **Crossing X** (two strokes ≥ 2 mm) | One stroke whole | — | The other stroke cut into two pieces, each underlapped ≤ ⅓ | Two layers | — | Two cut pieces first, whole stroke last | Wilcom lettering_custom-10 [V]; 2 mm boundary [?] |
| **Crossing X** (both thin) | Both whole | — | — | One crosses over the other | Either may be a run if < 1 mm | Under stroke first | Wilcom lettering_custom-10 [V] |
| **Star** (4+ arms) | One through pair at most | — | All other arms stop and underlap ≤ ⅓ | Two layers max — never all arms stacked | Tiny centre: arms as runs meeting under a small satin dot | Stopping arms first, through pair last | Wilcom "not more than two strokes" [V]; construction [?] |
| **Corner θ ≥ 135°** | Yes — turn, stitches fan | — | — | — | — | — | Embrilliance cornering [V]; 135° figure [?] |
| **Corner 110° ≤ θ < 135°** | Yes, with short stitches on the inside | — | — | — | — | — | Wilcom lap threshold 110° [V]; band [?] |
| **Corner 60° ≤ θ < 110°** | No | Mitre: two pieces meeting on the bisector, overlap in the centre of a row or two | or Lap (one piece over the other) for a flat look | — | — | Either piece first; for a lap the lower first | Embrilliance "mitre at 90°" [V]; Wilcom lap < 110° [V]; lower bound [?] |
| **Corner 20° ≤ θ < 60°** | No | Cap + two legs that "kiss" the cap | or overlap two straight-ended pieces (stitch length stays = width) | Two layers at the tip | — | Overlap: acute piece first. Cap: entry leg, cap (over entry by "barely a stitch"), exit leg snug | Embrilliance font tips and cornering [V]; Wilcom mitre < 45°, tip 75°/45° [V] — sources disagree on mitre here |
| **Corner θ < 20°** | No | Cap (fewest stitches); cap stitch ≤ ~7 mm else mitre; or blunt the tip | — | — | Tip narrower than 1–1.5 mm clipped | As above | Wilcom quality-10/-11 [V]; 7 mm [?] from Embrilliance example |
| **Swelling stroke** (bulge ≤ 7 mm) | Yes | — | — | — | — | — | Wilcom stitches-7 [V]; Embrilliance 7–9 mm [V] |
| **Swelling stroke** (bulge 7 to 10–12 mm) | Yes, with split stitches (max stitch 7 mm, staggered) | — | — | — | — | — | Wilcom Split satin stitches (quality-17) [V]; Ink/Stitch params [V] |
| **Swelling stroke** (bulge > 10–12 mm) | No | — | Tails stay satin, underlapped into the bulge | Tails over the fill edge | Bulge → fill | Fill first, satin tails after | Wilcom "continuous add" [V]; Embird 10–12 mm [V]; order [?] |
| **Taper to a point** | Yes | — | — | — | Below 1 mm width continue as a run, or stop | End the column where width = 1–1.5 mm; angle stitches into the point; shorten end for push | Embrilliance joining [V]; Ink/Stitch push comp [V]; run continuation [?] |
| **Tight curve** (R > ~2·w) | Yes, rungs every quarter turn | — | — | — | — | — | Embrilliance input [V]; ratio [?] |
| **Tight curve** (0.5·w < R ≤ ~2·w) | Yes, short stitches on (15 %, 0.25 mm; two inset values when very tight) | — | — | — | Wide and curved: split satin rather than fill | — | Wilcom quality-13..16 [V]; Ink/Stitch code [V]; ratios [?] |
| **Hairpin** (R ≤ 0.5·w) | No | — | Break in two and overlap, as for an acute corner | Two layers | — | Inner / acute piece first | Embrilliance cornering [V]; ratio [?] |
| **Fan of strokes** (fingers, barbs, tines) | Each branch its own tapered column; hub its own | No | Each branch base underlapped ≤ ⅓ into the hub | Hub over branch ends | Hub wider than 10–12 mm → fill; branches under 1.5 mm → run | Travel run out along the skeleton, branches tip-to-base, hub last; underlay of the whole group first | Wilcom Branching [V]; Embrilliance branching [V]; order of hub [?] |
| **Wide area** (> 10–12 mm everywhere) | No | — | Optional: two side-by-side columns overlapped | Optional satin border on top | Fill | Fill, then border | Embird [V]; mySewnet [S] |
| **Satin on fill** (outline over colour areas) | Outline rules above unchanged | — | Fill extended under the satin (0.5 mm verified default; 30–40 % of satin width from blogs) | Satin over fill | — | All fills first, outline network last; lower pull value on the side lying on fill | Wilcom reshape-19, stabilizing-17 [V]; 30–40 % [S] |
| **Satin beside fill** (no outline) | — | No | Later object 0.5 mm onto the earlier | — | — | Fill first | Wilcom reshape-19 [V]; order [?] |

---

## Rules that could be automated directly

Each rule: condition → action. Tag shows whether the threshold is sourced. w = local column width (mm); θ = included corner angle; R = centre-line radius.

**Width and stitch type**
1. IF w < 0.3 mm THEN never emit a satin (Ink/Stitch will not sew it as one). [V] Ink/Stitch validation
2. IF w < 1.0 mm THEN emit a running/bean stitch on the centre line. [V] Ink/Stitch "wider than 1 mm"
3. IF 1.0 ≤ w < 1.5 mm THEN satin only if the piece is short and straight; otherwise run. [V] 1.5 mm minimum (Embrilliance, Ink/Stitch); "short and straight" [?]
4. IF 1.5 ≤ w ≤ 7 mm THEN plain satin, spacing 0.4 mm. [V]
5. IF 7 < w ≤ 10 mm THEN satin with maximum stitch length 7 mm, staggered split. [V] Wilcom 7.00 mm; Ink/Stitch split methods
6. IF w > 10–12 mm over a stretch THEN convert that stretch to fill; keep narrower neighbours as satin underlapped into it. [V] Embird / Ink/Stitch limits; cut construction [?]
7. IF a region's width varies but stays inside 1.5–10 mm THEN keep one column (do not split for width alone). [V] Bernina "satin fill if width varies"

**Junctions**
8. IF a skeleton node has 3+ arms THEN choose one through pair (smallest direction change; tie → widest) and merge it into one column. [?]
9. IF an arm stops at a through stroke THEN extend its end under the through stroke by min(⅓ × through width, 1.5 mm), or ½ × width when the through stroke is ≤ 2 mm. [V] ⅓ and ½ (Wilcom); 1.5 mm cap and 2 mm boundary [?]
10. IF both strokes at a join are ≤ ~1.5 mm wide THEN add no extension; rely on pull compensation. [V] Wilcom script fonts; 1.5 mm figure [?]
11. IF the computed extension is under one stitch spacing (0.4 mm) THEN use 0.4 mm ("a few stitch points"). [V] Embrilliance wording; number [?]
12. NEVER extend the through stroke at a junction; never extend all arms (replaces the 0.8 × width rule). [?] from the two-layer limit [V]
13. IF more than two columns would cover any point THEN cut the lowest one back until at most two overlap. [V] Wilcom two-stroke limit
14. IF two strokes cross and both are ≥ 2 mm THEN cut one into two stopping pieces; IF both are thinner THEN let one cross whole. [V] Wilcom; 2 mm [?]
15. Cut the buried end of a stopping stroke oblique to the covering stroke's stitch direction (15–30°) so several cover stitches cross it. [V] Wilcom "angle the ends"; degrees [?]
16. IF an arm meets the through stroke at θ < 60° THEN do not turn its stitches into the join; keep its stitch angle constant and overlap. [V] Embrilliance (k); 60° [?]
17. Sewing order at every junction: stopping strokes first, through stroke last; at an acute join the acute piece first. [V] Embrilliance; Wilcom stroke order
18. IF the join is wide (through width > 5 mm) THEN add a small satin underlay bar under the join at the first stroke's angle. [S] mySewnet; [V] Embrilliance optional underlay; 5 mm [?]

**Corners**
19. IF θ ≥ 135° THEN one column, add a rung on the bisector. [?]
20. IF 110° ≤ θ < 135° THEN one column with short stitches on. [V] lap threshold 110° (Wilcom); band [?]
21. IF 60° ≤ θ < 110° THEN mitre: two columns sharing an end rung on the bisector, overlapping by one stitch row. [V] Embrilliance 90°; overlap rows Wilcom; band edges [?]
22. IF 20° ≤ θ < 60° THEN two straight-ended columns overlapped (first one runs to the outer tip), or cap + kissing legs when direction-independence matters. [V] Embrilliance; Wilcom would mitre below 45° — tunable
23. IF θ < 20° THEN cap; IF cap stitch length > 7 mm THEN mitre instead or blunt the tip. [V] Wilcom 20° and fallback; 7 mm [?]
24. Cap construction: cap overlaps the entry leg by one stitch; exit leg starts snug against the cap with no overlap. [V] Embrilliance
25. Use one corner treatment consistently for all similar corners in a design. [V] Embrilliance (M, N, W, V)

**Curves**
26. Place a rung at each end, at each curvature peak and at every 90° of accumulated turn; aim rungs at the centre of curvature. [V] Embrilliance quarter-circle; peaks [?]
27. IF inner-rail spacing would fall below 0.25 mm (R < ~2.2·w at 0.4 mm spacing) THEN set short-stitch inset 15 %; IF R < w THEN use two values ("15 30"). [V] Ink/Stitch defaults; ratios [?]
28. IF R ≤ 0.5·w THEN split at the apex and treat as a corner (rule 22). [V] Embrilliance "too tight to turn"; ratio [?]
29. IF an area is both wide (> 7 mm) and curved THEN prefer split satin to fill. [V] Wilcom Auto Split

**Ends and tapers**
30. IF a column tapers THEN end it where w = 1.0–1.5 mm; do not sew stitches shorter than 1 mm. [V] Embrilliance
31. At a free end apply positive push compensation (start with 0.2–0.4 mm) so the end stops short. [V] Ink/Stitch parameter and Embird gap; amount [S]/[?]
32. At a junction end apply the underlap as a negative push compensation (straight approach) or by extending the rails (curved approach). [V] Ink/Stitch `compensation.py`; usage [?]
33. Keep tie-in/tie-off away from column tips; put them inside a junction or inside corner. [V] Ink/Stitch font tutorial; Embrilliance
34. For short slanted strokes (K, X, Y arms) make the end rung parallel to the stroke end rather than perpendicular to the stroke. [V] Wilcom Match Ends

**Underlay and travel**
35. Underlay by width: 1–2 mm centre-walk; 2–3.5 mm contour (inset 0.4–0.6 mm); > 4 mm zigzag + contour. [V] Ink/Stitch underlay tutorial; Wilcom 2–3 mm centre run
36. IF a group of pieces touch THEN sew the group's underlay first, then all cover stitching. [V] Wilcom connectors-23; Embrilliance
37. Travel between pieces as a centre-line run under satin that will be sewn later; never across finished satin. [V] Ink/Stitch auto-route; Wilcom ES 2025 fix
38. IF a travel leaves the shapes by more than 1 mm THEN trim (jump) instead of run. [V] Ink/Stitch `should_trim`
39. An exposed connecting stitch across an "over" column is acceptable only under 3 mm and laid at the satin's angle. [V] Embrilliance
40. Route connectors 2–3 mm inside the boundary of the object that will cover them, or through its centre if small. [V] Embird
41. Choose each column's exit and the next column's entry as nearest points; use centre-walk repeat parity (odd = column starts and ends at the same position; even = it ends at the far end) to return or to move on. [V] Wilcom Closest Join; Ink/Stitch Satin Column docs
42. Run Auto-route satin with preserve order on, after underlaps are added. [V] Ink/Stitch routing tutorial and `lettering/font.py`; "after" [?]
43. IF an outline network is very large THEN split it into sub-networks, each underlay-then-cover. [V] Wilcom registration warning; size threshold [?]

**Satin with fill**
44. Sew fills before satins that border them; grow each fill under the satin by ≥ 0.5 mm (up to the satin's centre line), never past its far edge. [V] 0.50 mm default (Wilcom); centre-line limit [?]; 30–40 % [S]
45. Pull compensation per side: 0.2 mm on woven, 0.35 mm on T-shirt knit, 0.4 mm on fleece for a side on bare fabric; a lower value on a side lying on fill. [V] Wilcom stabilizing-17; "lower" amount not given
46. Do not cut the under layer beneath a satin narrower than ~1.5 mm; leave it whole. [V] "narrow sections are not removed" (Wilcom/Bernina); 1.5 mm [?]

**Self-checks on the output**
47. Reject output where any point is covered by three or more satin columns. [V] Wilcom
48. Reject output where any stopping stroke is sequenced after its through stroke. [V] order rules above
49. Reject output with any satin stitch shorter than 1.0 mm or longer than 7 mm without split stitches. [V] limits above
50. Flag any junction whose arms merely touch (zero underlap) unless both are ≤ 1.5 mm wide. [V] Embrilliance "do not perfectly butt-join"; exception Wilcom
