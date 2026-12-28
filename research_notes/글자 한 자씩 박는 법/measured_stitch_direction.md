# How the stitches of a letter lie across its strokes - measured

Measured 2026-12-28 with our own scripts, no outside reading. Material: the satin letters of 18 hand-punched typefaces that come with Ink/Stitch (1,140 letters; for the
places with bends 282 letters: S s C G J a e 2 3 5 6 8 g 9 c u, 47,000 places). They are community fonts, punched by hand; nobody vouches that they are professional work.
Heights brought to one size (16 mm). "Width" = twice the distance from the middle of a stitch to the nearest edge of the letter.

## What was wrong with our letters
In a bold S the stitches of the spine ran from the left bow to the right bow: square to both edges they touch, and still lying ALONG the spine, up to three widths long.
The pairing of the two edges asked only for squareness at both ends. That is the root; the choice between ready-made layouts did not cure it.

## Stitch length against stroke width (1,140 letters)
| | 50 % of letters | 75 % | 90 % | 95 % | 99 % |
|---|---|---|---|---|---|
| share of the stitching longer than 1.3 widths, whole letter | 0 | 0.007 | 0.105 | 0.18 | 0.33 |
| the same without the ends of strokes (serifs, flared ends) | 0 | 0 | 0.002 | 0.04 | 0.23 |

The ends have to be left out: at a serif a stitch is as long as the serif is wide and still goes across the stroke.
S: the 95th percentile of length / width is 1.07 in the middle typeface.

## Slant and turning in bends (282 letters)
| | 50 % | 75 % | 90 % | 95 % | 99 % |
|---|---|---|---|---|---|
| hand-punched: degrees off the square to the two edges | 7 | 15 | 26 | 35 | 52 |
| ours before | 5 | 13 | 28 | 40 | 81 |
| ours after (first price list, too square) | 2 | 5 | 14 | 30 | 80 |
| ours after (the price list in use) | 3 | 7 | 16 | 25 | 55 |

- Beyond 45 degrees: hand 2.1 % of the places, beyond 60 degrees 0.3 % (ours before: 1.8 %, now 0.8 %).
- The inner edge goes on less than 0.3 of what the outer edge does in 3 % of the places (ours now 4 %), less than 0.15 never (ours now 1 %).
- So hand punchers lean stitches up to about 25 degrees to spread a turn, and hardly ever let the needle stand still on the inner side.

## Strokes covered twice (1,140 letters)
Share of a letter that two or more columns cover: 0.5 % in the middle, 3.6 % in the 90th, 5.6 % in the 95th, 9.3 % in the 99th of a hundred letters.
Strokes meet; they do not run on inside each other.

## What the program does with it
- `lettering/ownrails.pair`: a stitch pays for leaning (nearly nothing up to 25 degrees, much from 45), for being longer than the stroke is wide (not at the ends of strokes),
  for standing still on the inner side and for leaving the ink; the turning is spread over as much of the stroke as makes the whole cheapest.
- `lettering/sew.lay`: if more than 3 % of the stitching still lies along a stroke, the other layouts of the letter are built too and the best sewn one is taken.

## Letter bench after it (990 letters of 37 typefaces that were built by both versions, 20 mm high)
Holes in 66 letters instead of 63 (71.5 mm2 instead of 63.7), 983 letters built instead of 980, seconds per letter nearly the same (1.4 instead of 1.05 in the mean).
The number of holes did not get better: the gain is in the direction of the stitches. A letter with a hole is sewn another way by the engine (its general stroke reader).
