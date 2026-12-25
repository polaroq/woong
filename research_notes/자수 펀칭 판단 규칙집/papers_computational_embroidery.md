# Research papers on computer-generated embroidery digitizing ("punching") — literature sweep

Compiled 2026-12-25. Scope: computer-science / graphics / HCI / CAD / textile-engineering **papers** (patents are in `patents_and_papers.md`, written by another researcher, and are not repeated here).
Reader: a developer building a program that turns artwork into embroidery files on top of Ink/Stitch. Open problems referred to throughout:

- **(a)** cleaning and vectorizing artwork
- **(b)** splitting it into objects / layers
- **(c)** choosing stitch type, direction, overlap (pull compensation, underlap) and order
- **(d)** cutting complex shapes into satin columns
- **(e)** judging quality without sewing

## How to read the evidence tags

| Tag | Meaning |
|---|---|
| **[V]** | I read it in the paper's full text (section given where I recorded it) |
| **[A]** | From the paper's abstract only (arXiv / Crossref / Semantic Scholar record) |
| **[S]** | From a search-engine excerpt, a Semantic Scholar auto-summary ("TLDR"), or another paper's description of it — not from the paper itself |
| **[?]** | My own inference or design suggestion; not stated by any source |

Every numeric threshold below carries one of these tags. Anything tagged [S] should be re-checked against the paper before it is hard-coded.

## 0. What was searched, and the access limits that shape this file

- **Sources queried:** arXiv API (31 hits for "embroidery" plus ~30 topic queries), Crossref `/works` (17 of 20 keyword queries succeeded; ~320 filtered titles), Semantic Scholar (keyword search was rate-limited to uselessness — almost every call returned HTTP 429 — but the *batch* and *citations/references* endpoints worked, so I snowballed from seed papers: references of EmbroiderAnything and Zhenyuan 2023; citations of Zhenyuan 2023, MSEmbGAN, Guan 2021, Tian 2006; references and citations of the Kaunas accuracy papers), MDPI article pages, and web search for everything else.
- **Full text was reachable only on arXiv and MDPI.** ACM, IEEE, Springer, Wiley, Elsevier, SAGE, ResearchGate, university repositories (UWSpace, White Rose, Goldsmiths, ISTA, KTU, HAL) are outside the session's network allow-list. Papers hosted only there are at [A] or [S] level. This is the main weakness of the survey: the three papers most relevant to problem (d) (Tian 2005, StrokeStyles 2022, Takato 2019) and the one most relevant to stitch-type choice by geometry (Guan 2021) could not be read in full.
- **Code repositories were not opened** (GitHub access is not enabled for this session); code availability is quoted from the papers or search results.
- **"Stitch Meta-programming"**: no paper, preprint or project page with this title was found in arXiv, Crossref or web search. It may be an unpublished or differently-titled work; treated as not found.
- **No paper was found** that (i) predicts a machine stitch *sequence* (DST/PES) with a neural network or LLM, (ii) models underlay selection, (iii) predicts embroidery puckering by simulation, or (iv) automatically scores the quality of a machine-embroidery design before sewing with validation against experts. These are recorded as gaps in §3, not as oversights.

Papers already summarised in `../자수 펀칭 자동화 프로그램 설계/vector_to_stitch_algorithms.md` and `image_to_vector_methods.md` (Arkin et al. lawn-mowing / zigzag pocket machining, Choset boustrophedon, Lien & Amato ACD, knitting compilers, VTracer, StarVector, LayerPeeler, AmodalSVG, SAM 3, etc.) are **not** repeated; this file adds papers absent from those notes and goes deeper on the ones they mention only by abstract (EmbroiderAnything, EmbroMaster, MSEmbGAN, Zhenyuan 2023, Chen et al. 2012). That earlier note says the random-needle rendering papers "were searched and not found"; they are found and listed here (B50–B56).

---

## 1. Bibliography (104 entries)

Read level: **Full** = full text read or skimmed with the relevant sections read; **Abs** = abstract; **Exc** = search excerpt / auto-summary / secondary description; **Title** = existence and bibliographic data only.
"Use" = which open problems it informs; a dash means background only.

### 1A. Automatic digitizing, stitch generation, embroidery CAD

| ID | Authors (year) | Venue | Link | One-line contribution | Read | Use |
|---|---|---|---|---|---|---|
| B01 | Bischof, Liu (Zhenyuan), Spirig, Stoll, Porfírio, Bickel (2026) | arXiv preprint (ETH Zürich) | [arXiv 2612.17744](https://arxiv.org/abs/2612.17744) | Training-free photo → machine-ready stitch file; segments and stitch directions both derived from a structure tensor on DINOv3 features; 988 images; perceptual user study | Full | a b c e |
| B02 | Liu (Zhenyuan), Piovarči, Hafner, Charrondière, Bickel (2023) | Computer Graphics Forum 42(2):397–409 | [doi](https://doi.org/10.1111/cgf.14770) | Interactive: colour image + user direction field → streamline stitch pattern; sources/sinks of the divergence field seed streamlines | Abs | c |
| B03 | Tian, Luo, Hu (2005) | J. Computer-Aided Design & Computer Graphics 17(12):2625–2630 (Chinese) | [ResearchGate record](https://www.researchgate.net/publication/291506839) | "Shape decomposition algorithm in embroidery": arbitrary region → stroke-like sub-regions via a straight-skeleton variant, for satin | Exc | **d** |
| B04 | Tian, Luo, Hu (2006) | Computer-Aided Design 38(2) | [doi](https://doi.org/10.1016/j.cad.2005.08.004) | Spiral-fashion (contour) fill path: region → ring sub-regions in a binary tree → spiral per ring + linking path | Exc | c |
| B05 | Guan, Luo, Li, Wang, Liu, Wang, Jin (2021) | The Visual Computer 37:2553–2565 | [doi](https://doi.org/10.1007/s00371-021-02216-0) | Image → embroidery-look texture; **graph-cut assigns satin / long-short / edge stitch per region by width** | Exc | b c |
| B06 | Hu, Yang, Fang, Huang, Li, Sheng, Lee (2024/2025) | IEEE TVCG 31(9):5334–5347 | [doi](https://doi.org/10.1109/TVCG.2024.3447351) | MSEmbGAN: stitch classifier (satin / tatami / flat by region shape) + per-region texture GAN; 30K-image dataset made in Wilcom 9.0 | Abs | c e |
| B07 | Chen, Gu, Liang, Shi, Jin, Huo, Gao (2026) | arXiv preprint (Nanjing Univ.) | [arXiv 2611.35475](https://arxiv.org/abs/2611.35475) | EmbroMaster: expert rule base + LLM planning agent → per-object stitch "blueprint"; image synthesis only | Full | b c e |
| B08 | Chen, McCool, Kitamoto, Mann (2011, 2012) | SIGGRAPH 2011 poster; Graphics Interface 2012 pp. 131–139 | [doi (poster)](https://doi.org/10.1145/2037715.2037794) | Embroidery modelling + real-time rendering; stitch placement procedures from line drawings; thread lighting model | Exc | c e |
| B09 | Cui, Sheng, Zhang (2017) | Computer Animation & Virtual Worlds | [doi](https://doi.org/10.1002/cav.1725) | Image → segmented regions → parametric 3D stitch patterns + Phong lighting | Abs | e |
| B10 | Shen, Cui, Sheng, Zhang (2017) | MultiMedia Modeling (MMM) | [doi](https://doi.org/10.1007/978-3-319-51814-5_20) | Embroidery simulation that keeps illumination via intrinsic decomposition | Exc | e |
| B11 | L. Zhang, M. Li, L. Zhang, X. Liu, Z. Tang, Y. Wang (2022) | Sustainability 14(12):7094 | [MDPI](https://www.mdpi.com/2071-1050/14/12/7094) | MasterSu: CorelDraw plug-in generating layered long-short stitch from an outline + one direction curve per region | Full | c |
| B12 | Takato, Endo, Kuriyama (2019) | FIT2019 (Japan), Toyohashi Univ. of Technology | [PDF listing](http://val.cs.tut.ac.jp/PDF/FIT2019Takato.pdf) | Kanji font image → per-stroke segmentation (deep net + thinning) → per-stroke stitches joined at crossings; sewn and compared with a commercial app | Exc | **d** |
| B13 | Andreadis, Lampridou, Sherar (2015) | J. Automation and Control Engineering 3(1):15–22 | [doi](https://doi.org/10.12720/joace.3.1.15-22) | CAD embroidery font digitizing for East-Asian character sets; user sets break lines and stroke order | Exc | d |
| B14 | Lee Y.-S., Lee S.-W. (2000) | KIPS conference (Korea) | (Korean proceedings; found by search only) | Tatami ("누비기") fill algorithm using Bézier curves | Exc | c |
| B15 | (Korean authors, 2008) | Korean journal | [koreascience JAKO200803657007391](https://koreascience.kr/article/JAKO200803657007391.page) | Embroidery data generation and handling based on image vectorizing | Exc | a c |
| B16 | Jeong, Seo, Chun, Kwon (2008) | Korean journal | [koreascience JAKO200820055489437](https://koreascience.kr/article/JAKO200820055489437.page) | Path planning of a multi-articulated embroidery robot from image data | Exc | c |
| B17 | Wenjin, Xiangzhou (2011) | Energy Procedia | [doi](https://doi.org/10.1016/j.egypro.2011.12.261) | "Optimization and Simulation of Stitches based on DXF File" | Title | c |
| B18 | Wu, Yang, Zhang, Hu (2009) | CCDC 2009 / ISECS 2009 | [doi](https://doi.org/10.1109/CCDC.2009.5195164) | Restoring region contours from existing stitch data (reverse engineering) | Title | a e |
| B19 | Li, Liu (2009) | Modern Applied Science 3(6) | [doi](https://doi.org/10.5539/mas.v3n6p141) | Scanned embroidery artwork of straight lines and arcs → DXF by image processing + polynomial fitting | Abs | a |
| B20 | Fan, Hu (2011; 2012) | ICEMI 2011; Applied Mechanics and Materials 268–270 | [doi](https://doi.org/10.1109/ICEMI.2011.6037915) | Colour-pattern outline capture in HSI space; LoG contour + fill simulation | Abs | a |
| B21 | Qiao (2024) | AIARS 2024 | [doi](https://doi.org/10.1109/AIARS63200.2024.00109) | "Automatic Generation and Optimization Design of Embroidery Patterns Based on Image Processing" | Title | – |
| B22 | (unsigned, 1986) | Computer-Aided Design | [doi](https://doi.org/10.1016/0010-4485(86)90212-5) | "Computer-aided embroidery" (early note) | Title | – |
| B23 | Sofronova, Angelova (2021) | Industria Textila 72(5) | [doi](https://doi.org/10.35530/it.072.05.202017) | Systematic classification of digital stitch lines; notes vendor terminology is inconsistent | Abs | c |
| B24 | Bozov, Zaharieva-Stoyanova (2025) | Int. Conf. Automatics and Informatics | [doi](https://doi.org/10.1109/ICAI67591.2025.11324692) | Stitch-agnostic, technique-aware data model (integer arrays, not objects) for cross-stitch software | Abs | – |
| B25 | Belyaeva, Kotyurgina (2021) | Proc. Higher Education Institutions: Textile Industry Technology | [doi](https://doi.org/10.47367/0021-3497_2021_2_83) | Fleury's algorithm to build an Euler cycle on a cross-stitch pattern | Title | c |
| B26 | Caruso, Caruso (2010) | arXiv (in French) | [arXiv 1001.4268](https://arxiv.org/abs/1001.4268) | Combinatorics of cross-stitch; thread-length-minimal traversals | Exc | c |
| B27 | Keshavarz-Kohjerdi, Hung (2019) | arXiv / journal series on supergrid graphs | [arXiv 1904.02581](https://arxiv.org/abs/1904.02581) | Hamiltonian cycles/paths in L-, C-, O-shaped supergrid graphs; motivated by "minimum trace of computerized embroidery machine" | Abs | c |
| B28 | Liu, Hodgins, McCann (2017) | NPAR 2017 | [doi](https://doi.org/10.1145/3092919.3092925) | Photograph → single continuous quilting path; approximately solves a Rural Postman Problem over required/optional edges | Exc | c |
| B29 | Seehorn et al. (2025) | ACM ASSETS 2025 | [doi](https://doi.org/10.1145/3663547.3746336) | Embroidered tactile graphics; optimisation assigns stitch textures to regions so that neighbours are distinguishable | Abs | c |
| B30 | Silvano, Mercolita, Nillo, Panga, Rellas, Loquias, Cerillo (2024) | EECSI 2024 | [doi](https://doi.org/10.1109/EECSI63442.2024.10776517) | Low-cost embroidery conversion kit with Python image → G-code digitizer; accuracy measured on closed squares | Abs | e |

### 1B. Textile-engineering measurements usable as pull-compensation / quality evidence

| ID | Authors (year) | Venue | Link | One-line contribution | Read | Use |
|---|---|---|---|---|---|---|
| B31 | Radavičienė, Jucienė, Juchnevičienė, Čepukonė, Viļumsone, Briedis, Baltina (2014) | Materials Science (Medžiagotyra) 20(1) | [doi](https://doi.org/10.5755/j01.ms.20.1.2911) | Round test shapes filled in different stitch directions on three wovens: shape and size rarely match the digital design; converging stitches make a hole at the centre | Abs | c e |
| B32 | Juchnevičienė, Jucienė, Radavičienė (2017) | Materials Science 23(2) | [doi](https://doi.org/10.5755/j01.ms.23.2.16095) | 60 × 60 mm square ring, 6 mm wide contour: width closest to design in warp direction; corners wider than segment centres | Abs | c e |
| B33 | Juchnevičienė et al. (2018) | Materials Science 24(4) | [doi](https://doi.org/10.5755/j01.ms.24.4.18843) | Same square rings at 6/10/14/18/22 mm contour width; inaccuracy of outer and inner width vs fabric thread direction | Abs | c e |
| B34 | Juchnevičienė et al. (2019) | Autex Research Journal | [doi](https://doi.org/10.1515/aut-2018-0047) | Five contour widths 6–22 mm: in most cases the sewn contour is **narrower** than designed | Abs | c e |
| B35 | Radavičienė, Jucienė (2013) | Proc. Estonian Academy of Sciences 62(3) | [doi](https://doi.org/10.3176/proc.2013.3.04) | Woven fabric buckles between needle penetrations inside a 6 × 60 mm element; depends on fabric linear filling / porosity | Abs | c e |
| B36 | Jucienė, Radavičienė (2012) | Fibres & Textiles in Eastern Europe (listing) | [listing](https://bibliotekanauki.pl/articles/231873) | Thread type vs accuracy: sewn width and area smaller than design; largest elongation on the bias | Exc | c |
| B37 | (authors not captured) (2026) | J. Engineered Fibers and Fabrics | [doi](https://doi.org/10.1177/15589250261440928) | Embroidered QR codes: deviation by module size, fabric, stitch type, direction; satin vs tatami behave differently | Abs | c e |
| B38 | Sofronova, Sofronov (2020) | E3S Web of Conferences 207 | [doi](https://doi.org/10.1051/e3sconf/202020703004) | Positioning dispersion of single stitches vs step length and machine speed, measured in the frame | Abs | c e |
| B39 | Dutta, Chatterjee (2020; 2026) | Fashion and Textiles; Research J. Textile and Apparel | [doi 2020](https://doi.org/10.1186/s40691-020-00225-6), [doi 2026](https://doi.org/10.1108/rjta-12-2024-0216) | Regression predicting embroidered-fabric stiffness / drape from stitch density, stitch length, angle, thread properties | Abs | e |
| B40 | Kuo, Hsu, Shih (2011) | Textile Research Journal | [doi](https://doi.org/10.1177/0040517511399963) | Automatic pattern recognition and colour separation of embroidery fabric images | Abs | a |
| B41 | Kuo et al. (2012) Parts I–III | Textile Research Journal | [I](https://doi.org/10.1177/0040517511435012), [II](https://doi.org/10.1177/0040517512438130), [III](https://doi.org/10.1177/0040517512441994) | Embroidery image colour analysis: filtering, Gustafson–Kessel clustering, GA search for the repeat, cluster-validity index | Abs | a |
| B42 | Shih, Kuo, Cheng (2016) | Textile Research Journal | [doi](https://doi.org/10.1177/0040517515609253) | Automated colour, shape and texture analysis of **tatami** embroidery; recovers tatami line angle and spacing from an image | Abs | e |
| B43 | Kuo, Juang (2016) | Textile Research Journal | [doi](https://doi.org/10.1177/0040517515590410) | Recognition and classification of embroidered textile defects in manufacturing | Title | e |
| B44 | Shi, Ni, Xu, Sun, Cai (2023) | Frontiers in AI and Applications (DSIE) | [doi](https://doi.org/10.3233/FAIA220710) | Texture features (GLCM, Tamura, etc.) of basic stitches in simulation embroidery | Abs | e |
| B45 | Sun, Yang, Lan, Gao (2026); Song, Li, Liu (2025) | Mathematics 14(8):1259; Textile Research Journal | [doi](https://doi.org/10.3390/math14081259), [doi](https://doi.org/10.1177/00405175251385539) | Stitch-type detectors on photographs (YOLO variants) for heritage embroidery; 3,050-image, 8-class dataset | Abs / Title | e |
| B46 | Rho, Lee, Jeong, Lim (2021) | Textile Research Journal | [doi](https://doi.org/10.1177/00405175211061028) | Equation for thread consumption from embroidery design parameters (conductive lines) | Abs | e |
| B47 | Ahn, Kim (2022) | Textile Research Journal | [doi](https://doi.org/10.1177/00405175221075062) | Machine vision locates devices on fabric → CAD → embroidery data for conductive paths | Abs | c |
| B48 | Kyosev, Elschner, Bittrich, Patel (2024) | TTPF 2023 proceedings | [doi](https://doi.org/10.2478/9788367405355-001) | Embroidery data → 3D thread geometry → FEM-ready file (topology-based) | Exc | e |
| B49 | Zhou, Ren, Sorkine-Hornung (2024) | Computer Graphics Forum | [arXiv 2401.05533](https://arxiv.org/abs/2401.05533) | Fabric–thread interaction simulation (mass-spring + C-IPC) to preview smocking from a stitch path | Abs | e |

### 1C. Embroidery rendering, style transfer, generative synthesis (preview side)

| ID | Authors (year) | Venue | Link | One-line contribution | Read | Use |
|---|---|---|---|---|---|---|
| B50 | Yang, Zhou, Sun, Li (2012) | VINCI 2012 | [doi](https://doi.org/10.1145/2397696.2397709) | Random-needle (乱针绣) rendering: image → regions + vector fields + detail; multilayer rendering | Exc | c |
| B51 | Zhou, Sun, Yang (2014) | J. Zhejiang Univ. SCIENCE C | [doi](https://doi.org/10.1631/jzus.C1400099) | Controllable stitch layout; user guide curves change stitch orientation | Exc | c |
| B52 | Yang, Sun, Ma, Yang (2016); Yang, Sun (2018) | CGI 2016; Multimedia Tools & Applications | [doi](https://doi.org/10.1145/2949035.2949038), [doi](https://doi.org/10.1007/s11042-017-4882-8) | "Paint with Stitches": style definition + image-based rendering of random-needle embroidery | Exc | – |
| B53 | Yang, Sun, Wang, Li (2018) | MMM 2018 | [doi](https://doi.org/10.1007/978-3-319-73603-7_39) | Stitch-based stylization by sparse modelling | Exc | – |
| B54 | Ma, Sun, Wu, Guo (2018); Ma, Sun (2019) | PCM 2018; Multimedia Tools & Applications | [doi](https://doi.org/10.1007/978-3-030-00764-5_62), [doi](https://doi.org/10.1007/s11042-019-08053-7) | Markov-chain model choosing intersecting stitches sequentially, avoiding single-layer artefacts | Exc | c |
| B55 | Ma, Sun (2022) | The Visual Computer 38(11):3667–3679 | [doi](https://doi.org/10.1007/s00371-021-02195-2) | Multilayer stitch generation by local growth with a uniformity metric | Exc | c |
| B56 | Zhu, Zhao, Zhang, Liu (2022) | J. Computer-Aided Design & Computer Graphics | [doi](https://doi.org/10.3724/SP.J.1089.2022.18962) | DIY tool: clustering into sub-regions, single / multi-layer stitch models with length and orientation, preview + marked draft | Abs | c |
| B57 | Qian, Xu, Cao, Guan, Pu (2019); Qian et al. (2020) | Multimedia Tools & Applications 78:995–1016; IJPRAI | [doi](https://doi.org/10.1007/s11042-018-6002-9), [doi](https://doi.org/10.1142/S0218001420590454) | Embroidery-style simulation; CNN style transfer guided by CRF semantic masks | Exc / Abs | – |
| B58 | Beg, Yu (2020) | arXiv | [arXiv 2003.02909](https://arxiv.org/abs/2003.02909) | Style transfer / CycleGAN embroidery preview; per-colour "split style transfer" | Full | e |
| B59 | Yang, Hu, Ou, Zhong, Peng, Zhu, Li, Sheng (2022) | VRCAI 2022 | [doi](https://doi.org/10.1145/3574131.3574430) | Unpaired embroidery GAN with separate colour and texture attention | Abs | – |
| B60 | Wei, Ko (2022) | IJPRAI | [doi](https://doi.org/10.1142/S0218001422520188) | Segmentation + synthesis of embroidery art images with CNNs | Abs | – |
| B61 | Ma, He, He, Chen, Liu, Jin, Wang (2025) | ACM TOG 44(6), Art. 271 | [arXiv 2509.18948](https://arxiv.org/abs/2509.18948) | One-shot embroidery look via contrastive LoRA; presale preview; digitizing still manual in Wilcom | Full | e |
| B62 | Fang (2026) | Textile & Leather Review | [doi](https://doi.org/10.31881/tlr.2026.3849) | Flux LoRA + ControlNet (Canny, colour) + Quickshift masks for controllable embroidery images | Abs | – |
| B63 | Yu, Tao, Wang (2025) | Sustainability 17(17):7657 | [MDPI](https://www.mdpi.com/2071-1050/17/17/7657) | Miao embroidery pattern generation with Stable Diffusion + LoRA; patterns later digitized | Abs | – |
| B64 | Peng, Guan, Xue (2026) | EEISS 2026 | [doi](https://doi.org/10.1109/EEISS69782.2026.11584567) | Stitch-structure (height) extraction from embroidery photos: brightness-gradient map vs fine-tuned image-edit model | Abs | e |
| B65 | (authors not captured) (2024) | Int. J. Clothing Science and Technology | [doi](https://doi.org/10.1108/ijcst-04-2023-0062) | Texture-constrained CycleGAN (TCGAN) for embroidery style migration | Abs | – |
| B66 | Heritage-pattern generators: Chen (2026, SR-GAN, JVCIR); Rao et al. (2026, npj Heritage Science); CACC (2026); Guo et al. (2025, C&C) | various | [doi](https://doi.org/10.1016/j.jvcir.2026.104707), [doi](https://doi.org/10.1038/s40494-026-02342-9), [doi](https://doi.org/10.1145/3804601.3804735), [doi](https://doi.org/10.1145/3698061.3726964) | Diffusion / GAN generation of regional embroidery *images* (Cantonese, Hunan, Yi …) | Abs / Title | – |
| B67 | Xia, Zhang, Chaturvedi, Yi, Wu, Rushmeier, Dorsey (2025) | ACM TOG 44(4) | [doi](https://doi.org/10.1145/3731178) | Capture real threads, fit a thread scattering model, predict fabric appearance before making it | Abs | e |
| B68 | Yao, Liu, Yao, Xu, Mi (2024) | Chinese CHI 2024 | [doi](https://doi.org/10.1145/3758871.3758909) | Parametric 3D reconstruction of 50+ Su embroidery stitch procedures | Abs | – |
| B69 | Takahashi, Fukusato (2018) | SIGGRAPH 2018 Posters | [doi](https://doi.org/10.1145/3230744.3230758) | "Stitch": interactive design + simulation for hand-sewn embroidery | Abs | – |

### 1D. HCI / computational fabrication with machine embroidery

| ID | Authors (year) | Venue | Link | One-line contribution | Read | Use |
|---|---|---|---|---|---|---|
| B70 | He, Isenberg, Isenberg (2023) | IEEE VIS workshop / arXiv | [arXiv 2309.02864](https://arxiv.org/abs/2309.02864) | Charts embroidered through commercial auto-digitizing; practical rules on what auto-digitizing handles badly | Full | a c e |
| B71 | Glazko, Arugunta, Chan, Jimenez-Garcia, Sharmin, Mankoff (2025) | arXiv | [arXiv 2510.16223](https://arxiv.org/abs/2510.16223) | Generative-AI images for real embroidery; which prompt constraints make them digitizable | Full | a |
| B72 | Chang, Yu, Gao, Roumen (2026) | ACM (UIST-family venue) / arXiv | [arXiv 2609.08311](https://arxiv.org/abs/2609.08311) | StitchOver: seam-aware rewrite of stitch plans; defect taxonomy; 0 defects vs 7/10 | Full | c e |
| B73 | Chang, Gao, Noma, Feng, Yang, Shinoda, Ta, et al. (2024/2025) | SCF '25 / arXiv | [arXiv 2412.02891](https://arxiv.org/abs/2412.02891) | OriStitch: functional embroidery; greedy nearest-next ordering; multi-hooping as set cover; hierarchical SVG export | Full | c |
| B74 | Hamdan, Voelker, Borchers (2018) | CHI 2018 | [doi](https://doi.org/10.1145/3173574.3173656) | Sketch&Stitch: photo of a pen sketch on fabric → colour-separated layers → embroidery | Exc | a |
| B75 | Jiang, Haynes, Pourjafarian, Borchers, Steimle (2024); EmbroForm (2026) | UIST 2024; CHI 2026 | [doi](https://doi.org/10.1145/3654777.3676431), [doi](https://doi.org/10.1145/3772318.3790731) | Embrogami / EmbroForm: design tools emitting embroidery vector files for shape-changing textiles and pull-up strings | Abs | – |
| B76 | Endow, Rakib, Srivastava, Rastegarpouyani, Torres (2022) | CHI 2022 | [doi](https://doi.org/10.1145/3491102.3502117) | Embr: characterises conductive hand stitches; thread modelling tool | Abs | – |
| B77 | Zhao, Wu (2026) | UIST 2026 / arXiv | [arXiv 2608.00294](https://arxiv.org/abs/2608.00294) | Textro: e-textile toolkit; circuit layout re-designed so every segment is a one-stroke stitch path | Full (Sec. 6.1) | c |
| B78 | Wolz, Aschauer, Mayr-Stalder (2019); Klimczak, Solomon (2022); Everson et al. (2024, 2026) | SIGGRAPH Studio 2019; CITE Journal; CS-education venues | [doi](https://doi.org/10.1145/3306306.3328009) | TurtleStitch: block-based turtle-geometry programming of embroidery; education studies | Abs / Exc | – |
| B79 | Levin, Huang, Mustakos (2020) | Software (CMU), no formal paper found | (project; see `vector_to_stitch_algorithms.md`) | PEmbroider: Processing library for computational embroidery | Exc | – |
| B80 | Post, Orth, Russo, Gershenfeld (2000) | IBM Systems Journal 39(3) | [doi](https://doi.org/10.1147/sj.393.0840) | E-broidery: numerically controlled embroidery of conductive textiles | Exc | – |
| B81 | Ota, Funabora (2025) | arXiv | [arXiv 2510.23188](https://arxiv.org/abs/2510.23188) | Cord-embroidery patterns as constraints for a pneumatic fabric actuator | Abs | – |

### 1E. Layer ordering / amodal vectorization newer than the existing vectorization notes

| ID | Authors (year) | Venue | Link | One-line contribution | Read | Use |
|---|---|---|---|---|---|---|
| B82 | Law, Kang (2024) | arXiv | [arXiv 2409.06648](https://arxiv.org/abs/2409.06648) | Closed-form depth ordering of flat-colour shapes from convex-hull overlap; curvature-based completion | Full (Sec. 2) | **b** |
| B83 | He, Lu, He, Gu, Sun, Cohen-Or, Huang (2026) | arXiv | [arXiv 2612.20683](https://arxiv.org/abs/2612.20683) | HALO: VLM object/part parsing + occlusion graph verified on contact bands + amodal completion → layered SVG | Full (Sec. 4) | **b** |
| B84 | Jiang, Heckert, Adesso, Haas, Zhang (2026) | arXiv | [arXiv 2611.36075](https://arxiv.org/abs/2611.36075) | Underdraw: census of how designers draw hidden geometry in 108K SVGs; curve-space completion model | Full (census) | b c |
| B85 | Favreau, Lafarge, Bousseau (2017) | ACM TOG (SIGGRAPH Asia) | [doi](https://doi.org/10.1145/3130800.3130888) | Photo2ClipArt: Monte-Carlo tree search over layerings using cues at junctions | Exc | b |
| B86 | CelVec (2026); Park et al. (2026); Zhang et al. (2026) | arXiv; EMNLP 2026; arXiv | [2612.21794](https://arxiv.org/abs/2612.21794), [2609.14657](https://arxiv.org/abs/2609.14657), [2603.14925](https://arxiv.org/abs/2603.14925) | Coupled line–colour graph for cel art; VLM hierarchical parsing to grouped SVG; illustration → line / flat / shadow / highlight layers | Abs | a b |
| B87 | Maruani et al. (2026) | CVPR 2026, pp. 26824–26834 | (known only through HALO's description) | "Illustrator's Depth": per-pixel layer-index map for illustrations | Exc | b |

### 1F. Stroke / shape decomposition with clear transfer to satin columns

| ID | Authors (year) | Venue | Link | One-line contribution | Read | Use |
|---|---|---|---|---|---|---|
| B88 | Berio, Leymarie, Asente, Echevarria (2022) | ACM TOG 41(3) | [doi](https://doi.org/10.1145/3505246) | StrokeStyles: glyph outline → overlapping, crossing strokes via medial axis, concavity links and seven junction types; no training data | Abs + Exc | **d** |
| B89 | Zou, Yan (2001) | IEEE Trans. SMC-B 31(3):401–407 | (found by search; DOI not verified) | Skeletonization of ribbon-like shapes: constrained Delaunay triangulation → regular vs singular regions | Exc | d |
| B90 | Xu, Xu, Kang, Salesin, Pan, Shum (2006) | ACM TOG 25(2):239–267 | [doi](https://doi.org/10.1145/1138450.1138454) | Decompose a painting into brush strokes using a stroke library | Exc | d |
| B91 | Bessmeltsev, Solomon (2019) | ACM TOG / arXiv | [arXiv 1801.01922](https://arxiv.org/abs/1801.01922) | Line-drawing vectorization with polyvector (frame) fields to disambiguate junctions | Abs | a d |
| B92 | Wong, Takahashi (2013) | The Visual Computer | [doi](https://doi.org/10.1007/s00371-013-0809-1) | Image → single non-intersecting line; per-region tensor fields steer the line | Exc | c |
| B93 | Magne, Binninger, Wiersma, Sorkine-Hornung (2026) | CGF / arXiv | [arXiv 2606.01910](https://arxiv.org/abs/2606.01910) | Single continuous vector stroke from text or image; names embroidery as target | Abs | c |

### 1G. Tool-path planning with clear transfer to fills and travel

| ID | Authors (year) | Venue | Link | One-line contribution | Read | Use |
|---|---|---|---|---|---|---|
| B94 | Zhao, Gu, Huang, Garcia, Chen, Tu, Benes, Zhang, Cohen-Or, Chen (2016) | ACM TOG 35(4) | [doi](https://doi.org/10.1145/2897824.2925958) | Connected Fermat spirals: region → sub-regions each filled by one spiral → joined into one continuous curve | Abs | c |
| B95 | Bedel, Coudert-Osmont, Martínez, Nishat, Whitesides, Lefebvre (2022) | Computer Graphics Forum | [doi](https://doi.org/10.1111/cgf.14488) | Closed space-filling curves with controlled local orientation | Abs | c |
| B96 | Chermain, Zanni, Martínez, Hugron, Lefebvre (2023) | ACM TOG (SIGGRAPH 2023) | [doi](https://doi.org/10.1145/3592412) | Dense cyclic infill aligned with a line field to control anisotropic reflection | Abs | c |
| B97 | Hergel, Hinz, Lefebvre, Thomaszewski (2019) | ACM TOG (SIGGRAPH Asia) | [doi](https://doi.org/10.1145/3355089.3356509) | Strictly continuous deposition: no transfer moves within or across layers | Abs | c |
| B98 | Gupta, Guo, Boddeti, Krishnamoorthy (2021) | arXiv | [arXiv 2109.01769](https://arxiv.org/abs/2109.01769) | Minimum-turn-cost path is NP-hard even on a simple polygon; space-filling-curve decomposition heuristic | Abs | c |
| B99 | Zhang, Liu, Dutta, Chen, Su, Zhang, Wang, Wang (2024) | arXiv | [arXiv 2410.16851](https://arxiv.org/abs/2410.16851) | 2-RoSy direction field → periodic scalar field → iso-curves with near-equal hatching distance | Abs | c |
| B100 | Tu, Wei, Yatani, Igarashi, Zwicker (2020) | ACM TOG | [arXiv 2012.07959](https://arxiv.org/abs/2012.07959) | Example-based synthesis of continuous curve patterns (motif fills) | Abs | c |
| B101 | Building blocks cited by B01/B02: Jobard & Lefer 1997 (evenly spaced streamlines); Kang, Lee, Chui 2007 (edge tangent flow); Knöppel et al. 2013/2015 (direction fields, stripe patterns); Felzenszwalb & Huttenlocher 2004; Di Zenzo 1986 | various | (reference lists of B01, B02) | Standard algorithms the embroidery papers assemble | Title | c |

### 1H. Adjacent benchmarks and learning set-ups

| ID | Authors (year) | Venue | Link | One-line contribution | Read | Use |
|---|---|---|---|---|---|---|
| B102 | Li et al. (2025/2026) | ACL 2026 / arXiv | [arXiv 2511.09483](https://arxiv.org/abs/2511.09483) | CrochetBench: image/text → executable crochet DSL; scored by execution | Abs | e |
| B103 | Islam (2026) | arXiv (being withdrawn per its arXiv comment) | [arXiv 2612.17594](https://arxiv.org/abs/2612.17594) | KnitDraft: machine-knitting programs with expert revision history | Abs | e |
| B104 | AutoSew (WACV 2026); seam-pucker and seam-defect vision papers | arXiv | [2602.22052](https://arxiv.org/abs/2602.22052), [1510.07234](https://arxiv.org/abs/1510.07234), [1510.07905](https://arxiv.org/abs/1510.07905) | Garment-seam prediction; neural grading of seam pucker in five classes; airbag seam defect detection | Exc | e |

