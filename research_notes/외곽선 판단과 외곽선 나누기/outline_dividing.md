# Dividing a drawn outline network into satin columns: measured in real files, compared with what teachers say, and turned into a tested cutting rule

State: 2026-12-27. Adds to `research_notes/자수 펀칭 판단 규칙집/` (`illustration_outline_satin.md`, `complex_satin_handling.md`, `nonletter_satin_splitting.md`, `measured_from_real_files.md`), `research_notes/사틴 쪼개기 재설계/practitioner_gaps.md` and `research_notes/외곽선을 두르는 상황 조사/`; what stands there is only named here ("older note"). "Our rule" is `/home/user/woong/reports/외곽선 규칙.md`.

**Short answer.** A drawn outline is not sewn as one line. In 33 measured designs it is a set of pieces, roughly as many as there are junctions (files that look like catalogue designs, called "trade" below: median 25 pieces, the longest holds 15 % of the length). Seven of ten cuts lie at junctions, two at corners, one on a smooth stretch. At a junction of three lines one line runs through and the third ends under it. Which one? Four teachers give the same rule in words: *the part that lies in front keeps its whole contour and is sewn last; the lines of the parts behind end under it.* Read from the picture, this rule named the right line at 283 of 327 junctions (87 %; trade files 78 of 85, 92 %; the test was not blind, see question 3). Pure geometry ("the straightest continuation") reaches 74 % on the same junctions and 64 % in the trade files. Silhouette, line width, length, the sewing order of the fills and one fixed layer order for the whole picture are no guides. **The silhouette is cut at its notches:** it runs through in 51 of 62 junctions where it is smooth, but only in 16 of 90 where it bends by 20° or more.

**The cutting rule in one view** (details, basis and test under question 11)

| # | Rule | Basis |
|---|---|---|
| 1 | Draw every line once. Never outline each area separately | taught + measured |
| 2 | Three lines meet: exactly one runs through, the third ends there | measured (81 %) |
| 3 | The one that runs through is the contour of the part in front | taught by four; reading test 87 % |
| 4 | Depth not readable: the two arms that go on most straight. Lead under 20°: treat as unknown, ask | measured (77 %; under 20° only 54 %) |
| 5 | Four or more lines meet: still only one pair runs through | measured (50 of 70) |
| 6 | The ending line goes under the running one, to about its middle, and is sewn before it | taught + measured (90 %) |
| 7 | Corner turning up to about 105° (included angle 75° or more): stay in one column. Sharper: cut | measured, few sharp cases |
| 8 | No cut because of length. No cut for a width change below about 1.7 to 1 | measured |
| 9 | Closed line: one column, seam at a corner; without a corner, nearest to the next piece or where a later piece covers it | measured + taught |
| 10 | Order: parts behind first, front last, region by region, each piece starting where the last one ended | taught + measured |

**Our rule against these findings (my reading)**

| Line in our rule | Finding | Question |
|---|---|---|
| "실루엣은 자르지 않는다" (the silhouette is not cut) | contradicted: one uncut silhouette in 1 of 29 designs, median 7 pieces. It is cut at notches where a part in front begins | 1, 3 |
| "안쪽 선이 실루엣 밑에서 끝난다" (an inner line ends under the silhouette) | true only where the silhouette is smooth. At a notch it is the other way round: the front contour goes inwards and the rear silhouette ends under it | 3 |
| "앞에 있는 물건의 외곽선이 맨 위에서 닫힌다" (the front outline closes on top) | confirmed, and it does more than set the order: it decides where to cut | 3, 10 |
| "되도록 한 줄로" (as one line where possible) | refined: many pieces, but one thread. 90 % of the steps from one outline piece to the next have no trim | 9 |
| corner treatment by angle | fits: up to about 75° included angle the corner stays inside one object; the cut comes below that | 6 |
| areas first, outline last | confirmed: median 1 % of the stitches follow the outline (trade files) | 9 |

**Material.** 33 designs, 659 satin columns, 15.6 m of line, three groups kept apart:

| Group | Designs | Source and licence |
|---|---|---|
| **trade** (8 stitch files that look like catalogue designs; authors unknown, the label is mine) | cat2, mouse, wolfhd | `CAT2.dst`, `ELECTRNCSJK14.dst`, `WOLFHD7.dst` in [manthrax/dst-format](https://github.com/manthrax/dst-format), no licence shown |
| | ursula | `UrsulaOne.PES` in [narrrl/stitch-peek-rs](https://github.com/narrrl/stitch-peek-rs), MIT for the code |
| | elephant | `elephafr5a.hus` in [SavioMacedo.MaoDesign.EmbroideryFormat](https://github.com/SavioMacedo/SavioMacedo.MaoDesign.EmbroideryFormat), MIT for the code |
| | firedept | `SYM0040.DST` in [dukescript/jstitch](https://github.com/dukescript/jstitch), no licence file |
| | valhat, teacup | `Valentine Hat.pes`, `tea_cup.pes` in [w4g3n3r/embroidr](https://github.com/w4g3n3r/embroidr), no licence file |
| **community** (5 stitch files by hobby and club makers) | rose | [hakasec/libembroidery-rs](https://github.com/hakasec/libembroidery-rs), MIT |
| | shamrock | [Embroidermodder](https://github.com/Embroidermodder/Embroidermodder), zlib |
| | hydrated | [DasUnicorn/embroidery](https://github.com/DasUnicorn/embroidery), CC BY-NC-SA 4.0 |
| | powerplant | [connorlowe90/Embroidery-files](https://github.com/connorlowe90/Embroidery-files), MIT |
| | sequoia | [Sequoia-Fabrica/Embroidery](https://github.com/Sequoia-Fabrica/Embroidery), no licence file |
| **inkstitch** (20 editable hobby files) | bialetti, hobel, otter, sandfang, shrimp, strauss, teebeutel, wolf, wurm, chicken, dackel, kaffee, weinglas, cowboys | [OttiKarotti/Stitch](https://github.com/OttiKarotti/Stitch), no licence shown |
| | trotro, kube | [BarthV/my-inkstitch](https://github.com/BarthV/my-inkstitch), no licence shown |
| | cable, luckycat, bigcat, applique | samples of the [Ink/Stitch website](https://inkstitch.org), licence not checked |

Files were only measured, nothing is passed on. A licence of a code repository does not prove that the design inside may be used. Hobby and community files show habit, not professional quality; the trade group is the closest to professional work, but it is small. Looked at and left out: creeper (only closed zigzag frames around eyes and mouth) and inkscape (two single long lines), because neither has a network of lines.

**Method and its limits.** The union of the satin shapes of a design is drawn as a bitmap and thinned to a centre-line network (nodes, arms, local width); the real columns are laid back on it. "Runs through" = one column covers two arms of a node. A pointed corner with a stub shorter than 1.8 line widths counts as a corner, not as a junction. In stitch files a column is an *unbroken zigzag*: two objects sewn without interruption look like one piece, so "kept in one column" can be too high there; in Ink/Stitch files the objects are exact. "Turn" = change of direction (0° = straight on); included angle = 180° minus turn. w = line width.

**Where each number comes from.** All scripts are mine, in `/tmp/claude-0/s/364799766322/scratchpad/outline_judge/divide/scripts/`, results in `../out/`. Command: `cd` there, `ulimit -v 3500000; python3 -I -B scripts/NAME.py`. Tags below: [final §1–5] = `final.py` → `final.txt` · [smooth] = `smooth.py` · [notch] = `silnotch.py` · [eye] = `eyeview.py` (draws the test pictures), `eyecheck.py` · [layer] = `facerank.py` · [fillorder] = `fillorder.py` · [learn] = `learn.py` · [direction] = `direction.py` · [order] = `order.py` · [travel] = `travel.py` · [widthjump] = `widthjump.py` · [loops] = `loops3.py`, printed by `loops3rep.py` → `loops3.txt` · [loops-svg] = `loops2.py A` → `loops2A.txt` · [freeloops] = `freeloops.py` · [seam] = `seamhide.py` · [own] = `ownarea.py` · [colour] = `colourcut.py` · [rule] = `rule.py` · [rule2] = `rule2.py` · [rule3] = `rule3.py`. The network itself: `netlib.py`, `trace.py all`, `nodekind.py`, `designs.py` (which objects count as outline, chosen by looking at each design).

**How quotes were read.** **[page]** the page itself; **[captions]** automatic video captions, picture NOT seen, punctuation partly the machine's; **[excerpt]** search result only; **[older note]** quoted from an earlier note. Translations are mine.

## 1. How many satin objects make up an outline network, how long are they, and is the silhouette one object?

### Takeaway
A cartoon outline is a few dozen pieces, about one per junction, and no piece dominates. The silhouette is practically never one object: usually about seven pieces, the longest covering a third to a half of it.

### Cited Findings

| Median per design [final §1] | trade (8) | community (5) | inkstitch (20) | all (33) |
|---|---|---|---|---|
| pieces in the outline | 25 | 26 | 10 | 13 |
| share of the length in the longest piece | 15 % | 15 % | 38 % | 24 % |
| length of a piece | 17 mm (7.8 w) | 21 mm (9.8 w) | 21 mm (16.1 w) | 20 mm (13.2 w) |
| pieces in the silhouette (designs with at least 30 mm of it) | 7 | 6 | 7 | 7 |
| share of the silhouette in its longest piece | 36 % | 41 % | 48 % | 46 % |

- Silhouette in **one** piece: 1 of 29 designs (wolf, a hobby file). In 2–4 pieces: 10, in 5–9: 10, in 10 or more: 8. Trade: none in one piece, 3 / 3 / 2 [final §1].
- The trade files one by one [final §1; trims of the whole design from [order]]:

| Design | Line width | Pieces / junctions | Longest piece | Silhouette: pieces, longest |
|---|---|---|---|---|
| cat2 (cartoon cat) | 1.96 mm | 33 / 32 | 161 mm, 24 % | 6, 70 % |
| mouse (mouse at a computer) | 1.42 mm | 33 / 26 | 75 mm, 13 % | 10, 27 % |
| wolfhd (wolf head) | 1.62 mm | 30 / 9 | 29 mm, 8 % | 8, 26 % |
| ursula (figure with hair spikes) | 1.72 mm | 74 / 40 | 59 mm, 6 % | 10, 17 % |
| elephant | 3.0 mm | 9 / 10 | 249 mm, 35 % | 4, 46 % |
| firedept (emblem) | 2.57 mm | 20 / 0 | 56 mm, 14 % | 9, 22 % |
| valhat (hat with flowers) | 2.46 mm | 14 / 18 | 148 mm, 25 % | 2, 79 % |
| teacup | 3.5 mm | 9 / 4 | 130 mm, 17 % | 2, 67 % |

- No length limit is visible. The longest uncut pieces are 256, 249, 218, 207, 199, 185, 169 and 161 mm [final §1].
- Teachers say the same: "I've had to make maybe five six different shapes that I need to define the corners of" (outline of a banner that was one shape in the artwork) — [Campbell, Ep. 63, 16:29](https://www.youtube.com/watch?v=MbGkPnRC5e8&t=989s) [captions]; "Just because we have a connected area of color, it's not the same shape … this line here is made up of three different objects" — [Campbell, Ep. 156](https://www.youtube.com/watch?v=iHgUC08_Its) [older note]; "Don't try to digitize the entire outline in one continuous loop" — [Hooping Station on Forte PD](https://hoopingstation.com/blogs/articles/forte-pd-satin-outlines-that-actually-sew-clean-wireframe-control-bezier-corners-pull-compensation-and-pathing-without-trims) [older note, retailer].

### Inferences
- The number of pieces follows from the junctions, not from the length. Where there are few junctions (elephant) a single column runs 249 mm; where there are many (ursula) the pieces are short.
- "Silhouette in one piece" is not a quality mark. Trying to force it means ignoring which part lies in front.

### Gaps
- Eight trade files are few, their authors and age are unknown, and none of them is an editable object file. Professionally made free samples could not be added: the 63 free packs of Embrilliance that I opened hold only its own `.be` format, which the open reader cannot read, or no design file at all, and the BERNINA download pages are blocked by this session's network settings.

## 2. Where exactly do the pieces end?

### Takeaway
At junctions (69 % of the cuts), then at corners (21 %), rarely on a smooth line (10 %). A cut on a smooth line usually has a visible reason, such as a jump in width.

### Cited Findings

| Real cuts, free line tips left out [final §2] | n | junction | corner | smooth line |
|---|---|---|---|---|
| trade | 313 | 67 % | 24 % | 8 % |
| community | 263 | 72 % | 20 % | 8 % |
| inkstitch | 484 | 68 % | 19 % | 13 % |
| all | 1060 | 69 % | 21 % | 10 % |
| mean of the designs (each counted once) | 30 designs | 60 % | 27 % | 13 % |

- Together with the free tips there are 1269 piece ends: 731 at junctions, 220 at corners, 209 free tips, 109 on smooth lines; 42 more, on tiny caps, could not be placed [final §2].
- The 109 ends on smooth lines [smooth]: 34 are a line simply cut in two (about 17 places), 29 lie where the width jumps by 1.35 to 1 or more, 28 belong to small closed loops made of two halves (almost all by one hobby author), 12 run on beside or under another column, 2 are seams of closed columns, 4 other. In the trade files the 26 ends are 11 width jumps, 10 simple cuts and 5 beside another column.
- **Another colour begins:** in three networks the outline itself has two or three thread colours (valhat, teacup, hydrated). There the line changes its colour only at junctions (21 ends: valhat 17, teacup 4), never at a corner and never on a smooth line [colour]. The other 30 networks have one colour, in the stitch files because I picked the outline by its colour.

### Inferences
- A program that never cuts on a smooth line misses about one real cut in ten, and most of those without harm.

### Gaps
- Whether a line is cut where the *area beside it* changes was not counted as a class of its own. The contacts with areas of the line's own colour are under question 8. The colour count rests on three designs.

## 3. At a junction, which line runs through and which one stops?

### Takeaway
The contour of the part that lies in front runs through, even if it bends sharply there; the line of the part behind stops. If the depth cannot be read, the straightest continuation is the best geometric guess, right in three of four cases. Being the silhouette, being wider or being longer is no argument.

### Cited Findings

**How many run through** [final §3]. Three lines meet at 487 nodes: one runs through at 396 (81 %), all three end at 57 (12 %), two columns share one line at 34 (7 %). Trade alone (123): 69 / 19 / 12 %. Four or more lines meet at 70 nodes: one pair runs through at 50, two pairs at 14, none at 6.

**Which one: single criteria, 396 nodes, chance 33 %** [final §3]

| Criterion | all | trade | inkstitch | community |
|---|---|---|---|---|
| the straightest pair of arms | **77 %** (306/396) | 64 % (54/85) | 82 % (175/214) | 79 % (77/97) |
| the two arms on the silhouette (where exactly two are) | 44 % (67/152) | 35 % (7/20) | 38 % (36/95) | 65 % (24/37) |
| the two widest arms | 39 % (119/303) | 36 % | 38 % | 45 % |
| the two longest arms | 30 % (120/396) | 29 % | 31 % | 29 % |

- When two criteria disagree, straightness wins: against the silhouette 54 to 5, against width 126 to 20, against length 215 to 29 [final §3].
- Straightness is safe only with a clear lead over the second-best pair: lead under 10° 51 %, 10–20° 56 %, 20–40° 76 %, 40–60° 81 %, over 60° 87 %. 67 of 396 nodes (17 %) have a lead under 20° [final §3].
- The running line often bends at the junction: median 21°, a quarter of them more than 41°, a tenth more than 68° [final §3].

**The silhouette: smooth or notched** [notch], 152 nodes with exactly two arms on the silhouette

| The silhouette bends at the junction by | it runs through |
|---|---|
| under 20° | 51 of 62 (82 %) |
| 20–45° | 8 of 28 |
| 45–75° | 5 of 27 |
| over 75° | 3 of 35 |

Together 16 of 90 (18 %) from 20° up. The trade files have only 20 such nodes (1 of 3 under 20°, 6 of 17 above).

**The rule the teachers give**, in four lessons and three languages (a fifth teacher, in Spanish, works in the same order without naming the reason): the part in front keeps its contour; see the quotes under question 10 ([KiteBordados](https://www.youtube.com/watch?v=clu8AycDkDo&t=506s), [Campbell](https://www.youtube.com/watch?v=MbGkPnRC5e8&t=2826s), [Şenyer Nakış](https://www.youtube.com/watch?v=425vSjKj3us&t=1399s), [Embroidery Legacy](https://www.youtube.com/watch?v=WvaXuvqbifg&t=957s)) [captions].

**Test of that rule on the real files** [eye]. The outline of each design was drawn in grey, fills pale, junctions numbered, the three arms in three colours, the real cuts not shown. The judge (the AI model writing this note, not a person) named the arm that stops, following the taught rule; only then were the answers compared.

| Group | nodes | front part, read | straightest pair | nodes where they differ: read right / straight right |
|---|---|---|---|---|
| trade (7 designs) | 85 | **78 (92 %)** | 54 (64 %) | 24: 24 / 0 |
| inkstitch (8) | 187 | 169 (90 %) | 150 (80 %) | 26: 21 / 2 |
| community (2) | 55 | 36 (65 %) | 37 (67 %) | 7: 2 / 3 |
| all | 327 | **283 (87 %)** | 241 (74 %) | 57: 47 / 5 |

- Largest differences: cat2 19 of 22 against 4 (its toes are arches laid over one another like roof tiles, so the running line bends hard at every toe), trotro 5 of 7 against 1, chicken 99 of 106 against 92.
- **Not a blind test.** The judge had earlier seen small pictures with the real cuts of most of these designs. One design (rose) was left out because small gaps between its pieces gave the answer away; in other pictures such gaps may have helped too. Chicken and powerplant were therefore redrawn with smooth lines of one width. On the three never seen with cuts (bialetti, hobel, kaffee; 48 nodes) reading was right 41 times, the straightest pair 39 times: practically equal, because those drawings hold mostly plain T shapes. The 92 % for trade is therefore an upper value.
- Where reading failed: grids and buildings without depth (powerplant 34 of 46), lettering-like and doodled lines (hydrated 2 of 9), box edges in perspective (hobel 16 of 22).

**Replacements for reading the depth that do not work**
- *One fixed front-to-back order of all areas* explains 84 % of the real choices, but random choices are explained to 74 % as well; used as a rule it hits 67 % [layer]. My explanation: two parts can overlap one way at one place and the other way at the next.
- *The area whose fill is sewn last keeps its contour*: right at 67 of 247 nodes (27 %), below chance; trade 20 of 47 [fillorder].
- *A learned mix of 13 geometric features* (bend, silhouette, widths, lengths, size of the neighbouring areas and others), each design judged by a model trained on the others: 76.6 % against 77.3 % for straightness alone on the same 396 nodes; the best single addition reaches 77.6 % [learn].

**Why a T says something about depth.** At a T three areas meet, and the line that runs through is the border of exactly one of them. Vision research reads it the same way: the bar of the T belongs to the covering object, the stem to the covered one; not every T is an occlusion — [McDermott, junctions in real images](https://persci.mit.edu/pub_pdfs/junctions.pdf) [excerpt; the host is blocked from here].

### Inferences
- "Which line runs through?" and "which of the three areas keeps its contour whole?" are the same question. The second form can be put to a vision model, junction by junction, with the numbered picture that `eyeview.py` draws.
- The straightest pair is right so often because artists end the rear line on the front contour, so the front contour usually passes smoothly. It fails exactly where the front part has a strong bend: toes, ears, cheeks, feather tips, petals.
- A wrong choice still sews. It only tells the eye that the other part is in front. One teacher says so: "Ya bu aslında size kalmış bir şey. Hani bu bazen çok belli olmuyor. Bazen belli oluyor" (this is really up to you; sometimes it hardly shows, sometimes it does) — [Şenyer Nakış, 24:00](https://www.youtube.com/watch?v=425vSjKj3us&t=1440s) [captions].

### Gaps
- A blind repeat of the reading test by a person or a fresh model is missing.
- Junctions where all three lines end (19 % in trade files) follow no rule I could find. Seen there: three pieces meeting at the corner of a hat brim or cup, a tip with its own small cap piece, two pieces lapped end on end.

## 4. How does the ending line meet the running one: how deep, which is sewn first, in which direction?

### Takeaway
The ending piece is sewn first and slips under the later line by a quarter to a half of its width; teachers say "to the middle". In trade files this order holds in nine of ten cases.

### Cited Findings
- Depth, measured earlier in 549 ends: median 0.46 mm (23 % of the other line's width), and 0.80 mm (48 %) among the ends that overlap at all — `measured_from_real_files.md`, section B [older note].
- Ending piece sewn before the running one: trade 98 of 109 (90 %, at least 80 % in 6 of 7 designs), community 135 of 161 (84 %), inkstitch hobby files 122 of 241 (51 %, no habit) [final §3].
- Direction, trade: the ending piece is sewn *towards* the junction in 67 of 109 cases (61 %). The running piece is the very next one in 49 %, within the next three in 68 %. In the 11 cases where the running line came first, the other piece starts at it in 9 [direction].
- "Lo mismo, sobrepásate, al medio de preferencia. Esto está muy al ras, pásate al medio" (go past the edge, preferably to the middle; this is too flush, move it to the middle) — [Arzefera #38, 8:04](https://www.youtube.com/watch?v=_ry-tBbHl5U&t=484s) [captions].
- "parando dentro do outro contorno principal que vai ser o último" (stopping inside the other main contour, which will be the last) — [KiteBordados, 40:03](https://www.youtube.com/watch?v=clu8AycDkDo&t=2403s) [captions].
- "I wanted a little tab of stitches to go under the next run so that when they run together instead of just butting flush we have a little bit of overlap" — [Campbell, Ep. 63, 39:58](https://www.youtube.com/watch?v=MbGkPnRC5e8&t=2398s) [captions].
- "The ideal situation is where you have the acute angle column being sewn before the straight one. This allows for easy (and greater depth) or overlap"; at right angles "you only need a few stitch points of overlap" — [Embrilliance manual, Satin Column Joining](https://embrilliance.com/Help/Platform%20Mac%201170/satincolumnjoininglevel2.htm) [page; also in older notes].

### Inferences
- Setting: end the piece 0.5 w deep inside the running line, never beyond its far edge. That is the teachers' "middle" and close to the measured 48 % of overlapping ends.

### Gaps
- Sewn results were not compared; whether 0.5 w is better than 0.25 w on cloth is not shown by any source.

## 5. Closed loops: one column or several, where is the seam, how long is the lap?

### Takeaway
One column. The seam goes to a corner if the loop has one. If not, it lies near the place where the needle goes next, or where a later piece covers it; no side such as "bottom" is preferred. The ends only touch or lap by a fraction of a millimetre.

### Cited Findings
- Loops inside the 33 networks that touch no junction: 17. Two are one column, 14 are two halves (almost all by one hobby author), one star has ten pieces [freeloops]. In the wider Ink/Stitch collection 51 closed loops are one column (20 designs) against 22 made of two halves (10 designs) [loops-svg].
- Stitch files, 112 one-column loops of at least 25 mm from 67 files in 19 repositories [loops]:

| | all | trade (28 loops, 16 files, 5 repositories) | community (84 loops, 51 files) |
|---|---|---|---|
| loops with a corner turning 60° or more: seam at a corner | 49 of 62 (79 %; chance 21 %) | **16 of 17 (94 %; chance 27 %)** | 33 of 45 (73 %; chance 20 %) |
| seam within the tenth of the loop nearest to where the needle goes next (chance 10 %) | 62 % | 60 % | 62 % |
| the same for where the needle came from (chance 10 %) | 35 % | 50 % | 30 % |
| seam covered by later stitching (any place of the same loops) [seam] | 17 % (4 %) | 36 % (8 %) | 11 % (3 %) |

- Loops without a corner, side of the seam: right 20, bottom 15, left 13, top 2 [loops]. Hobby SVG files: top 21, right 12, left 11, bottom 7, simply the start point of the path, lap 0 [loops-svg].
- Lap on smooth stretches (58 loops): median −0.16 mm, that is touching within one thread spacing; the upper tenth +0.36 mm; an overlap of 0.3 mm or more in 9 [loops].
- Teachers: close a ring by going "right on top of the same points" ([Embroidery Legacy, satin lesson](https://www.youtube.com/watch?v=WH-RlNIHKOs)); start an eye ring at the closest join to the piece before ([Embroidery Legacy, anime eyes](https://www.youtube.com/watch?v=RASAxdXTlCk)); a patch border starts at bottom centre and runs 2–3 mm past its start ([Hooping Station, Chroma](https://hoopingstation.com/blogs/articles/digitize-a-clean-applique-patch-border-in-chroma-inspire-coreldraw-without-fraying-gaps-or-ugly-stops), retailer) [all older note].
- On the last, uncovered contour: "essa parte final você pode começar onde você achar melhor … não há lugar mais correto" (this final part you can start where you like, there is no more correct place) — [KiteBordados, 40:28](https://www.youtube.com/watch?v=clu8AycDkDo&t=2428s) [captions].
- For run lines and colour changes: "i tend to try and stop one color and start a new color where there's a point it just tends to be a little smoother … if you do it where there is a curve it doesn't blend as well" — [Holly Pike, 12:59](https://www.youtube.com/watch?v=fNEJxK2IZ6k&t=779s) [captions; title and date not retrieved].

### Inferences
- "Nearest to the next piece" and "at a corner" both keep the connecting stitch short and hide the knot; the bottom-centre rule belongs to patch edges only.

### Gaps
- The lap in stitch files is measured from needle points; tie-in stitches under the seam are not visible as such.

## 6. Corners: kept inside one column or cut?

### Takeaway
Most corners are not a reason to cut. Up to a turn of about 105° (included angle 75°) the column goes round; beyond that the trade files cut in 15 of 21 cases. Wide lines are cut more often than thin ones.

### Cited Findings

| Kept in one column [final §4] | all (633) | trade (169) | inkstitch (341) | community (123) |
|---|---|---|---|---|
| turn 30–60° | 237/307 (77 %) | 57/89 | 126/157 | 54/61 |
| 60–75° | 79/99 (80 %) | 21/28 | 53/63 | 5/8 |
| 75–90° | 68/75 (91 %) | 13/14 | 38/44 | 17/17 |
| 90–105° | 50/56 (89 %) | 11/14 | 35/35 | 4/7 |
| 105–120° | 24/34 (71 %) | 3/10 | 11/11 | 10/13 |
| 120–150° | 26/48 (54 %) | 2/7 | 18/27 | 6/14 |
| 150–180° | 5/9 | 1/4 | 2/2 | 2/3 |
| below 105° / from 105° | 81 % / 60 % | **70 % / 29 % (6 of 21)** | 84 % / 78 % | 86 % / 60 % |

- By line width, corners turning 60° or more, share kept: under 0.8 mm 87 of 96 (91 %), 0.8–1.3 mm 61 of 73 (84 %), 1.3–2 mm 56 of 74 (76 %), 2–3 mm 28 of 49 (57 %), over 3 mm 20 of 29 (69 %) [final §4].
- It is partly a habit of the maker: 13 designs keep all corners of 60° and more, 3 cut all, 15 are mixed [final §4].
- Fonts behave differently: there only 10 % of the 70–100° corners stay in one column — `measured_from_real_files.md`, section C [older note]. Outlines must not take over the corner rule of letters.
- Taught limits, as included angles: mitre at 60° or less (Tajima-engine manual), break under 45° (Soft Sight patent), Wilcom bands at 45° and 75° — `illustration_outline_satin.md`, `complex_satin_handling.md` [older notes].
- Tips of spikes in the ursula file: two legs and a small separate cap piece on each sharp tip (seen in the picture).

### Inferences
- The measured limit, 75° included angle, lies next to the taught limits of 60° and 75°. For lines of 2 mm and more, cutting already at a right angle is defensible.
- Mild corners (30–60°) are cut in 32 of 89 trade cases. Geometry does not explain it; probably a contour starts there or the digitizer simply ended the click sequence.

### Gaps
- Only 21 corners from 105° up in the trade files: the limit rests on few cases. An unbroken zigzag can hide two objects (see method), which makes the "kept" shares of stitch files too high rather than too low.

## 7. Line width that changes: followed by one object or cut?

### Takeaway
One object follows it. Doubling or halving within one column is normal; only a jump of about 2.5 to 1 within a short distance is cut as often as not.

### Cited Findings
- Widest to narrowest place inside one column (95th to 5th percentile): median 1.28, a quarter above 1.56, a tenth above 2.08, highest 5.8. Trade: median 1.38, 1.5 to 1 or more in 38 % of the columns, 2 to 1 or more in 15 % [final §5].
- Change along the line within three widths, share cut: 1.35–1.7 to 1: 17 of 152 (11 %); 1.7–2.5: 11 of 43 (26 %); 2.5 and more: 6 of 12 (50 %) [widthjump].
- Trade line widths: 1.42 to 3.5 mm (table under question 1).
- "there's places where like the thickness isn't uniform … it's not something I could just use a satin border to handle … we may be drawing individual segments" — [Campbell, Ep. 63, 42:07](https://www.youtube.com/watch?v=MbGkPnRC5e8&t=2527s) [captions].
- Embrilliance shows the other way: each part "is a single, center line set to Satin Border", and line styles vary the width along it — [Cozy Pumpkin](https://embrilliance.com/archives/285594) [page].

### Inferences
- Draw both edges of the line (two rails) instead of a centre line with fixed width; then no cut for width is needed below about 1.7 to 1.

### Gaps
- Only 12 jumps of 2.5 to 1 or more; the 50 % is a rough figure.

## 8. What happens where the line runs along or into an area of its own colour?

### Takeaway
The area is sewn first and the line goes on uninterrupted along or over its edge; or the line simply ends at the edge of the area, hardly going in.

### Cited Findings
- 41 contacts in few designs (most in cable, luckycat, mouse, ursula): area first in 31, line first in 10. The line ends at the area in 26, touches or runs along its edge in 13, runs over it in 2 [own].
- Depth of the ends inside the area: 0 to 0.5 mm [own].
- Trade examples: columns 2, 13, 58 and 66 of ursula and 66 of mouse run on with 19 to 35 % of their surface lying on the area; the area was sewn first each time [own].

### Inferences
- This fits step 2 of our rule (area first, outline passes over it without a break). It is weak support: five clear trade cases from two files.

### Gaps
- Too few cases to say when a digitizer lets the line end at the area and when it passes. The quotes on this point are in the older notes on dark areas.

## 9. In which order and direction are the pieces sewn, and how are they connected?

### Takeaway
All outline work comes at the end of the design, but it is not "inner lines first, silhouette last". The needle goes region by region, parts behind before parts in front, and the next piece mostly starts where the last one ended. Between outline pieces trims are rare.

### Cited Findings
- Share of the design's stitches sewn after the outline: median trade 1 %, inkstitch 0 %, community 9 % [order].
- Chance that a silhouette piece comes later than an inner piece (0.5 = no order): median trade 0.55, inkstitch 0.60, community 0.28. At least 0.8 in only 5 of 22 designs [order].
- Region by region: the way from one piece to the next is 0.33 times a random order in trade files (community 0.65, inkstitch 0.58) [order].
- Next outline piece without a trim: trade 193 of 214 steps (90 %), community 125 of 141 (89 %) [travel].
- In trade files 77 % of these steps start inside or touching the next piece at once (community 46 %) [travel].
- Hidden runs: where a real travel run was needed, 96 % of its length lies under outline satin sewn later (community files, 1.3 m of travel). In the trade files cat2 45 of 81 mm and elephant 235 of 235 mm; for mouse and ursula the number cannot be used, because other parts of the same colour lie between the lines [travel].
- Thread changes and trims: the outline takes 1 to 5 blocks of thread in seven of eight trade files (valhat 12, three colours). Trims in the whole design: 3, 5, 6, 8, 8, 20, 34, and 155 in teacup [order].
- Turning direction of long silhouette pieces: no habit. Clockwise in 15 of 36 (trade), 14 of 20 (community), 48 of 82 (inkstitch) [direction].
- Seen in the pictures: elephant: legs and tail first, then head and trunk as one 249 mm column over their ends. valhat: brim lines and petals end under a centre ring that is sewn last.

### Inferences
- The two demands, parts behind first and next piece near by, sometimes clash. Teachers then sew a short tab early (Campbell), accept a trim (Şenyer, ribbon) or accept the wrong layer (Şenyer, arm); see question 10.

### Gaps
- Real travel in trade files could not be measured cleanly; that needs files with one object list.

## 10. What do tutorials, courses and manuals say about dividing an outline?

### Takeaway
The best single lesson is KiteBordados (Embird, Portuguese): decide at every intersection, before drawing, which object keeps its contour. Campbell, Şenyer Nakış and Embroidery Legacy say the same in other words. No source gives a number for the choice, and several say that it is partly free.

### Cited Findings

**Which line runs through: the front one**
- "a decisão que você vai ter que tomar aqui é decidir qual objeto vai permanecer com o contorno" … "você terá que escolher um e tirar o contorno que está sobrepondo do outro" (the decision you have to make is which object keeps its contour; you must choose one and take away the overlapping contour of the other) — [KiteBordados, "EMBIRD – Técnica Profissional para Criar Contornos Manuais", 2023, 8:26](https://www.youtube.com/watch?v=clu8AycDkDo&t=506s) [captions].
- "o triângulo que vai permanecer o contorno … é a última camada a ser bordada"; the ones that get covered "vão ser bordada primeiro e a última que faz o fechamento desse contorno" (the triangle that keeps its contour is the last layer; the covered ones are sewn first and the last one closes the contour) — [same, 9:49](https://www.youtube.com/watch?v=clu8AycDkDo&t=589s) [captions].
- With a third object on top the decision is made again for each remaining pair: "um vai ter que permanecer o contorno … e o outro vai ter que ser retirado … a camada que vai ser construída primeiro para depois o outro bordar sobre ela e depois o último bordar sobre todos eles" (one keeps the contour, the other is taken away; that is the layer built first, then the other is sewn over it and the last one over all) — [same, 26:21](https://www.youtube.com/watch?v=clu8AycDkDo&t=1581s) [captions]. These decisions "precisam ser tomadas já antes" (must be made beforehand) — [27:00](https://www.youtube.com/watch?v=clu8AycDkDo&t=1620s).
- Peeled banana: the front layer is "a última ser bordada ela vai ser ter o seu Contorno Total não vai ter nenhuma sobreposição após este daqui" (the last to be sewn, with its whole contour, nothing laid over it afterwards); the peel comes first because both other parts cover it — [same, 31:11](https://www.youtube.com/watch?v=clu8AycDkDo&t=1871s), [33:24](https://www.youtube.com/watch?v=clu8AycDkDo&t=2004s) [captions].
- "do the thumb first because we want … the outline to be underneath the outline for the arm just like the thumb is underneath the arm … and then we can finish with this outline on top" — [Campbell, "The Takeup", Ep. 63, 2021, 47:06](https://www.youtube.com/watch?v=MbGkPnRC5e8&t=2826s) [captions].
- "outlines that would have been connected instead these are multiple objects that are separated so that I'm getting both the texture and the layering … I'm only putting in the portion of the outline I want at each time" — [same, 46:13](https://www.youtube.com/watch?v=MbGkPnRC5e8&t=2773s) [captions].
- "Bu kurdele en üstte. En üstte olduğu için ben kontürlerini de en üste … koymak istiyorum … birleşme noktalarının … daha düzgün çıkması için şu kurdelenin kenarının üstte kalmasını istiyorum" (this ribbon is on top, so I want its contours on top too; so that the joints come out cleaner I want the ribbon's edge to stay on top) — [Şenyer Nakış, Wilcom lesson 22, 2026, 23:19](https://www.youtube.com/watch?v=425vSjKj3us&t=1399s) [captions]. The other way "tamamen size kalmış" (is entirely up to you), but the teacher dislikes how it looks — [25:07](https://www.youtube.com/watch?v=425vSjKj3us&t=1507s).
- "I'm thinking of this photo in an almost 3D-ish way and this to me is like the pedal that is on top. So I don't want to be digitizing all of these shapes on top of that"; the front petal is drawn as "one full shape" at the very end — [Embroidery Legacy, flower outline, 2024, 16:10](https://www.youtube.com/watch?v=WvaXuvqbifg&t=970s) [captions].
- In passing: hair outline pieces moved to the end, "Otherwise the skin will be on top of the hair part of the outline" — [TheEmbroideryHomie, anime, 2024, 52:15](https://www.youtube.com/watch?v=ioQRlQZvTbo&t=3135s) [captions]. Small black pieces joined by runs first, then "ahora sí recién dibujas el objeto grande" (only now do you draw the big object) — [Arzefera #38, 8:18](https://www.youtube.com/watch?v=_ry-tBbHl5U&t=498s) [captions].

**One line, not two**
- Outlining every area on its own gives every shared line twice: "I'm running two satin stitches right on top of each other"; "outlines on top of outlines on top of outlines" — [Campbell, Ep. 63, 31:59](https://www.youtube.com/watch?v=MbGkPnRC5e8&t=1919s) [captions].
- The daisy, how to cut it: "a shape that is more like a crook for each one of these that repeats … let the final pedal go all the way around to the end and then we'll make one more satin Stitch that encapsulates the center portion" — [same, 37:41](https://www.youtube.com/watch?v=MbGkPnRC5e8&t=2261s) [captions].
- "if we're sharing the same line right here I'm probably going to want to stop and cut this off so that this border stops here and I don't have a doubled border" — [same, 78:56](https://www.youtube.com/watch?v=MbGkPnRC5e8&t=4736s) [captions].
- "instead of creating two steel shapes that are going to go right beside each other … I'm just overlapping this one, and then just creating one shape" (fingers) — [Embroidery Legacy, outline portraits, 2025, 6:44](https://www.youtube.com/watch?v=--9VshtAmSk&t=404s) [captions].
- No line drawn between two parts means no cut: "there's not a line between his face and his ear I'm going to go ahead and do his ear and his face just in one line" — [DesignsByLittleBee, StitchArtist, 2024, 3:00](https://www.youtube.com/watch?v=zwfIuDRhN2k&t=180s) [captions].

**Where to start, where to stop, how to connect**
- Start where the last piece ended: "esse design já que ele termina nessa ponta aqui né eu tenha que começar nessa ponta aqui porque é o mais próximo possível é o mais lógico possível" (since this piece ends at this tip I have to start at this tip, because it is the nearest and most logical) — [KiteBordados, 20:36](https://www.youtube.com/watch?v=clu8AycDkDo&t=1236s) [captions].
- Next piece = the one that touches: "The next step is to find another shape to connect it to the one that we just created"; the hand waits, because "we do have another shape that is connecting it" — [Embroidery Legacy, outline portraits, 3:12](https://www.youtube.com/watch?v=--9VshtAmSk&t=192s), [5:52](https://www.youtube.com/watch?v=--9VshtAmSk&t=352s) [captions].
- Do not lock yourself in: run stitch to the far end of a branch, satin back over it: "I can't just go down here, cuz then I'm going to lock myself out" — [Embroidery Legacy, flower, 10:49](https://www.youtube.com/watch?v=WvaXuvqbifg&t=649s) [captions].
- Travel lies on the reference line of a later contour, where it does no harm and even serves as support for the satin above it — [KiteBordados, 38:59](https://www.youtube.com/watch?v=clu8AycDkDo&t=2339s); "we could actually hide a traveling stitch underneath of our black outline" — [Brad Martin, 2016, 19:10](https://www.youtube.com/watch?v=Ni91Q9V4OaY&t=1150s) [captions]. Embrilliance shows it on an electric cord: the satin border "later in the sequence neatly conceals those traveling stitches" — [Travel, Don't Jump](https://embrilliance.com/archives/290653) [page].
- As few trims as possible: "makine minimum ip kesme yapacak şekilde çizmemiz gerekiyor" (we have to draw so that the machine cuts the thread as little as possible) — [Şenyer Nakış, 20:24](https://www.youtube.com/watch?v=425vSjKj3us&t=1224s) [captions].

**When layer and thread path clash, teachers decide case by case**
- A trim for the right layer: the ribbon edge is left to the very end although the machine has to cut the thread — [Şenyer Nakış, 27:17](https://www.youtube.com/watch?v=425vSjKj3us&t=1637s) [captions].
- The wrong layer to save a trim: the arm line should lie under another line, "ama böyle oldu yani. Mecbur artık ip kesmesin makine" (but it came out like this; it has to be, so that the machine does not cut) — [same, 45:32](https://www.youtube.com/watch?v=425vSjKj3us&t=2732s) [captions].
- A tab: a short stub of the rear line is sewn early, the front line covers it, the rest joins later: "I've done a little tab there at the wrist because I want that to look like it's underneath the line that I'm about to draw" — [Campbell, Ep. 63, 45:48](https://www.youtube.com/watch?v=MbGkPnRC5e8&t=2748s) [captions].

**The automatic way.** Beginners may draw all shapes and let the program branch them: "You can actually just simply auto branch the whole design" — [Embroidery Legacy, flower, 12:35](https://www.youtube.com/watch?v=WvaXuvqbifg&t=755s) [captions]. Branching sets order and connections; it does not know which part lies in front unless the program respects the layers — [Campbell, Ep. 63, 42:32](https://www.youtube.com/watch?v=MbGkPnRC5e8&t=2552s) [captions].

### Inferences
- The teachers' rule is about the picture, not about the line. That is why software that sees only the lines cannot follow it.
- No teacher names silhouette, width or length as a reason to let a line run through. The measurements agree.

### Gaps
- Captions read without finding a word on where to cut an outline: Spanish five more videos (among them a whole [Wilcom lesson on outlines](https://www.youtube.com/watch?v=SH7blKszQGo), which shows tools and border types only), Russian five (two on satin outlines in Wilcom; [one on Embird's automatic outliner](https://www.youtube.com/watch?v=XDiYSOy6-i8)), Portuguese, French, Japanese and Indonesian one each. Vietnamese: one web search, nothing. German: Ink/Stitch workshop slides on [basic stitch types](https://inkstitch.org/assets/files/workshops/medienzentren/202606/02-Grundsticharten/Grundsticharten.pdf) [pdf p. 12–15] only say that satin serves for borders, small areas and lettering. Hatch, Chroma and PE-Design lessons on this point: not found.
- Not readable from here: pages of embroiderylegacy.com (security check, respected), wilcom.com, edutechwiki.unige.ch (connection broken off), arbores.tech (German Ink/Stitch course script; blocked by the network settings). At the end YouTube answered with a bot check, so no further captions were fetched; a wolf mascot lesson (Lake View Digitizing) has no captions.
- All quotes come from captions; what the picture showed at that moment was not seen.

## 11. The cutting rule, and how much of the real cutting does it reproduce?

### Takeaway
With geometry alone the rule reproduces half of the real piece ends (549 of 1111, 49 %), and two thirds of the ends it makes are real (65 %). In trade files it is weaker (39 % / 64 %). Letting a viewer name the front part at each junction lifts the seven trade designs from 37 / 62 to 45 / 76, almost as far as a perfect choice of the running line could. The rest are free cuts at mild corners and on smooth lines, which digitizers place differently.

### Cited Findings

**The rule, in the order of use**

1. **Build one network of the whole line work;** each drawn line once. A line between two areas belongs to one of them. *Taught (Campbell, daisy); measured: only 7 % of the junctions have two columns on one line.*
2. **A free end is an end.** *Measured, 209 ends.*
3. **Three lines meet: one pair becomes one column, the third arm ends.** The pair is the contour of the part in front. Ask at each junction: which of the three areas lies in front, so that its edge stays whole? *Taught by four teachers; reading test 87 %, trade 92 % (upper value).*
4. **If depth is not readable, take the straightest pair.** With a lead under 20° mark the junction as uncertain. A silhouette that bends less than 20° runs through; at a sharper notch expect it to be cut. *Measured: 77 %; under 20° lead 54 %; silhouette 82 % and 18 % (mostly hobby files, only 20 such nodes in trade files).*
5. **Four or more lines: join only the best pair.** *Measured: 50 of 70; joining two pairs lowers the hit rate from 49 to 45 %.*
6. **The ending arm goes under the running line to about its middle and is sewn first,** if possible towards the junction, so that the running line can start there. *Taught ("al medio"); measured 0.80 mm or 48 % of the width where ends overlap, 90 % first, 61 % towards.*
7. **Corners:** turn below 105° stays in the column; from 105° cut, if needed with a small cap piece on the tip. Lines of 2 mm and more: cut rather earlier. *Measured; the limit rests on 21 trade corners. Close to the taught 60° and 75° included angle.*
8. **No cut for length;** none for width below 1.7 to 1 within three widths; from 2.5 to 1 cut where the edge makes a visible step. *Measured: 11 % cut below 1.7 to 1, half from 2.5 to 1 (12 cases only); "visible step" is my inference.*
9. **Closed line without a junction: one column.** Seam at the sharpest corner; otherwise at the point nearest to the next piece or under a later piece. Ends touch or lap by up to 0.3 mm (patch edge: 2–3 mm). *Measured: 94 % at a corner in trade files; patch value taught.*
10. **Area of the line's own colour:** area first, the line passes on along its edge. *Measured, few cases.*
11. **Order:** outline after all fills; parts behind before parts in front; within that region by region, next piece at the end of the last, same thread; travel under satin still to come. If the thread path would break the layers, sew a short tab early or accept one trim. *Taught and measured.*

**Test** [rule]. The network is rebuilt from the union of the satin shapes only. Rules 3–5 (in the geometric form), 7 and 9 cut it; the cuts are compared with the real ones. Unit = piece end: an arm that ends at a junction counts 1, a cut corner 2.

| Geometry only (straightest pair up to 75° bend, corners from 105°) | real ends | made by the rule | same | found | right | junctions decided as real | pieces reproduced (overlap 80 %) |
|---|---|---|---|---|---|---|---|
| trade | 336 | 205 | 132 | 39 % | 64 % | 42 % of 139 | 71 of 206 (34 %) |
| inkstitch | 516 | 407 | 271 | 53 % | 67 % | 65 % of 279 | 140 of 286 (49 %) |
| community | 259 | 235 | 146 | 56 % | 62 % | 64 % of 139 | 48 of 146 (33 %) |
| **all** | 1111 | 847 | 549 | **49 %** | **65 %** | 59 % of 557 | 259 of 638 (41 %) |

- Limits chosen on the other 32 designs each time: 49 % found, 63 % right; the corner limit 105° is chosen in 32 of 33 rounds, the bend limit 45° instead of 75° in 31 (with 45° on all files 51 / 63 %, so this limit hardly matters). The numbers are therefore not a fit to the test files [rule].
- **Missed, 562 ends:** 251 at junctions (122 of them where all lines end), 202 at corners (132 at mild corners below 60°), 79 on smooth lines, 30 in loops made of two halves. **Invented, 298 ends:** 198 at junctions (the wrong arm ends), 100 at corners [rule].
- Best and worst designs: valhat 78 / 90, rose 77 / 90, elephant 80 / 67, firedept 70 / 100, chicken 80 / 77 against cat2 17 / 30, trotro 6 / 6, cable 9 / 22 (found / right) [rule].

| Other rules on the same networks [rule] | found | right | pieces made (real 638) |
|---|---|---|---|
| cut everything at every junction and at corners from 60° | 80 % | 37 % | 1354 |
| cut everything at every junction, no corners | 66 % | 41 % | 1049 |
| straightest pair, corners from 60° | 57 % | 49 % | 806 |
| straightest pair, corners from 105° (the rule) | 49 % | 65 % | 588 |
| straightest pair, corners from 120° | 47 % | 68 % | 554 |
| straightest pair, corners never cut | 43 % | 71 % | 501 |

**With the front part read from the picture** [rule2], the 17 designs of the reading test

| | geometry only: found / right | with reading | pieces reproduced | share of the length |
|---|---|---|---|---|
| trade, 7 designs | 37 / 62 % | **45 / 76 %** | 61 → 75 of 194 | 41 → 52 % |
| hobby and community, 10 designs | 59 / 62 % | 63 / 66 % | 107 → 113 of 249 | 34 → 40 % |
| elephant | 80 / 67 % | 100 / 83 % | 3 → 7 of 9 | 57 → 92 % |
| cat2 | 17 / 30 % | 41 / 74 % | 6 → 10 of 33 | 9 → 19 % |

**What is possible at most** [rule3]. If the running line were always chosen as in the real file, the rule would find 57 % of the ends and be right in 76 % (trade 49 / 81; on the seven trade designs of the reading test 47 / 80, where reading reached 45 / 76). If every junction were decided as in the real file: 72 / 89 (trade 65 / 95). What is then still missing are the cuts at mild corners and on smooth lines.

## Strokes that wait for each other in a circle [own finding, 2026-12-27]
"The stroke that stops goes in under the other one and is sewn before it" gives every stopping end a wish about the order. In the 22 commented pictures 10 have places
where these wishes contradict each other (A under B, B under C, C under A): 46 wishes that no order can fulfil (fox 11, octopus 12, moth 7, flash_04 4, good_roll 5, radio 3,
the others 1 each). Until now the sorter broke the circle at the first stroke it met; the end that then lay on top ran half way across the other stroke (the body line of the
moth drawing across its wing outline, up to 9.8 mm² of overlap).

Rule in the engine (`punch.kept_waits`, `punch.end_over`):
1. The wishes are kept in the order of what breaking them would show: how far the stroke runs in under the other (overlap / half width). The one that costs least is given up.
2. An end that has to lie on top is cut where it would be a butt join: `end_on_top_lap_mm` 0.4 mm past the near edge of the other stroke, following that edge. It is left as it
   was if that would leave cloth bare (more than 0.1 mm²).

After it 23 wishes are given up, 18 of them cut at the edge, 5 left as they were (a pointed tip, or cloth would show). Holes: none new; trims within ±2 per picture.
Basis for the 0.4 mm: J19 (0.3 mm lap of two strokes), J20 (0.6 mm where they meet obliquely). How deep such ends go in trade files was not measured: own number.

### Inferences
- Use the front-part question as the main decision and the straightest pair as the fallback. In a program that means: draw the numbered junctions on the picture, ask a vision model per junction which part lies in front (the reading test was itself done by such a model), use the geometric choice where it is unsure, and show those places to the user.
- Do not tune towards more cuts to raise "found". A missing cut at a mild corner costs nothing, a wrong running line shows. For the client's eye the junctions matter most.
- "Found" can never reach 100 %: teachers call the choice partly free ("up to you"), and two digitizers would not cut the same drawing alike.

### Gaps
- How far two professionals agree on the same drawing was not measured (no such pair of files found), so the ceiling of any rule is unknown.
- The reading test knew that exactly one line runs through at the tested nodes. A program does not know that beforehand; at the junctions where all lines end (12 %, trade 19 %) it will let one run through.
- Nothing was sewn. The rule describes how files are built, not how the result looks on cloth.
- The numbers for depth, lap and corners come from needle points and drawn shapes, not from thread on fabric.
