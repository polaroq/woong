# How real machine files keep two parts of one thread colour apart: own measurement

State: 2026-12-28. Own work, no web source. Question: if a design shows a flower, a bird or a leaf, how does the finished stitch file separate two parts that are sewn in the SAME thread: by another thread direction, by a gap of bare cloth, or by a line of another colour?

**Marks:** [M] = measured by our program. [E] = seen by eye on enlarged pictures of the stitches. [?] = own inference.

## Material and method

- 507 different machine files (DST, PES, EXP, JEF and others) collected from public GitHub repositories; 450 could be read and measured (the rest too small, too large or damaged). They are sample and hobby files. **They are not proven professional work.**
- Every stitch is drawn 0.5 mm wide in sewing order. For every place the program knows the thread on top, its colour and its direction (mean of the neighbouring stitches).
- **Seam ("direction only"):** two neighbouring places of one colour, sewn at different times, whose threads differ by more than 8°. Nothing lies between them.
- **Gap:** a strip of bare cloth up to 1.6 mm wide between two parts of one colour.
- **Line:** a strip up to 1.6 mm wide of another colour between two parts of one colour.
- Only stretches of at least 3 mm count. All figures are weighted by length.
- Check by eye: 16 files drawn with the seams, gaps and lines marked; they lay where they should. Small false marks occur at jagged edges.

**Limits.** Differences under 8° are not counted. In the count of all files the corners of letters and frames are included. The two groups of "things with a grain" were picked by eye from contact sheets. Lines wider than 1.6 mm are not counted.

## 1. All 450 files [M]

| Kept apart by | Places | Length | Difference of thread direction at 10 / 25 / 50 / 75 / 90 % of the length | Width at 10 / 25 / 50 / 75 / 90 % |
|---|---|---|---|---|
| direction only | 4,389 | 28.0 m | 19 / 31 / 51 / 73 / 83° | – |
| gap of cloth | 1,587 | 10.2 m | 1 / 2 / 10 / 30 / 68° | 0.4 / 0.5 / 0.7 / 0.9 / 1.1 mm |
| line of another colour | 3,678 | 26.2 m | – / 0 / 4 / 30 / 54° | 0.7 / 0.7 / 0.7 / 0.9 / 1.3 mm |

- Where only the direction changes, it changes a lot: half of the length differs by more than 51°. 12 % of the length differs by less than 20°, 18 % by less than 25°, 23 % by less than 30°.
- Where a line or a gap does the work, the thread mostly runs the same way on both sides (line: under 10° for 57 % of the length).
- Files by what they use most (at least 60 mm in all): direction 97, line 78, gap 22, mixed 34, too little to tell 219.

## 2. Things with a grain (petals, leaves, feathers, mane, scales) [M, chosen by eye]

| | 16 files sewn WITHOUT lines | 13 files sewn WITH lines |
|---|---|---|
| direction only | 1,940 mm; 17 / 28 / 47 / 63 / 77° (10 / 25 / 50 / 75 / 90 %) | 611 mm |
| gap | 321 mm; 0.5 / 0.6 / 0.8 / 0.9 / 1.1 mm wide; across it 5 / 13 / 32 / 64 / 80° | little |
| line | 270 mm | 2,861 mm; 0.7 / 0.7 / 0.7 / 1.0 / 1.3 mm wide |
| thread on both sides of the line | – | the same direction (under 10°) for 87 % of the length |
| mostly sewn as | satin (about 80 % of the seams) | one flat tatami per colour area |

**There are two systems, and they are hardly ever mixed:**
1. **Line system:** one flat fill in one direction, lines on top.
2. **Grain system:** no line; every petal, feather or leaf half is its own piece (mostly satin) with its own direction. Neighbours differ by about 30 to 60°. Where two neighbours run nearly the same way, a gap of about 0.8 mm keeps them apart (39 % of the gap length lies between parts that differ by less than 20°).

Both systems in one design were found in 3 of these 29 files.

**Files without lines, one by one** (seams in mm / mean angle; gaps in mm / width)

| File | What | Seams | Gaps |
|---|---|---|---|
| rose_vine | roses in one colour | 348 / 43° | 160 / 0.8 mm |
| vinheirfree | leaves and tendrils | 235 / 58° | – |
| peacock | tail feathers | 44 / 31° | 52 / 1.0 mm, only 11° between the feathers |
| Motiv3 | ornament with leaves | 110 / 28° | – |
| KING | laurel leaves | 364 / 46° | 48 / 0.7 mm |
| Hope flower | flower, petals as satins | 114 / 39° | – |
| pineapple | leaves of the crown | 128 / 60° | – |
| wreath | needles, open long stitches | 36 / 35° | – |
| horse | mane in the body's own red | 58 / 45° | – |
| wolf | fur | 48 / 41° | – |
| cardinal | leaves beside the bird | 76 / 45° | – |

## 3. What the stitches look like [E]

- **Leaf:** two satin halves with opposite slant, the centre vein as a narrow satin on top (cardinal). Or three tatami sections with different directions, veins and contour as runs on top.
- **Petals:** each its own satin; some split lengthwise into two halves (Hope flower). Roses in one colour: satin pieces with bare cloth between them.
- **Mane:** strands in the body's own colour, only the direction shows them.
- **Fir needles, down on a bird's throat:** open single long stitches, no fill, no line.
- **Steam over a cup:** a few plain satin curls.
- **Fins and hair in cartoon style:** one tatami direction, dark lines on top.
- **Iris:** loose rows that follow the growth of the petal.

## 4. What this says about judging [?]

- If a line is dropped, the thread direction must take its place at once: a flat fill in one direction without lines does not occur among these files as a way to show petals or feathers.
- A difference of about 45° is the normal case; about 30° is the lower quarter. Under 20° the files mostly add a gap.
- If the line stays, there is no need to turn the direction from part to part: the files that sew lines do not do it.
- A gap has to be wide: the middle value is 0.7 to 0.8 mm, hardly ever under 0.4 mm. This fits the known rule that openings under 0.8 to 1 mm tend to close.
