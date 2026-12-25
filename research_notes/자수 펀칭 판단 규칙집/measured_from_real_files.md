# Measured from real files: how people actually digitize (실제 파일에서 잰 수치)

Scope: numbers measured directly from hand-made embroidery design files, to replace rules of thumb with distributions. Nothing here is taken from a tutorial.

**Evidence tags**
- **[V]** = measured by me from files on disk, with the script named. Every [V] number can be regenerated.
- **[?]** = my inference or interpretation of the measurements.

**Read this first: what the corpus is and is not.**
- The large sample is the Ink/Stitch font library: 150 font folders, 99 with satin columns, about 70,000 satin columns. It is community work by experienced Ink/Stitch users, not commercial studio work. No file with object-level data from a commercial studio (Wilcom EMB, Pulse PXF) was available.
- 29 of the 83 analysed fonts carry traces of Ink/Stitch's "Auto-Route Satin Columns" tool (element ids starting `autosatin`). That tool cuts columns where another column touches them, re-orders them and adds the running-stitch connectors itself. In those fonts the cuts, the order and the connectors are partly machine-made. Section B.6 splits the results by this trace; where the two groups differ, the group without traces (39 fonts) is the better estimate of what a person does by hand. Absence of the ids does not prove the tool was never used.
- Fonts are lettering. For non-lettering shapes the sample is 106 tutorial, sample and event designs from the Ink/Stitch website plus 5 designs from 2 GitHub repositories. Many of those are parameter demonstrations, so their parameter values are less trustworthy than the font values.
- Commercial stitch files: only 3 stock designs. Treat section G as anecdote.

---

## 0. Method

### 0.1 Sources

| # | Source | Path on disk | What was read |
|---|---|---|---|
| 1 | Ink/Stitch fonts, repo `inkstitch/embroidery-fonts`, commit `c3de16e` | `/home/user/inkstitch/embroidery-fonts/src/` | 150 font folders, one glyph file per font (`ltr.svg` or `→.svg`), `font.json` |
| 2 | Ink/Stitch website, repo `inkstitch/inkstitch`, branch `gh-pages`, commit `5b8a889` | `/tmp/claude-0/s/364799766322/scratchpad/ghp/site/` | 155 SVGs with `inkstitch:` attributes, 1 machine file |
| 3 | `kantoniak/supercon-x-bandana` (`31ca225`), `kantoniak/ba-dum-tshirt` (`c40b5ea`) | `/home/user/kantoniak/…` | 5 Ink/Stitch SVGs |
| 4 | Machine files already on disk from earlier sessions | `/tmp/claude-0/s/364799766322/scratchpad/src/`, `…/scratchpad/repos/` | 22 `.dst` files |

The local checkout `/home/user/inkstitch/inkstitch/fonts/` was empty: the fonts are a git submodule that had not been fetched. I cloned the submodule's repository to a separate directory and did not touch the checkout.

Two further repositories were cloned and held nothing measurable: `c3d2/embroidery-patterns` (README and licence only) and `wholder/stitchview` (no design files). That used the allowance of 5 extra repositories.

No design file was copied into this project. Only measurements are recorded here.

### 0.2 Scripts

All in `/tmp/claude-0/s/364799766322/scratchpad/measure/`, run with `python3 -I`. The scratchpad can be cleared by a reboot; copy the folder if the scripts are to be kept.

| Script | Role | Output |
|---|---|---|
| `satinlib.py` | SVG reader: units, transforms, parameter attributes, rail and rung detection, width sampling | (library) |
| `junction.py` | Column-end versus column analysis | (library) |
| `extract_fonts.py`, `extract_fonts_cols.py` | Per-font extraction | `out/fonts/*.json` (150 fonts, 0 errors) |
| `analyze_fonts.py` | Sections A–E | `out/fonts_report.txt` |
| `autoroute_split.py` | Split by auto-route traces | `out/autoroute_report.txt` |
| `extract_samples.py`, `analyze_samples.py` | Designs: satins, junctions, fills, overlaps | `out/samples.json`, `out/samples_report.txt` (164 files, 0 errors) |
| `measure_machine.py` | Stitch files | `out/machine.json` |

Libraries: lxml, numpy, shapely 2.2.0, pyembroidery 1.5.1.

### 0.3 Definitions

- **Units.** SVG user units are converted with the document's `width`/`viewBox` and every ancestor `transform`, then px to mm at 25.4/96. All font numbers are at the font's design size (scale 1). Fonts may be scaled within `min_scale`–`max_scale` from `font.json`.
- **Satin column.** A path with `inkstitch:satin_column` true and at least two subpaths. Rails are picked the way Ink/Stitch picks them (`lib/elements/satin_column/satin_column.py`, `rail_indices`); the remaining subpaths are rungs. No satin in the fonts is made from a plain wide stroke (0 found).
- **Width.** Distance between the rails, sampled about every 0.25 mm along the column, with points on the two rails matched between consecutive rungs. "Column width" is the median of those samples unless stated.
- **Sewing order.** Document order. Only `medium_font` and `small_font` set `auto_satin`, which re-orders at lettering time; they are excluded from order statistics.
- **Column end meeting another column.** For each end: cap midpoint, outward direction, cap width.
  - *Butt join*: two ends share the same cap corners (tolerance max(0.15 mm, 0.2 × cap width)).
  - Otherwise *depth* = length of the column's own centre line that lies inside the other column's polygon. Negative depth = a gap, measured forward along the end's direction (looked for up to 1.2 mm).
  - *T* = the end meets the side of the other column. *L* = it meets the other column's end zone, turning at least 30°. *I* = collinear splice (turn under 30°).
  - *Effective overlap* = drawn depth + the other column's pull compensation (mm plus % of its width, per side). Pull compensation widens the through stroke, so it adds to the overlap.
- **Font-balanced.** Median of per-font medians, or mean of per-font shares, so that a few large decorative fonts do not dominate. Pooled numbers are given beside them.
- **Twins.** 14 fonts are a second copy of another font's geometry with parameters re-tuned for a smaller size (`amitaclo_small`, `caffeine_tiny`, …). They are dropped from geometry sections and used as a natural experiment in E.5.
- **Excluded from geometry.** `pixel10` (each pixel is its own square satin, 9,333 columns) and `braille` (dots).
- **Machine files.** See G.1 for how a trim is counted.

### 0.4 Corpus counts [V]

| Item | n |
|---|---|
| Font folders read | 150 |
| Fonts with at least one satin column | 99 |
| After removing 14 twins, `pixel10`, `braille` | 83 |
| Of those, with columns in ASCII glyphs | 79 |
| Satin columns in ASCII glyphs (geometry sections) | 28,226 |
| Satin columns in ASCII glyphs including twins (parameter section) | 37,072 in 95 fonts |
| All objects in all glyphs: satin / running stitch / fill | 70,376 / 76,834 / 11,414 |
| Website and GitHub SVGs read; unique with stitched objects | 164; 140 |
| "Design set" (everything except documentation illustrations) | 106 files |
| Satin columns in the design set that are not lettering | 1,862 in 77 files |
| Machine files | 23 (3 stock commercial, 6 Ink/Stitch output, 14 other tool output) |

---

## A. Satin columns

Source: fonts, ASCII glyphs, twins removed. Script `analyze_fonts.py`, section A. [V]

### A.1 Width and length

| Quantity | n | min | p5 | p25 | median | p75 | p95 | max |
|---|---|---|---|---|---|---|---|---|
| Column width (median along column), mm | 28,226 | 0.20 | 1.20 | 2.08 | **2.69** | 3.55 | 4.76 | 89.16 |
| Widest point of column, mm | 28,226 | 0.25 | 1.44 | 2.66 | 3.22 | 4.53 | 6.17 | 97.67 |
| Narrowest point of column, mm | 28,226 | 0.00 | 0.00 | 0.11 | 0.84 | 2.12 | 3.84 | 89.16 |
| Per-font median width, mm | 79 fonts | | 1.29 | | **2.70** | | 5.00 | |
| Column length, mm | 28,226 | | 2.11 | | **9.56** | | 72.07 | |
| Length / width | 28,226 | | | | 3.75 | | | |

- Width relative to letter height: per-font median 0.101 of the font size (79 fonts). [V]
- Share of columns whose median width is under 1 mm: 2.3%. [V]
- Share whose narrowest point is under 0.5 mm: 39.2%; under 1 mm: 53.4%. Tapered and pointed ends are normal: 46.3% of columns have an end cap narrower than 30% of the column's median width. [V]
- Share whose widest point exceeds 5 mm: 20.0%; exceeds 7 mm: 3.1% (871 columns); exceeds 10 mm: 1.2%. [V]
- Share shorter than 1 mm: 1.4%. [V]

Scale changes the sewn width. A font drawn at 2.7 mm and allowed down to scale 0.5 sews at 1.35 mm. E.5 gives the sewn-width ranges for 13 font pairs.

**Designs (not lettering)**, `analyze_samples.py`: 1,862 columns in 77 files. Width median 1.90 mm (p5 0.66, p25 1.07, p75 2.53, p95 5.08). Per-file median width: 2.04 mm (43 files with at least 3 columns). 22.0% of columns have a median width under 1 mm; widest point over 7 mm in 4.1%, over 10 mm in 2.3%. Length median 6.52 mm. One file (`peace_dove.svg`, 578 columns) is 31% of this sample. [V]

### A.2 Rungs and nodes

| Quantity | n | value |
|---|---|---|
| Columns with 0 rungs (node pairs act as rungs) | 28,226 | 17.3% |
| … of which the two rails have equal node counts | | 97.2% |
| Columns with exactly 1 rung | | 13,907 (49%) |
| Columns with exactly 3 rungs | | 6,209 (22%) |
| Rung spacing along the column, columns with rungs | | median **4.09 mm** (p25 2.45, p75 7.55) |
| Rungs per mm | | median 0.150 |
| Nodes per rail | | median 3 (p75 6, p95 15) |
| Node spacing along rail | | median 3.00 mm |

### A.3 Rungs versus curvature

Total turning = sum of absolute direction changes of the centre line.

| Total turning of the column | n | median rungs | median rung spacing, mm | median rungs per 90° of turning |
|---|---|---|---|---|
| 0–5° | 5,010 | 1 | 2.63 | – |
| 5–20° | 3,337 | 1 | 2.65 | – |
| 20–45° | 3,884 | 1 | 3.32 | 3.93 |
| 45–90° | 3,164 | 1 | 4.29 | 1.59 |
| 90–180° | 3,303 | 3 | 5.82 | 1.57 |
| 180–360° | 2,807 | 3 | 6.23 | 1.28 |
| over 360° | 1,847 | 7 | 7.27 | 1.06 |

- Rank correlation of rung count with total turning: 0.63; with length: 0.61. [V]
- Least-squares fit: rungs ≈ 0.93 + 0.42 × (turning / 90°) + 0.45 × (length / 10 mm). [V]
- Reading: people add roughly one to one and a half rungs per quarter turn, and about one rung per 20 mm of straight length. Straight columns carry one rung, which is only there to mark the stitch direction. [?]

Designs: 1,238 columns with rungs, rung spacing median 2.34 mm; 90–180° of turning has median 3 rungs, 180–360° has 4, over 360° has 10 (n = 174, 212, 99). [V]

---

## B. How shapes with junctions are cut

Source: fonts. `analyze_fonts.py` section B, `autoroute_split.py`. 5,476 ASCII glyphs; 16,469 column ends that meet another column (71 fonts): 5,817 T, 8,963 L, 1,689 I; plus 8,066 butt joins (66 fonts). [V]

### B.1 Columns per glyph

Plain fonts only (median of at most 8 columns per letter or digit, fewer than 10% of glyphs with fills, at least 20 glyphs). Split by auto-route trace because the tool cuts columns. Median [p25–p75]. [V] `out/autoroute_report.txt`

| Glyph | Fonts without auto-route ids | Columns | Fonts with auto-route ids on ≥50% | Columns |
|---|---|---|---|---|
| T | 23 | **3** [2–3] | 22 | 4 [4–6] |
| E | 23 | **4** [3–5] | 22 | 5 [3–8] |
| F | 23 | **3** [3–4] | 22 | 7 [4–8] |
| H | 23 | **4** [3–5] | 22 | 7 [5–11] |
| K | 23 | **4** [3–5] | 22 | 6 [6–12] |
| M | 23 | **4** [4–5] | 22 | 6 [5–8] |
| N | 23 | **3** [3–4] | 22 | 5 [4–8] |
| R | 23 | **4** [3–5] | 22 | 6 [4–7] |
| Y | 23 | **2** [2–3] | 22 | 4 [3–9] |
| X | 23 | **4** [3–4] | 22 | 6 [5–11] |
| A | 23 | **4** [3–4] | 22 | 6 [4–8] |
| t | 20 | **3** [3–4] | 20 | 5 [5–5] |
| f | 20 | **3** [3–4] | 20 | 5 [5–6] |
| k | 20 | **3** [3–4] | 20 | 6 [5–6] |
| y | 20 | **2** [2–4] | 20 | 3 [3–4] |
| + | 20 | **3** [3–3] | 12 | 5 [4–5] |
| # | 18 | **8** [8–9] | 2 | 12 [12–13] |
| & | 21 | **3** [3–4] | 20 | 5 [5–6] |
| L | 23 | 2 [2–3] | 22 | 4 [2–6] |
| V | 23 | 2 [2–2] | 22 | 4 [3–6] |
| W | 23 | 4 [4–5] | 22 | 6 [5–10] |
| Z | 23 | 3 [2–4] | 22 | 4 [4–5] |
| O | 23 | 1 [1–1] | 22 | 2 [2–2] |
| S | 23 | 1 [1–2] | 22 | 2 [2–4] |
| B | 23 | 3 [3–4] | 22 | 5 [4–6] |
| o / s | 20 | 1 / 1 | 20 | 2 / 2 |
| b / d / g / a | 20 | 2 each | 20 | 4 / 3 / 4 / 3 |
| e / i | 20 | 2 / 2 | 20 | 2 / 3 |

Reading of the hand column (left) [?]:
- T = 3: one more column than the two strokes. I did not check whether the third is a serif or a split stem. A two-column T is at p25.
- H = 4, E = 4, F = 3, A = 4, K = 4, X = 4, + = 3, # = 8: the count is close to "one column per straight stroke, plus one where a stroke is interrupted by a crossing". X = 4 and + = 3 mean a crossing is built as one through stroke plus two halves, or as four arms; it is not two full columns laid across each other.
- V = 2, L = 2, Y = 2, N = 3, M = 4, W = 4: one column per straight stroke. Sharp corners are cut (see C).
- O = 1, S = 1: a closed or smoothly curved shape stays in one column.

**How the letter O is closed** (56 plain fonts): one column in 24 fonts, of which 19 have rails closed on themselves and the start-to-end centre distance is 0.00 mm at the median; two columns in 20; three or more in 12. The auto-route tool accounts for most of the two-column cases (see table). [V]

### B.2 T junctions: an end meets the side of another column

n = 5,817 ends in 68 fonts. [V]

| How the end is drawn | Pooled | Font-balanced mean |
|---|---|---|
| Stops at the other column's edge (within ±0.05 mm) | 35.3% | **48.8%** |
| Goes inside | 39.3% | 28.0% |
| Stops short (gap) | 23.6% | 20.8% |
| Reaches or passes the far edge | 1.7% | 2.4% |

| Quantity | n | p25 | median | p75 | p95 |
|---|---|---|---|---|---|
| Drawn depth, pooled, mm | 5,817 | −0.04 | 0.01 | 0.22 | 1.44 |
| Per-font median drawn depth, mm | 64 fonts | | **0.00** | 0.03 | 0.47 |
| Pull compensation of the other column, mm | 5,817 | | 0.20 | | |
| **Effective overlap**, pooled, mm | 5,817 | 0.14 | 0.31 | 0.53 | |
| **Effective overlap, per-font median**, mm | 64 fonts | 0.13 | **0.20** | 0.32 | 0.67 |
| … as a share of the other column's width | 64 fonts | 4.3% | **8.5%** | 14.3% | |
| Drawn depth, only ends that overlap (> 0.05 mm) | 2,386 | 0.15 | 0.31 | 0.64 | |
| … as a share of the other column's width | 2,386 | | 0.10 | | |
| Angle between the two columns | 5,817 | | 67.6° | | |

- Effective overlap ≤ 0 (the two columns do not meet even after pull compensation): 16.1% font-balanced. At least 0.2 mm: 55.6%. At least 0.5 mm: 19.1%. At least 1.0 mm: 6.7%. [V]
- **The dominant practice is to draw the end exactly on the other column's edge and let pull compensation make the overlap.** The overlap that results is about 0.2 mm. [V for the numbers, ? for the reading]

**Font style, fonts with at least 8 T ends (60 fonts)** [V]

| Style (by per-font median drawn depth) | Fonts |
|---|---|
| Butt: end on the edge | 41 |
| Shallow overlap, under 25% of the other width | 11 |
| Gap | 4 |
| Medium overlap, 25–60% (`geneva_rounded` 0.45 mm = 30%; `geneva_simple` 0.46 mm = 31%) | 2 |
| Deep (`emilio_20_applique`, `kum_tsoan_AGS`; layered designs, not junctions) | 2 |

**Depth versus width of the through stroke**, ends that overlap [V]

| Other column width | Median depth, mm | As share of width |
|---|---|---|
| 0–1 mm | 0.15 | 18% |
| 1–1.5 mm | 0.35 | 25% |
| 1.5–2 mm | 0.39 | 24% |
| 2–3 mm | 0.27 | 11% |
| 3–4 mm | 0.32 | 9% |
| 4–6 mm | 0.26 | 5% |
| over 6 mm | 0.87 | 10% |

The depth stays near 0.3 mm whatever the width. It is an absolute distance, not a fraction of the stroke. [V]

**Depth versus angle**, ends that overlap [V]: 0–30° 0.57 mm; 30–60° 0.38 mm; 60–80° 0.24 mm; 80–90° 0.26 mm. Oblique joins get about twice the overlap of square ones.

**Designs (not lettering)**: 549 T ends in 36 files. Inside 61.6%, at the edge 15.8%, short 19.1%. Drawn depth median 0.46 mm (p25 0.00, p75 0.98) = 23% of the other width; effective overlap median 0.67 mm; per-file median drawn depth 0.64 mm (25 files, p25 0.08, p75 1.48). Overlapping ends only (n = 357): 0.80 mm, 48% of the other width. Designs overlap more than fonts do. [V]

### B.3 Which piece is sewn first

| Sample | n | Ending column sewn before the through column |
|---|---|---|
| Fonts, T ends, pooled | 5,817 | 82.6% |
| Fonts, T ends, mean of per-font shares | fonts ≥ 8 ends | **76.0%**; median font 80% (interquartile 69–88%) |
| Fonts, T ends that overlap | 2,386 | 88.3% |
| Fonts without auto-route ids, T ends that overlap | 1,477 | 90% |
| Fonts with auto-route ids, T ends that overlap | 153 | 81% |
| Designs, T ends | 549 | 78.9% |
| Fonts, L ends (corner joins) | 8,963 | 48.5% — no preference |
| Designs, L ends | 327 | 49.2% |

The branch is sewn first and the through stroke is laid over its end. This holds in fonts and designs, with and without auto-route traces. At corner joins there is no order preference. [V]

### B.4 L joins (corner between two column ends) and I joins (splices)

| | n | At edge | Inside | Gap | Effective overlap, per-font median |
|---|---|---|---|---|---|
| L, fonts | 8,963 in 70 fonts | 53.3% | 24.6% | 19.8% | 0.20 mm (p25 0.10, p75 0.30) = 6.6% of width |
| I, fonts | 1,689 in 60 fonts | 40.8% | 20.6% | 38.6% | 0.15 mm |

(Shares are font-balanced.) L ends that overlap, n = 771: median 0.42 mm, 18% of the width. I ends that overlap, n = 291: median 0.15 mm. [V]

Butt joins (8,066): the two pieces continue straight (turn under 15°) in 56.1%; form a corner (30° or more) in 40.9%. Butt joins are mostly a product of the auto-route tool: 7 per 100 columns in fonts without its ids, 53 per 100 in fonts with them. [V]

### B.5 Crossings

Two full columns crossing each other away from both their ends, at 30° or more: 127 cases in 11 fonts (median angle 60°), out of 28,226 columns. Full columns almost never cross. Example of the usual construction: `geneva_simple` X is one through stroke plus two halves; the halves go 0.69–0.75 mm into it (42–46% of its width) and are sewn first. [V]

### B.6 Split by auto-route trace

`autoroute_split.py`. 83 fonts: 39 with no `autosatin` ids, 15 with some (under 50% of elements), 29 with ids on 50% or more. [V]

| Group | Fonts | T ends | At edge | Inside | Short | Median drawn depth | Ending column first (mean of per-font shares) | Butt joins per 100 columns | Connectors ≥ 90% under a later satin |
|---|---|---|---|---|---|---|---|---|---|
| No auto-route ids | 39 | 3,450 | 33% | 44% | 23% | 0.01 mm | 75% (24 fonts) | 7 | 91% (n = 10,414) |
| Some ids | 15 | 1,351 | 29% | 46% | 26% | 0.04 mm | 86% (13 fonts) | 36 | 43% (n = 7,545) |
| Ids on ≥ 50% | 29 | 1,016 | 53% | 26% | 22% | 0.00 mm | 73% (23 fonts) | 53 | 80% (n = 9,543) |

T ends that overlap, by group: no ids, n = 1,477, depth median 0.26 mm (p25 0.14, p75 0.52), 9% of the other width; ids on ≥ 50%, n = 153, 0.19 mm, 8%; some ids, n = 608, 0.36 mm, 11%. [V]

The depth and order results are the same in both groups. The column counts and butt joins are not; use the left column of B.1.

### B.7 Differences between font authors

The files do not record who digitized a font. `LICENSE` files credit typeface designers. The table groups fonts by tags in folder names; that these tags identify the digitizer is my assumption. **[?] for the grouping, [V] for the numbers.**

| Tag | Fonts with T ends | T ends | Median drawn depth | Median effective overlap | Ending column first | Modal pull comp | Modal zigzag spacing | ≥ 70° corners kept in one column |
|---|---|---|---|---|---|---|---|---|
| AGS | 4 | 208 | 0.00 | 0.20 | 56% | 0.2 | 0.3 | 15% (68/458) |
| KOR | 5 | 118 | 0.00 | 0.26 | 75% | 0.3 | unset | 21% (82/384) |
| marif | 3 | 137 | 0.00 | 0.20 | 75% | 0.1 | 0.3 | 2% (2/108) |
| FI | 2 | 32 | 0.00 | 0.30 | 84% | 0.3 | 0.3 | 0% (0/129) |
| clo | 2 | 79 | −0.02 | 0.18 | 87% | 0.2 | 0.3 | 1% (1/76) |
| emilio_20* | 6 | 131 | 0.00 | 0.10 | 54% | 0.3 | 0.3 | 9% (172/1,918) |
| barstitch* | 2 | 107 | 0.00 | 0.30 | 70% | 0.3 | unset | 38% (54/144) |
| geneva* | 2 | 161 | **0.46** | **0.66** | 94% | 0.2 | unset | 14% (14/97) |
| magnolia* | 2 | 34 | 0.00 | 0.30 | 82% | 0.0 | unset | 2% (12/636) |

Authors agree on drawing to the edge (8 of 9 tags have a median drawn depth of 0.00 ± 0.02 mm). They differ in pull compensation (0.0 to 0.3 mm), which is what sets the real overlap, and in sewing order (54% to 94% branch first). One author (`geneva*`) draws a 0.46 mm overlap instead. [V]

---

## C. Corners inside a single column

Source: fonts, 27,603 open columns and 12,507 corner joins between columns. `analyze_fonts.py` section C. [V]

Turning inside one column: the largest turn of the centre line within one stroke width has median 13.8°, p75 38.3°, p95 93.6°. A sharp node corner present on both rails: p95 65.6°.

Corner joins between two columns: turn angle median 90° (p25 90°, p75 127.9°).

**Keep or split, by turn angle** (turn angle: 0° is straight, 180° is a full reversal)

| Turn at the corner | Kept inside one column | Split into two columns | Share kept (sharp node corner on both rails) | Share kept (centre-line turn within one width) |
|---|---|---|---|---|
| 20–45° | 1,229 | 455 | 73% | 92% |
| 45–70° | 1,091 | 475 | 70% | 85% |
| 70–100° | 772 | 7,113 | **10%** | 23% |
| 100–135° | 430 | 2,292 | 16% | 31% |
| 135–180° | 51 | 2,043 | **2%** | 4% |

- The change happens between 70° and the right angle. Below about 70° of turn the corner stays in the column in 70–90% of cases; from 70° up it is cut in about 85–98% of cases. [V]
- Per font (70 fonts with at least 10 corners of 70° or more): median share kept 0.05; 35 fonts always split (5% or less kept); 5 fonts mostly keep (80% or more). It is a house style, not a per-corner choice. [V]
- A smooth curve is different from a corner: columns with more than 360° of total turning exist in number (1,847), all kept as one column. [V]

---

## D. Stroke order and connection

Source: fonts. `analyze_fonts.py` section D. [V]

### D.1 Order versus position

2,878 glyphs with at least 3 columns, no fills, `auto_satin` off.

| Quantity | Value |
|---|---|
| Rank correlation of sewing order with x: median | 0.53 |
| Glyphs sewn left to right (correlation > 0.3) | **73.0%** |
| Glyphs sewn right to left | 12.6% |
| Rank correlation with y: median | 0.37 |
| Top to bottom / bottom to top | 52.6% / 18.1% |
| First column is the leftmost | 53.5% |
| Last column is the rightmost | 40.6% |
| Longest column sewn first / last | 27.1% / 22.3% (no preference) |
| Fonts: left to right / right to left / mixed | 52 / 1 / 9 of 62 |

Lettering is sewn in reading direction so that the last column of a glyph ends near the next glyph. [V for the numbers, ? for the reason]

### D.2 Running-stitch connectors

- 81.1% of glyphs with satin (4,413 of 5,444) contain at least one running-stitch path. Fonts with none: `colorful`, `cooper_marif`, `neon`. [V]
- 27,638 connector paths; 96.2% drawn dashed (Ink/Stitch's marker for running stitch). [V]
- Length: median **5.31 mm** (p25 2.43, p75 18.71, p95 60.43). [V]
- At least 90% of the connector's length lies under a satin sewn later: 73.9%. At least 90% lies inside some satin: 79.2%. Less than half inside any satin: 14.2%. [V]
- In fonts without auto-route ids, 91% of connectors are at least 90% hidden under a later satin (n = 10,414). [V]
- Written parameters: `running_stitch_length_mm` 2.0 or 2 (7,831 paths), 2.5 (4,785), 2.1 (4,640), 4.0 (1,753); tolerance 0.2; `min_stitch_length_mm` 0.5; `bean_stitch_repeats` 1 on 2,289 paths. [V]

The connector is drawn as its own path along the centre of a column that has not yet been sewn; it doubles as centre-line underlay. [?]

### D.3 Distance from one object to the next

44,921 consecutive pairs within a glyph. Distance between end caps (centre distance minus half the cap width of each satin end, floor 0), nearest pair of ends because Ink/Stitch may choose the entry point. [V]

| Pair | n | Median, mm | p75 | p95 | Share ≤ 0.3 mm | Share > 2 mm |
|---|---|---|---|---|---|---|
| Running stitch → satin | 22,129 | 0.00 | 0.00 | 3.00 | 84% | 8% |
| Satin → running stitch | 18,669 | 0.00 | 0.30 | 4.24 | 74% | 17% |
| Satin → satin, nothing between | 4,123 | 0.00 | 3.17 | 27.95 | 53% | 33% |
| All | 44,921 | 0.00 | 0.22 | 4.24 | 77% | 14.0% |

Further apart than 1 mm: 18.3%; than 3 mm: 7.3%. With the drawn end → drawn start instead of the nearest pair: median 0.00 mm, p75 1.53, p95 7.17.

Three quarters of all moves between objects are zero-length: the next object starts where the last one ended. When two satins follow each other with no connector, one third are more than 2 mm apart, which means a jump or a trim. [V]

---

## E. Parameters set by hand on satin columns

Source: fonts including twins, ASCII glyphs, 37,072 columns in 95 fonts. Width here is the column's median width at the largest allowed scale not above 1. `analyze_fonts.py` section E. [V]

### E.1 How often each parameter is written

| Parameter | Columns | Parameter | Columns |
|---|---|---|---|
| `min_stitch_length_mm` | 91.0% | `zigzag_underlay_inset_mm` | 38.3% |
| `min_jump_stitch_length_mm` | 90.4% | `center_walk_underlay` | 33.3% |
| `zigzag_underlay` | 75.6% | `contour_underlay` | 32.0% |
| `pull_compensation_mm` | 75.0% | `split_method` | 20.3% |
| `max_stitch_length_mm` | 71.2% | `short_stitch_distance_mm` | 19.6% |
| `zigzag_spacing_mm` | 57.7% | `pull_compensation_percent` | 6.3% |
| `zigzag_underlay_max_stitch_length_mm` | 54.0% | `short_stitch_inset` | 5.5% |
| `push_compensation_mm` | 1.4% (2 fonts) | `contour_underlay_inset_mm` | 5.2% |

### E.2 Values, and whether they follow column width

"Fonts" = number of fonts whose most common value is the one shown.

| Parameter (Ink/Stitch default) | Set on | Most common per-font value (fonts) | Depends on width? |
|---|---|---|---|
| `pull_compensation_mm` (0) | 27,605 cols, 85 fonts | **0.2** (32), 0.3 (17), 0.1 (10), 0.0 (7), 0.05 (6), 0.5 (4), 0.4 (3) | No: median 0.20 in every width class from under 1 mm to over 6 mm |
| `pull_compensation_percent` (0) | 1,294 cols, 10 fonts | 0 (4), 10 (2), 7, 5 | Rarely used |
| `zigzag_spacing_mm` (0.4) | 21,381 cols, 63 fonts | **0.3** (31), 0.25 (14), 0.4 (3), 0.2 (2) | Slightly: per-font mode 0.25 under 1 mm, 0.30 from 1 mm up |
| `max_stitch_length_mm` (none) | 26,389 cols, 74 fonts | **8** (27), 7 (19), 6 (15), 9 (5), 4 (3) | No: per-font mode 7 in every class up to 6 mm |
| `short_stitch_distance_mm` (0.25) | 7,283 cols, 31 fonts | 0.22 (9), 0.15 (7), 0.17 (7) | Yes: 0.15–0.17 below 2 mm, 0.22 from 2 mm up |
| `short_stitch_inset` % (15) | 1,845 cols, 14 fonts | 25 (6), 30 (3), 40 (2), 15 (2) | Yes: 30 below 1.5 mm, 25 at 1.5–4 mm, 15 above |
| `contour_underlay_inset_mm` (0.4) | 1,708 cols, 12 fonts | 0.2 (4), 0.1 (2), 0.4 (2) | Yes: 0.20 below 3 mm, 0.30–0.40 from 3 mm up |
| `zigzag_underlay_inset_mm` (half the contour inset) | 14,194 cols, 51 fonts | **0.1** (21), 0.2 (12), 0.0 (8), 0.25 (7) | Weakly: 0.10 up to 6 mm, 0.20–0.30 above |
| `zigzag_underlay_spacing_mm` (3) | 1,306 cols, 6 fonts | 3.0 (2), others 1 each | 2.0 below 2 mm, 3.0 above (few fonts) |
| `zigzag_underlay_max_stitch_length_mm` | 20,006 cols, 63 fonts | 5.0 (28), 5.8 (12), 6.0 (12) | No |
| `center_walk_underlay_stitch_length_mm` (3) | 3,704 cols, 17 fonts | **1.2** (13) | No |
| `contour_underlay_stitch_length_mm` (3) | 1,435 cols, 8 fonts | **2.0** (6) | No |
| `min_stitch_length_mm` | 33,464 cols, 82 fonts | 0.5 (65), 0.3 (13), 0.2 (3) | 0.3 is the pooled median below 1.5 mm |
| `min_jump_stitch_length_mm` | 33,498 cols, 84 fonts | **3.0** (74) | No |

`zigzag_spacing_mm` values of 1.0 and 1.5 (5,403 columns) come from fonts that use an open zigzag as a decorative effect; they are not satin density.

**Splitting wide satin.** `split_method`: staggered 6,733, default 780, simple 5. Of the 26,389 columns with a maximum stitch length, the widest point actually exceeds the limit in 3.8% (1,002). Of the 10,683 columns without a limit, 9 are wider than 7 mm. The limit is set as a safety net across the whole font; it rarely fires. [V]

### E.3 Underlay by column width

A flag counts as on only when written true. Share of columns. [V]

| Width | n cols | Fonts | None | Centre-walk only | Contour only | Zigzag only | Contour + zigzag |
|---|---|---|---|---|---|---|---|
| 0–1 mm | 1,356 | 42 | 9% | **50%** | 25% | 16% | 0% |
| 1–1.5 mm | 3,901 | 69 | 26% | **37%** | 12% | 24% | 0% |
| 1.5–2 mm | 4,278 | 74 | 7% | 21% | 14% | **58%** | 0% |
| 2–3 mm | 11,020 | 81 | 26% | 4% | 10% | **59%** | 1% |
| 3–4 mm | 6,051 | 70 | 12% | 2% | 12% | **67%** | 7% |
| 4–6 mm | 9,949 | 58 | 26% | 0% | 5% | **68%** | 1% |
| over 6 mm | 517 | 28 | 14% | 1% | 1% | **83%** | 2% |

Counting fonts by their most common choice in each width class: zigzag only wins from 1 mm up (27 of 53 fonts at 1–1.5 mm; 42 of 71 at 2–3 mm; 31 of 43 at 4–6 mm). Below 1 mm it is 13 zigzag, 11 centre-walk, 4 contour, 3 none (31 fonts). Centre-walk plus zigzag, the combination many tutorials recommend for wide satin, is used on under 1% of columns in every class. [V]

Part of the centre-walk role is played by the separate running-stitch connector (D.2), which the flags above do not see. [?]

Designs (1,862 columns): the same shape. Under 1 mm: centre-walk only 65%. 1.5–3 mm: zigzag only 46–50%, contour only 19–34%. 3–4 mm: zigzag 52%, contour + zigzag 25%. [V]

### E.4 Locks and ties

`ties`: 3 = neither (12,175 columns), 0 = both (5,950), 2 = after only (2,727), 1 = before only (216). `force_lock_stitches` true on 4,110. `lock_start`: half_stitch 3,468, bowtie 591. `trim_after` true on 46 columns. [V]

Most font columns switch lock stitches off because the lettering tool adds them where it places trims. [?]

### E.5 Natural experiment: the same font re-tuned for a small size

13 pairs of a base font and its small twin with identical geometry. [V]

| Base (scale range) | Twin (scale range) | Sewn width base, mm | Sewn width twin, mm | Pull comp | Zigzag spacing | Underlay | Short-stitch distance |
|---|---|---|---|---|---|---|---|
| amitaclo (0.8–1.6) | amitaclo_small (0.2–0.55) | 2.22–4.44 | 0.55–1.53 | 0.2 → 0.05 | 0.3 → 0.25 | zigzag → centre | unset → 0.15 |
| apex_simple_AGS (0.75–1.3) | …_small_AGS (0.2–0.35) | 1.87–3.24 | 0.50–0.87 | 0.2 → 0.2 | 0.3 → 0.2 | zigzag → contour | unset → 0.1 |
| auberge_marif (0.6–1.4) | auberge_small (0.2–0.55) | 2.03–4.74 | 0.68–1.86 | 0.1 → 0.02 | 0.3 → 0.25 | zigzag → centre | unset → 0.17 |
| bathaus_FI (0.8–1.5) | bathaus_FI_Small (0.15–0.3) | 3.01–5.65 | 0.56–1.13 | 0.3 → 0.05 | 0.3 → 0.25 | zigzag → centre | 0.22 → 0.15 |
| caffeine_KOR (0.8–2.0) | caffeine_tiny (0.25–0.55) | 1.98–4.94 | 0.62–1.36 | 0.3 → 0.05 | unset → 0.25 | zigzag → none | unset → 0.17 |
| chicken_little (0.5–2.0) | …_small (0.25–0.45) | 1.11–4.46 | 0.56–1.00 | 0.3 → 0.1 | unset → 0.25 | zigzag → centre | unset → 0.15 |
| computer (0.5–1.5) | computer_small (0.2–0.3) | 2.02–6.06 | 0.81–1.21 | 0.2 → 10% | unset → 0.25 | zigzag → centre | unset → 0.17 |
| emilio_20_simple (0.5–1.4) | …_small (0.15–0.4) | 2.38–6.67 | 0.71–1.91 | 0.1 → 0 | 0.3 → 0.25 | zigzag → centre | unset → 0.15 |
| excalibur_KOR (0.5–1.4) | excalibur_small (0.25–0.5) | 1.29–3.60 | 0.64–1.29 | 0.3 → 0.05 | unset → 0.25 | zigzag → centre | unset → 0.15 |
| magnolia_KOR (0.8–1.2) | magnolia_small (0.25–0.5) | 1.94–2.91 | 0.61–1.21 | 0.3 → 0.05 | unset → 0.25 | zigzag → centre | unset → 0.17 |
| pacificlo (0.8–1.4) | pacificlo_tiny (0.25–0.55) | 1.86–3.26 | 0.58–1.28 | 0.2 → 0.05 | 0.3 → 0.25 | zigzag → centre | 0.2 → 0.17 |
| roaring_twenties_KOR (0.7–1.5) | …_small (0.35–0.7) | 2.96–6.35 | 1.48–2.96 | 0.3 → unset | unset → 0.25 | zigzag → centre | unset → 0.15 |
| venezia (0.7–1.8) | venezia_small (0.35–0.7) | 1.24–3.20 | 0.62–1.24 | 0.2 → 0.2 | unset → 0.25 | contour → none | unset → 0.15 |

This is the clearest evidence in the corpus of deliberate, width-dependent choices. When the sewn width falls from about 2–5 mm to about 0.6–1.5 mm, the same authors:
- cut pull compensation: 11 of 13 pairs lower it (6 to exactly 0.05 mm; the others to 0.02, 0, 0.1, 10% of width, or unset) and 2 keep 0.2;
- tighten zigzag spacing to 0.25 mm (12 of 13);
- replace zigzag underlay with a centre walk (10 of 13) or with none (2);
- set the short-stitch distance to 0.15–0.17 mm (12 of 13).

The pooled table in E.2 shows no width dependence for pull compensation because each font uses one value for all its columns; the dependence appears between size classes of font, not within a font. [V for the numbers, ? for the reading]

The smallest sewn column width that authors allow: the twins' lower bounds run from 0.50 to 0.81 mm (12 of 13 pairs), with one at 1.48 mm. [V]

---

## F. Designs with fills

Source: design set, `analyze_samples.py` section F. Fills under 10 mm² are excluded (four files hold about 70,000 cross-stitch cells and tiles). 606 fills of at least 10 mm² in 56 files; 591 carry at least one Ink/Stitch parameter; 201 in 32 files are directional fills (automatic or tatami). [V]

Size of the directional fills: area median 122 mm² (p25 36, p75 460); thickness (twice the largest inscribed radius) median 7.15 mm (p5 1.41, p25 3.28).

### F.1 Fill angle

- Angle written explicitly on 137 of 201 (68.2%). [V]
- Values, binned to 15°: 0° 23, 30° 24, 45° 23, 105° 21, 135° 15, 150° 7, 90° 6, others 18. Exactly 0°: 15.3%. Exactly 45° or 135°: 24.8%. Exactly 90°: 4.4%. [V]

**Angle relative to the long axis of the shape** (shapes with elongation of at least 1.5; 0° = stitches run along the shape, 90° = across it) [V]

| Sample | n | Along (0–30°) | Diagonal (30–60°) | Across (60–90°) | Median |
|---|---|---|---|---|---|
| Angle set by hand | 67 fills, 14 files | 37.3% | **44.8%** | 17.9% | 43° |
| Angle left at the default | 34 | 38.2% | 2.9% | 58.8% | 90° |
| Angle set by hand, elongation ≥ 3 | 22 | 3 | **12** | 7 | |

Per-file medians for hand-set angles range from 15° to 90°, with 45° ± 15° in 9 of 14 files.

People who set the angle mostly choose a diagonal to the shape. Neither "along the long axis" nor "across the shape" is the common choice. The sample is small (67 fills, 14 files). [V for the numbers]

### F.2 Do neighbouring fills get different angles?

130 pairs of directional fills closer than 0.5 mm or overlapping, in 13 files. [V]

| Subset | n | Angles differ by ≥ 10° | Median difference |
|---|---|---|---|
| All | 130 | 63.1% | |
| **Same colour** | 74 | **86.5%** | 45° |
| Different colour | 56 | 32.1% | 0° |
| Both angles set by hand | 90 | 67.8% | 43° |

File-balanced: mean 50% over 13 files; all neighbours differ in 3 files, none differ in 5.

Neighbouring fills of the same colour are given different angles, typically 45° apart, because the angle is the only thing separating them. Fills of different colours often share an angle. The files where none differ are colour-blend demonstrations, where a shared angle is the point. [V for the numbers, ? for the reasons]

### F.3 Fill parameters written

Counts are fills of at least 10 mm² carrying the parameter. [V]

| Parameter (default) | n, files | Values |
|---|---|---|
| `row_spacing_mm` (0.25) | 175, 32 files | 0.7 (41), 0.5 (23), 0.8 (21), 0.6 (9), 1.0 (8), 0.25 (8), 0.4 (8) |
| `max_stitch_length_mm` (3.0) | 176, 34 files | 3.0 (91), 4.0 (42), 2.8 (18), 5.0 (6), 2.0 (6) |
| `running_stitch_length_mm` (2.5), travel inside the fill | 113, 19 files | 1.5 (78), 3.0 (18), 4.0 (9) |
| `expand_mm` (0) | 295, 9 files | 0.1 (286) — nearly all from one cross-stitch file |
| `staggers` (4) | 44, 7 files | 1 (28), 2 (8) |
| `fill_underlay` flag | 591 | unset 435 (default is on), false 137, true 19 |
| `fill_underlay_angle` | 36, 10 files | 45 (10), 60 (6), 90 (6), −45 (4), 0 (4) |
| Underlay angle minus top angle, folded to 0–90° | 38 | 90° (15), 60° (12), 45° (7), 30° (4) |
| `fill_underlay_row_spacing_mm` | 48, 13 files | 0.7 (18), 0.5 (6), 0.8 (6), 1.0 (5), 2.0 (4) |
| `fill_underlay_max_stitch_length_mm` | 21, 7 files | 3.0 (9), 3.2 (4), 4.0 (4) |
| `fill_underlay_inset_mm` (0) | 13, 6 files | 0.2 (7), 0.3 (2), 0.4 (2) |

Caution: most `row_spacing_mm` values of 0.5–0.8 come from tutorial files that show open, light or blended fills. They are not evidence that 0.7 mm is a normal density for a solid fill. `row_spacing_mm` is left unwritten (default 0.25 mm) on 416 of the 591 fills. [?]

Where the underlay angle is set, it is never parallel to the top stitching: 60–90° away in 27 of 38. [V]

### F.4 How much upper objects overlap lower ones

1,294 overlapping pairs (intersection over 0.05 mm²) in 60 files. "Stacked" = at least 90% of the upper object lies on the lower one. "Lap" = partial overlap. [V]

| Lower → upper | Pairs | Files | Stacked | Lap |
|---|---|---|---|---|
| Fill → fill | 264 | 23 | 52.3% | 47.7% |
| Fill → satin | 347 | 27 | 62.8% | 37.2% |
| Fill → stroke satin | 71 | 5 | 70.4% | 29.6% |
| Satin → fill | 30 | 7 | 0% | 100% |
| Satin → satin | 518 | 33 | 5.8% | 90.5% |

Width of the shared band for laps (twice the largest inscribed radius of the intersection):

| Pair | n | p25 | Median, mm | p75 | Per-file median |
|---|---|---|---|---|---|
| Fill beside fill, all laps | 126 | 0.00 | 0.09 | 0.75 | 0.30 (9 files) |
| Fill beside fill, band ≥ 0.1 mm only | 59 | 0.47 | **0.84** | 5.65 | 0.54 (5 files) |
| Fill under satin (satin straddles the fill edge) | 129 | 0.73 | **1.43** | 2.56 | 1.71 (13 files) |
| … band as share of the satin's width | 129 | 0.44 | 0.62 | 1.00 | |
| Satin under fill | 30 | 0.33 | 0.81 | 1.42 | 1.14 (4 files) |
| Satin under satin | 469 | 0.35 | **0.61** | 0.96 | 0.61 (25 files) |
| … band as share of the satin's width | 469 | 0.13 | 0.31 | 0.53 | |

- Of 126 fill-beside-fill laps, 53.2% are drawn edge to edge (band under 0.1 mm) and 46.8% have a real overlap. Half of the authors rely on the drawing meeting exactly. [V]
- Satin borders over a fill: in the stacked case (63% of pairs) the satin sits wholly on the fill, which means the fill was extended under the border. In the lap case the satin has a median of 18% of its area on the fill (150 pairs including stroke satins; per-file median 18%, 15 files) and the shared band is 1.4 mm (129 pairs). [V]

### F.5 Running stitches and document settings in designs

- `running_stitch_length_mm` on 1,885 paths: 2.5 (646), 1.2 (432), 1.5 (347), 2.0 (222); median 2.0. `bean_stitch_repeats` on 272: 1 (230). `repeats` on 288: 1 (141), 2 (126). Tolerance on 868: 0.2 (590). [V]
- Document-level minimum stitch length where written: 0.3 mm (67 files), 0.5 (13), 0.1 (9). Jump-collapse length: 3.0 (49 files), 11.0 (24), 10.0 (10). [V]

---

## G. Machine files

Source: `measure_machine.py`, `out/machine.json`. [V]

### G.1 How things are counted

- **Stitch**: a STITCH record as decoded by pyembroidery.
- **Colour change**: a COLOR_CHANGE or STOP record.
- **Trim**: a maximal run of non-sewing records between two stitches of the same colour that contains an explicit TRIM, or at least 3 consecutive JUMP records. DST has no trim command; machines and pyembroidery read three or more jumps in a row as a trim. A run that contains a colour change counts as a colour change only, so the thread cut at a colour change is not counted as a trim.
- **Long travel**: a non-sewing run whose net displacement is at least 3 mm.
- **Stitch length**: distance between consecutive needle points within sewing runs. DST coordinates are whole 0.1 mm.
- **Satin run** (heuristic, the file has no object types): at least 6 consecutive stitches of at least 0.8 mm, each reversing direction by more than 150°. **Satin spacing** = distance between every second needle point.

### G.2 Stock commercial designs (n = 3)

`/tmp/claude-0/s/364799766322/scratchpad/src/manthrax_dst-format/assets/Sample{2,3,5}/`. Each has a companion `.ofm` file, which marks them as stock designs from commercial software. Who digitized them is unknown.

| File | Stitches | Size, mm | Colour changes | Trims | Trims / 1,000 | Colour changes / 1,000 | Median stitch, mm | < 1 mm | < 0.5 mm | > 7 mm | Max, mm |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CAT2.dst | 12,808 | 83.7 × 63.9 | 4 | 6 | 0.47 | 0.31 | 2.21 | 4.2% | 0.8% | 0.06% | 9.48 |
| ELECTRNCSJK14.dst | 13,754 | 69.3 × 63.9 | 12 | 19 | 1.38 | 0.87 | 1.78 | 12.3% | 2.6% | 0.02% | 11.45 |
| WOLFHD7.dst | 9,114 | 47.5 × 63.9 | 4 | 5 | 0.55 | 0.44 | 1.73 | 23.8% | 8.9% | 0.01% | 9.17 |

| File | Satin share of stitches | Satin stitch length: median (p5–p95, max), mm | Satin spacing: median (p25–p75), mm | Stitches per cm² of bounding box |
|---|---|---|---|---|
| CAT2.dst | 35.3% | 2.09 (1.49–5.24, 6.80) | 0.40 (0.316–0.424) | 239.5 |
| ELECTRNCSJK14.dst | 33.1% | 1.53 (max 6.79) | 0.412 | 310.6 |
| WOLFHD7.dst | 21.3% | 1.65 (max 4.79) | 0.412 | 300.3 |

Group: trims per 1,000 stitches median **0.55** (range 0.47–1.38); colour changes per 1,000 median 0.44; long travels per 1,000 median 0.66; satin spacing 0.40–0.41 mm; no satin stitch longer than 6.8 mm; under 0.1% of all stitches longer than 7 mm.

The share of stitches under 1 mm varies from 4% to 24% between three designs. It depends on how much small lettering and tight curve the design has; a single target value is not supported by this sample. [?]

### G.3 Tool output, for comparison

| Group | n | Trims / 1,000: median (max) | Median stitch, mm | Notes |
|---|---|---|---|---|
| Ink/Stitch output | 6 | 0.31 (11.13) | 2.99 | `patch_organize.pes` (a hand-made design from the website, 4,510 stitches): 9 trims = 2.0 / 1,000, 19.5% under 1 mm, satin spacing 0.361 mm. The other 5 are test baselines from another project. |
| Other tools | 14 | 0.48 (6.73) | 3.97 | `Turner.dst` (auto-digitizer output): 38,907 stitches, 262 trims = 6.73 / 1,000, 33.8 long travels / 1,000 |

The two worst automatic outputs have 12 and 20 times the median trim rate of the stock designs (Turner 6.73, small_lettering 11.13, against 0.55). Most of the other tool outputs are simple one-shape designs with 0–2 trims per 1,000. [V]

---

## H. What could not be measured, and why

1. **Who digitized each font.** Not recorded in the files. B.7 groups by folder-name tags, which is an assumption.
2. **Commercial studio practice at object level.** No EMB, PXF or similar working file was found in public repositories. Stitch files show the result but not the objects, so junction overlap, corner handling and underlay choice cannot be read from them; satin detection in G is a heuristic.
3. **More stock stitch files.** Only 3 were on disk and the allowance of extra repositories was used up. GitHub's API refused tree listings for other repositories (HTTP 403), so repositories had to be cloned to see what they held.
4. **Hand cuts versus tool cuts, with certainty.** Auto-route leaves ids behind, but ids can be lost on copy or edit. The "no ids" group may include tool-cut fonts.
5. **Exact start and end points.** 1,968 columns set `start_at_nearest_point` and 2,087 set `end_at_nearest_point`, which lets Ink/Stitch choose. D.3 therefore uses the nearest pair of ends.
6. **Push compensation.** Written on 528 columns in 2 fonts; too few to tabulate against width.
7. **Fill density for solid fills.** The files that write `row_spacing_mm` are mostly demonstrations of open fills.
8. **Fabric.** No file records the fabric it was tuned for, so none of the values can be tied to a fabric.
9. **Whether these designs sew well.** Nothing here was stitched out. The numbers describe what experienced users do, which is not the same as what is optimal.

---

## Defaults suggested by the measurements

Each line gives the value and the statistic behind it. Values are for Ink/Stitch parameters. [V] for the statistic; choosing it as a default is my recommendation [?].

### Satin geometry

| Decision | Suggested default | Supporting measurement |
|---|---|---|
| Comfortable satin width | 2–3.5 mm | Middle half of column widths 2.08–3.55 mm, median 2.69 (n = 28,226 columns, 79 fonts) |
| Minimum sewn satin width | 0.6 mm hard floor; warn below 1.0 mm | Small-size twins allow sewn widths down to 0.50–0.81 mm (12 of 13 pairs); only 2.3% of font columns have a median width under 1 mm |
| Width at which to add a split | 7 mm (allow 6–8) | Per-font mode of `max_stitch_length_mm`: 8 (27 fonts), 7 (19), 6 (15); stock designs have no satin stitch over 6.8 mm (n = 3) |
| Split method | staggered | 6,733 of 7,518 columns that set it |
| Rungs | 1 on a straight column; add 1.5 per 90° of turning and 1 per 20 mm of length | Fit: rungs = 0.93 + 0.42 × (turn/90°) + 0.45 × (length/10 mm); rung spacing median 4.09 mm (about 23,300 columns with rungs) |
| Nodes per rail | as few as the curve allows; 3 is typical | Median 3, p75 6 (n = 56,452 rails) |

### Junctions

| Decision | Suggested default | Supporting measurement |
|---|---|---|
| Where a branch ends at a through stroke | Draw the end 0.3 mm inside the through stroke | Two routes give the same result. Fonts: end drawn on the edge (49% font-balanced, 41 of 60 fonts) plus 0.2 mm pull compensation → effective overlap per-font median 0.20 mm = 8.5% of the through-stroke width (64 fonts, 5,817 ends). Ends that are drawn inside: median 0.31 mm = 10% of width (n = 2,386). A fixed 0.3 mm covers both and does not depend on pull compensation. |
| Scale overlap with stroke width? | No. Use a fixed distance, floor 0.15 mm for strokes under 1 mm | Median depth 0.26–0.39 mm for through strokes from 1 to 6 mm wide; 0.15 mm under 1 mm |
| Oblique junction (under 30° between strokes) | 0.6 mm | Median 0.57 mm at 0–30° against 0.24–0.26 mm at 60–90° (overlapping T ends) |
| Non-lettering designs, larger shapes | 0.5–0.8 mm | Design files: drawn depth median 0.46 mm, per-file median 0.64 mm (549 ends, 25 files); overlapping only 0.80 mm |
| Scorecard: acceptable effective overlap at a T | 0.1–0.7 mm; flag ≤ 0 as a gap; flag over 1 mm | Per-font median p25 0.13, p75 0.32, p95 0.67 mm; 16% of ends have none; 6.7% exceed 1 mm |
| Sewing order at a T | Branch first, through stroke second | 76% mean of per-font shares, 88% of overlapping ends (n = 2,386); 79% in designs (n = 549) |
| Sewing order at a corner join | No rule; follow the travel path | 48.5% (n = 8,963) |
| Corner join between two columns | Ends meet at the edge; overlap comes from pull compensation, about 0.2 mm | 53% at edge; effective overlap per-font median 0.20 mm = 6.6% of width (70 fonts) |
| Crossing (X, +, #) | One through stroke plus two halves that end 0.3–0.7 mm inside it; never two full columns crossed | 127 true crossings in 28,226 columns; hand-cut X = 4 columns, + = 3, # = 8 (23, 20, 18 fonts) |
| Columns per letter | One per straight stroke: T 3, E 4, F 3, H 4, K 4, M 4, N 3, R 4, Y 2, X 4, A 4, V 2, L 2 | Medians over 23 plain fonts without auto-route ids |
| Closed round shape (O, o, 0) | One column closed on itself | O is one column in 23 hand-cut fonts at the median; 19 of 24 one-column O's are closed rails with 0.00 mm start-to-end distance |

### Corners

| Decision | Suggested default | Supporting measurement |
|---|---|---|
| Keep a corner inside the column | Turn under 70° | 70–73% kept at 20–70° (sharp node corner), 85–92% by centre-line turn |
| Split into two columns | Turn of 70° or more | 10% kept at 70–100° (772 against 7,113 splits); 2% at 135–180° (51 against 2,043) |
| Scorecard | Flag a turn over 90° inside one column | p95 of the largest turn within one stroke width is 93.6° (n = 27,603) |

### Order and travel

| Decision | Suggested default | Supporting measurement |
|---|---|---|
| Order within lettering | Left to right | 73% of glyphs, 52 of 62 fonts |
| Connection between columns | Running stitch hidden under a column sewn later | In 81% of glyphs; 91% of connectors are at least 90% hidden (fonts without auto-route ids, n = 10,414) |
| Connector stitch length | 2.0–2.5 mm | 2.0 (7,831 paths), 2.5 (4,785), 2.1 (4,640) |
| Next object starts where the last ended | Target 0 mm; scorecard: 75% or more of moves ≤ 0.3 mm | 77% of 44,921 moves are ≤ 0.3 mm; median 0.00, p75 0.22 mm |
| Jump kept without trim | Up to 3 mm | `min_jump_stitch_length_mm` = 3.0 in 74 of 84 fonts |
| Trim budget | About 0.5–1.5 per 1,000 stitches; flag above 3 | Stock designs 0.47, 0.55, 1.38 (n = 3 — weak); auto-digitizer output 6.7–11 |

### Parameters

| Parameter | Normal size (sewn width ≥ 1.5 mm) | Small (sewn width under about 1.5 mm) | Supporting measurement |
|---|---|---|---|
| `pull_compensation_mm` | **0.2** (range 0.1–0.3) | **0.05** | Modal value in 32 of 85 fonts, 0.3 in 17, 0.1 in 10; 11 of 13 twins lower it, 6 of them to exactly 0.05 |
| `zigzag_spacing_mm` | **0.3** | **0.25** | Mode in 31 of 63 fonts against 14 for 0.25; 12 of 13 twins use 0.25; stock stitch files measure 0.40–0.41 mm (n = 3), so 0.4 is defensible for commercial-style density |
| Underlay | zigzag only | centre-walk only under 1.5 mm; none or centre-walk under 0.7 mm | Zigzag only on 58–83% of columns from 1.5 mm up; centre-walk only on 50% under 1 mm; 10 of 13 twins switch zigzag → centre |
| Contour underlay added | from 3 mm, optional | – | Contour + zigzag 7% at 3–4 mm in fonts, 25% in designs |
| `zigzag_underlay_inset_mm` | 0.1 | – | Mode in 21 of 51 fonts |
| `contour_underlay_inset_mm` | 0.2 below 3 mm; 0.3–0.4 above | 0.2 | 12 fonts |
| `center_walk_underlay_stitch_length_mm` | – | 1.2 | 13 of 17 fonts |
| `contour_underlay_stitch_length_mm` | 2.0 | 2.0 | 6 of 8 fonts |
| `zigzag_underlay_max_stitch_length_mm` | 5.0 | – | 28 of 63 fonts |
| `max_stitch_length_mm` | 7 | 7 | See above |
| `short_stitch_distance_mm` | 0.22 | 0.15–0.17 | 0.22 from 2 mm up; 12 of 13 twins set 0.15–0.17 |
| `short_stitch_inset` | 15–25% | 30% | 30 below 1.5 mm, 25 at 1.5–4 mm, 15 above (14 fonts) |
| `min_stitch_length_mm` | 0.5 | 0.3 | 65 of 82 fonts; 0.3 is the pooled median below 1.5 mm |
| `push_compensation_mm` | leave at 0 | 0 | Written in 2 of 95 fonts |

### Fills

| Decision | Suggested default | Supporting measurement |
|---|---|---|
| Fill angle for an elongated shape | About 45° to the shape's long axis | Hand-set angles: 45% diagonal, 37% along, 18% across; median 43° (67 fills, 14 files — small) |
| Neighbouring fills of the same colour | Different angles, 45° apart | 86.5% differ by at least 10°, median difference 45° (74 pairs) |
| Neighbouring fills of different colours | Angle may be shared | 32% differ (56 pairs) |
| Underlay angle | 60–90° from the top stitching | 27 of 38 fills that set it |
| Fill under a satin border | Extend the fill to the border's centre line or beyond; scorecard: shared band at least 0.7 mm | 63% of fill → satin pairs have the satin wholly on the fill; laps have a 1.43 mm band (p25 0.73; 129 pairs, 13 files) |
| Fill beside fill | 0.5–0.8 mm overlap where the edge is not covered by a border | Laps with a real band: median 0.84 mm, per-file median 0.54 (59 pairs, 5 files — small); but 53% of pairs are drawn edge to edge |
| Satin beside or over satin (non-lettering) | 0.6 mm | Band median 0.61 mm, per-file median 0.61 (469 pairs, 25 files) |
| Fill travel stitch length | 1.5 mm where set | 78 of 113 |

### Where the measurements contradict common advice

- "Overlap satin pieces by 1–2 mm": not in these files. The effective overlap at letter junctions is 0.2–0.3 mm; in larger designs 0.5–0.8 mm. Over 1 mm occurs at 6.7% of font junctions. [V]
- "Overlap should be a fraction of stroke width": the measured overlap does not scale with width (B.2). [V]
- "Wide satin needs centre-walk plus zigzag (or edge-run plus zigzag) underlay": under 1% of columns use centre-walk plus zigzag; contour plus zigzag reaches 7% (fonts) to 25% (designs) at 3–4 mm. Zigzag alone is the norm from 1.5 mm up. The separate running-stitch connector may be doing the centre-walk's job. [V, with ? for the last sentence]
- "Increase pull compensation for narrow columns": the same authors reduce it, to 0.05 mm, when a font is re-tuned for small sizes (E.5). [V]
