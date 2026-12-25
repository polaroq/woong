# Subject dictionary: how digitizers turn each kind of "thing" into stitches

Scope: per-subject conventions (stitch type, direction, layering, splitting/order, simplification, mistakes). Generic width thresholds, densities, underlay tables and pull-compensation values are in `../자수 펀칭 자동화 프로그램 설계/pro_digitizer_workflow.md` and `stitch_parameters_and_physics.md` and are not repeated here.

## 0. Read this first: evidence status and source quality

**Evidence tags**
- **[V]** read on a fetched page. **There are none in this file.** Every digitizing site I tried to open (impressionsmagazine.com, ignitiondrawing.com, hatchembroidery.com, embroiderylegacy.com, forum.embroideres.com, wilcom.com, edutechwiki, mysewnet, embird, youtube …) is outside this session's network allowlist. Only GitHub hosts were reachable, and they hold nothing subject-specific.
- **[S]** search-result excerpt only. The search tool returns a short summary with quoted fragments; I could not check the quotes against the page, the surrounding context, or the pictures. Treat wording as approximate and numbers as "one practitioner's starting point".
- **[?]** my inference or background knowledge, not sourced.
- **Attribution caveat.** The search summaries often say "one guide says …" next to a list of result links without tying the sentence to one link. Where that happened I matched the sentence to the most plausible page in that result list; where I could not, the entry says "page not named". A link key therefore means "this page was in the result set and is the likely origin", not "confirmed on this page". Link keys describe the topic, not the publisher: for example `HATCH-FLOWER` is a hoop-vendor write-up of a Hatch tutorial, not a Hatch page.

**Source families (so the reader does not over-count agreement)**
- *Elliott school*: Jesse Elliott (Artwork Source), Impressions magazine 2016 four-part series "Digitizing Realistic Designs" (Landscapes / Trees and Bushes / Animals / People) and the Ignition Drawing blog posts with near-identical titles and text. Count these as **one** voice [?].
- *Vendor blogs*: Hatch / Wilcom blog and help, Embroidery Legacy (John Deer), Embrilliance, mySewnet, Melco, Bernina, Janome help pages. Reliable for what the tool does; partly promotional.
- *Hoop-vendor tutorial write-ups*: embroideryhooping.com, embroideryhoopstore.com, hoopingstation.com. These are text write-ups of other people's video tutorials (one excerpt says so explicitly). Concrete and subject-specific, but secondary, and the numbers are one tutorial's choices.
- *SEO/marketing blogs*: magnetichoop, maggieframes, hooptalent, zdigitizing, dzinsights, digitizingbuddy, absolutedigitizing. Low reliability; used only where nothing better exists and flagged as such.
- *Hand-embroidery sources* (needlenthread, shinyhappyworld): used only as analogy, flagged.
- Korean-language searches (자수 펀칭 털/깃털/얼굴/주름) returned nothing relevant. No Korean source is cited.

**Cross-cutting rules that most subject entries reuse**
- R1. Vertical or steep stitches read as raised/near; horizontal stitches read as flat/far. Foreground subjects get angled or near-vertical stitches, backgrounds near-horizontal. [S] [IMP3], [IGN-ANIM], [IMP1]
- R2. Two fills at the **same** angle sink into each other and blend (preferably horizontal); a stitch at an **opposed** angle to the fill below stays visible. So: blending layers share the base angle, detail lines and features oppose it. [S] [IMP-SHADE], [ASI-DULL], [COLDESI-BLEND]
- R3. Sew back to front: background, then large fills, then details, then outlines last; what is in front in the picture is sewn later. [S] [IGN-LAND], [HS-PATMAT], [EHS-DUCK], [HATCH-FLOWER]
- R4. A fill that will be bordered is extended under the border (the border hides a rough fill edge); shapes that should touch must overlap in the file. [S] [EHS-TOAD], [HS-PATMAT], [EHS-POKEBALL], [EMBROIDERES-OVERLAP]
- R5. Two large touching colour blocks should not share the same stitch angle, or they merge visually; a change of angle alone can separate two planes of the same colour without an outline. [S] [EHS-BULBASAUR], [MRX-DIM]
- R6. Breaking one expanse into several elements with different angles increases the play of light and the sense of dimension; overlapping shapes read as front/back without shading. [S] [MRX-DIM] (Erich Campbell)
- R7. Any change of stitch angle draws the eye to that place, so angle changes must be deliberate. [S] [COLDESI-BLEND]

---

# A. Animals

## A1. Fur

- **Stitch type**
  - Base: tatami/fill over the whole silhouette, with texture layered on top. [S] [HATCH-PETS] (Hatch: "digitize the dog's full silhouette using Tatami fill … this will be your base layer")
  - Texture: narrow satin-style patches with feathered (ragged) sides; "most traditional fur is done in narrow patches of satin-style stitches with feathered sides". [S] [HATCH-PARROT]
  - Alternative: one tatami fill with a fuzzy/random pattern and adjusted angles (Hatch picks specific fuzzy tatami patterns for bodies; Elliott makes a custom random fill). [S] [HATCH-PARROT], [HATCH-SQUIRREL], [IMP3]
  - Individual strands: a running stitch out along the strand, then back over it with a light-density fill. [S] [IMP-2014]
  - Stray hairs: freehand run or triple run. [S] [EHS-SKETCHDOG]
- **Direction**
  - Follow the direction the fur grows/lays; map it section by section (head, ears, neck, chest, body). [S] [IMP3], [HATCH-PETS], [BELOVA-FUR], [DIGIBUDDY-DOG]
  - Keep it irregular: "the more random the stitches are, the more natural the fur will look". [S] [EMBROIDERES-FURSTITCH]
  - Animal in the foreground: angled, near-vertical; background behind it: near-horizontal (R1). [S] [IGN-ANIM]
  - A strand layer whose fill runs in a different direction from the fill beneath stands up and stays visible (R2). [S] [IMP-2014]
  - Curving the angles across a body (Hatch "Florentine effect") gives a rounded, 3D look instead of a flat one. [S] [HATCH-SQUIRREL]
- **Layering**
  - Underlay, base fur, mid-tones, highlights (base sets main colour and direction). [S] [HOOPTALENT-FUR] (low-reliability source)
  - Dark, then mid-tone, then light. [S] [ZDIG-PETS] (low-reliability source)
  - Shading by stacking darker and lighter objects with wider stitch spacing in the upper ones. [S] [HATCH-SQUIRREL]
  - Jagged top edge on the first layer, then a shorter contrasting layer on top to suggest hair tips. [S] [EHS-FUR-PE]
  - Eyes, nose and mouth go on last, above all fur layers. [S] [HATCH-PETS] (heading "Add Details Last"; one excerpt gave the rationale, another did not show it)
  - Usual underlay/edge rules are relaxed for fur spots (the author skipped underlay in cheetah spots). [S] [IGN-ANIM]
- **Splitting and order**
  - Long narrow overlapping objects, each with a feather edge on both sides (Hatch mammoth example). [S] [HATCH-PARROT]
  - No source gives a tail-to-head order for fur patches. [?] By analogy with feathers (A2) and R3, patches farther from the viewer and lower in the overlap would be sewn first.
- **Simplification**
  - Limit fur to one main colour plus a highlight and a shadow; keep black and white for eyes and nose. The more thread colours in the fur, the harder it is to plan. [S] [IGN-ANIM], [IMP3]
  - White fur: add only a line or two to show strand direction. Short fur: small strokes or zigzag. Curly fur: draw the curls and fill only tips or darker areas. [S] [EL-PET]
- **Mistakes**
  - A crisp, clean edge on fur: "you want to do the exact opposite with fur. Let it be rough"; a jagged edge is recommended. [S] [IMP3] or [IGN-ANIM] (excerpt did not say which of the two)
  - Applying a feather-edge effect to a tatami fill: it works on satin; on tatami the result is negligible or confusing. [S] [EHS-FEATHEREDGE]
  - A plain uniform fill with a regular pattern (this is the standard auto-digitizer failure). [S] [IMP3] (uses a random pattern instead); [?] for the framing

## A2. Feathers

- **Stitch type**
  - Large wing/tail feathers: one satin column per feather, overlapped like roof shingles. [S] [IGN-ANIM], [EH-FEATHER-PE]
  - Useful width range for this technique: about 2.5 to 7 mm per feather; avoid it when feathers are narrower. [S] [IGN-ANIM]
  - Satin wider than about 8 to 10 mm goes loose, so a wide feather is built from overlapping columns or a "satin area". [S] [MYSEWNET-COLUMNS]
  - Small body feathers: not individual objects. A fuzzy tatami fill "to imitate the look of layers of fine feathers". [S] [HATCH-PARROT]
  - Shortcut for a whole wing: one embossed/patterned fill whose pattern turns with the stitch angle, with angles set to suit the wing. [S] [HATCH-PARROT]
  - "Feathered satin" (random start and end points instead of parallel ones) is the tool meant for feathers and fur. [S] [MYSEWNET-FEATHER]
  - Layers of open stitches build texture on a realistic bird. [S] [WILCOM-BIRD]
- **Direction**
  - Satin angled in the direction of the feather's barbs. [S] [IGN-ANIM]
  - Vary the angle slightly from each adjacent feather so neighbours do not merge into one another. [S] [IGN-ANIM]
- **Layering / order**
  - Bottom-up: find the lowest point of the tail/wing and start there, so each later feather overlaps the one before. Sewing top-down is named as the beginner error that flattens the shading. [S] [EH-FEATHER-PE]
  - Same order in hand embroidery (start with the lowest feather and overlap upward). [S] [NNT-FEATHER] (analogy only)
  - About 0.3 mm pull compensation so neighbouring columns still touch after sewing (satin pulls in and leaves gaps). [S] [EH-FEATHER-PE]
- **Simplification**
  - Tiny feathers are not overlapped: "overlapping 1.5 mm satin on 1 mm feathers" puts too many stitches in a small area, which breaks thread and warps the fabric. Simplify to a fill. [S] [IGN-ANIM]
- **Mistakes**: top-down order; no overlap/pull compensation (gaps between feathers); identical angle on every feather; overlapping narrow feathers. [S] [EH-FEATHER-PE], [IGN-ANIM]
- **Gap**: no source for the head-versus-wing order of a whole bird beyond "bottom-up". Commercial eagle designs list talons as their own colour stop, grouped with head and tail in one design. [S] [CF-EAGLE]

## A3. Scales

- **No tutorial source found.** What turned up:
  - Scales and fins "require strategic stitch-type choices"; a diamond/lattice-style texture of short stitches over a grid is used for scales; reduce density where layers overlap (dorsal fin over body). [S] [HOOPTALENT-FISH] (low-reliability source)
  - An award-winning dragon used extra underlay to give the scales loft. [S] [IGN-AWARDS]
  - A commercial dragon design lists "light scales" and "scale detail edging" as separate sections, so scales there are a base fill plus a separate edging pass. [S] [ECHIDNA-DRAGON]
- **[?]** Likely default for a program: one fill for the scaled body, with scale edges as run-stitch or motif/programmed-fill pattern on top (rows offset by half a motif width); individual satin scales only when each scale is several mm wide. Not sourced.

## A4. Eyes (pupil, iris, highlight, eyelid)

- **Stitch type**
  - Small/cartoon eyes: satin and run ("clean black-and-white eyes using runs and satins"). [S] [EL-ANIME-EYE]
  - One classroom tutorial says the opposite for a cat's eyes: use a step (fill) stitch rather than satin. [S] [UIUC-TUTORIAL] (context not visible)
  - An educational wiki redrew eyes as circles with a wide border and no fill, to force round satin stitches, and reports that this worked fairly well. [S] [EDUTECH-STITCHERA]
  - Realistic iris: hand-placed "scribble" run-stitch shading instead of a standard fill, because a fill's perfect rows look mechanical. [S] [EH-EYE-DOODLER]
  - Eyelid creases: simple running lines. [S] [EL-FACE]
  - Lashes: one continuous single run, starting at the root (thickest part) and stroking out to the tip. [S] [EH-EYE-DOODLER]
- **Direction**
  - Keep the iris round and the pupil's angle consistent; if angles change wildly the reflection breaks and the pupil looks cracked. [S] [EH-EYE-THREADS]
- **Layering / order**
  - Highlight goes on last, any time after the pupil. [S] [EH-EYE-DOODLER], [MAGHOOP-EYE]
  - Conflict on the darks: one tutorial states "dark on top of light" as the general rule for eyes (so white does not bleed over); another says start with the darkest tones, then mid-tones, then white highlights. Both agree the white highlight is last. [S] [EH-EYE-DOODLER] versus [MAGHOOP-EYE]
  - The black outline is digitized first to fix the boundaries, then re-sequenced to sew last. [S] [EH-EYE-DOODLER]
  - A lighter fill sits under the outline and overlaps slightly under the satin edge to prevent gaps. [S] [EL-ANIME]
  - On an animal, the whole eye goes on after the fur. [S] [HATCH-PETS]
- **Highlight**
  - Small enough to read as shine, about 20 to 30 % of the eye size; not in the centre of the eye. [S] [EHS-EYE-FLORIANI], [EL-FACE]
  - It is a separate small object on top, sewn slightly lighter than normal density so the dot does not break thread. [S] [EHS-EYE-FLORIANI]
  - Leaving a hole in the pupil for the highlight instead "is fighting against the tension of the thread attempting to close that hole". [S] [EH-EYE-DOODLER]
- **Simplification**
  - On white fabric, skip the white of the eye and let the fabric be the sclera. [S] [EH-EYE-DOODLER]
  - Standard density on a roughly 1 cm eye turns into a hard knot and a bird's nest underneath; reduce density. Small pupils and nostrils are where thread breaks most. [S] [EHS-EYE-FLORIANI]
  - At about 1 mm an eye is below what a circle tool can do. [S] [EHS-FINN]
  - Black and white thread are reserved for eyes and nose when the palette is limited. [S] [IGN-ANIM]
- **Mistakes**: highlight too large ("a second eyeball"); bottom lashes drawn all the way across (they should stop at the halfway point, or the eye looks small and closed); heavy outlines on tiny eyes; skipping the highlight. [S] [EHS-EYE-FLORIANI], [IMP4], [ZDIG-PETS]

## A5. Beaks

- **No machine-digitizing source found.**
- Hand-embroidery analogy: satin across the beak the short way; getting satin to a sharp point is hard when the stitch direction opposes the direction of the shape. [S] [SHW-BEAK], [NNT-BEAK] (analogy only)
- In one cartoon-bird tutorial the beak is a "detail": order is backgrounds, fills (body), details (eyes/beak), outlines last. [S] [EHS-DUCK]
- **[?]** Default: satin across the width with a capped tip (see D2) when the beak is narrower than the satin limit, fill otherwise; upper and lower mandible as two objects at different angles (R5/R6).

## A6. Noses

- Simplify the nose; because it is usually the element closest to the viewer, use a vertical satin stitch (R1). [S] search result set for dog-nose digitizing, attributed to "one digitizer"; consistent with [IMP3] but the excerpt did not name the page.
- Alternatives: tatami fill for nose and paws "for visual weight"; dense fill with sheen or vertical satin for a wet look; tight satin with a little pull compensation so the nose stays round on knits. [S] [ABSDIG-DOG], [DIGIBUDDY-DOG], [DZI-PETS] (low-reliability sources)
- Order: after the fur, with the eyes and mouth. [S] [HATCH-PETS]
- Human nose: not outlined in black; a colour darker than the skin tone; angle opposed to the cheek fill so it stands out. [S] [IMP4], [ASI-DULL]
- Nostrils are a thread-break point at small sizes. [S] [EHS-EYE-FLORIANI]

## A7. Mouths and teeth

- Teeth: a simple fill or satin. Do **not** outline each tooth with a black run stitch ("it will only look messy"), and do not put much detail into teeth. [S] [IMP4]
- Very small teeth: too fine for satin; use a single triple-run line or delete. [S] [HS-TINY]
- Lips: a colour darker than the skin rather than black; a highlight is acceptable on women; the lip line dips in the centre, dips slightly again toward the sides, then tapers. Angle opposed to the cheeks. A medium colour in bean stitch for lip creases/highlights. [S] [IMP4], [ASI-DULL], [EL-FACE]
- Mascot order from one tutorial: background fill, satin border, mouth columns, eye detail, lettering. [S] [HS-MASCOTWORDS]

## A8. Claws and talons

- **No source found.** Only evidence: commercial eagle designs give talons their own colour stop. [S] [CF-EAGLE]
- **[?]** Default: tapered satin across the width, sewn after the foot/paw, sharp tip handled as in D2.

## A9. Whiskers

- Run stitch or triple run (bean), drawn freehand; sewn on top as a detail. [S] [EHS-SKETCHDOG]
- Mistake: default pull compensation thickens the lines and closes the gaps between whiskers. [S] [EHS-SKETCHDOG]
- A run stitch is clearly visible only if its direction opposes the fill underneath (R2). [S] [IMP-SHADE]

---

# B. People and characters

## B1. Faces and skin

- **Stitch type**: fill (tatami). [S] [IMP4], [EHS-FINN]
- **Direction**
  - About 45 degrees "usually works best" for the face shape. [S] search result set, attributed to the realistic-people guide [IMP4]
  - Cheeks: all fills in one shared direction so the thread looks blended. [S] [ASI-DULL]
  - Nose and lips: angles opposed to the cheeks so they stand out from the flatter fills. [S] [ASI-DULL]
- **Layering / order**
  - Face and hair are separate objects so each gets its own direction. [S] [EH-BARBIE]
  - Full figure: work out which body parts are in front of which (the author literally takes the pose); that decides stitch direction and sewing order. [S] [IMP4]
  - Features (lips, nose) in a colour darker than skin, not black. Creases as running lines. [S] [IMP4], [EL-FACE]
- **Simplification**: tiny facial features are the hardest thing to sew; very small details may have to be omitted. [S] [UIUC-TUTORIAL], [HS-TINY]
- **Mistakes**: black lines for every facial feature; detail at the same angle as the skin fill (it sinks in and disappears, R2). [S] [IMP4], [IMP-SHADE]

## B2. Hair

- **Stitch type**
  - Cartoon/anime hair sections: fill (too large for satin). [S] [EL-ANIME]
  - Portrait hair, sketch style: run-stitch strands. A run along the hair part first; strands as loops that go out from the part, curve round and return; 1 to 2 mm between strands. [S] [EHS-HAIR]
  - Strand over a fill: run out, return with a light-density fill at a different angle so the strand stands up. [S] [IMP-2014]
  - Satin is called a poor choice for hair texture (eyebrows): it reads as a solid block; a fill with varied angle reads as hair. [S] [EHS-EYE-FLORIANI]
- **Direction**: along the flow of the hair; in Hatch the digitizer draws angle lines across the hair object to set the grain. [S] [EH-BARBIE]
- **Simplification**: one hair colour plus one highlight and one lowlight; treat hair as blocks of colour and let direction and sheen suggest strands ("less detail, better stitches"). [S] [IMP4], [EHS-HAIR]
- **Mistakes**: hair that looks like a helmet; run-stitch strands that end up "looking messy or worse, like a mistake". [S] [IMP4]
- **Conflict**: [EHS-HAIR] builds hair from run-stitch loops; [IMP4] warns about run-stitch strands. They address different styles (sketch portrait versus filled realistic figure) [?].

## B3. Hands

- **No source found** for hands or fingers. The only applicable sourced rule is the full-figure rule in B1 (front parts later) and the general use of single run for fine detail lines. [S] [IMP4], [WILCOM-RUN]
- **[?]** Default: one skin fill for the hand at the same angle as the adjoining skin, finger separations as run-stitch lines on top at an opposed angle; fingers as separate satin columns only when each is wide enough.

## B4. Cartoon and mascot faces

- **Stitch type**: tatami for large areas (cap, face, clothing); black satin outline on top. "The cartoon patch look is defined by the black satin stitch outline." [S] [EHS-TOAD]
- **Layering / order**
  - Background parts first, foreground parts last ("dress" the character). [S] [HS-PATMAT]
  - Fills run under the outline; their edges may be rough because the outline hides them. [S] [EHS-TOAD], [HS-PATMAT]
  - Sequence: backgrounds, fills, details (eyes/beak), outlines last. [S] [EHS-DUCK]
  - Fill before outline; if the black outline sews before a white fill, the white covers it. [S] [EHS-DOODLER-SKULL]
- **Direction**
  - Choose a style: flat cartoon (uniform angles) or sculpted (varied angles). [S] [EHS-BULBASAUR]
  - Never give two large touching colour blocks the same angle; the same colour at a different angle separates planes without a black line. [S] [EHS-BULBASAUR]
- **Splitting**: body, legs and so on as separate objects so layers do not conflict. [S] [EHS-BULBASAUR]
- **Simplification**: simplify the artwork slightly rather than tracing every detail. [S] [EL-ANIME]
- **Mistakes**: fills that stop exactly at the outline (white gaps after pull); outline before fill; tearaway backing for outlined cartoon work (gaps in the outline after washing; cutaway recommended). [S] [EHS-POKEBALL], [EHS-TOAD]

## B5. Eyebrows and eyelashes

- Eyebrows: fill with varied angle or hand-placed strokes rather than a solid satin block. [S] [EHS-EYE-FLORIANI]
- Lashes: single run from root to tip; bottom lashes only to the halfway point. [S] [EH-EYE-DOODLER], [IMP4]
- At small cartoon sizes: no source. [?] A single satin or bean-stitch stroke, or omit.

---

# C. Clothing and fabric

Overall: **this is the thinnest area.** I found no tutorial on digitizing clothing, folds, collars, lapels, belts, cuffs or uniforms. The entries below are assembled from general rules and one ribbon-bow tutorial.

## C1. Flat cloth areas

- **No subject-specific source.**
- Applicable sourced rules: large areas in tatami, not satin (long satin snags) [S] [EHS-TOAD], [WILCOM-TECH]; neighbouring garment pieces at different angles so they separate (R5) [S] [EHS-BULBASAUR]; varying angles between neighbours also stops pull stacking in one direction across a seam [S] [EMBROIDERES-OVERLAP] or sibling result (excerpt did not name the page).

## C2. Folds, wrinkles, creases

- "Fold lines" are listed among the standard uses of a running stitch over a fill (with eyes, feathers, outlines). [S] [EASYDIG-RUN]
- A run stitch is visible only when its angle opposes the fill beneath; at the same angle it sinks in and blends (R2). [S] [IMP-SHADE]
- **No source** for a fold as a separate satin on top of the cloth fill, or for a fold drawn as a darker colour area. [?] Likely defaults: thin crease line = run/bean on top of the fill, direction crossing the fill angle; wide shadow shape = separate object handled as in F8.

## C3. Collars and lapels

- **No source found.** [?] Treat as separate objects layered in front of the body cloth (R3), each at its own angle (R5/R6).

## C4. Belts, straps, ribbons, banners

- Ribbon tails: fill whose stitch lines run parallel to the ribbon's edges, shaped with a wave/flow control line. [S] [EHS-BOW]
- Curved banner: fill rows bent along the arc (Hatch "Florentine effect") to suggest ribbon flow; over-bending looks busy. [S] [EHS-BANNER]
- Adjacent satin sections of a ribbon must overlap (one source: about 1 to 1.5 mm between adjacent satin objects); a later satin laid over the end of an earlier one closes the gap. [S] [HS-SATIN-TOOLS] or sibling result
- **No source** for belt segments at different angles. [?] By R5/R6 each straight run of a belt or strap would be its own satin (across the width) or fill, with the angle changing at each bend, and the part that passes behind sewn first.

## C5. Knots and bows

- Order follows how a real bow sits: tails first (base), loops next (volume), knot last (focal point). Digitizing the knot first makes the tails sew over it and gives a flat "stacked cardboard" look. [S] [EHS-BOW]

## C6. Cuffs, uniforms

- **No source found.**

---

# D. Outlines and borders

## D1. Cartoon black outlines (varying width)

- **Stitch type**: satin for bold outlines; one guide keeps satin between about 1 and 7 mm on wearables. Below that, satin borders "stop working" on tiny designs and are replaced by clean two-pass run outlines. [S] [EL-ANIME], [EL-RUN]
- Under about 1.2 mm a satin column should use a centre-run underlay rather than edge run. [S] [HS-DAISY]
- Thick-thin hand-drawn look: Wilcom "Sculpture Run" alternates single and triple run. [S] [WILCOM-OUTLINE]
- **Direction**: satin stitches perpendicular to the outline path; add angle corrections where they drift (ear tips, sharp curves). [S] [UIUC-TUTORIAL]
- **Layering / order**: last; fills extend under it. Many digitizers draw the outline first to fix boundaries and then re-sequence it to sew last. [S] [EHS-TOAD], [EH-EYE-DOODLER], [EH-TEDDY]
- Reduce the density of the fill underneath when a satin border is added. [S] attributed by the search result to Wilcom help ([WILCOM-SATIN]); not verified
- **Mistakes**: outline before fill (the fill shifts under it or covers it); fill butted exactly to the outline; satin set too wide (snags, distorts). [S] [EDT-REGGAP], [EHS-POKEBALL], [EL-ANIME]
- **No source** for how to split one outline that varies from thick to hairline. [?] Split at the width threshold: satin segments with tapered ends where wide, run/bean where thin, all in one colour and pathed continuously.

## D2. Sharp points and corners (applies to stars, claws, beaks, flame tips)

- Acute angles such as star points need **capping**; moderate corners are **mitred**. [S] [IGN-CORNER]
- Wilcom help: caps suit very sharp corners because they generate fewer stitches (default: cap below 20 degrees); mitre is described as mainly for corners of about 75 to 90 degrees. [S] [WILCOM-CORNER] (the two thresholds come from one excerpt and should be re-read on the page)
- Do not cap large corners: the long satin stitches snag and loosen; keep satin stitches under about 6 to 7 mm there. [S] [MELCO-CORNER]
- Hand-digitized caps give more control than automatic ones; test both. [S] [IGN-CORNER]
- Unhandled sharp corners bunch stitches into hard spots that can damage fabric or needle. [S] [BERNINA-CORNER]

## D3. Patch borders (satin / faux merrow)

- Satin border at least about 3 mm wide so it covers the fabric edge; Embrilliance gives 4.2 mm as its standard patch-edge width. [S] [HOOPTALENT-PATCH], [EMBRILL-PATCH]
- Underlay: edge-walk plus zigzag (or double zigzag). [S] [HOOPTALENT-PATCH], [HS-PATCH]
- Order: all inner design first, border last (later stitching would otherwise perforate the border); fill underlay and fill, border underlay, satin border, then stop. [S] [HOOPTALENT-PATCH], [EHS-VELCRO]
- Border overlaps the fill (one tutorial: 0.3 to 0.5 mm); the fill's edge sits at about the middle of the border; build the border from a duplicate of the fill shape so the centreline lies on the fill edge. [S] [EHS-VELCRO], [EHS-POKEBALL], [HS-PATCH-HATCH]
- Faux merrow is a motif-style edge that adds a lot of stitches and can leave white gaps that extra density does not fix. [S] [EHS-PATCH5], [EHS-WHITEGAP]

## D4. Keylines and offset outlines

- Tools generate an offset outline around lettering or a logo; overlapping outlines can be kept individually, merged into one outer outline, or trimmed where objects overlap. [S] [WILCOM-OFFSET]
- Poor outline registration is "the most common problem caused by pull and push". [S] [MRX-SKILLS]
- **No source** on keyline stitch type by size. [?] Same rules as D1.

## D5. Drop shadows

- Digitize the shadow first, then the main shape on top. [S] [MYSEWNET-SHADOW]
- Keep the offset the same for every character/shape. [S] [MYSEWNET-SHADOW]
- Digitize only the part of the shadow that shows, plus enough overlap that it does not separate from its shape (knock-out, not a full copy underneath). [S] [MYSEWNET-SHADOW]
- Strongest effect: light front colour, dark shadow. [S] [MYSEWNET-SHADOW]

---

# E. Lettering

(Minimum heights and column widths are in the existing notes; only subject rules here.)

## E1. Small text

- Centre-run (centre-walk) underlay, closest-point joins between letters, lighter density, shorter underlay stitches. [S] [MELCO-SMALL]
- Sans-serif preferred. Serifs are either omitted or sewn as separate segments. [S] [ASI-SMALL], [IGN-SMALL]
- A counter (hole of "e", "a") needs to stay at least about 1 mm open or it closes. [S] search result set on small lettering (page not named)
- Go manual: auto tools struggle with small lettering. [S] [HOOPTALENT-DIGI] (low-reliability source)

## E2. Block versus script

- Each letter is broken into strokes, each stroke a satin column; letters like "A" and "B" must be split into two or more objects. [S] [EDUTECH-LETTERS]
- Digitize each stroke in the direction it is most likely to sew, and fix the stroke order. [S] [WILCOM-FONT]
- Script: the tail of each letter must coincide with the first stroke of the next for a seamless join; the join edge roughly perpendicular to the slope; no added overlap on narrow strokes (pull compensation gives enough). [S] [WILCOM-FONT]
- Where two strokes meet at a point, let them "kiss" rather than overlap; this branches cleanly and looks the same sewn in either direction. [S] [EMBRILL-FONT]
- Do not turn satin through acute angles ("our advice is, Don't"); use a shallow turn with underlap, or parallel strokes with underlap on large letters. [S] [EMBRILL-FONT]
- Best results: columns of similar width, no tight curves, sharp corners or very fine serifs. [S] [WILCOM-FONT2]
- Join method: closest join, to minimise trims. [S] [WILCOM-JOIN]
- Direction of sewing left-to-right or right-to-left does not matter (Belova's rules for letters over 5 mm). [S] [BELOVA-LETTER]

## E3. Outlined text

- Large letters: pattern fill with a satin border instead of one wide satin. [S] [MYSEWNET-LARGE]
- Sew each letter's fill and then its border before moving to the next letter; more colour changes, but less movement and better registration. [S] [ASI-EDIT]
- Shift the fill toward where the border will land: at the bottom of letters move the fill out toward the border, at the top pull it in. [S] [ASI-EDIT]
- General rule elsewhere: all fills first, then outlines. The two approaches conflict; letter-by-letter is the registration-first choice. [S] [EDT-REGGAP] versus [ASI-EDIT]
- Cutaway backing for outlined text on knits. [S] search result set (attributed to Wilcom; page not named)

## E4. Text on a curve

- **No source** on stitch angles for arched text.
- On caps: sew from the centre of the word outward and from the brim upward; this pushes fabric away from the centre. [S] [ASI-CAPS], [IMP-CAPS], [MELCO-CAPS]
- [?] Each letter keeps its own stroke-perpendicular satin angle after being rotated onto the path.

---

# F. Shapes

## F1. Circles and rings

- A circle sews as an oval unless compensated: widen it along the stitch angle (pull) and shorten it in the direction stitches push. A horizontal fill pulls in horizontally, so the shape is drawn slightly oval to sew round. [S] [MRX-PUSH], [JANOME-COMP]
- Ring: a contour stitch that runs around the ring in a spiral suits it; otherwise a turning satin. [S] [WILCOM-RING]
- Radial ("star") fill for discs: stitches turn around the centre; large objects bunch at the centre, so leave a centre hole (ring about 20 % of the outer diameter). [S] [BERNINA-STAR]
- Small round things (eyes): a wide satin border with no fill forces round stitches. [S] [EDUTECH-STITCHERA]

## F2. Stars and sharp points

- See D2 (cap acute points). [S] [IGN-CORNER]
- Tiny stars (about 3 mm, flag stars): standard pull compensation blunts the points; one tutorial drops it to about 0.15 mm and paths the stars by hand. [S] [EHS-FLAG]
- A star built from satin columns meeting in the middle gets a lumpy centre if the centre points are placed carelessly. [S] [EH-STAR]

## F3. Thin lines

- Covered in the existing notes (run / bean / minimum satin). Subject-specific additions: whiskers (A9), fold lines (C2), lashes (A4).
- Stitches under about 0.3 mm risk needle deflection or cutting the fabric; 0.30 to 0.35 mm is quoted as the safe floor for tiny details. [S] [EHS-TINYEYES]

## F4. Stripes

- Long stripe runs pull in across their width and open gaps between colours. [S] [EHS-FLAG]
- "The biggest amateur mistake is digitizing every white stripe as a separate island": it forces stitch, stop, trim, move for every stripe. [S] [EHS-FLAG]
- The excerpt does not show the tutorial's fix. [?] The usual alternatives are one colour laid as a continuous base with the other colour's stripes on top, or stripes of one colour linked by travel runs hidden under the other colour.
- Sports-ball stripes: satin stripes laid on top of the ball's fill. [S] [WILCOM-SPORT]

## F5. Large flat backgrounds

- Sewn first (R3). [S] [IGN-LAND], [HS-PATMAT]
- Near-horizontal angle for backgrounds, sky, water and ground (R1). A horizontal fill angle is also recommended because most fabric grain runs vertically, giving better coverage with fewer stitches. [S] [IMP1], [IMP-2021]
- Excess density packed into one angle causes dishing/cupping; get coverage from underlay rather than density, and reduce layering when shading at the same angle as the base. [S] search result set incl. [IMP-2021] (page not named for each phrase)
- Avoid an obviously regular fill pattern in natural backgrounds; use random fills. [S] [IGN-LAND]

## F6. Gradients and shading

- Method: layers of open (reduced-density) fill at the **same** angle, preferably horizontal, so they blend (R2). [S] [IMP-SHADE], [KIMBERBELL]
- Manual recipe: light underlay in the medium colour, then the blend at about one-quarter density; dark base layers share density, stitch length and angle, then the light colour fills the remaining void. Another source: about one-third of default density for layered shades. [S] [GP-GRADIENT], [KIMBERBELL]
- Tool version: "accordion spacing" varies spacing from dense to open; colour blending is two such objects in two colours; used without automatic underlay. [S] [WILCOM-BLEND], [WILCOM-SHADE]
- A tatami fill can carry a linear gradient; a radial gradient cannot be done with it. [S] search result set incl. [PRINTFUL-GRAD] (page not named)
- Print-on-demand vendors tell customers to avoid gradients altogether. [S] [PRINTFUL-GUIDE]
- Sewing order of colours in a blend: darkest first, then progressively lighter. [S] search result set (page not named)

## F7. Highlights drawn as separate colour areas

- Sit on top of the base, sewn after it. The base is not knocked out when the highlight is a light, open blending layer; shading is "stacking darker and lighter objects with varied stitch spacing". [S] [HATCH-SQUIRREL]
- If it should blend: same angle as the base. If it should read as a hard-edged shape or a feature: opposed angle. [S] [IMP-SHADE]
- Eye highlights: see A4 (tiny separate object, last).
- **No source** on when to knock the base out under a solid highlight. [?] Small solid highlight on a fill: sew on top without knock-out; large solid highlight: treat as an adjacent region with overlap (R4) to avoid a thick double layer.

## F8. Shadow shapes drawn as separate colour areas

- Same rules as F7, with the darker colour normally sewn earlier in a blend. [S] [GP-GRADIENT]
- Hatch's shading course lists: splitting objects, planning multiple shading layers, a different angle per layer, and feathered (ragged) edges for soft transitions. [S] [HATCH-SHADECOURSE]
- **No source** found on fixing a hard jagged edge where a shadow layer meets the base.

---

# G. Nature and objects

## G1. Leaves

- Classic leaf: split along the centre vein into two halves with two stitch directions, herringbone style, the halves overlapping slightly. [S] [IGN-TREES]
- Centre vein as its own tapered satin on top; veins must not leave gaps. [S] [HS-LEAF]
- Veins can instead be produced inside one satin/fill by split lines, drawn roughly perpendicular to the stitch angle. [S] [WILCOM-SPLITS]
- If veins do not show, change the fill angle (it may hide veins elsewhere). [S] [BERNINA-LEAF]
- Leafy trees: do **not** digitize individual leaves; use clumps (G8). [S] [IGN-TREES]

## G2. Flowers

- Each petal a separate object, satin with the angle about 90 degrees to the petal's sides ("like rungs on a ladder"). [S] [HATCH-FLOWER]
- Vary the angle slightly between neighbouring petals so light catches each differently and the flower looks less mechanical. [S] [HATCH-FLOWER]
- Do not merge overlapping petals: keep them separate to keep each one's angle and colour. [S] [HATCH-FLOWER2]
- Order: background to foreground; petals that appear in front sew later; centre last. [S] [HATCH-FLOWER] (general rule applied to a layered flower)
- Hand-embroidery analogy: stitches angled toward the flower centre. [S] [NNT-PETAL] (analogy only)

## G3. Flames

- **No reliable digitizing source.** Two marketing-style blogs say: colours run from the lightest (yellow/white) at the base through orange to deep red at the tips; stitches flow upward and outward; edge-walk or light zigzag underlay for the sharp tips. [S] [MAGHOOP-FLAME], [MAGHOOP-FIRE] (low reliability)
- A layered-sun tutorial (not flames) nests yellow inside orange inside red, and sews background first. [S] [EH-SUNSET]
- [?] Tips are acute points (D2). Tongues of one colour would be separate objects with angles following each tongue's flow.

## G4. Water

- Water and ground must look flat even in the foreground: near-horizontal fill (R1). [S] [IMP1]
- A reflection uses the same stitch direction and pattern as the water so the fills match, with a jagged edge to suggest ripples; it should look like part of the water, not a flipped picture. [S] [IGN-LAND]
- Waves: stitches follow the wave direction; vary angle and density for crests and troughs. [S] [MAGGIE-WAVES] (low reliability)

## G5. Sky, clouds, mountains, snow (found while searching; added)

- Sky: horizontal fill; this also makes a top-to-horizon blend easier. [S] [IMP1], [IGN-LAND]
- Wispy clouds: same or nearly the same direction as the sky, open fill at about half normal density. [S] [IMP1]
- Cumulus clouds break the loft rule: near-vertical satin with split stitches for puffiness, each cloud built from separate overlapping billows. [S] [IMP1]
- Mountains: fill angle close to the slope; nearer ranges steeper than distant ones; snowcaps should look like part of the mountain, not sitting on top. Snow areas too narrow for fill (below about 5 mm) become satin, which looks loftier. [S] [IMP1], [IGN-LAND]
- Order: sky, mountains, trees, and so on forward. [S] [IGN-LAND]

## G6. Metal and shine

- **No tutorial source found** for a chrome or metal look in ordinary thread.
- A commercial sword design uses three colours: chrome grey for the blade, a darker grey for shading, bright white for highlights. [S] [UT-SWORD]
- Satin stitch angle is what makes a small border reflect light. [S] [EL-SATIN]
- With metallic thread: curve satin columns and vary their widths so the thread catches light from several angles; lighter density, longer stitches, less underlay. [S] [DZGNS-METAL], [ASI-METAL]
- [?] Default: satin where narrow enough (sheen), a hard-edged white highlight band on top, a darker band for shadow; hard transitions rather than soft blends.

## G7. Wood and bark

- **No source for wood grain.** Bark: digitize trunk and branches normally, then raise the tatami random factor or use a split pattern to simulate bark. [S] [WILCOM-TREES] (attributed by the search result to a Wilcom blog; page not named)
- Texture lines can be "carved" into a plain fill as extra needle penetrations. [S] [EMBIRD-CARVE]
- [?] Grain lines as run stitches along the plank over a fill at an opposed angle (R2).

## G8. Trees, bushes, grass (found while searching; added)

- Foliage: clumps of random tatami (about 80 % random), stitched near-vertical; all clumps at a similar direction so they look unified; rows of clumps one on top of another for depth. Horizontal looks "flat and boring". [S] [IMP2], [IGN-TREES]
- Bushes and hedges: angle between 45 and 90 degrees for loft. [S] [IGN-TREES]
- Grass: a fill for most of the area plus a few satin blades on top; too many blades warp the fabric. [S] [IMP2]
- Background trees: plain fill; foreground trees: branches and leaf clumps. [S] [IMP1]

## G9. Sports balls

- Wilcom football example: ball with its own satin border, satin stripes digitized on top. [S] [WILCOM-SPORT]
- Soccer ball (appliqué product): panels, then panel outlines, then cover stitch. [S] [OESD-SOCCER]
- One guide says to outline soccer panels first and then fill "to maintain alignment", which contradicts the fill-first rule in D1. [S] [HS-SPORT] (low reliability)
- **No source** for baseball seams or basketball channel lines. [?] Seams/laces as run or narrow satin on top of the ball fill.

## G10. Shields and crests

- **No tutorial source.** Commercial crest files give "shield border" and "shield detail" their own colour stops; elaborate mantling shrinks the shield, so pick the largest size to keep shield detail. [S] [JENS-CREST]
- [?] Structure as a patch: field fill(s) first, charges/details on top, border last (D3).

---

# H. Motion and effect marks

## H1. Speed lines, slashes

- **No source found.** Related tool facts only: an ordinary satin line has constant width and does not taper by itself; satin only works over short stitch lengths, so a wide swoosh must be split or filled. [S] [MYSEWNET-LINES], [WILCOM-TECH]
- [?] Thin speed lines: run or bean. Tapered slashes: satin across the width with capped tips (D2).

## H2. Sparkles

- **No source found.** [?] Treat as tiny stars (F2): satin arms meeting at a centre, or hand-placed straight stitches below the satin minimum.

---

# I. Conflicts between sources

- Eyes: "dark on top of light" [EH-EYE-DOODLER] versus "darkest tones first, highlights last" [MAGHOOP-EYE]. Agreement only on highlight last.
- Eyes: satin [EL-ANIME-EYE] versus step fill [UIUC-TUTORIAL] versus satin ring with no fill [EDUTECH-STITCHERA]. Probably size-dependent [?].
- Animal nose: vertical satin versus tatami fill for weight.
- Hair: run-stitch strand loops [EHS-HAIR] versus "strands in run stitch look like a mistake" [IMP4].
- Outlined lettering: letter-by-letter fill-then-border [ASI-EDIT] versus all fills then all outlines [EDT-REGGAP].
- Soccer panels: outline then fill [HS-SPORT] versus fill then outline everywhere else.
- Overlap amounts: 0.2 to 0.4 mm, 0.3 to 0.5 mm, about 0.5 mm, 1 to 1.5 mm, 1.5 to 2 mm in different tutorials. These depend on object type (fill under border versus satin beside satin versus fill beside fill) [?].
- Patch border minimum: 3 mm [HOOPTALENT-PATCH] versus 4.2 mm standard [EMBRILL-PATCH].

# J. Gaps (no source found)

- Scales, beaks, claws/talons, hands/fingers.
- All clothing: flat cloth conventions, folds as separate shapes, collars, lapels, belts and belt segments, cuffs, uniforms. Only a bow/knot order and the "fold line = run stitch" mention exist.
- Variable-width outlines (where to switch satin to run along one stroke).
- Text on a curve (stitch angles).
- Stripes: the sourced tutorial's actual fix was not in the excerpt.
- Knock-out versus overlay for solid highlight/shadow shapes.
- Flames, metal/chrome, wood grain: nothing reliable.
- Speed lines, slashes, sparkles: nothing.
- Korean practitioner material: nothing surfaced.
- The four Impressions articles and the Ignition Drawing, Hatch and Embroidery Legacy posts are the richest sources and could not be opened. If the network allowlist is widened to those hosts, re-reading them would upgrade most [S] items in sections A, B and G to [V] and would likely fill the clothing section (Part 4 "People" is reported to cover full figures).

---

# K. Compact table: subject -> default representation

Tags apply to the cell they sit in. "n/s" = no source found; the cell is then inference [?].

| Subject | Stitch type | Direction | Layer / order | Split | Small-size rule |
|---|---|---|---|---|---|
| Fur | tatami base + feathered satin patches or random fill [S] | follow growth, irregular; near-vertical if foreground [S] | base, mid, highlight; features last [S] | patches by body section [S] | 1 colour + highlight + shadow; rough edge [S] |
| Feather, large | one satin column each, 2.5-7 mm [S] | along barbs; vary per neighbour [S] | bottom-up, each overlaps the last [S] | per feather [S] | below about 2.5 mm switch to fill [S] |
| Feather, small body | fuzzy tatami or embossed fill [S] | follow body/wing [S] | base under wing feathers [?] | none [S] | same [S] |
| Scales | fill + pattern/edging pass [S weak] | n/s [?] | edging on top [S weak] | not per scale [?] | drop edging [?] |
| Eye white | fill or fabric left bare [S] | consistent [S] | first [?] | own object [S] | skip on white fabric [S] |
| Iris / pupil | satin or small fill; run shading if realistic [S] | consistent angle, keep round [S] | after white; order of darks disputed [S] | own objects [S] | reduce density; below about 1 mm use a dot [S]/[?] |
| Eye highlight | tiny satin/straight stitches, lighter density [S] | n/s [?] | last, on top, off-centre [S] | own object, 20-30 % of eye [S] | omit when too small [?] |
| Eyelid / lashes | run lines [S] | root to tip [S] | on top [S] | n/a | bottom lashes half only; omit [S]/[?] |
| Beak | satin across width or fill [?] | across the short way [S hand-emb.] | detail, before outline [S] | two mandibles [?] | single object [?] |
| Nose (animal) | vertical satin, or tatami [S] | vertical [S] | after fur [S] | own object [S] | simplify [S] |
| Mouth / lips | fill or satin, colour darker than skin [S] | opposed to cheeks [S] | on top of skin [S] | own object [S] | bean-stitch line [S] |
| Teeth | simple fill or satin, no per-tooth outline [S] | n/s [?] | on mouth, before outline [S] | one block [S] | triple-run line or delete [S] |
| Claws / talons | tapered satin [?] | across width [?] | after foot [?] | per claw [?] | own colour stop [S]; merge [?] |
| Whiskers | run / triple run [S] | along whisker, opposing the fill [S] | last, on top [S] | per whisker [S] | lower pull comp; fewer [S]/[?] |
| Face / skin | tatami [S] | about 45 degrees; cheeks shared [S] | under features; behind hair if hair overlaps [S]/[?] | face separate from hair [S] | drop minor features [S] |
| Hair | fill sections; or run-strand loops (sketch) [S] | along flow [S] | over face edge [?] | base + highlight + lowlight [S] | blocks of colour only [S] |
| Hands | skin fill + run lines [?] | as adjoining skin [?] | front parts later [S] | n/s [?] | silhouette only [?] |
| Cartoon face | tatami fills + black satin outline [S] | neighbours differ; flat or sculpted [S] | background, fills, details, outline [S] | per body part [S] | simplify artwork [S] |
| Eyebrows | varied-angle fill or strokes, not satin block [S] | along hairs [S] | on top [?] | n/a | single stroke [?] |
| Flat cloth | tatami [S general] | differs from neighbours [S general] | behind collar/belt [?] | per garment piece [?] | n/s |
| Fold / crease | run line on top [S weak] | opposing the fill [S] | on top of cloth fill [?] | n/s [?] | omit minor folds [?] |
| Collar / lapel | separate fill or satin [?] | own angle [?] | in front of body cloth [?] | per piece [?] | n/s |
| Belt / strap / ribbon | fill or satin along flow [S ribbon] | parallel to edges (fill) [S] | behind parts first [?] | per segment at bends [?] | single satin [?] |
| Knot / bow | as ribbon [S] | as ribbon [S] | tails, loops, knot last [S] | tails / loops / knot [S] | n/s |
| Cuffs / uniform | n/s [?] | n/s | n/s | n/s | n/s |
| Black outline | satin 1-7 mm; two-pass run below [S] | perpendicular to path [S] | last; fills run under it [S] | split by width [?] | run outline [S] |
| Patch border | satin 3-4.2 mm or faux merrow [S] | perpendicular to edge [?] | very last; overlaps fill 0.3-0.5 mm [S] | one closed object [S] | n/a |
| Keyline | offset satin or run [S] | as outline [?] | last [?] | merged or trimmed [S] | run [?] |
| Drop shadow | as its shape [S] | n/s [?] | before the main shape [S] | visible part + overlap only [S] | omit [?] |
| Small text | satin, centre-run underlay [S] | across strokes [S] | on top; closest join [S] | per stroke [S] | sans-serif, drop serifs, keep counters open [S] |
| Script text | satin strokes [S] | perpendicular to slope at joins [S] | stroke order fixed [S] | per stroke; tails meet next letter [S] | n/s |
| Block text | satin strokes; fill + satin border when large [S] | no acute turns; strokes "kiss" [S] | n/s | per stroke [S] | n/s |
| Outlined text | fill + satin border [S] | n/s | fill then border, letter by letter [S, disputed] | fill and border [S] | drop the outline [?] |
| Text on curve | as text [?] | per-letter [?] | centre-out on caps [S] | per letter [?] | n/s |
| Circle / disc | fill (drawn slightly oval) or radial fill with centre hole [S] | any; compensate along angle [S] | n/s | n/a | satin ring, no fill [S] |
| Ring | contour/spiral or turning satin [S] | around the ring [S] | n/s | n/a | run [?] |
| Star / sharp point | satin with capped tips [S] | n/s | n/s | arms meet at centre [S] | pull comp about 0.15 mm, hand-pathed [S] |
| Thin line | run / bean (see existing notes) | along line | on top | n/a | 0.30-0.35 mm stitch floor [S] |
| Stripes | fills or satins [S] | n/s [?] | not separate islands [S] | linked or base + overlay [?] | n/s |
| Large background | tatami, random pattern for nature [S] | near-horizontal [S] | first [S] | n/a | lighter density, underlay for cover [S] |
| Gradient | layered open fills / accordion spacing [S] | same angle, ideally horizontal [S] | dark first, light last [S] | 2-3 layers [S] | flatten to one colour [S vendors] |
| Highlight shape | open layer on top, or solid small object [S]/[?] | same angle to blend, opposed to stand out [S] | after base [S] | own object [S] | omit [?] |
| Shadow shape | as highlight [S]/[?] | as highlight [S] | before lighter layers [S] | own object [S] | omit [?] |
| Leaf | two halves, or satin with split veins [S] | herringbone about the vein [S] | vein on top [S] | two halves + vein [S] | clump fill, no single leaves [S] |
| Flower | satin petals [S] | about 90 degrees to petal sides; vary per petal [S] | back petals first, centre last [S general] | per petal [S] | n/s |
| Flames | n/s [?] | upward and outward [S weak] | light base to dark tips [S weak] | per tongue [?] | 2 colours [?] |
| Water | tatami [S] | horizontal; reflection matches water [S] | background [S] | n/a | n/s |
| Sky / cloud | horizontal fill; cumulus = near-vertical split satin [S] | horizontal [S] | first [S] | billows overlap [S] | half-density open fill [S] |
| Metal / shine | satin + white band + dark band [S weak]/[?] | varied to catch light [S metallic] | highlight on top [?] | bands [?] | 2 tones [?] |
| Wood / bark | tatami with random/split pattern [S weak] | along grain [?] | grain lines on top [?] | n/s | plain fill [?] |
| Trees / grass | random tatami clumps; grass fill + few satin blades [S] | near-vertical; bushes 45-90 degrees [S] | rows back to front [S] | clumps [S] | plain fill in background [S] |
| Sports ball | fill + satin border + seams/stripes on top [S] | n/s [?] | fill, seams, border [S]/[?] | panels [S] | n/s |
| Shield / crest | field fill, details, border [?] | n/s | border last [?] | border and detail as own stops [S] | largest size possible [S] |
| Speed line / slash | run, or tapered satin [?] | along the mark [?] | on top [?] | n/s | n/s |
| Sparkle | tiny star [?] | n/s | on top, last [?] | n/s | n/s |

---

[IMP1]: https://impressionsmagazine.com/?p=16289
[IMP2]: https://impressionsmagazine.com/?p=16286
[IMP3]: https://impressionsmagazine.com/process-technique/digitizing-realistic-designs-part-3-animals/16283/
[IMP4]: https://impressionsmagazine.com/process-technique/digitizing-realistic-designs-part-4-people/16280/
[IMP-SHADE]: https://impressionsmagazine.com/process-technique/how-to-achieve-shading-in-embroidery/16209/
[IMP-2014]: https://www.nxtbook.com/nxtbooks/impressions/201403/index.php?startid=60
[IMP-2021]: https://www.nxtbook.com/nxtbooks/impressions/202103/index.php?startid=35
[IMP-CAPS]: https://impressionsmagazine.com/process-technique/digitizing-lettering-for-caps/29138/
[IGN-ANIM]: https://www.ignitiondrawing.com/blog/digitizing-animals
[IGN-TREES]: https://www.ignitiondrawing.com/blog/Digitizing-Trees-Leaves-Grass-and-Bushes
[IGN-LAND]: https://www.ignitiondrawing.com/blog/digitizing-landscapes
[IGN-CORNER]: https://www.ignitiondrawing.com/blog/corners-and-capping
[IGN-SMALL]: https://www.ignitiondrawing.com/blog/small-lettering-guide-part-1
[IGN-AWARDS]: https://www.ignitiondrawing.com/awards
[HATCH-PETS]: https://hatchembroidery.com/resources/blog/digitizing-animals-with-hatch-creative-ways
[HATCH-PARROT]: https://hatchembroidery.com/resources/blog/digitizing-animals-with-hatch-embroidery-free-king-parrot-design
[HATCH-SQUIRREL]: https://hatchembroidery.com/resources/blog/cyril-the-squirrel
[HATCH-FLOWER]: https://embroideryhooping.com/blogs/articles/digitize-a-clean-flower-in-hatch-satin-petals-smart-underlay-and-a-14-count-circle-layout-that-actually-stitches-well
[HATCH-FLOWER2]: https://embroideryhoopstore.com/blogs/articles/digitizing-hibiscus-hatch-embroidery
[HATCH-SHADECOURSE]: https://academy.hatchembroidery.com/courses/fundamentals-of-shading-techniques-part-1
[ASI-DULL]: https://members.asicentral.com/news/how-to/november-2018/how-to-keep-your-embroidery-from-looking-dull/
[ASI-EDIT]: https://members.asicentral.com/news/how-to/february-2018/edit-away-your-embroidery-issues/
[ASI-SMALL]: https://members.asicentral.com/news/how-to/may-2018/keep-your-small-letters-crisp/
[ASI-CAPS]: https://members.asicentral.com/news/how-to/march-2018/hat-tricks-embroidery-digitizing-for-caps/
[ASI-METAL]: https://members.asicentral.com/news/how-to/february-2016/how-to-embroider-with-metallic-thread/
[COLDESI-BLEND]: https://shop.coldesi.com/blogs/news/blending-colors-commercial-embroidery
[MRX-DIM]: https://mrxstitch.com/digitizing-dimension
[MRX-PUSH]: https://www.mrxstitch.com/push-distortion
[MRX-SKILLS]: https://www.mrxstitch.com/4-basic-digitizing-skills/
[BELOVA-FUR]: https://forum.embroideres.com/articles.html/articles/the-basic-ways-of-imitating-fur-and-feathers-manually-in-machine-embroidery-r105
[BELOVA-LETTER]: https://forum.embroideres.com/articles.html/articles/lettering-in-machine-embroidery-the-basic-rules-of-digitizing-text-by-hand-r147
[EMBROIDERES-FURSTITCH]: https://forum.embroideres.com/articles.html/articles/mastering-fur-stitch-technique-elevate-your-machine-embroidery-digitizing-r329
[EMBROIDERES-OVERLAP]: https://forum.embroideres.com/articles.html/articles/quality-benchmarks-overlapping-of-the-neighboring-objects-r149/
[EL-FACE]: https://embroiderylegacy.com/?p=284375
[EL-ANIME]: https://embroiderylegacy.com/?p=391791
[EL-ANIME-EYE]: https://embroiderylegacy.com/?p=375308
[EL-PET]: https://embroiderylegacy.com/?p=276342
[EL-SATIN]: https://embroiderylegacy.com/?p=238502
[EL-RUN]: https://embroiderylegacy.com/?p=410309
[EH-FEATHER-PE]: https://embroideryhooping.com/blogs/articles/the-feather-texture-trick-in-brother-pe-design-layered-manual-punch-stitches-that-sew-like-real-plumage
[EH-EYE-DOODLER]: https://embroideryhooping.com/blogs/articles/digitize-a-realistic-eye-in-design-doodler-a-no-jump-sketch-workflow-that-stitches-clean
[EH-EYE-THREADS]: https://embroideryhooping.com/blogs/articles/digitizing-realistic-eyes-in-threads-embroidery-software-arc-column-point-editing-and-the-tiny-fixes-that-make-a-portrait-look-alive
[EH-BARBIE]: https://embroideryhooping.com/blogs/articles/how-to-digitize-a-barbie-silhouette-for-swimwear-in-hatch-3
[EH-TEDDY]: https://embroideryhooping.com/blogs/articles/digitize-a-sketch-style-teddy-bear-in-design-doodler-then-stitch-test-it-in-a-4x4-hoop
[EH-STAR]: https://embroideryhooping.com/blogs/articles/the-clean-center-star-digitizing-a-3-point-column-stitch-star-in-threads-embroidery-software-without-the-lumpy-middle
[EH-SUNSET]: https://embroideryhooping.com/blogs/articles/hatch-embroidery-tropical-flamingo-sunset-digitizing-guide
[EHS-FUR-PE]: https://embroideryhoopstore.com/blogs/articles/digitizing-realistic-animal-fur-in-pe-design-manual-punch-custom-motifs-and-feathering-that-actually-sew-out
[EHS-FEATHEREDGE]: https://embroideryhoopstore.com/blogs/articles/wilcom-hatch-feather-edge-effect-turn-a-plain-satin-stitch-into-fur-fuzz-and-soft-shading-without-wrecking-your-stitch-out
[EHS-SKETCHDOG]: https://embroideryhoopstore.com/blogs/articles/digitizing-a-sketched-dog-in-hatch-auto-click-to-fill-vs-freehand-and-how-to-make-either-one-stitch-cleanly
[EHS-EYE-FLORIANI]: https://embroideryhoopstore.com/blogs/articles/digitizing-pencil-sketch-eyes-a-nose-in-floriani-manual-stitches-that-don-t-turn-into-blobs
[EHS-HAIR]: https://embroideryhoopstore.com/blogs/articles/digitizing-portrait-hair-in-thread-embroidery-software-the-less-detail-better-stitches-method-that-saves-hours
[EHS-TOAD]: https://embroideryhoopstore.com/blogs/articles/digitizing-a-cartoon-patch-in-wilcom-building-clean-tatami-fills-and-crisp-satin-outlines-toad-case-study
[EHS-BULBASAUR]: https://embroideryhoopstore.com/blogs/articles/digitizing-bulbasaur-in-wilcom-embroiderystudio-stitch-angles-clean-layers-and-a-file-that-actually-runs
[EHS-DUCK]: https://embroideryhoopstore.com/fr/blogs/articles/digitize-a-cute-yellow-duck-in-wilcom-embroiderystudio-clean-outlines-soft-shading-and-a-stitch-out-that-actually-matches-the-screen
[EHS-POKEBALL]: https://embroideryhoopstore.com/blogs/articles/digitize-a-clean-pokeball-patch-in-wilcom-embroiderystudio-smooth-borders-smart-overlaps-and-the-satin-gap-fix-that-saves-your-stitch-out
[EHS-DOODLER-SKULL]: https://embroideryhoopstore.com/blogs/articles/from-tablet-doodle-to-a-clean-stitch-out-a-kid-friendly-skull-design-in-design-doodler-baby-lock-enterprise-without-the-usual-rookie-mistakes
[EHS-FINN]: https://embroideryhoopstore.com/blogs/articles/digitizing-finn-in-sophie-sew-without-the-brick-stitch-look-compensation-tiny-details-and-cleaner-stitch-order
[EHS-TINYEYES]: https://embroideryhoopstore.com/blogs/articles/tiny-eyes-sharp-mouths-wilcom-hatch-settings-that-keep-micro-details-visible-on-a-10x10cm-hoop
[EHS-FLAG]: https://embroideryhoopstore.com/blogs/articles/digitize-a-clean-usa-flag-in-wilcom-and-stitch-it-on-a-ricoma-fewer-trims-sharper-3mm-stars-no-stripe-gaps
[EHS-BOW]: https://embroideryhoopstore.com/blogs/articles/digitize-a-ribbon-bow-in-bernina-designerplus-v5-wave-effect-stitch-flow-clean-symmetry-and-a-file-that-actually-stitches-out
[EHS-BANNER]: https://embroideryhoopstore.com/blogs/articles/hatch-embroidery-digitizing-banners-closed-shape-tutorial
[EHS-VELCRO]: https://embroideryhoopstore.com/blogs/articles/the-velcro-patch-workflow-that-actually-holds-up-wilcom-digitizing-magnetic-hooping-and-laser-cut-edges-without-merrow-drama
[EHS-PATCH5]: https://embroideryhoopstore.com/blogs/articles/5-patch-decisions-that-quietly-decide-your-profit-design-border-poly-twill-cutting-and-multi-patch-sequencing
[EHS-WHITEGAP]: https://embroideryhoopstore.com/blogs/articles/white-gaps-on-patch-borders-why-embrilliance-add-stitch-patch-does-it-and-how-to-stitch-a-solid-edge-instead
[HS-PATMAT]: https://hoopingstation.com/blogs/articles/from-cartoon-to-clean-stitches-in-wilcom-embroiderystudio-the-pat-mat-digitizing-workflow-that-prevents-gaps-bulges-and-thread-breaks
[HS-TINY]: https://hoopingstation.com/blogs/articles/svg-vs-manual-digitizing-for-tiny-details-a-practical-workflow-to-fix-unsewable-designs-without-wasting-hours-on-vectors
[HS-MASCOTWORDS]: https://hoopingstation.com/blogs/articles/digitize-custom-football-mascot-words-a-practical-node-editing-workflow-for-clean-curved-team-text
[HS-DAISY]: https://hoopingstation.com/es/blogs/articles/digitize-a-1-inch-daisy-in-wilcom-hatch-without-bulletproof-satin-stitches-and-stitch-it-out-clean
[HS-LEAF]: https://hoopingstation.com/blogs/articles/wilcom-embroiderystudio-input-a-leaf-digitizing-clean-satin-stems-smooth-curves-and-zero-gap-veins
[HS-SATIN-TOOLS]: https://hoopingstation.com/blogs/articles/3-satin-stitch-tools-every-digitizer-should-know-and-how-to-stitch-them-out-cleanly
[HS-PATCH]: https://hoopingstation.com/blogs/news/mastering-patch-creation-with-your-embroidery-machine-a-comprehensive-guide
[HS-PATCH-HATCH]: https://hoopingstation.com/blogs/articles/wilcom-hatch-beginner-patch-workflow-build-a-clean-satin-border-fix-gaps-and-get-ready-to-stitch
[HS-SPORT]: https://hoopingstation.com/blogs/news/ultimate-guide-to-sport-embroidery-techniques-designs-expert-solutions
[EDT-REGGAP]: https://stagingg.embdesigntube.com/en-gb/blog/outline-doesnt-match-fill-registration-gap-fixes
[UIUC-TUTORIAL]: https://art.illinois.edu/about/resources-for-current-students/facilities/digital-labs/tutorials-templates/tutorial-start-here-sample-embroidery-project/
[EDUTECH-STITCHERA]: https://edutechwiki.unige.ch/en/Stitch_Era_-_digitizing_complex_bitmap_images
[EDUTECH-LETTERS]: https://edutechwiki.unige.ch/en/InkStitch_-_design_letters
[EASYDIG-RUN]: https://easydigitizer.com/blog/manual-stitch-running-bean-embroidery
[WILCOM-RUN]: https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/stitches/stitches-3.htm
[WILCOM-OUTLINE]: https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/stitches/stitches-17.htm
[WILCOM-SATIN]: https://docs.wilcom.com/embroiderystudio/e4/en/MainHelp/Digitizing/stitches/Applying_satin_stitch.htm
[WILCOM-CORNER]: https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Quality/quality/quality-9.htm
[WILCOM-OFFSET]: https://wilcom.com/resources/blog/outlines-and-offsets
[WILCOM-FONT]: https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Management/custom_fonts/custom_fonts-23.htm
[WILCOM-FONT2]: https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Lettering/lettering_custom/lettering_custom-9.htm
[WILCOM-JOIN]: https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Lettering/lettering_advanced/lettering_advanced-16.htm
[WILCOM-RING]: https://docs.wilcom.com/embroiderystudio/27/en/OnlineHelp/Modifying/productivity/productivity-4.htm
[WILCOM-TECH]: https://wilcom.com/resources/blog/embroidery-stitch-techniques
[WILCOM-SPORT]: https://wilcom.com/resources/blog/from-sports-field-to-design
[WILCOM-BIRD]: https://wilcom.com/resources/blog/use-spiral-fill-to-digitize-a-realistic-bird-design
[WILCOM-BLEND]: https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Decorative/specialty/specialty-17.htm
[WILCOM-SHADE]: https://wilcom.com/embroiderystudio/elements/shading-open-fills
[WILCOM-SPLITS]: https://wilcom.com/resources/blog/split-the-difference-with-custom-splits
[WILCOM-TREES]: https://wilcom.com/resources/blog/layer-with-reef-photo-stitch
[EMBRILL-FONT]: https://embrilliance.com/Help/Platform%20Win%201169/digitizingtipsforfontcreation.htm
[EMBRILL-PATCH]: https://embrilliance.com/Help/Platform%20Mac%201176/patchedgeobjectslevel3.htm
[MYSEWNET-SHADOW]: https://softwarehelp.mysewnet.com/MSW/120/FontDigitizing/Topics/Special_Techniques_and_Effects.htm
[MYSEWNET-FEATHER]: https://softwarehelp.mysewnet.com/MSW/100/Digitizing/Topics/Feathered_Satin.htm
[MYSEWNET-COLUMNS]: https://softwarehelp.mysewnet.com/MSM/100/Digitizing/Topics/Columns.htm
[MYSEWNET-LARGE]: https://softwarehelp.mysewnet.com/MSW/120/FontDigitizing/Topics/Large_Lettering.htm
[MYSEWNET-LINES]: https://softwarehelp.mysewnet.com/MSW/100/Digitizing/Topics/Line_Types.htm
[MELCO-SMALL]: https://melco.zendesk.com/hc/en-us/articles/202861315-Small-Lettering
[MELCO-CORNER]: https://melco-service.com/source1/Design_Corners.htm
[MELCO-CAPS]: https://melco-service.com/source1/Digitizing_for_Caps.htm
[BERNINA-CORNER]: https://softwarehelp.bernina.com/en/MainHelp/PART_Digitizing/quality/Controlling_corner_stitching.htm
[BERNINA-STAR]: https://softwarehelp.bernina.com/en/MainHelp/PART_Decorative/effects/Star_fill_effects.htm
[BERNINA-LEAF]: https://blog.bernina.com/en/?p=16945
[JANOME-COMP]: https://janome.com/learn/software-lessons/digitizer-jr.-version-3/compensation
[EMBIRD-CARVE]: https://www.embird.net/machine-embroidery-tutorials/studio-next/hw_digitize_4.htm
[GP-GRADIENT]: https://graphics-pro.com/?p=95632
[KIMBERBELL]: https://kimberbell.com/blogs/thekimberbellablog/techniques-for-shading-and-layering-embroidery-colors
[PRINTFUL-GRAD]: https://www.printful.com/blog/gradient-embroidery
[PRINTFUL-GUIDE]: https://www.printful.com/landing/embroidery-guidelines
[DZGNS-METAL]: https://blog.dzgns.com/2017/12/tips-for-digitizing-for-metallic-thread/
[HOOPTALENT-FUR]: https://www.hooptalent.com/blogs/news/mastering-fur-embroidery-machine-techniques-for-realistic-textures
[HOOPTALENT-FISH]: https://www.hooptalent.com/blogs/news/ultimate-guide-to-fish-embroidery-patterns-free-designs-techniques-inspiration
[HOOPTALENT-PATCH]: https://www.hooptalent.com/blogs/news/how-to-make-professional-patches-with-your-embroidery-machine
[HOOPTALENT-DIGI]: https://www.hooptalent.com/blogs/news/how-to-digitize-an-image-for-embroidery-a-complete-step-by-step-guide
[MAGHOOP-EYE]: https://www.magnetichoop.com/blogs/news/ultimate-guide-to-eyeball-embroidery-techniques-patterns-and-pro-tips
[MAGHOOP-FLAME]: https://www.magnetichoop.com/blogs/news/flame-embroidery-mastery-techniques-designs-and-troubleshooting
[MAGHOOP-FIRE]: https://www.magnetichoop.com/blogs/news/fire-embroidery-mastery-essential-designs-techniques-and-creative-applications
[MAGGIE-WAVES]: https://www.maggieframes.com/pt/blogs/embroidery-blogs/mastering-embroidery-waves-techniques-designs-inspirations
[ZDIG-PETS]: https://zdigitizing.com/guide-to-creating-custom-pet-embroidery-designs/
[DZI-PETS]: https://www.dzinsights.com/blog/the-ultimate-guide-to-digitizing-pet-embroidery-designs
[DIGIBUDDY-DOG]: https://digitizingbuddy.com/how-to-digitize-a-dog-design-for-embroidery/
[ABSDIG-DOG]: https://www.absolutedigitizing.com/digitize-dog-embroidery-designs/
[NNT-FEATHER]: https://www.needlenthread.com/?p=30849
[NNT-BEAK]: https://www.needlenthread.com/?p=9706
[NNT-PETAL]: https://www.needlenthread.com/?p=64630
[SHW-BEAK]: https://www.shinyhappyworld.com/2011/03/embroidery-how-to-satin-stitch-points.html
[CF-EAGLE]: https://images.creativefabrica.com/pdf/2025/06/17/product_124295572/Patriotic-Eagle-Sewing-information-124295572.pdf
[ECHIDNA-DRAGON]: https://www.echidnasewing.com.au/year-of-the-dragon
[UT-SWORD]: https://urbanthreads.com/products/mighty-and-strong-sword-freestanding
[OESD-SOCCER]: https://oesd.com/content/PDF/12572.pdf
[JENS-CREST]: https://jensoriginalsembroiderydesigns.yolasite.com/coats-of-arms-p3.php
