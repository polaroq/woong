# Textile / clothing-science literature on machine embroidery quality — what a digitizing program can reuse

Evidence tags used on every claim: **[V]** read in the paper's full text by me, **[A]** from the abstract only, **[S]** from a search excerpt or another paper's citation only, **[?]** my own inference or arithmetic.

**How this sweep was done and its hard limits (read this first).**
- Sources that could be reached from this session: koreascience.kr (full text), mdpi.com (full text), the Semantic Scholar bulk API (4,403 embroidery records with abstracts, filtered locally), Crossref (abstracts), and web search excerpts.
- Sources that could NOT be reached (blocked by the session's network settings): epubl.ktu.edu and matsc.ktu.lt (the whole Kaunas/KTU group — the single most relevant body of work on embroidered-element accuracy), fashionandtextiles.springeropen.com, jtatm.textiles.ncsu.edu, dergipark.org.tr, emerald.com, sagepub, bunka.repo.nii.ac.jp, CNKI, J-STAGE, doaj.org, api.openalex.org. For those, only abstracts or search excerpts are available, so **the numeric tables of the KTU, Dutta & Chatterjee, Boz, Daukantienė and Sofronova papers are not in these notes**. They are open access; if someone allows those hosts, the URLs are in the bibliography.
- Only **two papers with reusable distortion tables were read in full** (Kang & Ahn 2004; Chang & Park 2019, both Korean). Most of the quantitative content below comes from those two. Everything else is abstract-level direction of effect.
- Semantic Scholar's ordinary search and snippet endpoints returned HTTP 429 throughout; only the bulk endpoint worked. Citation snowballing was therefore not done.
- Not covered on purpose: computer-graphics/automatic-digitizing papers and patents (other researchers).

---

## 1. Bibliography (72 entries)

Read level: FT = full text read, FT-part = parts of the full text read (results sections / keyword passages), A = abstract only, S = search excerpt or secondary citation only, T = title/metadata only (no abstract obtainable).

### 1a. Fabric distortion, dimensional accuracy, shrinkage

| # | Authors, year | Venue | Link | One-line finding | Read | Decision informed |
|---|---|---|---|---|---|---|
| 1 | Kang C-H, Ahn C-S, 2004 | J. Korean Soc. Clothing & Textiles 28(8):1057–1064 | [koreascience](https://koreascience.kr/article/JAKO200411922635149.pdf) | Zigzag (satin-type) embroidery on 11 woven fabrics: shrinkage rises with stitch width 3→5→10 mm, falls with fabric thickness and cover factor, no difference warp/weft/bias | FT | Pull compensation by width and fabric; angle choice |
| 2 | Chang E-J, Park M-J, 2019 | J. Korea Fashion & Costume Design Assoc. 21(3):1–11 | [koreascience](https://koreascience.kr/article/JAKO201928862524018.pdf) | Multi-head machine, 4 wovens + 2 knits: satin shrinks more than step (tatami); knits more than wovens; wider column more; paper backing < alginate film < none | FT | Pull comp by stitch type/width/fabric; stabilizer; satin vs fill |
| 3 | Jucienė M, Radavičienė S, 2012 | Fibres & Textiles in Eastern Europe 20(3):92–97 | [KTU pdf (blocked)](https://epubl.ktu.edu/object/elaba:3194501/3194501.pdf) | In all cases the embroidered pattern's width and area were smaller than the digital design; threads of different linear density/fibre/structure compared | S | Pull compensation exists for every thread |
| 4 | Radavičienė S, Jucienė M, Juchnevičienė Ž, Čepukonė L, Kleveckas T, 2012 | Materials Science (Medžiagotyra) 18(4) | [doi](https://doi.org/10.5755/j01.ms.18.4.3100) | Fabric between needle penetrations buckles; the thread with the largest elastic recovery/elongation produced the largest buckling waves | A | Thread choice vs pull; why satin pulls |
| 5 | Radavičienė S, Jucienė M, 2013 | Proc. Estonian Acad. Sci. 62(3):187–192 | [doi](https://doi.org/10.3176/proc.2013.3.04) | 6 × 60 mm element, Barudan BEVT-Z901CA, 700 spm, polyester thread, warp vs weft: buckling-wave height/shape depends on the fabric's linear filling and porosity | A | Fabric-dependent pull |
| 6 | Radavičienė S, Jucienė M, Juchnevičienė Ž, Čepukonė L, 2014 | Materials Science 20(1) | [doi](https://doi.org/10.5755/j01.ms.20.1.2911) | Round elements filled in different stitch directions on 3 wovens: shape/size did not match the digital image in most cases; stitches converging on the centre leave a hole | A | Radial fills; pull comp; angle |
| 7 | Juchnevičienė Ž, Jucienė M, Dobilaitė V, Sacevičienė V, 2017 | Materials Science 23(2) | [doi](https://doi.org/10.5755/j01.ms.23.2.16095) | 60 × 60 mm square ring, 6 mm contour, three 65/35 PES/cotton fabrics: width closest to design in warp direction; corners wider than segment centres | A | Direction-dependent comp; corners |
| 8 | Juchnevičienė Ž, Jucienė M, Dobilaitė V, Sacevičienė V, 2018 | Materials Science 24(4) | [doi](https://doi.org/10.5755/j01.ms.24.4.18843) | Contour widths 6/10/14/18/22 mm: both outer and inner width inaccurate, differently along warp and weft | A | Pull comp vs width and direction |
| 9 | Juchnevičienė Ž, Jucienė M, Dobilaitė V, Sacevičienė V, 2019 | Autex Research Journal 19(3) | [doi](https://doi.org/10.1515/aut-2018-0047) | Same five widths: embroidered contour widths mostly smaller than designed | A | Pull comp sign |
| 10 | Juchnevičienė Ž, Meškuotienė A, Jucienė M, Dobilaitė V, Sacevičienė V, 2018 | J. Textile Institute | [doi](https://doi.org/10.1080/00405000.2018.1552423) | Measurement method for contour-width deformation: typical negative error ≈ 2.4 % with expanded uncertainty ≈ 3.3 % across the five widths | A | Measurement protocol; size of error |
| 11 | Daukantienė V, Mikelionytė K, 2020 | Autex Research Journal 20(4) | [doi](https://doi.org/10.2478/aut-2019-0046) | Geometry deviation from the digital image depends on filling type (tatami vs satin), stitch density and thread type; embroidering lowers fabric breaking force and elongation | A | Type/density; strength loss |
| 12 | "Inga, Jurgita" (author names as indexed by Crossref; surnames not captured), 2026 | J. Engineered Fibers and Fabrics | [doi](https://doi.org/10.1177/15589250261440928) | Embroidered QR finder patterns: woven and knit-vertical −2 % to +2.6 %, knit-horizontal up to −8.8 %; satin shapes single modules more precisely, tatami keeps overall size; 8.8 mm pattern ≈ 0 % | A | Small shapes; knit direction; satin vs tatami |
| 13 | Zheng, Jin, Qi et al., 2020 | J. Industrial Textiles | [doi](https://doi.org/10.1177/1528083720937289) | Lock-stitch run lines on knit: more uniform in wale direction; shrinkage lower in wale than course; 4 mm stitch + higher needle pre-tension removes floats | A | Run stitch on knits |
| 14 | Sofronova D, Sofronov Y, 2020 | E3S Web of Conferences 207:03004 | [doi](https://doi.org/10.1051/e3sconf/202020703004) | Measured frame positioning dispersion per stitch on X and Y vs step length and machine speed, fabric still hooped (numbers not obtained) | A | Minimum feature size; registration |
| 15 | (author not identified), Bunka Gakuen University bulletin no. 44 | 文化学園大学紀要 服装学・造形学研究 | [bunka repo (blocked)](https://bunka.repo.nii.ac.jp/record/523/files/001031444_04.pdf) | Chemical-lace base stitching on an industrial lock-stitch embroidery machine: shrinkage larger across than along, grows with stitch spacing (up to 35 %) and stitch length (up to 30 %); 180° stitching (hitch stitch) shrinks far more than 0° (perfect stitch); rayon thread itself shrinks ≈ 2 % on wetting | S | Travel direction; free-standing lace |
| 16 | Park J-S, 1974 | J. Korean Home Economics Assoc. | [koreascience](https://koreascience.kr/article/JAKO197411919397968.pdf) | Wash shrinkage of ground fabrics for embroidery by weave (scan; not analysed) | T | — |
| 17 | Lee C-W, 2015 (thesis, cited in #2) | — | via #2 | Running tension rises with needle size, bobbin tension and thread denier; nylon > polyester > rayon top thread | S | Thread/needle vs tension |
| 18 | Hong Y-J, 1988 (thesis, cited in #1) | Hongik Univ. | via #1 | Defect-factor analysis for automatic machine embroidery fabric production in Korea | S | Defect taxonomy |
| 19 | Zhao T-T, 2009 | (Chinese thesis/article) | Semantic Scholar record only | "Research on and implementation of satin stitches compensation for industrial embroidery machine" | T | Pull comp |
| 20 | Yang Y-W et al., 2022 | J. Intelligent Material Systems & Structures | [doi](https://doi.org/10.1177/1045389X211072191) | Shape-memory-polymer clamping fixture gives higher clamping force than the metal frame | A | Hooping (machine side) |

### 1b. Density, weight, stiffness, drape, comfort, strength

| # | Authors, year | Venue | Link | One-line finding | Read | Decision informed |
|---|---|---|---|---|---|---|
| 21 | Dutta A, Chatterjee B, 2020 | Fashion and Textiles 7:36 | [doi](https://doi.org/10.1186/s40691-020-00225-6) | Linear regression for warp-way flexural rigidity of embroidered shirting from base rigidity, thread breaking load and tex, stitch density, mean stitch length, mean stitch angle; influence ranking: density > length > angle | A | Stiffness budget; density cap |
| 22 | Dutta A, Chatterjee B, 2020 | Research J. Textile & Apparel | [doi](https://doi.org/10.1108/rjta-07-2019-0033) | Regression for GSM of embroidered fabric from base GSM, thread tex, stitch density (Taguchi + Box-Behnken); density most influential, then stitch length, then base GSM | A | Weight / thread consumption estimate |
| 23 | Dutta A, Chatterjee B, 2020 | JTATM | [jtatm (blocked)](https://jtatm.textiles.ncsu.edu/index.php/JTATM/article/view/15835) | GSM predicted from basic stitch geometry; Taguchi study of base GSM, stitch density, thread tex | A | Weight estimate |
| 24 | Dutta A, Chatterjee B, 2020 | SSRN | [doi](https://doi.org/10.2139/ssrn.3515888) | Fuzzy-logic model of subjective longitudinal stiffness from process parameters | A | Hand prediction |
| 25 | Dutta A, Chatterjee B, 2026 | Research J. Textile & Apparel | [doi](https://doi.org/10.1108/rjta-12-2024-0216) | Drape of embroidered P/C shirting: base-fabric drape coefficient, stitch density and thread tenacity dominate; embroidery markedly reduces drape and makes the fabric more anisotropic | A | Density vs drape; angle |
| 26 | Boz S, 2022 | Tekstil ve Konfeksiyon 32(1):86–92 | [doi](https://doi.org/10.32710/tekstilvekonfeksiyon.940003) | Single jersey and piqué, same thread: heavier fusing paper and more needle penetrations change thermal behaviour; with the same backing, more penetrations slightly lower thermal and water-vapour resistance (needle holes) | A | Backing weight; stitch count |
| 27 | Ünal Z B, Acar E, 2022 | Textile & Leather Review | [doi](https://doi.org/10.31881/tlr.2022.20) | Five interlining types under identical embroidery: water-soluble interlining suits areas in direct skin contact | A | Stabilizer choice |
| 28 | Emekli F, Ünal Z, 2019/2020 | (conference + journal) | Semantic Scholar record | Heat- and water-soluble interlinings for large embroideries that must not be thick/heavy; non-removable interlinings acceptable for small logos | A | Stabilizer by design size |
| 29 | Ripka G, Zasornova I, 2021 | Herald of Khmelnytskyi National Univ. | [doi](https://doi.org/10.31891/2307-5732-2021-299-4-187-191) | Weakest point is the fabric–embroidery boundary; straight boundary weakens most, wavy least; tatami gives the largest strength loss along warp, tatami and zigzag along weft; needle damage raises air permeability | A | Edge shape; strength |
| 30 | Ripka G, Maznev E, Michko A, 2015 | Technology Audit & Production Reserves | [doi](https://doi.org/10.15587/2312-8372.2015.40514) | Needles No. 75/80/90/100 compared by change in breaking characteristics and air-permeability coefficient | A | Needle size vs damage |
| 31 | Pant S, Rao P, 2015/2016 | (Indian journal) | cited in #21 | Embroidery raised tearing strength significantly, chain stitch highest | S | Strength |
| 32 | Swielam Z, 2021 | International Design Journal | [doi](https://doi.org/10.21608/idj.2021.158758) | PU/PVC-coated waterproof fabric: best appearance from contour stitch at medium density 1.50, then run at 0.80, then satin at 0.85; silk > polyester > metallic thread; paper + non-fusible wadding best backing | A | Coated fabrics |
| 33 | Khalaf A M, Al-Qatry D, 2024 | Egyptian J. Chemistry | [doi](https://doi.org/10.21608/ejchem.2024.301403.9948) | Embroidery-machine variables with decorative cords vs knitted-fabric properties | T | — |
| 34 | Kholodnova E et al., 2019 | Theoretical & Applied Science | [doi](https://doi.org/10.15863/tas.2019.01.69.37) | Parameters for embroidered trims of liturgical garments | T | — |
| 35 | Agarwal N, Parmar M, Agarwal V, 2019 | — | Semantic Scholar record | Speciality embroidery thread for stretch knits | T | Thread for knits |
| 36 | 《丝绸》2024 (authors not captured) | Journal of Silk | [napstic record](https://search.napstic.cn/literature/periodical/010sichou202407005) | Digital imitation crepe embroidery: multiple regression of raised thickness on needle size, top/bobbin thread pairing, stitch-length-to-density ratio and outline width | S | Raised (3D) satin |

### 1c. Process reliability, thread breaks, defects, inspection

| # | Authors, year | Venue | Link | One-line finding | Read | Decision informed |
|---|---|---|---|---|---|---|
| 37 | Sofronova D, Chakarova, 2026 | Textiles (MDPI) 6(4):120 | [mdpi](https://www.mdpi.com/2673-7248/6/4/120) | Three industrial ZSK case studies: defect rates 4.13 %, 9.61 %, 1.1–3.1 %; missing stitches and design displacement dominate; 70.7 % of stops were top-thread breaks | FT-part | What to score; where designs fail |
| 38 | Naveed T, Shahid A, Rasheed A, Ilyas R, Haider M F, 2026 | Research J. Textile & Apparel | [doi](https://doi.org/10.1108/rjta-08-2025-0192) | 54 samples, 3 density levels, polyester vs viscose, 100 raters: moderate density rated best for appeal/quality/clarity; high density best comfort and fewest breaks; viscose looks better, polyester runs better | A | Density optimum; thread choice |
| 39 | Kucuk M, Birol Ş, 2022 | Eur. J. Eng. Science & Technology | [doi](https://doi.org/10.33422/ejest.v5i1.979) | Pareto of embroidery defects in an export factory; one defect type cut from 42.41 % to 4.6 % with a machine attachment | A | Defect taxonomy |
| 40 | Angelova R, Sofronova D, Nikolova V, 2016 | (TU Sofia) | [TU Sofia record](https://e-university.tu-sofia.bg/e-publ/search-det.php?id=5212) | Factory case study with a defect classification: most defects are mixed design-stage + manufacturing-stage problems; missed trims 45 % of defects | S | Trim planning |
| 41 | Kuo C-F J, Juang Y, 2015 | Textile Research Journal | [doi](https://doi.org/10.1177/0040517515590410) | Four defect classes from producer interviews (floating ground yarn, missing stitch, joint defect, misregistration); BPNN 98.8 % test accuracy | A | Photo scoring |
| 42 | Shih C-Y, Kuo C-F J, Cheng J-H, 2016 | Textile Research Journal | [doi](https://doi.org/10.1177/0040517515609253) | Scanner image → colours, shape moments, and tatami line angle and spacing via entropy filter + Hough transform | A | Photo scoring (angle, row spacing) |
| 43 | Kuo C-F J et al., 2012 (Parts I, III) | Textile Research Journal | [doi I](https://doi.org/10.1177/0040517511435012), [doi III](https://doi.org/10.1177/0040517512441994) | Colour separation of machine-embroidery images (Gustafson-Kessel clustering in a*b*), repeat detection | A | Photo → colour regions |
| 44 | Kamata Y, Watanabe H, 2003 | J. Home Economics of Japan (meeting abstract) | [doi](https://doi.org/10.11428/KASEI.55.0_188_2) | "Thread breakage in embroidery sewing" | T | Thread breaks |
| 45 | Xiao T, 2013 | (Chinese) | Semantic Scholar record | Thread-break analysis of a computer embroidery machine by image processing | T | Thread breaks |
| 46 | Ye, 2005 | HKUST thesis | [doi](https://doi.org/10.14711/thesis-b921505) | Thread tension and breakage detection system for embroidery machines | T | Tension |
| 47 | Žunič-Lojen D, Geršak J, 2001 | Int. J. Clothing Science & Technology | [doi](https://doi.org/10.1108/09556220110396812) | (Sewing machine, not embroidery) thread tensile force vs pre-tension and stitch velocity | S | Tension vs speed |
| 48 | Xin B, Baciu G, Hu J; Mak & Li; others | TRJ etc. | [PolyU](https://ira.lib.polyu.edu.hk/bitstream/10397/4340/1/Xin_Image-based_evaluation.pdf), [arXiv 1510.07234](https://arxiv.org/pdf/1510.07234) | (Seams, not embroidery) image/laser/3D methods that grade pucker on the AATCC 88B 5-class scale | S | Pucker scoring method |
| 49 | Chun D-H, 2012 | Fashion Information & Technology | [koreascience](https://koreascience.kr/article/JAKO201209938855460.pdf) | Trade review of embroidery machines: 1,200 rpm class multi-heads, 800 rpm for some heads | FT-part | Speed context |

### 1d. Stitch taxonomy, digitizing practice, education

| # | Authors, year | Venue | Link | One-line finding | Read | Decision informed |
|---|---|---|---|---|---|---|
| 50 | Sofronova D, Angelova R, 2021 | Industria Textila 72(5) | [doi](https://doi.org/10.35530/it.072.05.202017) | Systematic classification of digital stitch lines; notes that names and methods differ between software manuals | A | Stitch vocabulary |
| 51 | Sofronova D, 2017 | — | Semantic Scholar record | Analysis of types of digital stitches in machine embroidering | T | Stitch vocabulary |
| 52 | Ripka G, Mychko A, Deyneka I, 2014 | — | Semantic Scholar record | Analysis of machine embroidery stitch-type classifications | T | Stitch vocabulary |
| 53 | Kumar R A, Sathya R I, 2012/2014 | Int. J. Scientific Research | [doi](https://doi.org/10.15373/22778179/may2014/97) | Typographic logo digitized on a Tajima multi-head; tested stitch consumption, durability, stitch strength, colour fastness | A | Lettering |
| 54 | Lim J, Heo S, 2022 | J. Korea Fashion & Costume Design Assoc. 24(4):87–99 | [koreascience](https://koreascience.kr/article/JAKO202211750760733.pdf) | Documents the CAD-to-machine workflow: backing chosen from ground-fabric thickness and embroidery density, sample, then return to CAD to correct | FT-part | Workflow; sampling loop |
| 55 | Lim J, Heo S, 2023 | same journal | [koreascience](https://koreascience.kr/article/JAKO202320664641355.pdf) | Portrait-motif bag designs by computer embroidery (design development; not analysed in depth) | T | — |
| 56 | Paek K-J, 2023 | J. Convergence on Culture Technology 9(3):407–413 | [koreascience](https://koreascience.kr/article/JAKO202316061654655.pdf) | Printed and virtual renderings of embroidery rated 3.5–4.3 / 5 for colour, texture, gloss, thickness against real embroidery (N = 40); pucker shows up in the scanned print | FT-part | Preview fidelity |
| 57 | Park H-S, Yang C-K, 2004 | J. Korean Soc. Costume | [koreascience](https://koreascience.kr/article/JAKO200411922605710.pdf) | Fashion-fabric development with a multi-head machine (scan; not analysed) | T | — |
| 58 | Lee S, Kim J, 2022 | J. Fashion Business | [koreascience](https://koreascience.kr/article/JAKO202206947563053.pdf) | Cord and tape trimming techniques on a computer embroidery machine (not analysed) | T | — |
| 59 | Al-Zailaie A, Al-Zahrani K, 2023 | J. Humanities & Social Sciences (AJSRP) | [doi](https://doi.org/10.26389/ajsrp.g250723) | A Wilcom teaching unit for 14 fashion students raised knowledge and skill test scores | A | Curriculum |
| 60 | Rastorgueva A, 2025 | J. Pedagogical Studies | [doi](https://doi.org/10.12737/2500-3305-2025-10-5-139-153) | Adding machine-embroidery technology to art-embroidery curricula | A | Curriculum |
| 61 | 소프트웨어공모대전, 1999; Lee Y-S et al., 2000 | KIPS conf. | [koreascience](https://koreascience.kr/article/CFKO200033239352813.pdf) | Korean punching-program and satin/tatami algorithm papers (computer-science side; left to the other researcher) | T | — |

### 1e. Legibility / tactile / appearance

| # | Authors, year | Venue | Link | One-line finding | Read | Decision informed |
|---|---|---|---|---|---|---|
| 62 | Shinoda K, Malacria S, Kamezaki M, Yatani K, 2025 | CHI EA | [doi](https://doi.org/10.1145/3706599.3721168) | 26 samples varying stitch length, density and deviation change perceived smoothness/roughness/direction without changing appearance | A | Texture control |
| 63 | Seehorn E et al., 2022; "Beyond Beautiful", ASSETS 2025 | SCF '22; ASSETS '25 | [doi](https://doi.org/10.1145/3559400.3565586), [doi](https://doi.org/10.1145/3663547.3746336) | Embroidered tactile graphics; 6 blind participants answered 70/78 (89.7 %) comprehension questions; spacing and distinctiveness drive legibility | S | Small-feature legibility |
| 64 | Khorsandi P, Nabil S, 2026 | CHI EA | [doi](https://doi.org/10.1145/3772363.3798607) | Three workflows for embroidered Braille; legibility study left for future work | A | Dots / tiny features |
| 65 | MDPI Eng. Proc. 15(1):12, 2022 | Engineering Proceedings | [mdpi](https://www.mdpi.com/2673-4591/15/1/12) | AR recognition of embroidered markers: response slower at very high or low light; high- vs low-contrast thread colours compared | FT-part | Machine readability |

### 1f. Technical / e-textile embroidery (kept only where parameters transfer)

| # | Authors, year | Venue | Link | One-line finding | Read | Decision informed |
|---|---|---|---|---|---|---|
| 66 | Rho S H, Lee, Jeong, Lim, 2021 | Textile Research Journal | [doi](https://doi.org/10.1177/00405175211061028) | Equation for thread consumption from embroidery design parameters (used to predict line resistance) | A | Thread-length estimate |
| 67 | Zhang et al., 2021 | J. Industrial Textiles | [doi](https://doi.org/10.1177/15280837211049481) | Geometric model of the yarn path in double-layer lines vs stitch length and spacing | A | Thread path geometry |
| 68 | Choi M-J, Lee J-H, 2025 | Science of Emotion & Sensibility 28(2) | [koreascience](https://koreascience.kr/article/JAKO202522632402111.pdf) | Strain sensors at 0.4 mm vs 0.8 mm stitch spacing and one vs two layers: double-layer high-density gives the largest signal | FT-part | Layering/density (functional) |
| 69 | Kim S-U et al., 2021 | Science of Emotion & Sensibility | [koreascience](https://koreascience.kr/article/JAKO202122949793972.pdf) | Mechanical properties a conductive yarn needs to survive embroidery; tested at 400 rpm | FT-part | Thread runnability |
| 70 | Logothetis I et al., 2019 | Measurement Science & Technology | [doi](https://doi.org/10.1088/1361-6501/ab3201) | Electrode impedance falls with larger area, longer stitch and higher stitch density; a threshold amount of thread exists | A | — |
| 71 | Duman M, Usta I, Esmer G, 2022; Swielam et al., 2018; Zafar et al., 2023; Kim/Rho et al., 2022–2023; Jucienė et al., 2021; Zhang et al., 2024; Martínez-Estrada et al., 2018; Tsolis et al., 2014; Eike 2020 | various | [e.g. doi](https://doi.org/10.4028/p-gbr42q), [mdpi](https://www.mdpi.com/2079-9292/3/2/314) | Electrical performance vs stitch density/length/tension/wash; closer stitch spacing raises conductivity but lowers flexibility and uses more thread | A / FT-part | Mostly not transferable |
| 72 | Poniecka A et al., 2021–2023; Uhlig K et al., 2019 | Autex RJ; Materials; Composite Structures | [doi](https://doi.org/10.2478/aut-2021-0025) | Tailored-fibre-placement composites; roving waviness studies (titles/abstracts only; nothing reusable extracted) | A / T | — |

---

## 2. Papers with reusable numbers — setup and data

### 2.1 Kang & Ahn (2004) — shrinkage of woven fabrics under zigzag embroidery [V]

Source: [Kang & Ahn 2004](https://koreascience.kr/article/JAKO200411922635149.pdf)

- **Machine and method:** SunStar *hand-guided* zigzag embroidery machine ("수동 기계자수"), not a computerized multi-head. Overlapping zigzag rows ("겹수"). No hoop, backing or tension values are reported; thread, bobbin, tension and needle were deliberately held constant and not studied [V].
- **Thread:** rayon 110 d/2 for both needle and bobbin [V].
- **Specimen:** 40 × 50 cm fabric. Over a 300 mm gauge length, columns 50 mm tall were sewn with zigzag width ("진폭", called "stitch length" in the English abstract) 10 mm (10 columns), 5 mm (20 columns) or 3 mm (32 columns) — i.e. about 100 mm of stitched width inside the 300 mm gauge. After 24 h flat rest, shrinkage L = 300 − l in mm, measured to 0.05 mm at 5 places × 3 repeats [V].
- **Fabrics (Table 1)** [V]:

| No. | Fibre | Weave | Thickness mm | Ends × picks /5 cm | Cover factor |
|---|---|---|---|---|---|
| 1 | silk | plain | 0.11 | 175 × 130 | 16.52 |
| 2 | silk | plain | 0.15 | 149 × 176 | 17.20 |
| 3 | silk | plain | 0.17 | 231 × 214 | 22.27 |
| 4 | polyester | plain | 0.12 | 211 × 148 | 18.28 |
| 5 | polyester | plain | 0.12 | 197 × 175 | 19.98 |
| 6 | polyester | plain | 0.17 | 172 × 151 | 22.40 |
| 7 | cotton | plain | 0.17 | 150 × 158 | 20.27 |
| 8 | cotton | plain | 0.20 | 203 × 141 | 20.95 |
| 9 | cotton | twill | 0.44 | 166 × 108 | 24.63 |
| 10 | wool | plain | 0.50 | 134 × 154 | 22.81 |
| 11 | wool | plain | 0.60 | 156 × 160 | 26.04 |

- **Shrinkage in mm over the gauge (Tables 3, 4, 6)** [V], with my per-column conversion (shrinkage ÷ number of columns) [?]:

| Fabric | 3 mm | 5 mm | 10 mm | per column 3 / 5 / 10 mm [?] |
|---|---|---|---|---|
| silk 0.11 | 9.6 | 12.4 | 15.0 | 0.30 / 0.62 / 1.50 mm |
| silk 0.15 | 7.6 | 8.7 | 9.9 | 0.24 / 0.43 / 0.99 |
| silk 0.17 | 2.3 | 5.7 | 7.2 | 0.07 / 0.29 / 0.72 |
| polyester 0.12 (#4) | 6.1 | 7.2 | 9.2 | 0.19 / 0.36 / 0.92 |
| polyester 0.12 (#5) | 5.3 | 6.8 | 8.4 | 0.17 / 0.34 / 0.84 |
| polyester 0.17 | 2.4 | 4.4 | 7.3 | 0.07 / 0.22 / 0.73 |
| cotton plain 0.17 | 4.8 | 8.6 | 10.8 | 0.15 / 0.43 / 1.08 |
| cotton plain 0.20 | 2.3 | 7.6 | 10.0 | 0.07 / 0.38 / 1.00 |
| cotton twill 0.44 | 2.0 | 5.5 | 9.8 | 0.06 / 0.28 / 0.98 |
| wool 0.50 | 24.1 | 36.0 | 39.6 | 0.75 / 1.80 / 3.96 |
| wool 0.60 | 10.5 | 15.4 | 23.0 | 0.33 / 0.77 / 2.30 |

  Because about 100 mm of the gauge is stitched, the mm figure is also roughly the percentage contraction of the stitched width, if all contraction happens under the columns [?].
- **Direction (cotton 0.17 mm, Table 2)** [V]: warp / weft / bias = 4.8 / 4.7 / 4.3 mm at 3 mm (p = .411); 8.6 / 8.8 / 8.4 at 5 mm (p = .368); 10.8 / 10.4 / 10.3 at 10 mm (p = .646). No significant difference.
- **Statistics** [V]: Friedman tests; thickness effect p = .007–.016 in almost all groups (cotton at 10 mm p = .099); width effect p < .05 in every fabric; wool 0.50 vs 0.60 Wilcoxon p = .041–.043.
- **Authors' conclusions** [V]: no direction effect; thicker and higher-cover-factor fabric shrinks less; wider zigzag shrinks more; at equal thickness silk ≈ polyester < cotton < wool. They recommend a nonwoven backing and the narrowest practical stitch width.
- **Anomaly noted by the authors** [V]: polyester #4 (unbalanced 210 × 147 weave) shrank more than #5 at every width, attributed to weft yarns being pushed together when stitching ran across them; the twill (#9) lost its advantage at 10 mm.

### 2.2 Chang & Park (2019) — satin vs step, woven vs knit, stabilizer [V]

Source: [Chang & Park 2019](https://koreascience.kr/article/JAKO201928862524018.pdf)

- **Machine:** SunStar flat multi-head, 20 heads, capable of 1,200 rpm; stitch width range 0.1–12.7 mm. Running speed, tension and needle used are not stated [V].
- **Thread:** viscose rayon 120 D needle thread (Marathon), cotton 60s/2 bobbin [V].
- **Fabrics (Table 2)** [V]: silk organza (plain, 0.12 mm, 21 g/m²); flax linen (plain, 0.58 mm, 247 g/m²); polyester chiffon (plain, 0.28 mm, 119 g/m²); cotton batiste "아사" (plain, 0.20 mm, 71 g/m²); polyester raschel mesh (warp knit, 0.25 mm, 35 g/m²); cotton jersey (circular knit, 0.52 mm, 153 g/m²).
- **Specimen:** satin columns 50 mm tall, widths 10 mm (10 in 300 mm), 5 mm (20) or 2.5 mm (40); fabric fixed on one side only; 24 h flat rest; shrinkage as % of specimen length, 5 places × 3 repeats; wovens in one direction only (citing #1), knits in wale and course [V]. Stitch density is not stated [V].
- **Shrinkage % (read by me off Figures 2–4 and 6, so ± about 0.2 points)** [V for the figures, ? for the reading precision], with my conversion to contraction of the stitched width and per column (one third of the gauge is stitched) [?]:

| Condition | 2.5 mm | 5 mm | 10 mm | stitched-width contraction and per-column loss [?] |
|---|---|---|---|---|
| Linen, satin | 0.7 % | 1.0 % | 1.6 % | 2.1 % (0.05 mm) / 3.0 % (0.15 mm) / 4.8 % (0.48 mm) |
| Cotton batiste, satin | 1.4 | 2.0 | 2.8 | 4.2 % (0.10) / 6.0 % (0.30) / 8.4 % (0.84) |
| Silk organza, satin | 1.7 | 2.0 | 2.5 | 5.1 % (0.13) / 6.0 % (0.30) / 7.5 % (0.75) |
| Polyester chiffon, satin | 3.0 | 3.4 | 4.9 | 9.0 % (0.23) / 10.2 % (0.51) / 14.7 % (1.47) |
| Jersey wale, satin | 1.8 | 3.5 | 7.4 | 5.4 % (0.14) / 10.5 % (0.53) / 22.2 % (2.22) |
| Jersey course, satin | 2.2 | 4.4 | 8.4 | 6.6 % (0.17) / 13.2 % (0.66) / 25.2 % (2.52) |
| Raschel wale, satin | 3.0 | 4.2 | 6.2 | 9.0 % (0.23) / 12.6 % (0.63) / 18.6 % (1.86) |
| Raschel course, satin | 6.8 | 9.2 | 10.0 | 20.4 % (0.51) / 27.6 % (1.38) / 30.0 % (3.00) |
| Linen, step (tatami) | 0.3 | 0.4 | 0.6 | 0.9 % (0.02) / 1.2 % (0.06) / 1.8 % (0.18) |
| Jersey, step | 1.0 | 2.0 | 4.0 | 3.0 % (0.07) / 6.0 % (0.30) / 12.0 % (1.20) |
| Jersey satin, no stabilizer | 2.0 | 4.0 | 8.0 | 6 % (0.15) / 12 % (0.60) / 24 % (2.40) |
| Jersey satin, alginate (water-soluble) film | 1.5 | 2.5 | 5.0 | 4.5 % (0.11) / 7.5 % (0.38) / 15 % (1.50) |
| Jersey satin, paper (tear-away) backing | 1.0 | 2.0 | 3.0 | 3 % (0.07) / 6 % (0.30) / 9 % (0.90) |

- **Drape coefficient of the base fabric (KS K ISO 9073-9)** [V]: organza 91.5 %, batiste 57.4 %, linen 47.9 %, chiffon 18.0 %. Chiffon (most pliable) shrank most; linen (thick, heavy) least; organza is thin but stiff and shrank less than chiffon.
- **Snag (KS K 0561 D-2)** [V]: grade 4 before embroidery and after satin at 2.5, 5 and 10 mm and after a 20 × 20 cm step fill, for chiffon and jersey. No difference by width or stitch type.
- **Wash fastness of threads (40 °C)** [V]: viscose rayon stained viscose adjacent fabric at grade 4–5 (ΔE 2.8–3.0); polyester staple and filament threads grade 5.
- **Authors' conclusions** [V]: on thin delicate fabrics prefer step over satin, narrow widths, stiffer ground; for a stabilizer on delicate fabrics they prefer the alginate film even though paper reduced shrinkage more, because tearing paper away distorts the fabric.

### 2.3 Sofronova & Chakarova (2026) — where industrial embroidery actually fails [V, results sections]

Source: [Textiles 6(4):120](https://www.mdpi.com/2673-7248/6/4/120)

- ZSK machines, designs made in GiS BasePac 8; tear-away and cut-away backings; needles Nm 70/10 RG on F heads, Nm 110/18 on K heads, which the paper associates with chain-stitch work [V].
- Case 1 (terry woven fabric, 460 items, 6 days): 19 defective = 4.13 %; only two defect types, design displacement and missing stitches; 84.2 % of defects traced to chain-stitch formation, linked to wrong thread tension after cone changes [V].
- Case 2 (sweater knit, tatami fill with underlay rows and a double lock-stitch contour, 10,052 items, 28 days): 966 defective = 9.61 %; missing stitches 851 = 88.10 %; two types (missing stitches, deformation of the knit) ≈ 95 %. On one day 41 stops: 29 (70.7 %) top-thread breaks, 10 (24.4 %) bobbin run-outs [V].
- Case 3 (single jersey, 25.6 × 14.4 mm satin text with underlay, 4,902 garments): defect rate 3.13 % at start-up, 1.11 % after parameter tuning, 1.65 % with four operators; dominant defect design displacement (hooping/centring/orientation to wales, weak backing, hoop tension, knit deformation); wrong thread colour 18.46 % of defects; machine cycle 1.04 min, losses are mostly in hooping [V].
- OEE 66.8–88.7 %; the 12-head machine lost on availability, speed and quality together [V].

### 2.4 Other numbers obtained at abstract level

- Measured contour-width error of a square ring (6–22 mm contour widths) averages about −2.4 % with ±3.3 % expanded uncertainty [A] — [Juchnevičienė et al. 2018](https://doi.org/10.1080/00405000.2018.1552423).
- Embroidered QR finder patterns: −2 % to +2.6 % on woven fabric and along the vertical scan line of a knit; up to −8.8 % along the horizontal scan line of the knit; ≈ 0 % at 8.8 mm finder size; size was the dominant ANOVA factor [A] — [Inga & Jurgita 2026](https://doi.org/10.1177/15589250261440928).
- Waterproof coated fabric: best-looking settings were contour stitch at density 1.50, run stitch at 0.80, satin at 0.85 (units not given in the abstract; presumably the software's spacing value) [A] — [Swielam 2021](https://doi.org/10.21608/idj.2021.158758).
- Chemical lace on water-soluble ground: shrinkage up to 35 % with wide stitch spacing and 30 % with long stitches; rayon thread alone shrinks ≈ 2 % when wetted [S] — [Bunka bulletin](https://bunka.repo.nii.ac.jp/record/523/files/001031444_04.pdf).
- Embroidered strain sensors compared 0.4 mm and 0.8 mm row spacing; the authors take 0.4 mm as the reference dense setting and cite Colli Alfaro & Trejos (2023) on a specific spacing (e.g. 0.45 mm) for signal sensitivity [V excerpt] — [Choi & Lee 2025](https://koreascience.kr/article/JAKO202522632402111.pdf).
- Electrically conductive embroidery: resistance rises at higher embroidering speed and shorter stitch length; a 50 gf needle pre-tension rubbed coating off the yarn [A] — [Zheng et al. 2020](https://doi.org/10.1177/1528083720937289).

---

## 3. Synthesis per program decision

### 3.1 Pull compensation (shortening along the stitch) and push

#### Takeaway
Every study that measured it found the embroidered shape narrower than designed along the stitch direction, and the loss grows with stitch (column) width, falls with fabric thickness/cover factor/stiffness and with a backing, and is about half as large for tatami as for satin. No paper found gives a ready regression for pull compensation, and none measured push (growth across the stitches) as a separate quantity.

#### Cited findings
- Shrinkage increases monotonically with satin/zigzag width in all 11 wovens and all 6 fabrics of the two Korean studies [V] — [Kang & Ahn 2004](https://koreascience.kr/article/JAKO200411922635149.pdf), [Chang & Park 2019](https://koreascience.kr/article/JAKO201928862524018.pdf).
- Thicker fabric and higher cover factor shrink less at the same width (Friedman p ≤ .016 in most groups) [V] — [Kang & Ahn 2004](https://koreascience.kr/article/JAKO200411922635149.pdf).
- Knits shrink more than wovens; jersey course direction slightly more than wale; raschel mesh course far more than wale [V] — [Chang & Park 2019](https://koreascience.kr/article/JAKO201928862524018.pdf).
- Step (tatami) shrinkage on linen was 0.3–0.6 % versus 0.7–1.6 % for satin; on jersey 1–4 % versus 1.8–7.4 % [V] — [Chang & Park 2019](https://koreascience.kr/article/JAKO201928862524018.pdf).
- Pattern width and area were smaller than the digital design for every embroidery thread tested [S] — [Jucienė & Radavičienė 2012](https://epubl.ktu.edu/object/elaba:3194501/3194501.pdf).
- Contour widths of square rings from 6 to 22 mm were mostly smaller than designed, with a typical error near −2.4 % [A] — [Juchnevičienė et al. 2019](https://doi.org/10.1515/aut-2018-0047), [2018](https://doi.org/10.1080/00405000.2018.1552423).
- Width at the corners of a square ring is larger than at the middle of the sides [A] — [Juchnevičienė et al. 2017](https://doi.org/10.5755/j01.ms.23.2.16095).
- The thread with the highest elastic elongation/recovery made the largest buckling waves in the fabric under the stitches [A] — [Radavičienė et al. 2012](https://doi.org/10.5755/j01.ms.18.4.3100).
- Deviation from the digital image depends on filling type, stitch density and thread type [A] — [Daukantienė & Mikelionytė 2020](https://doi.org/10.2478/aut-2019-0046).

#### Inferences
- [?] Converting the Korean data to loss per column gives, for unbacked fabric: about 0.05–0.15 mm on a 2.5–3 mm satin, 0.15–0.45 mm on a 5 mm satin and 0.5–1.1 mm on a 10 mm satin for cotton/linen wovens; thin silks/chiffon up to 1.5 mm at 10 mm; jersey 2.2–2.5 mm at 10 mm. These are derived by me from gauge-length shrinkage and assume all contraction sits under the columns.
- [?] In the multi-head data the loss grows faster than the width (linen 0.05 → 0.15 → 0.48 mm for 2.5 → 5 → 10 mm), so a fixed percentage compensation under-corrects wide columns and over-corrects narrow ones; in the hand-guided data it grows more slowly from 5 to 10 mm. A width-dependent table is safer than either a constant or a pure percentage.
- [?] For a heavy cotton uniform cloth with backing, the nearest measured cases are linen 247 g/m² (unbacked) and cotton twill 0.44 mm (unbacked, hand-guided). With the ≈ 50 % reduction that tear-away backing gave on jersey, a starting point of roughly 0.03 / 0.1 / 0.3 mm per column at 2.5 / 5 / 10 mm is what these data would suggest — an extrapolation across fabric, machine and backing, not a measurement.
- [?] Tatami compensation ≈ 40–55 % of the satin value at the same span (linen 0.3–0.6 vs 0.7–1.6 %; jersey 1–4 vs 1.8–7.4 %).

#### Gaps
- No full-text access to the KTU papers, which hold measured width deviations per fabric, thread, direction, filling type and density for 6 mm columns and 6–22 mm contours. Hosts epubl.ktu.edu and matsc.ktu.lt need to be allowed.
- Stitch density, thread tension, hoop tension and machine speed were not varied in either Korean study, and density is not even reported, so their influence on pull is unquantified here.
- Push across the stitch direction: no measurement found in any paper reached.
- Neither Korean study used a heavy twill/canvas with backing, a polyester 40-weight thread, or underlay; all figures come from rayon thread without underlay.

### 3.2 Stitch angle relative to warp/weft or wale/course

#### Takeaway
The studies disagree: the only full-text test on woven cotton found no direction effect, while the KTU abstracts report direction-dependent width errors on woven fabrics, and knits clearly differ by direction.

#### Cited findings
- Cotton plain weave 0.17 mm: warp/weft/bias shrinkage not significantly different at 3, 5 or 10 mm (p = .37–.65) [V] — [Kang & Ahn 2004](https://koreascience.kr/article/JAKO200411922635149.pdf).
- Square-ring width "most adequate to the digital design" in the warp direction on three 65/35 PES/cotton fabrics; inaccuracy differs along warp and weft at all five contour widths [A] — [Juchnevičienė et al. 2017](https://doi.org/10.5755/j01.ms.23.2.16095), [2018](https://doi.org/10.5755/j01.ms.24.4.18843).
- An unbalanced polyester weave shrank more than a balanced one of equal thickness, attributed to weft slippage [V] — [Kang & Ahn 2004](https://koreascience.kr/article/JAKO200411922635149.pdf).
- Knits: QR modules deviate up to four times more along the horizontal scan line (−8.8 %) than the vertical one [A] — [Inga & Jurgita 2026](https://doi.org/10.1177/15589250261440928); run lines are more uniform and shrink less in the wale direction [A] — [Zheng et al. 2020](https://doi.org/10.1177/1528083720937289); jersey course > wale and raschel course ≫ wale under satin [V] — [Chang & Park 2019](https://koreascience.kr/article/JAKO201928862524018.pdf).
- A round element filled with stitches converging on the centre shows a hole/defect from stitch concentration [A] — [Radavičienė et al. 2014](https://doi.org/10.5755/j01.ms.20.1.2911).
- Embroidery increases the anisotropy of drape; stitch angle is the third most influential design parameter for stiffness after density and stitch length [A] — [Dutta & Chatterjee 2026](https://doi.org/10.1108/rjta-12-2024-0216), [2020](https://doi.org/10.1186/s40691-020-00225-6).
- On a lock-stitch embroidery machine, stitching toward 180° (hitch stitch) shrank much more than toward 0° (perfect stitch) in lace base work [S] — [Bunka bulletin](https://bunka.repo.nii.ac.jp/record/523/files/001031444_04.pdf).

#### Inferences
- [?] On a balanced, firm woven such as uniform twill the fabric direction can probably be ignored for pull compensation, and angle can be chosen for appearance; on knits (piqué, jersey) the pull along the course direction should be compensated more than along the wale.
- [?] The Kang & Ahn "no difference" result comes from one thin cotton with n = 5 and a hand-guided machine, so it is weak evidence against the KTU result.
- [?] Radial/converging fills need a relief (shortened alternate stitches or a hole in the centre).

#### Gaps
- No physical measurement of gloss or colour versus stitch direction was found in the textile literature; the only directionality work located is in computer graphics (left to the other researcher).
- The travel-direction (0° vs 180°) effect is reported only for lace base stitching and only via a search excerpt.

### 3.3 Density, coverage, weight and stiffness

#### Takeaway
Stitch density is consistently the strongest design lever on weight, stiffness, drape and on how viewers rate the result, with stitch length second and angle third; an intermediate density was rated best visually. No paper reached gives thread-diameter-to-row-spacing coverage measurements or an objective "too dense" limit.

#### Cited findings
- Influence ranking for warp-way flexural rigidity: stitch density > stitch length > stitch angle; a linear regression predicts rigidity from base rigidity, thread breaking load, thread tex, density, mean stitch length and mean angle [A] — [Dutta & Chatterjee 2020](https://doi.org/10.1186/s40691-020-00225-6).
- GSM of the embroidered fabric is predicted from base GSM, thread tex and stitch density; density most influential, then stitch length, then base GSM; the authors propose it for thread consumption and cost estimates [A] — [Dutta & Chatterjee 2020 RJTA](https://doi.org/10.1108/rjta-07-2019-0033).
- Drape: base-fabric drape coefficient, stitch density and thread tenacity are the dominant factors; drapeability drops markedly [A] — [Dutta & Chatterjee 2026](https://doi.org/10.1108/rjta-12-2024-0216).
- Moderate density gave the highest ratings for appeal, quality and clarity; high density gave the best comfort rating and significantly fewer yarn breaks (100 raters, 54 samples, mixed run/satin/zigzag/coil/triple-run motif) [A] — [Naveed et al. 2026](https://doi.org/10.1108/rjta-08-2025-0192).
- More needle penetrations with the same backing slightly reduce thermal and water-vapour resistance; heavier backing changes thermal behaviour [A] — [Boz 2022](https://doi.org/10.32710/tekstilvekonfeksiyon.940003).
- Needle damage shows as higher air permeability and lower breaking strength, scaling with the number, pitch and type of stitches [A] — [Ripka & Zasornova 2021](https://doi.org/10.31891/2307-5732-2021-299-4-187-191).
- Embroidering lowers the fabric's breaking force and elongation at break [A] — [Daukantienė & Mikelionytė 2020](https://doi.org/10.2478/aut-2019-0046); tearing strength, by contrast, was reported to rise [S] — Pant & Rao via [Dutta & Chatterjee 2020](https://doi.org/10.1186/s40691-020-00225-6).

#### Inferences
- [?] A program can estimate added weight directly from the stitch file: total thread length × thread tex, with bobbin thread added, divided by covered area. This is the same geometry the Dutta & Chatterjee and Rho et al. models formalise.
- [?] The "fewer breaks at higher density" result of Naveed et al. runs against common shop experience and against the functional-embroidery finding that short stitches and high speed raise thread stress; their three density levels are not specified in the abstract, so it should not be used to justify raising density.
- [?] Tensile strength loss and tearing-strength gain are different tests and not a contradiction.

#### Gaps
- The regression coefficients of the Dutta & Chatterjee models (Springer Open and JTATM, both open access but blocked here) were not obtained.
- No measured relation between thread thickness and row spacing for full coverage, and no measured layering limit, was found in the reachable literature.

### 3.4 Satin versus fill (tatami) from a distortion and durability standpoint

#### Takeaway
Satin distorts the fabric about twice as much as tatami at the same span, but shapes small elements more precisely; the one snag test found gave no penalty for satin up to 10 mm, on two fabrics only.

#### Cited findings
- Satin vs step shrinkage: linen 0.7–1.6 % vs 0.3–0.6 %; jersey 1.8–7.4 % vs 1.0–4.0 % [V] — [Chang & Park 2019](https://koreascience.kr/article/JAKO201928862524018.pdf).
- Satin stitch shaped individual QR modules precisely, tatami preserved the overall finder-pattern size [A] — [Inga & Jurgita 2026](https://doi.org/10.1177/15589250261440928).
- Snag grade 4 unchanged for satin widths 2.5, 5, 10 mm and a step fill on chiffon and jersey [V] — [Chang & Park 2019](https://koreascience.kr/article/JAKO201928862524018.pdf).
- At a straight fabric–embroidery boundary, tatami gave the largest strength loss along warp, tatami and zigzag along weft [A] — [Ripka & Zasornova 2021](https://doi.org/10.31891/2307-5732-2021-299-4-187-191).
- Industrial practice documented in a case study: satin with underlay for a 25.6 × 14.4 mm text logo on jersey; tatami with underlay rows and a double lock-stitch contour for a large sweater motif [V] — [Sofronova & Chakarova 2026](https://www.mdpi.com/2673-7248/6/4/120).

#### Inferences
- [?] For a given region, switching from satin to tatami roughly halves the pull to be compensated; it is a legitimate way to control distortion on unstable grounds, at the cost of edge crispness.
- [?] The snag result should not be generalised: it used grade-level resolution, two soft fabrics, and no wear or wash cycles.

#### Gaps
- No abrasion, pilling or wash-durability study of satin length versus fill on apparel embroidery was found; the durability literature located is on conductive threads.

### 3.5 Stabilizer / backing

#### Takeaway
Backing reduces shrinkage substantially — on jersey a paper tear-away cut satin shrinkage by half or more and a water-soluble film by about a third — and the choice trades shape stability against hand, weight and removal damage.

#### Cited findings
- Jersey satin shrinkage at 2.5 / 5 / 10 mm: none 2.0 / 4.0 / 8.0 %; alginate film 1.5 / 2.5 / 5.0 %; paper backing 1.0 / 2.0 / 3.0 % [V, chart reading] — [Chang & Park 2019](https://koreascience.kr/article/JAKO201928862524018.pdf).
- Tearing away paper backing can distort thin fabrics, so the authors prefer soluble film for sheer goods [V] — same source.
- Heat- or water-soluble interlinings suit large embroideries that must not be thick; permanent interlinings are acceptable for small logos [A] — Emekli & Ünal 2020 (Semantic Scholar record; no DOI).
- Water-soluble interlining is appropriate where the embroidery touches skin [A] — [Ünal & Acar 2022](https://doi.org/10.31881/tlr.2022.20).
- Heavier fusing paper measurably changes thermal comfort on jersey and piqué [A] — [Boz 2022](https://doi.org/10.32710/tekstilvekonfeksiyon.940003).
- On coated waterproof fabric the best appearance came from paper plus non-fusible wadding [A] — [Swielam 2021](https://doi.org/10.21608/idj.2021.158758).
- In production on jersey, insufficient backing and hoop tension are listed among causes of design displacement [V] — [Sofronova & Chakarova 2026](https://www.mdpi.com/2673-7248/6/4/120).
- Backing is chosen from ground-fabric thickness and embroidery density before hooping [V] — [Lim & Heo 2022](https://koreascience.kr/article/JAKO202211750760733.pdf).

#### Inferences
- [?] The backing effect is largest for the widest columns (8.0 → 3.0 % at 10 mm, i.e. −62 %; 2.0 → 1.0 % at 2.5 mm, −50 %), so pull compensation for wide satins depends most on whether backing is present; the program should ask for it or assume a default.

#### Gaps
- Only one fabric (jersey) was tested with backing; no data for woven uniform cloth with cut-away or tear-away; no data on number of backing layers.

### 3.6 Machine-side factors: tension, speed, needle, thread

#### Takeaway
The reachable literature confirms directions of effect but offers almost no numbers for decorative embroidery.

#### Cited findings
- Running tension rises with needle size, bobbin tension and thread denier; nylon > polyester > rayon [S, thesis cited in a paper read in full] — Lee C-W 2015 via [Chang & Park 2019](https://koreascience.kr/article/JAKO201928862524018.pdf).
- 70.7 % of machine stops in one knitwear run were top-thread breaks and 24.4 % bobbin run-outs; defects cluster after cone/bobbin changes when tension is not re-checked [V] — [Sofronova & Chakarova 2026](https://www.mdpi.com/2673-7248/6/4/120).
- Polyester thread ran more reliably than viscose; viscose rated better for appearance because of lustre [A] — [Naveed et al. 2026](https://doi.org/10.1108/rjta-08-2025-0192).
- Viscose rayon thread bled slightly in washing (grade 4–5), polyester not (grade 5) [V] — [Chang & Park 2019](https://koreascience.kr/article/JAKO201928862524018.pdf).
- Frame positioning dispersion per stitch was measured against step length and machine speed, and the authors relate it to the smallest producible element; the abstract gives no values [A] — [Sofronova & Sofronov 2020](https://doi.org/10.1051/e3sconf/202020703004).
- Needle sizes 75–100 differ in the damage they cause, assessed by strength and air permeability [A] — [Ripka et al. 2015](https://doi.org/10.15587/2312-8372.2015.40514).

#### Gaps
- No embroidery-specific measurement of thread tension in cN versus stitch length/speed, and no break rate versus stitch length, was found; the papers titled on thread breakage (Kamata & Watanabe 2003; Xiao 2013; Ye 2005) have no accessible abstract.

### 3.7 Small features and lettering

#### Takeaway
No controlled legibility study of small embroidered lettering was found. The nearest evidence is on QR modules, tactile graphics and machine positioning accuracy.

#### Cited findings
- Module size was the dominant factor for QR finder-pattern accuracy; 8.8 mm finder size gave ≈ 0 % deviation [A] — [Inga & Jurgita 2026](https://doi.org/10.1177/15589250261440928).
- Satin was used for a 25.6 × 14.4 mm text logo, described as giving high coverage and good legibility for narrow elements [V, descriptive not measured] — [Sofronova & Chakarova 2026](https://www.mdpi.com/2673-7248/6/4/120).
- Spacing between elements and distinctiveness of textures were the key factors for tactile legibility; 89.7 % of comprehension questions answered correctly [S] — ["Beyond Beautiful", ASSETS 2025](https://doi.org/10.1145/3663547.3746336).
- Stitch length, density and deviation change tactile perception while leaving appearance constant [A] — [Shinoda et al. 2025](https://doi.org/10.1145/3706599.3721168).

#### Gaps
- Minimum letter height, minimum stroke width and thread-weight effects are not covered by any study reached.

### 3.8 What can be scored automatically from a stitch file or a photo

#### Takeaway
Published image methods already extract colour regions, fill-line angle and spacing, and four defect classes from scans; published models turn stitch-file statistics into weight and stiffness; pucker grading methods exist for seams only and would have to be adapted.

#### Cited findings
- Tatami line angle and line spacing recovered from a scan with an entropy filter and Hough transform; colour count by fuzzy C-means; shape by moment invariants [A] — [Shih, Kuo & Cheng 2016](https://doi.org/10.1177/0040517515609253).
- Defect classes agreed with manufacturers: floating ground yarn, missing stitch, joint defect, misregistration; classified at 98.8–100 % [A] — [Kuo & Juang 2015](https://doi.org/10.1177/0040517515590410).
- Colour separation of embroidery images in a*b* with Gustafson-Kessel clustering outperformed K-means, FCM and SOM [A] — [Kuo et al. 2012](https://doi.org/10.1177/0040517511435012).
- Dimensional accuracy measured by comparing a calibrated photo of the embroidered ring against the digital design; method uncertainty ±3.3 % [A] — [Juchnevičienė et al. 2018](https://doi.org/10.1080/00405000.2018.1552423).
- AATCC 88B grades pucker in five classes from photographs; image, laser-profile and 3D-scan methods reproduce the grades for seams [S] — [Xin, Baciu & Hu](https://ira.lib.polyu.edu.hk/bitstream/10397/4340/1/Xin_Image-based_evaluation.pdf), [arXiv 1510.07234](https://arxiv.org/pdf/1510.07234).
- Weight (GSM) and warp-way stiffness predicted from stitch density, mean stitch length, mean stitch angle, thread tex and base-fabric values [A] — [Dutta & Chatterjee 2020](https://doi.org/10.1186/s40691-020-00225-6), [RJTA 2020](https://doi.org/10.1108/rjta-07-2019-0033).
- Thread consumption computed from design parameters [A] — [Rho et al. 2021](https://doi.org/10.1177/00405175211061028).
- In production, the dominant defects are missing stitches, design displacement and missed trims rather than subtle appearance faults [V] / [S] — [Sofronova & Chakarova 2026](https://www.mdpi.com/2673-7248/6/4/120), [Angelova et al. 2016](https://e-university.tu-sofia.bg/e-publ/search-det.php?id=5212).

#### Inferences
- [?] From a stitch file alone: thread length and added g/m², needle penetrations per cm² (a proxy for fabric damage and for stiffness), mean stitch length and angle per region, number of trims and colour changes, and per-column expected pull from the tables in section 2.
- [?] From a photo with a scale reference: region width versus design width (pull actually achieved), fill-line angle and spacing, gaps between adjacent regions (registration), and a pucker index from surface shading around the design.

#### Gaps
- No embroidery-specific pucker grading study and no public embroidery defect image dataset was identified.

### 3.9 Maximum layering, underlay, sequencing; craft-knowledge and education studies

#### Takeaway
The textile-science literature reached is silent on underlay design, layer limits and sequencing as experimental variables, and contains no study of how professional punchers make decisions.

#### Cited findings
- Underlay is mentioned only descriptively, as improving coverage and dimensional stability under satin and tatami in production designs [V] — [Sofronova & Chakarova 2026](https://www.mdpi.com/2673-7248/6/4/120).
- A 2026 study names underlay configuration as a parameter left for future research [A] — [Naveed et al. 2026](https://doi.org/10.1108/rjta-08-2025-0192).
- Stitch names and construction methods differ between software manuals, which motivated a systematic classification [A] — [Sofronova & Angelova 2021](https://doi.org/10.35530/it.072.05.202017).
- A documented design workflow includes a sample-then-correct loop back to CAD [V] — [Lim & Heo 2022](https://koreascience.kr/article/JAKO202211750760733.pdf).
- Education papers measure the effect of a Wilcom teaching unit on student scores or argue for curriculum change; they do not record decision rules [A] — [Al-Zailaie & Al-Zahrani 2023](https://doi.org/10.26389/ajsrp.g250723), [Rastorgueva 2025](https://doi.org/10.12737/2500-3305-2025-10-5-139-153).
- A Korean web search for job-analysis or expertise studies of embroidery punchers returned nothing specific [S] — search of koreascience.kr and KRIVET listings.

#### Gaps
- Underlay type versus distortion, layer count versus stiffness or needle breaks, and stitch order versus registration have no experimental paper in the set reached. These decisions must come from the craft and vendor sources covered by the other researchers.

---

## 4. Where studies disagree, and how far they are from heavy cotton uniform cloth

- **Fabric direction:** no effect on thin woven cotton ([Kang & Ahn 2004](https://koreascience.kr/article/JAKO200411922635149.pdf)) [V] versus direction-dependent width error on PES/cotton wovens ([Juchnevičienė et al. 2017](https://doi.org/10.5755/j01.ms.23.2.16095)) [A].
- **Density and thread breaks:** fewer breaks at the highest density ([Naveed et al. 2026](https://doi.org/10.1108/rjta-08-2025-0192)) [A] versus higher thread stress at short stitch length and high speed in conductive embroidery ([Zheng et al. 2020](https://doi.org/10.1177/1528083720937289)) [A]. Different threads and different definitions of density.
- **Strength:** tensile breaking force falls ([Daukantienė & Mikelionytė 2020](https://doi.org/10.2478/aut-2019-0046); [Ripka & Zasornova 2021](https://doi.org/10.31891/2307-5732-2021-299-4-187-191)) [A]; tearing strength rises (Pant & Rao, via [Dutta & Chatterjee 2020](https://doi.org/10.1186/s40691-020-00225-6)) [S].
- **Best stabilizer:** paper backing reduces shrinkage most but the same authors recommend soluble film for delicate fabrics ([Chang & Park 2019](https://koreascience.kr/article/JAKO201928862524018.pdf)) [V].
- **Fabrics studied versus uniform cloth:** the quantitative shrinkage data are on silk, polyester chiffon, batiste, thin cotton (0.17–0.20 mm), one cotton twill of 0.44 mm, linen of 247 g/m², wool suiting and two knits, with rayon thread and no underlay. Dutta & Chatterjee used P/C shirting; KTU used PES/cotton wovens and a PU-coated knit; Boz used jersey and piqué. **No study reached used a heavy cotton twill or canvas of uniform weight with polyester thread, underlay and cut-away backing** [?], so every number here is an extrapolation for that case and should be treated as a starting value to be checked on a sew-out.

---

## 5. Numbers and rules that could be automated directly

Each item gives the source and tag. Items marked [?] are my arithmetic on [V] data and must be presented as derived, not as published results.

1. Satin always sews narrower than drawn along the stitch; apply positive pull compensation to every satin column. [S] [Jucienė & Radavičienė 2012](https://epubl.ktu.edu/object/elaba:3194501/3194501.pdf); [A] [Juchnevičienė et al. 2019](https://doi.org/10.1515/aut-2018-0047); [V] [Kang & Ahn 2004](https://koreascience.kr/article/JAKO200411922635149.pdf).
2. Typical width error of a 6–22 mm satin contour on PES/cotton woven: about −2.4 % (±3.3 %). [A] [Juchnevičienė et al. 2018](https://doi.org/10.1080/00405000.2018.1552423).
3. Unbacked linen 247 g/m², satin: stitched-width contraction ≈ 2.1 % at 2.5 mm, 3.0 % at 5 mm, 4.8 % at 10 mm, i.e. ≈ 0.05 / 0.15 / 0.48 mm per column. [?] from [V] [Chang & Park 2019](https://koreascience.kr/article/JAKO201928862524018.pdf).
4. Unbacked cotton twill 0.44 mm, zigzag: ≈ 0.06 / 0.28 / 0.98 mm per column at 3 / 5 / 10 mm. [?] from [V] [Kang & Ahn 2004](https://koreascience.kr/article/JAKO200411922635149.pdf).
5. Unbacked thin cotton (0.17–0.20 mm): ≈ 0.07–0.15 / 0.38–0.43 / 1.0–1.1 mm per column at 3 / 5 / 10 mm. [?] from [V] same source.
6. Unbacked cotton jersey, satin: ≈ 0.14–0.17 / 0.53–0.66 / 2.2–2.5 mm per column at 2.5 / 5 / 10 mm. [?] from [V] [Chang & Park 2019](https://koreascience.kr/article/JAKO201928862524018.pdf).
7. Make pull compensation a function of column width, not a constant: loss rose 3× from 2.5 to 5 mm and another 3× from 5 to 10 mm on linen. [?] from [V] same source.
8. Tatami pull ≈ 40–55 % of satin pull at the same span (linen 0.3–0.6 % vs 0.7–1.6 %; jersey 1–4 % vs 1.8–7.4 %). [V] values, [?] ratio — same source.
9. Tear-away paper backing multiplies jersey satin shrinkage by ≈ 0.5 at 2.5–5 mm and ≈ 0.38 at 10 mm; water-soluble film by ≈ 0.63–0.75. [V] values, [?] ratios — same source.
10. Without any backing, scale pull compensation up by about 2× relative to a backed job on knits. [?] from item 9.
11. Scale pull compensation down as fabric thickness and cover factor rise: within one fibre, the thickest fabric shrank 24–44 % as much as the thinnest at 3 mm. [V] [Kang & Ahn 2004](https://koreascience.kr/article/JAKO200411922635149.pdf).
12. Fabric-fibre ordering at equal thickness for pull: silk ≈ polyester < cotton < wool. [V] same source.
13. Low drape coefficient (pliable) ground → more shrinkage: chiffon (18 %) shrank about 3–4× as much as linen (47.9 %). [V] [Chang & Park 2019](https://koreascience.kr/article/JAKO201928862524018.pdf).
14. Knit ground → more pull than woven; treat course direction as ≥ wale direction (jersey 2.2–8.4 % vs 1.8–7.4 %; mesh 6.8–10 % vs 3–6.2 %). [V] same source.
15. On knits expect up to four times the dimensional error across the stretchier direction (−8.8 % vs about ±2 %). [A] [Inga & Jurgita 2026](https://doi.org/10.1177/15589250261440928).
16. On balanced firm wovens, warp/weft/bias orientation need not change pull compensation (p = .37–.65). [V] [Kang & Ahn 2004](https://koreascience.kr/article/JAKO200411922635149.pdf); contradicted at abstract level by [Juchnevičienė et al. 2017](https://doi.org/10.5755/j01.ms.23.2.16095) [A].
17. Flag unbalanced weaves (end and pick counts differing by ≈ 40 % or more) as higher risk when satin runs across the sparser yarn set. [V] observation, [?] threshold — [Kang & Ahn 2004](https://koreascience.kr/article/JAKO200411922635149.pdf).
18. Corners of satin borders sew wider than the straight runs; reduce compensation or density at corners. [A] [Juchnevičienė et al. 2017](https://doi.org/10.5755/j01.ms.23.2.16095).
19. Do not let fill stitches converge on one centre point in round shapes; a hole/defect forms. [A] [Radavičienė et al. 2014](https://doi.org/10.5755/j01.ms.20.1.2911).
20. More elastic thread (high elongation with recovery) → more fabric buckling under the stitches; raise compensation for stretchy threads. [A] [Radavičienė et al. 2012](https://doi.org/10.5755/j01.ms.18.4.3100).
21. Use satin for small individual shapes that must hold their outline, tatami where the overall size of a block must be preserved. [A] [Inga & Jurgita 2026](https://doi.org/10.1177/15589250261440928).
22. On thin or pliable grounds prefer tatami to satin and keep satin narrow. [V] [Chang & Park 2019](https://koreascience.kr/article/JAKO201928862524018.pdf).
23. Satin up to 10 mm did not lower the snag grade (grade 4) on chiffon and jersey; no snag-based width cap can be derived from this test. [V] same source.
24. Stiffness budget: stitch density has the largest effect, then stitch length, then angle; lower density first when the garment must stay soft. [A] [Dutta & Chatterjee 2020](https://doi.org/10.1186/s40691-020-00225-6).
25. Added weight is predictable from base GSM, thread tex and stitch density; report estimated g/m² and thread cost before sewing. [A] [Dutta & Chatterjee 2020 RJTA](https://doi.org/10.1108/rjta-07-2019-0033).
26. Thread consumption can be computed from design parameters. [A] [Rho et al. 2021](https://doi.org/10.1177/00405175211061028).
27. Drape loss is driven by base-fabric drape, stitch density and thread tenacity; large dense areas on drapey fabric should trigger a warning. [A] [Dutta & Chatterjee 2026](https://doi.org/10.1108/rjta-12-2024-0216).
28. Choose a moderate rather than maximum density for best perceived appeal, quality and clarity. [A] [Naveed et al. 2026](https://doi.org/10.1108/rjta-08-2025-0192).
29. Prefer polyester thread for run reliability, viscose for lustre. [A] same source.
30. Viscose rayon thread can stain in washing (grade 4–5); prefer polyester for dark thread on light garments. [V] [Chang & Park 2019](https://koreascience.kr/article/JAKO201928862524018.pdf).
31. Count needle penetrations per area as a damage/comfort score: more penetrations raise air permeability and lower tensile strength. [A] [Ripka & Zasornova 2021](https://doi.org/10.31891/2307-5732-2021-299-4-187-191); [A] [Boz 2022](https://doi.org/10.32710/tekstilvekonfeksiyon.940003).
32. A straight embroidery edge is the weakest boundary and a wavy one the strongest; avoid long straight dense edges across a stress line. [A] [Ripka & Zasornova 2021](https://doi.org/10.31891/2307-5732-2021-299-4-187-191).
33. Backing selection inputs: ground-fabric thickness and design density. [V] [Lim & Heo 2022](https://koreascience.kr/article/JAKO202211750760733.pdf).
34. Backing by design size: removable (heat/water-soluble) for large areas that must stay light, permanent for small logos. [A] Emekli & Ünal 2020.
35. Skin-contact areas: water-soluble interlining. [A] [Ünal & Acar 2022](https://doi.org/10.31881/tlr.2022.20).
36. Coated waterproof fabrics: prefer contour/run stitches over satin and use paper plus non-fusible wadding. [A] [Swielam 2021](https://doi.org/10.21608/idj.2021.158758).
37. Minimise trims: missed trims were 45 % of defects in one factory study. [S] [Angelova et al. 2016](https://e-university.tu-sofia.bg/e-publ/search-det.php?id=5212).
38. Expect top-thread breaks to be the main stop cause (70.7 % of stops in one run); score designs on features likely to raise breaks. [V] [Sofronova & Chakarova 2026](https://www.mdpi.com/2673-7248/6/4/120).
39. Production defect baseline to compare against: 1–10 % of items, dominated by missing stitches and design displacement. [V] same source.
40. For knits, displacement defects come from hooping, orientation to the wales and weak backing; output placement marks and a recommended fabric orientation with the design. [V] causes, [?] rule — same source.
41. Photo check of a tatami fill: recover line angle and spacing with a Hough transform and compare with the digitized values. [A] [Shih, Kuo & Cheng 2016](https://doi.org/10.1177/0040517515609253).
42. Photo defect classes worth detecting: missing stitch, misregistration, joint defect, floating ground yarn. [A] [Kuo & Juang 2015](https://doi.org/10.1177/0040517515590410).
43. Photo accuracy check: measure sewn width against design width on a calibrated image; method uncertainty about ±3.3 %. [A] [Juchnevičienė et al. 2018](https://doi.org/10.1080/00405000.2018.1552423).
44. Pucker can be graded on the five-class AATCC 88B scale from images; methods exist for seams and need adapting. [S] [Xin, Baciu & Hu](https://ira.lib.polyu.edu.hk/bitstream/10397/4340/1/Xin_Image-based_evaluation.pdf).
45. Free-standing lace on soluble ground: expect 30–35 % shrinkage with long stitches or wide spacing; keep base stitches short and close. [S] [Bunka bulletin](https://bunka.repo.nii.ac.jp/record/523/files/001031444_04.pdf).
46. Test protocol to calibrate the program on a new fabric: sew 50 mm tall satin columns of 2.5, 5 and 10 mm spaced across a 300 mm gauge, rest 24 h flat, measure the gauge. [V] [Chang & Park 2019](https://koreascience.kr/article/JAKO201928862524018.pdf); [V] [Kang & Ahn 2004](https://koreascience.kr/article/JAKO200411922635149.pdf).

---

## 6. Open items for whoever continues

- Allow epubl.ktu.edu, matsc.ktu.lt, fashionandtextiles.springeropen.com, jtatm.textiles.ncsu.edu, dergipark.org.tr, e3s-conferences.org, tlr-journal.com and bunka.repo.nii.ac.jp, then read the tables of entries 3–15, 21–23, 26–27. These are open access and would roughly triple the quantitative content of this file.
- The Semantic Scholar bulk download (4,403 records) is saved at /tmp/claude-0/s/364799766322/scratchpad/work/ss/bulk1.json and the two Korean PDFs read in full are at /tmp/claude-0/s/364799766322/scratchpad/papers/ks_JAKO200411922635149.pdf and /tmp/claude-0/s/364799766322/scratchpad/papers/ks_JAKO201928862524018.pdf (scratchpad; may be cleared).
- Chinese (CNKI) and Japanese (J-STAGE) literature was searched only through web search; no embroidery-specific pucker/shrinkage experiment was surfaced beyond the two items listed (entries 15 and 36).
