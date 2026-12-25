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
- **Full text was read only from arXiv and MDPI.** The task brief said other hosts are blocked by the network proxy and not to probe them; the one publisher-side host I tried (an institutional repository) failed to resolve, and I did not try others. Papers hosted only at ACM, IEEE, Springer, Wiley, Elsevier, SAGE, ResearchGate or university repositories are therefore at [A] or [S] level. This is the main weakness of the survey: the three papers most relevant to problem (d) (Tian 2005, StrokeStyles 2022, Takato 2019) and the one most relevant to stitch-type choice by geometry (Guan 2021) could not be read in full.
- **Code repositories were not opened** (GitHub access is not enabled for this session); code availability is quoted from the papers or search results.
- **"Stitch Meta-programming"**: no paper, preprint or project page with this title turned up in the arXiv and Crossref listings or in the one web search made for it. It may be an unpublished or differently-titled work; treated as not found.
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
| B03 | Tian, Luo, Hu (2005) | J. Computer-Aided Design & Computer Graphics 17(12):2625–2630 (Chinese) | [ResearchGate record 291506839 (URL built from the record number)](https://www.researchgate.net/publication/291506839) | "Shape decomposition algorithm in embroidery": arbitrary region → stroke-like sub-regions via a straight-skeleton variant, for satin | Exc | **d** |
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
| B15 | (Korean authors, 2008) | Korean journal | KoreaScience record JAKO200803657007391 ([URL built from the record ID, not opened](https://koreascience.kr/article/JAKO200803657007391.page)) | Embroidery data generation and handling based on image vectorizing | Exc | a c |
| B16 | Jeong, Seo, Chun, Kwon (2008) | Korean journal | KoreaScience record JAKO200820055489437 ([URL built from the record ID, not opened](https://koreascience.kr/article/JAKO200820055489437.page)) | Path planning of a multi-articulated embroidery robot from image data | Exc | c |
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
| B36 | Jucienė, Radavičienė (2012) | journal not verified (Polish Library of Science listing) | [listing](https://bibliotekanauki.pl/articles/231873) | Thread type vs accuracy: sewn width and area smaller than design; largest elongation on the bias | Exc | c |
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
| B72 | Chang, Yu, Gao, Roumen (2026) | ACM proceedings (DOI 10.1145/3830398.3830717; same DOI prefix as Textro's UIST '26 paper, so probably UIST '26 [?]) / arXiv | [arXiv 2609.08311](https://arxiv.org/abs/2609.08311) | StitchOver: seam-aware rewrite of stitch plans; defect taxonomy; 0 defects vs 7/10 | Full | c e |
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
| B94 | Zhao, Gu, Huang, Garcia, Chen, Tu, Benes, Zhang, et al. (2016) | ACM TOG 35(4) | [doi](https://doi.org/10.1145/2897824.2925958) | Connected Fermat spirals: region → sub-regions each filled by one spiral → joined into one continuous curve | Abs | c |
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


---

## 2. Per-paper detail (method, numbers, limits, code/data)

Only papers with content a developer can act on are expanded. Section numbers in brackets are the paper's own.

### 2.1 B01 — EmbroiderAnything (Bischof et al., 2026) — the most complete open description of an automatic digitizer

Source for everything in this subsection: [arXiv 2612.17744](https://arxiv.org/abs/2612.17744), full text read. Code is stated to be at github.com/rbischof/EmbroiderAnything [V, not opened].

**What it is and is not.** Input: any photograph or illustration with the object on a removable background. Output: a stitch file for a home machine. Style: *thread painting* — two layers of long running rows (a "carpet" base layer and a top layer) whose spacing blends two thread colours per segment. It contains **no satin columns, no tatami fill, no underlay and no pull compensation** [V]. It is therefore a source for segmentation, direction, sequencing and evaluation logic, not for logo-style stitch-type choice.

**Governing premise [V, abstract]:** "neither stitches nor segment boundaries should cross a salient edge". Stitch rows run *along* salient edges; segment boundaries sit *on* them. One structure tensor produces both.

**Pipeline [V, Sec. 3 and Appendix A]**

1. *Features.* Resize so the longer side is 1024 px; DINOv3 ViT-B/16 patch tokens, upsampled by AnyUp to a working grid of 1301 cells on the longer side (0.076 mm per cell for a 99 mm pattern); features normalised to unit length. Needs up to 24 GB of GPU memory [V, A.1].
2. *Edge strength.* Multichannel structure tensor J(x) = Σ_c ∇f_c ∇f_cᵀ (Di Zenzo); Gaussian smoothing; edge strength s = √λ₁, scaled so its 99th percentile over the object equals 1 [V, 3.1, A.1]. A second structure tensor from image luminance is normalised the same way and added before smoothing, because DINO features miss fine material texture such as knit or wood grain [V, 3.3].
3. *Segmentation.* Watershed seeded at **every** local minimum of s gives thousands of atoms (2,482 in the paper's example). Graph merge in the Felzenszwalb–Huttenlocher manner with boundary weight = (mean s along the shared boundary) × (1 − cosine similarity of the two segments' mean features); the scale constant is bisected until K = 162 segments remain. Then a *blend merge*: repeatedly merge the adjacent pair whose union is best explained by a two-thread linear blend, stopping when the mean residual would exceed τ_c = 4 ΔE (CIE76), and never merging across a boundary whose mean s > 0.4. Median result: 121 segments [V, 3.2, A.2].
4. *Thread colours per segment.* First principal axis of the segment's pixel colours in CMY; the two thread colours are the 10th and 90th percentile along it; if the two ends are within 8 ΔE the segment uses one thread. Chroma is raised 15 % to offset the desaturation of interleaved threads. Each end snaps to the nearest spool under CIEDE2000; if both ends land on the same spool, the end that loses less moves to its second-nearest spool. The thread covering more area becomes the carpet thread [V, A.3].
5. *Direction field.* θ = minor eigenvector of the tensor smoothed at σ_d = 0.5 mm (their user study preferred 0.5 mm over 2 mm with probability 0.75). In featureless areas, normalized convolution at a 4 mm scale fills the field, so "a bare panel takes a single direction" and a featureless disc follows its rim [V, A.4].
6. *Border ownership.* Relative depth from Depth Anything V2. Where adjacent segments differ by more than 4 % of the object's depth range, the boundary is assigned to the nearer segment, and the farther segment ignores the tensor in a band of about 3 mm — so rows of the occluded part run straight into the occluder instead of bending to follow its outline [V, 3.3, A.4]. Their user study could not resolve an effect of this step [V].
7. *Row tracing.* Evenly spaced streamlines (Jobard–Lefer). Carpet layer spacing 0.25 mm. Top layer: rows of covered width w = 0.33 mm at spacing w/d(x), where d is the coverage fraction needed for the colour blend. The covered width exceeds the thread diameter "because a stitch spreads under tension". A row changes colour only where the new colour would hold for at least 2 mm [V, A.5].
8. *Chaining rows into continuous sewing.* Per colour, connect strokes by "hops". A hop is valid only if it stays on the object, its lateral deviation from the local stitch direction is ≤ 0.4 mm, and it is either shorter than about 1.5 mm or within 10° of θ for at most 4 mm. Greedy nearest-valid-entry traversal, followed by maximum-weight matching of stroke ends with union-find to reject cycles [V, A.6].
9. *Pruning.* Remove a stroke shorter than 5 mm if removing it raises the local tone error by ≤ 0.02 (top layer) or leaves ≤ 20 % of its footprint bare (carpet) [V, A.6].
10. *Routing without cuts.* The needle may sew back over already-sewn rows of the same thread, into the same holes, until a valid hop reaches an unsewn row. On the paper's rooster example this cut machine time from 162 to 74 min and thread cuts from 729 to 276 [V, A.7].
11. *Machine-time budget ladder.* Relax (max hop 4 mm, τ_c 4 ΔE, K 162) → (12 mm, 12 ΔE, 81) → (30 mm, 30 ΔE, 24); minimum stitch length rises from 0.7 mm to 1.2 mm at the tightest budget [V].
12. *Ridge threads for features thinner than a thread* (a whisker of 0.15–0.30 mm). A ridge is where s, taken across the normal of θ, exceeds the median of s in a neighbourhood six thread-widths wide by τ_r = 0.1. Ridges and strips too thin to fill are skeletonised; each branch longer than 1.5 mm is sewn on top of the fill as one continuous stroke in the underlying image colour [V, A.8].

**Machine-time model [V, B.1, B.4].** time = stitches / 800 spm + 12 s per thread cut (measured on a BERNINA B 770 QE PRO: slow down, cut, move, anchor, accelerate). Thread cuts account for a median 72 % of machine time (IQR 67–77 %).

**Evaluation [V, Sec. 4, Tables 1–2].**
- Metrics: machine time, number of cuts, coverage (fraction of the object under thread), LPIPS (AlexNet) and median ΔE between the input and a flat rasterisation of the stitches, both blurred at twice the thread width.
- All 988 UHRSD test images processed. On 100 held-out images: median 121 segments, 62 min, 215 cuts, 98.5 % coverage, LPIPS 0.050.
- Replacing one component at a time raises LPIPS by: CIELAB instead of deep features +4 %; SLIC superpixels +31 %; edge-tangent-flow direction +39 %; SAM 3 masks as segments +54 %; one stitch angle per segment +34 % (and +27 % machine time, +60 % cuts).
- User study: 1,427 pairwise responses from 28 participants, fitted with a Bradley–Terry model with ties (Davidson). LPIPS agrees with the human choice in 71 % of decisive comparisons when the LPIPS difference exceeds 30 %, but only 54 % when it is under 10 %. The chosen pattern had higher coverage in only 44 % of comparisons and more stitches in 62 %.
- A differentiable inverse-rendering optimiser applied to the stitches (nvdiffrast, MSE + SSIM) was **rejected** by participants (preference 0.11–0.12); it straightened rows and reduced coverage from 99.0 % to 95.8 %.
- Zero-shot VLM baselines asked for stitch polylines under a 3,000-vertex budget [V, B.8]: 12B-parameter models sew almost nothing (coverage 2 %, 7 %); a 27B model fills flat silhouettes (65 %); the two frontier models place parts correctly but "sew each part as one segment of parallel rows" and invent texture (coverage 86 % / 82 %). A frontier model used as a coding agent that *writes a digitizing program* reached 96 % coverage in 10.6 min of machine time against 92 min for the paper's method, failing where background removal was wrong.
- Palette: a retail thread kit is far from optimal; the best 8 spools give RMS colour error 30.8 against 47.3 for the kit [V, App. C].
- Preview rendering: Mitsuba 3 path tracing; a thread is two twisted plies with a hair BSDF plus a diffuse lobe; absorption calibrated per spool following Xia et al. (B67) [V].

**Failures the authors report [V].** Rows break apart on large flat areas with no edges (letters on a road sign); palette snapping shifts hue (red → magenta with 28 spools); the white bobbin thread shows on the front.

**Limits for our use [?].** Median 62 min and 215 trims per design is far outside commercial logo practice; the method never decides between stitch types. Its reusable parts are: the edge-respecting segmentation, the direction field with flat-area fallback, the hop validity rules, the time model, and the evaluation protocol.

The paper cites a 1919 hand-embroidery manual (Shen Shou, *Xuehuan Xiupu*) as the only formal precedent it found for direction rules, and cites the SoftSight patent US 6,836,695 as prior automatic digitizing [V] (patent covered in `patents_and_papers.md`).

### 2.2 B02 — Directionality-Aware Design of Embroidery Patterns (Liu Zhenyuan et al., 2023)

Source: [doi 10.1111/cgf.14770](https://doi.org/10.1111/cgf.14770) (abstract), plus what B01 says about it.

- Input: a multi-colour image plus a **user-specified** direction field. The stitch pattern is found by extracting sources and sinks from the divergence of the vector field, tracing streamlines from them, then optimising the streamlines "to guarantee a smooth and connected stitching pattern"; the result approximates the colour distribution under the directionality constraint [A].
- Manual effort it needed, as measured by its successor: 287–848 hand-placed points to outline 3–16 regions, plus 67–111 direction strokes per image [V in B01]. Thread 0.4 mm; two interleaved threads per region [V in B01].
- Its reference list is a useful map of the building blocks: evenly spaced streamlines (Jobard & Lefer; farthest-point seeding), stripe patterns and globally optimal direction fields (Knöppel et al.), closed space-filling curves with orientation (B95), whole-cloth quilting (B28), continuous-line art (B92), weighted Voronoi stippling [S, Semantic Scholar reference list].
- Code: github.com/desmondlzy/embroidery-streamlines [S, not opened].
- Limit: full text not read; no thresholds extracted.

### 2.3 B07 — EmbroMaster (Chen et al., 2026) — rule base + LLM planner

Source: [arXiv 2611.35475](https://arxiv.org/abs/2611.35475), method and supplementary sections read.

- Task: flat design → photorealistic image of multi-stitch Su (hand) embroidery. **It does not output stitches**; the authors say their composition order "does not specify a physical stitching sequence" [V, 3.4].
- *Formalised craft knowledge* [V, A.2], built with Su embroidery experts:
  - taxonomy: point stitches (knot), line stitches (chain), surface stitches (plain, layered, long-short, crisscross);
  - style level (decorative / transitional / realistic) and a stitch budget (how many distinct stitch types a piece may use);
  - a general table: semantic region × style → candidate stitches;
  - four special rules that override the table: flower stamens → knot; animal fur → long-short or crisscross; transparent insect wings → long-short; **region scale: plain stitch is reserved for small elements, and a large region needing stratified coverage takes layered stitch (plain stitch laid in successive connected batches).**
- *Planning agent* [V, 3.3, B.1]: a multimodal LLM plus SAM 3 does (1) semantic understanding — identify embroidery units by meaning and by region scale, (2) mask generation, (3) rule retrieval, (4) stitch assignment. Output is a JSON "blueprint" {(object, mask, stitch)}, exactly one stitch type per object, special rules applied before general rules, editable by the user.
- *Composition* [V, 3.4]: objects are rendered and composited **from the largest mask to the smallest**, because "compositing a large region after a smaller one may overwrite details such as eyes or stamens"; mask area is the proxy for semantic scale; a 9 × 9 Gaussian feather at borders.
- *Evidence that rules matter* [V, Sec. 4]: with craft planning, rule compliance rises from 0.617 to 0.975; stitch classification accuracy of the rendered result 0.712. Ten Su embroidery experts rated 30 groups on aesthetics, realism, stitch accuracy, stitch appropriateness and fabrication feasibility (5-point scale). General-purpose VLM + image-model baselines "exhibit inappropriate stitch assignments".
- Data: StitchAtlas — museum photographs, 20 curated pairs per stitch for six stitches [V, 3.2].
- It characterises MSEmbGAN (B06) as assigning "three predefined stitch types to color regions using region-width heuristics" [V, 2.2].
- Transfer [?]: the architecture — expert rule table with priority overrides, retrieved into an LLM that must answer in a fixed JSON schema with one decision per object — is directly reusable for machine digitizing; the hand-stitch vocabulary is not.

### 2.4 B05 — Guan et al. (2021): stitch type by graph cut on region width

Source: search excerpts of the paper ([doi](https://doi.org/10.1007/s00371-021-02216-0); open copies exist at the University of Leeds repository and at Zhejiang University but could not be fetched).

- Three stitch styles: long-short, satin and edge stitch. The system uses features of the three to segment regions and label stitch style automatically, with no user interaction [S].
- Labelling is a graph cut with data costs and label costs. "The data costs of the satin stitch and the long-short stitch are roughly equal at a width of about sW"; a label cost favouring long-short handles irregular shapes; satin "is suitable for striped shapes with shorter width"; edge stitch is used on region boundaries [S]. **The numeric value of sW was not visible in any excerpt.**
- Direction: per region; if it cannot be inferred, the main direction of the region's bounding box is used; edge-stitch direction varies along the shape [S].
- Output is a texture (recoloured reference stitch textures placed by a UV map) plus a normal map for garment preview, not a stitch file [S].
- This is the only paper found that poses satin-versus-fill as an explicit energy minimisation over geometry. Worth obtaining in full.

### 2.5 B06 — MSEmbGAN (Hu et al., 2024/2025)

Source: [doi](https://doi.org/10.1109/TVCG.2024.3447351) abstract and search excerpts of the paper and supplement.

- A stitch classifier detects regions and classifies each as satin, tatami or flat "according to the shape of the region"; a region-aware generator synthesises stitch texture per region; a colourisation network keeps colours consistent [A][S]. The classifier's features and thresholds were not visible.
- Dataset: more than 30K images produced by designers in Wilcom 9.0, 256 × 256 px; more than 13K aligned artwork–embroidery pairs and more than 17K single-stitch images; four labels (three single-stitch types and one multi-stitch) [A][S]. The authors say it will be released; a mirror listing exists on hyper.ai [S, not verified].
- Value for us [?]: it is the only large corpus of *professionally digitized* designs paired with source artwork mentioned in the literature. At 256 px it carries stitch-type-per-region labels but not stitch coordinates.

### 2.6 B03, B04 — Tian, Luo, Hu (Tsinghua): the two embroidery-CAD geometry papers

Sources: search excerpts of the 2005 Chinese paper; Semantic Scholar auto-summary of the 2006 paper ([doi](https://doi.org/10.1016/j.cad.2005.08.004)).

- **2005, shape decomposition for satin [S].** Goal: decompose a region of arbitrary shape into stroke-like sub-regions, each approximately symmetric about a polyline axis, so that satin stitches can be laid perpendicular to the axis. Method: a variant of the straight skeleton; the skeleton is pruned; candidate partition lines are generated from the fork points of the pruned skeleton. Nothing more (selection criterion among candidates, thresholds) was visible.
- **2006, spiral fill [S].** Input: region contours and the spiral interval. The region is decomposed into ring-shaped sub-regions organised in a binary tree; a basic spiral path is generated per sub-region from continuous contour offsets, and linking paths join them.
- A later Chinese paper cited by the Kaunas group, "An Algorithm of Finding Path of Embroider Suture Needle" (2003), exists by title only [S].

### 2.7 B08–B10 — modelling and rendering embroidery from stitches

- Chen, McCool, Kitamoto, Mann [S]: three stages — analysis (regions, boundaries and details extracted from the image), modelling (stitch style, colour and parameters chosen per region; stitches placed in surface space, with contour extraction and "stitch-placement procedures based on traditional embroidery techniques" for line drawings), rendering (per-stitch lighting by averaging a Phong/Blinn model over an infinitesimally thin cylinder; layers for 2.5D relief). Thesis: Xinling Chen, University of Waterloo, 2011.
- Cui, Sheng, Zhang [A]: 3D stitch model → library of stitch patterns; image segmented into regions whose parameters drive the patterns; Phong lighting.
- Shen et al. [S]: intrinsic image decomposition so that the simulated embroidery keeps the photograph's illumination.
- Use [?]: a cheap real-time preview (lit thin cylinders) is enough for layout checks; B01's path-traced twisted-ply model is for final visuals.

### 2.8 B50–B56 — random-needle embroidery series (Sun Zhengxing's group, Nanjing University)

All at [S] / [A] level. Hand-embroidery style of crossing straight stitches in several layers. Recurring structure: decompose the image into regions, a vector (orientation) field and a detail layer; lay stitches layer by layer; control uniformity.
- Layout control by user guide curves (B51) [S]; sequential choice of intersecting stitches as a Markov chain to avoid artefacts within a layer (B54) [S]; local growth with a uniformity metric so that crossings stay evenly distributed per layer (B55) [S]; a DIY tool that clusters the image into sub-regions and sets stitch length and orientation per region, with a single-stitch model and a multi-layer stitch model (B56) [A].
- Use [?]: the uniformity metric idea transfers to randomised long-short ("fur") fills; nothing here addresses machine constraints.

### 2.9 B11 — MasterSu (2022): an explicit long-short layering algorithm

Source: [MDPI full text](https://www.mdpi.com/2071-1050/14/12/7094), skimmed.

- User input: the outline of each region and **one texture-direction curve per region** (their example has 13 regions); colours by K-means [V].
- Generated stitch: variegated (long-short) stitch in layers [V]:
  - *starting layer* — outer edge neat, stitch lengths alternating long and short from the boundary;
  - *transition layers* — divergent or convergent transitions when consecutive layers have different numbers of end points; threads are shortened to intersection points;
  - *finishing layer* — thread length floats so that end points land exactly on the target outline.
  - Layers are derived from the contour curve, the direction curve, the thread length l and the thread width w.
- Limits [V]: one stitch family; a guide for hand embroiderers, not a machine file.

### 2.10 B40–B42 — embroidery image analysis in Textile Research Journal (Kuo's group)

All [A].
- Colour separation of embroidery fabric scans: pre-filter with a hybrid median filter plus bilateral filter; cluster in the a*b* plane with Gustafson–Kessel clustering, reported better than K-means, K-medoid, fuzzy C-means and SOM for this material; choose the number of colours with a cluster-validity (partition) index; find the repeat unit with a genetic algorithm (B41).
- Tatami analysis (B42): fuzzy C-means for colours, moment invariants for shape, and an entropy filter + threshold + **Hough transform to recover the angle and spacing of tatami lines** from an image.
- Use [?]: B41 for colour-count selection in problem (a); B42 as a sew-out verification tool — measure the sewn fill angle and row spacing from a scan and compare with the design values.

### 2.11 B31–B36 — the Kaunas University of Technology accuracy series (quantified pull distortion)

All [A] unless marked. Protocol of the series: design a simple element digitally, sew it on woven fabrics that differ in weave and density, then measure the sewn geometry against the digital design. One abstract (B35) names the tools: Wilcom Embroidery Software 2006, a Barudan BEVT-Z901CA machine, 700 stitches per minute, six specimens in warp and weft directions; B32 names 65 % polyester / 35 % cotton fabrics.

- Filled circles with different fill directions on three wovens: shape and dimensions "failed to conform" to the digital image in most cases; **when the stitch direction converges on the middle of the element, a hole appears** because of the concentration of stitches at the centre (B31).
- Sewn width and area are smaller than the digital design; elongation is greatest when sewing on the bias of the fabric (B36) [S]. Polyester embroidery thread showed the greatest area non-conformity [S].
- Square ring 60 × 60 mm with a 6 mm wide contour: the width closest to the design was obtained in the warp direction; **width at the corners is larger than at the centres of the segments** (B32).
- Square rings with contour widths 6, 10, 14, 18, 22 mm: "in most cases" the sewn contour is narrower than designed (B34); the error differs between whole width and inner width and depends on fabric thread direction and fabric structure (B33).
- Inside a 6 × 60 mm element the woven fabric is compressed and buckles between needle penetrations; buckling depends on the fabric's linear filling and porosity (B35).
- A related methods paper reports the measurement method's own error as about −2.4 % with expanded uncertainty about 3.3 % [S] — this is the uncertainty of measuring, not the size of pull distortion.
- **Gap:** the per-width percentages are in the full texts, which were unreachable. The series gives the *sign and structure* of the correction (narrower along the stitch, corner build-up, fabric-direction dependence, centre hole in radial fills), not a ready table.

### 2.12 B37, B38, B30 — further measured accuracy

- Embroidered QR codes (B37) [A]: deviations were systematic. Most accurate finder pattern at 8.8 mm size (deviation ≈ 0 %). Woven fabric and the vertical direction on knit: −2 % to +2.6 %. Horizontal direction on knit: up to −8.8 %, about four times worse. "Satin stitch ensured precise shaping of individual modules, while tatami stitch preserved the overall Finder Pattern size." ANOVA: size is the dominant factor. The ISO/IEC 18004 finder-pattern check is proposed as a quality predictor.
- Single-stitch positioning (B38) [A]: dispersion of each X/Y step measured against step length and machine speed over the whole travel, without unhooping, "to evaluate the ability to produce elements as small as possible". Numbers not in the abstract.
- Low-cost kit (B30) [A]: accuracy 89.28 % on closed squares over 16 segments per design; wider contours were *less* accurate than narrow ones.
- Stiffness (B39) [A]: in a multiple regression for embroidered-fabric bending stiffness, **stitch density is the most influential parameter**, followed by other design and thread parameters; embroidery also makes the fabric more anisotropic and less drapeable.

### 2.13 B70–B77 — HCI papers with practical digitizing rules

- **He, Isenberg, Isenberg (B70)** [V]: using a commercial auto-digitizer, (1) convert filled areas and line work in *separate* passes, because "the line texture within the bar may distort the bar's outline" when converted together — areas, line-texture fills and outlines are digitized as separate parts and reassembled; (2) text digitized from the image "often yielded bad results" — replace it with the software's built-in lettering; (3) continuous elements sew cleanly, small scattered elements (dot textures) give an unclean front and tangled thread on the back; (4) the back of the fabric is a useful diagnostic. Canvas with a 2.5 oz cut-away stabilizer gave their best results. Ratings are subjective.
- **Glazko et al. (B71)** [V]: image generators only produced digitizable art when the prompt forced a simple, minimal-detail silhouette with a clean outline on a white background and told the model to "strictly avoid any appearance of embroidery". Level of detail and number of colours dominated digitizing quality.
- **StitchOver (B72)** [V]: defect taxonomy used for evaluation — thread breakage, thread fraying, bird nesting, pattern distortion, floated stitches. Commercial software "can automatically adjust stitch parameters (density, underlay) but assume homogeneous material across the design". Their fix for seams: replace penetrations in the risky zone by one long jump stitch across the seam (minimum length from presser-foot size and seam width), add support stitches parallel to the seam, stitch-down "underlay" patterns to flatten seam intersections, and shortened stitches around shape-defining points. Result: 0 defective samples against 7 of 10 without it.
- **OriStitch (B73)** [V]: path order by "a greedy distance-based algorithm that iteratively selects the next nearest stitching path"; multi-hooping posed as set cover and solved greedily; export as hierarchical SVG (hoop layer > stitch-type group > path order).
- **Sketch&Stitch (B74)** [S]: photograph a pen sketch on the hooped fabric, separate by pen colour, send each colour layer to embroidery software.
- **Textro (B77)** [V, Sec. 6.1]: a three-way junction "cannot be stitched in a single continuous one-stroke path because the machine can only proceed from one branch to another sequentially"; the authors redesign the object so that it splits into single-stroke segments at places where a break is harmless. Specific to circuits, but the principle — choose where the unavoidable breaks fall — is general.
- **Seehorn et al. (B29)** [A][S]: regions, lines and points of a graphic are vertices of a graph; an optimisation assigns stitch textures so that neighbours contrast enough to be told apart by touch; spacing and distinctiveness were the measurable properties that mattered; post-processing took up to 45 minutes and SVG-to-stitch automation is listed as future work.

### 2.14 B82–B87 — deciding which shape is on top

- **Law & Kang (B82)** [V, Sec. 2.1–2.2]. Input: colour-quantised raster; each connected component of one colour is a shape S_i. Assumptions: shapes tend to be convex; "smaller occluded objects are on top"; boundaries continue smoothly. Covered-area measure A(i,j) = area(conv(S_j) ∩ S_i) / area(S_i). Ordering energy D(i,j) = A(i,j) − A(j,i). If D > δ then S_i is in front of S_j; if D < −δ, S_j is in front; otherwise same level; δ ∈ [0.01, 0.1]. Build a directed graph and sort topologically; break cycles by deleting the edge with the largest convex-hull symmetric difference. Hidden parts are completed by Euler-elastica curvature inpainting and fitted with Béziers.
- **HALO (B83)** [V, Sec. 4]. A VLM names objects and parts and proposes front/back pairs; each pair is checked on **contact bands** (pixels of one region within a distance r of the other) using a per-pixel layer-index map (Illustrator's Depth, B87): z_ij = median index in j's band − median in i's band; a clear margin overrides the VLM; edges that would create cycles are rejected. Each occluded object is completed independently and the result assembled in topological order.
- **Underdraw (B84)** [V, census]. In 108,584 published SVG files (106,604 parsed) with designers' hidden geometry: 538,167 significant occlusion events. Contour truncation occurs in 88.46 % of events, fragmentation in 18.86 %, interior occlusion in 16.77 % (categories overlap). "Among 249,356 hole-like regions with at least 98 % foreground coverage, 95.2 % are filled in the source" — designers draw the lower shape solid under a fully contained upper shape. The best of 17 geometric continuation rules (ellipse/rectangle fit, mirroring, convex hull, straight and circular-arc continuation, Euler spiral …) reaches hidden-area IoU ≥ 0.8 in only 20.11 % of truncation-only events. 26.1 % of gaps lie within 1.5 px of the straight chord, i.e. simple closure suffices. Model: a ~107M-parameter causal transformer over a 533-token SVG vocabulary; its front end uses 76.9 % fewer anchors than VTracer.
- **Photo2ClipArt (B85)** [S]: Monte-Carlo tree search over possible layerings using layering cues at image junctions.
- **CelVec / Park et al. / Zhang et al. (B86)** [A]: a coupled line–colour graph that links strokes and filled regions by shared contours, end-point binding and containment; recursive VLM parsing into grouped SVG with a human-annotated benchmark; decomposition of an illustration into line art, flat colour, shadow and highlight layers (code: github.com/zty0304/Anime-layer-decomposition).

### 2.15 B88–B91, B12, B13 — decomposing a shape into strokes

- **StrokeStyles (B88)** [A][S]. Segments a glyph outline into overlapping and intersecting strokes without training data or templates. Ingredients: the medial axis; curvilinear shape features marking convex and concave outline parts; *links* joining pairs of concavities; and a taxonomy of **seven junction types — half, T, Y, L, stroke end, protuberance, null**. Half-junctions are found first, from pairs of links on different forks with strong good-continuation at their concavity ends (one stroke passing through a region bounded by the links); the remaining types are found by examining one medial-axis fork at a time, removing used concavities and links as it goes. Criteria: coverage for all types; smoothness and concavity significance for T, Y, L; link salience for T only. The transition of a stroke through a junction starts and ends at the limits of the ligature region produced by the linked concavities. Formulas were not visible.
- **Zou & Yan (B89)** [S]: partition the shape by constrained Delaunay triangulation; classify regular (ribbon) and singular (junction, end) regions; stabilise the singular regions to get an artefact-free skeleton.
- **Xu et al. (B90)** [S]: over-segment, then merge into brush strokes using a library of digitised real strokes; works on paintings with sparse strokes.
- **Bessmeltsev & Solomon (B91)** [A]: frame-field processing "tailored specifically to disambiguate junctions" in line drawings.
- **Takato, Endo, Kuriyama (B12)** [S]: kanji image → deep semantic segmentation (with thinning as preprocessing) into individual strokes → stitches generated per stroke and joined so that crossings look natural → sewn and compared with a commercial application. The only embroidery paper found that segments strokes with a learned model.
- **Andreadis, Lampridou, Sherar (B13)** [S]: an interactive font digitizer in which the user sets break lines and the stroke order per character — i.e. the two decisions that remained manual.

### 2.16 B94–B100, B27, B28 — fills and travel from the tool-path literature

- **Connected Fermat spirals (B94)** [A]: decompose a connected region into sub-regions each fillable by one Fermat spiral, then join them along a graph traversal into one globally continuous, low-curvature curve. Hergel et al. note it does not connect separate components [S].
- **Bedel et al. (B95)** [A] and **Chermain et al. (B96)** [A]: a single closed curve that fills the region while its local direction follows a prescribed field; B96 does this to control anisotropic reflection of printed surfaces — the same optical effect as stitch direction — with a parallelisable optimiser and released code (github.com/mfx-inria/anisotropic_appearance_fabrication [S]).
- **Hergel et al. (B97)** [A]: eliminate all transfer moves; connect paths and optimise the resulting single path for length, smoothness and distance to the model.
- **SFCDecomp (B98)** [A]: minimum-turn-cost tool-path is NP-hard even for a simple polygon → use decomposition heuristics, do not seek optimal row layouts.
- **Zhang et al. (B99)** [A]: 2-RoSy (line) direction field → periodic scalar field → iso-curves with nearly equal hatching distance; reaches 87.5–90.6 % coverage with 1.1 mm fibres around holes.
- **Whole-cloth quilting (B28)** [S]: from a segmented photo, pick required and optional edges and build one continuous sewing path by approximately solving the Rural Postman Problem.
- **Supergrid graphs (B27)** [A]: Hamiltonian cycle/path in general supergrid graphs is NP-complete; L-, C- and O-shaped ones admit linear-time constructions; motivation is the "minimum trace" of an embroidery machine.

### 2.17 B58–B67 — learned preview / synthesis

- All are image-to-image: none emits stitches. EmoLoRA states the production step explicitly: "Once a design is finalized, it can be digitized using Wilcom EmbroideryStudio" by tracing [V, B61 Sec. 4.5]. It also contains an embroidery-to-flat-design module, and a benchmark of 30 reference embroidery images, 50 design images and 20 prompts with HFRD, LPIPS, histogram loss and CLIP score [V].
- Beg & Yu [V]: >8,000 unpaired images; "split style transfer" renders each colour separately.
- Use [?]: a no-sew *visual* preview only; and, in reverse, turning a photo of existing embroidery back into flat art for re-digitizing.

### 2.18 B102, B103 — benchmark design from neighbouring crafts

- CrochetBench [A]: tasks range from stitch classification to image → DSL program; programs are compiled and executed; "performance sharply decreases as evaluation shifts from surface similarity to executable correctness". 6,085 patterns [S].
- KnitDraft [A]: 158 machine-knitting programs with expert revisions; about half of a program changes between versions and 55 % of revisions change a stitch-length setting. Its arXiv comment says data and code were removed and the paper is being withdrawn, so it cannot be built on; the idea of logging expert revisions stands.

---

## 3. Synthesis per open problem

Each block: Takeaway → Cited findings → Inferences (all [?]) → Gaps.

### 3(a) Cleaning and vectorizing artwork

**Takeaway.** The literature has no embroidery-specific vectorizer with an evaluation. What it does give is (i) colour reduction tuned to thread, (ii) evidence on which inputs digitize badly, and (iii) an edge-respecting segmentation that beats generic superpixels and generic segmenters on the embroidery task.

**Cited findings.**
- Segment on deep-feature edges, not colour alone: swapping B01's segmentation for SLIC raised perceptual error by 31 % and for SAM 3 masks by 54 %; using CIELAB instead of deep features only +4 % [V, [B01](https://arxiv.org/abs/2612.17744)]. So for flat art, colour edges are nearly as good as deep features; for photos, generic object masks are too coarse.
- Merge regions when a two-thread blend explains the union within 4 ΔE; stop at strong edges (s > 0.4) [V, B01].
- Snap colours to real spools with CIEDE2000, and raise chroma 15 % when two threads are interleaved [V, B01]. A retail thread kit is a poor palette (RMS 47.3 vs 30.8 for the best 8) [V, B01].
- For scanned embroidery or noisy art: hybrid median + bilateral pre-filter; Gustafson–Kessel clustering in a*b*; choose the colour count by a cluster-validity index [A, [B41](https://doi.org/10.1177/0040517511435012)].
- Digitize areas, line work and text by separate routes; text traced from an image "often yielded bad results" [V, [B70](https://arxiv.org/abs/2309.02864)].
- Level of detail and colour count dominate digitizing quality of generated art; prompts must force flat, minimal-detail, clean-outline, white-background images with no embroidery texture [V, [B71](https://arxiv.org/abs/2510.16223)].
- Illustration can be split into line art / flat colour / shadow / highlight layers by a learned model [A, [B86](https://arxiv.org/abs/2603.14925)]; strokes and fills can be kept as a coupled graph [A, [CelVec](https://arxiv.org/abs/2612.21794)].
- Features narrower than a thread should leave the region pipeline and become centre-line strokes: ridge test τ_r = 0.1 above the local median, skeletonise, keep branches > 1.5 mm [V, B01].

**Inferences [?].** For logo/mascot art the cheapest robust front end is: strip shading (layer decomposition) → quantise in Lab with a validity index capped by the thread budget → over-segment and merge with an edge-strength veto → route thin structures to a centre-line tracer → route text to a lettering engine. Deep features are worth their GPU cost only for photographic input.

**Gaps.** No paper states a minimum feature size, minimum gap or minimum text height for embroidery derived from measurement (B38 measures the machine's positioning dispersion but the numbers are not in its abstract). No benchmark of vectorizers scored on embroidery outcomes exists.

### 3(b) Splitting into objects and layers

**Takeaway.** Layer order for flat-colour art can be computed without training (Law & Kang) and verified locally (HALO's contact bands). How much hidden geometry to add under an upper object is a designer convention that Underdraw measured on 108K SVGs; nobody has measured the embroidery-specific version (underlap in mm).

**Cited findings.**
- Convex-hull overlap energy D(i,j) with δ ∈ [0.01, 0.1], topological sort, cycle breaking by largest hull symmetric difference [V, [B82](https://arxiv.org/abs/2409.06648)].
- Contact-band median comparison of a layer-index map, overriding a VLM's guess when the margin is clear; reject cycle-forming edges [V, [B83](https://arxiv.org/abs/2612.20683)].
- Designers fill 95.2 % of fully covered hole-like regions; simple geometric continuation recovers hidden shape well in only 20.11 % of truncations; 26.1 % of gaps are closed by the straight chord [V, [B84](https://arxiv.org/abs/2611.36075)].
- "Smaller occluded objects are on top" (assumption) [V, B82]; composite large → small so details are not overwritten [V, [B07](https://arxiv.org/abs/2611.35475)].
- Where one segment occludes another, the boundary belongs to the nearer one and the farther one's stitch direction should ignore that boundary within about 3 mm [V, B01] — though B01's user study could not confirm a visible benefit [V].
- Object/part two-level hierarchy from a VLM, with unlabeled "detail shapes" for texture patches [V, B83]; recursive parsing with a grouped-SVG benchmark [A, [B86](https://arxiv.org/abs/2609.14657)].

**Inferences [?].** A workable ordering module: compute D(i,j) for every touching pair; where |D| ≤ δ, fall back to the contact-band test on a depth or layer-index estimate, then to "smaller on top"; sort; sew bottom-first. For underlap, start from chord closure (cheap, right in a quarter of cases) and only extend the lower shape further where the upper shape is fully contained and small — the 95 % "fill the hole" convention comes from screen graphics and ignores thread build-up, so it should not be copied blindly.

**Gaps.** No CS paper quantifies underlap width, or when to *cut out* the lower layer instead of sewing through, for embroidery. That knowledge is only in craft sources (see `complex_satin_handling.md`, `pro_craft_and_quality.md`).

### 3(c) Stitch type, direction, overlap / compensation, order

**Takeaway.** Stitch-type choice appears in the literature in exactly three forms: a width-based energy (Guan), a shape classifier (MSEmbGAN), and a semantic rule table with a size override (EmbroMaster). Direction has one strong automatic method (B01's tensor field) and one interactive one (B02). Sequencing has a calibrated cost model (12 s per trim) and several heuristics. **Underlay does not appear in any paper found**, and pull compensation appears only as textile measurements, not as an algorithm.

**Cited findings — type.**
- Satin vs long-short as a graph cut whose data costs cross at a region width sW; label cost biases irregular shapes to fill; edge stitch on borders [S, [B05](https://doi.org/10.1007/s00371-021-02216-0)].
- Classify regions into satin / tatami / flat by shape [A, [B06](https://doi.org/10.1109/TVCG.2024.3447351)]; described by a later paper as "region-width heuristics" [V, B07].
- Small elements → plain stitch; large regions → layered (split) coverage; semantic overrides (fur → long-short, etc.) take priority over the general table; planning with rules lifted rule compliance from 0.617 to 0.975 [V, B07].
- Satin shapes small modules precisely; tatami preserves overall size [A, [B37](https://doi.org/10.1177/15589250261440928)].
- Adjacent regions should receive distinguishable textures (graph formulation) [A, [B29](https://doi.org/10.1145/3663547.3746336)].
- Vendor terminology for stitch lines is inconsistent; a systematic classification exists [A, [B23](https://doi.org/10.35530/it.072.05.202017)].

**Cited findings — direction.**
- Minor eigenvector of an edge structure tensor smoothed at 0.5 mm; flat areas filled by normalized convolution at 4 mm; one angle per segment is clearly worse (+34 % perceptual error, +27 % time, +60 % cuts) [V, B01]. Edge tangent flow as the direction source is worse (+39 %) [V, B01].
- User-drawn direction field → streamlines seeded at divergence sources/sinks [A, [B02](https://doi.org/10.1111/cgf.14770)]; one direction curve per region drives long-short layers [V, [B11](https://www.mdpi.com/2071-1050/14/12/7094)]; fallback = main direction of the region's bounding box [S, B05].
- Stitch directions that converge on a centre produce a hole [A, [B31](https://doi.org/10.5755/j01.ms.20.1.2911)].
- Accuracy is best along the warp; worst distortion on the bias [A, [B32](https://doi.org/10.5755/j01.ms.23.2.16095)] [S, B36]; on knits the cross direction distorts about four times more than the other (up to −8.8 %) [A, B37].

**Cited findings — compensation.**
- Sewn elements are usually narrower than designed, across contour widths 6–22 mm [A, [B34](https://doi.org/10.1515/aut-2018-0047)]; corners come out wider than segment centres [A, B32]; fabric buckles between penetrations depending on its structure [A, [B35](https://doi.org/10.3176/proc.2013.3.04)].
- Stitches spread under tension, so the covered width per row (0.33 mm) exceeds thread diameter [V, B01].
- Commercial software adjusts density and underlay but assumes one material across the design; local overrides by substrate zone fix defects (0 vs 7/10) [V, [B72](https://arxiv.org/abs/2609.08311)].

**Cited findings — order and travel.**
- Time = stitches / 800 + 12 s × cuts; cuts are a median 72 % of time [V, B01].
- Hop validity rules; greedy traversal + maximum-weight matching; travel by re-sewing over existing rows (162 → 74 min, 729 → 276 cuts) [V, B01].
- Greedy nearest-next path selection; multi-hooping as greedy set cover [V, [B73](https://arxiv.org/abs/2412.02891)].
- Outline routing as a Rural Postman Problem [S, [B28](https://doi.org/10.1145/3092919.3092925)]; Euler cycle by Fleury on cross-stitch grids [Title, B25]; Hamiltonian paths on supergrids [A, [B27](https://arxiv.org/abs/1904.02581)]; three-way junctions force a break, so choose where it falls [V, [B77](https://arxiv.org/abs/2608.00294)].
- Continuous fills: connected Fermat spirals [A, [B94](https://doi.org/10.1145/2897824.2925958)], ring decomposition in a binary tree with linking paths [S, [B04](https://doi.org/10.1016/j.cad.2005.08.004)], orientation-controlled closed curves [A, [B95](https://doi.org/10.1111/cgf.14488), [B96](https://doi.org/10.1145/3592412)]; optimal minimum-turn layouts are NP-hard [A, [B98](https://arxiv.org/abs/2109.01769)].

**Inferences [?].** Best assembly today: geometry decides the *candidate* types (local width from the distance transform against a satin/fill threshold taken from craft sources, since sW is unknown), a rule table with priority overrides decides among candidates and is the thing an LLM is asked to apply, and B01's time model scores alternative sequencings. For direction in flat logo regions, B01's own failure case (rows fragment on large edge-free areas) says to use one angle or one guide curve there and reserve the tensor field for shaded or textured regions. The Kaunas results justify making compensation a function of (stitch direction relative to fabric grain, element width, fabric class) rather than a single number, and adding corner relief.

**Gaps.** Underlay selection; density selection as a function of thread and fabric; tie-in/tie-off placement; any learned model that outputs a stitch sequence; any public dataset of expert-digitized designs with object-level parameters (MSEmbGAN's set is image-level at 256 px).

### 3(d) Cutting complex shapes into satin columns

**Takeaway.** One embroidery paper addresses this head-on (Tian et al. 2005) and one learned approach exists for kanji (Takato et al. 2019); both were reachable only as excerpts. The strongest transferable method is font stroke segmentation (StrokeStyles), which solves the same geometric problem — split an outline into strokes that *overlap and cross* at junctions — with an explicit junction taxonomy.

**Cited findings.**
- Straight-skeleton variant → prune → candidate partition lines from fork points → stroke-like sub-regions each symmetric about a polyline axis → satin perpendicular to the axis [S, [B03](https://www.researchgate.net/publication/291506839)].
- Medial axis + concavity pairs ("links") + seven junction types (half, T, Y, L, stroke end, protuberance, null); a half-junction is one stroke passing through; T/Y/L are judged by coverage, smoothness and concavity significance; strokes are allowed to overlap and intersect [A][S, [B88](https://doi.org/10.1145/3505246)].
- Constrained Delaunay triangulation separates regular ribbon regions from singular junction regions and stabilises the latter [S, B89].
- Learned per-stroke segmentation for kanji, stitches generated per stroke and joined at crossings [S, [B12](http://val.cs.tut.ac.jp/PDF/FIT2019Takato.pdf)]; in an interactive font digitizer the manual inputs were exactly break lines and stroke order [S, [B13](https://doi.org/10.12720/joace.3.1.15-22)].
- Frame-field methods disambiguate junctions in line drawings [A, [B91](https://arxiv.org/abs/1801.01922)].
- Satin is the choice for narrow stripe-like regions; wide or irregular ones go to fill [S, B05]; corners of a satin contour build up wider than straight segments [A, B32].
- Sub-thread-width structures: skeleton branches > 1.5 mm sewn as single strokes on top [V, B01].

**Inferences [?].** A concrete algorithm consistent with these sources: (1) medial axis with distance values; (2) prune by branch length relative to local width; (3) at each fork, pair the two branches with the best tangent continuation and similar width as one *through* stroke (StrokeStyles' half/T case) and treat the third as an abutting stroke that ends inside the through stroke — this is the "overlap" answer; when all three branches continue equally badly (Y) or the junction region is much wider than the branches, cut all three at the junction and cap them — the "split" answer; (4) where local width exceeds the satin limit, hand that part to fill or split-satin; (5) order strokes so abutting strokes are sewn before the through stroke that covers their ends. Steps 3–5 are my synthesis; no paper states them for embroidery.

**Gaps.** No paper gives numeric satin width limits, overlap lengths at junctions, or a rule for overlap versus split validated on sew-outs. No dataset of shapes with expert satin decompositions exists. Full texts of B03, B88 and B12 should be obtained before implementation.

### 3(e) Judging quality without sewing

**Takeaway.** There is no validated automatic quality score for machine-embroidery designs. The literature offers (i) image-space metrics with a measured — and modest — agreement with people, (ii) a machine-time model, (iii) measurement protocols and test coupons for sew-outs, (iv) defect vocabularies, and (v) renderers of increasing cost.

**Cited findings.**
- LPIPS and ΔE between the artwork and a flat rasterisation of the stitches, blurred at twice the thread width; LPIPS matches human choice 71 % of the time when it differs by > 30 % and 54 % when by < 10 %; coverage does not predict preference (44 %) [V, B01].
- Pairwise preference with a Bradley–Terry model with ties is the protocol that produced those numbers (1,427 responses, 28 people) [V, B01]. Expert Likert ratings on five criteria including "stitch appropriateness" and "fabrication feasibility" [V, B07].
- Optimising stitches against a rendering loss made results worse to human eyes [V, B01].
- Rule-compliance rate against an expert rule base as a metric (0.617 → 0.975) [V, B07].
- Machine time and trim count from the stitch file [V, B01]; thread consumption from design parameters [A, [B46](https://doi.org/10.1177/00405175211061028)]; stiffness from stitch density and related parameters, density being the strongest predictor [A, [B39](https://doi.org/10.1186/s40691-020-00225-6)].
- Sew-out checks: Hough transform recovers fill angle and row spacing from a scan [A, [B42](https://doi.org/10.1177/0040517515609253)]; square-ring coupons at several contour widths [A, B33, B34, B30]; QR finder-pattern geometry as a pass/fail [A, B37]; per-step positioning dispersion vs speed and stitch length [A, [B38](https://doi.org/10.1051/e3sconf/202020703004)].
- Defect vocabularies: thread breakage, fraying, bird nesting, pattern distortion, floated stitches [V, B72]; a defect classifier for embroidered textiles exists [Title, [B43](https://doi.org/10.1177/0040517515590410)]; the back of the fabric reveals trouble with small scattered elements [V, B70].
- Rendering: lit thin cylinders in real time [S, B08]; path-traced twisted plies with a hair BSDF and per-spool calibration [V, B01; A, [B67](https://doi.org/10.1145/3731178)]; learned look-alike images [V, B61]. Thread-fabric physics: mass-spring + contact simulation previews gathered fabric from a stitch path [A, [B49](https://arxiv.org/abs/2401.05533)]; embroidery data → FEM-ready 3D thread geometry [S, [B48](https://doi.org/10.2478/9788367405355-001)].
- Benchmarks in neighbouring crafts score by execution, and models that look good on surface similarity fail on executability [A, [B102](https://arxiv.org/abs/2511.09483)].

**Inferences [?].** A defensible pre-sew score is a *bundle*, not one number: hard checks computed from the stitch file (stitch length range, density per area, layer count per point, trims, jump lengths, time), rule-compliance against the house rule base, and the blurred LPIPS/ΔE pair used only to rank clearly different candidates. Small LPIPS differences should be treated as ties. Calibration needs a small pairwise study with digitizers, fitted with Bradley–Terry.

**Gaps.** No pucker or registration-error predictor; no public set of sew-out photographs paired with stitch files and defect labels; no study relating any automatic metric to professional digitizers' judgments of logo-style work.

---

## 4. Rules and algorithms that could be automated directly

Each item names its source and tag. Items tagged [?] in the last column are my adaptations to machine digitizing and are not claims of the cited paper.

| # | Rule / algorithm | Source | Tag |
|---|---|---|---|
| 1 | Neither stitch rows nor region boundaries may cross a salient edge; rows run along edges | B01 abstract | [V] |
| 2 | Edge strength = √(largest eigenvalue) of a multichannel structure tensor, normalised so the 99th percentile on the object is 1; add a luminance tensor for fine texture | B01 §3.1, 3.3 | [V] |
| 3 | Over-segment by watershed at every minimum of edge strength, then merge neighbours with weight = mean boundary strength × feature cosine distance down to a target count (162 default) | B01 §3.2, A.2 | [V] |
| 4 | Merge two regions if a two-thread linear blend fits the union with mean residual ≤ 4 ΔE (CIE76); never merge across a boundary with mean strength > 0.4 | B01 A.2 | [V] |
| 5 | A region needs one thread if its two colour extremes (10th/90th percentile on the principal axis) are within 8 ΔE | B01 A.3 | [V] |
| 6 | Map colours to spools with CIEDE2000; if two wanted colours hit the same spool, move the one that loses less to its second-nearest | B01 A.3 | [V] |
| 7 | Raise chroma 15 % when two thread colours are interleaved to mix a tone | B01 A.3 | [V] |
| 8 | Stitch direction = minor eigenvector of the tensor smoothed at 0.5 mm | B01 A.4 | [V] |
| 9 | In featureless areas, fill direction by normalized convolution at 4 mm so a plain panel gets one direction | B01 A.4 | [V] |
| 10 | Do not use one angle per segment on shaded/photographic regions (+34 % error, +27 % time, +60 % cuts) | B01 Table 2 | [V] |
| 11 | At an occlusion boundary (depth gap > 4 % of range) the nearer region owns the edge; the farther region's direction ignores it within ~3 mm | B01 A.4 | [V] |
| 12 | Do not change thread colour for a run shorter than 2 mm | B01 A.5 | [V] |
| 13 | A connecting travel is acceptable if it stays on the object, deviates ≤ 0.4 mm sideways from the local stitch direction, and is < ~1.5 mm, or within 10° of the direction for ≤ 4 mm | B01 A.6 | [V] |
| 14 | Chain strokes by greedy nearest valid entry, then maximum-weight matching of stroke ends with union-find to forbid cycles | B01 A.6 | [V] |
| 15 | Delete strokes < 5 mm when tone error rises ≤ 0.02 or ≤ 20 % of footprint becomes bare | B01 A.6 | [V] |
| 16 | Travel by re-sewing over existing same-colour rows into the same holes instead of trimming | B01 A.7 | [V] |
| 17 | Budget ladder: relax (max hop, colour tolerance, region count) in three steps; raise minimum stitch 0.7 → 1.2 mm at the tightest | B01 | [V] |
| 18 | Features thinner than one thread: skeletonise, sew each branch > 1.5 mm as a single run on top of the fill | B01 A.8 | [V] |
| 19 | Machine time = stitches / 800 spm + 12 s per trim; weight trims accordingly when comparing sequencings | B01 B.1 | [V] |
| 20 | Satin vs fill by energy minimisation: per-region data costs that cross at a width threshold, plus a label cost favouring fill for irregular shapes | B05 | [S] |
| 21 | Fallback fill direction = main axis of the region's bounding box | B05 | [S] |
| 22 | Scale override: small elements take the simple covering stitch; large regions take layered / split coverage | B07 A.2 | [V] (hand-embroidery rule; machine analogue [?]) |
| 23 | Keep a rule table (semantic region × style → candidate stitches) plus a short list of priority overrides; apply overrides first | B07 A.2 | [V] |
| 24 | Have the LLM planner output a fixed JSON blueprint, one stitch decision per object, after retrieving the rule base; measure rule compliance | B07 §3.3, §4 | [V] |
| 25 | Layer order of touching flat shapes: D(i,j) = A(i,j) − A(j,i), A(i,j) = area(conv(S_j) ∩ S_i)/area(S_i); threshold δ ∈ [0.01, 0.1] | B82 §2.1 | [V] |
| 26 | Resolve the global order by topological sort; break cycles at the edge with the largest convex-hull symmetric difference | B82 §2.2 | [V] |
| 27 | Verify an uncertain front/back pair on contact bands: compare medians of a depth / layer-index map in each region's band near the other | B83 §4 | [V] |
| 28 | Default tie-break: the smaller shape is on top; sew large → small | B82 (assumption), B07 §3.4 | [V] |
| 29 | Where a top shape lies fully inside a lower one, the lower one is normally drawn solid underneath (95.2 % of cases in designer SVGs) | B84 census | [V] (apply to embroidery only for small top shapes [?]) |
| 30 | Close a truncated lower contour with the straight chord when the gap is short; do not rely on geometric continuation beyond that (≥ 0.8 IoU in only 20 % of cases) | B84 census | [V] |
| 31 | Satin decomposition: pruned skeleton → fork points → candidate partition lines → sub-regions symmetric about a polyline axis → stitches perpendicular to the axis | B03 | [S] |
| 32 | Classify each junction (half / T / Y / L / end / protuberance / null) from medial-axis forks and paired concavities; a half-junction is one stroke passing through | B88 | [S] |
| 33 | Separate ribbon parts from junction parts with a constrained Delaunay triangulation and treat the junction triangles specially | B89 | [S] |
| 34 | For lettering, segment strokes first (learned or interactive break lines + stroke order), generate stitches per stroke, then join | B12, B13 | [S] |
| 35 | Contour (spiral) fill: decompose into ring sub-regions in a binary tree, one spiral per ring, linking paths between | B04 | [S] |
| 36 | One continuous fill path: decompose into spiral-fillable sub-regions and join along a traversal of the sub-region graph | B94 | [A] |
| 37 | Order independent paths by greedy nearest-next; group output as hoop > stitch type > path order | B73 | [V] |
| 38 | Treat multi-hooping as set cover and solve greedily | B73 | [V] |
| 39 | Route run-stitch outlines as a Rural Postman tour over required edges, allowing optional edges for travel | B28 | [S] |
| 40 | At a three-way junction a break is unavoidable in a single pass; choose the break where it is hidden or harmless | B77 §6.1 | [V] (generalisation [?]) |
| 41 | Digitize filled areas, line textures and outlines as separate parts, then reassemble | B70 | [V] |
| 42 | Never trace text from the image; substitute the lettering engine | B70 | [V] |
| 43 | Flag designs dominated by small scattered elements (dot textures) as high risk | B70 | [V] |
| 44 | For generated artwork, enforce in the prompt: flat, minimal detail, clean outline, white background, no embroidery texture | B71 | [V] |
| 45 | Choose the colour count with a cluster-validity index after hybrid-median + bilateral filtering; cluster in a*b* (Gustafson–Kessel) | B41 | [A] |
| 46 | Reject or relieve fills whose stitch directions converge on a point (centre hole) | B31 | [A] |
| 47 | Compensation must be positive along the stitch direction (sewn elements come out narrower), and reduced at corners (corners come out wider) | B32, B34 | [A] (sign from papers; magnitudes not available) |
| 48 | Make compensation depend on stitch direction relative to fabric grain; treat knit cross-direction as ~4× worse than woven (−8.8 % vs about ±2 %) | B32, B36, B37 | [A]/[S] |
| 49 | Prefer satin when small individual shapes must be exact; prefer tatami when overall dimension must hold | B37 | [A] |
| 50 | Cap stitch density when hand/stiffness matters: density is the strongest predictor of embroidered-fabric stiffness | B39 | [A] |
| 51 | Allow per-zone parameter overrides keyed to the substrate (seams, thickness changes) rather than one global setting | B72 | [V] |
| 52 | Verify a sew-out by Hough analysis of a scan: recovered fill angle and row spacing vs design values | B42 | [A] ([?] as a QA use) |
| 53 | Standard coupon for calibrating compensation: square rings with contour widths 6, 10, 14, 18, 22 mm, measured in warp and weft | B33, B34 | [A] |
| 54 | Label sew-out defects with a fixed vocabulary: thread breakage, fraying, bird nesting, pattern distortion, floated stitches | B72 | [V] |
| 55 | Score candidate designs with LPIPS + ΔE on a flat stitch raster blurred at 2× thread width; treat differences under ~10 % as ties | B01 §4 | [V] |
| 56 | Do not maximise coverage as an objective; humans did not prefer higher coverage | B01 §4 | [V] |
| 57 | Do not finish with a differentiable-rendering optimisation of stitch positions; people preferred the unoptimised result | B01 §4 | [V] |
| 58 | Collect expert judgments as pairwise choices and fit Bradley–Terry with ties | B01 §4 | [V] |
| 59 | Long-short fill as layers: neat starting layer with alternating lengths, transition layers that merge/split rows, finishing layer with floating length to land on the outline | B11 | [V] |
| 60 | Evaluate a digitizing model by executing its output (stitch file validity, constraint checks), not by similarity to a reference | B102 | [A] |
| 61 | Assign fill textures/angles to adjacent same-colour regions as a graph problem so neighbours differ enough to read as separate | B29 | [A] (visual analogue [?]) |
| 62 | When a frontier model is used, have it write the digitizing program rather than emit stitch coordinates (96 % coverage in 10.6 min machine time vs parallel-row output when asked for stitches) | B01 B.8 | [V] |

---

## 5. Conflicts and cautions between sources

- **Coverage.** B01 found that people chose the higher-coverage pattern in only 44 % of comparisons [V], which runs against the craft emphasis on full coverage. B01's patterns are thread paintings on a home machine, judged on screen renderings and sew-outs of photographs; the result may not carry over to logo work where bare fabric reads as a defect [?].
- **Width and accuracy.** The Kaunas series reports sewn contours narrower than designed across 6–22 mm [A, B34]; the low-cost-kit paper reports that *wider* contours are less accurate [A, B30]; the QR paper reports near-zero deviation at one particular size and stitch-type-dependent behaviour [A, B37]. These are different machines, fabrics and stitch types; none gives a transferable formula.
- **Stitch type by geometry vs semantics.** B05 and B06 decide from region width/shape; B07 argues that semantics must come first and treats size as an override. For machine logo work the craft sources side with geometry first; B07's evidence (rule compliance) is measured on hand-embroidery imagery only.
- **Border ownership.** B01 implements depth-based border ownership but reports that its own user study could not resolve an effect [V]; treat as optional.
- **Layer order heuristics.** "Smaller on top" (B82) and "sew large → small" (B07) agree, but both are heuristics for screen graphics; embroidery sometimes sews a small detail first and lets a border cover its edge (craft sources). No paper tests this.
- **Bibliographic caution.** A ResearchGate listing attributes B03 to a different first author than the journal record; B03's authorship (Tian, Luo, Hu) follows the journal and B04. The first author of B01/B02 appears both as "Liu Zhenyuan" and "Zhenyuan Liu". B37 and B65 author lists were not captured. B103 is being withdrawn by its author.

## 6. What remains open after this sweep

1. Full texts to obtain (all exist openly but on hosts unreachable from this session): Guan et al. 2021 (value of sW and the cost terms), Tian et al. 2005 (partition-line selection), StrokeStyles 2022 (junction formulas), Takato et al. 2019 (kanji stroke network and seam handling), Zhenyuan et al. 2023, the four Kaunas papers (per-width deviation tables), the embroidered-QR paper (deviation tables by stitch type), Sofronova & Sofronov 2020 (positioning dispersion numbers), Liu–Hodgins–McCann 2017 (RPP construction), Chen's Waterloo thesis.
2. Code to inspect: EmbroiderAnything, embroidery-streamlines, anisotropic_appearance_fabrication, SLDgen, Anime-layer-decomposition (not opened here).
3. The MSEmbGAN dataset: availability and licence unverified.
4. Semantic Scholar keyword search was effectively unavailable; coverage of small conference papers (IEEE/Chinese/Korean venues) relies on Crossref titles and is probably incomplete. Chinese-language CNKI literature on 刺绣CAD (where Tian 2005 sits) was not searchable from here and is the most likely place for further satin-decomposition and stitch-generation algorithms.
5. Nothing was found under the title "Stitch Meta-programming".
