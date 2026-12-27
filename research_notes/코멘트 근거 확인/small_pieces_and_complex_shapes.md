# Small pieces and complex shapes — what professional digitizers do (reviewer questions S1–S6)

Written 2026-12-27. Purpose: decide whether the program needs new rules for six situations a reviewer marked in simulated results.

Method. Step 1: all notes under `research_notes/` (three folders) were searched with many keywords and the passages around the hits were read. Step 2: the web was searched only for what the notes left open, with generic embroidery questions (nothing personal was sent). Where the sources say nothing, this note says **not found**.

## How to read this note

**Where each piece of evidence comes from**

| Tag | Meaning |
|---|---|
| **[web]** | Page read in this session through a page reader. Quotes are short sentences the reader returned verbatim; the most important ones were read a second time and came back identical. |
| **[web, retailer write-up]** | Same, but the page is a machine-accessory retailer's write-up of somebody else's video lesson. Often the only place a number appears. Low authority. |
| **[notes]** | Already in our notes; file name and heading are given. The note's own tag is kept: V = read at the source earlier, V·T = video captions, V·R = retailer write-up of a lesson, S = search excerpt only. |
| **[excerpt]** | Search-result excerpt only. The page itself could not be opened (see the last section). |
| **[measured]** | Our own measurements of real embroidery files, from `measured_from_real_files.md`. |

**Evidence strength used in the answers**

- **strong** — two or more independent primary or named-expert sources agree, or a primary source agrees with our measurements.
- **some** — one or two expert or vendor sources, or several that agree on direction but not on numbers.
- **thin** — only retailer write-ups, search excerpts, or one indirect expert statement.
- **not found** — nothing in the notes or on the reachable web.

## Answers at a glance

| | Short answer | Strength |
|---|---|---|
| S1 | A 1.6 mm wide sliver is not sewn as tatami. It becomes satin (possible from about 1–1.5 mm), or a run, or is left out. A minimum *area* for tatami as a professional rule, and whether to keep the piece tatami for a uniform texture: not found. | some / not found |
| S2 | Both tatami and split satin are normal for 7–11 mm solid shapes. Plain satin stops at about 7 mm on clothing. The choice is look (flat and matte vs shiny and raised) and wear. Advice on offering both: not found. | some |
| S3 | Base shape as one fill, small details sewn on top as satin at a different angle; holes only under large top parts, cut 1–2 mm smaller. A rule for building a holed disc from satin columns: not found. | strong (lay-on) / some (holes) / not found (satin around holes) |
| S4 | One column per stroke; the piece that ends is sewn first, the through piece over it; a crossing is one through piece plus two pieces that tuck under it; two layers normal, three the ceiling. Overlap amounts differ between sources. Belts and knots: not found. | strong / some / not found |
| S5 | Shadow first, letters on top. Sources split between "only the visible part plus an overlap" and "a full copy underneath". No named expert on drop shadows. A related expert technique: sew the back piece wide and let the front piece cover most of it. | thin |
| S6 | Real defects: stitches converging on a point, clusters of very short stitches, three or more layers, abrupt angle changes inside one column, mixed stitch types in one surface. Different angles in neighbouring parts are deliberate in professional work. A limit on columns per shape: not found. | strong / some / not found |

---

## S1. Smallest tatami (fill) piece

### Answer

A tatami fill is not sensible at 1.6 mm width. Every source that gives a lower limit for a fill puts it above that: about 5 mm of width from one named expert, 6 mm in one forum rule of thumb, and 2 mm as the point below which one commercial program switches a fill to satin by itself. Below the limit professionals use satin (workable from about 1–1.5 mm), then a running stitch, then nothing. No source states a minimum *area* for tatami as a professional rule; the only area figures are software clean-up defaults. On keeping the tiny piece tatami so the whole symbol has one texture: **not found** — no source discusses that conflict.

Evidence strength: **some** for "not tatami, use satin" (several independent rules of thumb agree on direction, the numbers differ, no software vendor prints a minimum); **not found** for a minimum area and for the one-texture question.

### Evidence

- Expert lower limit for a fill — "generally I would not go below 5 mm for the width of the stitch"; for parts "too small for fill stitch" the article switches to satin. — Jesse Elliott, "Digitizing Realistic Designs, Part 1: Landscapes", Impressions, https://impressionsmagazine.com/process-technique/digitizing-realistic-designs-part-1-landscapes/16289/ **[web]**
- Fill is for large objects — "Always use this to fill larger objects and never small spots or lines." and "It does poorly on lines, and you will end up with too many stitches." — Embroidery Legacy (John Deer's site), "Machine Embroidery Stitch Types Made Easy", https://embroiderylegacy.com/machine-embroidery-digitizing-types-of-stitches/ **[web]**
- Same site — "Think satin for smaller, tatami for larger." — "The Ultimate Machine Embroidery Fill Stitch Guide", https://embroiderylegacy.com/the-ultimate-machine-embroidery-fill-stitch-guide/ **[web]**
- Software threshold — "Use satin for stitch lines less than = 20 points (2mm)"; the lesson raises it to 3 mm for cleaner narrow tips. — write-up of a Melco DesignShop lesson, "DesignShop V10 Top Stitching Thresholds", https://hoopingstation.com/blogs/articles/designshop-v10-top-stitching-thresholds-stop-satin-snags-prevent-fill-breaks-and-keep-your-logos-production-ready **[web, retailer write-up]**
- Why — "If you force a tatami fill into a 1.5mm wide space, the needle strikes so frequently in one spot that it shreds the fabric and breaks the thread." — same page **[web, retailer write-up]**
- Narrow part of a fill — "在榻榻米狭窄部分，应该使用平包针" (in the narrow part of a tatami, use satin). — Ricoma China guide; `east_asia_primary_pages.md`, bullet "In the narrow part of a tatami shape" **[notes, V]**
- Fill lettering "should be at least 1 cm high"; fills "are not suitable for very small lettering or narrow satin-style objects". — Embird tutorial; `fill_joins_borders_and_why.md` §7, FM1 **[notes, V]**
- Vendor tool choice — "Use Satin Fill when creating narrow shapes of varying width." — BERNINA V9 help, "Create fills with satin stitch", https://softwarehelp.bernina.com/en/MainHelp/PART_Digitizing/stitches/stitches-13.htm **[web]**. Wilcom auto-digitizing gives turning satin to "narrow column shapes" and tatami to "large areas"; `fill_joins_borders_and_why.md` §7, FM2 **[notes, V]**
- Very small fills in open-source software — warning text "so small that it would probably look better as running stitch or satin column". — Ink/Stitch source; `fill_joins_borders_and_why.md` §7, FM3 **[notes, V]**
- Clean-up default — Ink/Stitch "Cleanup" removes fills smaller than 5 mm² and strokes shorter than 1.35 mm by default (`fill_threshold` default 5, `stroke_threshold` default 1.35). — https://raw.githubusercontent.com/inkstitch/inkstitch/main/lib/extensions/cleanup.py **[web, source code]**
- Smallest shape for auto-digitizing — each shape "a stitchable size, at least 1 sq mm". — Wilcom help; `primary_pages_verified.md`, section on explicit numbers **[notes, V]**
- Small area sewn as un-split rows — a fill with pattern "None" "will emulate a satin", meant "for very small areas". — Embrilliance manual p. 196; `fill_joins_borders_and_why.md` §7, FM4 **[notes, V]**
- Tiny details — "for 10 stitches you don't need to do it" (a detail of about 10 stitches is left out). — video "Tips and tricks for digitizing small embroidery"; `subjects_and_small_details.md` §1, S10 **[notes, V]**
- Very small dots — "very small dots won't fill well" (run circle when tiny, satin-filled circle when larger). — Embroidery Legacy; `subjects_and_small_details.md` §1, S7 **[notes, V]**
- Forum rule of thumb — "between 1.3 mm wide and 6 mm wide, its a satin. over 6 mm wide and its a fill", with the remark that the rule "gets broken from time-to-time depending on the situation". — forum thread "general rules of thumb for digitizing...and how to spot a bad design" (Digitsmith / T-Shirt Forums) **[excerpt]**
- Counter-view from a named expert — "fill stitches can also be used in smaller areas to create flat, regular finishes or increased durability compared to an area of more easily snagged satin stitches." No size is given. — Erich Campbell, "A How-to Guide and Introduction to Custom Machine Embroidery Digitizing", Impressions, https://impressionsmagazine.com/process-technique/custom-machine-embroidery-digitizing-101-how-to/167083/ **[web]**
- Lower end of satin — satin suits "any item or line that is more than 0.8mm wide, but less than 10.0mm wide at its widest point" (Campbell, same page **[web]**); "A minimum column width of 1.5mm is typical." (Embrilliance, "Digitizing tips for font creation", https://embrilliance.com/Help/Platform%20Win%201169/digitizingtipsforfontcreation.htm **[web]**); "Try not to create satin lines or objects less than 2mm wide, as these will stitch on top of each other." (Embroidery Legacy stitch-types page **[web]**)
- Consistency statements that exist (none is about a tiny separate piece):
  - letters of one word — "We should either turn-on or turn-off the pattern for all letters." — Embird; `practitioner_gaps.md` §6 **[notes, V]**
  - one design — automatic output mixed satin and fill, "so much inconsistencies", until converted to one type. — Ricoma video; `defects_causes_and_file_checks.md` §3 **[notes, V·T]**
  - "When digitizing, have a philosophy. Keep your stitch styles consistent." — Jesse Elliott, landscapes article **[web]**

### Numbers

| What | Value | Source |
|---|---|---|
| Lower limit for a fill, width | about 5 mm | Elliott [web] |
| Fill switched to satin by software | under 2 mm (3 mm for cleaner tips) | Melco lesson [web, retailer write-up] |
| Forum rule of thumb | under 1.3 mm run; 1.3–6 mm satin; over 6 mm fill | forum thread [excerpt] |
| Fill lettering, height | at least 1 cm | Embird [notes, V] |
| Lower end of satin | 0.8 mm (Campbell); 1 mm minimum, 1.5 mm safe (Embroidery Legacy cheat sheet, `subjects_and_small_details.md` S2); 1.5 mm typical (Embrilliance); "try not" under 2 mm (Embroidery Legacy article) | [web] / [notes, V] |
| Fills deleted by clean-up | under 5 mm² (Ink/Stitch default) | [web, source code] |
| Smallest shape for auto-digitizing | 1 mm² | Wilcom [notes, V] |
| Detail left out | about 10 stitches | video [notes, V] |
| Reviewer's sliver | 1.6 mm wide, 6 mm² → roughly 3.7 mm long if the width is even; as satin at 0.4 mm spacing about 9–10 stitches | my arithmetic |

Measured files do not settle the question: in the open design files we measured, fills under 10 mm² were excluded from the statistics, and among the rest 5 % are thinner than 1.41 mm (`measured_from_real_files.md` F). Thin fills occur in real files, but those files are of mixed quality.

### Disagreements

- The lower limit for a fill: 5 mm (expert), 6 mm (forum), 2–3 mm (software threshold). The software number is the point where harm starts; the expert numbers are where the look suffers.
- Campbell allows fill in "smaller areas" when a flat finish or durability is wanted; Embroidery Legacy says "never small spots". Neither gives a size.
- The lower end of satin: 0.8 / 1.0 / 1.3 / 1.5 / 2 mm depending on the source. At 1.6 mm the sliver is inside the satin range of every source except the cautious "under 2 mm" line of one article.
- Area: 5 mm² (Ink/Stitch deletes below it) against 1 mm² (Wilcom still calls it stitchable). The reviewer's 6 mm² piece sits just above the stricter default.

---

## S2. One-colour symbols: tatami or (split) satin for solid shapes 7–11 mm wide

### Answer

Both are normal professional choices; no source says such shapes "should" be tatami. Sources agree on what is weighed. Plain satin is limited to about 7 mm on clothing because long stitches snag and loosen. Split satin (auto split, length-limited satin) keeps the satin look up to about 10–12 mm. Tatami is flat, matte and durable. Named experts pick fill when an area should look flat or recede, and satin, split satin or overlapped satins when shine and relief are wanted; a Japanese practitioner site calls the choice in the 5–10 mm band a matter of taste; one Chinese vendor guide says to prefer satin whenever it is possible. Which of the two is "usual" for one-colour emblems: **not found**. Guidance on when to offer both versions: **not found**. Anything specific to seals: **not found** (one expert remark on one-colour figure silhouettes is quoted below).

Evidence strength: **some** — strong for the width limits and the trade-off, thin for what is "usual" on one-colour emblems.

### Evidence

- Split satin against tatami — "Auto Split looks more satin-like and works well with turning stitches, creating soft lines and a little more depth." and "By contrast, tatami is flat and can show unwanted patterns with tight curves." — Wilcom EmbroideryStudio help, "Split satin stitches", https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-17.htm **[web]**
- Same page — "It can also be used as an alternative to tatami fill." and "Tip: Use a length of 7.00 mm to preserve the satin effect." **[web]**
- Width limits — "For clothing, never use a satin stitch larger than 7 mm." and "Never create an object with a satin stitch greater than 10 mm for large areas." — Embroidery Legacy stitch-types page **[web]**
- Split satin as a fill — auto split "causes the machine to stitch up to 10mm to create satiny fills"; wide satin drawback: "Many people see a 'trough' in wide lines of satin." — same page **[web]**
- Tatami look — it "features a gentle texture with a more matte finish." — Embroidery Legacy fill guide **[web]**
- Named expert on the look — "Fill stitches provide a flatter look and less sheen than a satin stitch, but can fill a much larger area while avoiding the rippled texture of overlapping satin columns." — Campbell, Impressions 2025 how-to guide **[web]**
- Same article — split satin breaks long stitches into ones "still long enough to provide shine" without "easily snagged, slow-to-stitch satins with widths above 10.0mm." **[web]**
- Fill to make an area recede — "big flat area … is going to be a fill. Why? … I want it to recede". — Campbell video captions; `nonletter_satin_splitting.md` §1 **[notes, V·T]**
- Overlapped satins instead of fill — "it gave it kind of a faceted look … better … than just two flat fills smashed together." and "you could have used a fill here too, but I wanted the texture." — Campbell captions; `nonletter_satin_splitting.md` §4 **[notes, V·T]**
- One-colour figures — "How much more interesting is the single-color silhouette of a person if rather than a unidirectional fill," … "the legs, arms and head were carved of separate satin-stitched elements", with clothing as "contrasting textured fills set at angles". — Campbell, "Satin Stitches and Spanish Postcards", https://www.erichcampbell.com/satin-stitches-and-spanish-postcards/ **[web]**
- Japanese practitioner site — boundary "だいたい5～10mmくらいを境にすると良いでしょう。"; stitch-length limit 7 mm on clothing, 12 mm where nothing can snag; "サテンとタタミの使い分けは、基本的には見た目の好みで決めてもらって構いません。" — itonoho, https://itonoho.com/satin-tatami/ **[web]**
- Same page on gloss — tatami: "針落ちが多くなるため見た目の光沢は減ります。" (more needle points, so less gloss). **[web]**
- Chinese vendor guide — "在能用平包针的情况下，就不用他他米针" (where satin can be used, do not use tatami); blocks of 12 mm and more are normally not satin. — Ricoma China; `east_asia_primary_pages.md`, bullets "Prefer satin whenever it is possible" and "Chinese banding" **[notes, V]**
- Wash durability — satin stitches "longer than 8~10 mm" may be "easily damaged by washing because of the loose stitches". — Embird; `practitioner_gaps.md` §6 **[notes, V]**
- Loft — satin "tends to look loftier than fill stitch." — Elliott, landscapes article **[web]**
- Durability of fill — "Fill stitched lettering with a short satin border is a lot tougher than an equivalent satin-stitched version". — Campbell; `expert_blogs_and_magazines.md`, line beginning "Fill stitched lettering" **[notes, V]**
- Software default — a satin wider than 6 mm gets penetrations in the middle; "If it's wider than 7mm, expect issues without internal anchors." — Melco lesson write-up (URL in S1) **[web, retailer write-up]**
- Vendor blog — maximum satin width "around 10 mm", up to 12 mm in some situations; Auto Split around 7 mm keeps the satin look. — Wilcom blog, "embroidery stitch techniques" **[excerpt]**
- What real files show — in hand-made lettering fonts only 3.1 % of satin columns are wider than 7 mm at their widest point and 1.2 % wider than 10 mm; in three stock commercial designs no satin stitch is longer than 6.8 mm. — `measured_from_real_files.md` A.1 and G.2 **[measured]**
- Same measurements, design files — 4.1 % of satin columns are wider than 7 mm at their widest point and 2.3 % wider than 10 mm, while the median directional fill is 7.15 mm thick. Both treatments occur at this size; the files do not show which is more common for 7–11 mm shapes. — `measured_from_real_files.md` A.1 and F **[measured]**
- One thread colour — same-colour fills that touch have different angles in 86.5 % of pairs, typically 45° apart. — `measured_from_real_files.md` F.2 **[measured]**. Stitch type change (satin against tatami) is also listed as a separator; `special_techniques_and_styles.md` §8, TN8 **[notes, V]**
- Korean practitioners — "넓은 면은 다다미를 넣어야해? 이런거 공식 아님" (no fixed rule that wide areas must be tatami); a shop sewed one logo three ways (tatami, satin, satin with stem-stitch overlap) to compare. — `east_asia_primary_pages.md` **[notes, S]**

### Numbers

| What | Value | Source |
|---|---|---|
| Plain satin on clothing | up to 7 mm (Embroidery Legacy, itonoho); 1.5–6 mm on clothes (Embroidery Legacy cheat sheet) | [web] / [notes, V] |
| Satin overall | under 10 mm (Campbell); 7, 8 or 9 mm "about the most" (Embrilliance); 12 mm where nothing snags (itonoho); machine limit 12.1–12.7 mm | [web] / [notes, V] |
| Split satin stitch length | 7.00 mm (Wilcom tip) | [web] |
| Satin/tatami boundary | 5–10 mm, by taste (itonoho) | [web] |
| Wash damage | stitches longer than 8–10 mm (Embird) | [notes, V] |
| Retailer table | 7–9 mm split satin, over 9 mm tatami (`vendor_courses_and_blogs.md`, width table) | [notes, V·R] |

For the reviewer's 7–11 mm shapes this means: plain satin is over the clothing limit for most of the range, so the real choice is split satin against tatami. That sentence is my reading of the width bands, not a quoted rule.

### Disagreements

- Ricoma China: always satin where possible. Campbell: fill where the area should be flat or recede, satin where texture and shine are wanted. itonoho: taste.
- Maximum satin width: 6 mm (Melco default, forum habit), 7 mm (clothing), 8 mm (one practitioner, lettering), 10 mm (Campbell, Wilcom blog), 12 mm (machine).
- Fabric: sources tie the 7 mm limit to clothing and snagging, and name bags and workwear as cases for fill. A fabric-by-fabric rule for this choice: **not found**.

---

## S3. A shape with holes that would force tangled satin (dark disc 9 mm, two light eyes 2–3 mm, thin ring around)

### Answer

The pattern in the sources is: sew the disc as one fill object and sew the small eyes on top of it as satin, at a different stitch angle. Holes are not cut for details this small, and no source builds a holed shape out of satin columns that fan around the holes. Holes (knock-outs) are cut only under large top parts, and then the hole is made smaller than the top part so the two overlap by about 1–2 mm (0.4–3 mm across sources). The thin ring is a single closed satin column sewn after the disc, covering its edge.

Evidence strength: **strong** that small details are laid on top of an intact fill (two named experts, a vendor tutorial, a teaching video and our measurements agree); **some** for the hole rules (the numbers come from a retailer write-up and one Japanese site); **not found** for a professional rule on "satin around each hole" or on donut and face shapes built from columns. One open point: for light eyes on a dark disc the sources conflict on whether a small light satin covers well (see Disagreements).

### Evidence

- Small detail on a fill — "A single layer of satin stitches over a fully filled area is rarely problematic." — Erich Campbell, "Preventing Embroidery Digitizing Disasters: Part 2", Impressions, https://impressionsmagazine.com/process-technique/preventing-embroidery-digitizing-disasters-part-2preventing-embroidery-digitizing-disasters-lettering-density-underlay-problems/169753/ **[web]**
- Against cutting — "cookie cutter" removal under small overlying areas leads "to aligned edges of fill with areas of extreme 3D density at the same time they increase the number of traveling stitches". — same article; `fill_joins_borders_and_why.md` §5, FC14 **[notes, V]**
- Same expert, spoken — "One layer of satin on top of one layer of fill, don't be afraid of that at all; that is not something to cut out … in cutting out or removing it you will absolutely cause a gap". — Campbell captions; `nonletter_satin_splitting.md` §2 **[notes, V·T]**
- Second expert — "When designing, it is best to embroider on top of the tatami rather than cut a little hole for another object." and "Holes actually create more stitches, so if you're trying to save stitches, remove that hole." — Embroidery Legacy fill guide **[web]**
- Teaching video — small overlapping shapes are stacked, not cut; cutting saved only 9,435 against 9,810 stitches. — `subjects_and_small_details.md` §1, S11 **[notes, V]**
- Vendor tutorial, smiley face — the face is one fill; "we will not create holes for every thin line, as this would unnecessarily fragment the yellow fill"; eye whites and mouth are satin columns: "they will look better as columns than fills". Holes are kept only under the thick parts and shrunk so the fill extends "slightly beneath the eye and mouth elements". — Embird trace tutorial; `primary_pages_verified.md`, Embird section **[notes, V]**
- When a hole is cut — "I then used the Remove Overlaps tool to create the hole on the head underneath the eye." Reason: "I wanted to avoid having too many layers." The eye there has three layers of its own (satin base, tatami pupil, satin highlight). — Hatch blog, "Digitizing Carlo the Chameleon", https://hatchembroidery.com/resources/blog/digitizing-carlo-the-chameleon-downloadable-free-design **[web]**
- Portraits — on a large design, holes are cut in the skin fill for eyes and mouth "to prevent bulk"; a small chest-size face may not need it. — `expert_blogs_and_magazines.md`, bullet "Portraits (JH)" **[notes, V]**
- Size threshold — "If the top object is smaller than 5mm x 5mm, do not cut a hole." and "Plot your hole slightly inside the eye's boundary (about 1mm - 2mm overlap)." — write-up of a Hatch lesson, "Stop 'Bulletproof' Stitching in Hatch Embroidery 3", https://embroideryhoopstore.com/blogs/articles/stop-bulletproof-stitching-in-hatch-embroidery-3-layering-stitch-angles-and-digitize-holes-that-actually-sew-clean **[web, retailer write-up]**
- Same page — "Never stack more than two full-density fill layers." and checklist item "Are small details (<5mm) set to Satin, not Tatami?" **[web, retailer write-up]**
- Japanese site on knock-outs — overlap "生地にもよりますが1～3mm程度重ねておく"; "2～3オブジェクトくらいは重ねても特に問題ありません"; alternative: keep the lower object and thin its density there. — itonoho; `east_asia_primary_pages.md`, bullets on ドーナツ縫い **[notes, V]**
- Vendor tools — "A knockout removes those hidden areas, helping to reduce excess stitch density and bulk." — Hatch blog, "Create Knockout Designs with Hatch Embroidery", https://hatchembroidery.com/resources/blog/create-knockout-designs-with-hatch-embroidery **[web]**. Wilcom/BERNINA overlap removal: "Stitches underlying narrow sections of objects are not removed." — `primary_pages_verified.md`, Remove Overlaps section **[notes, V]**
- A hole is not free — a fill ring cut out at its centre can pucker ("material that wants to pucker up in the middle"). — Campbell captions; `fill_joins_borders_and_why.md` §5, FC15 **[notes, V·T]**. "The hole closes up when stitched because stitches pull inward." — write-up "Tiny Eyes, Sharp Mouths", https://embroideryhoopstore.com/blogs/articles/tiny-eyes-sharp-mouths-wilcom-hatch-settings-that-keep-micro-details-visible-on-a-10x10cm-hoop **[web, retailer write-up]**
- Angle of the top detail — a small object on a fill gets a different stitch angle; never horizontal satin over a horizontal fill, because parallel stitches sink in. — Embroidery Legacy and another teaching video; `subjects_and_small_details.md` §0, X7 **[notes, V]**. "When background stitches run horizontally and eye stitches run horizontally, light reflects off them the same way." — "Tiny Eyes, Sharp Mouths" **[web, retailer write-up]**
- Exception for a very small light mark — on a small bird eye the white glint is left out of the black (white sewn first, black drawn as a closed "C" around the glint) because it is too small to lay on top. — Embroidery Legacy video; `subjects_and_small_details.md` §2, E7 **[notes, V]**
- Highlights that are laid on — white satin, sewn last, each at least 1 mm wide, angle different from the fill below. — `subjects_and_small_details.md` §2, E4 **[notes, V]**
- Small discs in practice — a 5 mm circle and 7.5 mm petals are single satin-pattern fill objects; round eyes are single satin fills. — Embroidery Legacy beginner designs; `subjects_and_small_details.md` §1, S23 **[notes, V]**
- If stitches fan around a centre — to avoid "bunching at the center": "Increase the size of the hole, move the center into an existing hole in the object, or move it outside the object altogether." — Wilcom help, "Radial fills", https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Decorative/curves/curves-7.htm **[web]**
- Satin and holes in tools — "Not all stitch types allow holes." and "Sometimes you'll need to turn a shape with a hole into a continuous outline, such as to make a satin stitch." This is a how-to, not advice on when to do it. — Embrilliance StitchArtist help, https://embrilliance.com/Help/Platform%20Win%201148/productstitchartist.htm **[web]**
- The ring — a letter O is one satin column closed on itself in hand-cut fonts; a satin border lies wholly on its fill in 63 % of pairs, and where it only laps the fill the shared band is 1.4 mm. — `measured_from_real_files.md` B.1 and F.4 **[measured]**. A minimum ring width: **not found** (`subjects_and_small_details.md` §7 Gaps).

### Numbers

| What | Value | Source |
|---|---|---|
| No hole under a top object smaller than | 5 × 5 mm | [web, retailer write-up] |
| Hole smaller than the top part by | 1–2 mm (2 mm or more on fleece); 1–3 mm (itonoho); 0.4–0.8 mm (retailer, `vendor_courses_and_blogs.md`); 1.00 mm in the Wilcom dialog | [web] / [notes] |
| Layers | at most two full-density fill layers; 2–3 objects stacked is no problem | [web, retailer write-up] / [notes, V] |
| Stitches saved by cutting small shapes | under 4 % (9,435 vs 9,810) | [notes, V] |
| Highlight laid on top | at least 1 mm wide (small ones enlarged to 1–1.6 mm) | [notes, V] |
| Top detail density | 0.5–0.6 mm, no underlay (`subjects_and_small_details.md` X16) | [notes, V] |

### Disagreements

- Holes reduce bulk (Hatch, the portrait article, Embird, itonoho) against holes add stitches and open gaps (Embroidery Legacy, Campbell, the teaching video). The sources divide by size: small top part → lay on; large top part → hole.
- Where "large" starts: 5 × 5 mm in the retailer write-up; our earlier notes guessed about 7 mm. No expert number.
- Light on dark: one teaching source gives small top objects no underlay and an open density of 0.5–0.6 mm; a retailer write-up says "Without sufficient underlay or density, top stitches sink into the 'valleys' of the background tatami fill." One example cuts a tiny glint out instead of laying it on. An explicit expert rule for light details on a dark base: **not found**.

---

## S4. Satin columns of one colour that meet, branch or lie over each other (two hanging belt ends, 5–7 mm wide, crossing and joined at a knot)

### Answer

Professionals build such shapes from separate columns, one per stroke. Where one piece ends against another, the ending piece is sewn first and the through piece is laid over its end. Two full columns are almost never sewn across each other: a crossing is one through piece plus two pieces that tuck under it from both sides, unless the strokes are thin. Overlaps are small — vendor help says a third of the stroke width or less, real files show 0.2–0.3 mm in lettering and 0.5–0.8 mm in larger designs. Two layers of stitching are normal and three are the ceiling. A long stretch where one satin lies fully on another of the same colour is rare in real files; it is done on purpose only as shingling (about half overlap, same angle), and sources warn that underlap builds height.

Evidence strength: **strong** for order, crossing construction and the layer ceiling (vendor help, a named expert and our measurements agree); **some** for the overlap amount (sources disagree by a factor of ten); **thin** for bows and knots (one retailer write-up); **not found** for belts, and for needle deflection caused by satin on satin.

### Evidence

- Underlap size — "Underlaps should be about a third of the stroke width or less, but may be half for thin strokes." — Wilcom EmbroideryStudio help, "Digitize custom letters", https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Lettering/lettering_custom/lettering_custom-10.htm **[web]**
- Layers — "Try to avoid having more than two strokes on top of each other as this causes thread buildup and can lead to thread breaks." — same page **[web]**
- Crossings — "Where a stroke crosses another stroke, such as in the letter t, one stroke is commonly broken into two parts." and "For thin objects, you may digitize the above stroke in one piece, crossing over or under the other." — same page **[web]**
- End shape — "Sometimes it is helpful to angle the ends of underlaps so that a few stitches are 'caught' by the overlapping stroke." — same page **[web]**
- Real files, order — the ending column is sewn before the through column in 76 % of T junctions in fonts (88 % where the end really overlaps) and 79 % in designs; at corner joins there is no preferred order. — `measured_from_real_files.md` B.3 **[measured]**
- Real files, crossings — two full columns cross in 127 cases out of 28,226 columns; a typical X is one through stroke plus two halves that go 0.69–0.75 mm into it and are sewn first. — `measured_from_real_files.md` B.5 **[measured]**
- Real files, depth — effective overlap at a T: 0.20 mm median per font; ends drawn inside: 0.31 mm; designs: 0.46 mm, 0.80 mm for ends that overlap. Depth does not grow with stroke width. Satin lying under satin in designs: shared band 0.61 mm. — `measured_from_real_files.md` B.2 and F.4 **[measured]**
- Real files, full stacking — of 518 satin-on-satin pairs only 5.8 % are stacked (the upper one lying almost wholly on the lower); 90.5 % only lap. — `measured_from_real_files.md` F.4 **[measured]**
- Minimal overlap — "When doing this, you only need a few stitch points of overlap." — Embrilliance help, "Satin Column Joining", https://embrilliance.com/Help/Platform%20Mac%201170/satincolumnjoininglevel2.htm **[web]**
- Height from underlap — "As a letter is enlarged, you may see underlap build up a loft. Thus we recommend having overlap, but keep it minimal." — Embrilliance; `complex_satin_handling.md` §1 **[notes, V]**
- Over-and-under knots — "This is a common problem when digitizing a Celtic knot, which has art that goes over-and-under repeatedly." The stroke stops at the earlier column and is picked up on the far side; the connecting stitch across it: "As long as the stitch will be short, usually under 3mm, you can avoid adding an object for it." — Embrilliance help, "Getting Across (Celtic Knots)", https://embrilliance.com/Help/Platform%20Mac%201146/gettingacrosscelticknots.htm **[web]**. The page does not say where the interrupted column stops or how much it overlaps.
- Keep the weave consistent — "The bottom loop of the B is running under the top loop of the B … And we don't mix and match." — Campbell captions; `practitioner_gaps.md` §3 **[notes, V·T]**
- Named expert on layers — "two satin stitch segments on top of each other, as long as the penetration points don't line up … are not going to be too dense for almost anything" and "even three layers of stitching is not going to build up too much bulk". — Campbell captions; `nonletter_satin_splitting.md` §7 **[notes, V·T]**
- Named expert on deep overlaps — same colour, same angle: "really deep overlaps, 50% distance overlaps"; pieces of one stroke: "a small overlap here that's going to just keep these together as far as registration". — same section **[notes, V·T]**
- What he calls too dense — tight corners of an automatic single-line satin border that overlaps itself: "absolutely too dense". — same section **[notes, V·T]**
- Layer budget — "Where overlaps are necessary, aim for a maximum of two layers, or three layers only when unavoidable." and "Conversely, insufficient overlay is also problematic." — Embird, vector import tutorial, https://www.embird.net/machine-embroidery-tutorials/studio-next/hw_vectorgraphics.htm **[web]**
- Japanese site — "だいたい2～3層くらいを目安にしている方が多い" and "明確なルールはない" (most aim for two to three layers; no clear rule). — itonoho; `east_asia_primary_pages.md`, bullet on stacking costs **[notes, V]**
- Certain failure — "six layers or more of thread, which undoubtedly will produce poor embroidery results". — Embrilliance manual; `primary_pages_verified.md`, numbers table **[notes, V]**
- Where a join pulls open — a few back-and-forth underlay stitches under the junction so "you're going to see underlay instead of fabric"; the following piece is cut "short about a stitch". — video "MASTER Digitizing the Satin Stitch"; `practitioner_gaps.md` §2 **[notes, V·T]**
- Two satin halves along a seam overlap more than two fills would, because "the satin stitches pull quite a bit". — teaching video; `subjects_and_small_details.md` §0, X19 **[notes, V]**
- Bow order — "In a real bow, the knot ties over the loops, and the loops lay over the tails." and "If you digitize the top knot first, the tails will stitch over it". The page sews the tail as a fill and gives no overlap numbers. — write-up "Digitize a Ribbon Bow in Bernina DesignerPlus v5", https://embroideryhoopstore.com/blogs/articles/digitize-a-ribbon-bow-in-bernina-designerplus-v5-wave-effect-stitch-flow-clean-symmetry-and-a-file-that-actually-stitches-out **[web, retailer write-up]**
- Hobby-tool crossing — where a cursive S crosses itself the second pass jumps over the crossing, because "layering satin on satin builds height fast". — `practitioner_gaps.md` §3 **[notes, S]**
- Needle and thread — a machine "can easily penetrate 2-3 layers of standard satin without breaking, provided your needle is fresh". — write-up "The Two-Tone Name Trick in SewWhat-Pro" (URL in S5) **[web, retailer write-up]**. Three satin layers on a sharp curve are warned against. — `vendor_courses_and_blogs.md`, bullet "Do not pile three layers of satin on a sharp curve" **[notes, V·R]**; a search summary of the same write-up gives the reason as a dense knot that can break needles **[excerpt]**
- Belts, straps, knots — our notes record "No source on digitizing a gi or dobok drawing, lapel crossing, belt, or knot" (`mascot_and_large_design_benchmarks.md`) and "No source for belt segments at different angles" (`subject_dictionary.md` C4). This session's searches found nothing either. **not found**

### Numbers

| What | Value | Source |
|---|---|---|
| Underlap of the ending piece | a third of the stroke width or less; half for thin strokes | Wilcom [web] |
| Same, in real fonts | 0.20 mm effective (per-font median); 0.31 mm where drawn inside | [measured] |
| Same, in real designs | 0.46 mm median; 0.80 mm where overlapping | [measured] |
| Satin under satin in designs | 0.61 mm band, 31 % of the satin's width | [measured] |
| Oblique joins (under 30°) | about 0.57 mm, twice the square-join depth | [measured] |
| Shingled same-angle satins | about 50 % | Campbell [notes, V·T] |
| Abutting separate satin objects | 1–1.5 mm (`vendor_courses_and_blogs.md`, overlap amounts) | [notes, V·R] |
| Connecting stitch across the over column | under 3 mm | Embrilliance [web] |
| Layers | 2 normal, 3 only when unavoidable; 6 certainly bad | Wilcom, Embird [web]; Embrilliance [notes, V] |
| Sewing order at a T | ending piece first in 76–88 % | [measured] |
| Full crossings | 127 in 28,226 columns | [measured] |

For a 5–7 mm band the Wilcom rule would allow 1.7–2.3 mm of underlap; the measured files stay under 1 mm at that width (0.26 mm for 4–6 mm strokes, 0.87 mm above 6 mm). The first figure is my arithmetic from the quoted rule.

### Disagreements

- Overlap amount: a third of the width (Wilcom), "a few stitch points" (Embrilliance; elsewhere in its help a stitch point is a tenth of a millimetre, so this probably means a few tenths — my reading), 0.2–0.8 mm (measured), 1–1.5 mm (retailer write-ups), about half (Campbell, but for shingled side-by-side satins, a different join). Our measurement note states that "Overlap satin pieces by 1–2 mm" is not what real files do.
- Layers: Wilcom and Embird say avoid more than two; Campbell accepts three if needle points do not line up; a retailer says the machine copes with two to three.
- Crossing order: in Wilcom's description and in the measured fonts the cut pieces go under and the through piece is sewn last. In Embrilliance's Celtic-knot method the uncut column is sewn first and the interrupted one afterwards.
- Butt joints: Embrilliance says do not butt-join; in measured fonts about half the ends are drawn exactly on the other column's edge and rely on pull compensation for the overlap.

---

## S5. Thick lettering or a shape with a drop shadow (pale strokes 4–5 mm, darker shadow 1–1.5 mm at the lower right)

### Answer

Every source that mentions order says the same: shadow first, letters on top. They split on how the shadow is built. One way digitizes only the part of the shadow that shows, plus an overlap that tucks under the letter. The other duplicates the whole letter underneath with a 1–2 mm offset. No named expert wrote on drop shadows in anything we could read. A named expert does describe a closely related technique for stacked outlines: sew the back piece first and wide (2.5–3 mm) and let the front piece cover all but about 1.5 mm, because a satin that thin is unreliable when sewn alone. For 4–5 mm strokes satin is the normal stitch. For junctions the evidence is our font measurements and vendor help: one column per stroke, the piece that ends sewn first, the through stroke on top, a small underlap.

Evidence strength: **thin** for the shadow itself (a help page we could only see as a search excerpt, two retailer write-ups, one transferable expert technique); **strong** for junction construction (same evidence as S4).

### Evidence

- Order and extent — digitize the shadow first, then the main character on top; keep the offset the same for every character; digitize only the parts of the shadow that show, plus enough overlap; light front colour over a dark shadow. — mySewnet help, "Special Techniques and Effects"; `subject_dictionary.md` D5 **[notes, S]** and again in this session **[excerpt]**. The page could not be opened.
- Visible part only — "The result is a puzzle-piece fit, meaning you aren't stitching two heavy layers on top of one another." and "There should be a slight overlap (0.2mm - 0.4mm) to account for fabric pull." — write-up "CorelDRAW to Hatch: Create Clean 3D Text & Drop Shadows", https://embroideryhoopstore.com/blogs/articles/coreldraw-to-hatch-create-clean-3d-text-drop-shadows-then-digitize-it-two-ways **[web, retailer write-up]**
- Same page — "If they just touch on screen, there will be a gap on fabric."; without trimming the machine is "trying to hammer through 4+ layers of thread"; stitch types: "Wide areas set to Tatami/Fill; Narrow borders set to Satin." **[web, retailer write-up]**
- Full copy underneath — "Keep the offset small—usually 1mm to 2mm is the 'Sweet Spot.'" and "You need thick satin columns." — write-up "The Two-Tone Name Trick in SewWhat-Pro", https://embroideryhoopstore.com/blogs/articles/the-two-tone-name-trick-in-sewwhat-pro-clean-shadow-lettering-without-the-why-is-this-stitching-twice-panic **[web, retailer write-up]**
- Same page, risk — "If your fabric shifts even 1mm between the 'Shadow' pass and the 'Top' pass, your design will look blurry." **[web, retailer write-up]**
- Expert technique for a thin visible edge — "we can get a reveal, sometimes even a sub-millimeter reveal, that we wouldn't get by running a satin stitch that was thinner than that by itself". — Campbell captions; `nonletter_satin_splitting.md` §5 **[notes, V·T]**
- Its measured example — the back outline is sewn first and wide: reveal about 1.5 mm, under-satin "2.5, almost three" mm, which gives "a little bit of slop" if things shift. — `nonletter_satin_splitting.md` §7 **[notes, V·T]**
- Its risk — "when they are this thin, problems in the material, problems on the machine can make that close up". — `nonletter_satin_splitting.md` §2 **[notes, V·T]**
- Same idea in lettering — "I just extended this border thicker than it would normally be … I have an insurance policy of a little bit of satin stitch just in case it pulls apart." — Campbell captions; `practitioner_gaps.md` §1 **[notes, V·T]**
- Leaving space in the lower layer — "the best results for layered, cut-out text will come from digitizing the layers specifically to leave space". About knock-out text, not shadows. — Embrilliance blog, "Creating the Free Thankful Blessings Knock-Out Design", https://embrilliance.com/archives/168516 **[web]**
- Automatic overlap removal and lettering — the tool does not work on lettering objects directly; the words are converted to satin objects and split first. — BERNINA blog **[excerpt]**; consistent with "Lettering and buttonhole objects cannot be cut" in `primary_pages_verified.md` **[notes, V]**
- Where to avoid shadows — on caps, avoid gradients, multilayer outlines and drop shadows, most of all on unstructured six-panel caps (the note's wording, not a quote). — Impressions cap-design article; `fabric_product_and_size.md`, cap section **[notes, read there through a page digest]**
- Stitch type for the strokes — satin covers 0.8–10 mm (Campbell [web]); hand-made font columns have a median width of 2.69 mm and 95 % are under 4.76 mm, so 4–5 mm strokes are at the wide end of ordinary satin lettering. — `measured_from_real_files.md` A.1 **[measured]**
- Junctions, columns per letter — hand-cut fonts use about one column per straight stroke (T 3, E 4, H 4, K 4, B 3), one column for O and S; fonts cut by an automatic routing tool have roughly twice as many. — `measured_from_real_files.md` B.1 **[measured]**
- Junctions, order and depth — ending piece first, through stroke on top (76–88 %); underlap about 0.3 mm; corners stay in one column below about 70° of turn and are split above it. — `measured_from_real_files.md` B.2, B.3 and C **[measured]**
- Which stroke lies on top in characters with many strokes — "文字の重なり方に関しては、書き順に合わせるのが一般的です。" (overlaps usually follow the writing order), with the remark that breaking the order sometimes looks better. — itonoho, https://itonoho.com/stitch-angle/ **[web]**
- Corner types — "The Turn is the most common and has issues with high density along the inside edge."; on acute turns: "In a word, our advice is, 'Don't.'"; keep the choice "consistent across the font". — Embrilliance, "Digitizing tips for font creation" (URL in S1) **[web]**
- Small letters — keep changes of stitch direction to a minimum; bulges appear where the direction changes. — Impressions; `expert_blogs_and_magazines.md`, bullet "Minimise changes of stitch direction" **[notes, V]**
- A shadow that follows the junctions of a looping character, and satin against fill for the shadow piece: **not found**.

### Numbers

| What | Value | Source |
|---|---|---|
| Shadow offset (full-copy method) | 1–2 mm | [web, retailer write-up] |
| Overlap of a trimmed shadow under the letter | 0.2–0.4 mm | [web, retailer write-up] |
| Expert "reveal": visible / sewn width | about 1.5 mm visible from a 2.5–3 mm under-satin | Campbell [notes, V·T] |
| Layers when a full copy lies under letters with junctions | "4+" | [web, retailer write-up] |
| Satin lower limit (for a free-standing shadow sliver) | 0.8–1.5 mm, see S1 | [web] / [notes] |
| Underlap at letter junctions | about 0.3 mm in fonts; up to a third of the width (Wilcom) | [measured] / [web] |

### Disagreements

- Visible part only (mySewnet excerpt, one retailer write-up) against a full copy underneath (another retailer write-up, which reports that it sewed well with thick columns and a small offset).
- How far the shadow goes under the letter: 0.2–0.4 mm in the retailer write-up; 1–1.5 mm in Campbell's reveal example (a 2.5–3 mm piece showing 1.5 mm). The expert figure is the larger one.
- A forum commenter says drop shadows do not translate well into embroidery **[excerpt]**; Impressions advises against them on caps; the write-ups treat them as routine on flat goods.

---

## S6. "Looks messy" in simulation against reality

### Answer

Three of the things a simulation shows are real defects when sewn, and the sources are firm about them: stitches that converge on one point (hard lump, knots under the fabric, thread and needle breaks, holes), clusters of very short stitches, and three or more layers at one spot. Abrupt angle changes *inside one satin column* are also a sourced fault. Different stitch angles in *neighbouring* pieces are not a fault in themselves: professionals do this on purpose, most of all in one-colour work, and a retailer lesson says same-angle neighbours merge into a blob. What the sources do criticise is the pattern typical of automatic output: inconsistent angles, odd splits at joints, satin in one part of a surface and fill in another. Areas built from many overlapped satins have a rippled or faceted look, which experts describe as a choice. A maximum number of columns in one shape and a rule for when to give up satin for one fill: **not found** — only examples where a very small or complicated part was simplified. Several sources say the screen looks different from, sometimes harsher than, the sewn result; none lists which simulated flaws disappear.

Evidence strength: **strong** for convergence, short stitches and layers; **some** for angle smoothness inside a column and for the faults of automatic output; **not found** for a column-count limit.

### Evidence

**Converging stitches (real defect)**

- Bringing a satin to a point — it "contributes to knotting underneath the fabric and may even break needles". — Embrilliance, "Digitizing tips for font creation" **[web]**
- Several segments meeting at a centre — each is cut slightly short of the centre and brought in "nice and soft", because the stitches pile up into a hard lump. — Embroidery Legacy video; `subjects_and_small_details.md` §0, X15 **[notes, V]**
- Fans around a centre — to "avoid bunching at the center": enlarge the hole, move the centre, or "Use larger stitch spacing – increase by about 20%." — Wilcom help, "Radial fills" (URL in S3) **[web]**
- Sharp corners — "Sharp corners may cause stitch bunching which can create hard spots in the embroidery and may damage fabric or needle." — Wilcom help, "Controlling corner stitching", https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-8.htm **[web]**. Vendor defaults cap a corner below 20°, mitre below 45°, lap below 110°. — `complex_satin_handling.md` §2 **[notes, V]**

**Short stitches and stacked needle points (real defect)**

- "little bitty stitches, short stitches, tiny stitches are always the most likely to cause a thread break". — Campbell captions; `nonletter_satin_splitting.md` §5 **[notes, V·T]**
- "even a small number of tiny stitches in a detail-packed 2.00 mm diameter area can become overly dense". — Campbell, Disasters Part 2 (URL in S3) **[web]**
- Layers: see S4 (two normal, three the ceiling).

**Angle changes inside one column (real defect)**

- "You don't want your inclinations to be 'wobbly'." and "The smoother you change the angle in your satin objects; the smoother the sewn result will appear." — Embrilliance help, "Satin Column Input", https://embrilliance.com/Help/Platform%20Mac%201170/satincolumninputlevel2.htm **[web]**
- A density spike "on the inside of a corner with a really tight turn … I could have evened out my satin stitch angles a little bit better". — Campbell captions; `nonletter_satin_splitting.md` §3 **[notes, V·T]**
- Small letters: bulges appear where the stitch direction changes. — Impressions; `expert_blogs_and_magazines.md` **[notes, V]**
- A column that turns more than 180° between two angle lines is split. — `vendor_courses_and_blogs.md`, rule 14 **[notes, V·R]**

**Typical faults of automatic output (real, by expert judgement)**

- Auto-digitized shapes show inconsistent angles, odd splitting at joints and no compensated overlap, so they gap (our paraphrase of the article). — Images magazine, "As easy as ABC"; `expert_blogs_and_magazines.md`, bullet "Think in strokes" **[notes, V]**
- Automatic result sewn out: "a lot of puckering" — "since it made its own angle lines and it wasn't edited"; satin and fill mixed in one design: "so much inconsistencies". — Ricoma video; `defects_causes_and_file_checks.md` §3 **[notes, V·T]**
- A tool "made one weird straight cut in the middle of the body". — Campbell captions; same section **[notes, V·T]**
- Column counts — an automatic routing tool roughly doubles the columns per letter compared with hand-cut fonts (H: 4 by hand, 7 by the tool). — `measured_from_real_files.md` B.1 **[measured]**
- A visible seam where a wide satin is split: "you'll get a really deep shadow; you'll see a little bit of the fabric" where needle points line up. — Campbell captions; `nonletter_satin_splitting.md` §4 **[notes, V·T]**. Vendor cure: Auto Split "distributes needle penetrations in a random pattern so that they do not form a line down the middle of the shape." — Wilcom help, "Optimizing long satin stitches", https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-16.htm **[web]**

**Different angles in neighbouring pieces (deliberate, not a defect)**

- Same-colour fills that touch differ in angle in 86.5 % of pairs, median 45°. — `measured_from_real_files.md` F.2 **[measured]**
- "we could have different stitch angles to define these two things from each other." — Campbell captions; `nonletter_satin_splitting.md` §6 **[notes, V·T]**
- Same angle everywhere looks flat — "どうしてもベタ塗の印象を受けますよね。"; the choice is made "バランスを見ながら" (by balance). — itonoho stitch-angle page **[web]**
- Two adjacent satin columns with the same angle "blend together into a blob". — `vendor_courses_and_blogs.md` **[notes, V·R]**
- Where angles match, "the threads are going to kind of feather together". — Campbell captions; `nonletter_satin_splitting.md` §4 **[notes, V·T]**
- Texture of many overlapped satins — fill avoids "the rippled texture of overlapping satin columns" (Campbell 2025 **[web]**); overlapped satins gave "kind of a faceted look" that he preferred to flat fills (`nonletter_satin_splitting.md` §4 **[notes, V·T]**).
- Consistency — "Keep your stitch styles consistent." and "Perhaps keep one type of pattern for one kind of object". — Elliott, landscapes article **[web]**
- A machine-embroidery source that calls an abrupt angle flip between neighbouring pieces a sewing defect: **not found**. Our defects note already records that the reflection-mismatch entries have "no machine-embroidery primary source" (`defects_causes_and_file_checks.md`, D24–25).

**Giving up satin for a simpler build**

- A very small head — "this one actually has fill underneath it because it's so small that trying to make some of the small satins really didn't work as well … we're going to put the satins on top". — Campbell captions; `nonletter_satin_splitting.md` §2 **[notes, V·T]**
- "When shapes are very complex and very small, it's just better to not overthink them" (the part is drawn as one simple satin shape). — Embroidery Legacy video; `subjects_and_small_details.md` §1, S19 **[notes, V]**
- No fixed answer — "there's not a right answer … a function of what you can get into the space, how big the space is … and certainly what kind of materials". — Campbell captions; `nonletter_satin_splitting.md` §2 **[notes, V·T]**
- Too many small overlapped satins: 1 mm feathers overlapped by 1.5 mm satins are too many stitches; reduce the count. — Impressions; `expert_blogs_and_magazines.md` **[notes, V]**
- A number of columns at which a shape should become one fill: **not found**.

**Screen against sewn result**

- "The nature of machine embroidery is such that the finished project will invariably look slightly different from the digitized image on screen." — Campbell 2025 **[web]**
- "Remember that what you see on screen might look harsher than when it's stitched." — Embroidery Legacy fill guide **[web]**
- A split stitch "may seem big on the screen but smaller in real life." — Embroidery Legacy stitch-types page **[web]**
- "at 3 feet is where it needs to look good, not at 6 inches". — Campbell video captions; `defects_causes_and_file_checks.md` §2 **[notes, V·T]**
- "The product is the embroidery, it's never the file…" — same place **[notes, V·T]**
- Good files show "odd uneven bits, gaps, and weird angles" on screen. — `expert_blogs_and_magazines.md`, bullet "Perfect alignment digitally" **[notes, V]**
- Judge small detail at 1:1, not zoomed. — `subjects_and_small_details.md` §1, S17 **[notes, V]**

### Numbers

| What | Value | Source |
|---|---|---|
| Corner handling | cap below 20°, mitre below 45°, lap below 110° | Wilcom [notes, V] |
| Spacing increase for radial fans | about 20 % | Wilcom [web] |
| Over-dense spot | detail packed in 2.00 mm diameter | Campbell [web] |
| Short-stitch floor | 0.5 mm absolute, 1.0 mm safe (`defects_causes_and_file_checks.md`, D11) | [notes] |
| Columns per letter, hand-cut | 1–4 (8 for #); about double from an automatic routing tool | [measured] |
| Same-colour neighbours with different angles | 86.5 %, median 45° | [measured] |
| Angle lines in a column | one "whenever you make a quarter-circle" | Embrilliance [web] |

### Disagreements

- Campbell values the faceted look of overlapped satins; the same writer notes that fill avoids their rippled texture. Both describe the same effect; whether it is wanted depends on the design.
- Sources praise different angles between parts and also ask for consistency. They do not conflict if "consistent" is read as one treatment per kind of object and "different" as a way to separate objects, which is how Elliott puts it.
- Whether a simulation over- or understates a flaw: Embroidery Legacy says the screen can look harsher; Campbell says the file should look distorted in the right ways. No source lists which simulated flaws vanish in thread.

---

## What a program should do

Each proposal is marked **supported by sources** or **my inference**.

**Small pieces (S1)**

1. Never sew tatami in a piece narrower than 2 mm. — supported by sources (software threshold, expert and vendor advice all point the same way; 2 mm is the lowest number any of them gives).
2. Between 2 and 5 mm of width prefer satin; allow tatami only when a flat finish or durability is asked for. — supported by sources (Elliott's 5 mm; Campbell's exception).
3. A piece narrower than 2 mm becomes a satin column across its width if it is at least about 1–1.5 mm wide; narrower than that it becomes a run or is merged into a neighbour of the same colour. — supported by sources (satin lower limits).
4. A separate fill piece smaller than 5 mm² is dropped or merged unless it is a meaningful part of the picture; nothing under 1 mm² is kept. — the two thresholds are supported by sources (software defaults); the "meaningful part" exception is my inference.
5. The reviewer's sliver (1.6 mm, 6 mm²) is sewn as one short satin column, not as tatami, even when the rest of the symbol is tatami. — my inference: the width rules say satin; no source says to keep a too-small piece tatami for a uniform texture, and none says the opposite.
6. Apply one stitch type to all members of a group of like parts (letters of a word, mirrored parts, pieces of one surface), deciding by the group and not piece by piece. — supported by sources (Embird, the Ricoma comparison, Elliott).
7. When rule 5 breaks rule 6, report it ("1 piece changed to satin: too narrow for fill") so a person can decide to drop the piece instead. — my inference.

**One-colour solid shapes (S2)**

8. Up to 7 mm wide: plain satin is allowed. From 7 to about 10–12 mm: split satin with randomised split points at about 7 mm, or tatami. Wider: tatami. — supported by sources.
9. Never produce satin stitches longer than 7 mm for clothing. — supported by sources.
10. For one-colour solid shapes 7–11 mm wide, offer two versions: tatami (flat, matte, hard-wearing) and split satin (shinier, more relief), with the product deciding the default. — my inference; sources say the choice is one of look and wear but none says to offer both.
11. In a one-colour design give touching parts clearly different stitch angles (about 45°) or different stitch types. — supported by sources (measurement and expert statements).

**Shapes with holes (S3)**

12. A detail smaller than about 5 mm that lies inside a filled shape is sewn on top of the unbroken fill, as satin, with a stitch angle clearly different from the fill. — supported by sources (the 5 mm figure comes from a retailer write-up; the principle from two named experts).
13. Cut a hole in the base only when the top part is larger than about 5 mm in both directions, and make the hole 1–2 mm smaller than the top part on every side. — supported by sources for the numbers; the exact trigger size is weakly sourced.
14. Do not build a disc with holes out of satin columns that fan around the holes. Sew the disc as one fill (tatami, or split satin at one angle) and put the eyes on top. — my inference: no source says "do not", but every example found is built this way and fanning stitches that converge are a sourced defect.
15. For a light detail on a dark base, keep it on top but flag it for a test sew; if the detail is under about 1 mm, leave it out of the base instead. — my inference; the sources conflict on underlay and density for small top details.
16. Sew a thin enclosing ring as one closed satin column after the disc, with the disc's fill extended under the ring. — supported by sources (measured files).

**Same-colour columns that meet or cross (S4)**

17. Cut such shapes into one column per stroke; at a T sew the ending piece first and the through piece over its end. — supported by sources.
18. Let the ending piece go 0.3–0.8 mm under the through piece and never more than a third of the through piece's width. — supported by sources (measured range; Wilcom's upper bound).
19. At a crossing of two wide bands keep the band that is visually on top in one piece, cut the other into two pieces that end under its edges, and sew the two cut pieces first. Two thin strokes may cross whole. — supported by sources (Wilcom; measured fonts). The width at which "thin" ends is not sourced.
20. Allow two layers of stitching anywhere and a third only where it cannot be avoided; report any spot with three or more; never allow three on a tight curve. — supported by sources.
21. Where two same-colour satin bands would lie on each other over a long stretch, trim the lower one back to a narrow underlap along the upper one's edge. — my inference; supported only indirectly (full stacking is rare in measured files; one vendor warns that underlap builds height).
22. Order the parts of a knot from back to front: hanging ends first, loops next, knot last; keep the over-and-under choice the same everywhere. — supported by sources, but the order rests on one retailer write-up and a general depth rule.
23. Make sure two pieces that overlap do not share a stitch angle, so their needle points do not line up. — supported by sources (Campbell's condition for two and three layers); applying it as a check is my inference.

**Drop shadows (S5)**

24. Sew the shadow before the letters. — supported by sources.
25. Do not sew a 1–1.5 mm shadow as a free-standing sliver of that width. Draw each shadow piece 2.5–3 mm wide so that 1–1.5 mm of it lies under the edge of the letter stroke, and do not copy the whole letter underneath. — the wide under-piece is supported by sources (Campbell's reveal figures); "not a full copy" is supported only by a search excerpt and a retailer write-up; combining them for drop shadows is my inference.
26. Keep the shadow offset identical for every character. — supported by sources (search excerpt only).
27. Sew 4–5 mm strokes as satin, one column per stroke, loops and smooth curves in one column, split only at sharp corners; junctions as in rules 17–18. — supported by sources.
28. Choose the through stroke by smooth continuation or writing order and use the same choice in similar characters. — supported by sources.
29. Where the visible shadow would be under 1 mm, drop it or sew it as a run line; on caps suggest leaving the shadow out. — the cap advice is supported by sources; the 1 mm cut-off is my inference from the satin lower limit.

**Judging "messy" results (S6)**

30. Treat as errors, always: stitches converging on a point, runs of stitches under 1 mm, three or more layers at one spot, split-satin needle points lined up in a row. — supported by sources.
31. Inside one column the stitch angle must change smoothly; split the column at sharp corners instead of turning through them. — supported by sources.
32. Treat mixed stitch types inside one surface as an error. — supported by sources (one vendor comparison video and one vendor tutorial).
33. Compare the number of columns in a shape with the number of its strokes; if there are about twice as many, cut the shape again. — the baseline is supported by sources (measured fonts); the factor of two as a trigger is my inference.
34. Between neighbouring pieces either let the angles follow one flow or make them clearly different on purpose; small unplanned differences are the thing to remove. — my inference; sources praise both flow and deliberate contrast and say nothing about small random differences.
35. When a part is so small that its columns would be under about 1.5 mm wide, sew it as one fill or one simple satin shape with details on top. — the fallback is supported by sources (two expert examples); the size trigger is my inference.
36. Label angle contrast and split texture seen in a zoomed simulation as "visual, check at 1:1 or on a sample" and do not correct them automatically. — my inference, based on the statements that the screen differs from the sewn result.

---

## Sources that could not be read

- Outside this session's allowed network (they would have to be allowed in the session's network settings): `softwarehelp.mysewnet.com` (the drop-shadow help page), `blog.bernina.com`, `wilcom.com` (the blog, not the help site), `www.digitsmith.com` (forum).
- Refused the request (skipped, not worked around): `forum.embroideres.com` (HTTP 403). `embroiderylegacy.com` refused a plain download but its pages were readable through the page reader.
- Did not answer or returned an empty page in this session: `lindeegembroidery.com`, `images-magazine.com`. Their content is cited from the earlier notes only.
- Not available to the search tool: `reddit.com`. T-Shirt Forums threads were not opened after the other forum host failed; one thread is cited from a search excerpt.
- Earlier notes list further unreachable hosts (among them `mrxstitch.com`, `members.asicentral.com`, YouTube pages behind a bot check); nothing new was tried there.

## Searches that found nothing

- Korean, Japanese and Chinese searches on satin against tatami for small or one-colour shapes, and on shadow lettering, returned nothing usable beyond what the notes already hold.
- No page was found on digitizing a belt, a strap crossing or a knot of a garment.
- No page was found that tells a digitizer to offer a customer both a satin and a fill version.
- No page was found that gives a maximum number of satin columns for one shape.
