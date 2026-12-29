# Courses, manuals and tools for things with a grain: what is taught, what each software function is for, what Ink/Stitch can do

Research note, 2026-12-28 and 29. Topic: feathers, fur, hair, petals, leaves, water, clouds, scales. Ways W1-W8 as defined in the shared brief (W1 lines on a fill; W2 satin per piece plus lines; W3 satin per piece, no line; W4 void; W5 plate and reveal; W6 fill with shading; W7 patterned fill; W8 leave out or simplify).

Tags: `[V]` page, manual or source code read by me; `[L]` lecture read as a written lesson (the screen was not seen); `[S]` search result or title only (never the only support of a rule); `[?]` my inference. No photo was enlarged and no machine file was measured for this note, so there is no `[P]` or `[F]` here.

## What was read and how

- `[V]` **Vendor manuals.** Wilcom EmbroideryStudio online help (path `/28/`, copyright 2026): chapters Curved Stitching, Specialty Stitching, Patterned Stitching and Motif Stitching, 79 pages fetched, the texture pages read in full. BERNINA Embroidery Software help: Stitch Effects and Stitch Patterns (19 pages). mySewnet Digitizing help (3 topics) and its Stitch Guide (PDF). Brother PE-DESIGN 11 manual and Embrilliance Platform manual (stored copies of the vendor PDFs, as text). Embird Studio page "Fill parameters". One Embrilliance help page. ZSK EPCwin User Guide and two ZSK workbooks (PDF, as text).
- `[V]` **Vendor lessons.** Hatch blog lesson "Digitizing Animals" (B. Csaszar). Hatch Academy: public pages of 14 courses (chapter and lesson titles; the lessons are behind a login and were not opened) and its catalogue of about 80 courses.
- `[V]` **Independent teachers in text.** Marina Belova, three articles on fur and feathers (Russian school, English text).
- `[L]` **Written lessons.** 14 articles of two hoop shops (embroideryhoopstore.com, hoopingstation.com). Each is the shop's rewrite of a named YouTube lesson ("study note and commentary on the original creator's work") with its own hoop advice mixed in; reliability medium.
- `[V]` **Course lists.** A Japanese Wilcom trainer (curriculum, function list, inspection service: 3 pages) and two Chinese training schools (4 pages).
- `[V]` **Ink/Stitch.** Source code at commit 17704fb6 (parameters of fill, satin, stroke and pattern markers extracted with a script), the documentation pages for fill, satin and stroke tools and patterns, and four tutorials.
- `[S]` **YouTube.** 44 searches in ten languages through the shared helper (titles only). Captions were refused during the whole work, so every lecture named in section 1.3 is **not read**.
- **Not reached:** section 8.

## Short answer

1. **No course, book or standard was found that teaches the choice of a way for a grained thing as a unit of its own.** Texture is taught in three other places: inside *shading* courses, in one-function lessons (feather edge, carving stamp, hand stitch) and in one-animal projects (a dog, a teddy bear, a husky, a parrot). The search of YouTube titles in ten languages gave the same picture. The nearest things to such a unit: a Japanese Wilcom trainer sells a lesson of 2 to 3 hours on animal embroidery that shows three ways, from simple to elaborate (ITO; content not public), and a Chinese school lists 插针 (shades pushed into each other with ragged edges) as an advanced topic with a worked example (CN1).
2. **The most complete curriculum that could be read is Hatch Academy's shading course in three parts** (titles only). Its order is the order of questions a program can copy: light source, then stitch angles, then splitting objects, then "angles and outlines", then texture in one colour, then two colours and layers, then details (light fills, run details, feathered fills). Part 2 names the fork directly: "Shading Where Fills Define the Shape" against "Shading Where Outlines Define the Shape", and "Background Fabric as Part of Shading".
3. **Vendors name fur, not feathers.** The jagged or feathered edge is the one function vendors tie to a subject: Wilcom and BERNINA "imitate fur", mySewnet "realistic feathers or fur", Embrilliance and Embird likewise; Brother and ZSK name none (2.1). Tajima DG/ML by Pulse and Stitch Era have a function called Fur. No vendor has a function for bird feathers as pieces.
4. **One vendor lesson states the choice for a wing in words:** the Hatch teacher did not digitize each feather; she used one embossed fill whose pattern turns with the stitch angle (W7 in place of W2), a rough tatami with a curved fill for the fuzzy body (W6), and names satin patches with feathered sides as "most traditional" for fur.
5. **The functions carry hard limits that decide the way.** Jagged edge does not work with contour stitch. Hand stitch "is not so well suited" to tatami. A program split vanishes when the rows run parallel to its pattern lines (45° is the vendor's default advice). A motif fill ignores the stitch angle and has no automatic underlay. Brother's feathered edge cannot be combined with gradation, automatic direction or hole sewing.
6. **Ink/Stitch covers the plain ways and leaves the patterned ones to the caller.** W1, W2, W3 and W6 map onto existing methods. W5 has a ready helper (Selection to Knockdown Fill). W7 exists only as pattern markers (needle points where stitches cross a drawn line) and the stagger setting; there is no pattern library, no motif fill, no pattern that turns with the angle, no radial fill, no jagged edge on a fill. A feathered edge exists for satin only (`random_width_increase_percent`, `random_width_decrease_percent`, one value per rail).
7. **How the decision is trained:** by sewing the same subject in several ways (Hatch's daisy course goes redwork, sketch, filled and shaded), by planning lessons that come before every digitizing lesson, by "Try it" tasks and challenge designs, and by short decision trees in project lessons (hair: change of light means a new object and colour, change of direction means a new object in the same colour, a stray strand is left out). For grading, a Japanese trainer checks a student's finished file on 17 points (trims, order, underlay, tools used; the list is not public) against the bar "good enough to sell", and a Chinese school runs lecture, homework, trial sewing, correction. No rubric specific to texture was found.
8. **What surprised me.** The official manuals give almost no numbers for texture; the numbers come from teachers. And the Korean national standard site (NCS) was closed for an emergency security check at every try, so the Korean unit could not be read.

---

## 1. Which courses, books and standards teach textures, and what do they say?

### Takeaway

Texture has no chapter of its own in any curriculum that could be opened; the two near exceptions are a Japanese lesson on animal embroidery (ITO) and the Chinese topic 插针 (CN1). It appears under shading, under "stitch effects", and in single projects. What the readable material says about the choice of a way is in section 4; what it says about settings is in the rule table of section 6. The inventory below separates what was read from what is only a lead.

### Cited Findings

#### 1.1 Read: curricula and lessons

| id | Country, language | Provider | Course or lesson | What it holds on texture | How read |
|---|---|---|---|---|---|
| HA1 | Australia, English | Hatch Academy (Wilcom) | [Fundamentals of Shading Techniques, Part 1](https://academy.hatchembroidery.com/courses/fundamentals-of-shading-techniques-part-1), "21 video and text lessons" | Chapters SHB-01 light source; SHB-02 single layers (angles, splitting objects, angles and outlines, distortion, "Shading with a Single Color – Texture", "Texture on Flower", "Challenge Design 1"); SHB-03 two colours and two layers; SHB-04 details (among them "Shading with Feathered Fills"); SHB-05 run stitches. Lesson order in section 4.1 | `[V]` titles only |
| HA2 | same | same | [Modern Shading Techniques, Part 2](https://academy.hatchembroidery.com/courses/modern-shading-techniques-part-2) | SHI-01 "Shading Where Fills Define the Shape"; SHI-02 "Shading Where Outlines Define the Shape"; SHI-03 "Background Fabric as Part of Shading"; SHI-04 washed watercolour look with blended layers; SHI-05 and SHI-06 black backgrounds and varying density on black fabric | `[V]` titles only |
| HA3 | same | same | [Creative Shading Techniques, Part 3](https://academy.hatchembroidery.com/courses/creative-shading-techniques-part-3) | artistic colours, mixed media, "Realistic Traditional Shading", review, "Final Challenge Design" | `[V]` titles only |
| HA4 | same | same | [Analyzing Artwork & Existing Designs with the Daisy](https://academy.hatchembroidery.com/courses/analyzing-artwork-existing-designs-with-the-daisy) (AA-22) | "learning to think like a digitizer": the same daisy as redwork, as sketch style, as filled and shaded, then "going deeper"; each stage ends with "Try It!" | `[V]` titles only |
| HA5 | same | same | [Digitizing the Rose, Shading, Part 3](https://academy.hatchembroidery.com/courses/digitizing-the-rose-shading-part-3) (AA-07) | Order of a flower: "The Shaded Rose Decisions", colours, planning, "Stem and Leaves", "Basic Rose Petals", "Petal Highlights", "Shading the Petals", "Folded-over Petal Edges", "Global Underlay"; 11 "Try It" tasks | `[V]` titles only |
| HA6 | same | same | [Digitizing Animals with Hatch](https://academy.hatchembroidery.com/courses/digitizing-animals-with-hatch) ("Two Creative Ways to Bring Pets to Life", a dog) | one lesson; the only course in the catalogue named after an animal ([collection page](https://academy.hatchembroidery.com/collections/pets-and-animals)) | `[V]` titles only |
| HA7 | same | same | one-function and project courses: [Hand Stitch](https://academy.hatchembroidery.com/courses/hand-stitch) (AA-04), [3D Flowers with Hand Stitch](https://academy.hatchembroidery.com/courses/3d-flowers-with-hatch-s-hand-stitch) (AA-11), [Multi Blend](https://academy.hatchembroidery.com/courses/multi-blend-basics-profiles-editing) (HT4-01), [Bluebell Flower](https://academy.hatchembroidery.com/courses/digitizing-simple-but-complex-designs-with-the-bluebell-flower) (AA-23), [Freehand tool](https://academy.hatchembroidery.com/courses/learning-to-digitize-with-the-freehand-tool) (AA-16: sketch tree, holly, oak leaf) | "how and when to use" the hand stitch effect, on outlines and on fills; projects run planning lesson, then "analyzing the finished design", then digitizing | `[V]` titles only |
| HA8 | same | same | [Basic Stitch Types](https://academy.hatchembroidery.com/courses/basic-stitch-types), [Decorative Stitch Types](https://academy.hatchembroidery.com/courses/Decorative-Stitch-Types), [Stitch Effects](https://academy.hatchembroidery.com/courses/stitch-effects) | one lesson each; the first opens with "One of the first decisions a digitizer makes is how each one should be stitched" | `[V]` titles and blurb |
| HB | Australia, English | Hatch blog, Bernadett Csaszar, 2018 | [Digitizing Animals with Hatch Embroidery, free King Parrot design](https://blog.hatchembroidery.com/digitizing-animals-with-hatch-embroidery-free-king-parrot-design/) | Four ways for fur and feathers, with the design file given away (section 4.2) | `[V]` full |
| MB1 | Russia, English text | Marina Belova | [The basic ways of imitating fur and feathers manually](https://forum.embroideres.com/articles.html/articles/the-basic-ways-of-imitating-fur-and-feathers-manually-in-machine-embroidery-r105) | Manual objects against automatic Fur effects; "hand embroidery first" | `[V]` full |
| MB2, MB3 | same | same | [Stitch Era fur](https://forum.embroideres.com/blogs/entry/9-imitation-of-wool-and-birds-feathers-of-stitch-era-liberty), [Tajima DG/ML by Pulse fur](https://forum.embroideres.com/blogs/entry/10-imitation-of-wool-and-birds-feathers-of-tajima-dgml-by-pulse/) (30 Nov 2013) | What the two Fur functions do and cannot do | `[V]` full |
| ITO | Japan, Japanese | 糸の帆 (itonoho), Wilcom dealer; trainer 山本凌哉 | [course list](https://itonoho.com/wilcom-training/) (one-to-one, units of 1 to 3 hours), [function list](https://itonoho.com/es-tool/), [inspection of a student's file](https://itonoho.com/correction/) | Three groups: special, basics, techniques. Technique units: 動物刺繍 (animal embroidery; difficulty 4 of 5, the highest in the group; 2-3 hours): 「初心者さん向けの簡単な作り方から玄人向けの凝った作り方まで、3パターンの作り方を紹介」 (three ways of making are shown, from a simple one for beginners to an elaborate one for experts), aimed at a lifelike coat; 手縫い風刺繍 (hand stitch effect); グラデーション刺繍 (gradation); 独自ステッチ刺繍 (a stitch of one's own). The function list has 「ぼかしステッチの使いどころ」 (where to use the jagged edge) and trapunto | `[V]` course pages; lessons not public |
| CN1 | China (Guangzhou), Chinese | 联科绣花网 training centre, Wilcom | [prospectus](https://www.6xiu.com/jpx.htm), [video course contents](https://www.6xiu.com/jyc.htm), [online one-to-one teaching](https://www.6xiu.com/ydypx.html) | Video course: basics 60 videos (260 min), advanced 20 (130 min), worked examples 37 (930 min). Topics on texture, by title: basics 用户自定义分割 (user-defined split) and 锯齿形针 (zigzag stitch); advanced 插针, 提花凸纹效果 (raised jacquard effect), 周线针/周线螺纹针 (contour and spiral contour stitch), 主题花纹填针/制作 (motif fill and making motifs); examples 插针全过程 (插针 from start to end). Four stages: entry, techniques, refinement, special embroidery | `[V]` titles only |
| CN2 | China (Jinjiang), Chinese | 创虹绣花网 training | [prospectus](https://www.ch66.cn/page.php?s=cjzb) | Tajima or Wilcom E4.2, 20 days to a month, no syllabus by subject | `[V]` |
| ZSK | Germany, German and English | ZSK Stickmaschinen ("ZSK Digitizing Academy"), software EPCwin and BasePac | [training page](https://www.zsk.de/de/software/learning-und-support/); workbooks of the basic course for [EPCwin 7](https://www.zsk.de/pdf/software/training/training-epcwin71-d.pdf) (34 pages) and [BasePac 10](https://www.zsk.de/pdf/software/training/training-basepac_d.pdf) (28 pages); [EPCwin User Guide](https://www.zsk.de/pdf/software/training/epcwin_user_guide_english.pdf) (49 pages) | The basic course has run, satin, structured satin for letters, fill, parameters and editor, and nothing on texture: a contour can be filled "mit anderen Stichwiederholungen", which gives "eine Struktur bzw. ein Muster" (a structure or a pattern). The maker also sells Bonnie Nielsen's book and runs a free online academy with quizzes and certificates (campus.zsk.de, not on the allowed list) | `[V]` PDFs as text |
| L1 | USA, English | shop rewrite of a Wilcom ES lesson (penguin) | [Stop Letting Tatami Flatten Your Art](https://hoopingstation.com/blogs/articles/stop-letting-tatami-flatten-your-art-wilcom-embroiderystudio-texture-tricks-that-stitch-cleaner-and-sell-better) | satin against tatami by sheen; sky and water with open curved fills | `[L]` |
| L2, L3 | same | shop rewrite of "Kathleen", PE-Design | [Realistic animal fur, part 1](https://embroideryhoopstore.com/blogs/articles/digitizing-realistic-animal-fur-in-pe-design-manual-punch-custom-motifs-and-feathering-that-actually-sew-out), [part 2](https://embroideryhoopstore.com/blogs/articles/pe-design-manual-punch-tool-part-2-turn-satin-blocks-into-realistic-fur-without-bulletproof-stitching) | short, curly and long fur as three recipes | `[L]` |
| L4 | same | shop rewrite, Threads Embroidery Software | [Digitizing portrait hair](https://embroideryhoopstore.com/blogs/articles/digitizing-portrait-hair-in-thread-embroidery-software-the-less-detail-better-stitches-method-that-saves-hours) | hair as tone blocks, with a decision tree | `[L]` |
| L5 | same | shop rewrite, Ricoma Chroma | [From pet photo to profit](https://embroideryhoopstore.com/blogs/articles/from-pet-photo-to-profit-digitize-realistic-fur-in-chroma-then-hoop-sweatshirts-fast-with-hooping-station-magnetic-frames) | husky at left-chest size | `[L]` |
| L6, L7, L8 | same | shop rewrites of Sue (OML Embroidery), Hatch | [Feather edge 1](https://embroideryhoopstore.com/blogs/articles/make-satin-stitches-look-like-fur-feather-edge-in-wilcom-hatch-without-turning-your-design-into-a-mess), [2](https://embroideryhoopstore.com/blogs/articles/wilcom-hatch-feather-edge-effect-turn-a-plain-satin-stitch-into-fur-fuzz-and-soft-shading-without-wrecking-your-stitch-out), [3](https://hoopingstation.com/blogs/articles/make-satin-stitches-look-like-fur-dialing-in-wilcom-hatch-feather-edge-without-wasting-a-single-test-sew-out) (L8 found, not read) | which side to feather, minimum widths | `[L]` L6, L7 |
| L9 | same | shop rewrite, DRAWings | [Teddy bear, fur texture with R5](https://embroideryhoopstore.com/blogs/articles/creative-drawings-teddy-bear-lesson-make-fur-texture-with-r5-and-control-stitch-direction-like-a-pro) | pattern plus direction | `[L]` |
| L10 | same | shop rewrite of Sue (OML), Embird | [Embird Studio parameters](https://embroideryhoopstore.com/blogs/articles/embird-studio-parameters-that-actually-change-your-stitch-out-underlay-motif-scale-gradients-and-fur-edges-without-the-guesswork) | Random Broadening for fur and feather edges | `[L]` |
| L11 | same | shop rewrite, Melco DesignShop | [Split Element, leaf veins](https://embroideryhoopstore.com/blogs/articles/designshop-v10-split-element-make-interlaced-letters-and-add-leaf-veins-without-extra-trims-the-production-safe-way) | order of a leaf | `[L]` |
| L12 | same | shop rewrite, Hatch | [Branching for floral designs](https://hoopingstation.com/blogs/articles/hatch-branching-for-floral-designs-remove-jump-stitches-add-textured-leaves-and-keep-perfect-layering) | satin petals against textured tatami leaves | `[L]` |
| L13 | same | shop rewrite, BERNINA V6 | [Carving stamp textures](https://embroideryhoopstore.com/blogs/articles/make-flat-designs-look-sculpted-carving-stamp-textures-in-bernina-embroidery-software-6-plus-a-clean-stitch-out-on-garments) | koi scales as stamps on one fill | `[L]` |
| L14 | same | shop rewrite, PE-Design NEXT | [Engrave vs emboss](https://embroideryhoopstore.com/blogs/articles/engrave-vs-emboss-in-pe-design-next-build-custom-textured-fills-and-stamps-with-programmable-stitch-creator) | sunk and raised pattern regions | `[L]` |
| L15 | same | shop rewrite of an Embroidery Legacy promotion | [Digitizer's Dream Workshop breakdown](https://embroideryhoopstore.com/blogs/articles/from-sketch-to-stitch-without-the-guesswork-a-digitizer-s-dream-workshop-breakdown-plus-the-magnetic-hoop-reality-check) | nothing on texture; "stitch every design twice", keep a settings notebook | `[L]` |
| IS-T | international, English | Ink/Stitch project | tutorials [Multicolor Satin](https://inkstitch.org/tutorials/multicolor_satin/), [Color Blending](https://inkstitch.org/tutorials/color-blending/), [Random Satin](https://inkstitch.org/tutorials/random_satin/) (sample file of a bee), [Satin Stitch Edges](https://inkstitch.org/tutorials/satin-edges/) | how the engine's random satin edges and blends are meant to be used | `[V]` local copy of the documentation |

#### 1.2 What these curricula say about choosing a way

- Hatch's shading course puts **angle before colour and outline before detail** (W3 is taught before W2 and W6), and its Part 2 teaches the fork between ways as two parallel chapters, fills define the shape or outlines define the shape; a third chapter treats the cloth as a tone, which is W4. "Shading with Feathered Fills" stands under *details*: ragged edges are added to a finished simple base, they do not build it. Lesson order and wording: section 4.1 (HA1, HA2 `[V]` titles).
- Outside the West the units are named after the **technique**: 插针 is the Chinese trade word for two or more shades pushed into each other with jagged-edged satin or tatami (sibling note `plants.md`, source PS11): a blend made with what the Western manuals call a jagged or feathered edge. The one unit named after a **subject** is the Japanese 動物刺繍, and it promises three ways, not one (ITO, CN1 `[V]` titles).
- The written lessons agree on one opening move for fur and hair: decide the directions on paper before any tool is chosen (L2, L4, MB1; section 4.3).

#### 1.3 Leads: lectures found by title, not read (captions refused)

`[S]` for all of it. The full list is in the data file `courses_manuals_and_tools.json` next to this note: 120 lectures (id, address, channel, minutes, the search that found each, a flag for the eleven to read first) and 79 written lessons of the two shops (14 of them read). What the titles show:

- **English.** The Takeup (Erich Campbell): episodes 8, 13, 18, 22, 29, 49, 55, 56, 57, 64, 68, 71, 105, 142, 153, 238, 239 and 274 touch analysis of designs, deconstruction, line-defining stitches or specialty textures. Episodes 56, 68, 71, 135 and 142 and the short fur review were read from stored captions by the sibling notes `feathers_and_birds.md` and `hair_and_fur.md`. Episodes 238 and 239 ("Line-Defining Stitches", parts 1 and 2) and 274 ("Selling Specialty Stitches & Textures Followup") are the open ones. Melco has a 70-minute lecture whose title is exactly this subject, "Realistic fur, feathers and foliage" (seen in French machine translation). Hatch, Wilcom, BERNINA, Floriani and Generations have short lessons on single functions (feathered edges, organic stitching, hand stitch, carving stamps).
- **Spanish and Portuguese.** The richest field for fur: Arzefera, a Wilcom school with numbered monthly courses and six lessons on "pelaje", and Johan Designs, "Digitizing Pets in Wilcom: Mastering Fur Textures and Layering Techniques" (194 minutes).
- **Japanese.** ラブキモノ刺繍, 「【動物刺繍おススメ勉強法】犬や猫など毛並みのあるアニマル刺しゅう♪」 (a recommended way to study animal embroidery with fur): the one title about *how to learn* this. コイトネコ keeps a daily practice diary, 「ミシン刺繍朝練」, with days 655 to 694 on the fur of a cat.
- **Korean.** No lecture names feathers (깃털) or fur (털 표현). Found: lessons for the Wings software on gradation and on a flower with random stitch (펀머), a numbered PE-DESIGN 10 course (Dongbae Park: gradation, stamps, pattern shapes), one Hatch channel (해치펀칭).
- **Chinese, German, Turkish, Urdu and Hindi, Russian.** Only general Wilcom courses by title, nothing on fur, feathers or hair. Chinese lessons seem not to live on YouTube `[?]`.

#### 1.4 Leads from the older notes of this project (not opened again)

Balboa Threadworks classes 1 to 12 (the last on blending and shading); Embroidery Legacy Digitizer's Dream Workshop (weeks "Satin Rose with Color Blending" and "Fills, Blending & Gradients") and Dream Course levels 1 to 3; Lindee Goodall's eight volumes and *Anatomy of a Design*; Bonnie Nielsen, *Punch* (Verlagshaus Gruber, 2010); John Deer, *Digitizing Made Easy* (Krause, 2008); the India NSQF qualification. All are `[S]` in `자수 펀칭 판단 규칙집/curricula_and_skill_ladder.md` and stay `[S]` here.

### Inferences

- `[?]` The absence of a "feathers" or "fur" unit is itself a finding: schools teach **angle, split, layer, edge** as general skills and expect the student to apply them to any grained thing. A program should therefore hold the decision as general tests (size of a piece, number of pieces, whether the art draws lines, whether the edge is soft) and not as one recipe per animal.
- `[?]` Where a school does teach a subject by name, it is always fur (pets sell), never feathers, scales or water. Rules for feathers must be borrowed from fur (soft zones) and from flowers and leaves (pieces with a midrib).

### Gaps

- Hatch Academy lesson content (login), Balboa, Embroidery Legacy courses, both books: not read. Their chapter titles alone support only the order of teaching, not any setting.
- No Korean **curriculum** text was read: the NCS site was closed (section 8). From Japan and China only course lists were read (ITO, CN1, CN2); the German workbooks (ZSK) cover the basics only.
- All of section 1.3 is unread.

---

## 2. Vendor manuals: for every texture function, the vendor's own words on what it is for and where it stops

### Takeaway

The manuals describe **tools, not subjects**. In the manuals of seven vendors (and two more products known through a teacher) only the ragged edge is tied to a subject (fur, once "feathers or fur"), and once a curved fill to "leaves, petals" (ZSK). Everything else is described by effect: "movement", "light and shade", "depth", "hand-stitched". The limits are the useful part for a program: several functions cannot be combined (jagged edge with contour stitch, feathered edge with gradation, motif fill with a stitch angle), and a patterned fill only shows when the rows cross the pattern.

### Cited Findings

Source ids: `WS-n`, `WC-n`, `WP-n`, `WM-n` are pages n of the Wilcom chapters Specialty, Curves, Patterns and Motifs, at `https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Decorative/specialty/specialty-n.htm` (likewise `curves/curves-n.htm`, `patterns/patterns-n.htm`, `motifs/motifs-n.htm`). `BE-n`, `BP-n` are BERNINA Effects and Patterns, at `https://softwarehelp.bernina.com/en/MainHelp/PART_Decorative/effects/effects-n.htm` and `…/PART_Decorative/patterns/patterns-n.htm`. Only the first page of each family is linked below. `MS` mySewnet; `BR` Brother PE-DESIGN 11 manual; `EB` Embird; `EM` Embrilliance; `ZSK` the EPCwin User Guide of ZSK (linked in 1.1). All `[V]` unless marked.

#### 2.1 Edges that are not a clean line (soft edge of fur, down, hair, grass)

| Function | Vendor's words on purpose | Limits and settings the vendor states | Source |
|---|---|---|---|
| **Jagged Edge**, Wilcom EmbroideryStudio (called Feather Edge in Hatch) | "Create rough edges, shading effects, or imitate fur and other fluffy textures" | On satin or tatami, with or without program splits. "It doesn't work with Contour stitch". With tatami "use diagonal backstitch for best results". Side 1, Side 2 or both; Roughness 1 to 10; Range = the margin inside which the stitch ends fall | [WS-1](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Decorative/specialty/specialty-1.htm), WS-8 |
| **Textured Edge**, BERNINA | "add rough edges to objects, create shading effects, or imitate fur or other fluffy textures" | one side or both; a Texture slider and a Span slider | [BE-1](https://softwarehelp.bernina.com/en/MainHelp/PART_Decorative/effects/effects-1.htm), BE-2 |
| **Feathered Satin**, mySewnet | "For lifelike realistic feathers or fur, use Feathered Satin"; the "start and end points of the stitches are random rather than all parallel" | a column type, not an effect on a fill; feather one side (A or B) or both; "Set length of stitches from 2 to 30mm. Select density from 2 to 40" (lower number = closer) | [MS guide, p. 21-22](https://softwarehelp.mysewnet.com/SampleGuides/100/mySewnetEmbroidery_DigitizingGuide_100.pdf), [MS help](https://softwarehelp.mysewnet.com/MSW/140/Digitizing/Topics/Feathered_Satin.htm) |
| **Feathered edge**, Brother PE-DESIGN 11 | a sewing attribute of satin and fill regions: "Specify the edge of the stitching where the feathered edge is to be applied" (top edge only, bottom edge only, top and bottom), a pattern from a list, and its width | "available only when a shape pattern is selected". Not selectable "When a gradation is specified", "When the sewing direction is set to [Auto]", "When hole sewing is specified". Seen from the other side: gradation and "Running Stitch Path" are switched off "When a feathered edge is specified" | [BR, p. 382-383](https://download.brother.com/welcome/doch101410/ped11_im02en.pdf) |
| **Feathering** (satin), Embrilliance StitchArtist | "Feathering the edges of satin columns is a good way to simulate animal fur. Overlap multiple layers to make a more realistic appearance." | the example is three satin rings, sewn outer to inner, overlapping slightly | [EM manual, StitchArtist, Satin](https://embrilliance.com/emb_downloads/pdf/1180/EmbrilliancePlatformWin1180.pdf) |
| **Feathering** (fill, Level 2), Embrilliance | "the extending and shortening of the edges of the fill in a random manner"; "By feathering the edges, you can create simple fur effects." | such a fill "generally would be used over some other design objects for coverage"; left and right, inside and outside are set separately; left and right can swap when the outline is edited | same manual, Fill objects |
| **Max. Random Broadening** and **Random Shift**, Embird Studio | Broadening: "the maximum random extension of fill stitches to the side. This setting adds a 'ragged edges' effect". Shift: "to create a more organic, irregular appearance, which is useful for creating effects such as fur" | parameters of a plain fill | [EB](https://www.embird.net/machine-embroidery-tutorials/studio-next/par_fill.htm) |
| **Fringe**, ZSK EPCwin (satin and GiS Fill) | "Edge fringe effect"; no subject is named | absolute 0-99 (in 1/10 mm), or relative 0-100 % "as a percentage of column width" | ZSK guide, ch. 2.3, 3.5 |
| **Fur**, Tajima DG/ML by Pulse (as reported by a teacher, not the vendor) | a satin whose stitches are "broken into very flat zigzags"; choice None (plain satin with ragged edge), Automatic, or Number (zigzags per stitch; she sewed 1 and 4) | edge type, density, shortening and gradient density stay adjustable; result found "by a trial and error method of density, type and zigzag length" | MB3 |
| **Fur Fill Pattern**, Stitch Era (same teacher) | contour, stitch directions and "Effect Lines" cut a satin object into sections; each section has one straight edge on the effect line and one jagged edge | entry and exit, density per section, underlay and sequence cannot be changed; her verdict: making it by hand is simple and gives control of every object | MB2 |

#### 2.2 Hand look

| Function | Purpose | Limits and settings | Source |
|---|---|---|---|
| **Hand Stitch**, Wilcom ES and Hatch | "Create hand-stitch effects which combine randomized stitch length, angle and count". The model named: "embroiderers tend to use 'long & short' satin stitching or contoured runs to fill large areas. This is the effect we are aiming for." | Length 0-5, Angle 0-5, Count factor, Random 1-5, Variant 1-10. Works best with Auto Split off; high Length values can produce jumps; "For smaller objects, turn off underlay."; open the spacing as the count rises; "Tatami fill is not so well suited for use with Hand Stitch effect"; with satin use more spacing and lighter underlay | WS-7 |
| Organic stitching (heading for the two above) | Hand Stitch and Jagged Edge "can be applied to satin, tatami, run, backstitch, and other stitch types, to imitate hand stitching" and fur | | WS-6 |

#### 2.3 Rows that bend (grain that follows the form)

| Function | Purpose | Limits and settings | Source |
|---|---|---|---|
| **Contour stitch**, Wilcom | "creating a contoured, light and shade effect"; "a sense of movement in contrast to flatter fills created by tatami stitching" | only on Column A, Column B, Circle and Ring objects. Standard keeps the same number of lines, so they crowd where the shape narrows; Spiral; Even Density (can fall back to Standard). "When you digitize shapes with pointed ends – e.g. leaves, diamonds, stars – cut the ends to prevent the stitches from bunching." | [WC-2](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Decorative/curves/curves-2.htm), WC-3, WC-4 |
| **Offset fill**, Wilcom | rows parallel to the outline | "best used for open fills with low stitch counts. Stitch angles have no effect" | WC-5 |
| **Spiral fill**, Wilcom | "useful when trying to emphasize movement" | simple shapes without holes | WC-6 |
| **Radial fill**, Wilcom | satin, tatami or program split radiating from a centre | Against bunching at the centre: a bigger hole, move the centre into a hole or outside the object, "Use larger stitch spacing – increase by about 20%", a jagged inside edge, no patterns near the centre, edge-run underlay for small objects | WC-7 |
| **Florentine** and **Liquid**, Wilcom | rows follow one guide line (Florentine) or two (Liquid) | the guide must cross both sides of the object, needs at least 3 points and must not cross itself (wording and numbers in `결로 표현하는 자수 규칙집/light_fields_and_tools.md`) | WC-10, WC-11 |
| **Curved Fill**, ZSK EPCwin | rows "follow the natural curvature of your contour"; "a more natural look for organic shapes like leaves, petals, and flowing designs" | shortening 0-70 % "in tight curve areas"; 1 to 3 passes; "Round Reversal" is "ideal for very organic shapes" | ZSK guide, ch. 2.5 |
| **Wave Fill**, BERNINA | "lets you contour fill stitches along a digitized guideline. Stitches follow the line but maintain uniform density and needle penetration patterns." | on a Fancy Fill only by a detour: "you need to first apply the effect to a Step fill before converting" | BE-1, [BP-2](https://softwarehelp.bernina.com/en/MainHelp/PART_Decorative/patterns/patterns-2.htm) |
| **Star Fill**, BERNINA | "generates radial turning stitching in several stitch types such as Satin and Step stitch" | | BE-1 |
| **MultiWave Fill**, mySewnet | a wave pattern "defined by a line, or lines, drawn on the fill area" | density 2 to 40; motifs optional | [MS](https://softwarehelp.mysewnet.com/MSW/140/Digitizing/Topics/MultiWave_Fill.htm) |
| Wave, Contour, Radial, Square, Rounded effects, Embird | effects on a plain fill; "Radial, Square, and Rounded effects generate stitches in a spiral originating from the Focus Point" | "Motif Fill is compatible exclusively with the Wave effect." | EB |
| Direction, Brother | "[Manual straight line]: Sews at a fixed angle"; "[Auto]: Automatically varies the sewing direction according to the shape of the region" | separate sew types exist for Concentric Circle, Radial, Spiral and Flexible Spiral stitch (manual p. 390) | BR, p. 382, 390 |

#### 2.4 Patterns inside a fill (scales, rows of small feathers, veins, bark)

| Function | Purpose | Limits and settings | Source |
|---|---|---|---|
| Tatami offsets, partition lines, random factor, Wilcom | texture from where the needle falls: offset fractions give even texture (0.25), strong horizontal lines (0.00 or 1.00), light lines (0.5) or diagonals; up to eight partition offsets | Random factor: "around 50% generally gives good results" | [WP-2](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Decorative/patterns/patterns-2.htm) to WP-5 |
| **Program Split**, Wilcom | "decorative fill and outline technique where needle penetrations form repeating tiled patterns" | "If rows are parallel with pattern lines, they will rarely intersect and the pattern may not be visible." Hence: "A 45° stitch angle is suitable for most patterns." Satin-in-satin has the fewest stitches; satin-in-tatami suits small patterns and wide spacing; tatami-in-tatami suits large objects. The background tatami "should not have a distinct appearance which may obscure the program split pattern", so "typical offsets are in the range 0.2 mm to 0.4 mm." Spacing here means: "For tatami this is the distance between two forward rows of stitches" | WP-6, WP-7, WP-9 |
| **Flexi Split**, Wilcom | "It is both a patterned and curved fill"; "intended for use with objects with turning stitches or varying column width" | Size X and Y, Indent, column and row spacing and offsets | WC-8 |
| **Fancy Fill**, BERNINA | "Use it to fill wide and large areas with repeating patterns while keeping the appearance of a solid field of stitching." | "While stitch angle has no effect on pattern layout, it does affect clarity." | BP-2 |
| **Sculptured Fancy Fill** and **Elastic Fancy Fill**, BERNINA | Sculptured: for objects with turning stitches, "three dimensional, turning pattern effects which can't be achieved by Fancy Fill alone". Elastic: "the pattern follows the stitch angle and may be scaled to fit the width of the object" | Elastic is "intended for use with objects with turning stitches or varying column width" | BP-2, BP-3 |
| **User-defined split**, Wilcom | "add detail to filled objects by digitizing lines of needle penetrations" | mostly on tatami and satin; with satin "it's best to turn off auto-split"; "split lines should be approximately perpendicular to the stitch angle" | WP-14 |
| **Carving Stamp**, Wilcom and BERNINA | "A needle penetration is placed wherever a stitch intersects with the vector or embroidery shape." A stamp "can be any vector and/or embroidery shape" | on "outline objects with Satin stitch type, and closed objects with Satin/Step/Fancy stitch type". Softened Stamp; Raised Stamp removes "any splits within the combined closed boundaries of a carving stamp" | BP-4, BP-8, WP-15, WP-20 |
| **Carving lines**, Embrilliance | "The carving line generates needle penetrations where the normally-generated stitches intersect the carving line." | "in high-density areas, your fabric may lash up as the needle is penetrating closely together"; the manual's way out is two fills laid over each other, each at half density. A fill with pattern "None" emulates satin "for fills that are only going to be carved" | EM manual, Carving lines, Fill Pattern, [EM help](https://embrilliance.com/Help/Platform%20Mac%201169/fillobjects.htm) |
| **Carvings**, Embird | "Additional lines and curves can be integrated into patterned fills using Carvings objects" | they "must directly follow the Fill object and its openings" | EB |
| **Stamp**, **Engraved Line / Region**, **Embossed Region**, Brother | "You can create engraved/embossed effects by stamping stamp patterns into a shape." | stamps go on regions with "the satin stitch, fill stitch and programmable fill stitch"; the convert commands "can only be used with shape pattern" | BR, p. 66-67 |
| Comfort Fill modes and Design Programs, ZSK EPCwin | "Shadow Hatching": "Lighter fill with visible gaps – good for shading effects"; "Shadow Macro": "predefined stitch patterns (macros) instead of simple rows"; "Stitch Tuff": "Textured fill for raised, tufted effects"; programs "Fabric Hollow", "Honeycomb Hollow", "Brick Fill", "Spiral Fill" | "Rhythm" 0-10 "Controls the stagger pattern. Includes Casual (random) and Macro modes"; plain fill "Density" typically 4-6 (in 1/10 mm; between which rows is not said) | ZSK guide, ch. 2.2, 3.6 |
| **Motif Fill**, Wilcom | "It is generally used for open stitching and special effects. Alternatively, it can be layered over top of solid stitching backgrounds." | "Auto Underlay is deactivated with motif fills and stitch angle has no effect." The rotation angle "overrides the stitch angle" | [WM-6](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Decorative/motifs/motifs-6.htm), WM-8 |
| Fill Pattern, Embrilliance | "you can adjust the pattern to have needle lands that form texture" | "If you make your pattern too wide, it will not be visible unless the shape itself is wide enough." Randomness of the needle points makes a tatami "appear smoother" | EM help |

#### 2.5 Tone by spacing and layers (shading inside one zone)

| Function | Purpose | Limits and settings | Source |
|---|---|---|---|
| **Accordion Spacing**, Wilcom | "Vary stitch spacing between dense and open fill, producing gradient and shading effects" | "It is best used with tatami fill." Profiles Linear, Exponential, Concave, Convex, Custom. Tips: apply Trapunto, turn off Auto Underlay | WS-14 |
| **Trapunto**, Wilcom | "automatically shifts underlying travel runs to the edges of complex tatami fill objects so they remain hidden" | overrides the tatami backstitch setting; meant to be combined with Accordion, Liquid and Florentine | WS-15 |
| **Multi Blend**, Wilcom (replaces Color Blending) | "From sunsets to wood grains"; the sample page: "realistic shading on leaves, feathers, and waves", done with "layered radial fill effects to create a sense of movement" | on Complex Fill with tatami; curved blends need Column A, B or C; "To reduce moiré patterns, slightly adjust row spacings or angle between layers."; Auto Underlay off and Trapunto on by default | WS-16 to WS-19 |
| **Color Blending**, BERNINA | "blending two colored layers in an embroidery object" | built by "duplicating the object, then applying Gradient Fill and Travel on Edges to both layers". "Turn off underlay. Turn on 'Travel on edges'." Four profile pairs. On Step Fill objects and on Satin, Blanket and Zigzag borders | BE-6, BE-7 |
| **Gradient**, Embird | "Gradients are vital for achieving 3D-style shading and color blending through overlapping fills." | example in the vendor's figures: spacing 0.4 with gradient 10.0 ends at 10.4 (row distance, units as printed); with loose gradients "enable Use Jumps" | EB |
| **Gradient**, Embrilliance | "Gradients are an effect, and not used to provide coverage as a regular fill might." | a start density and an end density | EM manual |
| Gradation, Brother | density that changes across a region | not available when the direction is Variable, for text, or "When a feathered edge is specified" | BR, p. 382 |
| Open stitching, Stippling, Maze, Wilcom | "interesting textures and low stitch counts for larger embroidered areas"; Maze is "double-spiral stitching that never crosses itself" | stitch angles have no effect on Stippling and Maze | WS-10, WS-12, WS-13 |

### Inferences

- `[?]` The vendors' wording gives a clean split of the ways by function. W3 and W6 are served by edge and spacing functions; W7 by split, stamp and motif functions; W1, W2, W4, W5 and W8 have **no function at all** in any manual read. They are plain objects placed by the puncher, so the choice among them cannot be learned from a manual.
- `[?]` P38 and P40 together explain why teachers layer: one object cannot be both ragged-edged and graded (Brother), or both contoured and ragged (Wilcom), so the effect is split over two objects.
- `[?]` "Fur" in every manual means a ragged *edge*; none of the manuals speaks of the *inside* of a fur zone. The inside is left to stitch angle and to layering.

### Gaps

- Hatch's own manual was not found on an allowed host; Hatch facts come from the Hatch blog and from the Wilcom manual (same vendor, other names: Feather Edge, Embossed fill, Ripple).
- Tajima DG by Pulse: the Fur stitch is described only through Belova (MB3) and one anonymous article. The manuals of Ricoma Chroma, Richpeace, DRAWings and Melco DesignShop were not read (section 8).
- The BERNINA pages 3D Globe and Morphing were not read.

---

## 3. What Ink/Stitch can do today, for each way and for each texture function

### Takeaway

Ink/Stitch (source at commit 17704fb6, read on 2026-12-28) has the plain building blocks and almost none of the decorated ones. A satin with a ragged edge, a fill whose rows follow one guide line, a linear colour blend, a spacing that opens linearly, and needle points along drawn lines all exist under exact parameter names. Missing are every pattern library, a pattern that turns with the form, a radial fill, a second guide line and a ragged edge on a fill. For those the calling program has to produce paths, or the stitches themselves.

### Cited Findings

#### 3.1 Building blocks, with the names used in the file (`[V]` source code)

- **Fill**, parameter `fill_method`: `tatami_fill`, `circular_fill`, `contour_fill`, `cross_stitch`, `guided_fill`, `linear_gradient_fill`, `meander_fill`, `tartan_fill`, `legacy_fill`. Defaults: `row_spacing_mm` 0.25, `max_stitch_length_mm` 4.0, `staggers` 4. (`lib/elements/fill_stitch.py`)
- **Satin**, parameter `satin_method`: `satin_column`, `e_stitch`, `s_stitch`, `zigzag`; split stitches by `split_method`: `default`, `simple`, `staggered`. Default `zigzag_spacing_mm` 0.4 (peak to peak). (`lib/elements/satin_column/satin_column.py`)
- **Stroke**, parameter `stroke_method`: `running_stitch` (run or bean), `ripple_stitch`, `zigzag_stitch`, `manual_stitch`. Defaults: `running_stitch_length_mm` 2.5, `line_count` 10 for ripples. (`lib/elements/stroke.py`)
- **Pattern markers**: a path grouped with an element and marked by "Selection to pattern". "Strokes will be used to add stitches, while patterns with a fill will remove stitches from the embroidery element." The target "can be either a satin column or fill area. Patterns will also work on strokes, but they may not be the best target". An Interval and an Offset choose which crossings count. ([Patterns](https://inkstitch.org/docs/stitches/patterns/) `[V]`; `lib/patterns.py` `[V]`: a point is added wherever one stitch of the element crosses the pattern path, in every stitch group of the element; an area pattern removes the inner points of top fill rows and the split stitches of a satin, and keeps row ends, underlay and travel.)
- **Tools** ([Fill](https://inkstitch.org/docs/fill-tools/), [Satin](https://inkstitch.org/docs/satin-tools/), [Stroke](https://inkstitch.org/docs/stroke-tools/) `[V]`): Break Apart Fill Objects, Convert to gradient blocks, Selection to Knockdown Fill, Tartan; Auto-Route Satin Columns, Stroke to Satin, Cut Satin Column, Fill to Satin, Flip Satin Column Rails, Multicolor Satin, Stroke to Live Path Effect Satin, Zigzag Line to Satin; Autoroute Running Stitch, Convert Satin to Stroke, Fill to Stroke, Jump to Stroke, Redwork, Outline.

#### 3.2 The eight ways mapped onto the engine

| Way | What exists today | Exact parameters | What the program must make itself | Limits |
|---|---|---|---|---|
| **W1** lines on a fill | any fill, then strokes on top. A run or bean line; a satin line through "Stroke to Satin"; a narrow zigzag. "Fill to Stroke" finds the centre line of a drawn line shape; "Redwork" and "Autoroute Running Stitch" order a set of lines | fill: `fill_method`, `angle`, `row_spacing_mm`, `max_stitch_length_mm`, `staggers`, `fill_underlay`, `fill_underlay_angle`. Line: `stroke_method` = `running_stitch`, `running_stitch_length_mm`, `running_stitch_tolerance_mm`, `repeats`, `bean_stitch_repeats`; or `zigzag_stitch` with `zigzag_spacing_mm`, `stroke_pull_compensation_mm` | which lines of the art are kept, their width class (run, bean, satin), the centre lines, and that the lines sew after the fill | the engine does not look at the angle between a line and the rows under it |
| **W2** satin per piece, lines on top | `satin_column` from two rails and rungs. "Fill to Satin" turns a filled shape into a satin but "is a semi-automatic function and requires a little manual work": the rungs must be drawn. "Stroke to Satin" gives a column of constant width | `satin_method` = `satin_column`, `zigzag_spacing_mm`, `pull_compensation_mm`, `pull_compensation_percent`, `short_stitch_inset`, `short_stitch_distance_mm`, `max_stitch_length_mm` with `split_method`, `contour_underlay`, `center_walk_underlay`, `zigzag_underlay`; lines as in W1 | rails and rungs for every piece (which two sides become the rails decides the grain: threads run from rail to rail), cutting pieces that are too wide, the overlap order | at least three rungs are advised ([Satin column](https://inkstitch.org/docs/stitches/satin-column/), IK5 of the earlier note) |
| **W3** satin per piece, no line | the same satin. Edge by angle: the rails of each piece. Raised edge: underlay. Tone step: a second colour, or the "Multicolor Satin" tool, which "creates copies of selected satins to mimic a multicolor satin" | `contour_underlay` with `contour_underlay_inset_mm` (0.4), `center_walk_underlay` with `center_walk_underlay_repeats` (2) and `center_walk_underlay_position` (50), `zigzag_underlay` with `zigzag_underlay_spacing_mm` (3); `reverse_rails`, `swap_satin_rails` | the angle step between neighbours and who overlaps whom | no check that two neighbours differ enough in angle |
| **W4** void | nothing named. A fill can be shrunk: "Expand the shape before fill stitching, to compensate for gaps between shapes. Negative values contract instead." | `expand_mm` (negative), `fill_underlay_inset_mm`, `contour_underlay_inset_mm` | the strip itself (shrinking both neighbours), its width after pull, and that no underlay or travel crosses it | the engine has compensation but no rule that keeps a gap open `[?]` |
| **W5** plate and reveal | "Selection to Knockdown Fill" makes "a fill area underneath all selected elements, optionally with a positive or a negative offset"; it is described for "high pile fabric (usually with a positive offset) or to create global underlay (usually with a negative offset)" | tool options Keep holes, Offset, Method (round, miter, bevel); then normal fill parameters on the result: `row_spacing_mm`, `angle`, `max_stitch_length_mm`; on the pieces `expand_mm` (negative) and the underlay insets | the widths of the reveal gaps, the plate's colour and angle, and a row spacing for full cover (the tool computes a spacing for a knockdown, not for a visible plate) | one flat fill with one angle |
| **W6** fill with shading | `linear_gradient_fill`, which "aims to produce a flawless fill in terms of row and stitch positions despite the color changes"; a spacing that opens along the fill; "Convert to gradient blocks"; layered fills by hand; rows along one guide line; travel on the border | `fill_method` = `linear_gradient_fill` (colours from the SVG gradient); `end_row_spacing_mm` (tatami, circular, legacy; linear change); `guided_fill` with `guided_fill_strategy` (Copy, Parallel Offset, Buffer), `guided_fill_angle`, `stitch_position_method`; `enable_random_stitch_length`, `random_stitch_length_jitter_percent` (10); `underpath` off | curved or stepped spacing profiles, blends along a curve, ragged row ends, the arithmetic of a true blend | only linear; guided-fill underlay "doesn't follow the guide line" and `end_row_spacing_mm` does nothing in guided fill (IK3, IK8 of the earlier note) |
| **W7** patterned fill | the tatami needle pattern (`staggers`, fractional values allowed); needle points along drawn lines (pattern markers); open tilings (`meander_fill`, `tartan_fill`, `cross_stitch`); rings and spirals (`circular_fill`, `contour_fill`); ripples | `staggers`; pattern Interval and Offset; `meander_pattern`, `meander_scale_percent`, `meander_angle`; `contour_strategy` (Inner to Outer, Single spiral, Double spiral); `stroke_method` = `ripple_stitch` with `line_count`, `min_line_dist_mm`, `exponent`, `staggers` | every repeating motif (scallop rows for scales or small feathers): drawn as pattern paths, tiled, and bent along the form if the pattern is to turn; the check that the paths cross the rows | no pattern library, no program split, no motif fill, no pattern that turns with the angle |
| **W8** leave out or simplify | one warning only, "Small Fill": "This fill object is so small that it would probably look better as running stitch or satin column." | none | the whole decision | |

#### 3.3 Each vendor function mapped onto the engine

| Vendor function (section 2) | Ink/Stitch today | Exact parameters | If not: what the program makes |
|---|---|---|---|
| Jagged, feathered or textured edge on a **satin** | yes | `random_width_increase_percent`, `random_width_decrease_percent` (unit "% (each side)": one value for both rails, or two values, one per rail), `random_zigzag_spacing_percent`, `random_seed`. In "Multicolor Satin": "Left overflow (%)", "Right overflow (%)" | |
| Jagged edge on a **fill**; Embird Random Broadening; Embrilliance fill feathering | no | none | either a wide satin with split stitches in place of the fill (`max_stitch_length_mm`, `split_method` = `staggered`, `split_staggers`, `random_split_jitter_percent`, `random_split_phase`, `min_random_split_length_mm`) plus the random width above `[?]`, or rows whose ends the program moves itself (`manual_stitch`) |
| Fur stitch (Pulse), Fur fill (Stitch Era) | no | nearest: the satin above with random split and random width | sections cut by effect lines, each with one straight and one ragged side |
| Hand Stitch | partly | satin: random width, random spacing, random split; fills and runs: `enable_random_stitch_length`, `random_stitch_length_jitter_percent`; thicker strand: `bean_stitch_repeats`, `repeats` | random angle per stitch and stitch count per place |
| Contour stitch (lines along a column) | yes, as ripples between two rails | `ripple_stitch`, `line_count`, `min_line_dist_mm`, `exponent`, `flip_exponent`, `staggers`, `reverse_rails`, `swap_satin_rails` | dense cover (the source says ripples are for light stitching: IK7) |
| Offset fill, Maze fill | yes | `contour_fill`, `contour_strategy`, `avoid_self_crossing`, `join_style`, `smoothness_mm` | |
| Spiral fill | partly | `circular_fill`; `contour_fill` with Single spiral | |
| Radial fill, Star fill | no | none | a satin whose inner rail is a small ring, or the rows themselves |
| Florentine, Wave Fill (one guide) | yes | `guided_fill`, `guided_fill_strategy`, `guided_fill_angle` | |
| Liquid, MultiWave (two or more guides) | no for fills | ripples between two lines only | split the area, one guide each |
| Stippling | yes | `meander_fill`, `meander_pattern`, `meander_scale_percent`, `smoothness_mm`, `clip` | |
| Tatami offsets, partition lines | partly | `staggers` | several partition offsets |
| Tatami random factor | yes | `enable_random_stitch_length`, `random_stitch_length_jitter_percent` | |
| Program Split, Fancy Fill, Embossed fill, programmable fill | no | pattern markers only | the tiling of the motif as pattern paths |
| Flexi Split, Elastic and Sculptured Fancy Fill, "turn pattern with stitch angle" | no | pattern markers only | the tiling bent along the form |
| User-defined split, carving lines, Carvings | yes | a stroke path marked as pattern, with Interval and Offset | |
| Carving Stamp | partly: any path can be a stamp, there is no library; "Raised Stamp" corresponds to an area pattern | pattern with a fill (removes points) | the stamp shapes; keeping the floats inside a raised stamp short |
| Motif Fill, Pattern Fill | no | `meander_fill` and `tartan_fill` are the only built-in tilings | rows of motifs as runs (`running_stitch`, `bean_stitch_repeats`) |
| Accordion Spacing, Gradient, Gradation | partly | `end_row_spacing_mm` | other profiles than linear |
| Trapunto, Travel on Edges, Travel edge | yes | `underpath` unchecked (travel then goes along the border) | |
| Multi Blend, Color Blending | partly | `linear_gradient_fill`; "Convert to gradient blocks"; layers by hand | curved blends, more than a linear profile |
| Global tatami underlay under layered fur (Hatch lesson) | yes | "Selection to Knockdown Fill" with a negative offset | |

#### 3.4 How the project itself says to use the random satin and the blends (`[V]`, local copy of the tutorials)

- **I1.** IF two neighbouring satins must interlock along a ragged border THEN give both the same `random_seed`, set the width decrease of one to `50 0` and of the other to `-50 0`, and swap the rails of the second. WHY "at each zig the calculation gives values which ensure a perfect fit". - IS-T, Multicolor Satin.
- **I2.** IF the simple way is used (one side of each satin reduced at random, the two overlapping) THEN expect cover without gaps but with overlap: "the second color superimposes the first". - same tutorial.
- **I3.** IF copies of a random satin must be identical THEN set the seed by hand: "Give them the same random seed value and they will be identical." - same tutorial.
- **I4.** IF a blend is layered by hand (the tutorial's "faux blend") THEN a regular fill at the bottom and thinner layers above; "all of the layers have the same stitch angle"; the same start and end for each layer; "Underlay is typically not needed"; "Typically, it is best to work from light to dark colors". - Color Blending tutorial.
- **I5.** IF two graded layers must add up to one full cover THEN the inverses of their row spacings must sum to the inverse of the target spacing at both ends. WHY "density is the inverse of spacing between rows". - same tutorial. Example `[?]`: target 0.25 mm; a layer that runs from 0.25 mm to 2.0 mm needs a partner that runs from very open to 0.286 mm (1/0.25 − 1/2.0 = 3.5 rows per mm).
- **I6.** IF the best blend quality is wanted THEN `linear_gradient_fill`, not gradient blocks, which do not "deliver the same quality result". - same tutorial.

### Inferences

- `[?]` **Feathers with the engine as it is.** W3 (one satin per flight feather, rails along the two long edges for a grain across the feather, or rails at base and tip for a grain along it) needs only rails and rungs from the program. A feather with a shaft and two halves is two ripples or two satins that meet on the shaft (the hummingbird of the Ink/Stitch tutorials is built that way: IK10). W5 needs only the knockdown tool and shrunk pieces. W7 (rows of small scallops on the neck or breast) needs the program to draw scallop paths as pattern markers over one tatami or guided fill; the rows of the fill must cross the scallops at a clear angle (P19).
- `[?]` **The neck of a bird as one fill.** A guided fill along the neck with scallop pattern markers gives the vendor effect "pattern that turns with the form" only if the program bends the scallop rows itself; the rows of the fill already bend with the guide.
- `[?]` **Soft zones.** A ragged edge exists only for satin, so a soft transition between two fills has to be built as a row of short, wide satins with split stitches and random width over the seam, or the program writes the rows itself.

### Gaps

- Nothing was sewn or rendered for this note; the tables are read from the code and the documentation (open tests: section 7).
- The ripple parameters were taken from the parameter list; their behaviour is described in the earlier note (IK7, IK10, IK11), not re-read here.
- The rows for Hatch's Ripple and Embossed fills rest on the Hatch blog's naming.

---

## 4. How is the decision itself taught: exercises, checklists, order of questions, corrections, grading

### Takeaway

Teachers do not hand out a table "feather means X". They train four habits: plan on paper before touching a tool; make the same subject in several ways and compare; ask two or three fixed questions per zone; and after the test sew read a table of symptoms. No marking scheme for texture was found anywhere; the nearest things are a challenge design at the end of a course and a trainer's 17-point inspection of a finished file (4.6).

### Cited Findings

#### 4.1 The order of questions in a curriculum (Hatch Academy, titles `[V]`)

- **T1. The first question is the stitch type of each shape.** "One of the first decisions a digitizer makes is how each one should be stitched". - HA8.
- **T2. Shading is taught in this order:** light source; then stitch angles alone ("Creating Dimension with Stitch Angles"); then cutting one object into several ("Splitting Objects for More Dimension"); then "Planning Ahead for Dimension with Angles & Outlines"; then distortion; then texture in one colour; then a second colour and a second layer; then details (light fills, run details, feathered fills); then run-only work. - HA1.
- **T3. A planning lesson stands before every digitizing lesson.** "Planning Simple Digitizing First" (HA1); chapters "Fills Define the Shape" and "Outlines Define the Shape" each run planning, then digitizing (HA2); the rose starts with "The Shaded Rose Decisions", "Choosing Colors", "Planning" (HA5); the bluebell has "planning" and "analyzing the finished design" before digitizing (HA7).
- **T4. One subject, several ways.** The daisy course makes the same flower as redwork, as sketch style, as filled and shaded, and then "going deeper", under the heading "learning to think like a digitizer". - HA4.
- **T5. Exercises.** Every stage of the daisy ends with "Try It!"; the rose has 11 such tasks; the shading course has "Challenge Design 1" inside chapter 2 and a "Final Challenge Design" at the end of part 3. No marking scheme is shown on the public pages. - HA1, HA3, HA4, HA5.

#### 4.2 A vendor lesson that lays four ways side by side (Hatch blog, B. Csaszar, 2018, `[V]`)

Source for all four: HB. The finished parrot file is given away with the lesson, so the reader is expected to open it and look.

| Her name for the way | When she uses it | How | Way |
|---|---|---|---|
| Satin shading | fur in general: "Most traditional fur is done in narrow patches of satin-style stitches with feathered sides" | long narrow satin objects in layers, feather edge on both sides, lighter colours towards the top, all underlays off; one tatami underlay under everything (spacing 0.80 mm in her mammoth). Cost: many colour changes | W3 with soft edges |
| Fill shading | wider objects | open tatami layers that add "up to a density", underlays off (her seahorse; Ripple fill on the fins) | W6 |
| Tatami, run and satin | fur at small size; the body of the parrot | tatami whose stitch angles imitate the fur, details with single run lines; she points to Erich Campbell's jumping mouse. Parrot body: "Tatami 38 for the body to make it fuzzier and imitate the look of layers of fine feathers", with a Florentine curve | W6 plus W1 |
| Embossed fills | the wing of the parrot | "Rather than individually digitizing feathers on the wing of the king parrot, I used Embossed Oval3 fill"; the box 'Turn Pattern based on stitch angle(s)' ticked, then the stitch angles adjusted | W7 in place of W2 |

#### 4.3 Small trees and fixed first steps in project lessons (`[L]`, shop rewrites)

- **T6. Hair, three questions per zone.** "Is this area a major lighting change (Highlight or Deep Shadow)?" Yes: new object, new colour, own angle. "Is it a texture change (e.g., hair changing direction)?" Yes: new object, "Keep SAME Color"; the angle change "will create a 'phantom' line that looks like texture". Is it a flyaway strand? "Delete it. Do not digitize." - L4.
- **T7. Hair, the size test.** "If you cannot see a detail from 3 feet away (the standard distance we look at people), do not digitize it." - L4. The husky lesson reads its design from 3 to 6 feet (0.9 to 1.8 m) and warns against tracing a photo large and shrinking it. - L5.
- **T8. Fur, three recipes by hair length.** "Short: Fill + Feathered Edge + Running Stitch detail." "Curly: Density Stack (Heavy Base -> Light Middle -> Spiral Top)." "Long: Double-Feathered Satin Blocks (Shingled)." - L2.
- **T9. Fur, the first step is a direction map.** On a paper template the student marks where the fur changes direction; stitches point "in the direction gravity would pull the animal's fur". - L2, L3.
- **T10. No hard border on a soft thing.** The short-hair body is a fill without a satin outline: "organic things rarely have hard, satin-stitched borders". - L2.
- **T11. Sheen map.** Before setting properties: "Decide which objects need to reflect light (Satin) vs. absorb light (Tatami)". Small shapes go to satin: "In tiny shapes, Tatami looks like 'noise' or a mistake." - L1.
- **T12. Two knobs for texture.** "Texture involves two variables: Pattern + Angle". - L9.
- **T13. Separate neighbours by stitch type instead of colour.** "By using Satin for the Petals and Textured Tatami for the Leaves, you create visual separation without changing thread colors". - L12.
- **T14. Hand embroidery first.** "before doing something on the computer, one should focus on hand embroidery first": she sends the student to thread-painting charts "divided into sections where the stitch orientation is specified in accordance with the direction in which fur and feathers grow naturally". - MB1 `[V]`.
- **T15. Manual objects before automatic effects.** With hand-placed objects "you control 100% of the settings: layers' density, stitch lengths", and edge shapes; her test of an automatic fur fill ended with "money was spent in vain". - MB1, MB2, MB3 `[V]`.

#### 4.4 Corrections taught as symptom, cause, cure (`[L]`; the tables may be the shops' own summary of the lesson)

| Symptom after the test sew | Cause given | Cure given | Source |
|---|---|---|---|
| hair looks like "mud" or a plastic patch | too much detail, or rows closer than 0.35 mm | open the row distance to 0.40-0.45 mm, simplify the shapes | L4 |
| a highlight sits on the hair like a sticker | same angle as the base, or heavy underlay | turn the highlight "15-30 degrees relative to the base hair" | L4 |
| white gaps between hair and face | pull | overlap about 1 mm | L4 |
| stiff "bulletproof" fur | lower layers too dense | "The bottom layer creates color; top layer creates texture. Don't make the bottom layer dense."; lower layers at 3.0-3.5 lines per mm (rows 0.29-0.33 mm apart) | L2, L3 |
| "saw blade" edge on feathered blocks | feathering "too regular or shallow" | more randomness or depth | L3 |
| loose loops, snags | satin too wide | keep satin under 10 mm | L3 |
| gaps between fur clumps | cloth shifts, pull | 1 mm more overlap | L2 |
| feathered lettering or small shapes turn to fuzz | both sides feathered at small size | feather one side only, the side that meets the main colour; never both sides on text under 1 inch (25 mm) | L6, L7 |
| curly fur looks like wallpaper | a stock motif repeats too evenly | a motif drawn for the job (a spiral) | L2 |
| the design looks messy on screen | the preview cannot show sheen and loft | "never judge a fur design until it is sewn on fabric" | L2 |

#### 4.5 Working habits recommended to students

- Sew every design twice and keep a notebook of the settings. - L15 `[L]`.
- Test in high-contrast thread ("neon thread on black fabric") to see the stitch definition while prototyping. - L2 `[L]`.
- Open a finished file of a master and step through it: the Hatch lesson gives its parrot away (4.2); the earlier note `결로 표현하는 자수 규칙집/how_experts_decide.md` (key question 7) holds the wider list of exercises and the marking schemes found for hand embroidery and for competitions, which are not repeated here.

#### 4.6 Correction, grading and check lists in Japan, China and Germany (`[V]`)

- **Inspection of the finished file, Japan.** 「データ販売可能なレベルを一つの指標とし、糸切り、縫い順、下縫い、使用ツールなど17の項目で確認」 (with data good enough to sell as the bar, 17 items are checked, such as trims, sewing order, underlay and the tools used). The 17 items are not published. The aim is that the student sees what they can and cannot yet do; the answer comes as written advice, a corrected file or a lesson plan. - ITO.
- **No single right answer.** The same trainer: 「「絶対にこうじゃないといけない」という決まり…正解がありません」 (there is no rule that it "must be exactly so" and no one right answer), though some theory and quality rules exist. On settings: 「ただの数字として覚えるのではなく、論理的に考えながら調整できる状態を目指します」 (not to memorise numbers but to adjust them by reasoning). - ITO (inspection page, course list).
- **The loop of a Chinese school.** 「老师讲授新内容 → 布置作业 → 学员练习 → 上机试版 → 老师修改并讲解」 (the teacher teaches something new, sets homework, the student practises, sews a trial on the machine, the teacher corrects and explains). Online, one point of knowledge at a time, each followed by homework on that point; each student has a progress sheet. - CN1 (prospectus, page on online teaching).

- **Questions before the first stitch, and tick lists, Germany.** The ZSK workbook opens with the questions to settle first: size, cloth, frame, 「Welche Stiche sollen verwendet werden?」 (which stitches are to be used), the most efficient order, start and end, colours, thread, backing. Its margins carry open questions for the student, and a page near the end is left empty under the title "Deine goldenen Regeln" (your golden rules). The English guide closes each of its four teaching chapters with "Before you move on – did you...?", one box being "Try Curved Fill on an organic, non-rectangular shape". Its one rule of choice: "For a more organic look on curved shapes, use Curved Fill. For decorative patterns, explore the Design Programs". - ZSK.

### Inferences

- `[?]` **The taught order, written as a procedure.** (1) Fix the sewn size and the viewing distance; delete what cannot be seen (T7). (2) Mark light and shadow; each tone block is an object (T2, T6). (3) Draw the direction map; each change of direction inside a tone is a new object in the same colour (T6, T9). (4) Per object choose satin or fill by size and by wanted sheen (T11). (5) Decide whether fills or outlines carry the shapes (HA2). (6) Mark soft edges and feather them on one side (4.4). (7) Where many small alike pieces remain, replace them by a pattern (4.2, row 4). (8) Sew, read the symptom table, change one thing.
- `[?]` Steps 2 and 3 are the same two questions the owner of this project asks for the crane: is a feather its own tone (then a piece), or only a change of direction inside one tone (then a piece in the same colour, or only an angle), or neither (then part of the fill).
- `[?]` None of the trees contains a question about **outlines around pieces** (W2 against W3). The only place where the outline question is a teaching unit is Hatch's Part 2 (fills define against outlines define), which could not be read.

### Gaps

- No rubric, grading sheet or exam task for texture was found. Whether Hatch's challenge designs are marked, and how, is not public.
- The trees and symptom tables come from shop rewrites; the original videos were not watched or read.
- From Asia only course lists and one inspection service were read (4.6), no lesson content; the German workbooks stop at the basics.

---

## 5. Contradictions between sources

1. **Ragged edge on tatami.** Wilcom's manual: the jagged edge works on "satin or tatami" (with diagonal return rows, WS-8). The Hatch lessons of Sue as rewritten by the shop: the effect changes satin and has little effect on tatami (L6, L7 `[L]`). For a program: count on it for satin only.
2. **Angle between blended layers.** Ink/Stitch tutorial: "all of the layers have the same stitch angle, this allows for blending to happen". Wilcom: "slightly adjust row spacings or angle between layers" against moiré (WS-16). Hair lesson: turn a highlight "15-30 degrees" or it looks like a sticker (L4). `[?]` They speak of different things: open layers that should melt into one tone share the angle (with a small shift against moiré); a light piece laid over full cover is turned so that it reads.
3. **One piece per feather, or a pattern.** Hatch teacher: "Rather than individually digitizing feathers" she used one embossed fill (HB). The Ink/Stitch hummingbird: "Each feather is a satin guided ripple stitch" (earlier note, IK10). Campbell in the sibling notes carves flight feathers as separate satins. `[?]` The sources differ in the feather meant: large flight feathers are pieces, small covering feathers are a pattern.
4. **Automatic fur against hand-placed objects.** Pulse and Stitch Era sell a Fur function; Belova finds hand-placed satin sections simple and better controlled and calls the add-on money "spent in vain" (MB2), yet grants that the Pulse version can give "excellent imitation" after trial and error (MB3).
5. **The base under fur.** Hatch teacher: no underlay in the fur objects and one open tatami under all of it, spacing 0.80 mm (HB). Kathleen's curly fur: a heavy base of about 4.5 lines per mm, which is rows 0.22 mm apart (L2). Her long fur: lower layers at 3.0-3.5 lines per mm (L3). An anonymous article on the Pulse fur stitch: layers at "28 spi" (FE). So the row distance of a fur base runs from 0.22 mm to 0.9 mm: dense when the base must give the colour, open when it only holds the cloth.
6. **Both sides ragged.** Hatch teacher: feather edges on both sides of every fur patch (HB). Sue: both sides give "full fur" but mud at small size, never on text under 1 inch (L6, L7). Kathleen: top edge only for short hair, both sides for long hair with a depth of 4.0 mm or more (L2, L3).
7. **An outline around fur.** "organic things rarely have hard, satin-stitched borders" (L2) against a jagged satin border 3-4 mm wide that draws the husky's fur edge (L5) and satin outlines that finish the cartoon penguin (L1). `[?]` Style decides: lifelike without, cartoon and small logo with.
8. **Where satin ends.** "smaller than 10 mm… make it Satin" (L1); satin kept under 10 mm (L3); satin over 7 mm snags (L12); the Embird lesson switches to fill at 7-10 mm (L10). The limit is 7 mm in two lessons and 10 mm in two.
9. **Tatami and the hand-made look.** Wilcom: tatami "is not so well suited" to the Hand Stitch effect (WS-7). The Hatch teacher gets her fuzzy bird body from a rough tatami pattern (HB), and the penguin lesson gets a "fur-like texture" from open satin at 0.90 mm (L1).
10. **"Stitch angle has no effect."** True for the layout of a BERNINA Fancy Fill and for Wilcom's motif, offset, stippling and maze fills; but for a program split the angle decides whether the pattern shows at all (WP-9), and BERNINA adds that the angle "does affect clarity" (BP-2).

---

## 6. Rules a program can use

Strength: **strong** = a vendor manual states it, or two independent sources agree; **medium** = one vendor lesson, or one or two written lessons with numbers; **weak** = one shop rewrite or an anonymous page. Row distances are the distance between neighbouring rows as set in the software. Sizes are of one piece unless "design" is written.

| id | IF | THEN (way and settings) | WHY | Strength | Sources |
|---|---|---|---|---|---|
| P1 | a zone is fur, down or loose hair with a soft edge, and blocks at least 2.5-3 mm wide fit into it | W3 with soft edges: narrow satin blocks with a ragged edge, layered, lighter over darker; no line around the zone | "Most traditional fur is done in narrow patches of satin-style stitches with feathered sides"; seven of the nine products name fur for the ragged edge | strong | WS-8, BE-2, MS, EM, HB, L2, L3 |
| P2 | a wing or body zone holds many small feathers or scales of one kind and is too wide for one satin | W7: one fill with a repeating pattern that turns with the stitch angle; no object per feather | the Hatch teacher's stated choice for a wing; the koi lesson does the same for scales | medium | HB, L13, WC-8, BP-3 |
| P3 | the body of a bird shows fine feathers without drawn pieces | W6: a rough tatami pattern with rows along a curve; a few single run lines on top (W1) | "to make it fuzzier and imitate the look of layers of fine feathers" | medium | HB |
| P4 | inside one tone the grain changes direction | cut there: a new object in the same colour with its own angle (W3); no line | the angle change "will create a 'phantom' line that looks like texture"; angles and splitting are taught before colour | medium | L4, HA1 |
| P5 | the tone changes (highlight, deep shadow) | a new object in a new colour with its own angle | first question of the hair tree | medium | L4, HA1 |
| P6 | a strand or detail cannot be seen from 3 feet (0.9 m) at sewn size | W8: leave it out | "do not digitize it" | medium | L4, L5 |
| P7 | a piece is under 10 mm across (5 mm in one lesson) | plain satin, no pattern, no tatami | "In tiny shapes, Tatami looks like 'noise' or a mistake"; a pattern wider than the shape "will not be visible" | medium | L1, L9, EM |
| P8 | a satin would be wider than 7-10 mm | fill, or satin with split stitches | loops and snags | medium (limit varies, see contradiction 8) | L3, L10, L12 |
| P9 | petals and leaves of one colour touch | petals satin, leaves textured tatami | "visual separation without changing thread colors" | weak | L12 |
| P10 | scales on a fish body | W7: one fill, scale lines as stamps or carved lines; fins as satin with their own lines | sculpted look without an object per scale | weak | L13, BP-4 |
| P11 | a soft organic body in a lifelike style | no satin border around it | "organic things rarely have hard, satin-stitched borders" | medium; reversed for cartoon style (contradiction 7) | L2, L5, L1 |
| P12 | a ragged edge is put on a satin | column at least 2.5-3 mm wide; row distance about 0.40 mm (0.38 mm if very ragged); raggedness low to medium; no edge stitch shorter than 0.8 mm | narrower columns leave nothing to vary; short stitches break needles | medium | L6, L7 |
| P13 | a ragged edge: which side | one side for a soft join, the side that meets the neighbouring colour, outer edge stays clean; on a curve the outer side, not the inner; both sides only on blocks at least 4.0 mm deep | both sides at small size turn to "mud"; the inner curve already crowds | medium | L3, L6, L7 |
| P14 | long hair or long fur | satin blocks ragged on both sides, depth 4.0 mm or more, laid from the bottom up like roof shingles with 20-30 % overlap; lower layers 3.0-3.5 lines per mm (rows 0.29-0.33 mm) | upper layers hide the roots of the lower; dense lower layers make it "bulletproof" | medium | L3 |
| P15 | short hair | body as a fill without border; curved blocks ragged on the top edge; a second, shorter layer in a contrasting colour that lets the first show; single run hairs last | "The bottom layer creates color; top layer creates texture." | medium | L2 |
| P16 | curly fur | three layers: base about 4.5 lines per mm (rows 0.22 mm), middle about 3.5 (0.29 mm), a spiral motif drawn for the job on top | stock motifs repeat like wallpaper | weak | L2 |
| P17 | fur as layered ragged satins in the Hatch way | underlay off in every fur object; one open tatami under the whole animal, row distance 0.80 mm | the layers hold each other; the open base only ties the cloth | medium | HB |
| P18 | hair as tone blocks | fill with stitch length about 4.0 mm, rows 0.40-0.45 mm, never closer than 0.35 mm; overlap about 1 mm onto the skin; a highlight turned 15-30° against the hair under it | closer rows look like a plastic patch; an unturned highlight looks like a sticker | medium | L4 |
| P19 | a patterned fill is used | rows at about 45° to the pattern lines; drawn split lines about perpendicular to the rows; background tatami offsets 0.2-0.4 mm (the vendor's figure) | parallel rows "will rarely intersect and the pattern may not be visible" | strong | WP-9, WP-14 |
| P20 | the pattern must follow a bent form | a pattern type that turns with the rows; if the engine has none, cut the zone into nearly straight parts or bend the pattern paths in the program | plain tiled patterns keep their grid | strong for the first half, `[?]` for the second | WC-8, BP-2, BP-3, HB |
| P21 | lines are carved into a dense fill | open the fill, or lay two fills at half density | the cloth "may lash up as the needle is penetrating closely together" | medium | EM |
| P22 | contour rows run inside a shape with pointed ends (leaf, star) | cut the points off the contoured object | "to prevent the stitches from bunching" | strong | WC-3 |
| P23 | rows radiate from a centre | a hole at the centre, or the centre outside the shape; row distance plus about 20 % | bunching at the centre | strong | WC-7 |
| P24 | tone is made by opening the rows | tatami; travel runs on the edge; no automatic underlay; between two such layers shift the spacing or the angle slightly | travel and underlay show through open rows; equal layers give moiré | strong | WS-14, WS-15, WS-16, BE-7 |
| P25 | a hand-stitched look is wanted | satin or runs with random length and angle, not tatami; small objects without underlay; wider spacing | "Tatami fill is not so well suited" | strong | WS-7 |
| P26 | a motif fill is used | only as open texture or over a solid base; it has no automatic underlay and no stitch angle | vendor's own limits | strong | WM-6 |
| P27 | sky; water | sky: open tatami, rows 1.0-1.2 mm, travel on the edge, one curved guide; water: rows between two guide curves, 1.80 mm apart | cloth shows through and carries the tone | weak | L1 |
| P28 | a pet at left-chest size (design about 4 inches, 100 mm) | fur edge as a ragged satin border 3-4 mm wide with 1 mm jag; nose rows 0.45-0.50 mm; highlights as satin 0.5-1 mm wide, sewn last | detail budget at reading distance 3-6 feet | weak | L5 |
| P29 | a leaf | fill, then outline, then the midrib as a walk line; side veins as walk and back from points inside the leaf, without trims; a connector in place of a trim under 2-3 mm | fewer trims, veins lie on top | weak | L11 |
| P30 | plush fur (teddy bear) | a fur pattern fill with direction lines along the limb; parts under 5 mm plain; angle near 45° | "Texture involves two variables: Pattern + Angle" | weak | L9 |
| P31 | the engine is Ink/Stitch and a satin edge must be ragged | `random_width_increase_percent` and `random_width_decrease_percent`, two values to treat the rails separately; for two satins that interlock: the same `random_seed`, `50 0` on one and `-50 0` on the other, rails of the second swapped | the same random numbers give "a perfect fit" | strong | section 3.4, source code |
| P32 | the engine is Ink/Stitch and lines are to be carved into a fill or satin | draw them as stroke paths, group them with the element, mark them as pattern; make them cross the rows | a point is added where a stitch crosses the path | strong | section 3.1 |
| P33 | the engine is Ink/Stitch and a plate is wanted (W5) | "Selection to Knockdown Fill" under the pieces with a positive offset; then set its row distance for full cover and its colour to the line colour; shrink the pieces (`expand_mm` negative) and inset their underlay | the tool makes the fill "underneath all selected elements" | strong for the tool, `[?]` for this use | section 3.2 |
| P34 | the engine is Ink/Stitch and two tones must blend | `linear_gradient_fill`; or two layers with the same angle whose row densities add up to the full density, underlay off | the project's own tutorial | strong | section 3.4 |
| P35 | the engine is Ink/Stitch and a fill is open | `underpath` off, so that travel runs along the border | travel inside would show | strong for what the switch does | source code |
| P36 | the wanted effect is a radial fill, rows between two guides, a ragged edge on a fill, a tiled pattern or a motif fill | the program must generate paths or stitches itself | the engine has no such method | strong | section 3.3 |
| P37 | any grained zone, as an order of questions | size and viewing distance; tone blocks; direction map; satin or fill by size; do fills or outlines carry the shapes; which edges are soft; are many pieces alike | the order in which the readable courses teach it | medium, assembled `[?]` | HA1, HA2, L2, L4 |
| P38 | a ragged edge is wanted on a zone sewn as contour rows | not in one object: make the zone satin or tatami; on tatami use diagonal return rows | "It doesn't work with Contour stitch"; with tatami "use diagonal backstitch for best results" | strong | WS-8 |
| P39 | a fill is ragged on its edges (feathered fill) | a top layer over objects that already cover the cloth, never the only cover | such a fill "generally would be used over some other design objects for coverage" | medium | EM |
| P40 | one zone needs a ragged edge together with a gradation, an automatic direction or a hole | two objects, one for each | Brother: the feathered edge is not selectable "When a gradation is specified" | strong for that product | BR |
| P41 | a result is to be checked | fixed points on the finished file (trims, order, underlay, tool per object), bar "good enough to sell"; then sew a trial and correct one thing | the 17-point inspection; the loop homework, trial, correction | medium (the 17 points are not public) | ITO, CN1 |
| P42 | a large zone needs a fill | a plain fill first; rows that follow the outline for a curved organic shape (leaf, petal); a pattern program only for decoration | "For a more organic look on curved shapes, use Curved Fill." | medium (one vendor guide) | ZSK |

---

## 7. What stays open

- **Not tested (nothing was sewn or rendered for this note):** scallop paths as pattern markers on a strongly bent guided fill; a wide satin with `split_method` = `staggered` and random width as a stand-in for a ragged-edged fill; the knockdown fill as a visible plate under shrunk satin pieces; whether a pattern at 45° to the rows still reads at a row distance of 0.25 mm.
- **To read first once captions open:** the eleven lectures flagged `first_reading_priority` in the data file, led by Melco "Realistic fur, feathers and foliage" (`dgL1Dc466DQ`), The Takeup episodes 238, 239 and 274, and Hatch "Using feathered edges" (`8q7G0f67V90`).

---

## 8. What could not be opened

| Host | What happened | Why it would be useful |
|---|---|---|
| www.youtube.com (captions) | the shared helper answered BLOCKED (the site's bot check) throughout; only the search worked | all 120 lectures of the data file, among them the only lecture titled after feathers and foliage (Melco) and the Spanish fur courses |
| www.ncs.go.kr, ncs.go.kr | HTTP 400; the bare host shows 「서비스 일시중단 안내 … 긴급보안 점검 중」 (service suspended, emergency security check); three tries, the last on 2026-12-29 | the Korean national competency standard for embroidery with its performance criteria: the one state-written grading text expected |
| edutechwiki.unige.ch | connection reset, three tries | the University of Geneva's course pages on Ink/Stitch and Stitch Era |
| academy.hatchembroidery.com (lessons) | behind a login; not attempted | lesson text of "Shading with Feathered Fills", "Fills Define the Shape", "Outlines Define the Shape", "Digitizing Animals" |
| embroiderylegacy.com | both course pages answered with a bot check ("Security Verification", HTTP 403); not worked around | week plan of the Digitizer's Dream Workshop and Course. (warning in section 9) |
| community.pulsemicro.com | opens, but holds no manual text; search for "fur" empty | Pulse's own words on its Fur stitch (known here only through MB3) |
| not on the allowed list, not tried | Balboa Threadworks; the manuals of Pulse, DRAWings and Floriani; the Hatch user guide; campus.zsk.de | course texts; the vendors' words on Fur, pattern fills and feathering |
| allowed, not tried for lack of time | wiki.makerspace-darmstadt.de, www.hobbyschneiderin24.net, www.walz-solutions.de; japanblog.wilcom.com, www.shisyumisin.com, lovekimono.site, note.com; articles of www.55xiu.com, blog.csdn.net, baike.baidu.com; www.erichcampbell.com, lindeegembroidery.com, www.digitizingmadeeasy.com, www.mrxstitch.com; www.melco-service.com (one page fetched, unread); www.ricoma.cn and download.richpeace.cn (front pages only) | German, Japanese and Chinese lesson texts; the sites of the book authors |

## 9. Sources

Read on 2026-12-28 or 29. Each id is linked at its first use; the families below give the full addresses.

- **WS-n, WC-n, WP-n, WM-n** `[V]` Wilcom EmbroideryStudio online help and **BE-n, BP-n** `[V]` BERNINA Embroidery Software help: address patterns at the head of section 2.
- **MS** `[V]` mySewnet Digitizing: https://softwarehelp.mysewnet.com/MSW/140/Digitizing/Topics/Feathered_Satin.htm (same folder: `MultiWave_Fill.htm`, `Pattern_Fill.htm`); Stitch Guide: https://softwarehelp.mysewnet.com/SampleGuides/100/mySewnetEmbroidery_DigitizingGuide_100.pdf
- **BR** `[V]` Brother PE-DESIGN 11 manual, stored copy of https://download.brother.com/welcome/doch101410/ped11_im02en.pdf
- **EM** `[V]` Embrilliance Platform manual, stored copy of https://embrilliance.com/emb_downloads/pdf/1180/EmbrilliancePlatformWin1180.pdf ; help page https://embrilliance.com/Help/Platform%20Mac%201169/fillobjects.htm
- **EB** `[V]` Embird Studio, fill parameters: https://www.embird.net/machine-embroidery-tutorials/studio-next/par_fill.htm
- **HB** `[V]` Hatch blog, and **HA1-HA8** `[V]` titles only, `https://academy.hatchembroidery.com/courses/<name>`: each linked in 1.1.
- **MB1-MB3** `[V]` Marina Belova on forum.embroideres.com, each linked in 1.1; **FE** `[V]` (anonymous) https://forum.embroideres.com/articles.html/articles/mastering-fur-stitch-technique-elevate-your-machine-embroidery-digitizing-r329
- **L1-L15** `[L]` shop rewrites on embroideryhoopstore.com and hoopingstation.com, each linked in 1.1.
- **ZSK** `[V]` one page and three PDFs of www.zsk.de (read as text); **ITO** `[V]` three pages of itonoho.com; **CN1** `[V]` three pages of www.6xiu.com; **CN2** `[V]` one page of www.ch66.cn: each linked in 1.1.
- **IS-T, I1-I6, section 3** `[V]` Ink/Stitch documentation: https://inkstitch.org/docs/stitches/patterns/ , https://inkstitch.org/docs/fill-tools/ , https://inkstitch.org/docs/satin-tools/ , https://inkstitch.org/docs/stroke-tools/ , https://inkstitch.org/docs/stitches/satin-column/ , https://inkstitch.org/docs/stitches/guided-fill/ ; four tutorials linked in 1.1; source code at commit 17704fb6: `lib/elements/fill_stitch.py`, `lib/elements/satin_column/satin_column.py`, `lib/elements/stroke.py`, `lib/patterns.py`, `lib/elements/element.py`.
- **embroiderylegacy.com**: nothing was read from it (bot check, section 8). Warning: its checkout pages carry a card-stealing script; never buy there.
- **IK3-IK11** are ids of the earlier note `결로 표현하는 자수 규칙집/light_fields_and_tools.md`; **PS11** is an id of the sibling note `plants.md`.
- **YouTube** `[S]` `https://www.youtube.com/watch?v=<id>`; ids, channels and titles in `courses_manuals_and_tools.json` (120 lectures, none read; 79 written lessons of the two shops, 14 read).
