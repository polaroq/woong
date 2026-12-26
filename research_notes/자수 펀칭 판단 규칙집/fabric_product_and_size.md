# How digitizers change a design for the fabric, the product and the size

Scope: only what the rulebook (`reports/자수 펀칭 판단 규칙집.md`, rules P1–P7, U1–U10, C1–C10, O1–O12, Q1–Q11) and the 19 earlier notes do **not** already hold. Where an earlier note already has a rule I only point to it.

**Tags.** `[V]` = I read the primary page, manual, PDF or transcript myself in this session, as raw text. `[V·d]` = I opened the primary page, but through a fetch tool that returns a model-written digest of it, so wording and numbers are one step removed (treat as slightly weaker than `[V]`). `[S]` = second-hand: a search-result summary of a page I could not open, a vendor blog retelling an unnamed video, or an earlier note in this folder that I did not re-read at source. `[?]` = my inference.

**Units.** All lengths in mm unless stated. Conversions I made: 1 in = 25.4 mm; backing 1 oz/yd² ≈ 34 g/m² (1.0 oz ≈ 34, 1.5 ≈ 51, 2.0 ≈ 68, 2.5 ≈ 85, 3.0 ≈ 102, 3.5 ≈ 119 g/m²).

**Source keys** (full URLs; every finding below cites one of these):

| Key | What | How read |
|---|---|---|
| BER-ST | BERNINA Embroidery Software V9 help, "Stitch settings" (fabric table) — https://softwarehelp.bernina.com/en/MainHelp/PART_Digitizing/properties/properties-8.htm | raw |
| WIL-AF | Wilcom EmbroideryStudio 2025 help, "About auto fabrics" — https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/properties/properties-9.htm | raw |
| WIL-CF | Wilcom, "Examples of custom fabrics" — https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/properties/properties-12.htm | raw |
| WIL-OP | Wilcom, "Examples of customized object properties" — https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/properties/properties-7.htm | raw |
| WIL-CHG | Wilcom, "Change fabrics" — https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/properties/properties-10.htm | raw |
| WIL-UL | Wilcom, "Automatic underlays" / "Apply automatic underlay" — https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/stabilizing/stabilizing-6.htm , https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/stabilizing/stabilizing-7.htm | raw |
| WIL-AS | Wilcom, "Apply satin stitch with auto spacing" / "Satin auto-spacing" — https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/stitches/stitches-8.htm , https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/stitches/stitches-10.htm | raw |
| WIL-SC | Wilcom help centre, "Stitch count & scaling" — https://help.wilcom.com/portal/en/kb/articles/stitch-count-scaling | digest |
| WIL-e4 | Wilcom e4 help, "Stabilizing with automatic underlay" — https://docs.wilcom.com/embroiderystudio/e4/en/MainHelp/Quality/underlays/Stabilizing_with_automatic_underlay.htm | digest |
| MAD-EZ | Madeira USA, E-Zee Backing & Topping guide 2021 (PDF) — https://www.madeirausa.com/_resources/common/userfiles/file/Backing/2021%20EZBT%20Guide.pdf | raw |
| MAD-BK | Madeira USA, "How to choose the correct backing" — https://www.madeirausa.com/resources/how-to-choose-the-correct-backing/ | digest |
| MAD-BB | Madeira USA webinar slides "Avoiding Backing Blunders" (2019) — https://www.madeirausa.com/_resources/common/userfiles/file/2019%20Q2%20Webinar_Backing%20Blunders.pdf | raw |
| MAD-4F | Madeira USA slides "4 Fabrics in 40 Minutes" — https://www.madeirausa.com/_resources/common/userfiles/file/4%20Fabrics%20in%2040%20mins.pdf | raw |
| MAD-CAP | Madeira USA slides "Meeting the Challenge Head On: Embroidering on Caps" (Campbell, Mini) — https://www.madeirausa.com/_resources/common/userfiles/file/Meeting%20the%20Challenge%20Head%20On,%20Embroidering%20on%20Caps.pdf | raw |
| MAD-MFS | Madeira USA slides "MFS: Keep Badge Business in Your Shop" (Freeman, Mini) — https://www.madeirausa.com/_resources/common/userfiles/file/MFS%20Keep%20Badge%20Business%20in%20Your%20Shop%20Slides.pdf | raw |
| MAD-EMB | Madeira USA "Step by Step: Emblems" — https://www.madeirausa.com/_resources/common/userfiles/file/Madeira_StepbyStep%20Emblem_WEB.pdf | raw |
| MAD-DG | Madeira "Digitizing Density Guide" — https://www.madeirausa.com/_resources/common/userfiles/file/Digitizing%20Density%20Guide.pdf ; US sheet with stitches per cm — https://www.madeirausa.com/_resources/common/userfiles/file/Thread/Misc%20thread/Madeira%20USA%20Threads_Digitizing.pdf | raw |
| MAD-NS | Madeira "Needle Selector" (PDF) — https://www.madeira.com/fileadmin/user_upload/Downloads/Needle_selector/Needle_Konfig_ENG.pdf | raw |
| MAD-FL | Madeira UK training flipchart (PDF, 2015) — https://www.madeira.com/fileadmin/user_upload/ecatalog/Madeira_UK/flipchart/content/Flipchart.pdf | raw |
| GUN-HAT | Gunold USA webinar "I Hate Hats!" (Bill Garvin), slides — https://s3.amazonaws.com/assets.itemextend.com/gunoldusa/media/documents/Presentation_-_I_Hate_Hats.pdf | raw |
| GUN-QA | Same webinar, written Q&A — https://s3.amazonaws.com/assets.itemextend.com/gunoldusa/media/documents/I_Hate_Hats..._Q__A.pdf | raw |
| IMP-LIDS | Impressions, "Working with the Limitations of Lids" (Jesse Elliott) — https://impressionsmagazine.com/process-technique/working-with-the-limitations-of-lids/16235/ | digest |
| IMP-CAPLET | Impressions, "Digitizing Lettering for Caps" (Jeff Fuller, 2020) — https://impressionsmagazine.com/process-technique/digitizing-lettering-for-caps/29138/ | digest |
| IMP-CAPFUN | Impressions, "Cap Embroidery Fundamentals" (Bill Garvin, 2025) — https://impressionsmagazine.com/process-technique/custom-cap-machine-embroidery-fundamentals-decorated-apparel/166399/ | digest |
| IMP-CAPDES | Impressions, "Top Tips for Creating Impactful Cap Designs" (2021) — https://impressionsmagazine.com/?p=33914 | digest |
| IMP-ALIGN | Impressions, "Easy Embroidery Alignment" (2017; technical content attributed to Lee Caroselli-Barnes) — https://impressionsmagazine.com/process-technique/easy-embroidery-alignment/23375/ | digest |
| IMP-STAB | Impressions, "Selecting the Correct Embroidery Backing" (Madeira's Nancy Mini) — https://impressionsmagazine.com/process-technique/selecting-correct-embroidery-backing-stabilizer-decorated-apparel-business/39423/ | digest |
| IMP-FLEECE | Impressions, "Stitching the Changing Face of Fleece" (Steven Batts, 2015) — https://impressionsmagazine.com/?p=16365 | digest |
| IMP-NDL | Impressions, "Machine Embroidery Needles Explained" (Madeira USA, 2024) — https://impressionsmagazine.com/process-technique/machine-embroidery-needles-explained-shaft-points-size/41135/ | digest |
| EL-RESIZE | Embroidery Legacy, "How to Resize an Embroidery Design Safely" — https://embroiderylegacy.com/?p=403722 | digest |
| EL-SMALL | Embroidery Legacy, "Small Embroidery Fonts: 5 Tips" — https://embroiderylegacy.com/?p=240720 | digest |
| EL-HAT | Embroidery Legacy (John Deer), video "How I'd Digitize a Logo for a Hat from Start to Finish" — https://www.youtube.com/watch?v=YNreQAbrYJ8 | transcript |
| RIC-CAP | Ricoma, Embroidery Hub video "How to Digitize Flats vs Caps" — https://www.youtube.com/watch?v=JJEl1TC66lE | transcript |
| RIC-LEA | Ricoma, Embroidery Hub Ep. 54 "Leather Embroidery Tips" — https://www.youtube.com/watch?v=XqXUAPvVaNg | transcript |
| ZD-CAP | ZDigitizing (vendor) video "Same Logo on Cap vs Shirt" — https://www.youtube.com/watch?v=qr9exFd3p_A | transcript (marketing) |
| EMTAC | EMTAC video "Digitising – Fabric Types (How To)" — https://www.youtube.com/watch?v=I6H4-3vQ2BQ | transcript |
| EC-HEAD | Erich Campbell, "Designing For (not Against) Headwear" — https://www.erichcampbell.com/designing-headwear/ | digest |
| EHS-FAB | Embroidery Hoop Store blog, "Embroidery digitizing for every fabric…" (study note on an unnamed video) — https://embroideryhoopstore.com/blogs/articles/embroidery-digitizing-for-every-fabric-density-needles-stabilizers-and-the-real-world-checks-that-prevent-costly-mistakes | digest → treated as [S] |

---

## 1. Tables published by software, machine and thread makers: the actual values per fabric

### Takeaway
One maker publishes the real numbers behind its "auto fabric" presets: BERNINA's V9 help (the engine is Wilcom's) prints stitch length, spacing, underlay type and pull compensation for eight fabrics × four object classes. Wilcom's own help gives the same logic in words only, plus a rule for which class an object falls in (a 2 mm and a 4 mm circle test). No comparable numeric table was reachable for Tajima/Pulse, Barudan, ZSK, Ricoma/Chroma, Melco or Brother.

### Cited Findings

**1.1 BERNINA V9 fabric table (reproduced in full).** "Step" = tatami fill. Underlay columns: layer 1 stitch length / spacing, layer 2 stitch length / spacing. — [BER-ST](https://softwarehelp.bernina.com/en/MainHelp/PART_Digitizing/properties/properties-8.htm) `[V]`

| Fabric | Object class | Fill length / spacing | Satin auto-spacing % | Underlay | L1 len / spac | L2 len / spac | Pull comp |
|---|---|---|---|---|---|---|---|
| F1 Knit light | Lettering | | 92 % | Center walk | 2.2 / – | | 0.25 |
| | Narrow satin | | 90 % | Center walk + edge walk | 2.2 / – | 2.0 / – | 0.25 |
| | Wide satin | | 90 % | Edge walk + zigzag | 2.0 / – | 5.0 / 3.0 | 0.25 |
| | Step (fill) | 4.0 / 0.40 | | Step | 3.0 / 2.0 | | 0.20 |
| F2 Knit medium | Lettering | | 92 % | Center walk | 2.2 / – | | 0.25 |
| | Narrow satin | | 90 % | Center walk + edge walk | 2.2 / – | 2.0 / – | 0.25 |
| | Wide satin | | 90 % | Edge walk + zigzag | 2.0 / – | 5.0 / 3.0 | 0.25 |
| | Step | 4.0 / 0.40 | | Step | 4.0 / 2.5 | | 0.20 |
| F3 Knit heavy | Lettering | | 92 % | Center walk | 2.2 / – | | 0.35 |
| | Narrow satin | | 90 % | Edge walk + zigzag | 2.0 / – | 5.0 / 3.0 | 0.35 |
| | Wide satin | | 87 % | Edge walk + double zigzag | 2.0 / – | 12.7 / 5.0 | 0.35 |
| | Step | 3.8 / 0.35 | | Step | 4.0 / 2.5 | | 0.25 |
| F4 Terry medium | Lettering | | 92 % | Center walk | 2.2 / – | | 0.25 |
| | Narrow satin | | 90 % | Edge walk + zigzag | 2.0 / – | 5.0 / 3.0 | 0.25 |
| | Wide satin | | 90 % | Edge walk + double zigzag | 2.0 / – | 12.7 / 5.0 | 0.25 |
| | Step | 4.0 / 0.35 | | Step + step (two layers) | 4.0 / 3.5 | 4.0 / 3.5 | 0.25 |
| F5 Terry heavy | (all four rows identical to F4) | 4.0 / 0.35 | 92 / 90 / 90 % | as F4 | as F4 | as F4 | 0.25 |
| F6 Woven light | Lettering | | 117 % | Center walk | 2.2 / – | | 0.20 |
| | Narrow satin | | 108 % | Edge walk | 2.0 / – | | 0.20 |
| | Wide satin | | 100 % | Edge walk + zigzag | 2.0 / – | 5.0 / 5.0 | 0.25 |
| | Step | 4.2 / 0.50 | | Step | 4.2 / 5.0 | | 0.40 |
| F7 Woven medium | Lettering | | 90 % | Center walk | 2.0 / – | | 0.20 |
| | Narrow satin | | 90 % | Center walk | 2.0 / – | | 0.20 |
| | Wide satin | | 90 % | Edge walk + zigzag | 2.0 / – | 3.6 / 2.0 | 0.20 |
| | Step | 4.0 / 0.40 | | Edge walk + step | 2.0 / – | 3.6 / 2.0 | 0.20 |
| F8 Woven heavy | Lettering | | 98 % | Center walk | 2.2 / – | | 0.20 |
| | Narrow satin | | 96 % | Center walk + edge walk | 2.2 / – | 2.0 / – | 0.20 |
| | Wide satin | | 92 % | Edge walk + double zigzag | 2.0 / – | 12.7 / 5.0 | 0.20 |
| | Step | 4.0 / 0.40 | | Step | 4.0 / 2.5 | | 0.17 |

- Direction of the percentage: in Wilcom's help for the same control, "Density is given as a percentage of preset values: To decrease, increase the percentage – e.g. to 110-115%. To increase, decrease the percentage – e.g. to 90-85%." — [WIL-AS](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/stitches/stitches-8.htm) `[V]`. So 90 % = 10 % tighter spacing than the preset curve, 117 % = 17 % more open.
- BERNINA fabric settings "affect all object types other than lettering, pattern fills, appliqué, and outlines". — [BERNINA "Change fabrics"](https://softwarehelp.bernina.com/en/MainHelp/PART_Digitizing/properties/properties-9.htm) `[V]`. Wilcom's version: "other than motif fills, appliqué, and run stitches". — [WIL-CHG](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/properties/properties-10.htm) `[V]`

**1.2 Wilcom EmbroideryStudio: what an auto fabric changes, in words.** — [WIL-AF](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/properties/properties-9.htm) `[V]`

| Property | Typical adjustment (Wilcom's words, shortened) |
|---|---|
| Pull compensation | "Increased on stretchier or thicker fabrics." |
| Density (spacing) | "Loosened on thick or dense fabrics, tightened on sheer or open weaves." |
| Underlay | type and number adjusted, "e.g. additional edge or zigzag underlay for knits" |
| Stitch length / shortening | modified for smoother running and texture |
| Corner compensation / Auto Split | "Enabled or increased for dense satins." |
| Travel runs and tie-offs | adjusted slightly |

| Wilcom preset | Typical adjustments | Wilcom's reason |
|---|---|---|
| Cotton (light woven) | standard density and pull comp, minimal underlay | stable; defaults work |
| Denim / heavy twill | slightly reduced density (wider spacing), minimal pull comp, longer stitches | "Thick, rigid fabrics can cause thread buildup – reduced density avoids excess penetration and bulk." |
| Lycra / stretch knit | increased pull comp, extra zigzag underlay, slightly reduced density | high stretch and movement; stops outlines pulling in |
| Piqué / polo knit | extra edge and zigzag underlay, slightly looser density, adjusted stitch lengths | uneven surface texture and soft weave |
| Fleece / polar fleece | wider stitch spacing, heavy underlay, higher pull comp | "Thick nap requires strong underlay to prevent sinking and distortion." |
| Satin / silk | reduced density and pull comp, fine stitch lengths, minimal underlay | puckering and thread shine on delicate material |
| Nylon / sports fabric | extra edge underlay, moderate pull comp, shorter stitches | "Stabilizes slick surfaces and resists slippage under the needle." |
| Cap backing / structured cap | tighter density, strong edge underlay, increased tie-offs | durability and clarity on stiff or curved surfaces |

- Object-class rule used by the presets: "If you can fit a 4mm wide circle inside the object, then it is 'wide satin'. If you cannot fit a 2mm circle inside the object, then it is 'lettering'. Anything in between is 'narrow satin'." — [WIL-AF](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/properties/properties-9.htm) `[V]`
- Custom-fabric recipes Wilcom suggests (words, a few numbers): denim/canvas "wider stitch spacing, longer stitch length, and lighter underlay – e.g. edge run on single tatami, 4-5 mm. Use a tearaway"; stretchy denim "Use Jersey settings. Increase pull comp… you may even require laydown stitch"; terry "edge run and double-zigzag underlay, higher density, and stronger pull compensation… If using Solvy, edge run may be enough"; neoprene "looser density, extra pull compensation"; silk "lower density, shorter stitch length, and minimal underlay"; leather/vinyl "longer stitches, reduced density, and minimal underlay"; quilted/padded "stronger underlay, increased pull compensation"; sports mesh/lycra "increased pull compensation, lighter density, and additional edge-run underlay". — [WIL-CF](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/properties/properties-12.htm) `[V]`
- General underlay statement: "Larger areas and stretchy fabrics such as knits and pique generally need more underlay than smaller areas and firm fabrics such as drill or leather." Centre run for columns "e.g. 2-3mm wide"; edge run for "somewhat larger shapes such as letters"; zigzag for wide columns; tatami for large fills. — [WIL-UL](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/stabilizing/stabilizing-6.htm) `[V]`
- Wilcom auto-spacing thread offsets (added to the spacing curve): A normal ("approx. denier 40") +0.01; B thicker ("denier 30") +0.03; C finer ("denier 80") −0.03; D very fine ("denier 100") −0.06. — [WIL-AS](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/stitches/stitches-10.htm) `[V]` (the page calls them "denier"; they are thread-weight classes).

**1.3 Madeira thread table (spacing and needle per thread).** — [MAD-DG](https://www.madeirausa.com/_resources/common/userfiles/file/Digitizing%20Density%20Guide.pdf) `[V]`

| Thread | Spacing mm | Satin stitches per cm (US sheet) | Needle |
|---|---|---|---|
| Polyneon / Classic 40 | 0.40 | 51 | 65/9–75/11 (Polyneon 60/8–75/11) |
| Polyneon / Classic 60 | 0.35 | 57 | 60/8–65/9 |
| Polyneon 75 | 0.20 | 94 | 60/8 |
| Classic 30 | 0.50 | 41 | 75/11 |
| Classic 12 | 0.80 | 25 | 100/16 |
| Burmilana 12 (wool blend) | 0.90 | 23 | 100/16 |
| Frosted Matt 40 | 0.30–0.40 | 51 | 60/8–75/11 |
| Metallic FS 40 / CR 40 | 0.40 / 0.35–0.40 | 51 | 65/9–75/11 |
| Supertwist 30 (metallic) | 0.60 | 30 | 80/12–90/14 |

Also on the sheet: about 5 m of top thread and 3 m of bobbin thread per 1,000 stitches; correct tension shows about one third bobbin thread on the back. `[V]`

**1.4 Other makers.**
- Embroidery Legacy's own software ships a "cap" recipe that John Deer deliberately left almost empty: "standard property values as far as density is concerned… and standard pull comp values… all the others I've left open because I found that not all caps are created equal". — [EL-HAT](https://www.youtube.com/watch?v=YNreQAbrYJ8) `[V]`
- EMTAC's app has six fabric groups; on a towel "the rows open a little, an edge run goes underneath, and the design needs over a quarter fewer stitches"; felt gets "more open rows for its firm face". — [EMTAC](https://www.youtube.com/watch?v=I6H4-3vQ2BQ) `[V]` (an outlier: every other source tightens or holds density on terry.)
- Brother PR-series operation manuals carry a "Fabric/stabilizer compatibility chart"; the row seen in search excerpts is terry cloth: 1 tear-away backing, 1 water-soluble topping, "Increase density and/or satin stitch width". — [Brother PR670E manual p. 206](https://www.manualowl.com/m/Brother%20International/PR670E/Manual/606152?page=206) `[S]` (page not reachable; other rows unseen)
- An open-source "auto fabric" table (9 fabrics, loosely after Wilcom) already sits in `patents_and_papers.md` line 235; it is one project's choice, not a maker's table. `[S]`

### Inferences
- `[?]` Reading 1.1 as rules a program can apply:
  - IF fabric is a knit THEN satin spacing ×0.90 (lettering ×0.92), i.e. about 0.36–0.37 mm where the default is 0.40; IF heavy knit (fleece, sweater) THEN wide satin ×0.87 (≈0.35). WHY: loops let thread sink, so cover needs more thread. This is the opposite sign to Wilcom's words for fleece ("wider stitch spacing") — see Gaps.
  - IF fabric is a thin woven THEN open everything: lettering ×1.17 (≈0.47 mm), narrow satin ×1.08, fill 0.50 mm with 4.2 mm stitches, fill underlay spacing 5.0. WHY: thin cloth cannot carry thread mass; fewer penetrations, less pucker.
  - IF fabric is a thin woven AND object is a fill THEN pull comp 0.40 — the largest value in the table. WHY (inferred): thin cloth draws in most under a fill's row tension. The rulebook's P4/C1 "woven = 0.2" is right only for medium and heavy wovens.
  - IF heavy stable woven AND fill THEN pull comp 0.17; satin 0.20. Matches Campbell's 0.17–0.25 in the rulebook (C1).
  - IF wide satin (a 4 mm circle fits) on heavy knit, terry or heavy woven THEN underlay = edge walk + **double** zigzag; on light/medium knit or woven THEN edge walk + single zigzag.
  - IF fill on terry THEN two tatami underlay layers (each 4.0 long, 3.5 apart) and top spacing 0.35; IF fill on medium woven THEN edge walk + one tatami layer (3.6 long, 2.0 apart).
  - Lettering always gets centre walk only, on every fabric; the fabric changes only its density and pull comp (0.20 woven, 0.25 knit/terry, 0.35 heavy knit).
- `[?]` The 2 mm / 4 mm circle test is a ready-made classifier for "which parameter row applies" and is close to the rulebook's width bands (U1–U3).

### Gaps
- Wilcom's and Hatch's numeric preset values per fabric (they exist in the "Auto Fabric Settings" dialog) are not published on any page I could open; only the BERNINA table is. Hatch's blog on pull compensation gives no numbers.
- The preset spacing curve that the percentages scale (width → spacing) is not on the help pages, so the mm equivalents above assume a 0.40 mm base.
- Whether BERNINA's pull-comp numbers are per side or total is not stated on the page.
- Conflict left open: BERNINA tightens satin on heavy knit (87 %) while Wilcom's text says fleece gets "wider stitch spacing"; and BERNINA knit pull comp is 0.25–0.35 while Wilcom ES lists T-shirt 0.35, fleece 0.40 (rulebook P4).
- Not reachable or not found: Tajima DG/ML by Pulse "fabric recipes" (search returned nothing relevant), Melco (melco-service.com and melco.zendesk.com are outside this session's network), Barudan, Happy, ZSK fabric tables (parts.zsk.de blocked; zsk.de how-to index showed no fabric pages), Ricoma/Chroma presets (support.ricoma.com, info.ricoma.com blocked), Gunold density tables, Isacord guides.

---

## 2. Fabric by fabric: what changes and why

### Takeaway
Across makers the same three levers move, in this order of preference: underlay (type and number of layers), pull compensation, then density; stitch length and backing follow from the fabric's thickness and stretch. Knits and pile get more underlay and more compensation; thin or perforating materials (thin wovens, nylon, leather) get less thread and longer or fewer penetrations; heavy stable wovens need the least of everything.

### Cited Findings

Rules are written IF / THEN / WHY. Numbers from section 1 are not repeated in full.

**Woven twill, canvas, heavy cotton, denim**
- F1. IF heavy stable woven (twill, canvas, duck, denim) THEN keep or slightly loosen density, minimal pull comp, longer stitches, lighter underlay (edge run + one tatami layer, underlay stitches 4–5 mm). WHY: no stretch; thick rigid cloth builds up thread and breaks it when over-penetrated. — [WIL-AF](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/properties/properties-9.htm), [WIL-CF](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/properties/properties-12.htm) `[V]`; numbers in BER-ST F8 `[V]`
- F2. IF denim has stretch THEN use jersey settings, raise pull comp, and consider a laydown stitch under the whole design. WHY: alignment drifts. — [WIL-CF](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/properties/properties-12.htm) `[V]`
- F3. IF twill / canvas / denim THEN heavy tear-away backing; heavier for larger, denser designs, lighter for small ones; designs are "practically limitless on these very stable fabrics". WHY: the cloth itself carries the design after sewing. — [MAD-EZ](https://www.madeirausa.com/_resources/common/userfiles/file/Backing/2021%20EZBT%20Guide.pdf) `[V]`
- F4. IF dense woven such as "martial art belts and baseball caps" THEN titanium sharp-point needle. WHY: the needle blunts and overheats. — [MAD-FL](https://www.madeira.com/fileadmin/user_upload/ecatalog/Madeira_UK/flipchart/content/Flipchart.pdf) `[V]`
- Conflict: a blog retelling an unnamed video gives denim 0.35–0.38 mm (denser) with 90/14 or 100/16 needle. — [EHS-FAB](https://embroideryhoopstore.com/blogs/articles/embroidery-digitizing-for-every-fabric-density-needles-stabilizers-and-the-real-world-checks-that-prevent-costly-mistakes) `[S]`; contradicted by Wilcom's "slightly reduced density" `[V]`.

**Piqué polo**
- F5. IF piqué THEN add edge **and** zigzag underlay, slightly looser density, adjusted stitch lengths. WHY: uneven honeycomb surface and soft knit; stitches need holding up. — [WIL-AF](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/properties/properties-9.htm) `[V]`
- F6. IF piqué THEN low-profile medium cut-away + water-soluble topping. WHY: topping "keeps stitches from getting lost in the nap". — [MAD-EZ](https://www.madeirausa.com/_resources/common/userfiles/file/Backing/2021%20EZBT%20Guide.pdf) `[V]`
- F7. IF small lettering on polo or T-shirt THEN first sew a tone-on-tone tatami background in the garment colour and put the letters on it. WHY: gives the letters "an ideal foundation". — [MAD-FL](https://www.madeira.com/fileadmin/user_upload/ecatalog/Madeira_UK/flipchart/content/Flipchart.pdf) `[V]`
- (Density "only slightly" up and zigzag → double zigzag on piqué are already in `expert_blogs_and_magazines.md` rule 29, from Impressions.) Note the direction conflict: Wilcom "slightly looser", Impressions "slightly denser", BERNINA 8–10 % tighter satin.

**Jersey T-shirt**
- F8. IF jersey THEN cut-away backing whose weight matches the design; ballpoint needle. WHY: stretchy knit cannot hold a design alone. — [MAD-EZ](https://www.madeirausa.com/_resources/common/userfiles/file/Backing/2021%20EZBT%20Guide.pdf) `[V]`; numbers BER-ST F1–F2 `[V]`

**Performance stretch knit**
- F9. IF performance knit THEN "keep everything light": underlay replaces top stitches, small to medium designs only, large designs become patches. Examples on the slide: 7,500 stitches vs 108,000 stitches. — [MAD-4F](https://www.madeirausa.com/_resources/common/userfiles/file/4%20Fabrics%20in%2040%20mins.pdf) `[V]`
- F10. IF performance knit THEN two layers of open tatami underlay with a small stitch length; fill angle 105–120°; "Avoid 45, 90, and 0/180 degrees". — [MAD-BB](https://www.madeirausa.com/_resources/common/userfiles/file/2019%20Q2%20Webinar_Backing%20Blunders.pdf) `[V]` (this is the primary page for the 105–120° figure that `expert_blogs_and_magazines.md` line 657 could not find).
- F11. IF performance knit AND a fill is 3 in (76 mm) or larger THEN sew it from the centre out; below that it is not necessary. WHY: keeps stretch to a minimum, avoids push and pull of the garment. — [MAD-BB](https://www.madeirausa.com/_resources/common/userfiles/file/2019%20Q2%20Webinar_Backing%20Blunders.pdf) `[V]` (upgrades the rulebook's Q2 "76 mm" from second-hand to primary).
- F12. IF performance knit THEN digitize centre-out and bottom-up, avoid high stitch counts; a rectangle left-chest logo "with over 10K stitches" on polyester polos curls after washing. — [MAD-BB](https://www.madeirausa.com/_resources/common/userfiles/file/2019%20Q2%20Webinar_Backing%20Blunders.pdf) `[V]` (the 10K case is a customer's report quoted on the slide)
- F13. IF performance knit THEN backing = one or two sheets of no-show mesh next to the garment + one lightweight (1.0 oz) tear-away underneath; never a thick stack. WHY: thick backing gives the "badge effect". — [MAD-BB](https://www.madeirausa.com/_resources/common/userfiles/file/2019%20Q2%20Webinar_Backing%20Blunders.pdf), [MAD-EZ](https://www.madeirausa.com/_resources/common/userfiles/file/Backing/2021%20EZBT%20Guide.pdf) `[V]`
- F14. IF performance knit THEN ballpoint always, smaller needle when possible: 40 wt with 65/9 or 75/11; 60 wt with 60/8 or 65/9. — [MAD-4F](https://www.madeirausa.com/_resources/common/userfiles/file/4%20Fabrics%20in%2040%20mins.pdf) `[V]`
- F15. IF lycra / sports mesh THEN more pull comp, lighter density, additional edge-run underlay. — [WIL-CF](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/properties/properties-12.htm) `[V]`

**Fleece / hoodie**
- F16. IF fleece THEN heavy underlay, higher pull comp (Wilcom also says wider spacing). WHY: nap swallows stitches. — [WIL-AF](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/properties/properties-9.htm) `[V]`; numbers BER-ST F3 (wide satin: edge walk + double zigzag; pull 0.35; fill 3.8 / 0.35) `[V]`
- F17. IF fleece THEN one or two pieces of lightweight no-show backing + water-soluble topping. — [MAD-EZ](https://www.madeirausa.com/_resources/common/userfiles/file/Backing/2021%20EZBT%20Guide.pdf) `[V]`
- F18. IF fleece is the newer thin kind (6–6.5 oz, T-shirt weight, vs older 7.5–9 oz) THEN no-show mesh cut-away, plus tear-away under it for dense designs; a thick cut-away shows through. — [IMP-FLEECE](https://impressionsmagazine.com/?p=16365) `[V·d]`
- F19. IF a design on fleece is large THEN sew it in sections (outline each section or letter as you go; appliqué words one letter at a time). WHY: small stretch or shift over a large area misaligns outlines. — [IMP-FLEECE](https://impressionsmagazine.com/?p=16365) `[V·d]`

**Towel / terry**
- F20. IF terry THEN edge run + double-zigzag underlay, higher density, stronger pull comp, water-soluble topping; with topping, edge run alone may be enough. WHY: "Loops in toweling swallow stitches and lettering." — [WIL-CF](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/properties/properties-12.htm) `[V]`
- F21. IF terry THEN change only the large satin objects (double underlay, more pull comp) and leave fine details untouched. — [WIL-OP](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/properties/properties-7.htm) `[V]`
- F22. IF terry cloth THEN soft tear-away + topping; IF French terry (knit) THEN medium cut-away + topping. — [MAD-EZ](https://www.madeirausa.com/_resources/common/userfiles/file/Backing/2021%20EZBT%20Guide.pdf) `[V]`
- F23. IF terry THEN increase density and/or satin width. — Brother PR manual chart `[S]` (see 1.4)

**Nylon jacket / windbreaker / rain gear**
- F24. IF nylon / slick sports shell THEN extra edge underlay, moderate pull comp, shorter stitches. WHY: slick surface slips under the needle. — [WIL-AF](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/properties/properties-9.htm) `[V]`
- F25. IF nylon THEN lightweight cut-away, smaller designs, and adjusted digitizing "keep puckering to a minimum". — [MAD-EZ](https://www.madeirausa.com/_resources/common/userfiles/file/Backing/2021%20EZBT%20Guide.pdf) `[V]`
- F26. IF rain gear (coated, non-woven synthetic) THEN stick-on tear-away with magnetic or clamp hoop, and seal the back with film laminate afterwards. WHY: standard hoops burn the surface; every needle hole is a leak. — [MAD-4F](https://www.madeirausa.com/_resources/common/userfiles/file/4%20Fabrics%20in%2040%20mins.pdf) `[V]`
- F27. IF puckering THEN try 10 % lower density first; check that every fill starts inside and ends outside "so the stitches will push the fabric outwards away from the design centre"; smallest needle possible (65/9 or 75/11). — [MAD-FL](https://www.madeira.com/fileadmin/user_upload/ecatalog/Madeira_UK/flipchart/content/Flipchart.pdf) `[V]`

**Leather / vinyl**
- F28. IF leather or vinyl THEN longer stitches, reduced density, minimal underlay. WHY: "Perforation from too many needle penetrations can damage the material." — [WIL-CF](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/properties/properties-12.htm) `[V]`
- F29. IF leather THEN choose light, low-stitch-count designs with longer stitches; stay away from dense fills and satins. WHY: a high-count design "can actually just pop right out", leaving a leather cut-out. — [RIC-LEA](https://www.youtube.com/watch?v=XqXUAPvVaNg) `[V]`
- F30. IF leather THEN begin sewing at the design's true first stitch, not from a centre start point. WHY: a centre start adds one more needle hole. — [RIC-LEA](https://www.youtube.com/watch?v=XqXUAPvVaNg) `[V]`
- F31. IF leather THEN backing: Ricoma says cut-away (more support), or a strong tear-away only for light designs; Madeira says tear-away with a clamping hoop. Needle: Ricoma 75/11–80/12 ballpoint on stiff or spongy leather, 70/10–80/12 sharp on thin soft leather; sewing-type wedge needles damage embroidery. — [RIC-LEA](https://www.youtube.com/watch?v=XqXUAPvVaNg) `[V]`, [MAD-EZ](https://www.madeirausa.com/_resources/common/userfiles/file/Backing/2021%20EZBT%20Guide.pdf) `[V]` (two makers disagree on backing)
- F32. Numbers seen only second-hand: fill and underlay stitch length 4–5 mm; satin columns no narrower than 3–4 mm; satin density −30–35 % (some say −50 %); fill density −20–25 %. — [embroideres.com, "This mysterious leather"](https://forum.embroideres.com/articles.html/articles/this-mysterious-leather-r73) `[S]` (site refused access). Spacing 0.55–0.65 mm and "eliminate running stitch underlay". — [EHS-FAB](https://embroideryhoopstore.com/blogs/articles/embroidery-digitizing-for-every-fabric-density-needles-stabilizers-and-the-real-world-checks-that-prevent-costly-mistakes) `[S]`. Melco: reduce density because penetrations can cut the design out; use a 70 sharp rather than a wedge point. — [Melco leather sheet](https://melco.zendesk.com/hc/en-us/article_attachments/200784125) `[S]` (host blocked)

**Felt, neoprene, silk, quilted**
- F33. IF felt THEN open the fill rows. — [EMTAC](https://www.youtube.com/watch?v=I6H4-3vQ2BQ) `[V]` (one app's choice, no number)
- F34. IF neoprene / scuba THEN looser density, extra pull comp. WHY: spongy material compresses under stitches. IF silk THEN lower density, shorter stitch length, minimal underlay. IF quilted / padded THEN stronger underlay, more pull comp. — [WIL-CF](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/properties/properties-12.htm) `[V]`

**Consolidated starting table.** Cells marked ᵛ come from a source above; unmarked cells are my fill-in `[?]`. Base case = 40 wt thread.

| Fabric / product | Fill spacing · stitch length | Satin spacing | Fill underlay | Satin underlay (wide / narrow / text) | Pull comp (software value) | Overlap between neighbours | Min satin width | Min text height (40 wt) | Backing | Topping | Order |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Heavy woven: twill, canvas, denim, heavy cotton uniform | 0.40 · 4.0ᵛ (loosen to 0.42–0.45 on very thick cloth) | 0.37–0.39 (92–98 %ᵛ) | 1 tatami layer 4.0 / 2.5ᵛ (+ edge run) | edge + double zigzag / centre + edge / centreᵛ | 0.20 satin, 0.17 fillᵛ | 0.5 | 1.0–1.5 | 4–5 | heavy tear-awayᵛ (cut-away if long life matters) | no | layer order; centre-out only for fills ≥ 76 mm |
| Medium woven (shirt twill, poplin) | 0.40 · 4.0ᵛ | 0.36 (90 %ᵛ) | edge walk + tatami 3.6 / 2.0ᵛ | edge + zigzag / centre / centreᵛ | 0.20ᵛ | 0.5 | 1.0–1.5 | 4–5 | medium tear-away or low-profile cut-awayᵛ | no | as above |
| Thin woven (dress shirt, nylon shell) | 0.50 · 4.2ᵛ | 0.40–0.47 (100–117 %ᵛ) | 1 open tatami 4.2 / 5.0ᵛ | edge + zigzag / edge / centreᵛ | 0.20–0.25 satin, **0.40 fill**ᵛ | 0.6–0.8 | 1.5 | 5 | no-show or light cut-away (+ light tear-away)ᵛ | no | centre-out, small designs onlyᵛ |
| Piqué polo | 0.40 · 4.0ᵛ | 0.36 (90 %ᵛ) | tatami 4.0 / 2.5ᵛ + edge runᵛ | edge + zigzag (double if the column allows) / centre + edge / centreᵛ | 0.25 satin, 0.20 fillᵛ (Wilcom ES: 0.35 "T-shirt") | 0.8 | 1.5 | 6.4 (¼ in)ˢ | low-profile medium cut-awayᵛ | yesᵛ | centre-out |
| Jersey T-shirt | 0.40 · 4.0ᵛ | 0.36 (90 %ᵛ) | tatami 3.0 / 2.0ᵛ | edge + zigzag / centre + edge / centreᵛ | 0.25 / 0.20ᵛ | 0.8–1.0 | 1.5 | 5–6 | cut-away matched to designᵛ | no | centre-out |
| Performance stretch knit | 0.45–0.50, short stitches (< 4) | 0.40+ | **2 open tatami layers**, small stitch lengthᵛ | edge run + zigzag; split long satins | raised (columns +10–15 % per earlier notes) | 1.0 | 1.5–2.0 | 6 | 1–2 no-show mesh + 1.0 oz tear-awayᵛ | no | centre-out, bottom-upᵛ; fill angle 105–120°ᵛ |
| Fleece / hoodie | 0.35 · 3.8ᵛ | 0.35 (87 %ᵛ) | tatami 4.0 / 2.5ᵛ (double on sweatshirt fleece per earlier notes) | edge + **double zigzag** / edge + zigzag / centreᵛ | 0.35 satin, 0.25 fillᵛ | 1.0 | 2.0 | 7.6 without base, 6.4 with baseˢ | 1–2 light no-show cut-awayᵛ (2.5–3.0 oz for heavy designsˢ) | yesᵛ | sections, each finished before the nextᵛ |
| Towel / terry | 0.35 · 4.0ᵛ | 0.36 (90 %ᵛ) | **2 tatami layers** 4.0 / 3.5ᵛ, or a knock-down base | edge + double zigzag / edge + zigzag / centreᵛ | 0.25ᵛ, more on large satinsᵛ | 1.0 | 2.0–2.5 | 7.6 without base, 6.4 with baseˢ | soft tear-awayᵛ | yesᵛ | knock-down first, then normal |
| Nylon windbreaker | 0.45, shorter stitchesᵛ | 0.40–0.44 | light tatami + **extra edge run**ᵛ | edge run + zigzag | moderateᵛ (≈0.25) | 0.6–0.8 | 1.5 | 5 | light cut-awayᵛ; cut-away mandatory above ≈10,000 stitchesˢ | no | centre-out, inside → outsideᵛ |
| Leather / vinyl | 0.55–0.65ˢ · 4–5ˢ | −30–35 %ˢ (≈0.52–0.57) | none or minimalᵛ | none / centre run; no perforating run linesˢ | 0.05–0.10 | 0.3 (avoid double perforation) | 3–4ˢ | 6+ block only | tear-away + clampᵛ or cut-awayᵛ | no | fewest penetrations; true start pointᵛ |
| Felt | 0.45 (open)ᵛ | 0.40 | edge run only | centre / edge run | 0.15 | 0.5 | 1.5 | 5 | tear-away | no | — |
| Structured cap | 0.40 standardᵛ (Wilcom: tighterᵛ) | 0.38–0.40 | tatami + strong edge runᵛ | zigzag (foam-front caps: no edge runᵛ) / centre run with 1 mm stitchesᵛ | standard to raisedᵛ | 0.8–1.0 | 1.0ᵛ | 5 (satin)ᵛ; 6.4 preferredᵛ | 1 cap tear-away 2.5–3.5 ozᵛ | no | bottom-up, centre-outᵛ |
| Unstructured cap | lighter than structured | 0.40–0.42 | whole-design tack-down underlayᵛ | as structured | raised | 1.0 | 1.5 | 6.4ᵛ | **2** cap tear-awaysᵛ | no | bottom-up, centre-out; keep ≤ ≈46 mm tallᵛ |
| Beanie / knit hat | as fleece | as fleece | light mesh base (earlier notes) | underlay crossing the ribs | as heavy knit 0.35 | 1.0 | 2.0 | 7–8 | cut-away, hooped flatᵛ | yes ("Solvy")ᵛ | flat-product order |

ˢ = second-hand source (see rules F32, K-rules in section 4, B-rules in section 5).

### Inferences
- `[?]` Martial-arts uniform. No source treats it. A karate or taekwondo jacket in plain heavy cotton or poly-cotton twill should use the "heavy woven" row (the only martial-arts mention found is Madeira's titanium sharp needle for belts, F4). A judo or thick woven-texture jacket (raised "rice-grain" weave) behaves like a textured surface: use the heavy-woven numbers but add the piqué-style second underlay layer (edge run + tatami, or edge + double zigzag under wide satins) so stitches bridge the weave; no topping unless small text sinks. A thin ribbed taekwondo fabric should be treated as medium woven.
- `[?]` One decision order fits all rows: (1) classify the fabric by two properties, stretch (none / some / high) and surface (flat / textured / pile / perforating); (2) stretch sets pull comp, backing type and sewing order; (3) surface sets underlay layers, topping and minimum sizes; (4) thickness and perforation set density and stitch length.
- `[?]` Overlap, minimum satin width and several minimum text heights in the table have no fabric-specific primary source; they are scaled from the rulebook's base values (O2 0.5 mm, P3 1.5 mm) by the same factor the sources apply to pull comp.

### Gaps
- No primary numbers for denim, canvas or twill beyond BERNINA's "woven heavy" row; nothing at all for martial-arts uniforms, in English or Korean (three Korean searches returned only textile-science papers and shop listings).
- Leather numbers are all second-hand (forum refused access; Melco and Groz-Beckert hosts blocked).
- Felt: one sentence from one app.
- Per-fabric overlap values: none found.
- The piqué and fleece density direction is disputed between makers (looser: Wilcom text; tighter: BERNINA table, Impressions).

---

## 3. Caps and beanies

### Takeaway
Every cap source gives the same order — from the brim upward and from the centre outward — and the same reason: the frame grips the cap only at the sweatband, so the crown is loose and slack must be pushed up and out rather than trapped. Height limits cluster at 46–57 mm depending on profile, and the practical ceiling can be computed as crown height minus 25 mm.

### Cited Findings
- H1. IF product is a cap on a cap frame THEN sequence every object "Centered out – Bottom up". — [GUN-HAT](https://s3.amazonaws.com/assets.itemextend.com/gunoldusa/media/documents/Presentation_-_I_Hate_Hats.pdf) `[V]`; same two rules in [MAD-CAP](https://www.madeirausa.com/_resources/common/userfiles/file/Meeting%20the%20Challenge%20Head%20On,%20Embroidering%20on%20Caps.pdf) `[V]`, [RIC-CAP](https://www.youtube.com/watch?v=JJEl1TC66lE) `[V]`, [EL-HAT](https://www.youtube.com/watch?v=YNreQAbrYJ8) `[V]` ("it's always a bottom up rule").
  - WHY (bottom-up): "Cap hoops grip only the base near the bill, so starting at the top means starting at the least stable area." — [IMP-LIDS](https://impressionsmagazine.com/process-technique/working-with-the-limitations-of-lids/16235/) `[V·d]`; the cap hoop "holds the cap by the sweatband, so it's most stable near the brim". — [IMP-CAPLET](https://impressionsmagazine.com/process-technique/digitizing-lettering-for-caps/29138/) `[V·d]`
  - WHY (centre-out): the centre seam makes thread pucker the fabric and leave gaps, especially in fills; pushing away from it lays the cap flatter. — [IMP-LIDS](https://impressionsmagazine.com/process-technique/working-with-the-limitations-of-lids/16235/) `[V·d]`; "The buckling of the cap is mostly in the design, this is why the center out and bottom up is so important to lay the cap out flatter." — [GUN-QA](https://s3.amazonaws.com/assets.itemextend.com/gunoldusa/media/documents/I_Hate_Hats..._Q__A.pdf) `[V]`
  - Demonstration: the same auto-digitized logo sewn top-down / outside-in was clean on a sweatshirt and puckered at the bottom with registration loss on a cap; reversing start/end points to bottom → top and re-sequencing letters from the centre seam outward fixed it with no other change. — [RIC-CAP](https://www.youtube.com/watch?v=JJEl1TC66lE) `[V]`
- H2. IF lettering sits across the centre seam THEN sew from the centre of the word outward; IF it sits on one side panel THEN start at the centre-seam side and work toward the outside seam. — [IMP-CAPLET](https://impressionsmagazine.com/process-technique/digitizing-lettering-for-caps/29138/) `[V·d]`; "Keep script fonts properly sequenced". — [MAD-CAP](https://www.madeirausa.com/_resources/common/userfiles/file/Meeting%20the%20Challenge%20Head%20On,%20Embroidering%20on%20Caps.pdf) `[V]`
- H3. IF a cap design has fills with outlines THEN finish each shape with its own outline before the next (shape 1 + outline 1, …), accepting extra colour stops; IF an outlined shape is large THEN cut the outline into four parts. WHY: less travel and movement between an outline and what it must register to. — [IMP-LIDS](https://impressionsmagazine.com/process-technique/working-with-the-limitations-of-lids/16235/) `[V·d]`; each letter runs "its inside and outline together". — [IMP-CAPLET](https://impressionsmagazine.com/process-technique/digitizing-lettering-for-caps/29138/) `[V·d]`
- H4. Maximum height.
  - Unstructured and low-profile: under 1.8 in (46 mm). Structured mid-profile: under 2 in (51 mm). Pro-style and 5-panel: under 2.25 in (57 mm). "The taller the cap, the larger the design can be." — [GUN-HAT](https://s3.amazonaws.com/assets.itemextend.com/gunoldusa/media/documents/Presentation_-_I_Hate_Hats.pdf) `[V]`
  - Short-face or backward-slanting hats: 2 in high, 3.5–4.5 in wide; average hat 2.25 × 4 in (57 × 102 mm); some large hats 2.5 × 4.5 in (64 × 114 mm). — [IMP-LIDS](https://impressionsmagazine.com/process-technique/working-with-the-limitations-of-lids/16235/) `[V·d]`
  - Computation: usable height = crown height − ½ in at the top − ½ in at the bottom (a 2.5 in crown gives about 1.5 in). — [GUN-QA](https://s3.amazonaws.com/assets.itemextend.com/gunoldusa/media/documents/I_Hate_Hats..._Q__A.pdf) `[V]`. "The lowest you can sew is 0.5 inches from the strap to the needle." — [GUN-HAT](https://s3.amazonaws.com/assets.itemextend.com/gunoldusa/media/documents/Presentation_-_I_Hate_Hats.pdf) `[V]`
  - Six-panel cap: under 2½ in of vertical space but about 6½ in between front-panel seams; military cap as little as 1¼ in. — [EC-HEAD](https://www.erichcampbell.com/designing-headwear/) `[V·d]` (already in earlier notes)
  - 270° frame: about 13 in of turn, 12.5 in (318 mm) sewing width including a 0.5 in margin. — [GUN-HAT](https://s3.amazonaws.com/assets.itemextend.com/gunoldusa/media/documents/Presentation_-_I_Hate_Hats.pdf) `[V]`
  - WHY a ceiling at all: oversized designs stretch the fabric and throw off registration at the top of the crown; one vendor adds that above about 2.25 in the presser foot can strike the frame. — [IMP-CAPLET](https://impressionsmagazine.com/process-technique/digitizing-lettering-for-caps/29138/) `[V·d]`, [ZD-CAP](https://www.youtube.com/watch?v=qr9exFd3p_A) `[V]` (vendor marketing video)
  - Second-hand, same range: standard cap 2.10–2.25 in, low profile 2.0 in; "measure from the bill up to where the cap curves, subtract one inch". — [BERNINA JEI E 16 cap PDF](https://www.bernina.com/bernina/media/Media-Library-BERNINA-International/Kreativwelt/Stickprojekte/JEI-E-16-Cap-Embroidery.pdf) `[S]` (host blocked)
- H5. The seam.
  - IF the first stitches would fall on the centre seam THEN move the start just off the seam line. WHY: the machine begins slowly ("inching") to pick up the bobbin thread, and needle deflection is worst at low speed; cross the seam once at speed. — [GUN-QA](https://s3.amazonaws.com/assets.itemextend.com/gunoldusa/media/documents/I_Hate_Hats..._Q__A.pdf) `[V]`; "Never start from dead center". — [IMP-CAPFUN](https://impressionsmagazine.com/process-technique/custom-cap-machine-embroidery-fundamentals-decorated-apparel/166399/) `[V·d]`
  - IF a satin edge would land exactly on the seam THEN re-kern so the stitches sit fully over the seam or fully to one side. WHY: stitches fall into the seam and the letter looks uneven. Bridging only works if the letter covers the seam completely. — [IMP-CAPLET](https://impressionsmagazine.com/process-technique/digitizing-lettering-for-caps/29138/) `[V·d]`
  - IF six-panel cap THEN add pull compensation ("Plan ahead for seams"); it can also be added at the machine with the SATIN / X-Satin, Y-Satin setting, but that widens every satin, so per-object compensation belongs in the file. — [GUN-HAT](https://s3.amazonaws.com/assets.itemextend.com/gunoldusa/media/documents/Presentation_-_I_Hate_Hats.pdf), [GUN-QA](https://s3.amazonaws.com/assets.itemextend.com/gunoldusa/media/documents/I_Hate_Hats..._Q__A.pdf) `[V]`
  - Reinforced underlay across the seam, or design around it. — [IMP-CAPFUN](https://impressionsmagazine.com/process-technique/custom-cap-machine-embroidery-fundamentals-decorated-apparel/166399/) `[V·d]`
- H6. Small text on caps.
  - No satin text under 5 mm; no satin column under 1 mm; satin outline at least 1 mm wide. Centre-run underlay "almost always", with underlay stitches about 1 mm so they do not poke out; wider letters sew better because they leave room for underlay. Panel lettering stack: manual centre run (tie-in) → contour/edge run → zigzag or double zigzag. — [IMP-CAPLET](https://impressionsmagazine.com/process-technique/digitizing-lettering-for-caps/29138/) `[V·d]`
  - Keep clients at or above ¼ in (6.4 mm) letters; smaller is possible but only in plain block fonts ("a straight Arial Block will sew and look much better than a serif font"). — [GUN-QA](https://s3.amazonaws.com/assets.itemextend.com/gunoldusa/media/documents/I_Hate_Hats..._Q__A.pdf) `[V]`
  - A ⅛ in (3.2 mm) serif font is unreadable; avoid gradients, multilayer outlines and drop shadows, especially on unstructured six-panel caps. — [IMP-CAPDES](https://impressionsmagazine.com/?p=33914) `[V·d]`
- H7. Cap type changes the recipe.
  - Foam-laminated one-piece trucker front: edge-run underlay "pops out the side of the stitches" as the foam sinks, so use zigzag (parallel) underlay only. Unlaminated six-panel "varsity" caps need more underlay for stability. — [EL-HAT](https://www.youtube.com/watch?v=YNreQAbrYJ8) `[V]`
  - Thin unstructured performance caps ("Nike type"): add a tack-down / global underlay over as much of the logo area as possible, double the backing, and refuse 15,000-stitch logos. — [GUN-QA](https://s3.amazonaws.com/assets.itemextend.com/gunoldusa/media/documents/I_Hate_Hats..._Q__A.pdf) `[V]`
  - Oval circles on a cap: add edge-run underlay or pull comp; egg-shaped circles come from the cap's shape, so shrink the design. — [IMP-LIDS](https://impressionsmagazine.com/process-technique/working-with-the-limitations-of-lids/16235/) `[V·d]`
  - A left-chest file does not work on a hat; a flat file can if the fabric is similar; cap digitizing may add stitches, colour stops and trims. — [IMP-LIDS](https://impressionsmagazine.com/process-technique/working-with-the-limitations-of-lids/16235/) `[V·d]`. Wilcom's example: a 12 cm left-chest logo reduced to 5 cm for a cap "will need different stitch density and underlay to prevent the stitches from becoming too compact and bulky". — [WIL-OP](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/properties/properties-7.htm) `[V]`
- H8. Side and back.
  - Side designs: rotate 10–15° before saving to cancel the slope of the side panel; side panels average 3.5 in wide. — [GUN-QA](https://s3.amazonaws.com/assets.itemextend.com/gunoldusa/media/documents/I_Hate_Hats..._Q__A.pdf) `[V]`
  - Back arch above the strap: sewn flat in a round hoop; start from a 107 mm radius; max width 3.25 in in a 12 cm hoop, 4.25 in in a 15 cm hoop. — [IMP-LIDS](https://impressionsmagazine.com/process-technique/working-with-the-limitations-of-lids/16235/) `[V·d]`
- H9. Production settings the file must assume. Backing: one piece of 3–3.5 oz cap tear-away on structured caps, two on unstructured; curve it to the driver; black backing on dark mesh. Needle 75/11 ballpoint for almost everything, 80/12 sharp only on very thick caps ("90% of how it will run is the digitizing, not the needle"). Speed: 500–650 rpm (slides), 600–750 (Q&A), "if you have to sew slower than 500, something is wrong". — [GUN-HAT](https://s3.amazonaws.com/assets.itemextend.com/gunoldusa/media/documents/Presentation_-_I_Hate_Hats.pdf), [GUN-QA](https://s3.amazonaws.com/assets.itemextend.com/gunoldusa/media/documents/I_Hate_Hats..._Q__A.pdf) `[V]`. Madeira: always a sharp point on caps, 650–700 spm, Polyneon 40 with 75/11–80/12, Polyneon 60 with 65/9–75/11, cap backing 2.5 or 3.0 oz, 1 or 2 pieces cut 3.75–4.5 in wide. — [MAD-CAP](https://www.madeirausa.com/_resources/common/userfiles/file/Meeting%20the%20Challenge%20Head%20On,%20Embroidering%20on%20Caps.pdf), [MAD-4F](https://www.madeirausa.com/_resources/common/userfiles/file/4%20Fabrics%20in%2040%20mins.pdf) `[V]` (Gunold and Madeira disagree on ballpoint vs sharp.)
- H10. 3D foam on caps: satin only; close the column ends with "end caps"; "heavy stitch density of 2.0 - 2.5" (Madeira's ⅒ mm units = 0.20–0.25 mm); foam always last; underlay and outlines before the foam goes on; foam colour near the thread colour. — [MAD-CAP](https://www.madeirausa.com/_resources/common/userfiles/file/Meeting%20the%20Challenge%20Head%20On,%20Embroidering%20on%20Caps.pdf), [GUN-HAT](https://s3.amazonaws.com/assets.itemextend.com/gunoldusa/media/documents/Presentation_-_I_Hate_Hats.pdf) `[V]`; UK sheet: density 0.4 → 0.2 mm, longer stitches, looser tension, two foam layers need more pull comp. — [MAD-FL](https://www.madeira.com/fileadmin/user_upload/ecatalog/Madeira_UK/flipchart/content/Flipchart.pdf) `[V]`
- H11. Beanies: "It's not a hat… Hoop it flat! Always use cut-away backing and Solvy." — [GUN-HAT](https://s3.amazonaws.com/assets.itemextend.com/gunoldusa/media/documents/Presentation_-_I_Hate_Hats.pdf) `[V]`; coarse knitwear including hats takes the FG (heavy ball) needle tip. — [MAD-NS](https://www.madeira.com/fileadmin/user_upload/Downloads/Needle_selector/Needle_Konfig_ENG.pdf) `[V]`. (Rib-crossing underlay and mesh base: `expert_blogs_and_magazines.md` lines 358–364.)

### Inferences
- `[?]` A program can implement H1 as a sort key: for a cap, order objects by (distance of the object's lowest point from the brim, then |x − centre|), subject to layer constraints, and set each object's entry point at its bottom-centre-most corner and its exit at its top-outer corner. For lettering, order letters by |x − seam|, alternating sides, never left-to-right.
- `[?]` Height check: `max_height = min(profile limit, crown_height − 25 mm)`; with no cap measurements given, cap the design at 46 mm (unstructured), 51 mm (mid) or 57 mm (pro/5-panel) and warn above it.
- `[?]` Seam rule: for a six-panel cap, no object's first 5–10 stitches and no satin rail may lie within about 1.5 mm of x = centre; shift the start or the letter spacing.
- `[?]` Wilcom's "tighter density" for caps and John Deer's "standard density" are compatible with "less stitch count on thin unstructured caps" only if the cap class is split in two, as in the table in section 2.

### Gaps
- No source gives a numeric pull-compensation or density value specific to caps.
- Melco's "Digitizing for Caps", ASI's "Hat tricks", ZSK's cap blog, Ricoma's cap articles and the BERNINA cap PDF were all on hosts outside this session's network; Japanese and Chinese searches for cap sequencing returned only print-on-demand pages.
- No source states the allowed stitch count for a cap front beyond "not 15,000 on a thin cap".

---

## 4. Knock-down base, water-soluble topping, and when underlay is doubled

### Takeaway
Topping and a stitched base do the same job by different means (hold the pile down so thin stitches stay on top), and makers treat them as partly interchangeable. Underlay is doubled in three situations: wide satins on heavy knit, terry or heavy woven; fills on terry or performance knit; and any fill that has been enlarged.

### Cited Findings
(The recipes for the light mesh / knock-down stitch itself — 2 crossing tatami passes at 45°/135°, 2–4 mm spacing, 1.5–2 mm beyond the design — are already in the rulebook P5/U8 and `expert_blogs_and_magazines.md` lines 357–364. Not repeated.)
- K1. IF fabric has pile or nap (fleece, sweaters, corduroy, terry, velour) THEN water-soluble topping. WHY: stops intricate parts sinking into the pile; it also sharpens designs sewn with thin 60 or 75 wt thread. — [MAD-EZ](https://www.madeirausa.com/_resources/common/userfiles/file/Backing/2021%20EZBT%20Guide.pdf) `[V]`. IF velvet or water is not allowed THEN heat-away film topping. — same `[V]`
- K2. IF small lettering on any fabric THEN topping "to prevent the text from sinking into the fabric"; 20-micron film is the topping grade. — [MAD-FL](https://www.madeira.com/fileadmin/user_upload/ecatalog/Madeira_UK/flipchart/content/Flipchart.pdf) `[V]`
- K3. IF terry and topping is used THEN edge-run underlay may be enough; without it use edge run + double zigzag. — [WIL-CF](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/properties/properties-12.htm) `[V]`
- K4. A knock-down stitch is an added underlay that looks like a tatami; it "doesn't replace" the stabilizer. — [EL-SMALL](https://embroiderylegacy.com/?p=240720) `[V·d]`
- K5. IF lettering goes on fleece, heavy knit or towel THEN minimum letter height about 7.6 mm (0.3 in) without a tack-down base and about 6.4 mm with one. — [Ignition Drawing, Small Lettering Guide](https://www.ignitiondrawing.com/blog/small-lettering-guide-part-1) `[S]` (digitizing company; host blocked, numbers from the search summary)
- K6. Underlay doubled — where the makers do it:
  - wide satin on heavy knit, terry, heavy woven: edge walk + double zigzag (double zigzag stitch 12.7, spacing 5.0). — [BER-ST](https://softwarehelp.bernina.com/en/MainHelp/PART_Digitizing/properties/properties-8.htm) `[V]`
  - fill on terry: two tatami layers. — [BER-ST](https://softwarehelp.bernina.com/en/MainHelp/PART_Digitizing/properties/properties-8.htm) `[V]`
  - large satin objects on terry: "add a double underlay and increase pull compensation, leaving small details untouched". — [WIL-OP](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/properties/properties-7.htm) `[V]`
  - fill on performance knit: 2 layers of open tatami. — [MAD-BB](https://www.madeirausa.com/_resources/common/userfiles/file/2019%20Q2%20Webinar_Backing%20Blunders.pdf) `[V]`
  - any fill enlarged to jacket-back size: "usually a double tatami that is set 90 degrees unto itself". — [IMP-ALIGN](https://impressionsmagazine.com/process-technique/easy-embroidery-alignment/23375/) `[V·d]`
  - thin unstructured caps and stretch denim: a tack-down / laydown under the whole design. — [GUN-QA](https://s3.amazonaws.com/assets.itemextend.com/gunoldusa/media/documents/I_Hate_Hats..._Q__A.pdf), [WIL-CF](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/properties/properties-12.htm) `[V]`
- K7. Underlay is the first remedy, density the last: increasing density is less effective than applying underlay, which flattens nap and stops cover stitches sinking into soft fabric. — [WIL-e4](https://docs.wilcom.com/embroiderystudio/e4/en/MainHelp/Quality/underlays/Stabilizing_with_automatic_underlay.htm) `[V·d]`

### Inferences
- `[?]` Decision rule: IF surface = pile THEN (topping assumed = yes) AND IF any object is narrower than about 2 mm or text is under about 8 mm THEN add a knock-down base under those objects only; IF topping cannot be assumed THEN knock-down under the whole design. This follows K3 (topping lets underlay be reduced) and K5 (the base buys about 1.2 mm of letter height).
- `[?]` "Double" has two meanings that a program must keep apart: a second pass of the same zigzag (satins) and a second tatami layer at 90° (fills).

### Gaps
- No maker states a pile height at which a knock-down becomes mandatory.
- Whether the knock-down should be sewn in the garment colour or the design colour is not stated in anything read this session (the Madeira flipchart's tone-on-tone base, F7, is the nearest).

---

## 5. Backing / stabilizer: the choice, the weights, and what the file may assume

### Takeaway
Makers decide in two steps: fabric construction picks the **type** (unstable or stretchy → cut-away; stable woven → tear-away), and the design's stitch mass picks the **weight**. The file's density and pull-compensation numbers are only valid with the matching backing, so the program should print the assumed backing next to the file.

### Cited Findings
- B1. Type by construction: knit / stretchy / unstable → cut-away; lightly woven, somewhat stable → cut-away (often with a light tear-away); tightly woven, stable → tear-away. — [MAD-BB](https://www.madeirausa.com/_resources/common/userfiles/file/2019%20Q2%20Webinar_Backing%20Blunders.pdf) `[V]`. WHY: tear-aways soften and wash out, so the fabric must carry the design alone afterwards; cut-away "supports the design throughout the life of the garment". — [MAD-EZ](https://www.madeirausa.com/_resources/common/userfiles/file/Backing/2021%20EZBT%20Guide.pdf) `[V]`
- B2. Weight classes (Madeira): cut-away light 1.5 oz, medium 2.0–2.5 oz, heavy 3.0–3.1 oz; tear-away light 1.0 oz, medium 1.5 oz, heavy 1.8–2.0 oz. "For larger and more dense designs, use a heavier backing." — [MAD-EZ](https://www.madeirausa.com/_resources/common/userfiles/file/Backing/2021%20EZBT%20Guide.pdf) `[V]`. A second Madeira chart labels tear-away medium 1.8–2.0 oz and heavy 2.5–3.0 oz. — [MAD-BK](https://www.madeirausa.com/resources/how-to-choose-the-correct-backing/) `[V·d]` (the two Madeira documents differ by one class)
- B3. Stitch count alone does not set the weight: two designs of about 10,000 stitches — a large open one needs less stabilizing, a small one in fill and satin needs more. — [MAD-BB](https://www.madeirausa.com/_resources/common/userfiles/file/2019%20Q2%20Webinar_Backing%20Blunders.pdf) `[V]`. Examples: 6 × 7 in with over 42,000 stitches of fill → heavy; 6 × 12 in with about 22,000 open stitches → lighter. — [IMP-STAB](https://impressionsmagazine.com/process-technique/selecting-correct-embroidery-backing-stabilizer-decorated-apparel-business/39423/) `[V·d]`
- B4. Per-fabric backing list (Madeira 2021 guide). — [MAD-EZ](https://www.madeirausa.com/_resources/common/userfiles/file/Backing/2021%20EZBT%20Guide.pdf) `[V]`

| Fabric | Backing | Topping | Note on the design |
|---|---|---|---|
| Acrylic / waffle knit (sweaters) | medium to heavy cut-away | water-soluble | |
| Broadcloth, dress shirts, linen blend | light or no-show cut-away | – | "Smaller designs work best" |
| Canvas, duck, denim | heavier tear-away for large/dense, lighter for small | – | designs "practically limitless" |
| Corduroy | tear-away | water-soluble | stitches sink between wales |
| Faux leather / vinyl, leather | tear-away (leather: with clamping hoop) | – | "Limit high density designs" (perforation) |
| Fleece | 1–2 pieces light no-show | water-soluble | |
| Jersey | cut-away, weight matched to design | – | |
| Nylon | light cut-away | – | smaller designs, adjusted digitizing |
| Nylon webbing | true wash-away | – | extra digitizing to bridge the open weave |
| Oxford cloth | low-profile medium cut-away | – | |
| Piqué, performance piqué | low-profile medium cut-away | water-soluble | |
| Polyester performance | low-profile medium cut-away + light tear-away | – | "avoid high stitch count/high density" |
| Ripstop | light cut-away | – | |
| Satin | tear-away with adhesive | – | |
| Soft shell | tear-away | – | holds heavier/denser designs |
| Terry cloth | soft tear-away | water-soluble | |
| French terry | medium cut-away | water-soluble | |
| Twill | heavy tear-away | – | |
| Velour | cut-away | water-soluble or heat-away | |
| Velvet | soft tear-away | heat-away | float, do not hoop |
| Waffle weave | soft tear-away | – | |
| Caps | heavy cap tear-away, 1–2 pieces | – | more than one piece brings the cloth closer to the needle plate and reduces needle deflection |

- B5. Can a design be over-stabilized? Yes: bulk and show-through. Under-stabilized: fails after washing (outline no longer covering). Test through at least one laundering cycle. — [Madeira USA backing webinar slides](https://www.madeirausa.com/_resources/common/userfiles/file/2019%20Q2%20Webinar_Backing%20Blunders.pdf) `[V]` (the over/under slides are in a second Madeira deck cached with it; the laundering test is in both)
- B6. The file can be changed to allow a lighter, fully removable backing: reduce stitch count, add underlay to replace top stitches, lighten satin density if the thread matches the fabric colour (napkin example). — [IMP-STAB](https://impressionsmagazine.com/process-technique/selecting-correct-embroidery-backing-stabilizer-decorated-apparel-business/39423/) `[V·d]`
- B7. Backing colour: black or beige under coloured fabric. — [MAD-BK](https://www.madeirausa.com/resources/how-to-choose-the-correct-backing/) `[V·d]`; black tear-away on non-white cap mesh. — [GUN-QA](https://s3.amazonaws.com/assets.itemextend.com/gunoldusa/media/documents/I_Hate_Hats..._Q__A.pdf) `[V]`
- B8. Tear-away must not be torn from very light fabric (it damages the garment): use cut-away on fine materials. Excess stitches damage fabric: "Reduce the amount of underlay and avoid using short stitches or piling too many stitches on the same area." — [MAD-FL](https://www.madeira.com/fileadmin/user_upload/ecatalog/Madeira_UK/flipchart/content/Flipchart.pdf) `[V]`
- B9. Small fonts: at least two layers of stabilizer; with no-show mesh, turn one layer at an angle. — [EL-SMALL](https://embroiderylegacy.com/?p=240720) `[V·d]`

### Inferences
- `[?]` What the file should assume and print: `backing_type` from the fabric's stretch class; `backing_weight` from covered-area stitch density, e.g. light if under about 40 % of the design box is filled, heavy if a 150 × 180 mm box carries more than about 40,000 stitches (B3's two examples scaled) — these thresholds are mine.
- `[?]` If the user declares "tear-away only" on a knit (a common shop habit), the program should not trust its knit numbers: raise pull comp one class and lower density, as B6 suggests in reverse.

### Gaps
- No maker publishes a stitch-count threshold per backing weight (Madeira's slide asks "What is the maximum number of stitches…?" and answers with the open-vs-dense comparison, not a number). Thresholds such as "above 8,000 stitches → 3.0 oz" exist only in retailer blogs already logged in `mascot_and_large_design_benchmarks.md` `[S]`.
- Gunold's and Isacord's stabilizer charts were not found; Madeira's newer "MTS Backing Guide" PDF is on a blocked host.

---

## 6. Size: the same design at 60 mm, 100 mm and 250 mm

### Takeaway
Sources agree that a design is re-digitized, not scaled, when size changes a lot, and they say what changes: stitch *types* step up one class as it grows (run → column, column → fill) and down as it shrinks; fills gain underlay and compensation as they lengthen; and the sewing order switches to centre-out, region by region, once a fill passes about 76 mm. Stitch count does not scale with area.

### Cited Findings
- S1. IF a design is enlarged from left-chest to jacket-back size (example 3.5 in → 17 in) THEN "column stitches become fills, run stitches become columns, and fills need added underlay and pull compensation"; for large columns "think fill rather than split satin stitches". WHY: it "can't be enlarged without distortion, overly long stitches and loss of quality"; longer stitches pull more. — [IMP-ALIGN](https://impressionsmagazine.com/process-technique/easy-embroidery-alignment/23375/) `[V·d]`
- S2. IF a fill is enlarged THEN add a double tatami underlay at 90° to itself and widen the fill for pull; and any outline column must be offset enough to overlap the fill's edge-run underlay. WHY: the lattice holds the fill in place; otherwise the outline pulls away. — [IMP-ALIGN](https://impressionsmagazine.com/process-technique/easy-embroidery-alignment/23375/) `[V·d]`
- S3. Alternative that scales both ways (Caroselli-Barnes): build every fill as three passes at one third density, angle 0° (horizontal), pass 1 top → bottom, pass 2 bottom → top with an edge run, pass 3 top → bottom; a 15,000-stitch fill becomes 3 × 5,000 and the whole design drops "about 30%" because no extra underlay or compensation is added. — [IMP-ALIGN](https://impressionsmagazine.com/process-technique/easy-embroidery-alignment/23375/) `[V·d]` (one author's method; disputed in `expert_blogs_and_magazines.md` line 162)
- S4. Stitch count grows faster than length and slower than area. Wilcom's own measurements: a letter B from 10 mm to 50 mm went 251 → 2,670 stitches (5× size, 10.6× stitches); a tatami square 10 × 10 → 20 × 20 mm went 262 → 771 (4× area, 2.9× stitches); a satin 20 × 3 → 40 × 6 mm went 155 → 375 (2.4×); "Embroidery designs are not infinitely scalable." — [WIL-SC](https://help.wilcom.com/portal/en/kb/articles/stitch-count-scaling) `[V·d]`
- S5. IF a design shrinks (Wilcom's example: 12 cm left-chest → 5 cm on a cap) THEN it "will need different stitch density and underlay to prevent the stitches from becoming too compact and bulky". IF text is under 5 mm THEN centre-run underlay or none, and reduce density: "Less is more when it comes to small lettering." — [WIL-OP](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/properties/properties-7.htm) `[V]`
- S6. Hard limits that scaling runs into: stitch under 0.5 mm → hard knots and thread breaks (1 mm safe, 1.5 mm the author's target); stitch over 7 mm on wearables → snag risk; stitch over 12.1 mm → most machines force a trim. Enlarging succeeds more often than shrinking; at 50 % a file is "too dense", at 200 % it has "loose stitches". No safe percentage is endorsed ("some preach… 10%… others 20%, or 30%"). — [EL-RESIZE](https://embroiderylegacy.com/?p=403722) `[V·d]`
- S7. IF a fill is 76 mm (3 in) or larger on unstable fabric THEN centre-out; smaller fills do not need it. — [MAD-BB](https://www.madeirausa.com/_resources/common/userfiles/file/2019%20Q2%20Webinar_Backing%20Blunders.pdf) `[V]`
- S8. IF a design is large on fleece THEN sew by section, finishing each section's outline before moving on. — [IMP-FLEECE](https://impressionsmagazine.com/?p=16365) `[V·d]`. Same "one quadrant fully" rule for jacket backs, with "a 20 cm fill can push the fabric 2–3 mm": `mascot_and_large_design_benchmarks.md` lines 139–140 `[S]` (retailer blog retelling a video).
- S9. IF the stitch count is too high for the garment (thin knit, cap) THEN move the mass off the garment: sew the design as a badge and attach only its border. Madeira's example: 21,177 stitches in the badge, 2,893 on the garment. — [MAD-MFS](https://www.madeirausa.com/_resources/common/userfiles/file/MFS%20Keep%20Badge%20Business%20in%20Your%20Shop%20Slides.pdf) `[V]`; "High stitch count logo? Consider creating a patch instead". — [MAD-BB](https://www.madeirausa.com/_resources/common/userfiles/file/2019%20Q2%20Webinar_Backing%20Blunders.pdf) `[V]`
- S10. Thread budget for large designs: about 5 m top thread and 3 m bobbin thread per 1,000 stitches. — [MAD-DG](https://www.madeirausa.com/_resources/common/userfiles/file/Digitizing%20Density%20Guide.pdf) `[V]`
- S11. Smallest hoop that fits; "Make sure the hoop is only slightly larger than the design." WHY: fabric must be drum-tight; a loose field moves and distorts. — [MAD-FL](https://www.madeira.com/fileadmin/user_upload/ecatalog/Madeira_UK/flipchart/content/Flipchart.pdf) `[V]`. (The opposite constraint, at least 1 in clearance to the frame, is in `mascot_and_large_design_benchmarks.md` line 273 `[S]`.)
- S12. Two versions when sizes differ: "it's always better to get two versions of the design, one for flats and the other for caps, if they're going to be different sizes, as stretching or shrinking the design usually doesn't lead to great results." — [RIC-CAP](https://www.youtube.com/watch?v=JJEl1TC66lE) `[V]`

### Inferences
`[?]` What the same picture becomes at three sizes, combining S1–S7 with the rulebook's width bands (run < 1 mm, satin 1–7, split satin 7–10, tatami above; P3, U1–U5):

| | 60 mm (cap / small chest) | 100 mm (left chest / standard) | 250 mm (back) |
|---|---|---|---|
| Scale vs 100 mm | 0.6 | 1 | 2.5 |
| A 1.5 mm outline | 0.9 mm → triple run, or drop | satin 1.5 | 3.75 mm satin with edge run + zigzag |
| A 3 mm satin shape | 1.8 mm satin, centre run only | satin 3.0, zigzag | 7.5 mm → split satin or tatami ("think fill") |
| A 12 mm filled shape | 7.2 mm → may become one satin | tatami | 30 mm tatami, edge run + tatami underlay |
| A 30 mm filled shape | 18 mm tatami, edge run only | tatami + tatami underlay | 75 mm: at the centre-out threshold; double tatami underlay at 90°; more pull comp |
| 6 mm text | 3.6 mm → 60 wt thread and 65/9, or simplify to run, or drop | satin text, centre run | 15 mm → satin 2–3 mm strokes, edge run + zigzag |
| Details under 1 mm | removed or merged | run stitch | become 2.5 mm satins — detail that was dropped can come back |
| Density | open satins about 10–25 % on the narrowest columns (earlier notes), no build-up | standard 0.40 | standard; loosen fills to 0.42–0.45 on thick cloth; never add layers |
| Underlay | minimum: centre run or none | per width (U1–U5) | structural: edge run + tatami, doubled under large fills |
| Pull comp | absolute value kept, so it is a larger share of the width | per fabric | raise on fills (long rows pull more) and overlap neighbours more |
| Order | all of one colour may run together; cap rule if on a cap | layer order, fills → details → outlines | region by region, centre-out; each region's outline right after its fill |
| Stitch-count scaling | about 0.4–0.5× the 100 mm file, not 0.36× | 1 | about 4–5×, not 6.25× (S4) |
| Backing | light | per fabric | heavy; cut-away unless heavy stable woven |

- `[?]` Re-digitize rule: regenerate from the artwork at every target size (the rulebook's P7); never scale stitch data. Use the stitch-type table above as the regeneration logic.
- `[?]` "All fills then outlines" is safe only while every fill is shorter than about 76 mm and the fabric is stable; otherwise "area by area".

### Gaps
- No source gives a maximum single-fill size, a stitch-count ceiling per product (other than caps, section 3), or a rule on thread-tension drift over very long fills; nothing was found on distortion near the hoop edge as such.
- Impressions' jacket-back articles remain unreachable (noted in `mascot_and_large_design_benchmarks.md`).
- S1–S3 come from a single article through a digest; the 60/100/250 table is my synthesis and untested.

---

## 7. Patches versus direct-to-garment

### Takeaway
A patch is digitized against a known, stiff base (twill or film plus heavy backing) that is never worn against skin, so it can carry densities and stitch counts a garment cannot; in exchange the edge must be built to survive cutting — full satin border last, over an underlay, overlapping the field.

### Cited Findings
(Border ≥ 3 mm, edge walk + double zigzag, order placement → tack-down → design → border are already rules U4 and 56/64 in earlier notes. New material only.)
- T1. Thread-only emblem: first an outline run to define the shape, then three underlay layers (second = cross-hatch, third = complete), then a fill "to create fabric", then the design on top, then the satin outer edge. "Avoid multiple perforations in the same area." — [MAD-MFS](https://www.madeirausa.com/_resources/common/userfiles/file/MFS%20Keep%20Badge%20Business%20in%20Your%20Shop%20Slides.pdf) `[V]`
- T2. Thread-only emblems use 2 layers of 100-micron badge film hooped alone; appliqué (twill-based) patches use 1 layer; the satin outline is always last because it perforates the film so the patch pops out. — [MAD-EMB](https://www.madeirausa.com/_resources/common/userfiles/file/Madeira_StepbyStep%20Emblem_WEB.pdf) `[V]`
- T3. Digitizer notes for a stitched-background badge: "diagonal lattice grid underlay. Using a density and stitch length of up to 4.0mm. The satin border must have a zig zag underlay and overlap the filled in background by at least 75%. An appliqué stop should be inserted before the satin border is stitched." — [MAD-FL](https://www.madeira.com/fileadmin/user_upload/ecatalog/Madeira_UK/flipchart/content/Flipchart.pdf) `[V]`
- T4. Border density on badge fabrics is raised: 0.40 → 0.35 mm on velvet-type tear-off appliqué fabrics (two border lines 1–2 mm apart, inner one a run or 1.5 mm decorative stitch, outer a satin with zigzag underlay); 0.40 → 0.30 mm on twill-type badge fabrics, with double-zigzag underlay and a run line 2 mm in from the satin's edge. — [MAD-FL](https://www.madeira.com/fileadmin/user_upload/ecatalog/Madeira_UK/flipchart/content/Flipchart.pdf) `[V]`
- T5. Why a patch at all: for items that cannot be hooped, and "where the required design is very heavy and dense or has a stitch count too high to put directly into the garment". — [MAD-EMB](https://www.madeirausa.com/_resources/common/userfiles/file/Madeira_StepbyStep%20Emblem_WEB.pdf) `[V]`
- T6. Sewing a finished patch onto a cap: digitize as appliqué — a little underlay in the centre to tack the cap flat, an outline slightly smaller than the patch as placement, stop, then the sew-down outline. — [GUN-QA](https://s3.amazonaws.com/assets.itemextend.com/gunoldusa/media/documents/I_Hate_Hats..._Q__A.pdf) `[V]`
- T7. Twill patch field: tatami 0.40–0.45 mm with edge-run underlay; 0.35 mm makes the patch curl; cut-away rather than tear-away; over-stretched twill snaps back and puckers the border. — [Embroidery Hoop Store patch article](https://embroideryhoopstore.com/blogs/articles/the-velcro-patch-workflow-that-actually-holds-up-wilcom-digitizing-magnetic-hooping-and-laser-cut-edges-without-merrow-drama) `[S]` (search summary only)

### Inferences
- `[?]` Patch mode for the program: fabric = "heavy woven" row; pull comp at the low end (0.15–0.20); border satin 0.30–0.35 mm, ≥ 3 mm wide, last in sequence, overlapping the field by at least three quarters of its width (T3); no topping; whole-field coverage permitted; minimum text can use the woven limits. Direct-to-garment mode: everything in section 2, and a stitch-count warning by fabric.
- `[?]` A twill-based patch leaves the twill showing as the background colour, so the "field fill" is omitted and only T4's border rules and the design remain; a thread-only patch needs T1's three underlay layers because there is no cloth.

### Gaps
- No source read gives a density or pull-comp figure for the design sewn *inside* a twill patch, or a merrow-imitation ("faux merrow") border recipe; Embrilliance's supplement and Campbell's patch article (already mined) are the nearest.

---

## 8. Garment colour: light thread on dark cloth and the reverse

### Takeaway
Only thin evidence exists. What there is says: light thread on dark cloth needs more cover, and the cover should come from underlay first, then compensation, then density; dark thread on light cloth can run lighter.

### Cited Findings
- C1. Show-through is fixed with underlay before density: applying automatic underlay is more effective than increasing stitch density. — [WIL-e4](https://docs.wilcom.com/embroiderystudio/e4/en/MainHelp/Quality/underlays/Stabilizing_with_automatic_underlay.htm) `[V·d]`
- C2. IF thread colour matches the fabric THEN satin density can be lightened. — [IMP-STAB](https://impressionsmagazine.com/process-technique/selecting-correct-embroidery-backing-stabilizer-decorated-apparel-business/39423/) `[V·d]`
- C3. A sew-out comparison on dark piqué found light thread looked thinner and sank, with the dark ground showing; the author's conclusion is that light thread needs "higher compensation value and higher stitch density", and that light and dark colours deserve separate settings; elsewhere: darker threads need lower density on light cloth than light threads on dark cloth. — [Marina Belova, "Thread color vs the color of the fabric"](https://forum.embroideres.com/articles.html/articles/thread-color-vs-the-color-of-the-fabric-r46) `[S]` (site refused access; from search summaries)
- C4. Tighten tatami from 0.40 to 0.38 mm on dark fabric or fleece, never below 0.35. — `mascot_and_large_design_benchmarks.md` line 152 `[S]`. Dark or striped cloth showing through: a second layer at 90° or a sheet of tear-away floated under the underlay. — `vendor_courses_and_blogs.md` T16 (Hatch) `[S]`
- C5. Colour of the hidden materials follows the garment or the thread: black or beige backing under coloured fabric ([MAD-BK](https://www.madeirausa.com/resources/how-to-choose-the-correct-backing/) `[V·d]`); foam "similar to thread color" ([MAD-CAP](https://www.madeirausa.com/_resources/common/userfiles/file/Meeting%20the%20Challenge%20Head%20On,%20Embroidering%20on%20Caps.pdf) `[V]`); tone-on-tone base fill in the garment colour under small letters ([MAD-FL](https://www.madeira.com/fileadmin/user_upload/ecatalog/Madeira_UK/flipchart/content/Flipchart.pdf) `[V]`).

### Inferences
- `[?]` Rule a program can apply from thread and garment lightness (L* difference): IF thread is much lighter than the garment (ΔL* > about 40) THEN add the cross-direction tatami underlay to fills even when the size rule would skip it, raise pull comp by 0.05–0.10 mm (light objects read thinner), and only then tighten spacing by at most 5 % (0.40 → 0.38). IF thread is darker than the garment THEN defaults, and spacing may open to 0.42–0.45 on fills. IF thread ≈ garment colour (tone-on-tone) THEN open density 10–15 %.
- `[?]` Underlay is sewn in the top thread's colour in every recipe read, so on a dark garment a light underlay is itself the "primer".

### Gaps
- No primary page with numbers for colour-dependent density or compensation; the one detailed article is on a site that refused access. No source says how to order light and dark objects for this reason (the rulebook's O11 stands).

---

## 9. Thread and needle: 40 wt vs 60 wt, needle sizes, what the thin thread changes

### Takeaway
Thin thread is a tool for small text and fine lines only; it changes three numbers — spacing (0.40 → 0.35 for 60 wt, 0.20 for 75 wt), minimum text height (about 6–7 mm → 3 mm → under 3 mm by Madeira UK's figures), and needle (75/11 → 65/9 → 60/8). The needle's point follows the fabric, its size follows the thread.

### Cited Findings
- N1. Point by fabric (Madeira needle selector): R / RS-type sharp for firm closed surfaces such as leather, artificial leather and coated textiles; RG (light ball, "universal") for wovens — "workwear, shirts, quilted jackets, caps, jeans"; FFG (medium ball) for stretch — "polo shirts, stretch sweatshirts and hoodies"; FG (heavy ball) for coarse knitwear — "socks, jumpers, hats, scarves, woollen blankets". — [MAD-NS](https://www.madeira.com/fileadmin/user_upload/Downloads/Needle_selector/Needle_Konfig_ENG.pdf) `[V]`
- N2. Size by thread (same sheet; three tip columns): Polyneon 40: 70/10–75/11 (sharp/universal), 60/8–75/11 (ball tips); Polyneon 60: 65/9, 60/8–65/9; Polyneon 75: 60/8; Classic 40 rayon: 70/10–75/11, 65/9–75/11; Frosted Matt 30: 75/11–80/12; Burmilana 12: 100/16; metallic FS 40: 70/10–75/11, FS 30 / Supertwist 30: 90/14 (large-eye 80/12 alternative). — [MAD-NS](https://www.madeira.com/fileadmin/user_upload/Downloads/Needle_selector/Needle_Konfig_ENG.pdf) `[V]`
- N3. Minimum text by thread: "The smallest text attainable without losing clarity is 6-7mm when using No.40 weight thread and 3mm using No.60. Text less than 3mm is now achievable using Polyneon No.75." Needle 65/9 for No. 60, 60/8 for No. 75. The design "should be digitised specifically for the finer weight thread and any unnecessary stitches removed"; link stitches closest-point, since it takes 6–7 needle movements to pick up the bobbin thread. — [MAD-FL](https://www.madeira.com/fileadmin/user_upload/ecatalog/Madeira_UK/flipchart/content/Flipchart.pdf) `[V]`. Conflict: Madeira's starter flyer (in `europe_and_vendor_manuals.md`) gives 40 wt down to 5 mm; Embroidery Legacy gives 4 mm as the smallest legible, 3 mm sometimes. — [EL-SMALL](https://embroiderylegacy.com/?p=240720) `[V·d]`
- N4. Small-font numbers: 5 mm and up → 75/11; 4 mm → 60 wt with 65/9 (or 75/11); never go below 0.25 mm spacing ("leaves not enough fabric for the stitches to hold onto and will eventually create a hole"); stitch length at least 1 mm; letter openings at least 1 mm; centre run only — "Never use edge run on small letters"; pull comp only "a bit"; slow the machine. — [EL-SMALL](https://embroiderylegacy.com/?p=240720) `[V·d]`
- N5. Where the thin thread is used: "Thinner threads for small letters and fine details" on performance wear and dress shirts (Polyneon 75 on a dress shirt, Burmilana 12 on a work shirt as the two extremes); 60 wt for small letters on badges. — [MAD-4F](https://www.madeirausa.com/_resources/common/userfiles/file/4%20Fabrics%20in%2040%20mins.pdf), [MAD-MFS](https://www.madeirausa.com/_resources/common/userfiles/file/MFS%20Keep%20Badge%20Business%20in%20Your%20Shop%20Slides.pdf) `[V]`. IF no finer thread is available THEN prefer rayon (Classic 40), which is more flexible. — [MAD-FL](https://www.madeira.com/fileadmin/user_upload/ecatalog/Madeira_UK/flipchart/content/Flipchart.pdf) `[V]`
- N6. Needle rules that follow the fabric: ballpoint for knits and for lightly woven shirts; sharp for heavy wovens, caps, vinyl, leather; ballpoint is "not recommended" on heavier wovens (bends, breaks, bruises); a slimmer needle keeps small lettering crisp; change after abrasive goods (canvas bags, caps, nylon); average life about eight hours. — [IMP-NDL](https://impressionsmagazine.com/process-technique/machine-embroidery-needles-explained-shaft-points-size/41135/) `[V·d]`; "Reduce your needle size when embroidering finer fabrics to prevent holes"; titanium needles for caps and over seams. — [MAD-FL](https://www.madeira.com/fileadmin/user_upload/ecatalog/Madeira_UK/flipchart/content/Flipchart.pdf) `[V]`
- N7. Thick thread: 12 wt wool-blend needs spacing widened "from 0.4mm to 1.2mm" (UK sheet; the density table says 0.9), longer stitches, a size 100 needle. — [MAD-FL](https://www.madeira.com/fileadmin/user_upload/ecatalog/Madeira_UK/flipchart/content/Flipchart.pdf), [MAD-DG](https://www.madeirausa.com/_resources/common/userfiles/file/Digitizing%20Density%20Guide.pdf) `[V]`
- N8. Software handles thread weight as an additive spacing offset, not a multiplier: +0.03 for thicker, −0.03 for finer, −0.06 for very fine. — [WIL-AS](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/stitches/stitches-10.htm) `[V]`

### Inferences
- `[?]` Program rule: choose thread per object, not per design. IF text cap-height < 6 mm or a satin < 1.2 mm on 40 wt THEN switch that object to 60 wt: spacing 0.35, minimum satin width 1.0, needle 65/9 (needs its own needle/colour stop); IF text < 3 mm THEN 75 wt, spacing 0.20–0.25, 60/8 — or reject. Everything else stays 40 wt at 0.40.
- `[?]` Madeira's 60 wt spacing (0.35) and Wilcom's offset for "finer" (−0.03 → 0.37) agree within 0.02 mm; Madeira's 75 wt value (0.20) is far tighter than Wilcom's "very fine" offset (−0.06 → 0.34), so the 75 wt number should be a setting, not a constant.
- `[?]` Because point type follows fabric and size follows thread, the output sheet can always name one needle: e.g. piqué + 40 wt → 75/11 medium ball; cap + 40 wt → 75/11–80/12 sharp or titanium; leather → 70/10–80/12 sharp; towel + 40 wt → 75/11 light ball.

### Gaps
- Gunold, Isacord and Groz-Beckert needle/thread charts were not reachable (Groz-Beckert host blocked); Schmetz's "eye 40 % larger than the thread" rule was seen only in a search summary.
- No source read ties 60 wt use to a fabric class beyond "thin fabrics and small letters".

---

### Access notes (apply to all sections)
- Hosts outside this session's network (not read): melco-service.com, melco.zendesk.com, wilcom.com (blog), www.bernina.com, groz-beckert.com, 5240509.app.netsuite.com (Madeira MTS guide), cdn.shopify.com, members.asicentral.com, apparelresources.com, ignitiondrawing.com, awsbusinesstips.blogspot.com, parts.zsk.de, support.ricoma.com, info.ricoma.com, help.printful.com, shop.coldesi.com, manualowl.com.
- Sites that refused automated access (not worked around): forum.embroideres.com (HTTP 403); edutechwiki.unige.ch returned 503.
- YouTube: subtitles were readable for five videos; four others returned nothing (platform block), including "The Takeup Ep. 21: Cap Embroidery Design and Digitizing Considerations".
- Korean: three searches (도복 자수 / 태권도복 등판 자수 / 원단별 자수 펀칭) found no craft source; Japanese and Chinese fabric-table searches returned only print-on-demand and knitting-machine pages. The East-Asian fabric rules already in `east_asia_primary_pages.md` (lines 121, 346–354) remain the only ones.
- Nothing in this note has been sewn.
