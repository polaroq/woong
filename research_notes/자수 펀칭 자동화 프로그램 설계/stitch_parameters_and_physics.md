# Machine-embroidery digitizing: numeric parameters and material physics (자수 펀칭 수치 규칙집)

> **How to read these notes (verification levels).** Research date: 2026-12-25. Direct page fetching was blocked for almost every embroidery site in this session (network allowlist), so most findings come from **search-result excerpts** of the cited page, not from reading the full page.
> - **[V]** = verified by me from the primary artifact (Ink/Stitch source code cloned from GitHub at commit `17704fb`, 2026-12-23; the Gunold "I Hate Hats" PDF; the `pyembroidery` 1.5.1 package from PyPI).
> - **[S]** = taken from a search-engine excerpt/summary of the cited page. Numbers are as quoted there; the surrounding context was not read. Treat as "reported by", and re-check before hard-coding.
> - **[S?]** = the search summary gave the number but did not say unambiguously which of several result URLs it came from; the most probable URL is cited.
> - Units: 1 embroidery point (pt) = 0.1 mm. Inch conversions are mine (1 in = 25.4 mm). "Density" in embroidery software is almost always a **spacing in mm** (smaller = denser), not stitches per area.
> - Every craft source repeats the same caveat: values are starting points to be confirmed by a sew-out on the real fabric + backing.

---

## 1. Stitch types and their valid ranges (run, bean, satin, tatami, maximum stitch length)

### Takeaway
There are three base stitch types — running (런닝), satin (사틴/새틴), tatami/fill (다다미) — and the switch between them is driven by feature width: roughly < 1 mm → run, 1–7 mm (up to ~10–12 mm for non-wearables) → satin, wider → split satin or tatami. The hard machine/file ceiling for a single stitch is 12.1 mm in Tajima DST (12.7 mm in other binary formats); the practical ceiling for garments is 7 mm.

### Cited Findings

**Running stitch (런닝 스티치)**
- Ink/Stitch default running-stitch length is **2.5 mm** (param `running_stitch_length_mm`, default "2.5"); stitch tolerance 0.2 mm; optional random stitch-length jitter default ±10 %; bean stitch is expressed as "bean stitch number of repeats" (default 0; 1 repeat = triple stitch) [V] — [Ink/Stitch source, lib/elements/stroke.py](https://github.com/inkstitch/inkstitch)
- A trade guide calls **2.5 mm** "the gold standard" running-stitch length; another says keep running stitches between **1.25 mm (min) and 7 mm (max)**; another gives **min 0.5 mm** ("shorter than that, machines sew in place and invite thread breaks") [S?] — [Maggie Frame: Mastering the Running Stitch](https://maggieframestore.com/blogs/maggieframe-news/mastering-the-running-stitch-in-machine-embroidery-techniques-and-applications); [Maggie Frame: Stitch types](https://maggieframestore.com/blogs/maggieframe-news/machine-embroidery-stitch-types-a-comprehensive-guide-for-professional-results)
- Embroidery Legacy (John Deer) Digitizing 101 cheat sheet: running stitch **minimum 0.5 mm**; below it thread breaks become likely [S] — [Embroidery Legacy Digitizing 101 Cheat Sheet 2025 (PDF)](https://embroiderylegacy.com/wp-content/uploads/2025/09/Digitizing-101-Cheat-Sheet-2025.pdf); [older CheatSheet.pdf](https://embroiderylegacy.com/wp-content/uploads/2022/03/CheatSheet.pdf)
- Wilcom: "a rule of thumb for standard embroidery thread is **no less than 1 mm stitch length**" [S] — [Wilcom blog: metallic thread tips](https://wilcom.com/resources/blog/tips-and-tricks-to-embroider-with-metallic-thread)
- Korean trade source: 런닝 스티치 기본 수치 **약 2~3 mm**; used for fixing fabric and as 밑바느질 (underlay) [S] — [다음카페 봉제인의쉼터: 다두 기계의 스티치 기법](https://m.cafe.daum.net/bongjaein/8GQY/5?svc=cafeapi)
- A&E (American & Efird) bulletin stitch-count convention: single running line = **12 stitches per inch** (≈ 2.1 mm per stitch); triple-run bean = **37 stitches per inch** [S] — [A&E Technical Bulletin: Common Embroidery Stitch Matrix (2010)](https://www.amefird.com/wp-content/uploads/2010/02/CommonEmbStitchMatrix-2-11-10.pdf)

**Satin stitch (사틴/새틴) width limits**
- Embroidery Legacy cheat sheet: satin **minimum 1 mm**, "safe zone" **1.5 mm**; **1.5–6 mm for wearable garments**, **7–12.1 mm for non-wearables**; "if longer the machine will auto trim the stitches" [S] — [Embroidery Legacy Digitizing 101 Cheat Sheet 2025](https://embroiderylegacy.com/wp-content/uploads/2025/09/Digitizing-101-Cheat-Sheet-2025.pdf)
- Embroidery Legacy's satin article gives a slightly different range: "not recommended to go below **1.5 mm** and not over **10 mm**" [S] — [Embroidery Legacy: Satin stitch explained](https://embroiderylegacy.com/satin-stitch-embroidery-digitizing/)
- Korean trade source: 사틴은 **1 mm 이상 7~8 mm 이하**의 폭에 주로 사용 [S] — [다음카페 봉제인의쉼터](https://m.cafe.daum.net/bongjaein/8GQY/5?svc=cafeapi)
- Korean guide: 새틴 컬럼 폭 **최소 1.0 mm, 권장 1.5 mm 이상**; 자수 디테일 절대 최소 크기 약 1 mm [S] — [vectosolve (ko): 자수 디지타이징](https://vectosolve.com/ko/blog/embroidery-digitizing-image-to-vector)
- US patent text: satin stitches are rarely generated wider than **12 mm** because there are no anchoring points and the thread becomes unstable as width grows [S] — [USPTO 6,253,695 (Method of changing the density of an embroidery stitch group)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6253695)
- Third-party summaries of Wilcom guidance: stay within **~10 mm** satin width; ~12 mm described as the ideal maximum; for wearables 5–7 mm to avoid looping/snagging after laundering [S?] — [Kit Parlor: Maximum satin stitch width – 12.1 mm is a file-format limit](https://kitparlor.com/guides/max-satin-stitch-width/); [Plixa Labs: How wide can a satin stitch be](https://www.plixalabs.com/learn/techniques/how-wide-can-a-satin-stitch-be)
- Customink production rule: a normal satin line needs **≥ 0.05 in (≈ 1.27 mm)** thickness; thinner lines are converted to a single run line [S] — [Custom Ink: Embroidery design tips](https://www.customink.com/help_center/embroidery-design-tips)
- Ink/Stitch project default `min_satin_stroke_width_mm` = **1 mm** (document-level setting for the minimum stroke width treated as satin/zigzag rather than a running stitch) [V] — [Ink/Stitch source, lib/utils/settings.py](https://github.com/inkstitch/inkstitch)

**Auto-split of wide satin**
- Wilcom help recommends an Auto Split length of **7.00 mm** to preserve the satin look; the value may be smaller than the design's general max stitch [S] — [Wilcom ES help: Split satin stitches](https://docs.wilcom.com/embroiderystudio/26/en/OnlineHelp/Quality/quality/Split_satin_stitches.htm); [Wilcom blog: satin & tatami](https://wilcom.com/resources/blog/mastering-basic-stitch-types-satin-stitch-and-tatami-stitch)
- Ink/Stitch satin: `max_stitch_length_mm` has no default (unlimited unless set); split method selectable; "stagger split stitches this many times before repeating" default **4**; optional random split jitter [V] — [Ink/Stitch source, lib/elements/satin_column/satin_column.py](https://github.com/inkstitch/inkstitch)

**Tatami / fill (다다미)**
- Ink/Stitch fill defaults: **row spacing 0.25 mm**, **maximum fill stitch length 4.0 mm**, rows staggered **4** times before repeating, running (travel) stitch length 2.5 mm, underpath on, random stitch-length jitter ±10 % (off by default) [V] — [Ink/Stitch source, lib/elements/fill_stitch.py](https://github.com/inkstitch/inkstitch)
- Ink/Stitch v3.3.0 (2026-07-31) changed the default maximum fill stitch length **from 3 mm to 4 mm** [S] — [Ink/Stitch v3.3.0 release notes](https://inkstitch.org/en/2026-07-31-v3.3.0)
- Wilcom tatami defaults as reported: spacing **0.38 mm** per Wilcom's blog and glossaries, **0.40 mm** per an older Wilcom-9 forum post; stitch length **4 mm**; offset fraction **0.25** (fractions of stitch length); minimum stitch length **0.40 mm** (forum post); "random factor" exists as a percentage [S] — [Wilcom blog: satin & tatami](https://wilcom.com/resources/blog/mastering-basic-stitch-types-satin-stitch-and-tatami-stitch); [Wilcom blog: stitch techniques](https://wilcom.com/resources/blog/embroidery-stitch-techniques); [Usenet thread: Best settings for tatami fills](https://alt.sewing.mach-embroider.narkive.com/mD1Ns95B/best-settings-for-tatami-fills); [Plixa Labs: Tatami stitch](https://www.plixalabs.com/learn/techniques/tatami-stitch)
- Embroidery Legacy cheat sheet: default fill density **0.4 mm**; fill stitch length "**4 mm**" as the recommended floor (many short stitches ripple/"waffle" after laundering); add density for plush fabrics (terry, sherpa fleece) [S] — [Embroidery Legacy cheat sheet 2025](https://embroiderylegacy.com/wp-content/uploads/2025/09/Digitizing-101-Cheat-Sheet-2025.pdf)

**Maximum stitch / jump limits**
- pyembroidery DST writer: `MAX_STITCH_DISTANCE = 121`, `MAX_JUMP_DISTANCE = 121` at `PPMM = 10` → **12.1 mm** per stitch/jump record in Tajima DST; EXP and JEF writers 127 units (**12.7 mm**); PES/PEC 2047 units (204.7 mm) [V] — [pyembroidery 1.5.1 on PyPI](https://pypi.org/project/pyembroidery/)
- Barudan BEKT-S1501CBIII spec: stitch length **0.1–12.7 mm** [S] — [Barudan UK: BEKT-S1501CBIII](https://www.barudan.co.uk/machines/bekt-s1501cbiii-en/)
- DST signals a trim by a short run of consecutive jumps; many machines let the operator set the jump length that triggers a cut (Brother range 5–50 mm) [S] — [Kit Parlor: max satin stitch width](https://kitparlor.com/guides/max-satin-stitch-width/)

### Inferences
- Rule-engine width classifier (synthesis of the above): width < ~1.0 mm → running / bean stitch; 1.0–1.5 mm → satin only with 60 wt thread or accept risk; 1.5–7 mm → satin; 7–12 mm → satin with auto-split at 7 mm (garments) or plain satin (patches/non-wearables); > 12 mm → tatami fill (or split satin). 12.1 mm is the absolute ceiling for DST output.
- Any generated stitch > 12.1 mm must be broken into jump records for DST, so a "satin" wider than 12.1 mm physically cannot be exported as a single stitch.
- The three sets of "defaults" (Ink/Stitch 0.25 mm row spacing; Wilcom 0.38–0.40 mm tatami spacing) are probably not directly comparable because software defines spacing differently (per single row vs. per forward-and-back pair). See §12 for a stitch-count cross-check.

### Gaps
- Wilcom/Hatch/Tajima Pulse/Embird official default tables (run length, tatami offsets, random factor, min stitch) could not be read directly (docs.wilcom.com, embird.net blocked). The 0.38 vs 0.40 mm disagreement is unresolved and may be version-specific.
- No authoritative source found for bean-stitch length conventions or for "random/offset pattern" numeric presets beyond Ink/Stitch (stagger 4) and Wilcom (offset 0.25).

---

## 2. Density (stitch spacing) by thread, stitch type, fabric and layering

### Takeaway
The industry baseline for 40 wt thread is **0.40 mm spacing** for satin and fill (thread makers and software defaults agree); 60 wt uses **~0.35 mm**. Density is loosened (0.45–0.60 mm) for small text, underlying layers, leather and metallic thread, and tightened for foam (≈0.16–0.22 mm) and pile fabrics; stacking full-density layers produces "bulletproof" embroidery and thread/needle breaks.

### Cited Findings
- Madeira USA density chart: **Classic 40 (rayon) 0.40 mm**, needle 65/9–75/11; **Polyneon 40 0.40 mm**, needle 60/8–75/11; **Classic 60 0.35 mm** and **Polyneon 60 0.35 mm**, needle 60/8–65/9 [S] — [Madeira USA Density.pdf](https://www.madeirausa.com/_resources/common/userfiles/file/Resources/TH.Reads/Density.pdf); same figures on [Madeira UK Polyneon page](https://www.madeira.co.uk/embroidery-threads/polyneon/)
- Ink/Stitch satin default zig-zag spacing **0.4 mm peak-to-peak** (`zigzag_spacing_mm`, unit "mm/cycle") [V] — [Ink/Stitch source, satin_column.py](https://github.com/inkstitch/inkstitch)
- Embroidery Legacy: default fill density **0.4 mm** [S] — [Embroidery Legacy cheat sheet 2025](https://embroiderylegacy.com/wp-content/uploads/2025/09/Digitizing-101-Cheat-Sheet-2025.pdf)
- "Standard density in most software is 0.40 mm"; to avoid bulletproof layering, open the **background layer to 0.50–0.60 mm** [S] — [EmbroideryHoopStore: Digitizing that actually stitches out – the 6 rules](https://embroideryhoopstore.com/blogs/articles/digitizing-that-actually-stitches-out-the-6-rules-stitch-length-density-underlay-push-pull-pathing-beginners-miss)
- "Bulletproof" designs = overlapping fills creating extreme density; a common cause of thread and needle breaks; over-dense designs can cut the fabric ("a hole and a patch instead of embroidery") [S] — [Embroidery Legacy: digitizing problems](https://embroiderylegacy.com/embroidery-digitizing-problems-how-to-avoid/); [Echidna: Understanding design density](https://www.echidnasewing.com.au/article/embroidery/understanding-density/)
- Commercial density-limiting tools analyse each design section "looking for stitches that are too close together" and remove hidden stitches under overlaps [S] — [Embrilliance Density Repair Kit](https://embrilliance.com/product/density-repair-kit)
- Small text: open top-stitch density to **0.45–0.50 mm**, remove underlay, use 60 wt thread to stop bunching [S?] — [HTVRONT: fix small lettering](https://www.htvront.com/blogs/tutorials/how-to-fix-small-lettering-on-the-embroidery-machine)
- Melco small-lettering guide: lighten density to about **4.2–4.8 pt (0.42–0.48 mm)** [S] — [Melco Small Lettering Guide (.doc)](https://melco.zendesk.com/hc/en-us/article_attachments/200735289/Small_Lettering_Guide.doc)
- Leather: "standard 0.40 mm spacing will perforate leather and tear it out"; widen to **0.45–0.60 mm**; remove short running stitches to prevent "perforation cuts" [S] — [EmbroideryHoopStore: the 6 rules](https://embroideryhoopstore.com/blogs/articles/digitizing-that-actually-stitches-out-the-6-rules-stitch-length-density-underlay-push-pull-pathing-beginners-miss)
- Metallic: one digitizer opens spacing to **0.60 mm**; another sets run length to **2.8 mm**; a no-reference "density 5.0 → .80" software-specific instruction also appears [S] — [dzgns blog: digitizing for metallic thread (2017)](https://blog.dzgns.com/2017/12/tips-for-digitizing-for-metallic-thread/); [Wilcom blog: metallic thread](https://wilcom.com/resources/blog/tips-and-tricks-to-embroider-with-metallic-thread)
- 3D foam: Wilcom webinar Q&A **0.18 mm**; other digitizers **0.16–0.22 mm**; "standard ≈0.4 mm, foam ≈0.2 mm"; Melco **1.5–1.7 pt (0.15–0.17 mm)** [S] — [Wilcom: Q&A from 3D Puff webinar](https://wilcom.com/resources/blog/qa-from-3d-puff-embroidery-webinar); [Melco: 3D Foam (Puff) overview](https://melco.zendesk.com/hc/en-us/articles/202056099-3D-Foam-Puff-Digitizing-And-Embroidering-Overview); [HoopTalent: 3D digitizing](https://www.hooptalent.com/blogs/news/mastering-3d-embroidery-digitizing-essential-techniques-for-stunning-raised-effects)
- Difficult fabrics (pique, towels): increase underlay (double the normal underlay under satins), raise pull compensation, and raise density by **10–15 %** — but prefer adding underlay/pull comp over density alone [S] — [Impressions: Tips for digitizing and embroidering difficult fabrics](https://impressionsmagazine.com/process-technique/tips-for-digitizing-and-embroidering-difficult-fabrics/27324/)
- Wilcom Auto Fabric logic (qualitative): density loosened on thick/dense fabrics, tightened on sheer/open weaves; stretch knits get slightly lower density + extra pull comp + added zigzag underlay [S] — [Wilcom ES 28 help: About auto fabrics](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/properties/properties-9.htm)
- Generic fabric rule from a retailer guide: dense **0.3–0.4 mm** for thick fabrics, light **0.6–0.7 mm** for stretchy/delicate ones [S] — [Tradie Centre: adjust stitch density](https://www.tradiecentre.com.au/blog/how-to-adjust-stitch-density-with-a-digitizer-for-embroidery)
- Ink/Stitch supports variable density natively: fill `end_row_spacing_mm` (row spacing interpolates from start to end value) and a dedicated linear-gradient fill [V] — [Ink/Stitch source, fill_stitch.py](https://github.com/inkstitch/inkstitch)

### Inferences
- Encode density as a base value per thread (40 wt: 0.40 mm; 60 wt: 0.35 mm) multiplied by modifiers: small text ×1.1–1.25 (0.45–0.50), under-layer ×1.25–1.5 (0.50–0.60), leather ×1.1–1.5, metallic ×1.5 (0.60), foam ×0.4–0.55 (0.16–0.22), pile/terry top layer ×0.85–0.9 (10–15 % denser).
- A "density limiter" pass (count of thread crossings per mm² over the stitch plan, flag/remove hidden stitches) is a recognised post-processing step and should exist in an auto-digitizer.
- I found no sourced numeric rule for "dark thread on light fabric vs. light on dark"; practitioners handle show-through with underlay and +10–15 % density, but that is craft lore here, not a cited number.

### Gaps
- No source found giving an explicit maximum stitches-per-area threshold that defines "bulletproof" (only qualitative).
- No sourced numeric adjustment for contrast (dark-on-light / light-on-dark).
- Madeira metallic (FS/Supertwist) density values not found; Isacord/Amann, Robison-Anton, Gunold density charts not retrieved.

---

## 3. Underlay (언더레이 / 밑바느질): types, selection by width, inset, length, spacing

### Takeaway
Underlay is chosen by column width and fabric: **center run** for narrow columns (≈ < 2–3 mm), **edge run/contour** for mid widths (≈ 2.5–4 mm), **zigzag or double zigzag + edge run** for ≥ 4 mm, and a sparse **tatami/lattice** underlay (≈ 3× the top row spacing, at ~90° to the top stitch angle) under fills. Underlay sits inset ~0.4 mm from the edge and uses 2–3 mm stitch lengths.

### Cited Findings
- Wilcom help: **Center Run** stabilises narrow columns "e.g. **2–3 mm wide**"; **Edge Run** goes around the edge and is used together with zigzag or tatami underlay for large shapes; **Zigzag / Double Zigzag** support wide columns and can be combined with Center Run or Edge Run; normal zigzag runs in a similar direction to the cover satin and can make it "sink", Double Zigzag gives a cross-hatch; tatami underlay settings are stored separately from tatami cover settings [S] — [Wilcom ES 27 help: Zigzag underlay settings](https://docs.wilcom.com/embroiderystudio/27/en/OnlineHelp/Quality/stabilizing/stabilizing-12.htm); [Wilcom ES 26 help: Run stitch underlay settings](https://docs.wilcom.com/embroiderystudio/26/en/OnlineHelp/Quality/underlays/Run_stitch_underlay_settings.htm)
- Wilcom 2006 manual illustrates Edge Run and Center Run underlay with **2.5 mm** stitch length (an example, not stated as default) [S] — [Wilcom 2006 User Manual (idoc.pub copy)](https://idoc.pub/documents/wilcom-2006-user-manual-9n0o15qvr3nv)
- Width thresholds from digitizing guides: **< 2 mm center run; 2.5–3.5 mm (others: 2.5–4 mm) edge run; ≥ 4 mm zigzag + edge run**; another suggests 3–6 mm for edge run + zigzag [S] — [EmbroideryDigitize: underlay guide (2026)](https://www.embroiderydigitize.com/blog/embroidery-underlay-stitches-guide); [DigitizingPatches: underlay explained](https://digitizingpatches.com/blog/embroidery-underlay-explained/); [EmbroidAI: 6 types of underlay](https://www.embroidai.com/blog/types-of-underlay-in-embroidery)
- A Wilcom-focused blog proposes: Center Run up to **~2.5 mm**, add Edge Run from **~4 mm**, Zigzag/Double Zigzag for **6 mm+** [S] — [HoopingStation: Wilcom underlay settings](https://hoopingstation.com/blogs/articles/wilcom-underlay-settings-that-actually-stitch-clean-stop-egg-circles-wavy-satins-and-bulletproof-fills)
- Order: zigzag first, then edge run — otherwise the zigzag pulls the edge run inward [S?] — [EmbroideryDigitize: underlay guide](https://www.embroiderydigitize.com/blog/embroidery-underlay-stitches-guide)
- Ink/Stitch satin underlay defaults (all three types off until enabled): **Center-walk**: stitch length **3 mm**, tolerance 0.2 mm, **repeats 2**, position 50 %. **Contour**: stitch length **3 mm**, **inset 0.4 mm each side** (or proportional %). **Zig-zag**: spacing **3 mm peak-to-peak**; inset default = half of the contour underlay inset (→ 0.2 mm), so zigzag points fall outside the contour underlay but inside the satin edge; max stitch length optional [V] — [Ink/Stitch source, satin_column.py](https://github.com/inkstitch/inkstitch)
- Ink/Stitch fill underlay defaults (**on by default**): angle = **top fill angle + 90°**; row spacing = **3 × top row spacing** (→ 0.75 mm at default 0.25 mm); max stitch length = same as top fill (4 mm); inset default 0 mm [V] — [Ink/Stitch source, fill_stitch.py](https://github.com/inkstitch/inkstitch)
- Lettering underlay by height (Wilcom and Hatch help): **< 5 mm: no underlay; 6–10 mm: center-run; > 10 mm: edge-run** [S] — [Wilcom ES 26 help: Setting lettering underlay](https://docs.wilcom.com/embroiderystudio/26/en/OnlineHelp/Lettering/lettering_advanced/Setting_lettering_underlay.htm); [Hatch help: Lettering underlay](https://hatch.embroideryhelp.net/v3/fr/OnlineHelp/Lettering/lettering/Lettering_underlay.htm)
- Small text: change center-run underlay length from default to **2.0 mm** (6.5 mm curved text example) [S] — [EmbroideryHoopStore: 6.5 mm curved text in Wilcom](https://embroideryhoopstore.com/blogs/articles/digitizing-6-5mm-curved-text-in-wilcom-the-2-0mm-center-run-underlay-fix-cleaner-kerning-and-a-trim-report-card-workflow)
- Small fonts: safest are edge-run or a very light center-run; strong zigzag under tiny text causes "thick, swollen letters and messy edges"; Melco: use Center Walk underlay for small lettering [S] — [Digitizing Buddy: small letters](https://digitizingbuddy.com/digitize-small-letters-for-embroidery/); [Melco: Small Lettering](https://melco.zendesk.com/hc/en-us/articles/202861315-Small-Lettering-Small-Satin-Stitches)
- Fabric dependence (Korean guide): too little underlay on knits lets the design sink into the fabric texture; too much on lightweight fabric makes it stiff and puckered [S] — [vectosolve (ko)](https://vectosolve.com/ko/blog/embroidery-digitizing-image-to-vector)
- Function: edge-run underlay anchors the stitch edges against inward pull/distortion [S] — [Wilcom blog: push and pull compensation](https://wilcom.com/resources/blog/push-and-pull-compensation)
- A&E stitch-count convention: underlay is costed as running stitch or satin stitch counts; e.g. 6–8 mm satin = 175 st/in without vs **200 st/in with underlay** (≈ +14 %); calculators use **+12 %** for underlay [S] — [A&E Common Embroidery Stitch Matrix](https://www.amefird.com/wp-content/uploads/2010/02/CommonEmbStitchMatrix-2-11-10.pdf); [Monterey Company stitch calculator](https://montereycompany.com/embroidery-stitch-calculator/)

### Inferences
- Proposed underlay decision table for a rule engine (synthesis): satin width < 1.5 mm → none or single center run (2.0 mm stitches); 1.5–2.5 mm → center run (×1–2 passes); 2.5–4 mm → edge run (inset 0.4 mm, 2.5–3 mm stitches); 4–7 mm → zigzag (3 mm spacing) then edge run; > 7 mm or stretchy/pile fabric → double zigzag + edge run. Fills: edge run (inset ~0.4–0.6 mm) + lattice at 90° with 3× top spacing; add a second lattice at ±45° for knits/pile.
- Underlay inset must be ≥ pull compensation gain or it peeks out; 0.4 mm inset with 0.2–0.4 mm pull comp is consistent with Ink/Stitch and Wilcom defaults.

### Gaps
- Official Wilcom/Hatch default numbers for each underlay type (length, spacing, margin) were not retrievable; third-party blogs give thresholds, not defaults.
- The 2–3 mm "tatami underlay spacing" figure in the brief could not be sourced; the only verified rule is Ink/Stitch's 3 × top row spacing.
- John Deer / Erich Campbell primary articles on underlay could not be read (embroiderylegacy.com, impressionsmagazine.com blocked).

---

## 4. Pull compensation (당김 보정) and push compensation; overlaps

### Takeaway
Stitches shorten along the thread direction (pull) and the shape grows perpendicular to it (push). Software compensates pull by widening each side by an absolute amount — Wilcom's own table: **0.20 mm woven drill/cotton, 0.35 mm T-shirt, 0.40 mm fleece/jumper, 0.2–0.3 mm lettering** — and handles push by shortening column ends and overlapping neighbours. Knits, pile, caps and long stitches need more; leather/nylon/stable wovens need least.

### Cited Findings
- Wilcom EmbroideryStudio help table: **drills & cotton 0.20 mm; T-shirt 0.35 mm; fleece & jumper 0.40 mm; lettering 0.2–0.3 mm**; appropriate values depend on fabric type (stretchy, pile), hooping (tight/loose) and column width (wide/narrow) [S] — [Wilcom ES 26 help: Apply automatic pull compensation](https://docs.wilcom.com/embroiderystudio/26/en/OnlineHelp/Quality/underlays/Apply_automatic_pull_compensation.htm) (same table reported from Wilcom ES 2006 in [embroideres forum article](https://forum.embroideres.com/articles.html/articles/how-choose-compensation-values-for-machine-embroidery-design-r318/))
- Ink/Stitch: pull compensation is "mm (each side)" and/or "% (each side)", default **0**; documentation example: 0.5 mm → each side 0.5 mm wider, column 1 mm wider in total; tooltip: "Satin stitches pull the fabric together, resulting in a column narrower than you draw" [V] (defaults/tooltips) — [Ink/Stitch source, satin_column.py](https://github.com/inkstitch/inkstitch); [Ink/Stitch satin docs](https://inkstitch.org/docs/stitches/satin-column/) [S]
- Ink/Stitch **push compensation** param (default 0, mm each side): "Shrinks the column at start and/or end" [V] — [Ink/Stitch source, satin_column.py](https://github.com/inkstitch/inkstitch)
- Ink/Stitch fills also take pull compensation (mm and % each side, default 0) and an `expand_mm` param (default 0) for overlap [V] — [Ink/Stitch source, fill_stitch.py](https://github.com/inkstitch/inkstitch)
- Fill stitches exert the greatest amount of pull (Melco) [S] — [Melco knowledge base (cap digitizing)](https://melco.zendesk.com/hc/en-us/articles/115005259426)
- Third-party starting ranges: 0.15–0.20 mm for narrow satin; 0.1–0.2 mm per side on stable wovens; blogs for Hatch: 0.35–0.40 mm cotton/twill, 0.40 mm+ knits; "0.01 in (≈0.25 mm)" with warning not to over-compensate; Hatch default **0.17 mm** often raised to ~0.3 mm+ for terry towelling [S] — [Digitizing Craft: pull compensation](https://www.digitizingcraft.com/blogs/digitizing-tips/what-is-pull-compensation-in-embroidery); [Hatch blog: pull compensation](https://hatchembroidery.com/resources/blog/what-you-need-to-know-about-pull-compensation); [EmbroideryHooping: Hatch auto fabric demystified](https://embroideryhooping.com/blogs/articles/hatch-auto-fabric-demystified-build-a-custom-pique-profile-and-stop-re-setting-everything-every-time)
- Patent description: pull compensation can be entered as a **percentage** by which stitches are lengthened; classic symptom is a filled circle sewing out as an oval [S] — [USPTO 6,253,695](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6253695)
- Melco small lettering: pull offset **1 or 2 pt (0.1–0.2 mm)** depending on height; minimum generated stitch enforced by Pull Comp "Min" = **10 pt (1.0 mm)** [S] — [Melco: Small Lettering](https://melco.zendesk.com/hc/en-us/articles/202861315-Small-Lettering-Small-Satin-Stitches); [Melco: Stitches Too Small](https://www.melco-service.com/source1/Stitches_Too_Small.htm)
- Applique borders: 0.2–0.4 mm pull comp per side so the satin still covers the trimmed edge [S] — [Mavenwright: machine applique guide](https://mavenwright.com/en/stitchkit/guides/machine-applique-embroidery-guide)
- Overlap practice: overlap adjacent areas / sew one colour on top of another rather than relying only on a compensation slider; cut a fill back ~**0.4 mm** from the artwork edge and let the satin border overlap that gap [S] — [mySewnet help: Compensation](https://softwarehelp.mysewnet.com/MSM/120/Digitizing/Topics/Compensation.htm); [HoopingStation: Ink/Stitch push–pull for satin fonts](https://hoopingstation.com/blogs/articles/ink-stitch-push-pull-compensation-for-satin-fonts-the-overlap-trick-that-stops-gaps-plus-underlay-settings-that-actually-matter)
- Terminology conflict: one vendor defines "pull compensation = widen narrow (satin) areas; push compensation = trim wide (fill) areas"; another describes push as the column shortening lengthwise; a third as the column growing/bulging at its ends [S] — [Absolute Digitizing](https://absolutedigitizing.com/understanding-push-and-pull-compensation-in-embroidery-digitizing/); [Impact Digitizing](https://impactdigitizing.com/blog/push-and-pull-compensation-in-embroidery/); [True Digitizing](https://www.truedigitizing.com/blog/mastering-pull-and-push-compensation-in-embroidery-digitizing-a-complete-guide)
- Fabric direction of change (Wilcom Auto Fabric): stretch knits → extra pull comp; pique/polo → wider spacing, heavier underlay, higher pull comp; satin/silk → reduced density and pull comp, minimal underlay. (The search excerpts gave contradictory one-liners for denim/heavy twill — "slightly reduced density and minimal pull comp" vs "wider spacing, heavy underlay, higher pull comp" — unresolved.) [S] — [Wilcom ES 28 help: About auto fabrics](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/properties/properties-9.htm)

### Inferences
- Model: pull acts **along** the stitch direction (ends of each stitch move inward) → widen satin rails / extend fill row ends by `pc_mm` per side; push acts **perpendicular** (first/last rows of a fill and the ends of a satin column bulge outward) → pull the start/end of a column in by ~one stitch spacing-to-0.3 mm (Ink/Stitch push comp) and rely on overlaps.
- Suggested per-side pull-comp presets (synthesis of Wilcom table + blogs): stable woven/twill/denim 0.15–0.20 mm; nylon/leather 0.10–0.20; jersey T-shirt 0.30–0.35; pique 0.30–0.40; fleece/terry/sweater 0.40 (+); caps +0.05–0.10 over the fabric value; small lettering 0.10–0.30. Scale with stitch length (long satin stitches pull more than short ones); percentage mode can supplement absolute mode.
- Overlap rule: neighbours along the pull axis need ≥ 2 × pc overlap; under a satin outline, extend the fill ~0.4–0.5 mm under the border (half the border width is a common upper bound).

### Gaps
- The brief's "0.5–1 mm overlap" figure was not confirmed by any source read; only ~0.4 mm cut-back/overlap and qualitative "overlap" advice were found.
- No source gave pull comp as a function of column width or stitch angle relative to fabric grain/wale numerically.
- Hatch/Wilcom built-in Auto Fabric numeric values per fabric (the definitive preset table) were not retrievable.

---

## 5. Short stitches on curves, corners (mitre/cap/lap), auto-split, stitch angle

### Takeaway
On tight curves and sharp corners the inner edge over-packs; software thins it by pulling alternate stitches back from the inside edge (short stitches) and replaces sharp corners with mitre, cap or lap constructions selected by corner angle. Wide satins are split at ~7 mm. Angle thresholds are software settings, not physical constants.

### Cited Findings
- Ink/Stitch short-stitch defaults: **short stitch inset 15 %** ("Stitches in areas with high density will be inset by this amount") and **short stitch distance 0.25 mm** (inset applied when adjacent stitches on a rail are closer than this) [V] — [Ink/Stitch source, satin_column.py](https://github.com/inkstitch/inkstitch)
- Wilcom: "Use Stitch Effects > Shortening to reduce stitch bunching in tight curves by shortening some stitches on the inside edge"; sharp corners "may cause stitch bunching which can create hard spots in the embroidery and may damage fabric or needle" [S] — [Wilcom manual (pdfcoffee copy)](https://pdfcoffee.com/manual-wilcompdf-pdf-free.html)
- Wilcom Smart Corners defaults as reported by a third-party project that reviewed Wilcom's docs: **cap below 20°, mitre below 45°, lap below 110°** (user-editable; the same page contains a conflicting line, and it explicitly found *no citable source for a satin "break angle"*) [S] — [GitHub KS-Three/EMB-Bot PR #600](https://github.com/KS-Three/EMB-Bot/pull/600)
- Wilcom manual: "Cap below: angle below which to apply capped corners – any corners greater than this are not capped"; lettering has a "Corner Detection Angle" [S] — [Wilcom manual (pdfcoffee copy)](https://pdfcoffee.com/manual-wilcompdf-pdf-free.html)
- Melco warns that short-stitch shortening can itself create stitches that are too small in small lettering / narrow satins → turn short stitches off for small text [S] — [Melco: Stitches Too Small](https://www.melco-service.com/source1/Stitches_Too_Small.htm); [Melco Small Lettering Guide](https://melco.zendesk.com/hc/en-us/article_attachments/200735289/Small_Lettering_Guide.doc)
- Auto Split: 7.00 mm recommended (Wilcom); some digitizers raise it to 10 mm+ for a smoother look on non-wearables [S] — [Wilcom ES help: Split satin stitches](https://docs.wilcom.com/embroiderystudio/26/en/OnlineHelp/Quality/quality/Split_satin_stitches.htm); [zdigitizing: convert tatami to satin in Wilcom](https://zdigitizing.com/convert-tatami-design-to-satin-wilcom-software/)
- Fill underlay perpendicular to the top stitching (attributed to John Deer in a secondary guide; Ink/Stitch implements +90° by default [V]) — [HoopTalent: how to digitize an image](https://www.hooptalent.com/blogs/news/how-to-digitize-an-image-for-embroidery-a-complete-step-by-step-guide); [Ink/Stitch source, fill_stitch.py](https://github.com/inkstitch/inkstitch)
- Ink/Stitch fill default angle **0°**; tartan fill default −45° [V] — [Ink/Stitch source, fill_stitch.py](https://github.com/inkstitch/inkstitch)

### Inferences
- Implementable rule: for each satin rail, if consecutive needle points on the inner rail are < 0.25 mm apart, inset every other stitch by ~15 % of the stitch length (Ink/Stitch behaviour); disable when column width < ~1.5 mm.
- Corner rule (Wilcom-style, to be validated): interior angle < 20° → cap; 20–45° → mitre; 45–110° → lap; > 110° → turn stitches normally.
- Stitch-angle heuristics not found in numeric form: practitioners vary fill angles between adjacent objects for light-reflection contrast and avoid running stitches parallel to knit wales; this remains craft knowledge to encode heuristically.

### Gaps
- Wilcom's official stitch-shortening parameters (e.g., shortening length percentages, fractional spacing) and smart-corner defaults could not be verified from the primary help pages.
- No numeric guidance found on preferred fill angles (e.g., 45°) relative to fabric grain.

---

## 6. Lock/tie stitches, trims, minimum stitch length, small-stitch filtering

### Takeaway
Tie-in/tie-off stitches are sub-millimetre (≈0.7 mm scale) and must be placed before/after every trim; jumps shorter than ~3 mm are generally left untrimmed (no locks), and stitches shorter than ~0.4–0.8 mm are filtered because they cause thread breaks. Each trim costs seconds of machine time, so trims are minimised by pathing.

### Cited Findings
- Ink/Stitch defaults: tack (start) and lock (end) stitch type **"half stitch"** with relative pattern "0 0.5 1 0.5 0", **scale 0.7 mm** (100 %); other built-in lock shapes: arrow, back-and-forth, bowtie, cross, star, simple, triangle, zig-zag, custom; lock stitches can be forced or disabled per object [V] — [Ink/Stitch source, lib/elements/element.py and lib/stitch_plan/lock_stitch.py](https://github.com/inkstitch/inkstitch)
- Ink/Stitch global defaults: **minimum jump stitch length ("collapse length") 3 mm** — "Shorter distances to the next object will have no lock stitches"; **minimum stitch length 0.1 mm** (shorter stitches dropped; lock stitches exempt) [V] — [Ink/Stitch source, lib/utils/settings.py, element.py](https://github.com/inkstitch/inkstitch); [Ink/Stitch docs: lock stitches](https://inkstitch.org/docs/stitches/lock-stitches/) [S]
- mySewnet small-stitch filter default **0.8 mm** (options 0.6 / 1.0 mm); Embroidery Legacy: minimum stitch **0.5 mm**; Wilcom-9 forum: min stitch **0.40 mm**; Wilcom: increase "Minimum Stitch" for dense materials and thick threads [S?] — [StitchTuner: minimum stitch length](https://stitchtuner.com/digitizing/minimum-stitch-length/); [Embroidery Legacy CheatSheet](https://embroiderylegacy.com/wp-content/uploads/2022/03/CheatSheet.pdf); [Usenet: Wilcom tatami settings](https://alt.sewing.mach-embroider.narkive.com/mD1Ns95B/best-settings-for-tatami-fills)
- Trade-glossary definition of a lockstitch: "three or four consecutive stitches of at least a 10-point (1 mm) movement"; other sources describe tie-ins/tie-offs as typically **under 1 mm** [S?] — [VectorDesign: digitizing glossary](https://www.vectordesign.us/embroidery-digitizing-glossary/); [Impact Digitizing: tie-in and tie-off stitches](https://impactdigitizing.com/blog/tie-in-tie-off-stitches-embroidery/)
- Without a tie-off before a trim the thread can pull loose [S] — [Impact Digitizing: tie-in/tie-off](https://impactdigitizing.com/blog/tie-in-tie-off-stitches-embroidery/)
- A DST quality checker flags jumps **> 5 mm** without a trim; machine-side trim trigger length is configurable (Brother 5–50 mm) [S] — [Plixa Labs: DST file analyzer](https://www.plixalabs.com/tools/dst-file-analyzer); [Kit Parlor](https://kitparlor.com/guides/max-satin-stitch-width/)
- pyembroidery encoder exposes `tie_on` / `tie_off` contingencies (default none; `True` = "three small" stitches), `explicit_trim`, `max_stitch`, `max_jump`, and a long-stitch contingency (jump-needle by default) [V] — [pyembroidery 1.5.1](https://pypi.org/project/pyembroidery/)
- Melco: use "Closest Point" connections between letters to cut unnecessary trims [S] — [Melco: Small Lettering](https://melco.zendesk.com/hc/en-us/articles/202861315-Small-Lettering-Small-Satin-Stitches)
- Trim time cost estimates: ~**7 s** average per trim (saving 30–40 min/day); **3–4 s** (Wilcom-affiliated source); 4–8 s; 6–10 s; 2–5 s; a pathing guide values each trim at **~120 stitches** (25 trims ≈ 4 min at 700 spm) [S?] — [Embroidery Legacy: pathing](https://embroiderylegacy.com/pathing-design-embroidery-digitizing/); [Impressions: 5 things to know about your embroidery machine](https://impressionsmagazine.com/embroidery/production/5-things-to-know-about-your-embroidery-machine); [California Digitizing: sequencing & pathing](https://californiadigitizing.com/sequencing-pathing-embroidery-digitizing/); [LindeeG: jump stitches](https://lindeegembroidery.com/blog/item/about-those-dreaded-jump-stitches-2); [ExploreNewMachine (Wilcom reprint): low stitch-count designs](http://explorenewmachine.com/high-impact-low-stitch-count-designs.html)

### Inferences
- Encoder rules: (a) tie-in at every object start following a trim/colour change; tie-off before every trim/colour change/end; lock size ≈ 0.7 mm, hidden inside the object. (b) Connect objects ≤ 3 mm apart with a run/jump and no trim; trim above ~3–5 mm unless the travel can be buried under later stitching. (c) Drop/merge stitches shorter than 0.4–0.5 mm (0.8–1.0 mm for thick thread/dense material), never dropping lock stitches.
- Optimisation objective for sequencing: minimise `stitches + 120 × trims + (colour-change cost)`; trim cost of 3–10 s ≈ 35–120 stitches at 700 spm.

### Gaps
- No machine-maker figure found for colour-change time; one calculator adds ~250 stitch-equivalents per extra colour (see §12).
- Wilcom/Tajima official trim-distance defaults ("trim if jump > X mm") not retrieved.

---

## 7. Lettering rules (글자 자수)

### Takeaway
With standard 40 wt thread and a 75/11 needle, the practical minimum satin-letter height is ~**5–6 mm** (4 mm achievable by experts on stable fabric); below ~4 mm use 60 wt thread with a 65/9 needle (thread-limit ≈ 3 mm), lighter density (0.42–0.50 mm), minimal or no underlay, 0.1–0.3 mm pull comp, and closest-point joins; below that, switch to run-stitch fonts.

### Cited Findings
- Wilcom/Hatch help: lettering **< 5 mm no underlay; 6–10 mm center-run; > 10 mm edge-run**; most embroidery lettering is ≤ 15 mm high with columns < 3 mm wide for normal fonts; dedicated small fonts exist for **≤ 6 mm**, and run-stitch fonts where satin is unsuitable [S] — [Wilcom ES 26 help: Setting lettering underlay](https://docs.wilcom.com/embroiderystudio/26/en/OnlineHelp/Lettering/lettering_advanced/Setting_lettering_underlay.htm); [Hatch help: Lettering underlay](https://hatch.embroideryhelp.net/v3/fr/OnlineHelp/Lettering/lettering/Lettering_underlay.htm)
- Wilcom pull-comp table: lettering **0.2–0.3 mm** [S] — [Wilcom ES 26 help: pull compensation](https://docs.wilcom.com/embroiderystudio/26/en/OnlineHelp/Quality/underlays/Apply_automatic_pull_compensation.htm)
- Needle/thread threshold: lettering **< 4 mm → 65/9 ballpoint + 60 wt thread; ≥ 4 mm → 70/10 ballpoint + regular-weight thread** [S?] — [The Embroidery Coach: small lettering basics](https://www.theembroiderycoach.com/embroidering-small-lettering-the-basics); [smcristall: needles for small lettering](https://www.smcristall.com/what-type-of-needles-to-use-with-small-lettering/)
- "4 mm rule": 40 wt floor at **6 mm**; a skilled digitizer can reach **0.15 in (≈ 4 mm)** depending on fabric; Madeira's ~**3 mm** figure for 60 wt is a thread limit, not a safe logo size [S] — [Brandum: minimum embroidery text size – the 4 mm rule](https://www.brandum.com/how-small-can-embroidered-text-go/)
- Madeira catalogue: metallic FS No. 50 "also suitable for very fine lettering and details"; Polyneon 60 for fine detail [S] — [Madeira product catalogue (PDF copy)](http://digitizing.moonirah.com/wp-content/uploads/2022/05/MADEIRA_Produktkatalog__ENG_ndf.pdf)
- Melco small lettering: Center Walk underlay; pull offset 1–2 pt (0.1–0.2 mm); auto density or lightened density 4.2–4.8 pt (0.42–0.48 mm); smaller needle (65/9); turn off short stitches; Pull Comp Min = 10 pt (1.0 mm minimum stitch/column); closest-point joins; sew speed ≤ 1100 [S] — [Melco: Small Lettering](https://melco.zendesk.com/hc/en-us/articles/202861315-Small-Lettering-Small-Satin-Stitches); [Melco Small Lettering Guide (.doc)](https://melco.zendesk.com/hc/en-us/article_attachments/200735289/Small_Lettering_Guide.doc); [Melco: Stitches Too Small](https://www.melco-service.com/source1/Stitches_Too_Small.htm)
- Column width minimums from third-party guides: ~1 mm (1.2 mm ideal); 1–1.5 mm for satin script; 1.5 mm "to sew cleanly with standard #40" [S] — [Digitemb: small letters](https://digitemb.com/blog/how-to-digitize-small-letters-for-embroidery); [VectorDesign: minimum letter height](https://www.vectordesign.us/small-text-embroidery-minimum-letter-height/)
- Customink: minimum letter height **0.25 in (6.35 mm)**, minimum stroke thickness **0.05 in (1.27 mm)** [S] — [Custom Ink: embroidery design tips](https://www.customink.com/help_center/embroidery-design-tips)
- Korean sources: 최소 글자 높이 보통 **5 mm**, 선 두께 최소 **1.5~2 mm** [S] — [cclim.kr 가방 자수 실무 가이드](https://cclim.kr/blog/9252a93d-e782-4e98-af76-855bded386e7/); 유니폼 자수 5 mm 이상 권장 [S] — [cobaro.co.kr 유니폼 자수 가이드](https://www.cobaro.co.kr/columns/uniform-embroidery-printing-wedding-guide); 대문자 최소 **4.0 mm**, 소문자 **3.0 mm** [S] — [vectosolve (ko)](https://vectosolve.com/ko/blog/embroidery-digitizing-image-to-vector)
- Hangul-specific tool rule: at 5 mm height Hangul strokes are ~0.5 mm, unreadable in satin → **below 6.5 mm switch to triple running stitch**; worked example: a 15 mm Hangul name ≈ **1,600 stitches** (satin 1,072 + underlay 409) [S] (a single tool's own engine measurements) — [jasu.stellalabs.co.kr 자수 가이드](https://jasu.stellalabs.co.kr/guides)
- Ink/Stitch's built-in default lettering font setting is "Ink/Stitch Small Font" [V] — [Ink/Stitch source, lib/utils/settings.py](https://github.com/inkstitch/inkstitch)

### Inferences
- Lettering decision table (synthesis): height ≥ 10 mm → satin, edge-run underlay, 0.40 mm, pc 0.2–0.3; 6–10 mm → satin, center-run (2.0–2.5 mm stitches), 0.40–0.45 mm; 4–6 mm → satin, no underlay or single center run, 0.45–0.50 mm, 60 wt/65/9 recommended, short stitches off, enforce ≥ 1.0 mm stitch; < 4 mm (Latin) or < 6.5 mm (Hangul with dense strokes) → run/triple-run font or reject/enlarge.
- Hangul and Hanja have far more strokes per em-box than Latin capitals, so the Latin "4–5 mm" rules are not transferable; stroke width (≥ 1.0–1.5 mm) is the governing constraint, not height.
- Serif handling: no numeric source found; standard practice (not cited) is to drop or thicken serifs below ~6–8 mm.

### Gaps
- No sourced numeric rule for serifs, letter spacing (kerning expansion for small text), or minimum counter (hole) size.
- No Korean-language professional puncher source with explicit density/pull-comp numbers for Hangul lettering was found.

---

## 8. Fabric-specific presets (density, underlay, pull comp, backing, needle)

### Takeaway
Fabric presets move four knobs together: knits/pile get more pull comp (0.3–0.4 mm), heavier underlay, cutaway backing, ballpoint needles and (for pile) water-soluble topping; stable wovens get ~0.2 mm pull comp, tearaway and sharp/regular points; leather/vinyl/nylon get the lightest density and least compensation. The only first-party numeric table found is Wilcom's pull-comp table; fabric charts from digitizing shops disagree by up to ~0.1 mm.

### Cited Findings
- Wilcom pull-comp table: drill/cotton 0.20 mm; T-shirt 0.35 mm; fleece/jumper 0.40 mm [S] — [Wilcom ES 26 help](https://docs.wilcom.com/embroiderystudio/26/en/OnlineHelp/Quality/underlays/Apply_automatic_pull_compensation.htm)
- Wilcom Auto Fabrics adjust "density, pull, coverage, and underlay structure" per fabric and are a starting point; custom fabrics are defined for four object groups — **Tatami/Program Split, Wide Satin, Narrow Satin, Lettering**; Hatch lists fabrics such as Pure Cotton, Terry Towelling, Fleece, Stretch Knit, Rayon [S] — [Wilcom ES 28: About auto fabrics](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/properties/properties-9.htm); [Wilcom ES 27: Manage fabrics](https://docs.wilcom.com/embroiderystudio/27/en/OnlineHelp/Digitizing/properties/properties-9.htm); [Hatch: Essential Guide to Machine Embroidery (PDF)](https://blog.hatchembroidery.com/wp-content/uploads/2022/04/The-Essential-Guide-to-Machine-Embroidery_Hatch-Embroidery.pdf)
- Chart A (stabilizer | needle | density | pull comp — column meaning inferred from the leather row "0.45–0.50 mm, no fill underlay | 0.10 mm"): **Polo/piqué**: cut-away + water-soluble topping, ballpoint 75/11, 0.38–0.40 mm, 0.30 mm; **Sweatshirt/fleece**: cut-away + WS topping, ballpoint 75/11, 0.38 mm, 0.30 mm; **T-shirt/jersey**: cut-away, ballpoint 75/11, 0.40 mm, 0.25 mm; **Leather/vinyl**: cut-away, sharp 75/11, 0.45–0.50 mm with no fill underlay, 0.10 mm [S?] — [Keoma Kindl: converting images to embroidery](https://keomakindl.com/en/blogs/the-art-of-embroidery-blog/embroidery-digitizing-converting-images)
- Chart B (pull comp | density | underlay | backing·needle·topping; an open-source fabric-aware auto-digitizer built on Ink/Stitch-style units): **Polo/piqué** 0.35 mm, standard density, underlay on, cut-away · 75/11 ballpoint · WS topping; **Towel/terry** 0.3 mm, denser (0.22 mm row spacing), underlay on, tear-away · 75/11 sharp · WS topping; beanie/knit 0.35–0.45 mm with firm cut-away; notes that the software "default (0.17 mm) is not enough for most fabrics" [S?] — [GitHub 9valleb9/embroidery-magic](https://github.com/9valleb9/embroidery-magic)
- Chart C (pull comp | density | note): **Fleece** 0.25–0.35 mm | 0.50–0.60 mm | WS topping required; **Denim** 0.20–0.25 mm | 0.42–0.50 mm | slow to 500–600 SPM; **Nylon/Ripstop** 0.15–0.20 mm | 0.40–0.45 mm | adhesive stabilizer [S?] (source page within a batch of digitizing-shop results; column meaning ambiguous) — [digitizings.com product page](https://digitizings.com/product/fast-reliable-embroidery-digitizing-for-new-york/)
- Denim: tear-away or heavy cut-away, **90/14 sharp**; leather: light tear-away with leather needle 80/12 and low density (conflicts with Chart A's cut-away + sharp 75/11); nylon windbreakers: fewer stitches to limit perforation [S?] — [Sparta Pewter: best fabrics for embroidery](https://www.spartapewter.com/industry-hub/best-fabrics-for-embroidery/); [Infinite Digitizing: best fabric](https://www.infinitedigitizing.com/blog/best-fabric-machine-embroidery/)
- Nylon: "standard density but better stabilization, not lower density" (one source) vs light density with soft underlay (others) [S] — [EmbroideryHoopStore: the 6 rules](https://embroideryhoopstore.com/blogs/articles/digitizing-that-actually-stitches-out-the-6-rules-stitch-length-density-underlay-push-pull-pathing-beginners-miss)
- Pique/towels: increase underlay (double under satins), increase pull comp, +10–15 % density [S] — [Impressions: difficult fabrics](https://impressionsmagazine.com/process-technique/tips-for-digitizing-and-embroidering-difficult-fabrics/27324/)
- Stabilizer rules: knits/stretch → **cutaway**; stable wovens → **tearaway**; anything with pile/nap (terry, fleece, minky) → **water-soluble topping**; towels: medium cutaway ~2.5 oz + topper (others: tearaway + topper) [S] — [Linda's: best stabilizer for embroidery](https://lindas.com/blogs/tips-and-tricks/best-stabilizer-for-embroidery); [Sassy Digitizing: stabilizer guide](https://sassydigitizing.com/blog/embroidery/embroidery-stabilizer-guide); Madeira specifies cut-away for stretchy knits and unstable light wovens [S] — [Cedar Clasp: stabilizer guide](https://www.cedarclasp.com/guides/machine-embroidery-stabilizer-guide)
- Stabilizer weight by stitch count (retailer rule): < 5,000 st → 1.5–2.0 oz; 5,000–10,000 → 2.0–2.5 oz; 10,000–15,000 → 2.5–3.0 oz [S] — [Linda's](https://lindas.com/blogs/tips-and-tricks/best-stabilizer-for-embroidery)
- Gunold (Bill Garvin): beanies are hooped flat — "always use cut-away backing and Solvy (water-soluble topping)"; caps: always use cap backing, **2 layers on unstructured caps**; cap tear-away product is 2.5 oz [V] — [Gunold "I Hate Hats!" presentation (PDF)](https://s3.amazonaws.com/assets.itemextend.com/gunoldusa/media/documents/Presentation_-_I_Hate_Hats.pdf)
- Needle points (Groz-Beckert DB×K5): **RG** point is the standard for most embroidery fabrics and suits wovens and leather (and knits); **FFG** for fine/delicate knits, **FG** for coarser knits; **TR** for open structures (tulle); examples use **Nm 75 for wovens, Nm 65 for knits**; too sharp a point → loop damage/needle cuts; too thin a needle or too large a ball → deflection and uneven embroidery [S] — [Groz-Beckert: Machine needles for single and multihead embroidery (PDF)](https://www.groz-beckert.com/mm/media/en/web/pdf/Machine_needles_for_single_and_multihead_embroidery.pdf); [Kohan Textile Journal: DB×K5](https://kohantextilejournal.com/dbxk5-embroidery-needles-groz-beckert/)

### Inferences
- **Proposed starting preset table (my synthesis of the cited ranges — not a single-source table; validate by sew-out).** Spacing for 40 wt thread; pc = pull comp per side.

| Fabric (원단) | Satin/fill spacing | Pull comp / side | Underlay | Backing / topping | Needle |
|---|---|---|---|---|---|
| Woven twill / drill / cotton | 0.40 mm | 0.20 mm | standard (center/edge run; lattice under fills) | tearaway (or light cutaway) | 75/11 RG/sharp |
| Denim / canvas | 0.40–0.45 | 0.20–0.25 | standard | tearaway or heavy cutaway | 75/11–90/14 sharp |
| Jersey T-shirt | 0.40 | 0.25–0.35 | edge run + zigzag; lattice under fills | cutaway (no-show mesh) | 70/10–75/11 ballpoint (FFG) |
| Pique polo | 0.38–0.40 | 0.30–0.40 | heavier: edge run + double zigzag | cutaway + water-soluble topping | 75/11 ballpoint |
| Performance knit (stretch) | 0.40–0.45 (slightly lighter) | 0.35–0.40 | edge run + zigzag, light | cutaway (light, stable) | 65/9–75/11 ballpoint |
| Fleece / hoodie / sweater | 0.36–0.40 (≤ +10–15 %) | 0.40 | heavy: edge run + double zigzag / double lattice | cutaway + WS topping | 75/11 ballpoint |
| Towel / terry | 0.35–0.40 (denser) | 0.30–0.40 | heavy; optional knock-down fill | tearaway or cutaway ~2.5 oz + WS topping | 75/11–80/12 |
| Structured cap (twill + buckram) | 0.40 | fabric value + ~0.05–0.10 | standard–heavy; center-out/bottom-up | cap tearaway (2 layers if unstructured) | 75/11–80/12 sharp |
| Nylon jacket / ripstop | 0.40–0.45 | 0.15–0.20 | light | cutaway or adhesive; avoid perforation | 65/9–75/11 RG |
| Leather / vinyl | 0.45–0.60 | 0.10–0.15 | none/minimal; no short stitches | cutaway or light tearaway | 75/11–80/12 sharp/leather |

- Wilcom's four-group structure (Tatami / Wide Satin / Narrow Satin / Lettering) is a good schema for a preset table: each fabric row should hold separate values for those four object classes.

### Gaps
- The definitive Wilcom/Hatch Auto Fabric numeric table (per fabric × object class) was not obtainable; it lives in the software's "Manage Auto Fabrics" dialog.
- Performance wear, nylon and leather had only blog-level sources; knock-down stitch spacing for towels (the brief's 1.5–2 mm guess) was not confirmed.
- Chart A/C column semantics are inferred from search excerpts and need verification against the pages.

---

## 9. Cap (모자) digitizing rules

### Takeaway
Caps are sewn on a rotating curved frame with no flat support, so designs must run **center-out and bottom-up**, stay under ~45–57 mm tall depending on crown profile (frame field ≈ 75 mm × 360 mm), keep ≥ 12.7 mm above the brim strap, carry extra pull compensation across the center seam, and be run slower (500–650 rpm vs 650–850 on flats).

### Cited Findings
- Max design height (Gunold/Bill Garvin): **unstructured & low-profile caps < 1.8 in (45.7 mm); structured mid-profile < 2 in (50.8 mm); pro-style & 5-panel < 2.25 in (57.2 mm)**; "the taller the cap, the larger the design can be"; all cap frames sew caps upside down (turn design 180°) [V] — [Gunold "I Hate Hats!" (PDF)](https://s3.amazonaws.com/assets.itemextend.com/gunoldusa/media/documents/Presentation_-_I_Hate_Hats.pdf)
- Sequencing: "**Centered out – Bottom up**" is "the most important step" [V] — [Gunold "I Hate Hats!"](https://s3.amazonaws.com/assets.itemextend.com/gunoldusa/media/documents/Presentation_-_I_Hate_Hats.pdf); Melco: sew from the bottom (bill) toward the crown, and from the center seam toward the sides [S] — [Melco: Digitizing for Caps](https://melco-service.com/source1/Digitizing_for_Caps.htm); ASI: the method keeps the fabric from buckling; it is not always possible to achieve a perfect bottom-up/center-out path [S] — [ASI Central: Hat tricks – embroidery digitizing for caps (2018)](https://members.asicentral.com/news/how-to/march-2018/hat-tricks-embroidery-digitizing-for-caps/)
- Placement: on most cap systems the lowest sewable point is **0.5 in (12.7 mm) from the strap to the needle**; allow room for the presser foot [V] — [Gunold "I Hate Hats!"](https://s3.amazonaws.com/assets.itemextend.com/gunoldusa/media/documents/Presentation_-_I_Hate_Hats.pdf)
- Sewing width: most 270° frames have a **13 in (330 mm) turning area → 12.5 in (317.5 mm) sewing area** including a 0.5 in safety margin [V] — [Gunold "I Hate Hats!"](https://s3.amazonaws.com/assets.itemextend.com/gunoldusa/media/documents/Presentation_-_I_Hate_Hats.pdf)
- Seams: "plan ahead for seams" on 6-panel caps; "adding pull compensation can greatly improve the quality of the sew-out"; back of cap is sewn in a traditional (flat) hoop with arcs curved to fit cap lines [V] — [Gunold "I Hate Hats!"](https://s3.amazonaws.com/assets.itemextend.com/gunoldusa/media/documents/Presentation_-_I_Hate_Hats.pdf)
- Never start from dead center on the seam (puckering) — one guide's caveat; increase compensation for stretchier materials or designs crossing the center seam [S] — [Maggie Frame: cap digitizing techniques](https://maggieframestore.com/fr/blogs/maggieframe-news/master-cap-digitizing-essential-techniques-to-avoid-puckering-breaks-distortion); [Embroidery Legacy: how to digitize a cap](https://embroiderylegacy.com/?p=406413)
- Speed: good production speed on most machines **650–850 rpm**; caps **500–650 rpm**; complex designs and thicker caps slower [V] — [Gunold "I Hate Hats!"](https://s3.amazonaws.com/assets.itemextend.com/gunoldusa/media/documents/Presentation_-_I_Hate_Hats.pdf); machine max on caps **1,000 rpm** (Tajima TMEZ-SC, Barudan) [S] — [Tajima TMEZ-SC](https://www.tajima.com/product/tmez-sc/); [Barudan UK BEKT-S1501CBIII](https://www.barudan.co.uk/machines/bekt-s1501cbiii-en/)
- Puff on caps: foam is always sewn last; tape it in place; clean up with a heat gun [V] — [Gunold "I Hate Hats!"](https://s3.amazonaws.com/assets.itemextend.com/gunoldusa/media/documents/Presentation_-_I_Hate_Hats.pdf)
- Cap frame fields: Tajima TMEZ-SC / TMBP-SC **75 × 360 mm**; SWF **360 × 75 mm**; Barudan **79 × 360 mm** (official UK page; a dealer lists 86 × 360) [S] — see §13 sources
- Korean note: side panels are narrow, so reduce letter height; split long phrases into two lines [S] — [smartmoja.com 모자제작](https://www.smartmoja.com/)

### Inferences
- Cap mode for the program: rotate output 180° if the target machine does not auto-rotate; clamp height (45/50/57 mm by profile); sort objects by angular distance from the center seam then by height from the brim; complete each element (underlay + top + outline) before moving outward — no "all fills, then all outlines" registration-dependent sequencing; add +0.05–0.10 mm pull comp; prefer satin/run detail to large fills.
- Total field height (75–79 mm) is much larger than the usable design height (45–57 mm) because of crown curvature; use the Gunold limits, not the frame field, as the constraint.

### Gaps
- Melco's "Digitizing for Caps" numeric values (column widths, density, stitch lengths) could not be read.
- No numeric source for exact extra pull comp/underlay on caps, or for center-seam bridging (e.g., seam "knock-down" underlay width).

---

## 10. Special techniques (appliqué, 3D puff, metallic, sequins, chenille, gradients, patches)

### Takeaway
Each specialty technique has its own parameter regime: appliqué = placement run → tack-down → 3–5 mm cover satin at 0.35–0.45 mm; 3D foam = 3–11 mm satin at ~0.16–0.22 mm with capped ends, foam ≤ 4–5 mm, sewn last; metallic = lighter density (~0.6 mm), longer stitches, 500–750 spm, larger-eye needle; faux-merrow patch borders = 3–5 mm (up to 6–7 mm) dense satin.

### Cited Findings
**Appliqué (아플리케)**
- Sequence: placement run → tack-down run inside it → satin cover; tack-down inset **~1.5–2 mm inside the final satin edge** [S] — [Sassy Digitizing: appliqué digitizing](https://sassydigitizing.com/blog/digitizing/custom-applique-digitizing-and-fabric-patches)
- Cover satin width: typically **3–4 mm**, up to ~**5 mm** on fraying or lofty fabrics (fleece); another guide 3.5–5.0 mm; another 2–3 mm as minimum [S] — [Mavenwright: machine appliqué guide](https://mavenwright.com/en/stitchkit/guides/machine-applique-embroidery-guide); [EmbDesignTube: why appliqué designs fray](https://embdesigntube.com/en-gb/blog/why-applique-designs-fray-wrong-edge-settings)
- Cover density **0.35–0.45 mm**; patch-specific 0.36–0.38 mm; another 0.40–0.42 mm with center-walk underlay; pull comp 0.2–0.4 mm per side [S] — [Mavenwright](https://mavenwright.com/en/stitchkit/guides/machine-applique-embroidery-guide); [Maggie Frame: make your own embroidered patch](https://maggieframestore.com/blogs/maggieframe-news/make-your-own-embroidered-patch-step-by-step-professional-guide)

**Patches / faux-merrow border**
- Dense satin border about **3–5 mm**; one guide uses a **6–7 mm** satin with layered bean-stitch edges for a rounded merrowed look [S] — [EmbroideryHooping: Embrilliance Merrowly faux-merrow patches](https://embroideryhooping.com/blogs/articles/embrilliance-merrowly-add-on-create-faux-merrow-patches-fast-and-set-them-up-to-stitch-cleanly); [Maggie Frame: patch guide](https://maggieframestore.com/blogs/maggieframe-news/make-your-own-embroidered-patch-step-by-step-professional-guide)

**3D puff / foam (입체 자수)**
- Melco: satin column width **30–110 pt (3–11 mm)**; density **1.5–1.7 pt (0.15–0.17 mm)**; cap the ends of satin columns; ~3 pt density for the walk stitch connecting caps; do not use automatic underlay — manually add edge-walk or center-walk; foam **≤ 5 mm** [S] — [Melco: 3D Foam (Puff) overview](https://melco.zendesk.com/hc/en-us/articles/202056099-3D-Foam-Puff-Digitizing-And-Embroidering-Overview)
- Wilcom webinar Q&A: density **0.18 mm**, **no underlay**; best-case minimum column **3 mm** (2 mm can work but may compress the foam); foam over **4 mm** not recommended [S] — [Wilcom: Q&A from 3D Puff webinar](https://wilcom.com/resources/blog/qa-from-3d-puff-embroidery-webinar)
- Other digitizers: density 0.16–0.22 mm; "normal ≈ 0.4 mm, foam ≈ 0.2 mm"; minimum 5–7 mm for a reliable raised effect; keep columns under 7 mm, or up to ~12 mm ("some machines such as Tajima can go as wide as 21 mm, but our rule of thumb is 12 mm") [S] — [HoopTalent: 3D digitizing](https://www.hooptalent.com/blogs/news/mastering-3d-embroidery-digitizing-essential-techniques-for-stunning-raised-effects); [Ignition Drawing: 3D puff part 4](https://www.ignitiondrawing.com/blog/working-with-3d-puff-embroidery-part-4); [Mega Digitizing: column width for 3D puff](https://www.megadigitizing.com/blog/what-column-is-suitable-for-3d-puff/)
- Foam is sewn last, taped in place, cleaned with a heat gun [V] — [Gunold "I Hate Hats!"](https://s3.amazonaws.com/assets.itemextend.com/gunoldusa/media/documents/Presentation_-_I_Hate_Hats.pdf)

**Metallic thread (메탈릭사)**
- Lower density (e.g., 0.60 mm spacing), longer stitches (run 2.8 mm), larger and rounded shapes; speeds 500–650 / 300–600 / 650–750 spm (sources differ); needles 80/12 or 90/14 for Supertwist #30, or metallic/topstitch needles with larger eye (90/14–100/16); tension advice conflicts (lower vs slightly higher) [S] — [Madeira USA: 5 pro tips for Supertwist metallic](https://www.madeirausa.com/education/blog/5-pro-tips-for-embroidering-with-supertwist-metallic-thread/); [dzgns: digitizing for metallic thread](https://blog.dzgns.com/2017/12/tips-for-digitizing-for-metallic-thread/); [Wilcom: metallic thread tips](https://wilcom.com/resources/blog/tips-and-tricks-to-embroider-with-metallic-thread); [Maggie Frame: metallic thread](https://maggieframestore.com/blogs/maggieframe-news/machine-embroidery-metallic-thread-expert-tips-for-smooth-stitching)

**Sequins (스팽글)**
- Round sequins roughly **3–9 mm** on standard devices (3, 4, 5, 7, 9 mm common); the file is built for a specific sequin size and must match the sequins loaded on device A/B; Wilcom auto-generates connecting and fixing stitches with selectable fixing patterns (sized around the sequin with a margin, or independently from center); formats without sequin capability save only the fixing stitches [S] — [DAX Show: sequin embroidery](https://daxshow.com/page/sequin-embroidery/); [Wilcom ES 28: digitize sequin runs](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Mixed/sequin_basics/sequin_basics-9.htm); [Plixa Labs: sequin embroidery files](https://www.plixalabs.com/learn/specialty-embroidery/sequin-embroidery-files)
- pyembroidery DST writer encodes sequin commands natively ("sequin utilize"); PES/JEF/EXP writers convert sequins to jumps [V] — [pyembroidery 1.5.1](https://pypi.org/project/pyembroidery/)

**Chenille (셔닐: moss/chain)**
- Needle height controls moss loop height and chain width; stitch length also changes loop height/chain width (more effect on chain); moss for dense fills, chain for borders/runs and for travelling under moss; Tajima TMCE-600 uses single stop codes to switch chain/moss [S] — [Wilcom Chenille Supplement (ES 2025/28)](https://docs.wilcom.com/embroiderystudio/28/en/downloads/ChenilleSupplement.pdf); [Plixa Labs: chenille embroidery](https://www.plixalabs.com/learn/specialty-embroidery/what-is-chenille-embroidery)

**Gradient / blending / photo-stitch**
- Ink/Stitch implements variable density via `end_row_spacing_mm` and a linear-gradient fill, plus meander, contour, guided, circular, tartan and cross-stitch fills (cross-stitch pattern size default 3 mm, max cross-stitch length 11 mm) [V] — [Ink/Stitch source, fill_stitch.py and lib/stitches/](https://github.com/inkstitch/inkstitch)

### Inferences
- Foam preset: satin only, width 3–11 mm, spacing 0.16–0.20 mm, underlay off (or one manual center/edge walk), end caps (short perpendicular satin at open ends) at ~0.3 mm, auto-split off, run after all flat embroidery; needle penetrations at the edge perforate the foam so density is what cuts it cleanly — do not reduce.
- Appliqué preset: placement run (2.5 mm), stop, tack-down (run or zigzag) inset 1.5–2 mm from the outer satin edge, stop/trim, cover satin 3.5–4 mm at 0.40 mm with edge-run/center-walk underlay, pc 0.2–0.4 mm.
- Photo-stitch and colour blending are algorithm topics (other researchers); the parameter hook is per-region row spacing from ~0.4 mm (solid) to ~1–3 mm (open) with layered angles.

### Gaps
- No sourced numeric parameters for chenille stitch length/loop height, sequin fixing-stitch geometry, or photo-stitch densities.
- Madeira "Success with 3D Foam" could not be read; Gunold/Madeira foam thickness SKUs (commonly 2–6 mm) not confirmed.
- Wilcom "accordion spacing" default values not found.

---

## 11. Thread and needle facts; thread-colour matching

### Takeaway
Standard embroidery thread is 40 wt polyester or rayon (Isacord 40 = Tex 27), digitized at 0.40 mm with 65/9–75/11 needles; 60 wt at 0.35 mm with 60/8–65/9 needles; heavy/metallic threads need 80/12–100/16. Colour matching from RGB/Pantone is done by nearest-colour search (ΔE in CIELAB) against manufacturer palettes, then verified against physical spools.

### Cited Findings
- Madeira thread ↔ needle (starter flyer): 12 wt → 100/16; 30 wt → 75/11; **40 wt → 65/9–75/11**; **60 wt → 60/8–65/9**; "65 to 75 needles work for most applications" [S] — [Madeira Starter Flyer (PDF)](https://www.madeira.com/fileadmin/user_upload/Downloads/Flyer/StarterFlyer_EN.pdf)
- Madeira density chart also lists heavy threads: 90/14 for CR 20 and FS 30 (FS 30: 80/12–90/14); Supertwist-type metallics with 80/12 or metallic needle; Polyneon 60: 65/9 or 70/10 per Madeira USA [S] — [Madeira USA Density.pdf](https://www.madeirausa.com/_resources/common/userfiles/file/Resources/TH.Reads/Density.pdf); [Madeira USA: about embroidery thread](https://www.madeirausa.com/about-madeira-usa-embroidery-thread.aspx); [Buckets of Ink: embroidery thread](https://www.bucketsofink.com/page/embroidery-thread-embroidery)
- Isacord 40 is sold as **40 wt / Tex 27** polyester (5,000 m cones) [S] — [WAWAK: Isacord 40 wt Tex 27](https://www.wawak.com/thread/thread-by-use/embroidery/isacord-40-wt-polyester-embroidery-thread-tex-27/)
- Thread consumption: about **6.0 m of thread per 1,000 stitches** (Coats); A&E recommends adding a **10–15 % waste factor** [S] — [Coats: Discovering your embroidery solution](https://www.coats.com/en-us/info-hub/discovering-your-embroidery-solution/); [A&E: Estimating thread consumption](https://www.amefird.com/wp-content/uploads/2010/01/Estimating-Thread-Consumption-2-4-10.pdf)
- Needle system for commercial multi-heads: **DB×K5** (large eye; Groz-Beckert RG/FFG/FG/TR points), Nm 65–75 typical [S] — [Groz-Beckert embroidery needles PDF](https://www.groz-beckert.com/mm/media/en/web/pdf/Machine_needles_for_single_and_multihead_embroidery.pdf)
- Ink/Stitch thread matching [V]: converts sRGB to CIELAB and picks the nearest palette thread by **ΔE CIE1994 with K_L = 2** (textile weighting); ships **75 thread palettes** including Madeira Polyneon/Rayon/Matt/Burmilana, Isacord Polyester, Robison-Anton Polyester/Rayon, Marathon Polyester/Rayon, Gunold Polyester, Coats Alcazar/Sylko, Brother, Janome, Sulky, Floriani, Fil-Tec Glide, Mettler, Aurifil, DMC, RAL — [Ink/Stitch source, lib/threads/palette.py and palettes/](https://github.com/inkstitch/inkstitch)
- Conversion tools: cross-brand charts for 31 thread lines; Pantone-to-Madeira tables (one claims 735 PMS colours matched to Polyneon 40/Classic 40); tools using Delta-E scoring with top-5 alternatives; licensed Pantone libraries are generally not included — a HEX/RGB value is needed; always verify against physical spools [S] — [AB Digitizing: thread conversion chart](https://abdigitizing.com/tools/thread-color-converter/); [Buckets of Ink: Pantone to Madeira chart](https://www.bucketsofink.com/page/embroidery/thread-conversion-chart); [Broidry: Madeira↔Isacord converter](https://broidry.com/tools/thread-color-converter)

### Inferences
- Physical cross-check: a 0.40 mm peak-to-peak satin lays two thread lines per 0.40 mm, i.e. one thread every ~0.20 mm, which implies a 40 wt thread covers ~0.2 mm when flattened; 60 wt at 0.35 mm → ~0.175 mm. (Derived from the density charts; a manufacturer diameter figure was not found.)
- Colour pipeline for the program: quantise artwork colours → convert to CIELAB → nearest thread by CIE94 (K_L = 2) or CIEDE2000 within the customer's thread brand → output top-N alternatives and the colour sequence sheet; Ink/Stitch's bundled .gpl palettes are a ready data source (check licensing).
- Korean market: no Korean thread-brand palette appears in Ink/Stitch's 75 palettes; Marathon, Madeira, Isacord and Robison-Anton palettes are available.

### Gaps
- No reliable source for 40 wt thread diameter in mm or dtex (one low-quality page claims 0.10–0.12 mm — unverified); "135 dtex × 2" was not confirmed by search.
- No Korean thread brand/colour-card information was found.
- Schmetz/Organ charts were not retrieved; ballpoint-vs-sharp guidance comes from Groz-Beckert and blogs only.

---

## 12. Production economics: speed, trims, stitch-count norms and estimation formulas

### Takeaway
Commercial heads run at up to 1,000–1,300 spm but typical production is 650–850 spm (500–650 on caps); a left-chest logo is ~5,000–12,000 stitches and a jacket back 30,000–80,000. Estimating rules: fill ≈ 1,000–2,000 stitches/in² (1.5–3.1 st/mm²), satin ≈ 125–200 stitches per linear inch (4.9–7.9 st/mm), run ≈ 12 st/in, underlay +12–15 %, each trim ≈ 3–10 s (≈ 120 stitches).

### Cited Findings
- A&E stitch matrix: fill at normal density with 6 mm stitch = **1,000 stitches/in²**; with 4 mm stitch = **1,500 stitches/in²**; satin: 1 mm wide = **100 st/running inch**, 2–3 mm = **125**, 6–8 mm = **175** (200 with underlay); single run 12/in; triple bean 37/in [S] — [A&E Common Embroidery Stitch Matrix (2010)](https://www.amefird.com/wp-content/uploads/2010/02/CommonEmbStitchMatrix-2-11-10.pdf); [alternate version](https://www.amefird.com/wp-content/uploads/2010/02/CommonEmbStitchMatrix-2-11-101.pdf)
- Coats benchmarks: fill ≈ **1,250 stitches/in²**; satin ≈ **200 stitches/linear inch**; ~6.0 m thread per 1,000 stitches [S] — [Coats: Discovering your embroidery solution](https://www.coats.com/en-us/info-hub/discovering-your-embroidery-solution/)
- Calculator conventions (wide spread): fill 800–1,500 / 1,000–1,500 / 1,500–2,200 / 1,250–2,100 stitches/in²; satin ~150 st/linear inch; lettering ~100 stitches per letter at ≥ 12 mm; underlay **+12 %**; ~**250 stitches** added per extra thread colour; production assumed 1,000 spm [S] — [Medium/JA Digitizing: how to calculate stitch counts](https://medium.com/@jadigitizing/how-to-calculate-stitch-counts-e67c546d6f6e); [Monterey Company calculator](https://montereycompany.com/embroidery-stitch-calculator/); [Embroideryli: stitch count estimation](https://embroideryli.com/learn/stitch-count-estimation); [All County Apparel estimator](https://allcountyapparel.com/free-stitch-count-estimator/)
- Typical design totals: left chest **5,000–12,000**; jacket back **30,000–80,000**; a 3.5 × 2 in chest logo at 60 % coverage ≈ 7,100 stitches [S] — [Embroideryli](https://embroideryli.com/learn/stitch-count-estimation); [Monterey Company calculator](https://montereycompany.com/embroidery-stitch-calculator/)
- Speeds: production 650–850 rpm flats, 500–650 rpm caps (Gunold) [V] — [Gunold "I Hate Hats!"](https://s3.amazonaws.com/assets.itemextend.com/gunoldusa/media/documents/Presentation_-_I_Hate_Hats.pdf); machine maxima: Tajima TMEZ-SC 1,200 rpm (caps 1,000); Barudan BEKT-S1501CBIII 200–1,300 rpm (cap frame 200–1,000); SWF KX/ES/MAS 1,200 [S] — [Tajima TMEZ-SC](https://www.tajima.com/product/tmez-sc/); [Barudan UK](https://www.barudan.co.uk/machines/bekt-s1501cbiii-en/); [SignWarehouse: SWF KX-T1501](https://signwarehouse.com/products/swf-kx-t1501-embroidery-machine)
- Trim cost: 3–4 s / ~7 s / 4–8 s / 6–10 s / 2–5 s per trim depending on source and machine; ≈ 120 stitch-equivalents per trim; example redesign cut trims from 31 to 8 [S?] — sources in §6; [ExploreNewMachine (Wilcom reprint)](http://explorenewmachine.com/high-impact-low-stitch-count-designs.html)
- Denim suggestion to slow to 500–600 spm; metallic 300–750 spm; small lettering ≤ 1,100 (Melco) [S] — see §8, §10, §7 sources

### Inferences
- Geometric formulas (mine) and cross-check: satin stitches ≈ 2 × length / spacing → at 0.40 mm peak-to-peak = 5.0 st/mm = **127 st/in**, matching A&E's 125/in for 2–3 mm columns; narrower/sparser 1 mm columns at 100/in imply ~0.5 mm spacing; 175–200/in for 6–8 mm implies added underlay/split penetrations.
- Fill stitches ≈ area / (row pitch × stitch length): Ink/Stitch defaults (0.25 mm × 4 mm) give ≈ 645 st/in² (860 at the old 3 mm length) before underlay and edge shortening; a 0.20 mm effective row pitch with 4 mm stitches gives ≈ 806 st/in². Industry rules of thumb (1,000–2,000/in²) are higher because they bundle underlay, shorter real stitch lengths (3–3.5 mm), edge travel and shop pricing margins — so compute counts from the actual stitch plan and use rules of thumb only for quoting.
- Run-time model: `minutes ≈ stitches / spm_effective + trims × (3–10 s) + colour_changes × t_cc`; with 700 spm, an 8,000-stitch chest logo with 10 trims ≈ 11.4 + ~1 min.

### Gaps
- No machine-maker data for colour-change time; multi-head throughput modelling not covered.
- Stitch-count norms are US-centric quoting conventions; no Korean pricing convention (e.g., price per 1,000 침/땀) was found with a citable source.

---

## 13. Hoop sizes / embroidery fields that bound the design

### Takeaway
Typical commercial single-head tubular fields are **360 × 500 mm** (Tajima, Barudan) or **520 × 360 mm** (SWF full-size), compact heads ~460 × 300 mm, cap frames **75–79 mm × 360 mm**, and the Brother PR1055X tops out at 360 × 200 mm; the usable design size is smaller (hoop margin, cap crown curvature).

### Cited Findings
- Tajima TMEZ-SC / TMBP-SC1501: flat/tubular field **360 × 500 mm (14.2 × 19.7 in)**; cap field **75 × 360 mm (3 × 14.2 in)**; max 1,200 rpm (caps 1,000); up to 15 needles; Tajima notes actual field and speed vary with item, model and conditions [S] — [Tajima TMEZ-SC product page](https://www.tajima.com/product/tmez-sc/); [RB Digital: TMEZ-SC1501](https://rbdigital.ca/products/tajima-tmez-sc1501-single-head-embroidery-machine); [Impressions: Hirsch Tajima TMBP-SC1501](https://impressionsmagazine.com/products/embroidery/hirsch-tajima-tmbp-sc1501/)
- Barudan BEKT-S1501CBIII: field **360 × 500 mm** (V1200 variant 360 × 1200); 15 needles; 200–1,300 rpm (cap 200–1,000); cap frame **79 × 360 mm** per Barudan UK vs **86 × 360 mm** per a dealer; stitch length 0.1–12.7 mm [S] — [Barudan UK: BEKT-S1501CBIII](https://www.barudan.co.uk/machines/bekt-s1501cbiii-en/); [Barudan UK: V1200](https://www.barudan.co.uk/machines/bekt-s1501cbiii-v1200/); [Alborj catalogue](https://alborj.com/pages/catalogue/barudan-bekt-s1501cbiii)
- SWF (썬스타 계열 SWF 브랜드) single heads, 15 needles: **KX-T1501** and **ES-T1501** border/tubular field **520 × 360 mm**, cap field **360 × 75 mm**, max 1,200 spm; compact **MAS-15** tubular **460 × 300 mm**, cap 360 × 75 mm [S] (dealer listings) — [SignWarehouse: SWF KX-T1501](https://signwarehouse.com/products/swf-kx-t1501-embroidery-machine); [Stitch It International: SWF ES-T1501](https://stitchitintl.com/products/swf-es-t1501); [SewingMachinesPlus: SWF MAS-15](https://sewingmachinesplus.com/products/swf-mas-15)
- Brother PR1055X (10-needle): maximum embroidery area **14 × 8 in (360 × 200 mm)** [S] — [Brother USA: PR1055X](https://www.brother-usa.com/p/sewing-embroidery/PR1055X); [Fabric Mouse listing](https://fabricmouse.co.uk/products/brother-pr1055x-multi-needle-embroidery-machine)
- Cap usable area: 270° frames ≈ 12.5 in (317.5 mm) wide sewing area; design height limits 45.7–57.2 mm; lowest stitch 12.7 mm above strap [V] — [Gunold "I Hate Hats!"](https://s3.amazonaws.com/assets.itemextend.com/gunoldusa/media/documents/Presentation_-_I_Hate_Hats.pdf)
- File-format bounds: DST single move ≤ 12.1 mm; PES/PEC ≤ 204.7 mm per record [V] — [pyembroidery 1.5.1](https://pypi.org/project/pyembroidery/)

### Inferences
- The program should carry a machine/hoop profile (field W × H, cap flag, max spm, max stitch length, trim support) and validate the design bounding box with a safety margin (≥ 10 mm from the hoop's inner edge is common practice, uncited).
- Common placement sizes to offer as templates (from stitch-count sources): left chest ~3–4 in (75–100 mm) wide; cap front ≤ ~115 mm wide × 45–57 mm high; jacket back up to ~280–300 mm wide.

### Gaps
- Official SWF/SunStar (썬스타) Korean manuals and field tables were not found; SWF figures come from US dealer listings.
- Home single-needle fields (100 × 100, 130 × 180, 160 × 260, 200 × 300 mm are common hoop classes) were not sourced in this research.
- Tajima multi-head field/head-interval specs and Barudan/ZSK/Happy/Ricoma details were not collected.

---

## Appendix A — Korean terminology found in sources (용어)

### Takeaway
Korean shop vocabulary mixes English and Japanese loanwords: 펀칭 (digitizing/punching), 런닝, 사틴/새틴, 다다미, 언더레이/밑바느질, 침수/땀수.

### Cited Findings
- 펀칭 = entering thread colours and stitch counts (침수) in a program to create embroidery data; 런닝 스티치 (기본 2~3 mm; 원단 고정·밑바느질); 사틴 (지그재그, 1 mm 이상 7~8 mm 이하); 다다미 (일본어 유래, 넓은 면 메우기) [S] — [다음카페 봉제인의쉼터](https://m.cafe.daum.net/bongjaein/8GQY/5?svc=cafeapi); [다음카페 패션메이커: 자수의 정의 및 용어](https://m.cafe.daum.net/fashionmaker7/A01B/7?listURI=%2Ffashionmaker7%2FA01B)
- 새틴 컬럼, 언더레이, 땀 수, 3중 러닝 are used in current Korean tooling guides [S] — [jasu.stellalabs.co.kr 가이드](https://jasu.stellalabs.co.kr/guides); [vectosolve (ko)](https://vectosolve.com/ko/blog/embroidery-digitizing-image-to-vector)
- Korean academic papers on punching programs describe 런닝, 사틴, 누비기, 다다미 stitch types and density input structures (no numeric values in the excerpts) [S] — [KoreaScience paper (2000)](https://koreascience.kr/article/CFKO200033239352813.pdf); [KoreaScience paper (2019)](https://koreascience.kr/article/JAKO201928862524018.pdf)

### Inferences
- Suggested UI glossary (my translations where no source term was found): pull compensation = 당김 보정 (풀 보정), push = 밀림, density = 밀도 (간격 mm), trim = 사절/트림, jump = 점프, tie-in/off = 시작/끝 매듭(되박음), underlay types = 센터런 / 에지런(윤곽) / 지그재그 / 다다미 언더레이, 3D puff = 입체(스폰지) 자수, appliqué = 아플리케, backing = 심지(부직포), topping = 수용성 비닐.

### Gaps
- No Korean professional puncher source with explicit numeric conventions (밀도, 당김 보정 값) was found; Korean results were mostly order-guides and tool marketing pages. SWF/썬스타 Korean-language manuals were not located.
