# Rules 107–139 of the engine (120 included): what was wrong, what was measured, what is done now

[own findings, 2026-12-27 to 2026-12-28. Pictures: nine club logos, twelve badges and mascots, the older test set. "Sewn" always means the stitch file drawn on the screen: nothing here has been sewn on a machine.]

Every entry says **what was seen**, **the root**, **what the evidence is** and **what the engine does now**. "Own number" marks a number that no source gives; it was chosen by looking at our pictures and may have to change.

## 1. Letters

### 107 A letter's stitches go across the stroke
- Seen: bold letters (S, G, C) had stitches lying along the stroke.
- Evidence: 18 typefaces punched by hand (1,140 letters). Turn of a stitch away from square to the stroke, 50/75/90/95/99 % of the length: 7 / 15 / 26 / 35 / 52 degrees; over 60 degrees 0.3 %. Ours before: 5 / 13 / 28 / 40 / 81, over 60 degrees 1.8 %. The spine of the S is crossed nearly square by hand punchers (stitch 1.07 × the stroke's width; ours 1.4–1.6, up to 3).
- Root: the pairing of the two rails had no price for lying along. Now it has one, and a stitch that leaves the ink costs as well (`ownrails.pair`). Ours now: 3 / 7 / 16 / 25 / 55 degrees, over 60 degrees 0.8 %.

### 123, 124, 135 Which way a letter is taken apart
- 123: letters that touch are parted where the least ink is crossed, not straight down.
- 124: a letter that its usual strokes do not explain (a drawn, odd shape) is sewn like the rest of its word.
- 135: a letter that its usual strokes explain poorly (fit below 0.8) is built both ways, the letter maker's and the free strokes, and both are measured alike: 3 × share left bare + share beside the letter + 0.5 × share lying along + 0.5 × share covered twice above 0.04. The free way is taken if it is better by more than 0.05 (own number). Of 86 such letters in the bench the free way was better in 29, worse in 23; 18 change. Bench of 1,030 letters: Latin 366 of 368 built, Hangul 208 of 208, kana and kanji 448 of 454.

### 129–132 Small lettering
- Seen: at 4 mm height the holes of B, R, A were closed and neighbouring letters glued together.
- Roots, three together: (a) the colour reading takes a majority over 0.5 mm and closes openings of 0.3 mm before anything is judged; (b) strokes were sewn 1.1–1.3 mm wide where hand punchers sew 0.7–0.9; (c) dots of the ground's colour were sewn inside the holes.
- Evidence, small typefaces punched by hand, stroke as punched (+ pull compensation per side), mm: small_font 3.6 high 0.49 (+0.2), 4.0: 0.54, 5.0: 0.68; kalinux 3.3: 0.59 (+0.1), 4.0: 0.72, 5.0: 0.90; glacial_tiny 2.8: 0.62 (+0.02), 4.0: 0.88, 5.0: 1.10; Citizen_Body_small 3.0: 0.38 (+0.2), 4.0: 0.51, 5.0: 0.64; caffeine_tiny 4.2: 0.62 (+0.05); bathaus_FI_Small 4.5: 0.59 (+0.05); excalibur_small 4.3: 0.72 (+0.05); venezia_small 5.7: 0.60 (+0.2); amitaclo_small 4.5: 0.58 (+0.05). Openings at 4 mm: hole of A 0.40–0.65 (the smallest there is), B 0.6–0.8, D 1.05–1.85, R 0.77–1.0.
- 129: letters lower than 3.0 mm are left out, with a note to the customer (the least height any of these typefaces recommends is 2.8–3.3 mm, with 60 wt thread); below 5.0 mm a note asks for 60 wt thread and a 65/9 needle.
- 130: letters are looked at once more in the picture itself (`lettering/closer.py`), and holes that are really there are opened again.
- 131: where two strokes lie closer than 0.6 mm to each other each gives way by half of what is missing, there and on that side only; no stroke gets thinner than 0.7 mm.
- 132: the ground shows in the holes of small letters; nothing is sewn there.

### 133, 134 Where strokes meet
- Seen: the foot of a T and of an S came out as one fan; in a tiger's leg a branch's rail ran 9 mm down the neighbouring line.
- Root: a notch of the outline was given to the wrong stroke. 777 borders between strokes were looked at, 219 where "the nearest notch" and "the notch far away" differ.
- Now: a notch within 0.75 × the thinner stroke's width of the junction is the corner itself; one farther away only if everything between is outline nobody claims and the taking stroke really comes by there (1.6 × its half width). The bent side of a foot is its side, not its end. The flank of a gentle notch (25–45 degrees) goes to the stroke that goes its way.

## 2. Lines

### 111, 112 Points
- Seen: speed lines and long tapering curves ended 2–10 mm too early.
- Root: near its point a drawn line is thinner than one pixel of our reading; its colour is gone there.
- Now: every thin end (at most 0.8 mm) is followed in the picture itself, for at most 8 mm, as long as at least 0.05 mm of its colour lies across it.

### 117, 136 A line that swells
- A long line no thicker than the pen of the picture's run lines is a run line, all of it (117). That alone was wrong for lines that grow thick where they come to a bold part: the corner of a triangle, the brow of an eagle lost their thick end.
- 136: such a line is a run line only as far as it is thin (below 0.85 mm for good). The thick part is a satin that tapers down to it; the run begins 0.5 mm under the satin's end.

### 138 How narrow a satin ends
- Measured: 4,914 pointed ends of satins in 504 machine files. Length of the first three stitches at the end, 10/25/50/75/90 %:

| satin 3 mm further in | ends | mm |
|---|---|---|
| 0.9–1.5 mm | 809 | 0.30 / 0.32 / **0.45** / 0.57 / 0.67 |
| 1.5–2.5 mm | 2,037 | 0.40 / 0.45 / **0.71** / 0.81 / 0.98 |
| 2.5–4 mm | 1,444 | 0.47 / 0.70 / **1.00** / 1.31 / 1.62 |
| 4–12 mm | 624 | 0.75 / 1.03 / 1.80 / 2.42 / 3.07 |

- Our own points measured the same way (883 ends): 0.42, 0.76, 0.96, 0.98 in the middle: as in the trade.
- So a satin that goes over into a run line is sewn 0.7 mm wide at that end and has its full compensation again 2 mm further in. (The 2 mm are an own number.)

### 120 Corners of thin lines
- Seen: a small knob stood on the tip of a triangle, and the line bent just before each corner.
- Root: the middle line of a band does not run into its corner. At a corner of angle 2a and a line of width w it leaves the straight way about 1.2 w before, meets the other arm nearer to the inner corner, and sends a spur to the outer point.
- Now: the straight parts of both arms are measured from 1.2 w on and carried on until they meet; the spur is not sewn. The needle turns at w / (2 sin a) below the outer point, as it does when the line is drawn by hand.

### 137 One line, or a mark that stands on a line?
- Seen: three triangles of one logo, drawn alike, were sewn in two ways.
- Root: a dark part that meets a line on more than 1.7 × its width was taken for a mark standing on that line with its foot (a stripe on a tail). A line that comes in end on, and grows thick there, can touch the part on as much, by a tenth of a millimetre.
- Now the direction decides: only a line that runs ALONG the edge there has something standing on it. One that comes in end on is the part itself, and both are sewn as one line work.

### 118 Run lines on curves
- Measured in 266 machine files: chords on curves leave the drawn line by 0.05–0.08 mm. `run_tolerance_mm` 0.075.

## 3. Marks and dots

- 113: a small drawn dot (0.15–0.9 mm²) stays if one ring of one colour goes round it and it is as strong as a drawn thing; many more crumbs than dots mean a texture.
- 114, 115, 122, 126: the ground seen between two dark marks is no light line; a sliver along a solid dark area is that area's rim; a light mark too narrow to stay open lies on the dark.
- 121: a small dot is laid by hand (measured in 108 machine files): a few stitches across, turned, not a satin.
- 125: a dark ground that the judge named ends at a line that goes round a figure.

## 4. What must not happen without a word

- 108: nothing of a thing stays bare: what no column covers is found and filled, and noted.
- 109: covered means covered with thread of its own colour.
- 110: what lies at the rim of a round thing does not cut it either.
- 128: the last thread on a place has the colour drawn there.

## 5. Order

- 127: a dark mark waits for every colour that is tucked under it, not only for the thing it is counted to. (Half a nose was grey.)
- 139: the border of a patch is sewn last of all that comes near it (3 mm). A light in an eye, laid on top in the middle of the patch, may come after it. Before, its thread and the border's were put in once more: four of five badges need one thread change less now.

## 6. What is still open

- "What is drawn twice is divided once" (mirrored figures, a shape repeated in a ring) is **not built**. The three triangles come out alike because rules 117, 136 and 137 treat them alike, not because one is copied.
- A light contour of about 0.8 mm round a figure is sewn as a run line of three threads and looks angular where it bends.
- Where a satin goes over into a run line a step of 0.2–0.3 mm per side stays visible: three threads on one path are thinner (0.4–0.5 mm) than a drawn line of 0.65 mm.
