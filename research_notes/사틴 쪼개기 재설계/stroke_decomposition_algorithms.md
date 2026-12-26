# Splitting a filled shape into overlapping variable-width strokes — algorithms with explicit junction handling

Research note for the satin-splitting redesign. Written 26 Dec 2026.
Scope: how published methods and working code decide, at a junction, **which two arms continue as one stroke, which arm stops, how the hidden edge of the through stroke is rebuilt, how stroke ends are found, and how skeleton artifacts are repaired**.
This note does not repeat `자수 펀칭 판단 규칙집/patents_and_papers.md` §2 or `papers_computational_embroidery.md` ("earlier note" below); it adds what those left open.

**Marks.**
`[V]` = I read the primary paper/page text myself. `[V-code]` = I read the source code at the commit given. `[V-sum]` = the primary page was read through the fetch tool, which returns a machine-written digest of the page with only short verbatim quotes: numbers and quoted phrases are from the page, the surrounding wording is the digest's. `[S]` = second-hand (abstract, search-result snippet, another paper's related-work section). `[?]` = my own inference.
Nothing downloaded was executed.

## 요약 (Korean summary)

- 교차점 판단을 **뼈대(skeleton) 가지 위에서 직접** 하면 안 된다는 점이 읽은 모든 1차 자료의 공통 결론이다. 교차점 반경(그 지점 획 두께) 안의 뼈대는 버리고, 바깥에서 잰 방향·폭으로 "어느 두 가지가 한 획인가"를 정한 뒤 중심선을 다시 잇는다 (Disney 특허 US 8,766,982, Soft Sight 특허, OpenStitch 코드).
- **통과 획 선택 규칙**으로 인쇄된 수치가 있는 것은: 획 반경으로 정규화한 꺾임각 50° 초과면 연결 금지(Disney), 90° 근처(±22.5°)는 T자로 보고 연결 금지(Chan 코드), 가장 매끄러운 쌍부터 탐욕적으로 확정, 짝이 없는 가지는 "교차점 안으로 가라앉힌다"(Disney). 폭 연속성은 Soft Sight가 이름만 말하고 식은 공개하지 않았다.
- **가려진 경계 복원**: 멈추는 가지 입구 양쪽의 오목점 두 개를 잇는다. Brother 1990 특허는 "양 끝에서 외곽선 연장선과 30° 이내인 직선 중 가장 가까운 것", Ink/Stitch는 직선, makemeahanzi는 접선 방향 3차 베지어.
- **멈추는 가지**는 통과 획 안으로 겹침만큼 더 들어가서 끝난다 (OpenStitch: 양쪽 가장자리가 모두 겹침 깊이만큼 들어갈 때까지, 최대 자기 폭 + 상대 폭의 절반).
- **검증은 덮임률**: 후보 분해를 여러 개 만들고 잉크를 가장 많이 덮는 것을 고른다. 0.9 미만이면 쪼개지 않는다 (OpenStitch). Puhachov 2021 코드는 "모든 잉크 픽셀이 최소 한 획에 덮일 것"을 제약으로 둔 집합 덮개 정수계획이다.
- **외곽선과 거기서 자라난 주름의 혼동**에 대한 제안 `[?]`(내 추론, 맨 끝 "What I would build" 5·6·13단계): 주름은 그래프에서 끊으면 떨어져 나가는 가지(bridge)이거나 양쪽 면 색이 같고, 폭·테이퍼가 외곽선 두 쪽과 다르며, 떼어냈을 때 덮임률이 더 높다. 세 가지를 모두 교차점 바깥에서 잰다. 주름 입구에 오목점이 두 개면 강한 절단, 한 개면 폭 대비 2배 이상일 때만 별도 가지로 본다 (Luo 등 short-cut rule).
- **읽지 못한 것**: StrokeStyles(Berio 2022) 본문 — 가장 중요한 공백. 호스트 `eprints-gro.gold.ac.uk`가 이 세션 네트워크 허용 목록에 없다. 목록은 맨 끝.

## Sources actually read

| ID | Source | How read |
|---|---|---|
| S1 | [US 6,804,573 B2](https://patents.google.com/patent/US6804573B2/en) Goldman / Soft Sight, "Automatically generating embroidery designs from a scanned image" (priority 17 Aug 1998) | `[V]` full description and claims, downloaded page |
| S2 | [US 6,397,120 B1](https://patents.google.com/patent/US6397120B1/en) Goldman, user-assisted interpretation of singular regions (1999) | `[V-sum]`; the direct download was answered with a bot-check page, so only the fetch tool's digests |
| S3 | [US 6,836,695 B1](https://patents.google.com/patent/US6836695B1/en), [US 2004/0243274 A1](https://patents.google.com/patent/US20040243274A1/en), [US 9,200,397 B2](https://patents.google.com/patent/US9200397B2/en) — same family as S1 | `[V-sum]` |
| B1 | [DE 41 01 123 A1](https://patents.google.com/patent/DE4101123A1/en) Brother (Hayakawa), "Embroidery data processing device", priority 20 Jan 1990 | `[V-sum]` machine translation |
| N1 | [US 8,766,982 B2](https://patents.google.com/patent/US8766982B2/en) Disney, "Vectorization of line drawings using global topology and storing in hybrid form" — the patent counterpart of Noris et al. 2013 | `[V-sum]`, three passes |
| A1 | [US 11,704,848 B2](https://patents.google.com/patent/US11704848B2/en) Adobe, "Systems for generating stroked paths" | `[V-sum]` whole page, in two windows |
| A2 | [US 12,417,570 B2](https://patents.google.com/patent/US12417570B2/en) Adobe, "Vectorizing by piecewise deconstruction of object strokes" | `[V-sum]` first 100k characters |
| P1 | Bessmeltsev & Solomon, "Vectorization of Line Drawings via PolyVector Fields", [arXiv 1801.01922](https://arxiv.org/abs/1801.01922); code [bmpix/PolyVectorization](https://github.com/bmpix/PolyVectorization) @ `d296439` (14 Nov 2025) | `[V]` + `[V-code]` |
| P2 | Puhachov, Neveu, Chien, Bessmeltsev 2021, code as forked at [nopperl/line-drawing-vectorization-polyvector-flow](https://github.com/nopperl/line-drawing-vectorization-polyvector-flow) @ `1272c2b` | `[V-code]`; paper only as abstract `[S]` |
| P3 | Donati, Cesano, Prati, "A complete hand-drawn sketch vectorization framework", [arXiv 1802.05902](https://arxiv.org/abs/1802.05902) | `[V]` |
| C1 | Chan, "Stroke extraction for offline handwritten mathematical expression recognition", [arXiv 1905.06749](https://arxiv.org/abs/1905.06749); code [chungkwong/mathocr-myscript](https://github.com/chungkwong/mathocr-myscript) @ `71143b0` | `[V]` + `[V-code]` |
| C2 | [skishore/makemeahanzi](https://github.com/skishore/makemeahanzi) @ `bddc96d`, `stroke_caps/fixStrokes.js`, `utils.js` (the "No more cut-off strokes" fix) | `[V-code]` |
| M1 | Kuipers, Doubrovski, Wu, Wang, variable-width toolpaths (Arachne), [arXiv 2004.13497](https://arxiv.org/abs/2004.13497); [Ultimaker/CuraEngine](https://github.com/Ultimaker/CuraEngine) @ `bd3670f` (17 Dec 2026), `src/arachne/SkeletalTrapezoidation.cpp`, `src/WallToolPaths.cpp` | `[V]` + `[V-code]` |
| M2 | [aewallin/openvoronoi](https://github.com/aewallin/openvoronoi) @ `24a967d`, `src/medial_axis_filter.hpp` | `[V-code]` |
| M3 | [supermerill/SuperSlicer](https://github.com/supermerill/SuperSlicer) @ `9870514` (15 Dec 2026), `src/libslic3r/Geometry/MedialAxis.cpp`; [prusa3d/PrusaSlicer](https://github.com/prusa3d/PrusaSlicer) @ `e45e1e9` (16 Dec 2026), same file | `[V-code]` |
| M4 | [originlake/DSE-skeleton-pruning](https://github.com/originlake/DSE-skeleton-pruning) @ `b5aed4c` | `[V-code]` |
| M5 | Zhu, Sun, Choi, Jüttler, Wang, "Computing a compact spline representation of the medial axis transform of a 2D shape", [arXiv 1307.0118](https://arxiv.org/abs/1307.0118) | `[V]` parts |
| M6 | Luo, Shen, Liu, Zhang, "A computational model of the short-cut rule for 2D shape decomposition", [arXiv 1409.2104](https://arxiv.org/abs/1409.2104) | `[V]` |
| M7 | Tsogkas & Dickinson AMAT [arXiv 1703.08628](https://arxiv.org/abs/1703.08628); Dou et al. Coverage Axis [arXiv 2110.00965](https://arxiv.org/abs/2110.00965); Gierke & Peter, Skeletonisation scale-spaces [arXiv 2503.03450](https://arxiv.org/abs/2503.03450) | `[V]` key passages only |
| E1 | Ink/Stitch, local copy `/home/user/inkstitch/inkstitch` @ `17704fb6` (23 Dec 2026): `lib/extensions/fill_to_satin.py`, `lib/stitches/auto_satin.py`, `lib/stitches/utils/autoroute.py`, `lib/elements/utils/stroke_to_satin.py` ([repo](https://github.com/inkstitch/inkstitch)) | `[V-code]` |
| E2 | [cristianonescu/OpenStitch](https://github.com/cristianonescu/OpenStitch) @ `73a9604` (21 Nov 2026): [`crates/openstitch-digitize/src/columns.rs`](https://github.com/cristianonescu/OpenStitch/blob/main/crates/openstitch-digitize/src/columns.rs), [`crates/openstitch-design/src/skeleton.rs`](https://github.com/cristianonescu/OpenStitch/blob/main/crates/openstitch-design/src/skeleton.rs) (the earlier note read only `autopunch.rs`) | `[V-code]` doc comments, constants, the bodies of `bars`, `rungs`, `branches`, `split` |
| E3 | [StitchFoundry](https://github.com/StitchFoundry/StitchFoundry) @ `85e9c31` (25 Dec 2026): [`crates/sf-core/src/geom/poly.rs`](https://github.com/StitchFoundry/StitchFoundry/blob/main/crates/sf-core/src/geom/poly.rs) `split_holes`, `split_branches` (not in the earlier note) | `[V-code]` |
| E4 | [CreativeInquiry/PEmbroider](https://github.com/CreativeInquiry/PEmbroider) @ `aac9d06`, `PEmbroiderHatchSatin.java`, `PEmbroiderHatchSpine.java` | `[V-code]` skim |

All lengths below are in the source's own units; "w" is local stroke width, "r" local stroke radius (distance-transform value).

---

## KQ1. Soft Sight patents re-read in full

### Takeaway

The 1998 specification (S1; S3 repeats it word for word in the parts read) defines regular and singular regions only qualitatively, finds anchors on the **contour** (not on the skeleton) with a handful of printed numbers, and then says pairing is done by "a simple energy minimization strategy" **without ever printing the energy, the shape of the rebuilt boundary, or what happens to an arm that finds no partner**. The 1999 patent (S2) lists the *names* of the measurements that feed the ranking, again with no formula. So the patents give the architecture and the anchor search, not the junction decision rule. The decision rule has to come from elsewhere (KQ3, KQ4, KQ7).

### Cited findings

**Definitions**
- `[V]` "The term regular is used to describe a region that is not singular. Typically, a regular region may be characterized as a contiguous region with a relatively constant thickness along a clear unobstructed path. As an example, the strokes of a character could be described as a set of regular regions joined by singularities present at points where strokes touch or intersect with each other." The text cites Rocha & Bernardino, "Singularities and Regularities on Line Pictures via Symmetrical Trapezoids", IEEE PAMI 20(4), 1998, for the idea — [S1](https://patents.google.com/patent/US6804573B2/en).
- `[V]` For a regular region the distance-transform values along the skeleton "fall within a relatively narrow range", with "no significant variation (increase or decrease)"; the region is "of relatively uniform thickness and direction". Singularities are labelled at skeleton junction nodes and end nodes. "The regions bounded by these anchors are synonymous with the regularities of the object." No number is printed for "narrow range" — [S1](https://patents.google.com/patent/US6804573B2/en).
- `[V]` Substrate: thinning after Kwok's contour-generation method (1988), (3,4) chamfer distance transform divided by 3, input 300 dpi 24-bit, objects under 6 pixels dropped as noise, skeleton branches stored as "minimal sets of connected line segments" — [S1](https://patents.google.com/patent/US6804573B2/en).

**End anchors (the two contour points where a stroke ends), step by step** `[V]` — [S1](https://patents.google.com/patent/US6804573B2/en)
1. Extend the end node along its branch; the extension is "proportional to the local thickness of the end node so that the branch is guaranteed not to extend beyond the boundaries".
2. Local thickness = "average DT value along the skeletal branch end"; it also sets the maximum search distance.
3. "Generalized start angle" = the normal at a slightly more interior skeleton point, or the normal to the average of the two roughly parallel edge vectors either side of the end.
4. Take the closest contour vertex. If the contour turns there by "an acute angle less than a predefined threshold, such as 30 degrees", both anchors are that one point (a pointed tip).
5. Otherwise test neighbours that are "not more than twice the distance of the closest vertex"; search along the contour until the travelled distance exceeds the maximum search distance "or until a maximum of four neighboring vertices adjacent on either side of the close vertex are examined".
6. A candidate pair is rejected unless the contour vector entering the left vertex and the one leaving the right vertex point opposite to the extension direction. Pairs separated by a single contour vertex are also tried.
7. Chosen pair: "closest to the computed start angle in direction and closest to the computed local thickness in magnitude". Fallback: both anchors at "the closest contour convexity point".

**Junction anchors** `[V]` — [S1](https://patents.google.com/patent/US6804573B2/en)
1. Branch angle of each arm = direction from the node to the point on the branch at a distance equal to the node's DT value (so the direction is measured one radius out, not at the node).
2. Consecutive arms, clockwise, give n "skeletal concavities" (n = number of arms) that partition the plane into n sectors.
3. For each sector, search the contour for a concavity within a distance printed as "Search Distance=(DT value)*10 (2Pi+theta)" in one place and "(DT value)*10 (2Pi−theta)" in another; "The constant value of 10 was chosen empirically". The surrounding sentence says the bound grows with the angle between the two arms. `[?]` The only reading consistent with that sentence is `DT × 10 / (2π − θ)`: about 2.1 × DT at θ = 90°, 3.2 × DT at 180°, 6.4 × DT at 270°. The formula is garbled in the published text, so treat this as a reconstruction.
4. Concavity direction = bisector of the two contour segments at the concave vertex. Choose "the closest contour concavity point the concavity direction of which lies closest to the center of angular distance of a skeletal concavity"; it must lie inside the sector.
5. "Exceptions may occur in the case of elongation artifacts where no contour concavity may be located."

**Artifact repair** `[V]` — [S1](https://patents.google.com/patent/US6804573B2/en)
- Bifurcation (one true junction split into two nodes joined by a short branch): detected when the two nodes map to the **same two characteristic edge vertices**; the nodes are merged at the midpoint and the other branches are "pulled" to it. Stated negative result: "it is insufficient to detect this case by checking for an overlap of local thickness circles as proposed previously in the literature".
- Elongation: "if contour anchor points cannot be located on either side of a branch angle, the related branch is eliminated"; the branch must be shorter than the search distance above.
- Serif: a degree-3 node with two "sufficiently short" branches ending in end nodes, whose left and right end anchors are joined "via a single contour line segment", with junction anchors not "significantly sharp or acute" → both short branches are removed and the main column's end anchors become the removed branches' end anchors. No length is printed for "sufficiently short".

**Pairing and the hidden boundary** `[V]` — [S1](https://patents.google.com/patent/US6804573B2/en)
- "Processing described here attempts to reconstruct the occluded stroke or contour information by utilizing a simple energy minimization strategy."
- "Conditions for matching two regular regions joined at a singularity include energy minimization criteria, so that joining the two regions does not result in any sharp discontinuity or area of high energy. The occluded boundaries, which are reconstructed, are also created to eliminate as much discontinuity as possible".
- "While this strategy may not always be able to reconstruct the exact dynamics of the singular region as it was originally created, it does provide at least one interpretation suitable" for embroidery.
- The only worked example is the four-arm crossing of FIG. 10 (anchor A joined to B and D to C for one pairing; A to D and B to C for the other) — already in the earlier note.
- **Not in the patent at all** (checked across the full text): the energy formula or weights; whether the rebuilt boundary is a straight segment or a curve (the only geometric words are "connect" and, in the serif rule, "a single contour line segment"); a rule for a three-arm T or Y; what closes an arm that is not paired; how two columns overlap at a junction. `[V-sum]` The digests of S3 report the same gaps: no description of how overlapping satin columns at junctions are produced, and no general rule for an arm that cannot be paired — [US 6,836,695](https://patents.google.com/patent/US6836695B1/en), [US 9,200,397](https://patents.google.com/patent/US9200397B2/en).
- The one statement about lengthening or shortening: for the letter N, where "lines meet at an angle of less the 45 degrees", "Stitching continuously around such areas of sharpness may produce unfavorable results … excessive interpolation of associated stitching causing a sparseness on one side of the column and a bunching or overstitching on the opposite side"; the column is broken in two, the diagonal "would be extended on either end" and "the two vertical lines would be shortened slightly at the area where they meet the diagonal". No amounts — [S1](https://patents.google.com/patent/US6804573B2/en).

**What the 1999 patent adds** `[V-sum]` — [S2](https://patents.google.com/patent/US6397120B1/en)
- An interpretation is a pairing of "zero or more regular regions" with others plus the rebuilt boundaries; candidates are made by "formulating all possible pairings of regular regions joined at the singular region".
- Ranking: "minimization of energy required for reconstruction of occluded boundaries" and "the degree to which it satisfies specified constraints"; constraint families named: "continuity of edge contour or thickness, angular directions, irregularity, or occluded boundary protrusion" (a rebuilt boundary that leaves the area enclosed by the contour makes the interpretation invalid).
- Measurements stored for a singular region: number of characteristic edge points (= number of arms); node-to-edge-point direction vectors in clockwise order with their smallest and largest angular gaps; interior angles of the polygon through the edge points and its "eccentricity (i.e., second moment of inertia)"; an "aggregate angle of concavity" at each edge point measured along the contour over a distance proportional to thickness; thickness for normalisation.
- The user may add "vertices or curvature" to a rebuilt boundary, which implies the automatic one is a plain connection `[?]`.
- Not described: formula, weights, thresholds, three-arm case, more than four arms.

**Column construction after pairing** `[V]` — [S1](https://patents.google.com/patent/US6804573B2/en)
- Stroke normals (rungs): start from the segment between the left and right anchors; each next rung is chosen by least squares between the new segment's angle and the two contour normals, with a length term "proportional to the average column width"; points may be interpolated between contour vertices; skipped vertices get placeholders constrained between neighbours.
- Smoothing: for three consecutive rungs the centres must be collinear "within a small variation proportional to the column's thickness"; the first and last rung lengths are recorded and nearby rungs "within this length" are adjusted (needed mostly at serifs).

**Path planning** `[V]` — [S1](https://patents.google.com/patent/US6804573B2/en)
- Several planners propose orders; "At least one of these paths is guaranteed to generate embroidery data for the thin object without requiring any thread cuts".
- The recursive planner starts at an entry node and "proceeds to traverse (by generating run stitch control points) skeletal branches and nodes emanating from this node recursively until all branches and nodes have been visited. As each recursive call completes, the satin stitch control points, for the column associated with the particular skeletal branch being traversed, are output" — i.e. run out along a branch, satin back.
- Loops are sewn continuously (a cursive "l" as one stroke).
- "Interruption magnitude" = "the combined length of other columns that are sewn before sewing returns or continues along the initial long column"; a large value triggers re-planning; the kept plan minimises the combined interruption, in the worst case by trying all paths.

**Stated limits** `[V]` — [S1](https://patents.google.com/patent/US6804573B2/en)
- Thin/thick is decided per object; classifying each branch separately is mentioned as "not currently employed here" `[V-sum]` — [US 6,836,695](https://patents.google.com/patent/US6836695B1/en).
- Prior art criticised: a thickness measure that "could erroneously indicate that objects are substantially and arbitrarily thicker than they are in actuality" `[V-sum]` — [US 6,836,695](https://patents.google.com/patent/US6836695B1/en).

### Inferences

- `[?]` Because the search distance is 2–6 radii and anchors are contour concavities, Soft Sight's "singular region" is effectively the polygon through the n concave contour points around a node. Everything inside that polygon is not trusted; everything outside is a regular region. This is the same construction as the "region of uncertainty" circle in N1 (KQ4), reached from the contour side.
- `[?]` The patents' silence on T and Y junctions is the gap that hurts cartoon ink most: a fold line meeting an outline is a three-arm junction.

### Gaps

- The second half of S3's pages and the claims of S2 were not all read; the parts read repeat S1.
- The published formula for the search distance is corrupted; the original patent images (USPTO image server) are outside the allowed hosts.

---

## KQ2. StrokeStyles (Berio, Leymarie, Asente, Echevarria, ACM TOG 2022)

### Takeaway

**Not readable in this session.** The accepted manuscript and supplement sit on hosts the session's network does not allow (`eprints-gro.gold.ac.uk`, `research.gold.ac.uk`); no arXiv version, no patent and no released code were found. Only abstract-level facts are available, all second-hand. This is the largest remaining gap; the hosts to allow are listed at the end.

### Cited findings

- `[S]` The method "segment[s] a font's glyphs into a set of overlapping and intersecting strokes" — [Semantic Scholar record for DOI 10.1145/3505246](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1145/3505246?fields=title,tldr).
- `[S]` It uses the medial axis, curvilinear shape features (convex and concave outline parts), links that connect concavities, and seven junction types; it needs no training data or templates; keywords include "junction types", "curvilinear shape features" and "augmented medial axis"; the supplement shows 103 fonts — search-result summaries of the [project page](https://doc.gold.ac.uk/autograff/post/papers/strokestyles_2022/) and the [accepted version](https://eprints-gro.gold.ac.uk/31944/1/strokestyles-opt.pdf) (neither opened).
- `[S]` A web search for released code found none; a search for a patent by the same authors found none.

### Inferences

- `[?]` Each ingredient named in the abstract has a readable counterpart elsewhere in this note, which can stand in until the paper is read:

| StrokeStyles ingredient (as named second-hand) | Readable counterpart with numbers |
|---|---|
| concavities on the outline, links between pairs of concavities | Soft Sight characteristic edge points (KQ1); part cuts between curvature minima, concavity ≥ 20°, shortest first (M6, KQ5); Brother's dividing line with the 30° smoothness test (B1, KQ3); makemeahanzi bridges (C2, KQ3) |
| good-continuation test for which parts flow through | stroke angle ≤ 50° normalised by stroke radius (N1, KQ4); smallest turning angle first with T excluded (C1, KQ3) |
| junction types T / Y / L / end / protuberance | T-versus-Y test from three curvatures (N1); notch, star, bend and collapse cases (E2, KQ7); serif and pointed-tip rules (S1) |
| strokes overlap at junctions | arm runs into the host column by an overlap (E2); cap rebuilt across a clip (C2) |

### Gaps

- Exact definition of a curvilinear shape feature, the "split" construction, the flow tests, the seven junction types' decision order, every threshold, and failure cases — all unread.

---

## KQ3. Stroke extraction from characters (OCR / Chinese-character line of work)

### Takeaway

The classical journal papers (Cao & Tan, Liu–Kim–Kim, Fan & Wu, Su–Cao–Wang) are behind publisher walls and could only be characterised second-hand. Three primary sources of the same family were read in full and give complete, numeric junction rules: Chan's paper and code (pair by smallest turning angle, greedily, never join near 90°), the makemeahanzi cap fixer (decide "clipped" versus "passing through" from tangent similarity either side of the straight cut, then rebuild the cap as a Bézier along the tangents), and Brother's 1990 embroidery patent (cut a branched outline along a straight line that continues the outline within 30° at both ends, nearest such point).

### Cited findings

**Chan 2019 — paper** `[V]` — [arXiv 1905.06749](https://arxiv.org/abs/1905.06749)
1. Binarise (Sauvola), thin (Wang–Zhang variant of Zhang–Suen).
2. A skeleton pixel with exactly two 8-neighbours that are not 4-neighbours of each other is a segment pixel; every other skeleton pixel is a junction pixel; a junction is a connected component of junction pixels (so a clump of junction pixels is one junction).
3. Stroke width at a pixel = the smallest of the four directional run lengths through it.
4. Noise rules are all relative to the average stroke width: "Absolute threshold values are not used because they do not work in all resolutions". Edges shorter than a multiple of the average width are removed and their end points merged; isolated blobs narrower than a multiple are removed.
5. Tracing by bottom-up merging: "While there is a pair of paths having a common end point, choose a pair such that the angle between them is the minimum, then merge them".
6. Double-traced segments (a stroke drawn over twice): candidates have odd degree at both ends, each end is also the end of an already traced path, "and the angle between them is not close to π/2. This condition can prevent the two strokes of the symbol 'T' from being merged".
7. Related work as described there `[S]`: Boccignone et al. join the pair of adjoining sub-strokes with the smallest difference in direction, length and width; Jäger minimises total angle change; Lau et al. use a cost of distance plus direction; global formulations are travelling-salesman-like and NP-complete.

**Chan — code** `[V-code]` — [chungkwong/mathocr-myscript](https://github.com/chungkwong/mathocr-myscript) @ `71143b0` (`GreedyGraphTracer.java`, `ThinTracer.java`, `Segment.java`)
- Every pair of rays at every junction becomes a "turn" with angle `|normalize(end.startAngle + π − start.startAngle)|`; all turns of the drawing are sorted, smallest first, and merged greedily when both rays are still free. **There is no maximum-angle cut-off** in the through-trace: the only veto is the right-angle test below.
- The tangent of a ray is measured from the junction end to the point `r = 3 × stroke width` pixels along the segment (`r=(int)(Math.sqrt(thick)*3)`, `thick` being squared thickness) — not at the junction.
- `isRightAngle`: `| |Δangle| − π/2 | < π/8` → do not join (the T rule: 67.5°–112.5°).
- `isLine` (more than 10 points, residual variance against bounding-box diagonal² / 4096): three straight lines are not joined through a double-traced bridge.
- Graph clean-up: an edge is removed when `(pixel length)² ≤ thick/2`, i.e. length ≤ about 0.71 × average width, repeated until stable; dots are removed when `thick < avgThick/4`; a component's shortest trace is dropped when it has ≤ 1/16 of the next one's points; a merged segment takes the larger thickness of the two.

**makemeahanzi cap fixer** `[V-code]` — [`stroke_caps/fixStrokes.js`](https://github.com/skishore/makemeahanzi/blob/master/stroke_caps/fixStrokes.js), [`utils.js`](https://github.com/skishore/makemeahanzi/blob/master/stroke_caps/utils.js) @ `bddc96d` (coordinates in a 1024-unit em)
The data set stores each stroke as a closed outline in which the part hidden under another stroke was cut off with a straight segment (a "bridge"). The fixer decides what each bridge is and rebuilds the hidden end:
1. A bridge is a straight `L` segment of a stroke outline lying where two strokes meet; bridges shorter than 3.1 units are ignored.
2. Resample the outline to 1000 points; take the outline direction 3 samples before and after each end of the bridge and compute the cosine similarity across the bridge end.
3. If `min > 0.89` and `max > 0.97` (`LOWER_COS_SIM_THRESH`, `UPPER_COS_SIM_THRESH`), the outline runs flat through the bridge: the strokes **pass through each other** and nothing is changed.
4. Otherwise the stroke is **clipped**. The clipping stroke is another stroke whose outline lies within `CLIP_THRESH = 2` units of both bridge ends. Two consecutive clips that share a point are merged into a "double" clip.
5. The straight bridge is replaced by a cubic Bézier from one bridge end to the other. Its control points lie along the outline tangents, estimated from samples 15 steps before and after the bridge; the control distance is `min(distance to the intersection of the two tangent lines, 30)` units (30 when the tangents are parallel), and for a double clip at least 1.4 × the distance to the middle point.
The repository holds data and this fixer only; the original stroke extractor is not in it (full history checked).

**Brother 1990 — dividing a branched embroidery area** `[V-sum]` — [DE 41 01 123 A1](https://patents.google.com/patent/DE4101123A1/en)
- An area with branches "can be regarded as a figure which has arisen from the superimposition of a plurality of elongated figures".
- Longitudinal axis = the line through the two most distant outline points. A "division base point" is an outline vertex that deforms outward relative to that axis (the test is whether the next neighbour lies left or right of it, per claims 4–5).
- Candidates for the other end of the dividing line are vertices in the half-plane beyond a line through the base point perpendicular to the axis.
- Smoothness test (claim 10: "the predetermined value is 30 degrees"): for the dividing segment and the outline segment adjacent at each end, the angle between one segment and the extension of the other must be under 30°. Candidates that pass are preferred; among them the one "closest to the division base point" is taken; if none passes, the closest failing candidate.
- The area is cut along that line and the test repeats on each part until no outward-deforming vertex is left. Each part is then divided into three- and four-sided blocks along its length, with stitch points on opposite sides.
- The parts share the dividing line: they **abut**, no overlap is described. The text does not say which figure "continues"; `[?]` the smoothness test makes the dividing line the straight continuation of one figure's edge, so that figure is the one kept whole.

**Classical character papers, as characterised by later papers** `[S]`
- "For most existing stroke extraction methods of Chinese character, analyzing the ambiguous cross region is the core and primary task." Sun, Qian & Xu 2014 detect "the corners caused by the interlaced strokes"; He & Yan 2000 represent boundaries as chained line segments and separate interlaced strokes "by detecting whether these boundaries are regular"; template methods (Cao & Tan 2000; Wang, Jiang & Liu 2022) merge sub-strokes by matching to a template — related-work section of [arXiv 2307.04341](https://arxiv.org/abs/2307.04341).
- Skeleton-based methods (Fan & Wu 2000; Liu, Kim & Kim 2001; Su, Cao & Wang 2009) are "limited by the thinning step that introduces stroke distortion and the loss of short strokes"; handcrafted rules must find partition points, "which inevitably contain fork points". The latest rule-based method described, ACSE (Xu et al. 2016), has three steps: decomposition into connected components, cross-area extraction from skeleton cross points and end points plus the contour, and "slope-based stroke combination" — segments "are combined into one stroke if they share a similar slope" — [arXiv 2210.13826](https://arxiv.org/abs/2210.13826).
- Abstract-level only: Su, Cao & Wang 2009 detect ambiguous zones from skeleton feature points and nearby contour, build a sub-stroke graph and classify continuity statistically; Cao & Tan 2000 use degree information and a stroke-continuation property at intersections; Lee & Wu 1998 combine contour information (reported 95 % of strokes); Fan & Wu 2000 avoid thinning with run-length coding and a junction matrix — search-result summaries, papers not opened.
- **PBOD / BBOD**: no page read in this session uses these terms. `[?]` From memory only, unverified: they are orientation-distance functions in Cao & Tan's model (distance from a point to the boundary, and boundary to boundary, as a function of direction), used to find stroke directions and crossing regions — not a corner-pairing rule.

### Inferences

- `[?]` All three numeric rules measure direction **away from** the junction (3 widths out in Chan; 15 of 1000 outline samples back in makemeahanzi; adjacent outline segments in Brother). None measures at the junction itself.
- `[?]` Chan's rule has no width term and no upper angle limit; on cartoon ink it would happily join an outline to a fold line at a symmetric fork. It needs the width term the Boccignone description mentions and the angle cap of N1.
- `[?]` The makemeahanzi "flat through the bridge" test is a ready-made detector for **X crossings versus butt joints** on outline data: tangents continuous on both sides of the cut means two strokes cross; a kink means one stroke stops.

### Gaps

- Cao & Tan 2000, Liu–Kim–Kim 2001, Lee & Wu 1998, Fan & Wu 2000, Su–Cao–Wang 2009, Xu et al. 2016: not read (publisher or university hosts not allowed).

---

## KQ4. Line-drawing vectorisation with junction resolution

### Takeaway

Two methods were read at implementation level. **Disney's patent (N1)** throws away the centre lines inside a circle of one stroke thickness around each junction, proposes a smooth curve for every pair of arms, measures each proposal's sharpest turn *in units of stroke radius*, rejects those over 50°, accepts the rest smoothest-first, and lets arms with no accepted curve "sink into the junction". **Bessmeltsev & Solomon (P1)** avoid the skeleton decision altogether by giving every ink pixel two tangent directions, so crossing strokes never share a vertex; their branch-pruning rule (keep a branch only if enough of it lies outside the discs of the other branches) and their junction relocation are directly reusable. **Puhachov et al.'s code (P2)** selects strokes with a set-cover integer program: every ink pixel must be covered by at least one chosen curve.

### Cited findings

**Noris et al. as patented** `[V-sum]` — [US 8,766,982 B2](https://patents.google.com/patent/US8766982B2/en)
1. Clustering: pixels move along the image gradient toward the stroke centre. Moving pixels are those above a gradient threshold ("10% of the maximal gradient length"; "0.11, 0.1" in another embodiment); neighbours within a 1-pixel radius are pulled along (averaging weight "w=0.1"); stop when "the amount of moving pixels drops below 1% of the initial set", in tests "after 20 or fewer iterations". The distance a pixel travelled is its stroke radius r, replaced by the maximum within a 1-pixel radius.
2. Graph: connect clustered points closer than r (earlier variant: 1.5 pixels); edge weights mix direction, texturedness and valence ("wd=1.0, wt=1.0, and wv=0.5 can work well"); take the minimum spanning tree.
3. Twig pruning: remove leaves iteratively until the number removed per iteration becomes constant, and stop pruning a branch when the distance between a leaf and its predecessor exceeds the local stroke thickness. Loops broken by the tree are closed with a local spanning tree "of depth 4ri".
4. Junction region: "creating a circle at the junction position with the radius corresponding to the local stroke thickness" — the "region of uncertainty"; "If stroke-circles overlap, the radius of the RU is increased"; "Those parts of centerlines lying within the final RU are discarded".
5. Candidates: "fitting a smooth polynomial curve to each pair of incident centerlines".
6. Score — the **stroke angle**: "sampling the stroke centerline at three points with distance r (the local stroke radius) and fitting a circle"; the angle is given as α = 2·arctan(r / (2c)) (equation 6; c is not defined in the readable text, `[?]` the fitted circle's radius); each candidate is sampled "uniformly with sample distance r" and its score is "the maximum stroke angle over the whole curve". The stated reason: "the same centerline trajectory can imply a turn of one curvature for a small brush" and another for a large one, and "centerlines with a small curvature are more likely to belong to a single continuous stroke".
7. Selection: "if αi > t, then reject CCi as a sharp turn" with "t=50°"; "Sort remaining list of smooth candidates CCi in ascending order according to αi"; "Sequentially accept CCi until all original centerlines are connected by at least one CC or the list is empty"; centre lines whose candidates were all rejected "are considered to sink into the junction without being continued".
8. First embodiment, T versus Y: curvature of each pairing from points at "1, 2, and 3 of the local stroke width" along it; sort the three curvatures; "if (κmid−κmin)<(κmax−κmid), the corresponding junction is classified as a Y-junction, otherwise as a T-junction". For four or more arms: repeatedly take the lowest-curvature pairing and mark its arms processed.
9. Junction position: "by intersecting the selected centerlines to find the precise location of the junction". Centre lines are then smoothed by moving each point along its normal toward the Gaussian-weighted centre of mass of nearby pixels, with "σ=ri"; the figure shows zero, one and five iterations.
10. Stated negatives: "Direct vectorization from unprocessed pixels often leads to inaccurate centerline estimates" near close or branching strokes; "an accurate reconstruction of junctions is difficult"; local methods are "bound to fail due to inherent ambiguities". The digest found no rendering-back comparison against the pixels in the patent text, and no worked rule for X junctions beyond the greedy loop.

**Bessmeltsev & Solomon 2019 — paper** `[V]` — [arXiv 1801.01922](https://arxiv.org/abs/1801.01922)
- Each dark pixel carries a frame {±u, ±v} (roots of z⁴ + c₂z² + c₀). Energy = alignment to the image tangent + 50 × smoothness + a regulariser; dark means intensity below 0.35 × maximum.
- Streamlines are traced along the larger root and grouped into bundles across a perpendicular test line (points under 1 px apart). "We only group curves corresponding to the same direction of the frame field, thus separating intersecting strokes": at an X the two strokes do not share a vertex.
- Stroke width at a vertex = the largest distance between its bundle's points.
- Branch pruning at every vertex of valence above 2: take the shortest branch and prune it "if its length outside the strokes formed by the other branches is too short" — threshold "a quarter of its full length, or a pixel, whichever is greater". "Inside another stroke" means within the sum of the two stroke radii of a vertex of another branch.
- Loops enclosing fewer than 4 white pixels are contracted.
- Centre-line extraction is a shortest path with weight E_connections + 0.07 × E_centering, the centering term divided by stroke width: "Using stroke width … in the centering term relaxes centering around Y-junctions, where the stroke width is locally high".
- Valence-3 vertices are relocated to the bundle barycentre that minimises the summed shortest-path distance to three fixed points taken mid-chain on the three arms.
- Strokes traced independently "may continue past the points where they should meet": intersections are added and the pruning is run again.
- Stated views: "the vast majority of junctions are X- and T-junctions"; "the widely-used local approach to resolving junctions based on a one-pixel width image skeleton becomes unreliable"; Favreau et al.'s method "can lead to oversimplified results". Limits: two directions per point only, shading, very low resolution; 24–81 s on 18k–50k dark pixels.

**Bessmeltsev & Solomon — code** `[V-code]` — [bmpix/PolyVectorization](https://github.com/bmpix/PolyVectorization) @ `d296439` (`src/Params.h`, `src/RemoveShortBranches.cpp`, `src/chopFakeEnds.cpp`)
- `PRUNE_SHORT_BRANCHES_RATIO = 0.75`, `BACKGROUND_FOREGROUND_THRESHOLD = 90` (of 255), `FRAME_FIELD_SMOOTHNESS_WEIGHT = 50`, `FRAME_FIELD_REGULARIZER_WEIGHT = 0.1` ("the more regularization … the sharper the junctions, but narrow junctions might become wabbly"), `MAX_NUMBER_OF_WHITE_PIXELS_IN_A_CONTRACTIBLE_LOOP = 4`.
- At a junction, chains that do not end in a leaf are fixed; among leaf chains the longest are fixed until only one is left unfixed; the remaining branch is **kept** if `(total − covered > 1 px and it has more than two edges and covered/total < 0.75) or total > 10 px`, where a sample is covered when its disc (radius = half width, at least 0.5 px) overlaps a disc of a fixed chain. So the code adds an absolute rule the paper does not print: any branch longer than 10 px survives.
- The same covered-length test trims stroke ends that run inside another stroke (`chopFakeEnds`).

**Puhachov et al. 2021 — code** `[V-code]` — [fork at nopperl](https://github.com/nopperl/line-drawing-vectorization-polyvector-flow) @ `1272c2b` (`src/Coverage.cpp`, `src/SelectCurves.cpp`, `src/WidthSolver.cpp`)
- Key points (end point, sharp corner, junction) come from a trained network; candidate curves are paths between key points.
- A curve covers a pixel when the pixel lies inside the capsule between consecutive curve vertices with linearly interpolated radius (`dist < (1 − t)·r + t·r2`), optionally plus a disc at each vertex.
- Widths are smoothed first: least squares of a graph Laplacian term plus a data term of weight 1 (`findWidths`).
- Selection as an integer program (Gurobi): one binary variable per candidate; **for every ink pixel, the sum over the candidates covering it ≥ 1**; at each key point the number of chosen curves ≥ min(available, 1 for an end point, 2 for a sharp corner, 3 for a junction); minimise the summed frame-field energy of chosen curves.
- Greedy alternative in the same file: sort candidates by energy, worst first; drop a candidate if the pixels only it covers number ≤ 2.
- `PRUNE_SHORT_BRANCHES_RATIO = 0.75` as in P1; smoothness weight 10 instead of 50.
- `[S]` Abstract: the method computes "the optimal geometry of the connecting curves via a novel geometric flow — PolyVector Flow — that aligns the curves to the drawing, disambiguating directions around Y-, X-, and T-junctions" — [Semantic Scholar record](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1145/3478513.3480529?fields=title,abstract).

**Donati, Cesano, Prati 2018** `[V]` — [arXiv 1802.05902](https://arxiv.org/abs/1802.05902)
- Thinning bias "appears when the shape to be thinned has a contour angle steeper (lower) than 90 degrees". Their unbiased thinning erodes the angle point along the reverse bisector at speed s = 1/sin(α) while Zhang–Suen runs.
- Junction = pixel joining three or more paths; adjacent junction pixels are merged. Paths are end–end, junction–end, junction–junction or closed.
- Pruning deletes only end–end and junction–end paths shorter than a length that is raised step by step — "we do not want to alter skeleton connectivity".

**Favreau, Lafarge, Bousseau 2016** `[S]` — balances fidelity to the bitmap against simplicity (number of curves and their degree) — [Semantic Scholar record](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1145/2897824.2925946?fields=title,tldr); P1 says it "can lead to oversimplified results". Paper not read.

### Inferences

- `[?]` N1's 50° has a geometric meaning. With α = 2·arctan(r/2c), α = 50° corresponds to a centre-line radius c ≈ 1.07 r: a stroke of half-width r cannot turn tighter than about its own half-width without its inner edge folding onto itself. The test asks "could one pen stroke of this width have made this turn?". How 50° maps onto the angle between two arms depends on the order and span of the fitted polynomial, which the readable text does not give; a smooth arc spread over the whole junction circle would pass for almost any arm angle, so the number cannot be copied as an arm-to-arm limit.
- `[?]` N1's "accept until every centre line is connected at least once" lets one arm take part in two continuations (a Y). A satin column needs each arm in at most one stroke, so the acceptance loop must be a matching (as in C1: both rays must still be free).
- `[?]` P1's pruning test and P2's pixel constraint are the same idea at two scales: a stroke exists if it explains ink that nothing else explains. That is the right acceptance test for a fold stub on an outline.
- `[?]` How centre lines stay straight through a junction, across the sources: discard the skeleton inside the junction circle and refit from outside (N1); weight centring by 1/width so a wide junction does not pull the line (P1); relocate the node using points taken mid-arm (P1); keep a straight stroke's line and take the width from the nearer side only (E2, KQ7).

### Gaps

- The published Noris paper, Favreau 2016 and the Puhachov paper text were not readable; the patent digest could not show equations 1–6 as typeset.

---

## KQ5. Variable-width stroke models, coverage tests, stroke versus blob

### Takeaway

Every working system represents a stroke as a centre polyline with a width per vertex and tests the result by **area agreement with the input** — as pixel cover, IoU, one-sided Hausdorff distance or an area ratio. The printed acceptance numbers are 0.9 (cover share, E2), 0.75 (share of a branch hidden by others, P1), a 1.1 area ratio (M3) and 0.07–1.4 % of the bounding-box diagonal (M5). Stroke-versus-blob is decided from width statistics along the axis; no source prints a universal number, the embroidery ones use the satin width limit.

### Cited findings

**Representations**
- `[V]` Medial axis transform: "the object boundary can be reconstructed exactly from its MAT as the envelope of all the medial circles"; a pruned MAT approximated by splines in (x, y, r) — [arXiv 1307.0118](https://arxiv.org/abs/1307.0118).
- `[V-code]` Slicers: a polyline with a width at each point; area is summed as trapezoids `(w[i-1] + w[i]) · length / 2` — SuperSlicer `MedialAxis.cpp` (M3).
- `[V-code]` Satin: a centre line with a width at each point, turned into rungs square to the smoothed centre line every 0.75 mm (`RUNG_STEP = 7.5` in 0.1 mm units); a rung that crosses the previous one, or is longer than 2.5 × the largest width, is dropped; past the ends the rungs keep the end direction "until they leave the region" — [OpenStitch `columns.rs`](https://github.com/cristianonescu/OpenStitch/blob/main/crates/openstitch-digitize/src/columns.rs).
- `[V-code]` Offset model: rails = `offset_curve(±width/2)` of the centre line; when an offset is not a single line the path is cut in half and retried (depth ≤ 20); rung length 1.2 × width, kept only if it meets each rail once — Ink/Stitch `stroke_to_satin.py` (E1).
- `[V-sum]` Adobe: medial axis of the filled path; the variance of the distances from the axis to the boundary, measured normal to the axis, is compared with a threshold to decide uniform versus variable width (no number is printed anywhere in the text); uniform width is the **mode** of the distances, to give "5 pt rather than 4.97 pt"; with several axis segments the straightest (least deviation per unit length) is taken first, subtracted, and the process repeats; caps and joins are chosen by rasterising every cap/join combination and taking the smallest L2 difference to the fill; a 30° value is used to filter aligned boundary segments — [US 11,704,848](https://patents.google.com/patent/US11704848B2/en).
- `[V-sum]` Adobe's later patent uses a neural network to isolate strokes and takes "the largest value" of several width measurements; it prints no thresholds and no junction rule — [US 12,417,570](https://patents.google.com/patent/US12417570B2/en).

**Testing that strokes reproduce the shape**
- `[V-code]` Share of the region's inner cells sewn over by the columns, measured on quadrilaterals between consecutive crossings 1 mm apart "as the satin lays them (a column fanning round a sharp bend leaves gaps between its fans)" (`covered`); competing decompositions are compared by this share and the larger wins; rungs are accepted only when the column polygon has ≥ 0.9 of the region's area (`COVERED = 0.9`) — [OpenStitch `skeleton.rs`](https://github.com/cristianonescu/OpenStitch/blob/main/crates/openstitch-design/src/skeleton.rs), [`columns.rs`](https://github.com/cristianonescu/OpenStitch/blob/main/crates/openstitch-digitize/src/columns.rs).
- `[V-code]` Pixel set cover with capsules (P2, KQ4); covered-length ratio 0.75 (P1, KQ4).
- `[V-code]` Reconstruction-area contribution: an end branch is removed when the pixels only its discs reconstruct number fewer than `min_area_px` (default 100); the README notes the original paper uses the ratio of lost to total reconstruction area instead — [DSE-skeleton-pruning](https://github.com/originlake/DSE-skeleton-pruning).
- `[V]` One-sided Hausdorff distance from the original boundary to the boundary rebuilt from the pruned MAT, threshold ε̂ given as a share of the bounding-box diagonal; examples use 0.07 %, 0.10 %, 0.28 %, 0.40 % and 1.40 %. An end branch is removed if removing it keeps the error under ε̂; the result "might depend on the order of pruning" — [arXiv 1307.0118](https://arxiv.org/abs/1307.0118).
- `[V-code]` Sanity check on the axis: if rebuilt area ÷ polygon area (or its inverse) exceeds 1.1 the Voronoi result is distrusted and recomputed on a slightly offset polygon — SuperSlicer `MedialAxis::build` (M3).
- `[V]` Set-cover formulations of the medial axis: choose discs of least total cost covering every pixel (AMAT, greedy) — [arXiv 1703.08628](https://arxiv.org/abs/1703.08628); choose the fewest slightly dilated inner balls (radius + 0.02 after normalisation) covering all boundary samples, by mixed-integer programming — [arXiv 2110.00965](https://arxiv.org/abs/2110.00965).

**Stroke versus blob, and where to cut an arm from a body**
- `[V]` Soft Sight: thin when the maximum and the standard deviation of DT along the skeleton are under thresholds; no numbers; decided per object (KQ1).
- `[V-code]` OpenStitch: a chord across a stroke up to 6 × the distance to the nearest edge is still the stroke's width (`WIDE_CHORD`; a stroke widening or tapering), longer ones "run out through a gap"; along a ridge that passes junctions the limit is 2.5 × (`NARROW_CHORD`); an arm's width over 2 × its median is "a spike across a junction" (`SPIKE`); a main column narrowing to under 0.4 of its median width (`COLLAPSE`) "is measured across a junction's mouth"; an uncovered leftover is an arm only if it "reaches out further than twice its half width" (and at least 3 grid cells) — "Broad leftovers and the nubs at a column's ends are not arms"; a star whose single column would be wider than 10 mm (`STAR_SPLIT_WIDTH`, "where the engine warns that satin sews loose") is split point by point — [`skeleton.rs`](https://github.com/cristianonescu/OpenStitch/blob/main/crates/openstitch-design/src/skeleton.rs).
- `[V-code]` PrusaSlicer: when the two boundary segments that generate an axis edge are more than π/8 (22.5°) away from facing each other, the edge is dropped if it touches the boundary or is at least `min_width` long — "this filter ensures that we're dealing with a narrow/oriented area (longer than thick)"; an edge is then kept only if one end is at least `min_width` wide and one end at most `max_width` wide (M3).
- `[V]` Short-cut rule model (M6), the perceptual rule for cutting a part off a body — [arXiv 1409.2104](https://arxiv.org/abs/1409.2104):
  1. Simplify the contour (discrete curve evolution, stop value about 0.1); concave vertices with interior angle > π + δ, **δ = π/9 (20°)**, are the cut end points ("nearly 70% of segmentation points" in human data are curvature minima).
  2. Hypotheses: every pair of such points whose connecting segment stays inside the shape (double-minima cut), plus from each point 16 evenly spaced rays to the opposite contour (single-minimum cut); a ray landing within min(1 % of contour length, shortest polygon edge) of another concave point is snapped to it.
  3. A cut must cross the local symmetry axis "almost orthogonally": with the four angles it makes with the polygon, `θ1, θ4 > π/2 − δ` or `θ2, θ3 > π/2 − δ`; "At least one side of a part-cut should be expanding"; "For every m− point, there are at most two part-cuts going through it".
  4. A single-minimum cut must be salient: with a histogram of chord lengths parallel to the cut within ±5 px, either σ/μ > th1 (0.2–0.8 tested) or one side's mean is more than **2 ×** the other's (`th2 = 2`), and the cut must be shorter than the mean chord.
  5. A single-minimum cut counts as twice its length ("the segmentation strength of a single-minimum cut is about half of a double-minima cut"); keep at most the two shortest of each kind per point; accept in ascending order of relative length, skipping cuts that intersect an accepted one.
  6. Stated negative: strict convex decomposition over-segments; parallel-sided "wiggles" should not be cut at all ("the human vision system does not tend to parse the wiggle into parts").

### Inferences

- `[?]` The two-kinds-of-cut result maps onto the cartoon case: the mouth of a fold wedge on an outline usually has **two** concave points (one each side of the wedge) — a strong, double-minima cut; a fold that leaves the outline tangentially has one concave point and one smooth side — a weak, single-minimum cut that must pass the 2 × width-contrast test. That is a principled way to say "this is a separate fold" versus "this is the outline getting thicker".
- `[?]` Width statistics must be computed outside junction circles; inside them every measure listed above is contaminated (E2's spike, collapse and chord-limit constants are all patches for that).

### Gaps

- No source prints a numeric variance threshold for uniform versus variable width (A1 was checked to the end).

---

## KQ6. Medial-axis pruning that is stable on raster shapes at about 10 px/mm

### Takeaway

The pruning measures with printed numbers that could be read are: the **bisector angle** (keep axis points whose two nearest boundary points subtend more than 135°, i.e. the two sides are within 45° of parallel — Arachne), the **covered-length ratio** (drop a branch when ≥ 75 % of it lies inside the discs of the other branches — P1), **reach in widths** (an arm must reach out more than twice its half-width — E2; edges ≤ 0.71 average width are noise — C1; a "bit" no longer than the widest neighbour plus the minimum width is removed — M3), **reconstruction area** (M4) and **one-sided Hausdorff distance** (M5). The λ-medial axis, the scale axis transform, discrete-curve-evolution pruning and erosion thickness could only be characterised second-hand. For junction position, every reader agrees the raw skeleton node is not the place: it is recomputed from data taken outside the junction.

### Cited findings

**Bisector angle (Arachne)** `[V]` + `[V-code]` — [arXiv 2004.13497](https://arxiv.org/abs/2004.13497); CuraEngine `src/arachne/SkeletalTrapezoidation.cpp` (`updateIsCentral`), `src/WallToolPaths.cpp` @ `bd3670f`
- "The bisector angle α is the interior angle ∠p0 l p1 ≤ 180°, between any location l on an edge of the ST and its two supporting points"; for a wedge whose sides meet at angle β, α = 180° − β. "An edge is significant if the bisector angle on any location on the edge exceeds a prescribed αmax."
- "A too large αmax may leave a lot of under-/overfill, while a too small value may introduce toolpaths to fill in negligibly small underfills. We therefore set αmax = 135°."
- For an edge between two straight boundary lines the angle is constant, so the test needs only the two end radii. Printed as `|R(v1) − R(v0)| / |v1 − v0| > cos(αmax/2)`. `[?]` The inequality sign as printed contradicts the definition one paragraph earlier; the shipping code marks an edge central when `dR < dD * cap` with `cap = sin(transitioning_angle * 0.5) // = cos(bisector_angle / 2)`, which is the consistent direction: **central when radius changes slowly along the axis**.
- CuraEngine's default transition angle is 10° (sides within 10° of parallel), far stricter than the paper's 45°. A node is also central when its radius is a local maximum; edges whose both ends are closer to the boundary than half the thickness at which the first bead appears are never central.
- Clean-up of the marking: unmarked gaps shorter than one nominal width between central stretches are marked; code defaults `min_feature_size = bead_width/4`, `wall_transition_filter_deviation = bead_width/4`.
- Stated limit: "a chamfer in a corner causes the unmarked ST to be very small".

**Voronoi edge filters in CAM and slicer code** `[V-code]`
- OpenVoronoi: keep interior edges; always drop separator edges; an edge that reaches the polygon at a vertex is dropped when the two segments meeting there are nearly parallel (dot product > 0.8, about 37°) — `src/medial_axis_filter.hpp` @ `24a967d` ([repo](https://github.com/aewallin/openvoronoi)).
- PrusaSlicer: the facing-segments filter of KQ5 (π/8) — `MedialAxis.cpp` @ `e45e1e9` ([repo](https://github.com/prusa3d/PrusaSlicer)).
- SuperSlicer disables that filter on purpose ("don't remove the line that goes to the intersection of the contour / we use them to create nicer thin wall lines") and repairs the graph afterwards — `MedialAxis.cpp` @ `9870514` ([repo](https://github.com/supermerill/SuperSlicer)):
  - `fusion_curve` — "remove the little paths that are at the outside of a curve": a branch ending in a zero-width point on the contour, no longer than `max_width` and no longer than 1.42 × the width at its junction, at a junction with exactly two other branches, is deleted when the code's tests pass: `mindot ≤ 0.15` or the contour angle at that point at least 72° away from 90° (comment: "only consider very shallow angle for contour"), and `sum_dot ≤ 0.2` for the two other branches (they run roughly opposite).
  - `fusion_corners` — a branch whose end is at most `min_width` wide and whose length is at most `max_width`, at a junction with exactly two others where it lies on the outer side of the turn (`angle1 + angle2 > π`), is deleted; when its end width is not zero the junction point is pulled toward the corner by `0.144 × length × coefficient` (comment: "~14% for a square, almost 0 for a gentle curve").
  - `remove_bits` — a zero-width-ended branch no longer than 1.5 × `max_width`, at a junction with two or more others, is deleted when its length ≤ (largest width of the others at the junction + `min_width`).
  - `concatenate_polylines_with_crossing` — "now we select the most 'strait line' choice when we merge with an other line at a point with more than two meet": for each open end the partner with the largest |cosine| between end directions is chosen, with **no minimum**; at the joint the width is clamped down to the neighbours' because "intersections may create over-extrusion because the included circle can be a bit larger".
  - `extends_line` — a free end not on the boundary is extended along its last segment (taken at least one resolution long) by up to `max_width` to the first hit on the contour or a hole.
  - Left as a comment: "TODO: reduce the flow at the intersection ( + ) points on crossing?"; and "don't pull, it distords the line if there are too many points".

**Covered-length, reach and length rules** — P1 (KQ4), C1 (KQ3), E2 (KQ5), N1 step 3 (KQ4).

**Reconstruction-based pruning** — M4 and M5 (KQ5). The M4 author notes it "cannot combine with other pruning method because the reconstruction map is not updated in other approach".

**Discrete curve evolution** `[V]` (as summarised in M6's appendix) — repeatedly replace the pair of consecutive contour edges with the smallest `K = β·l1·l2 / (l1 + l2)` (β turn angle, l normalised lengths) by one edge, until no K is below the stop value; the contour "noise … generates a lot of redundant skeleton branches" and disappears after simplification — [arXiv 1409.2104](https://arxiv.org/abs/1409.2104).

**Thinning bias** `[V]` — a thinned skeleton is displaced where the contour angle is under 90°; P3 corrects it during thinning — [arXiv 1802.05902](https://arxiv.org/abs/1802.05902).

**Scale-space view** `[V]` (abstract and section headings only) — removing skeleton parts in a fixed order simplifies the shape hierarchically; their branch pruning is constrained to preserve homotopy — [arXiv 2503.03450](https://arxiv.org/abs/2503.03450).

**Only second-hand** `[S]`
- Scale axis transform (Giesen, Miklos, Pauly, Wormser 2009): grow every medial ball by a factor s, take the medial axis of the union, shrink radii back by 1/s.
- λ-medial axis and its discrete form (Chaussard, Couprie, Talbot 2011): keep axis points whose nearest boundary points cannot be enclosed in a ball of radius below λ.
- Bai, Latecki & Liu 2007: prune skeleton points whose generating boundary points fall on the same segment of the DCE-simplified contour; a secondary source says a stop parameter of at least 3 vertices is needed.
- Erosion thickness / extended grassfire; bone graphs: "identifying and regularizing the ligature structure of a medial axis" gives "a more stable notion of an object's parts" — [Semantic Scholar record of Macrini et al. 2011](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1016/j.cviu.2010.12.011?fields=title,tldr).
- Ligature as described by M6 `[V]`: ligature and semi-ligature "serve as the 'glue' between parts, where a ligature related to two m− points defines a limb or a neck and a semi-ligature related to a single m− point divides a tail from the main body" — [arXiv 1409.2104](https://arxiv.org/abs/1409.2104).

**Junction position**
- `[V]` Soft Sight merges split nodes at the midpoint and measures arm directions one radius out (KQ1). `[V-sum]` N1 intersects the selected centre lines (KQ4). `[V]` P1 relocates valence-3 vertices from mid-arm points (KQ4). `[V-code]` M3 pulls the node 14.4 % toward a corner. `[V]` C1 and P3 merge adjacent junction pixels into one junction.

### Inferences

- `[?]` Vector contour → Voronoi axis is preferable to thinning at 10 px/mm. A 0.4 mm line is 4 px wide; thinning error is ±1 px and biased at concave corners, which is where every junction anchor lives. Every production system read here (M1, M2, M3) and both embroidery re-implementations (E2 uses a 160-cell grid ridge, E3 the polygon itself) work from the outline, not from a thinned bitmap.
- `[?]` On a Voronoi axis every edge knows its two generating boundary elements, so the three classes fall out without tuning: both generators are opposite boundary runs with slow radius change → stroke (regular); at least one generator is a concave corner → ligature (junction glue); generators are neighbours at a convex corner → corner spur. The bisector angle (135°) and the concavity threshold (20°, M6) are the only numbers.
- `[?]` Recommended numbers when starting from these sources: regular if the two sides are within 45° of parallel (M1 paper; tighten toward 10–20° if folds are mis-read as strokes); spur removed if its reach beyond the junction disc is under one local width or ≥ 75 % of it is covered by other branches (E2, P1); junction nodes merged if they share anchors (S1).

### Gaps

- λ-medial axis, scale axis transform, Bai–Latecki pruning, Telea–van Wijk, erosion thickness, bone graphs: primary texts not read (hosts not allowed); no recommended thresholds can be quoted from them.

---

## KQ7. Open-source code that splits shapes into satin columns or strokes

### Takeaway

**Ink/Stitch has no automatic junction logic**: the person supplies rungs and "bridges", and hidden rails are straight lines. The only open code found that decides junctions for satin automatically is **OpenStitch**, with two separate mechanisms (straight bars by run-length voting; one main stroke plus arms that run into it with an overlap), each with printed constants and documented failures, and **StitchFoundry**, which slits a shape at sharp inside corners so pieces abut. PEmbroider has none. No newer project (to December 2026) with junction logic was found by search.

### Cited findings

**Ink/Stitch** `[V-code]` — local copy @ `17704fb6` ([repo](https://github.com/inkstitch/inkstitch))
- *Fill to Satin* (`lib/extensions/fill_to_satin.py`) is user-guided. Rungs drawn by the person cut the fill outline into sections. A stroke lying wholly inside the fill and crossing rungs is a "bridge": it names the two rungs to be joined across a junction. The hidden rails across the junction are **straight lines** between the rung/outline intersection points of the two rungs (`LineString([points1[0], points2[0]])` and `[points1[1], points2[1]]`, swapped if they cross); if a real outline section exists on one side it is used there and a straight line on the other. A rung touching the outline once marks a bridge end at an open end.
- End sections (one rung): the section is simplified by 0.5 and its rails are the first 40 % and the last 50 % of its length; an option skips end sections.
- Sections with more than two rungs that are not bridged are ignored — the code comment says the user "will see some sort of gap, they can close it manually".
- *Auto-route satin* (`lib/stitches/auto_satin.py`, `lib/stitches/utils/autoroute.py`): each satin is diced into 1 mm pieces as graph edges; missing connections are added as jumps of least total length (`nx.k_edge_augmentation`); the path is a shortest path from start to end with depth-first detours; an edge met twice is sewn first as a running stitch under the place where satin will come ("underpathing") and as satin on the second visit; centre-walk underlay repeats are forced even.
- *Stroke to satin* (`lib/elements/utils/stroke_to_satin.py`): KQ5.

**OpenStitch — straight bars** `[V-code]` — [`columns.rs`](https://github.com/cristianonescu/OpenStitch/blob/main/crates/openstitch-digitize/src/columns.rs) @ `73a9604`. Purpose stated in the file: PE-DESIGN 11.50 sews T, H, E, F, L "the T's bar across at 90°, its stem at 0°", "where one Auto satin column through the whole letter fans its stitches around the junctions".
1. For each ink pixel and each of four directions (0°, 90°, ±45°), measure the run of ink through the pixel. Each side counts at most 1 stroke width (`REACH = 1.0`) "so the measure stays local: a long chord from one bar's corner through a junction into another bar does not outweigh the bar the pixel lies in". A diagonal must be 1.1 × longer to win (`DIAGONAL`). On a tie, "the longer whole run wins (a stem's pixel beside a crossbar belongs to the stem when the stem is the longer)".
2. Two 3 × 3 majority passes smooth the label boundaries.
3. Connected pixels of one direction form a piece; pieces under 0.25 × width² (`SMALL`) go to the neighbour sharing the most border, smallest first.
4. The split is used only if **every** piece covers ≥ 0.8 of its bounding box along its direction (`RECTANGULAR`); otherwise the region is "curved" and gets one column with rungs (KQ5). Pieces are grown by one pixel into each other "so neighbouring satins meet without a gap".

**OpenStitch — main stroke plus arms** `[V-code]` — [`skeleton.rs`](https://github.com/cristianonescu/OpenStitch/blob/main/crates/openstitch-design/src/skeleton.rs) @ `73a9604`, functions `derive`, `branches`, `split`, `arms_from` and helpers
1. `derive`: sample the region on a grid of about 160 cells along its longer side; the centre line "runs between the two cells farthest apart through the region, along the path that keeps furthest from the outline"; an end running into a corner is trimmed back (at most a quarter of the line) and reaches out again; "Branches are not followed: a Y gives its longest stroke."
2. `arms_from`: cells at least one cell inside the outline and more than 0.75 cell outside every existing column are "uncovered"; an uncovered part is an arm when it reaches out at least `max(2 × its largest clearance, 3 cells)`. The arm's column runs "from that arm's tip along its ridge into the column it leaves, ending `join_overlap` mm inside it so the two do not part". For a flat arm end the tip is the most central of the cells within 1.5 cells of the furthest reach (a corner tip would give a slanted arm).
3. The main column's width, where its chord runs on into another arm, is limited to 2.6 × the distance to the nearest edge.
4. Choice of the main stroke (`split`): if the main turns more than 40° within 1.5 column widths (`STRAIGHT_TURN`, `BEND_WINDOW`) it "bends through a junction … fans there and leaves a gap in the stroke it turns off": straight strokes between free ends are tried instead, longest first, at most 4. If the main narrows to under 0.4 of its median width (`COLLAPSE`, "the V through a Y's arms … leaves the crotch unsewn"), strokes along the ridges between free ends ("a Y's stem and one arm") are tried. **The split covering the region best is kept.**
5. A straight candidate is a line fitted to the middle 70 % of a ridge with at least 60 % of those cells within a third of the stroke's half-width ("a junction pulls the ridge aside for a while"), run on to a sixth of the stroke's width short of the outline. Along a straight main the width is "twice the nearer side of the chord across the region, so where the chord runs on into a junction (a K's legs leave its stem) the column keeps the stroke's own width and line instead of bending and widening into the junction".
6. Trim variants, again chosen by coverage: an arm whose width exceeds 2 × its median (`SPIKE`) is capped to the clearance ("A's left leg past the crossbar … 8.7 mm on a 4 mm leg, and the column swallowed half the bar, which then never became a column of its own"); centre-line points turning more than 100° on an arm (`KINK`) or 60° on a main (`MAIN_KINK`) are dropped ("the ridge through a junction pulls one point into it … 2.5 mm off the leg's middle").
7. Joins (`reach_into_joins`): an arm end "runs on until both its edges, not only its centre, lie `overlap` inside that column", up to one own width plus half the joined column's width, staying 0.1 mm inside the outline; if the other column is narrower, "to where its centre lies deepest in it". Reason given: an end square to its own column meeting another at a slant "was only centre-deep and left the outline beside the join unsewn".
8. Free ends (`reach_free_ends`): run on along the end direction to 0.1 mm inside the outline (`END_INSET`), only when the outline is within 3 half-widths (`END_REACH`); "at the outline the end rungs are clipped by the end edge and reach into its corners". Ends placed short of the outline had "left a flat end unsewn (K's stem top) and a slanted end's corners".
9. No arm found but sharp inward corners (N, M, W): an inward corner turning at least 100° (`NOTCH_TURN`; "an L's 90° inside corner is not one") is a notch where two strokes meet. The outline is cut there by carrying one of the notch's two edges "straight on across the region to the far outline (the more upright one …)", at most 8 pieces; each piece gets its own column, and each end near a cut is "carried across it `overlap` and half its width into the next piece". Reason: "The column derived through the whole letter fans across its acute corners (W at 25 mm: rendered IoU 0.70, gaps up to 9 mm)".
10. Stars: when the single column would be wider than 10 mm and the outline alternates at least 3 tips and 3 notches each turning ≥ 30°, one column per point along its kite (tip, two notches, centre = mean of the notches), "from the tip to the centre, the neighbours overlapping".

**StitchFoundry** `[V-code]` — [`poly.rs`](https://github.com/StitchFoundry/StitchFoundry/blob/main/crates/sf-core/src/geom/poly.rs) @ `85e9c31`
- `split_branches`: "Cuts a region without holes at its sharp inside corners, where strokes join (a 'b''s stem and bowl, the arms of a 'T'), into simpler pieces satin can turn along". An inside corner turning ≥ 50° (`SHARP`) is slit to the **nearest** boundary sample that is more than 0.6 × thickness away along the outline, at most 1.5 × thickness away in a straight line, within about 80° of the corner's bisector (`dot > 0.17`), with the segment inside the shape and not crossing the outline. Thickness is the largest inscribed circle's diameter. The slit is 0.02 mm wide; pieces abut, no overlap. "Smooth inside curves are left alone." The unit test expects a T to give 3 pieces.
- `split_holes`: each hole is slit through on both sides along the one of 18 directions (every 10°) "that crosses the least material, so the seams fall where the shape is thinnest" (an O becomes two curved columns).

**PEmbroider** `[V-code]` skim — [repo](https://github.com/CreativeInquiry/PEmbroider) @ `aac9d06`: "satin" is a raster zig-zag hatch; the "spine" hatch thins the mask and sends stitches from the skeleton toward the outline; no pairing or junction decision anywhere.

**Unchanged since the earlier note** — vectorcraft-stitch is still at `7232e8b`, Kadwood/lilo at `c82a9d7` (remote heads checked 26 Dec 2026).

### Inferences

- `[?]` OpenStitch's history (issue numbers in the comments) is a list of what goes wrong when a single centre line is pushed through a junction: fan gaps at a bend, collapse in a crotch, width spike that swallows a crossbar, ridge pulled off the leg's middle, ends only centre-deep. Each was patched with a constant. A design that never measures inside the junction zone avoids all five at once.
- `[?]` Two families exist for the stopping arm: **abut** (B1, E3, the straight-bar splitter) and **run in with overlap** (E2 arms, C2 caps). The sources for pro practice in the other notes ask for overlap; E2 shows the overlap must be measured at the arm's two edges, not its centre.
- `[?]` "Choose by coverage" is the only decision rule in E2 that never needed a patch.

### Gaps

- embroidermodder / libembroidery were not examined.
- A University of Ottawa thesis surfaced by search (`ruor.uottawa.ca`) could not be opened; its topic is unconfirmed.

---

## Side by side: the junction decision in each source

| Source | Direction and width measured where | Which pair continues | Veto | Arm without partner | Hidden edge of the through stroke |
|---|---|---|---|---|---|
| S1/S2 Soft Sight `[V]` | arm direction one radius from the node; anchors on contour concavities | "energy minimization" over all pairings; thickness, angle, contour continuity named, no formula | rebuilt boundary leaving the shape | not stated | "connect" anchor to anchor, shape not stated |
| N1 Disney `[V-sum]` | outside a circle of one stroke thickness; samples every r | smallest stroke angle first | stroke angle > 50° | "sink into the junction" | not applicable (centre lines only) |
| C1 Chan `[V-code]` | 3 stroke widths along the arm | smallest turning angle first, each arm once | within π/8 of 90° | ends at the junction | not applicable |
| P1 `[V]` | frame field over all ink pixels | strokes of the same field direction | — | pruned if < 25 % (or < 1 px) of it lies outside the others | not applicable |
| P2 `[V-code]` | candidate curves between key points | least-energy set that covers every ink pixel | — | — | not applicable |
| B1 Brother `[V-sum]` | outline segments adjacent to the cut | the figure whose edge the cut continues `[?]` | cut deviating ≥ 30° at an end (then nearest fallback) | abuts on the cut | straight line, nearest qualifying vertex |
| C2 makemeahanzi `[V-code]` | outline tangents 3 and 15 samples (of 1000) from the cut | pass-through if tangents continuous (cos > 0.89 and > 0.97) | — | clipped stroke gets a rebuilt cap | cubic Bézier along tangents, handle ≤ 30/1024 em |
| E1 Ink/Stitch `[V-code]` | person draws rungs and bridges | person | — | section ignored | straight line between rung ends |
| E2 OpenStitch bars `[V-code]` | run length within 1 width each side | longer bar owns the junction pixels | pieces not ≥ 0.8 rectangular → no split | abuts (1 px grown) | piece boundary |
| E2 OpenStitch arms `[V-code]` | grid ridge; main re-measured from the nearer side | longest stroke; straight or ridge alternatives; best coverage wins | main turning > 40° in 1.5 widths or collapsing < 0.4 | runs into the host until both edges are overlap-deep | host keeps "its own width and line" (one-sided width) |
| E3 StitchFoundry `[V-code]` | outline corner | — (cuts every sharp inside corner) | corner < 50° | abuts on the slit | slit to nearest boundary point ≤ 1.5 thickness |
| M3 SuperSlicer `[V-code]` | last segment of each polyline | largest \|cos\| between end directions, no minimum | — | ends; extended to the contour if a free end | not applicable; width clamped at the joint |
| M6 short-cut rule `[V]` | simplified polygon | — (cuts, not pairs) | cut not near-orthogonal to the axis; both sides shrinking | — | straight cut between concavities, shortest first |


---

## What I would build

For the black ink of cartoon and mascot drawings (outlines of varying width, fold wedges growing out of an outline, detail lines, hubs) and for letter shapes. Lengths are given in local stroke widths (w) or radii (r) wherever a source allows, because "Absolute threshold values … do not work in all resolutions" (C1); at 10 px/mm, 1 px = 0.1 mm.

Every number below carries its source. Items marked `[?]` are my own choices and are the ones to calibrate first.

### Five rules the design follows

1. **Measure nothing inside the junction zone.** Direction, width and taper of an arm are taken outside a circle of one local stroke thickness around the junction (N1), one radius or more out (S1), over about three widths (C1). The skeleton inside the zone is discarded and rebuilt after the decision (N1, P1, E2).
2. **Anchors are concave contour points.** A junction with n arms has n contour concavities between consecutive arms (S1); the polygon through them is the junction zone, and every hidden edge starts and ends on them (S1, B1, C2, M6).
3. **A stroke is a matching.** Each arm joins at most one other arm at a junction (C1); arms left over stop there (N1 "sink into the junction").
4. **The through stroke keeps its own line and width; the stopping arm runs into it.** One-sided width through the junction (E2); arm extended until both of its edges are an overlap deep inside the host (E2).
5. **Accept by coverage, otherwise do less.** A decomposition is kept only if its columns cover the ink (≥ 0.9, E2 and the earlier note's C3); among alternatives the one covering most wins (E2, P2).

### Steps

**Step 1 — Ink mask to outline.**
Remove specks (S1 drops objects under 6 px at 300 dpi) and holes of fewer than 4 background pixels (P1). Extract a sub-pixel outline and simplify it with a tolerance of 0.02 × thickness clamped to 0.01–0.05 mm (E3), i.e. at most half a pixel here. Mark **concave points**: outline turning toward the ink by at least 20° (M6); call them *sharp* at ≥ 50° (E3) and *notches* at ≥ 100° (E2).

**Step 2 — Medial axis from the outline, with each axis edge remembering its two generating outline elements.**
Use a Voronoi axis of the outline rather than thinning (KQ6 inferences; P3 on thinning bias; P1 on the unreliability of one-pixel skeleton junctions). `[?]` With SciPy this can be the Voronoi diagram of outline samples spaced about half a pixel, keeping ridges inside the ink; each ridge knows its two generating samples.
Label every axis edge:
- **regular** — generators on opposite outline runs and the two sides within 45° of parallel, i.e. `|ΔR| < |ΔD| · sin(22.5°)` (M1's 135° bisector angle; the CuraEngine code direction, not the printed inequality);
- **glue** — at least one generator is a concave point (ligature or semi-ligature as described in M6) `[?]`;
- **spur** — generators are neighbours at a convex corner, radius falling to zero (the slicer "bits", M3).

**Step 3 — Clean the graph.**
- Delete spurs. Before deleting, record the two outline corners they point at: they are the end corners of a square stroke end (S1 serif rule; M3 pulls the node toward the corner).
- Delete a regular end branch whose reach beyond the discs of the rest is under `max(2 × its own largest radius, 3 grid cells)` (E2; its cell is 1/160 of the shape — use about 3 px here `[?]`), or of which ≥ 75 % lies inside those discs (P1 code; the paper says keep only if more than a quarter, or a pixel, lies outside). Edges ≤ 0.71 w are noise (C1).
- Merge two junction nodes joined by a short edge when they map to the same two concave anchors, or when no anchor exists on either side of the edge and the edge is shorter than the anchor search distance (S1; search distance about 2–6 radii by my reading of the garbled formula). Overlap of the two discs alone is not enough (S1).
- Never delete a branch between two junctions on length alone (P3).

**Step 4 — Junction zones and arms.**
A zone is a connected group of glue edges and merged nodes. Its radius ρ is the largest axis radius inside it, enlarged until zones of neighbouring junctions no longer overlap (N1). Its anchors are the concave points between consecutive arms; search each sector for the nearest concave point whose bisector points into the sector (S1). A sector with no concave point is a smooth merge: note it (it makes any cut there a weak, one-concavity cut — M6).
For every arm record, from the stretch between ρ and ρ + 3 w along it: tangent direction, median width, taper (width change per length), and length to its far end.

**Step 5 — Two cheap priors before any geometry** `[?]` (my addition; not from a source read here).
- *Bridge test.* In the cleaned axis graph, an arm that is a bridge (removing it disconnects the graph; the same background face lies on both its sides) is a line drawn *into* a face: a fold, wrinkle or detail line. An arm on a cycle separates two faces: an outline.
- *Same colour on both sides.* In a coloured picture, an ink branch with the same fill colour on its two sides is a detail line even when it is not a bridge.
At a junction where exactly two arms are outline-like and the rest are detail-like, the two outline arms are the through stroke without further testing, provided they pass the vetoes of step 6. This is the direct answer to "a fold growing out of the outline is mistaken for the outline": the two are different topologically before they are different geometrically.

**Step 6 — Pairing at each junction.**
For every pair of arms (i, j) compute the deflection θ (0° = straight through) from the two tangents of step 4, the width ratio q = max(w_i, w_j) / min(w_i, w_j), and the taper mismatch.
- Vetoes: θ within 22.5° of 90° — a T (C1); θ > 135°, i.e. lines meeting at under 45° (S1: sewing continuously round such a point gives "sparseness on one side … bunching or overstitching on the opposite side"); the joined column would leave the ink (S2 "occluded boundary protrusion"); `[?]` q > 2 (the closest printed number is E2's "2 × the median is a spike across a junction").
- Clean continuation: θ ≤ 40° (E2: a column turning more than 40° within 1.5 widths "bends through a junction"). `[?]` Between 40° and 67.5° allow the pair only if nothing better exists and step 13 accepts it.
- Order: sort admissible pairs by cost, smallest first, and accept a pair when both arms are still free (C1, N1). `[?]` Cost = θ/40° + ln(q)/ln(2) + taper mismatch term; on a near tie prefer the pair giving the longer stroke (E2 bars: "the longer whole run wins"; E2 arms: main = longest stroke; A1: straightest first).
- Crossing test for four arms: if both opposite pairs are admissible, it is an X and both strokes go through (S1 FIG. 10; P1). On outline data the same decision can be cross-checked with C2's tangent test (cosine > 0.89 on both sides and > 0.97 on one).
- Diagnostic only: N1's T-versus-Y test on the three pair curvatures.
Arms left unpaired stop at this junction.

**Step 7 — Geometry of the through stroke.**
- Centre line: drop every axis point inside the zone and bridge the two arm centre lines with a smooth curve fitted from outside (N1); remove any remaining point where the line turns more than 60° (E2 `MAIN_KINK`).
- Width through the zone: twice the distance to the **nearer** side (E2 `along_line`), never more than 2.6 × the clearance (E2), never more than the widths just outside the zone (M3 clamps the joint width to its neighbours because the inscribed circle at a junction "can be a bit larger").
- Rails: where the outline exists, follow it. Across the mouth of each stopping arm, between that arm's two anchors: a **straight segment** if it deviates less than 30° from the outline's direction at both ends (B1); otherwise a cubic Bézier leaving each anchor along the outline tangent measured away from the corner, with handle length `min(distance to the intersection of the two tangent lines, cap)` (C2; `[?]` cap = chord length). Reject and fall back to the straight chord if the curve leaves the ink (S2). For an X both rails of each stroke are rebuilt this way (S1).

**Step 8 — Stopping arms.**
The arm's column is built from its far end to its mouth (the chord between its two anchors), then extended along its own direction until **both rail ends** lie the join overlap inside the host column — at most one own width plus half the host's width; if the host is narrower than the arm, to where the arm's centre is deepest in the host (E2 `reach_into_joins`). Join overlap: 0.3 mm (earlier note, C3). Width spikes above 2 × the arm's median near the mouth are capped to the clearance (E2 `capped`), and centre-line points turning more than 100° are dropped (E2 `KINK`).
A weak mouth (one concave anchor only) is a separate arm only if the width contrast across it is at least 2 × (M6 `th2`); otherwise the "arm" is the host getting wider and is left in the host.

**Step 9 — Junctions with no acceptable pair.**
- Two arms at a corner (L, V): two columns that meet at the corner; cut along one arm's edge carried straight across (E2 notch rule) when the inside corner turns ≥ 100°; below that keep one column and let step 12 decide.
- Three arms, none pairable (symmetric Y): try each "stem plus one arm" as the main stroke along the ridge and keep the one that covers most (E2 `ridge_mains`); the third arm stops into it.
- Many pointed arms round a broad centre whose single column would exceed the satin width limit: one column per point along its kite (tip, two notches, centre), neighbours overlapping (E2; their limit is 10 mm).
- Straight block letters (T, H, E, F, L): the run-length vote of E2 `columns.rs` (reach 1 w each side, longer run wins, pieces ≥ 0.8 rectangular) gives bar across / stem butting, which is how PE-DESIGN's Auto Punch was measured to sew them.

**Step 10 — Free ends.**
Extend the centre line along its end direction to 0.1 mm inside the outline when the outline is within 3 half-widths (E2); S1 extends by an amount proportional to the local thickness, the slicer code by up to the maximum width (M3). End rail anchors: the pair of outline vertices near the closest vertex (within twice its distance, at most four vertices either side) whose connecting direction is closest to the end normal and whose separation is closest to the local thickness (S1); clip the end rungs to the end edge so they reach the corners (E2). An outline angle under 30° at the tip is a point: both rails end at the same vertex (S1). Two short spur-like branches at an end joined by a single outline segment are a serif or a square end, not arms (S1).

**Step 11 — Stroke, blob or too thin: per branch, not per object.**
S1 decides per object and names that as a limit. Per regular branch: satin if its median width is inside the satin range and it is at least as long as the earlier note's limits require (≥ 2 × its width; ≥ 8 widths before a branching stroke is split). A stretch wider than the limit is tolerated up to 1.5 × the limit and no longer than 2 × the median width (earlier note, C2); beyond that it is a blob: cut it from its arms with short-cut-rule cuts — concave anchors, cut within 20° of square to the arm, shortest first, at most two cuts per anchor (M6) — fill the blob, and run the arms into it with the join overlap.

**Step 12 — Rungs and column checks.**
Rungs square to the smoothed centre line every 0.75 mm; drop a rung that crosses the previous one or is longer than 2.5 × the largest width (E2 `rungs`). Break a column in two where it turns more than 40° within 1.5 widths and no straighter alternative exists (E2), and always where lines meet at under 45° (S1); the stroke that continues is extended, the other shortened (S1, no amounts printed — use step 8's overlap).

**Step 13 — Accept by coverage.**
For each junction cluster build the best matching and its nearest alternatives (the next pair choice; "main plus arms" from step 9). Rasterise the columns as the satin would lie (quadrilaterals between rungs — E2 `covered`) and compare with the ink in the cluster's neighbourhood. Keep the alternative covering most; require ≥ 0.9 (E2 `COVERED`; C3's IoU ≥ 0.9). Also require that every column adds ink no other column covers (P2 drops a curve adding ≤ 2 px; P1's 25 % rule). If nothing reaches 0.9, do not split: one column for the whole piece if it is a clean single stroke, else fill. OpenStitch reports that splitting below its limits lowered likeness to the picture (earlier note, C3).

**Step 14 — Sewing order.**
Run out along a branch in running stitch and satin back (S1), or Ink/Stitch's route (first pass under the future satin as a running stitch, second pass satin); choose the order with the least "interruption" of long columns (S1). Not researched further here.

### Thresholds in one table

| Quantity | Value | Source | Status |
|---|---|---|---|
| speck removal | < 6 px at 300 dpi | S1 | printed |
| pinhole fill | < 4 background px | P1 | printed |
| outline simplification | 0.02 × thickness, 0.01–0.05 mm | E3 | printed (code) |
| concave anchor | turn ≥ 20° | M6 | printed |
| sharp inside corner / notch | ≥ 50° / ≥ 100° | E3 / E2 | printed (code) |
| regular axis edge | sides within 45° of parallel (135° bisector) | M1 paper; CuraEngine ships 10° | printed; choice between them `[?]` |
| spur / stub removal | reach < max(2 × own radius, 3 cells); or ≥ 75 % covered; or ≤ 0.71 w | E2; P1 code; C1 code | printed |
| node merge | same two anchors; edge shorter than search distance | S1 | printed, distance formula reconstructed `[?]` |
| junction zone radius | local stroke thickness, grown if zones overlap | N1 | printed |
| arm measuring window | from the zone edge over 3 widths | S1 (one radius out), C1 (3 widths), N1 (1, 2, 3 widths) | printed |
| T veto | deflection 67.5°–112.5° | C1 code | printed |
| sharp-meeting veto | lines meeting at < 45° | S1 | printed |
| clean continuation | ≤ 40° within 1.5 widths | E2 | printed (code) |
| grey zone 40°–67.5° | allow if coverage accepts | — | `[?]` |
| width ratio veto | > 2 | E2 `SPIKE` as nearest printed number | `[?]` |
| pair cost weights | θ/40° + ln q / ln 2 + taper | — | `[?]` |
| candidate stroke angle | reject > 50° on the fitted curve | N1 | printed, not directly transferable (KQ4) |
| X pass-through cross-check | tangent cosine > 0.89 and > 0.97 | C2 | printed (code) |
| hidden rail, straight | deviation < 30° at both ends, nearest | B1 | printed |
| hidden rail, curved | Bézier along tangents, handle ≤ min(intersection distance, cap) | C2 (cap 30/1024 em) | printed; cap here `[?]` |
| through width | 2 × nearer side; ≤ 2.6 × clearance | E2 | printed (code) |
| kink removal | > 60° on a main, > 100° on an arm | E2 | printed (code) |
| arm run-in | both edges overlap-deep; ≤ 1 own width + ½ host width | E2 | printed (code) |
| join overlap | 0.3 mm | earlier note C3 | printed (code) |
| weak-mouth arm | width contrast ≥ 2 × | M6 | printed |
| free-end reach | to 0.1 mm inside the outline if within 3 half-widths | E2 | printed (code) |
| pointed tip | outline angle < 30° | S1 | printed ("such as") |
| end anchor search | ≤ 2 × nearest distance, ≤ 4 vertices a side | S1 | printed |
| rung spacing / rejects | 0.75 mm; crossing; > 2.5 × max width | E2 | printed (code) |
| straight-bar split | reach 1 w, small piece < 0.25 w², rectangular ≥ 0.8 | E2 | printed (code) |
| star split | single column > 10 mm; tips and notches ≥ 30°, ≥ 3 each | E2 | printed (code) |
| hole slit | thinnest of 18 directions | E3 | printed (code) |
| blob cut | cut within 20° of square, shortest first, ≤ 2 per anchor | M6 | printed |
| acceptance | cover ≥ 0.9; each column adds ink of its own | E2, C3; P1, P2 | printed |

### Why this should end the outline-versus-fold confusion

- `[?]` The confusion comes from deciding on skeleton branches at the junction, where the ridge is pulled toward the fold, the width chord spans both shapes, and the outline's two halves no longer look like one stroke — exactly the five failures E2 documents. Steps 4 and 7 remove the cause instead of thresholding the symptom.
- `[?]` A fold wedge differs from the outline in three independent ways, each tested outside the junction: it is a bridge or has the same colour on both sides (step 5); its width or taper differs from both outline halves (step 6); and cutting it off leaves a column pair that covers the ink better than any pairing that turns the outline into the fold (step 13). Any one is enough; all three failing means the drawing really is ambiguous, and then the fallback is "do not split".
- `[?]` A fold as wide as the outline that leaves it tangentially on a cycle with different colours either side is the residual hard case. There the only evidence is which pairing gives the longer, straighter stroke; the design picks that and records low confidence, which is the place for a human or a vision-model check rather than another constant.

### What the sources say not to do

- Do not detect split junction nodes by disc overlap alone (S1).
- Do not push one column round a bend of more than about 40° in 1.5 widths, or through a meeting of lines under 45° (E2, S1).
- Do not take a stroke's width from the full chord at a junction (E2: 8.7 mm on a 4 mm leg), nor its centre from the ridge there (2.5 mm off).
- Do not end an arm where its centre reaches the host; its edges will be short (E2).
- Do not trust a local, one-pixel-skeleton junction decision (P1, N1), and do not expect a purely local rule to be right everywhere (N1: "bound to fail due to inherent ambiguities").
- Do not use absolute pixel thresholds (C1).
- Do not split when the pieces cover less than 0.9 of the shape or the stroke is shorter than about 8 widths (E2 / earlier note C3).
- Do not prune branches between two junctions by length (P3).
- Do not cut parallel-sided wiggles into parts (M6).

---

## Could not be read

**Blocked by this session's network allow list** (the proxy refused the host; nothing was tried around it). Allowing these hosts in the environment's network settings would let the documents be read:

| What | Where | Host to allow |
|---|---|---|
| StrokeStyles accepted version, supplement, project page (KQ2 — the main gap) | `https://eprints-gro.gold.ac.uk/31944/1/strokestyles-opt.pdf`, `https://research.gold.ac.uk/id/eprint/31944/3/supplementa-optl.pdf`, `https://doc.gold.ac.uk/autograff/post/papers/strokestyles_2022/` | `eprints-gro.gold.ac.uk`, `research.gold.ac.uk`, `doc.gold.ac.uk` |
| Noris et al. 2013 paper | `https://la.disneyresearch.com/wp-content/uploads/Topology-Driven-Vectorization-of-Line-Drawings-Paper.pdf` | `la.disneyresearch.com` (or `disney-animation.s3.amazonaws.com`) |
| Favreau et al. 2016 | `https://hal.inria.fr/hal-01309271/document` | `hal.inria.fr` |
| Puhachov et al. 2021 paper | `https://dspace.mit.edu/handle/1721.1/146336` | `dspace.mit.edu` |
| Discrete λ-medial axis (Chaussard et al.) | `https://perso.esiee.fr/~chaussaj/Files/Publications/Journal/Robust_Skeletonization_lambda_medial_axis.pdf` | `perso.esiee.fr` |
| Scale axis transform (Giesen et al.) | EPFL Infoscience record | `infoscience.epfl.ch` |
| Skeleton pruning by contour partitioning (Bai, Latecki, Liu) | author page | `cis.temple.edu` |
| Telea & van Wijk 2002 | `https://webspace.science.uu.nl/~telea001/uploads/PAPERS/VisSym02/dskel.pdf` | `webspace.science.uu.nl` |
| Bone graphs (Macrini et al. 2011) | `http://www.cs.toronto.edu/~sven/Papers/CVIU2011a.pdf.reprint` | `www.cs.toronto.edu` |
| Erosion thickness / extended grassfire | `https://www.cs.wustl.edu/~taoju/research/et.pdf` | `www.cs.wustl.edu` |
| Wang, Jiang & Liu 2022 (stroke extraction with templates) | `https://zenodo.org/records/6993655/files/PR_2022.pdf` | `zenodo.org` |
| Older stroke-extraction reports | `https://mmlab.ie.cuhk.edu.hk/2003/ICCV03_Character.pdf`, `https://kogs-www.informatik.uni-hamburg.de/publikationen/pub-herzog/TR-Stroke-Extraction.pdf`, `https://ir.lib.nycu.edu.tw/bitstream/11536/1993/1/A1995QR65900002.pdf` | `mmlab.ie.cuhk.edu.hk`, `kogs-www.informatik.uni-hamburg.de`, `ir.lib.nycu.edu.tw` |
| Stroke segmentation with discs ("Pearling"), EG 2022 boundary-based vectorisation of thick lines | `https://www.scitepress.org/Papers/2008/23408/23408.pdf`, `https://diglib.eg.org/bitstream/handle/10.1111/cgf14485/v41i2pp433-445.pdf` | `www.scitepress.org`, `diglib.eg.org` |
| A University of Ottawa thesis that surfaced in a satin/medial-axis search (topic unconfirmed) | `https://ruor.uottawa.ca/bitstreams/1dd9cbf6-9804-4eae-9490-23393f3aa740/download` | `ruor.uottawa.ca` |

The allow list contains a page-reader relay (`r.jina.ai`). I did not use it to reach hosts that are themselves not on the list, because that would defeat the list; if the owner is content with that route, the documents above could probably be read through it.

**Behind publisher walls (not attempted):** Cao & Tan, ICPR 2000; Liu, Kim & Kim, Pattern Recognition 34(12), 2001 (DOI 10.1016/S0031-3203(00)00165-5); Lee & Wu, Pattern Recognition 31(6), 1998; Fan & Wu, Pattern Recognition 33(11), 2000; Su, Cao & Wang, IJDAR 2009 (DOI 10.1007/s10032-009-0085-9); Xu et al. 2016 (ACSE); Rocha & Bernardino, PAMI 1998 (DOI 10.1109/34.677264); Zou & Yan, IEEE SMC-B 2001 (DOI 10.1109/3477.931528). The Semantic Scholar API returned no abstracts for these.

**Bot check:** a direct download of [US 6,397,120](https://patents.google.com/patent/US6397120B1/en) was answered with Google's "Sorry…" page. I did not retry; that patent and all other Google Patents pages except US 6,804,573 were read only as fetch-tool digests (`[V-sum]`), which cap verbatim quotes and each cover 100,000 characters of the page.

**Read only in part:** the second halves of US 2004/0243274 and US 9,200,397; the last 26,000 characters of US 12,417,570; the last 17,600 characters of US 8,766,982; the description of DE 41 01 123 beyond what the digest reported; the claims of US 6,397,120 (not on the page as served). Equations in the patents (Soft Sight's search distance, N1's equations 1–6) are corrupted or missing in the page text; the original images are on a host that is not allowed (`image-ppubs.uspto.gov`).

**Not found:** released StrokeStyles code or a StrokeStyles patent; the original makemeahanzi stroke extractor (the repository's full history holds data and the cap fixer only); any page using the terms PBOD or BBOD; any open-source project newer than those listed with automatic satin junction logic.

**Not examined:** embroidermodder / libembroidery; StrokeStrip (no junction handling expected, `[?]`).
