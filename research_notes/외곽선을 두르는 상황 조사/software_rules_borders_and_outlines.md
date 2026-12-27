# How embroidery software decides and builds outlines / borders around filled shapes

Full version, 2026-12-27. It covers what the software makers wrote themselves: help sites, manuals, official blogs, program source. One patch article by a digitizer in section 6 is the exception. It builds on three earlier notes and does not repeat them: `자수 펀칭 판단 규칙집/primary_pages_verified.md`, `자수 펀칭 판단 규칙집/europe_and_vendor_manuals.md` and `코멘트 근거 확인/base_fill_and_outline.md` (Q4, Q5).

How each fact was read, shown by the tag after the link:
- **[live]** the page was downloaded on 2026-12-27 and the quote was found in it.
- **[saved]** a saved copy from an earlier, interrupted run was re-read, but not compared with the live page.
- **[pdf p.N]** official PDF manual. N is the page of the PDF file, not the printed page number.
- **[picture]** read off a screenshot on the maker's page. It shows one example and need not be the factory default.
- **[source]** read in the program's source code.
- **[search]** seen only in a web-search summary, because the page could not be opened from here. Weak.

After writing, every quotation was searched for by script in the cited page, PDF page or saved copy. All were found.

## 1. Auto-digitizing: what makes a region an outline or a fill, and is a border added by default?

### Takeaway
- **No package adds a border around fills by default.** In every package that could be read it is an option or a separate tool. Evidence: strong.
- **The criterion is the colour or the user's choice, not the shape.** Wilcom and BERNINA sort whole image colours into fill, detail or omit. The others leave the choice to the user, except that Hatch also has an automatic mode whose criterion is not explained on the pages read. Thickness matters only inside a colour that is classed as detail. Evidence: strong.
- **When outlines are requested in an automatic mode (Wilcom, BERNINA), they go round every colour block.** The other tools outline the objects the user selects. No package read here offers a border only where the drawn line runs into a dark area. Evidence: strong for what the options do.
- **Our exact case is named once.** BERNINA describes one colour that is both fill and detail, and tells the user to recolour it or leave it out. The software does not split it. Evidence: one official source.

| Package | Line or fill is decided by | Border around fills |
|---|---|---|
| Wilcom EmbroideryStudio 2026 | image colour (automatic guess, user can change it) | only if "Outlines" or "Border" is chosen |
| BERNINA V9 | image colour, then line thickness | only if ticked; both boxes are empty in the maker's picture |
| Hatch | the click tool the user takes; the automatic mode's criterion is not explained | separate tool, Click-to-Outline |
| Brother PE-Design | line and region are set separately for each shape | user sets it; start-up state not stated |
| Embird Studio NEXT | the style the user picks in the Trace tool | separate tool, Auto Outliner |
| Embrilliance StitchArtist | user; one stitch type per object | a second object, made by copy and paste |
| Ink/Stitch | fill and stroke of the SVG object | sewn only if the object has a stroke |
| Janome, Pulse/Tajima, Melco, Floriani, Chroma, SewArt | no official text could be read | not found |

### Cited Findings

**Wilcom EmbroideryStudio 2026, Smart Design**
- Sorting is per image colour: "EmbroideryStudio will attempt to classify image colors as fills or details and sequence them accordingly." ([Smart Design](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Automatic/automatic/automatic-10.htm)) [live]
- The one-click version "automatically determines colors to treat as fills or outlines, or omit altogether". ([Instant Smart Design](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Automatic/automatic/automatic-9.htm)) [live]
- Option Details: "Handle details as Satin, Column C, or Double Run." ([Smart Design](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Automatic/automatic/automatic-10.htm)) [live]
- Option Outlines: "Add outlines to all detected color blocks." These are run stitches, which can be changed later: "Even convert run outlines to satin borders." ([Smart Design](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Automatic/automatic/automatic-10.htm)) [live]
- Option Border: "Add a satin border to the entire design." ([Smart Design](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Automatic/automatic/automatic-10.htm)) [live] In the example it is a rectangular satin frame around everything. [picture `SmartDesignAddBorder.png`]
- "If your artwork already includes outlines as part of the image, omit the outline color first." ([Smart Design](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Automatic/automatic/automatic-10.htm)) [live]
- The maker's own example is close to our case: a runner with a black outline plus solid black swirls. All colours including black are set to Fill, and the black swirls get no border of their own. With black left out and Outlines on, the swirls become hollow run outlines. ([Smart Design](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Automatic/automatic/automatic-10.htm)) [picture `automatic00063.png`, `SmartDesignAddBorder.png`, `SmartDesignAddOutlines.png`]
- For single shapes there are separate click tools, for example Turning Satin "to fill narrow column shapes". The page describes no border for the fill tools. ([Auto-digitize individual shapes](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Automatic/automatic/automatic-11.htm)) [live]

**BERNINA V9, auto-digitizing**
- "Image colors are automatically classified as fills or details, or omitted altogether." ([Auto-digitizing](https://softwarehelp.bernina.com/en/MainHelp/PART_Automatic/automatic/automatic-6.htm)) [live] In the pictured dialog the Outlines and Border boxes are both empty. [picture `AutoDigitizeEmbroidery.png`]
- "A detail may be a centerline, a border, or a small area of the design you want stitched last." ([Details](https://softwarehelp.bernina.com/en/MainHelp/PART_Automatic/automatic/automatic-7.htm)) [live]
- One colour with two roles: "If an image color is both a fill and a detail, you can either recolor the fill color in a graphics package, or omit it for later editing." ([Details](https://softwarehelp.bernina.com/en/MainHelp/PART_Automatic/automatic/automatic-7.htm)) [live]
- Thickness decides inside a detail colour. Centerline is for thin lines, Satin Line for "thicker lines of constant width", Satin Fill for "thicker lines or small shapes of varying width". ([Details](https://softwarehelp.bernina.com/en/MainHelp/PART_Automatic/automatic/automatic-7.htm)) [live]
- "…if the width of the shape varies, the software will automatically apply satin fill even if satin line is selected." ([Details](https://softwarehelp.bernina.com/en/MainHelp/PART_Automatic/automatic/automatic-7.htm)) [live]
- "If the image already contains outlines, the use of Outlines will result in double outlines." ([Details](https://softwarehelp.bernina.com/en/MainHelp/PART_Automatic/automatic/automatic-7.htm)) [live]
- Magic Wand: "left-click for fills and right-click for outlines". ([Magic Wand](https://softwarehelp.bernina.com/en/MainHelp/PART_Automatic/automatic/automatic-8.htm)) [live]

**Hatch (Wilcom)**
- It has two automatic modes. The maker only says that Hatch "automatically detects colors, shapes, and stitch sequence", not how it separates lines from fills or whether it adds borders. ([feature page](https://hatchembroidery.com/products/hatch-embroidery/features/auto-digitizing)) [live]
- Click-to-Outline "creates a satin stitch or running stitch outline around both the inside and outline edge of a selected shape or object". ([Hatch blog](https://hatchembroidery.com/resources/blog/feature-focus-hatch-auto-digitizing-tools)) [live]
- Two other Hatch pages speak of run stitching only. ([feature page](https://hatchembroidery.com/products/hatch-embroidery/features/auto-digitizing), [blog](https://hatchembroidery.com/resources/blog/click-to-create-beautiful-designs)) [live]

**Brother PE-Design**
- Every shape has a "Line sew type" and a "Region sew type" selector. Either can be turned off with [Not Sewn (Line)] or [Not Sewn (Region)]. ([PE-Design 11 manual](https://download.brother.com/welcome/doch101410/ped11_im02en.pdf)) [pdf p.58, 76]
- "Patterns with an outline and an inside region can be assigned two different thread colors and sew types." ([PE-Design 6 manual](https://download.brother.com/welcome/doch000007/pedv6ug01en.pdf)) [pdf p.176]
- Auto Punch makes lines only where the user clicks "the areas to be converted to lines". A border comes from the picture's mask only if [Add mask outline] is ticked: "If this check box is selected, line data is created from the mask outline." ([PE-Design 11 manual](https://download.brother.com/welcome/doch101410/ped11_im02en.pdf)) [pdf p.146]
- When stitches are converted into shapes the result has no border: "Line sewing in the created outline patterns is set to [Not Sewn (Line)], and region sewing is set to [Fill Stitch]." ([PE-Design 11 manual](https://download.brother.com/welcome/doch101410/ped11_im02en.pdf)) [pdf p.87]
- Design Center turns line art into outlines. The user picks the outline colours. With [Thinning Process] off, lines follow "the border of the outlines"; with it on, they run "along the center of the outlines". At the setting [Much], "even very thick black lines will be replaced with a line along the center." ([PE-Design 11 manual](https://download.brother.com/welcome/doch101410/ped11_im02en.pdf)) [pdf p.245–246, 260]

**Embird Studio NEXT**
- Trace tool: the user picks the style (outline, column, fill and others) before clicking. No automatic border is described. ([Trace tool](https://www.embird.net/machine-embroidery-tutorials/studio-next/tracetool.htm)) [live]
- Auto Outliner is a separate command that makes run outlines for selected objects. ([Auto Outliner](https://www.embird.net/machine-embroidery-tutorials/studio-next/autooutline.htm)) [live]

**Embrilliance StitchArtist**
- Correction to our starting assumption: one object carries one stitch type, not a fill plus a border. "Objects have one stitch type… you could copy and paste an object and change its stitch type, thus having a 'Fill' and a 'Satin Border' around it." ([Embrilliance manual](https://embrilliance.com/emb_downloads/pdf/1180/EmbrilliancePlatformWin1180.pdf)) [pdf p.158]
- It has no auto-digitizing: "It will not attempt to 'convert an image' into embroidery". ([StitchArtist](https://embrilliance.com/Help/Platform%20Win%201148/productstitchartist.htm)) [live]
- Magic Wand: "a wand for filled areas, and a wand for lines". The user chooses. ([Embrilliance manual](https://embrilliance.com/emb_downloads/pdf/1180/EmbrilliancePlatformWin1180.pdf)) [pdf p.174]

**Ink/Stitch**
- One SVG object with both fill and stroke becomes two embroidery elements, fill first and stroke on top. A parameter `stroke_first` reverses the order. ([Ink/Stitch repository](https://github.com/inkstitch/inkstitch), `lib/elements/utils/nodes.py` lines 48–58, commit 17704fb) [source]
- A stroke becomes satin only if the user marks it as satin and it is wider than a minimum, 1 mm by default. Otherwise it "will be treated as a running stitch". ([Preferences](https://inkstitch.org/docs/preferences/) [live]; default in `lib/utils/settings.py` [source])

**Seen only in search summaries**
- mySewnet / Premier+: the ExpressDesign Assistant turns satin into a Satin Area or a Satin Line, not into columns. ([mySewnet help](https://softwarehelp.mysewnet.com/MSM/100/Digitizing/Topics/Objects_Created_in_the_ExpressDesign_Assistant.htm)) [search]

### Inferences
- There is no maker's rule to copy for continuing the outline along the edge of a dark area. The documented normal case for a solid dark area is a plain fill without a border. Continuing the line is our own design choice and needs other evidence, such as sewn samples or digitizer advice.
- The makers leave the split of one dark colour into line and area to the user. Our program has to do that split itself, by local thickness. The idea is documented (BERNINA's three detail styles, Brother's thinning slider), but no maker gives a limit in millimetres.
- Outlining everything is the wrong option for artwork that already has drawn outlines, because both Wilcom and BERNINA warn about it. For our artwork the only open question is whether an existing line continues.
- The Wilcom, Hatch and BERNINA texts are so alike that they count as one voice, not three. Brother, Embird, Embrilliance and Ink/Stitch are independent of them and point the same way.

### Gaps
- Hatch's automatic mode: the user guide that would explain it is on help.hatchembroidery.com, which cannot be opened from here.
- Janome, Pulse/Tajima, Melco DesignShop, Floriani and Chroma: no official text could be read. SewArt: only third-party guides, which contradict each other.
- Hosts that could not be opened: pulsemicro.com, melco-service.com, janome.com, help.hatchembroidery.com (known before), and softwarehelp.mysewnet.com, sites.tuni.fi, ignitiondrawing.com, mrxstitch.com (blocked by this session's network settings). No detour was tried.
- The Brother manuals (PE-Design 6 and 11) were searched for the start-up state of line sewing on a newly drawn shape. No statement was found.

## 2. Construction numbers: width, overlap, sequence, underlay

### Takeaway
- **Width:** 3.0 mm is the number that returns for satin borders. Brother's ordinary zigzag line starts at 2.0 mm (PE-Design 6). Evidence: some, because only two of these are defaults stated in text; the rest are dialog examples.
- **Lower limit:** 1 mm, better 1.5 mm. Evidence: some (Embrilliance and Ink/Stitch agree).
- **Position:** the border is centred on the edge by default and can be moved in or out. Evidence: strong for Wilcom and BERNINA. Embrilliance's patch edge is an exception: it lies inside the shape.
- **Sequence:** fill first; the border straight after its own fill, or with the details at the end. Evidence: strong.
- **How far the fill should run under its border, as a stated number:** not found. The centring implies half the border width.
- **Special underlay for a border that lies on a fill:** not found.

### Cited Findings

**Width**
- Wilcom Add Borders: "Select a border and adjust Border Width as required. The default is 3.00 mm." ([Add borders](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Modifying/productivity/productivity-3.htm)) [live]
- Wilcom Column C is the tool "to digitize columns and borders of fixed width". ([Column C](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/input/input-14.htm)) [live] Its width field shows 0.118 in, which is 3.0 mm. ([Column C width](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/input/input-16.htm)) [picture]
- BERNINA satin outline: the dialog shows 3.00 mm. ([Satin outline settings](https://softwarehelp.bernina.com/en/MainHelp/PART_Digitizing/stitches/stitches-11.htm)) [picture]
- Brother zigzag line: range 1–10 mm, "Default: 2.0 mm", density default 4.5 lines/mm. ([PE-Design 6 manual](https://download.brother.com/welcome/doch000007/pedv6ug01en.pdf)) [pdf p.99, 180]
- mySewnet satin border: 1–12 mm, default 2 mm, and no underlay below 2 mm. ([mySewnet help](https://softwarehelp.mysewnet.com/MSM/100/Embroidery/Topics/Satin_Border1.htm)) [search]
- Embrilliance: a column "perhaps as wide as 1mm" can be too much stress for the fabric. "A more generous 1.5mm of travel is preferred." ([Embrilliance manual](https://embrilliance.com/emb_downloads/pdf/1180/EmbrilliancePlatformWin1180.pdf)) [pdf p.203]
- Ink/Stitch: "it is recommended to only use satins wider than 1mm" ([Preferences](https://inkstitch.org/docs/preferences/)); for a satin made from a stroke "the value should be larger than 1.5 mm" ([Satin column](https://inkstitch.org/docs/stitches/satin-column/)). [live]

**Position and overlap**
- Wilcom Column C: "By default, stitches are positioned around the center of the digitized line." ([Column C offset](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/input/input-15.htm)) [live]
- Wilcom offsets: 0.00 centres the new object on the original edge, a positive value moves it outside, a negative one inside. ([Offset settings](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Modifying/productivity/productivity-12.htm)) [live]
- BERNINA, on Center or Offset: "This can be important for controlling overlaps when applying a satin border to filled objects." ([Satin outline settings](https://softwarehelp.bernina.com/en/MainHelp/PART_Digitizing/stitches/stitches-11.htm)) [live]
- Embrilliance's patch edge is built inwards from the outline: "the edge of the stitch is the edge of the patch". ([Patch edge objects](https://embrilliance.com/Help/Platform%20Mac%201176/patchedgeobjectslevel3.htm)) [live]
- Embrilliance on why a gap opens: fills and satins draw the fabric in, and the outline gets pushed away. For thin outlines: "place your points slightly inset into the stitches that they surround – perhaps only half a needle-width 3-4 stitch points for your first try." A stitch point is a tenth of a millimetre, so 0.3–0.4 mm. ([Embrilliance manual](https://embrilliance.com/emb_downloads/pdf/1180/EmbrilliancePlatformWin1180.pdf)) [pdf p.266]
- Embrilliance: "narrow satins will not register as well as wider ones against other stitching." ([Embrilliance manual](https://embrilliance.com/emb_downloads/pdf/1180/EmbrilliancePlatformWin1180.pdf)) [pdf p.203]
- Embrilliance on fill plus border: "shape adjustment of the outline will need to happen in all but the most simplistic of designs." ([Embrilliance manual](https://embrilliance.com/emb_downloads/pdf/1180/EmbrilliancePlatformWin1180.pdf)) [pdf p.158]
- Wilcom, when converting vector artwork: tatami fills "will have their auto-fabric pull compensation setting doubled", to reduce gaps between neighbours. ([Convert artwork](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Automatic/automatic/automatic-6.htm)) [live]

**Sequence**
- Wilcom: "Fills should be stitched first, details last." ([Smart Design](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Automatic/automatic/automatic-10.htm)) [live]
- BERNINA: "Fills are always stitched first, details, including borders or small areas, last." ([Auto-digitizing](https://softwarehelp.bernina.com/en/MainHelp/PART_Automatic/automatic/automatic-6.htm)) [live]
- Wilcom, generated outlines: the software "inserts them immediately after in the stitching sequence", that is, after their own object. ([Outlines & Offsets](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Modifying/productivity/productivity-11.htm)) [live]

**Underlay**
- BERNINA: centre-run underlay for narrow columns, "e.g. 2-3 mm wide". ([Underlay](https://softwarehelp.bernina.com/en/MainHelp/PART_Digitizing/quality/quality-5.htm)) [live]
- Embrilliance has one example of a satin border on a filled shape, a free-standing lace heart: the border is moved inwards "so the stitches would sit on the background" and gets "all underlay turned on". ([Embrilliance manual](https://embrilliance.com/emb_downloads/pdf/1180/EmbrilliancePlatformWin1180.pdf)) [pdf p.208]

### Inferences
- With fill and border built on the same edge, the fill reaches half the border width under it: 1.5 mm under a 3.0 mm border, 1.0 mm under a 2.0 mm one.
- A centred border also sticks out by half its width. In our artwork the edge of the dark area is already the outer edge of the drawn line. A continued border should therefore be moved inwards by half its width, or the silhouette grows. It then lies completely on the fill. Embrilliance's patch edge is a documented precedent for building an edge inwards.
- No manual says which width to use when a drawn line continues along an area. Keeping the width of the drawn line is our own simplest choice, with 1.0 mm as the floor and 1.5 mm as the safer minimum.

### Gaps
- No maker gives a number for the overlap of a fill under a satin border.
- No maker says whether a border on top of a fill needs its own underlay or can do with less.

## 3. Corners and points on borders

### Takeaway
- **Corner tools and angle limits are well documented.** Wilcom's stated defaults, once Smart Corners are switched on: cap below 20°, mitre below 45°, lap below 110°. BERNINA's Cut option trims corners of 20° or less. Evidence: strong.
- **The normal setting is no corner treatment:** the stitches simply turn. Evidence: strong.
- **The makers disagree on mitres.** Wilcom uses them for 20–45°, Embrilliance for about 90°.
- **Points:** cut them back so that the satin never gets narrower than about 1–1.5 mm. Evidence: some (one maker states it; Ink/Stitch gives matching minimum widths).
- **Borders around jagged edges:** not found. No maker describes how a border should follow them. For fur, Wilcom documents a different means: roughening the edge of the fill itself. Evidence for that: one official source.

### Cited Findings

**Why it matters**
- Wilcom: sharp corners "may cause stitch bunching which can create hard spots in the embroidery and may damage fabric or needle." ([Corners](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-8.htm)) [live]
- BERNINA: "Where a border narrows, stitches need to be less dense because too many needle penetrations can damage the fabric." ([Satin spacing](https://softwarehelp.bernina.com/en/MainHelp/PART_Digitizing/stitches/stitches-10.htm)) [live]

**Wilcom Smart Corners**
- No corner is "standard Column C corner handling": stitches curve round. ([Corner types](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-9.htm)) [live]
- Mitre: "Use it primarily for corner angles of 20° to 45°." Cap is "suitable for very sharp corners as it generates fewer stitches." ([Apply smart corners](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-10.htm)) [live]
- Defaults as printed: "The default is cap below 20°", "The default is lap below 45°" (printed under Mitre, so "lap" there looks like a slip for "mitre"), "The default is lap below 110°". ([Smart corner settings](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-11.htm)) [live]
- The dialog picture on the same page shows other values: mitre below 75°, cap below 45°, lap below 95°, cap maximum length 8.00 mm. The text says you may want "less than 75° to be mitred but less than 45° to be capped". ([Smart corner settings](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-11.htm)) [picture, live]
- "With scalloped shapes, lap corners will always be applied since the corner angle approaches zero." ([Smart corner settings](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-11.htm)) [live]

**Cutting corners when an outline is generated**
- BERNINA offers Round, Sharp and Cut. Cut: "If the inside angle is 20° or less, the corners are cut." ([Outlines & Offsets](https://softwarehelp.bernina.com/en/MainHelp/PART_Modifying/edit_objects/edit_objects-22.htm)) [live]
- Wilcom: rounded or squared; for a limit, "first select Cut Sharp Corners and set required angle value". ([Outlines & Offsets](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Modifying/productivity/productivity-11.htm)) [live] The pictures compare long spikes, a 20° limit, a 30° limit and rounded. [picture]
- Embird: the Corners parameter "controls how the software rounds or trims the corners" of satin outlines. ([Outline parameters](https://www.embird.net/machine-embroidery-tutorials/studio-next/par_out.htm)) [live]
- Brother: zigzag lines have a Sharp Corners setting with a "Miter limit". ([PE-Design 11 manual](https://download.brother.com/welcome/doch101410/ped11_im02en.pdf)) [pdf p.377]
- Ink/Stitch: a satin made from a stroke follows the SVG corner style. Mitre is the default. If the drawing asks for a mitre join, its mitre limit is used, or 4 if none is given. ([Ink/Stitch repository](https://github.com/inkstitch/inkstitch), `lib/svg/styles.py`) [source]

**Embrilliance**
- "Surprisingly, most of the time, professionals prefer to simply turn corners instead of using more complex corner styles." ([Satin cornering](https://embrilliance.com/Help/Platform%20Mac%201170/satincolumncorneringlevel2.htm)) [live]
- "Mitered corners work well for corner angles at 90 degrees, like a picture frame. Hard turns cause longer miters, which have too many small stitches, and shallow turns do not need mitering." ([Satin cornering](https://embrilliance.com/Help/Platform%20Mac%201170/satincolumncorneringlevel2.htm)) [live]
- Points: because a 1 mm column is already hard on the fabric, "any 'points' in your shape will want to be clipped a bit". Angling the stitches into the point also helps; the manual calls this "chiseling". ([Embrilliance manual](https://embrilliance.com/emb_downloads/pdf/1180/EmbrilliancePlatformWin1180.pdf)) [pdf p.203]
- A satin border can change its width along the line, and its open ends can have "a curved or tapered tip". ([Satin border objects](https://embrilliance.com/Help/Platform%20Mac%201165/satinborderobjects.htm)) [live]

**Fur and rough edges**
- Wilcom's Jagged Edge effect is there to "create rough edges, shading effects, or imitate fur and other fluffy textures along one or more sides of selected objects". It works on satin or tatami fills, with a roughness from 1 to 10. The page mentions no border. ([Jagged edges](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Decorative/specialty/specialty-8.htm)) [live]

### Inferences
- A starting table that follows the printed defaults: under 20° cap or cut; 20–45° mitre; 45–110° lap; wider angles, let the stitches turn.
- A mitre limit of 4 cuts corners sharper than about 29° (own calculation, 2·arcsin(1/4)).
- Jagged edges such as fur: a satin of width w cannot follow teeth narrower than about w without crossing itself. So either smooth the path first or leave the border out on those stretches. This is geometry, not a maker's rule.
- A smooth satin line along a fur edge would hide the rough edge that Wilcom's effect is meant to create. This speaks against a border on dark fur bands.
- A tapered tip is a documented way to end an open satin line. It could let a drawn line run out inside the dark area instead of stopping bluntly.

### Gaps
- No minimum shape size for a border is stated by any maker read here.

## 4. A border in the same colour as the fill, and leaving borders out

### Takeaway
- **Same-colour border: not found as a rule.** No manual read here recommends it or warns against it. The nearest text is Ink/Stitch on very large letters: fill inside, satin border round the edge. Evidence: thin. Two weaker sources from outside the software world are in `base_fill_and_outline.md` (Q5).
- **Leaving borders out: stated clearly by one maker.** Embrilliance says outlines are optional and only for places that must look crisper. Evidence: some.

### Cited Findings
- Ink/Stitch: "For very large lettering, a combination approach often works better, using a fill stitch for the interior with a satin column border around the edges." The sentence before it praises satin for "clean edges and good visual definition". Thread colour is not mentioned. ([Fonts](https://inkstitch.org/docs/fonts/)) [live]
- Embrilliance, on outlines that drift away from fills: "The easiest is not to use them… There is no rule that says you need to do this. Only use outlines where it is important to make the artwork appear crisper." ([Embrilliance manual](https://embrilliance.com/emb_downloads/pdf/1180/EmbrilliancePlatformWin1180.pdf)) [pdf p.266]
- What the tools do about colour: Embird's outline "defaults to the color of the first object in the selection" ([Auto Outliner](https://www.embird.net/machine-embroidery-tutorials/studio-next/autooutline.htm)) [live]; Wilcom's is "stitched in the current palette color" ([Simple Offsets](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Modifying/productivity/productivity-10.htm)) [live]; BERNINA's "defaults to the current color in the color palette" ([Outlines & Offsets](https://softwarehelp.bernina.com/en/MainHelp/PART_Modifying/edit_objects/edit_objects-22.htm)) [live].
- Wilcom and BERNINA advise against generated outlines when the artwork already has some (see section 1).

### Inferences
- Embrilliance's only reason for an outline is a crisper look. On a dark area in the same colour there is no colour contrast to gain, so only a cleaner edge or an unbroken line speaks for it. That supports leaving the border out by default and adding it only as a justified exception.
- Embird's default produces a same-colour outline unless the user changes it. That shows the tool allows it, not that it is recommended.

### Gaps
- No maker shows a solid black area with a deliberate black satin edge. The closest official picture, Wilcom's black swirls, has none (section 1).

## 5. "Outlines and offsets" tools

### Takeaway
- They work on selected objects or on the whole design, only on request. The usual start is a run stitch; satin is a choice. Evidence: strong.
- They offer three ways to treat overlapping neighbours: full outline each, one shared outline, or only the visible part. Evidence: strong.
- Stated purposes: borders around shapes or whole designs, and highlighted details. Evidence: strong.

### Cited Findings
- Wilcom Simple Offsets: "allows you to quickly create outline stitching around selected objects or entire designs". Types: Run, Triple Run or Column C. Up to 99 offsets; the distance may be zero or negative. The dialog shows 1.50 mm, one offset, Run. ([Simple Offsets](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Modifying/productivity/productivity-10.htm)) [live, picture]
- Wilcom Outlines & Offsets, overlaps: Individual, "All generated outlines are full outlines"; Common, "Intersecting outlines are combined into a single outline"; Trimmed, "Overlapped portions are trimmed by overlapping objects". ([Outlines & Offsets](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Modifying/productivity/productivity-11.htm)) [live]
- BERNINA: for highlighting details "or create seamless borders". Outlines go "immediately afterwards in the stitching sequence" ([Outlines & Offsets](https://softwarehelp.bernina.com/en/MainHelp/PART_Modifying/edit_objects/edit_objects-22.htm)) [live]; offsets go to the end of the sequence. [live] The dialog shows Single (run), Common, offset 4.00 mm. [picture]
- Embird Auto Outliner: even with overlapping objects "the software generates outlines only for the visible portions". ([Auto Outliner](https://www.embird.net/machine-embroidery-tutorials/studio-next/autooutline.htm)) [live] Offsetting contours "is an effective way to add borders or outline stitches around complex filled shapes". ([Offset](https://www.embird.net/machine-embroidery-tutorials/studio-next/offset.htm)) [live]
- Brother Create Offset Lines: outward or inward, 1–5 lines at 1–5 mm, with a Rounded Corners box. ([PE-Design 11 manual](https://download.brother.com/welcome/doch101410/ped11_im02en.pdf)) [pdf p.53–54]
- Embrilliance: Union gives one shape for the outside of several objects, which "could be effective for adding a border around a design"; Inflate then moves it outwards. ([Embrilliance manual](https://embrilliance.com/emb_downloads/pdf/1180/EmbrilliancePlatformWin1180.pdf)) [pdf p.227–228]
- Ink/Stitch: line art drawn as a filled shape should be converted: "Fill outlines never look nice when embroidered". Fill to Stroke finds the centre line for a run or satin. ([Stroke tools](https://inkstitch.org/docs/stroke-tools/)) [live]

### Inferences
- "Trimmed" and "visible portions" suggest a rule for us: a border belongs only on the visible edge of the dark area, not where another shape covers it.
- "Common" suggests that a shared edge gets one line, not two. If a drawn line already runs along the area's edge, do not add a second.

### Gaps
- None that matter for our decision.

## 6. Patch / emblem tools

### Takeaway
- Border widths: 3.0 mm (Brother's example, Wilcom's default) and 4.2 mm for a border that imitates the overlocked patch edge (Embrilliance). Evidence: some.
- The border is sewn last. Evidence: some.
- The design keeps a distance to the border: about one border width (Embrilliance), 5 mm in Brother's example. Evidence: some.

### Cited Findings
- Embrilliance Patch Edge: "The standard edge width for a patch is 4.2mm or about 3/16th of an inch." Leave free space "about the same as the edge width"; with the inflate tool "about 8mm is reasonable"; the edge needs "3.6mm of interior space". At sharp corners the stitch "lifts and resets the overlock". ([Patch edge objects](https://embrilliance.com/Help/Platform%20Mac%201176/patchedgeobjectslevel3.htm)) [live]
- Brother Embroidered Patch Wizard, example values: satin width 3.0 mm, density 4.5 lines/mm, 5.0 mm away from the pattern, cutting line 3.0 mm from the satin. ([PE-Design 11 manual](https://download.brother.com/welcome/doch101410/ped11_im02en.pdf)) [pdf p.185–187]
- Wilcom Add Borders: rectangles, ovals and shields, 3.00 mm by default. ([Add borders](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Modifying/productivity/productivity-3.htm)) [live]
- Hatch blog, by Erich Campbell: the final border must be last in the sequence, because an early border perforates the backing. The placement line runs "a little more than 1 mm inside the outer edge of your border". The edge is "full, well-underlaid and fully dense". ([Hatch Patch](https://blog.hatchembroidery.com/hatch-patch-by-erich-campbell/)) [live]
- The same author elsewhere: "a dense satin-stitch border about 3 mm wide", larger than the base material by just under a millimetre. ([Mr X Stitch](https://mrxstitch.com/embroidery-patches/)) [saved]

### Inferences
- Patch numbers describe the outer rim of a patch. They do not transfer to an outline inside the artwork.

### Gaps
- No patch tool gives a rule for a patch whose rim has the same colour as the area next to it.
