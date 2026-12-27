# Outline cases seen: what was drawn in the picture, and what was sewn

State: 2026-12-27. The records are in `outline_cases.json` in this folder: 199 objects, 198 of them counted, one (`es_black_bulldog`) supporting evidence only. "Our rule" is `/home/user/woong/reports/외곽선 규칙.md` with its steps 0 to 7. This note adds the comparison picture -> embroidery to the five notes in `research_notes/외곽선을 두르는 상황 조사/` and to `outline_judgement_teaching.md` and `outline_dividing.md` in this folder.

**Short answer**

- **Where a line goes is nearly always already in the picture.** A drawn line was sewn in some form in 320 of 348 places (0.92). Where no line was drawn, none was sewn in 166 of 200 places (0.83); 14 of the 34 exceptions are plain ground shapes, light gaps and black areas that were sewn lighter, and those can be recognised from the picture.
- **Black area that touches the black outline (our hardest question): 57 places.** On wide areas in studio work the satin line runs on over the area without a break in 17 of 19 places. In 12 of these 17 the area itself was sewn lighter (once in another colour), so that the line stays visible. In the other 5 both have the same thread and only the stitch direction differs. Small, narrow or pointed areas mostly become one object with the line (12 of 19 places). The line stops at the area in 5 places only.
- **Spiky edges: the drawn line decides.** Line drawn round the tufts: one satin line runs round every tip in 34 of 40 cases. No line drawn: each tuft is a pointed satin of its own (21 of 32 cases) or the fill simply ends (12). Head and body are treated alike where both carry the same drawn line.
- **The judgement rules.** The shortest list that reproduces the decisions is one main rule, "copy the drawing", with five exceptions (question 8). The full list of eight rules, built on 116 cases, is right on "line or no line" in 165 of 177 places of the test third (0.93), and right on the technique as well in 156 (0.88); the short form does exactly as well there. In a second test on 22 cases whose sewing I had not seen before I wrote the predictions down: 74 of 83 places (0.89) and 60 of 83 (0.72). Copying the drawing without any exception reaches 0.89 / 0.77 and 0.89 / 0.65. So for the question *where*, reading the drawn lines correctly counts more than any further rule. The exceptions earn their keep in the technique and in the rare situations.
- **Our rule.** Steps 0, 2, 5 and 6 are supported. Step 4 is contradicted wherever a line is drawn along the tufts, also when it has the same colour. Steps 0, 1, 3 and 7 need additions (question 9).

**How the cases were read.** Every picture was opened and looked at, artwork first, then the embroidery, with crops where threads had to be told apart. Stitch files were drawn stitch by stitch, so satin, tatami and order are certain there. A *place* is one kind of edge or line in one picture ("silhouette", "whiskers", "black ears on the silhouette"); one picture gives one to nine places. Each place has a confidence from 0 to 1; places below 0.5 are not counted (1 of 660). *Studio* means digitizing companies, embroidery studios and freelancers (114 cases). One small shop with 43 cases (HDD) is kept apart, because it uses mostly automatic fills. A case name such as [es_silkie](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その20-ユニークな刺繍データ製作♪) is an `id` in the JSON file; all names are linked once in the register under question 1 and again where they matter. Links to eshisyu.com are written with readable characters, the encoded originals are in the JSON file.

**Extra keys in the JSON file.** `tags` on a place: added, dropped, thickened, thinned, recoloured, kept in fill, runs over area, stops at area, merged, joins outline, free end, on top, under, simplified, cloth is the colour. `seen_in_art`: the visible features the rules use. `rule_v1`, `rule_v1_said`, `rule_v1_result`: what the rules said and whether it was right. `set`: build, test, blind, extra, support. The word list of the record format has no word for a drawn line that was kept as part of a tatami layer: such places are written as `sewn: nothing` or `plate showing` with the tag `kept in fill`. Where area and line are one object, the tag is `merged`.

## 1. Which cases were seen, and how far can they be trusted?

### Takeaway
198 pairs of artwork and embroidery from 27 makers: 157 professional (114 studio work from 11 makers, 43 from one small shop), 18 from software makers, 1 shop write-up, 1 official badge, 21 hobby. 99 are photos of sew-outs, 58 stitch files, 41 previews. Three makers supply 130 cases, so counts are also given with one vote per maker.

### Cited Findings
| Maker | Kind | Cases | Seen as | What is shown |
|---|---|---|---|---|
| [E-Shishu Kobo, Japan](https://eshisyu.com/) | studio | 44 | photo 40, preview 4 | own characters by an illustrator, woodcut prints, logos; sew-outs on a Tajima machine |
| [Ignition Drawing, USA](https://ignitiondrawing.com/Digitizing) | digitizing company | 43 | photo 40, preview 3 | artwork and sew-out side by side: mascots, emblems, photos |
| [HDD bordados, Argentina](https://github.com/hernandezhdd/bordados) | small shop, paid work | 43 | file 43 | drawing (SVG) and stitch file (JEF), mostly automatic fills in Ink/Stitch |
| [A-Shishu Kobo, Japan](https://misinsisyu.com/?p=21031) | studio | 12 | preview 12 | one set of twelve cartoon animals, artwork and preview |
| [Erich Campbell, USA](https://www.erichcampbell.com/how-to-make-patches-embroidery-machine/) | digitizer and trade writer | 5 | photo 5 | patches, a cap, a carousel horse |
| [freelancer (GitHub alishacrevox78-hub)](https://github.com/alishacrevox78-hub/alishaembordiery) | professional portfolio | 3 | preview 3 | – |
| [ms'STUDIO, Japan](https://misinsisyu.com/?p=10876) | studio | 2 | photo 2 | emblem and rose from an image generator |
| [OneGoStitch](https://github.com/hassanmughal467/OneGoStitch) | digitizing company | 1 | preview 1 | – |
| [GenX Digitizing](https://github.com/zyn786/GenXDigitizing) | digitizing company | 1 | preview 1 | – |
| [freelancer (GitHub JbxIiii)](https://github.com/JbxIiii/portfolio) | professional portfolio | 1 | preview 1 | – |
| [Itonoho, Japan](https://itonoho.com/ai-auto/) | embroidery shop | 1 | photo 1 | – |
| [Love Kimono Shishu, Japan](https://misinsisyu.com/?p=19198) | embroidery shop | 1 | photo 1 | – |
| [Wilcom EmbroideryStudio manual](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Automatic/automatic/automatic-11.htm) | software maker | 8 | preview 8 | artwork beside the screen preview |
| [BERNINA Embroidery Software 9 manual](https://softwarehelp.bernina.com/en/MainHelp/PART_Automatic/automatic/automatic-2.htm) | software maker | 8 | preview 8 | artwork beside the screen preview |
| [Embrilliance, blog](https://embrilliance.com/archives/140838) | software maker | 2 | photo 2 | – |
| [YY marche, Japan](https://misinsisyu.com/?p=25190) | shop write-up | 1 | photo 1 | – |
| [Adafruit / Needle Nerds](https://github.com/adafruit/OSHW-Embroidered-Badge) | official emblem (open source hardware badge) | 1 | photo 1 | photo and stitch file |
| [t2b](https://github.com/t2b/embroidery/tree/master/tux) | hobby | 6 | file 6 | – |
| [daniel-cloudspace](https://github.com/daniel-cloudspace/mlp_pes) | hobby | 3 | file 3 | – |
| [BarthV](https://github.com/BarthV/my-inkstitch) | hobby | 2 | photo 2 | – |
| [MaraAlexeev](https://github.com/MaraAlexeev/embroidery-library) | hobby | 2 | photo 2 | – |
| [ttsgeb](https://github.com/ttsgeb/EmbroideryFun) | hobby | 2 | file 2 | – |
| [scharss](https://github.com/scharss/inkstitch) | hobby | 2 | file 2 | – |
| [aracat](https://github.com/aracat/plushcraft) | hobby | 1 | photo 1 | – |
| [kuperov](https://github.com/kuperov/pvps-embroidery) | hobby | 1 | file 1 | – |
| [Crunch-Lab](https://github.com/Crunch-Lab/Inkstitch_Tuto) | hobby (tutorial of a maker space) | 1 | file 1 | – |
| [pupil of E-Shishu Kobo](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その24-ユニークな刺繍データ製作と) | hobby (exercise) | 1 | photo 1 | – |

**Register of the cases** (ids behind one link stand on the same page)

- **E-Shishu Kobo, Japan:** [eshisyu_mochimochi_birds](https://eshisyu.com/sisyu/%e3%83%9f%e3%82%b7%e3%83%b3%e5%88%ba%e7%b9%8d%e5%90%88%e5%ae%bf%e4%ba%8c%e6%97%a5%e7%9b%ae%e3%80%80%e6%84%9b%e7%b4%97%e7%be%8e%e3%81%95%e3%82%93%e3%81%ae%e3%82%a4%e3%83%a9%e3%82%b9%e3%83%88%e3%82%92); [eshisyu_filamy_logo](https://eshisyu.com/sisyu/filamy-tasselhomedecoration-様のロゴデザイン刺繍データのオーダー頂); [es_tufted_duck, es_flycatcher, es_mynah, es_silkie, es_parrot](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その20-ユニークな刺繍データ製作♪); [es_stinkbug, es_tick, es_bean_sprouts](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その26-ユニークな刺繍データ製作♪); [es_crow_grey](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その65%E3%80%80鳥さんのキャラクター製作); [es_crow_black, es_duck_dark_wings, es_kingfisher, es_purple_bat_bird, es_phoenix, es_paradise_bird](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その63%E3%80%80鳥さんのキャラクター製作); [es_owl_spotted, es_booby, es_toucan_frame](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その21-ユニークな刺繍データ製作♪); [es_lion_frame, es_dog_head](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その24-ユニークな刺繍データ製作と); [es_robin](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その19-ユニークな刺繍データ製作♪); [es_amabie_flat, es_amabie_scales](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その22-ユニークな刺繍データ製作♪); [es_tanuki, es_hedgehog](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その23-ユニークな刺繍データ製作♪); [es_pot_plants](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その25-ユニークな刺繍データ製作♪); [es_surf_bear](https://eshisyu.com/sisyu/dress-up-dollの刺繍cdの作品のご紹介Ⅱ%E3%80%80character刺繍のオーダー); [es_festival_logo](https://eshisyu.com/sisyu/フェスティバルロゴワッペンを作りました); [es_pcat_logo](https://eshisyu.com/sisyu/ミシン刺繍教室♪%E3%80%80生徒様とロゴデザインを考え); [es_jacket_letters](https://eshisyu.com/sisyu/作業服に直接刺繍のオーダー完成♪); [es_kitten_sticker](https://misinsisyu.com/?p=21848); [bl_hundred_tales](https://eshisyu.com/sisyu/☆和柄刺繍cd企画-その19%E3%80%80浮世絵師%E3%80%80歌川国芳の金); [bl_raft](https://eshisyu.com/sisyu/☆和柄刺繍cd企画-その22%E3%80%80浮世絵師%E3%80%80歌川国芳の金); [bl_bubbles](https://eshisyu.com/sisyu/☆和柄刺繍cd企画-その23%E3%80%80浮世絵師%E3%80%80歌川国芳の金); [bl_kite](https://eshisyu.com/sisyu/☆和柄刺繍cd企画-その25%E3%80%80浮世絵師%E3%80%80歌川国芳の金); [bl_eel](https://eshisyu.com/sisyu/☆和柄刺繍cd企画-その26%E3%80%80浮世絵師%E3%80%80歌川国芳の金); [bl_festival_fish](https://eshisyu.com/sisyu/☆和柄刺繍cd企画-その27%E3%80%80浮世絵師%E3%80%80歌川国芳の金); [bl_sword_fish](https://eshisyu.com/sisyu/☆和柄刺繍cd企画-その28%E3%80%80浮世絵師%E3%80%80歌川国芳の金); [bl_sake_party](https://eshisyu.com/sisyu/☆和柄刺繍cd企画-その17%E3%80%80浮世絵師%E3%80%80歌川国芳の金); [bl_great_wave](https://eshisyu.com/sisyu/紅・刺繍cd企画14-%E3%80%80富嶽三十六景より神奈川沖浪裏); [es_red_fuji](https://eshisyu.com/sisyu/紅・刺繍cd企画40-赤富士の刺繍データ制作♪%E3%80%80もじ); [es_tiger_painting](https://eshisyu.com/sisyu/紅・刺繍cd企画38-虎の刺繍データ制作♪)
- **Ignition Drawing, USA:** [ig_aeropanda, ig_bass, ig_steel_dog, ig_baseball_face, ig_yellow_truck, ig_tiger, ig_duck, ig_bandit, ig_hawk, ig_owl_mascot, ig_fox, ig_lion, ig_pony, ig_dbe_shield, ig_fuego, ig_semi, ig_boat, ig_lifttruck, ig_hearne, ig_owl_logo, ig_rubber_duck, ig_ranch_horse, ig_leaf_girl, ig_moose, ig_puppy, ig_bulldog_photo, ig_shepherd_photo, ig_dancer, ig_motorbike, ig_towtruck_photo, ig_racecar](https://ignitiondrawing.com/Digitizing); [ig_octopus, ig_pelican_rider](https://ignitiondrawing.com/Home); [ig_lindbergh_eagle, ig_fsp_volleyball, ig_precision_oval, ig_sunshine, ig_tree_lines, ig_ranger_oval, ig_jockey_diamond, ig_arch_shield, ig_ats, ig_nest](https://ignitiondrawing.com/Sewoutsample)
- **HDD bordados, Argentina:** [hdd_mickey](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/mickey-cara.svg); [hdd_minnie](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/Minnie-Mouse.svg); [hdd_sonic](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/sonic-cabeza.svg); [hdd_unicorn](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/unicorn.svg); [hdd_dino](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/dino-hongo.svg); [hdd_barbie](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/barbie.svg); [hdd_stitch](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/stitch.svg); [hdd_stitch_sitting](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/stitch-sentado.svg); [hdd_sirenita](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/sirenita.svg); [hdd_elefante](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/elefante.svg); [hdd_spiderman](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/hom-arania-entero.svg); [hdd_frida](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/frida.svg); [hdd_bulldog_shield](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/Bulldog_escudo.svg); [hdd_messi](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/messi-copa.svg); [hdd_guglieri](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/defensores-guglieri-escudo.svg); [hdd_buda](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/buda.svg); [hdd_casco](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/casco.svg); [hdd_carpincho](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/carpincho2.svg); [hdd_mcqueen](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/rayo-mc-queen.svg); [hdd_escuela_tecnica](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/Esc_Tecnica_Escudo.svg); [hdd_policia](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/Policia_bonaer_escudo.svg); [hdd_kiosco](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/kiosco-galo.svg); [hdd_malevo](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/malevo.svg); [hdd_coraceros](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/coraceros-escudo.svg); [hdd_deroense](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/deroense.svg); [hdd_bonifacio](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/union-bonifacio-escudo.svg); [hdd_unicorn_moon](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/unicorn2.svg); [hdd_butterfly](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/ByN-mariposa.svg); [hdd_afa](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/afa-escudo.svg); [bh_ten](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/10-con-estrellas.svg); [bh_spider_head](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/hom-arania-cabeza.svg); [bh_heart_flowers](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/corazon-flores.svg); [bh_heart_paw](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/corazon-con-patita-perro.svg); [bh_flower_corner](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/flores.svg); [bh_greyhound](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/galgo.svg); [bh_butterfly2](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/mariposa2.svg); [bh_eyes](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/Ojos.svg); [bh_birds](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/pajaritos.svg); [bh_wand](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/pool.svg); [bh_san_martin](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/club-san-martin-escudo.svg); [bh_renga](https://github.com/hernandezhdd/bordados/blob/main/patrones/13-4-2024/La_Renga_logo.svg); [bh_mate](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/del-mate-vivo.svg); [bh_redondos](https://github.com/hernandezhdd/bordados/blob/main/patrones/13-4-2024/patricio-rey-redondos-logo.svg)
- **A-Shishu Kobo, Japan:** [as_mouse, as_cow, as_tiger, as_rabbit, as_dragon, as_snake, as_horse, as_sheep, as_monkey, as_rooster, as_dog, as_boar](https://misinsisyu.com/?p=21031)
- **Erich Campbell, USA:** [ec_cap_face](https://www.erichcampbell.com/designing-headwear/); [ec_504th](https://www.erichcampbell.com/listening-to-our-veterans-vietnam-patch/); [ec_polis_front, ec_polis_shoulder](https://www.erichcampbell.com/how-to-make-patches-embroidery-machine/); [ec_carousel](https://embrilliance.com/archives/3755)
- **freelancer (GitHub alishacrevox78-hub):** [port_kiwi, port_signature_lounge, port_shepherd](https://github.com/alishacrevox78-hub/alishaembordiery)
- **ms'STUDIO, Japan:** [ms_strawberry, ms_rose](https://misinsisyu.com/?p=10876)
- **OneGoStitch:** [port_caseys](https://github.com/hassanmughal467/OneGoStitch)
- **GenX Digitizing:** [port_cocacola](https://github.com/zyn786/GenXDigitizing)
- **freelancer (GitHub JbxIiii):** [port_pcim](https://github.com/JbxIiii/portfolio)
- **Itonoho, Japan:** [itonoho_poodle](https://itonoho.com/ai-auto/)
- **Love Kimono Shishu, Japan:** [lk_line_cat](https://misinsisyu.com/?p=19198)
- **Wilcom EmbroideryStudio manual:** [wilcom_torch_runner](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Automatic/automatic/automatic-4.htm); [wilcom_opera_house](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Automatic/automatic/automatic-9.htm); [wilcom_apple](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Automatic/automatic/automatic-11.htm); [wilcom_tennis_club](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Automatic/automatic/automatic-6.htm); [wilcom_bull](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Automatic/vectors/vectors-1.htm); [wilcom_football_flames](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Automatic/vectors/vectors-5.htm); [wilcom_mountain_badge](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Automatic/automatic_photos/automatic_photos-12.htm); [wilcom_orange_flower](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/input/input-14.htm)
- **BERNINA Embroidery Software 9 manual:** [bernina_leopard](https://softwarehelp.bernina.com/en/MainHelp/PART_Automatic/automatic/automatic-2.htm); [bernina_moon](https://softwarehelp.bernina.com/en/MainHelp/PART_Automatic/automatic/automatic-3.htm); [bernina_lily](https://softwarehelp.bernina.com/en/MainHelp/PART_Automatic/image_processing/image_processing-3.htm); [bernina_butterfly_drawing](https://softwarehelp.bernina.com/en/MainHelp/PART_Automatic/backdrops/backdrops-2.htm); [bernina_traced_flowers](https://softwarehelp.bernina.com/en/MainHelp/PART_Automatic/backdrops/backdrops-4.htm); [bernina_red_flower_scan](https://softwarehelp.bernina.com/en/MainHelp/PART_Automatic/backdrops/backdrops-3.htm); [bernina_rose](https://softwarehelp.bernina.com/en/MainHelp/PART_Automatic/automatic/automatic-6.htm); [bernina_butterfly_flat](https://softwarehelp.bernina.com/en/MainHelp/PART_Automatic/automatic/automatic-8.htm)
- **Embrilliance, blog:** [emb_skully](https://embrilliance.com/archives/140838); [emb_madonna](https://embrilliance.com/archives/241247)
- **YY marche, Japan:** [yy_marker_dog](https://misinsisyu.com/?p=25190)
- **Adafruit / Needle Nerds:** [oshw_badge](https://github.com/adafruit/OSHW-Embroidered-Badge)
- **t2b:** [t2b_tux_colour, t2b_tux_monochrome](https://github.com/t2b/embroidery/tree/master/tux); [t2b_krebs](https://github.com/t2b/embroidery/tree/master/krebs); [t2b_pesthoernchen](https://github.com/t2b/embroidery/tree/master/pesthoernchen); [t2b_chaospferd](https://github.com/t2b/embroidery/tree/master/chaosr%C3%B6ssle); [t2b_club_mate](https://github.com/t2b/embroidery/tree/master/club-mate)
- **daniel-cloudspace:** [mlp_fluttershy, mlp_rarity_diamonds, mlp_apples_butterflies](https://github.com/daniel-cloudspace/mlp_pes)
- **BarthV:** [barthv_trotro, barthv_kubernetes](https://github.com/BarthV/my-inkstitch)
- **MaraAlexeev:** [mara_navier_stokes, mara_waggle_bees](https://github.com/MaraAlexeev/embroidery-library)
- **ttsgeb:** [ttsgeb_ghs, ttsgeb_logo](https://github.com/ttsgeb/EmbroideryFun)
- **scharss:** [scharss_ps, scharss_pentagram](https://github.com/scharss/inkstitch)
- **aracat:** [aracat_eyes](https://github.com/aracat/plushcraft)
- **kuperov:** [kuperov_school](https://github.com/kuperov/pvps-embroidery)
- **Crunch-Lab:** [crunch_fire_flower](https://github.com/Crunch-Lab/Inkstitch_Tuto)
- **pupil of E-Shishu Kobo:** [es_mouth_flower](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その24-ユニークな刺繍データ製作と); [es_black_bulldog](https://eshisyu.com/sisyu/%e3%83%a2%e3%83%aa%e3%82%b3%e3%82%b3%e3%81%95%e3%82%93%e3%81%ae%e5%88%ba%e7%b9%8dcd%e4%bc%81%e7%94%bb%e2%99%aa%e3%80%80%e3%82%ab%e3%83%bc%e3%83%88%e3%82%92%e6%8a%bc%e3%81%99%e3%83%95%e3%83%ac%e3%83%b3)

### Inferences
- The three big makers cover different things: E-Shishu Kobo outlined cartoons and woodcut prints with many black parts, Ignition Drawing mascots, emblems and photos for sports and work wear, HDD everyday jobs. Together they answer the client's kinds of picture; patches with a known artwork are few (12 products marked as patch).
- Hobby work was kept out of every statement about how professionals decide; it is only shown in brackets in the tables.

### Gaps
- Official emblems with artwork and photo side by side are almost missing. These hosts are closed to this session and only the owner of the environment can open them: `commons.wikimedia.org`, `images-api.nasa.gov`, `www.spacepatches.nl`, `www.collectspace.com`, `abemblem.com`, `images-magazine.com`, `i.ytimg.com`, `wilcom.com`, and `blog-imgs-*.fc2.com` (pictures of the older E-Shishu posts).
- Respected refusals: impressionsmagazine.com, mrxstitch.com, lindeegembroidery.com, digitizingmadeeasy.com, academy.hatchembroidery.com, embroiderylegacy.com, forum.embroideres.com and t-shirtforums.com do not want automatic readers.
- The size is known for 121 cases, the cloth colour for most photos only, the product for 15.
- One reader only: nobody else checked the records. In the 173 cases of the build and test sets the features of the picture were written down after the embroidery had been seen.

## 2. For each kind of edge in the artwork: what was sewn?

### Takeaway
A drawn line becomes a satin line on top of the fills (115 of 155 cases), a fine stroke a run line, and an edge without a drawn line gets nothing. That holds for every group of makers and also when every maker has only one vote.

### Cited Findings
**Table A. Counts by case: all (professional / software maker, write-up, official / hobby).** A case is counted once in every cell in which it has a place, so rows can add up to more than the number of cases.

| In the artwork | Cases | satin line | run line | own colour satin rim | tapered satins | cloth gap | plate showing | kept in a tatami layer | one object with the area | nothing |
|---|---|---|---|---|---|---|---|---|---|---|
| line | 155 (125/17/13) | 115 (95/12/8) | 40 (31/8/1) | 2 (1/0/1) | 1 (1/0/0) | 4 (4/0/0) | 12 (11/0/1) | 16 (11/2/3) | 1 (1/0/0) | 12 (10/1/1) |
| jagged with line | 52 (48/1/3) | 35 (33/1/1) | 3 (3/0/0) | – | 9 (8/0/1) | – | 1 (1/0/0) | 2 (2/0/0) | – | 3 (2/0/1) |
| jagged without line | 32 (26/3/3) | 1 (1/0/0) | – | 1 (1/0/0) | 21 (18/1/2) | – | – | – | – | 12 (8/2/2) |
| colour boundary | 76 (61/7/8) | 9 (8/0/1) | 3 (2/1/0) | – | 2 (2/0/0) | 2 (1/1/0) | – | – | – | 64 (50/6/8) |
| silhouette without line | 73 (56/7/10) | 11 (9/0/2) | 2 (1/0/1) | 5 (4/1/0) | 2 (2/0/0) | – | – | – | – | 56 (42/7/7) |
| same colour area meets line | 53 (44/2/7) | 24 (22/0/2) | – | – | 2 (1/0/1) | – | 1 (1/0/0) | – | 24 (19/1/4) | 4 (3/1/0) |
| lettering edge | 44 (39/3/2) | 4 (4/0/0) | 3 (1/1/1) | – | – | – | 3 (3/0/0) | – | – | 35 (32/2/1) |
| patch edge | 9 (6/1/2) | 6 (3/1/2) | – | 3 (3/0/0) | – | – | – | – | – | – |

**Table B. The same, split by what else is visible: all cases (professional in brackets).** Same-colour areas and spiky edges have their own tables under questions 4 and 5.

| What is seen in the picture | Cases | What was sewn |
|---|---|---|
| Drawn line, thin | 48 (43) | satin line 39 (35), plate showing 5 (5), kept in a tatami layer 3 (3), run line 2 (0), nothing 2 (2), own colour satin rim 1 (1) |
| Drawn line, medium or bold | 71 (53) | satin line 62 (48), kept in a tatami layer 8 (5), plate showing 5 (4), nothing 3 (2), own colour satin rim 1 (0), one object with a neighbour 1 (1) |
| Drawn line, swelling | 15 (12) | satin line 10 (9), kept in a tatami layer 4 (2), run line 2 (2), plate showing 1 (1), nothing 1 (0) |
| Single stroke in a picture otherwise without lines | 3 (2) | satin line 3 (2) |
| Fine stroke: whisker, lash, hatching, vein, string | 37 (31) | run line 31 (25), nothing 2 (2), satin line 2 (2), kept in a tatami layer 2 (2), tapered satins 1 (1) |
| Line in a drawing of close hairlines | 6 (5) | run line 6 (5), nothing 1 (1) |
| Light line or gap between two colours | 9 (8) | cloth gap 6 (5), nothing 2 (2), plate showing 1 (1) |
| Dark line on cloth of the same colour | 1 (1) | nothing 1 (1) |
| Colour against colour, no line drawn | 72 (57) | nothing 64 (50), satin line 5 (4), run line 3 (2), tapered satins 2 (2) |
| Inner edge of a black area that touches the outline, no line drawn | 4 (4) | satin line 4 (4) |
| Patch edge | 9 (6) | satin line 6 (3), own colour satin rim 3 (3) |
| Plain ground shape or whole picture, no border drawn | 10 (10) | satin line 5 (5), own colour satin rim 3 (3), nothing 2 (2) |
| Dark shape, no line drawn | 12 (12) | nothing 11 (11), satin line 1 (1) |
| Light shape on light ground, no line drawn | 4 (2) | nothing 4 (2) |
| Other shape, no line drawn | 51 (35) | nothing 41 (28), satin line 5 (3), run line 2 (1), own colour satin rim 2 (1), tapered satins 2 (2) |
| Letters without contour | 35 (31) | nothing 34 (31), run line 1 (0) |
| Letters with drawn contour | 9 (8) | satin line 4 (4), plate showing 3 (3), run line 2 (1), nothing 1 (1) |

**Table C. One vote per maker, hobby left out** (the maker's most frequent way)

| In the artwork | Makers | Their most frequent way |
|---|---|---|
| line | 15 | satin line 14, run line 1 |
| jagged with line | 7 | satin line 4, tapered satins 3 |
| jagged without line | 7 | tapered satins 5, nothing 2 |
| colour boundary | 8 | nothing 8 |
| silhouette without line | 11 | nothing 11 |
| same colour area meets line | 8 | one object with a neighbour 4, satin line 3, nothing 1 |
| lettering edge | 10 | nothing 10 |
| patch edge | 6 | satin line 4, own colour satin rim 2 |

- **Outlined cartoon: every line is sewn, outside and inside, on top of the fills.** Examples: the twelve animals of [as_cow](https://misinsisyu.com/?p=21031) and [as_monkey](https://misinsisyu.com/?p=21031) (one even black satin, laid last), [wilcom_opera_house](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Automatic/automatic/automatic-9.htm) (also the line between two steps of the same colour), [es_kingfisher](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その63%E3%80%80鳥さんのキャラクター製作), [ig_pony](https://ignitiondrawing.com/Digitizing).
- **Thin lines are not dropped but thickened to about 1 mm.** [es_silkie](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その20-ユニークな刺繍データ製作♪): drawn about 0.5 mm, sewn about 1 mm; [es_tanuki](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その23-ユニークな刺繍データ製作♪): 0.5 to 0.8 mm, sewn about 1 mm; [es_hedgehog](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その23-ユニークな刺繍データ製作♪), [es_dog_head](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その24-ユニークな刺繍データ製作と) the same. Thinner satin exists: [yy_marker_dog](https://misinsisyu.com/?p=25190) states 0.5 mm, and the scales of [es_amabie_scales](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その22-ユニークな刺繍データ製作♪) are 0.5 to 0.6 mm wide.
- **Fine strokes become run lines** (31 of 37 cases): whiskers in [as_mouse](https://misinsisyu.com/?p=21031), hatching in [ig_baseball_face](https://ignitiondrawing.com/Digitizing), panel lines in [ig_yellow_truck](https://ignitiondrawing.com/Digitizing), balloon strings in [port_caseys](https://github.com/hassanmughal467/OneGoStitch), antennae in [bernina_butterfly_flat](https://softwarehelp.bernina.com/en/MainHelp/PART_Automatic/automatic/automatic-8.htm).
- **A drawing made of close hairlines is sewn with run lines:** [ig_boat](https://ignitiondrawing.com/Digitizing), [ig_semi](https://ignitiondrawing.com/Digitizing), [emb_madonna](https://embrilliance.com/archives/241247); in [itonoho_poodle](https://itonoho.com/ai-auto/) and [ig_tree_lines](https://ignitiondrawing.com/Sewoutsample) the areas stay cloth.
- **A swelling line is followed by some and evened out by others.** Followed: [ig_owl_mascot](https://ignitiondrawing.com/Digitizing), [ig_lion](https://ignitiondrawing.com/Digitizing), `ig_baseball_face`, `wilcom_opera_house`. Evened: the twelve of `as_cow`, [es_booby](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その21-ユニークな刺繍データ製作♪), [emb_skully](https://embrilliance.com/archives/140838) (a rough marker line became a wide, even border).
- **One border gets one line,** also where two parts meet: [wilcom_torch_runner](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Automatic/automatic/automatic-4.htm), [es_paradise_bird](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その63%E3%80%80鳥さんのキャラクター製作), [es_purple_bat_bird](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その63%E3%80%80鳥さんのキャラクター製作), the teeth in `ig_baseball_face`.
- **The line keeps its own colour, which is not always black:** a darker shade of the area in [mlp_fluttershy](https://github.com/daniel-cloudspace/mlp_pes) (hobby), [port_kiwi](https://github.com/alishacrevox78-hub/alishaembordiery) and the shirt of [es_black_bulldog](https://eshisyu.com/sisyu/%e3%83%a2%e3%83%aa%e3%82%b3%e3%82%b3%e3%81%95%e3%82%93%e3%81%ae%e5%88%ba%e7%b9%8dcd%e4%bc%81%e7%94%bb%e2%99%aa%e3%80%80%e3%82%ab%e3%83%bc%e3%83%88%e3%82%92%e6%8a%bc%e3%81%99%e3%83%95%e3%83%ac%e3%83%b3); green in [es_bean_sprouts](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その26-ユニークな刺繍データ製作♪).
- **The small shop keeps the drawn lines in place but often not as satin.** In 7 of its 18 outlined drawings the silhouette is a satin column ([hdd_mickey](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/mickey-cara.svg), [hdd_messi](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/messi-copa.svg), [hdd_sonic](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/sonic-cabeza.svg), [hdd_mcqueen](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/rayo-mc-queen.svg)); inner lines are part of one tatami layer, or a dark layer under everything shows between the colours ([hdd_stitch](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/stitch.svg), [hdd_elefante](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/elefante.svg), [bh_heart_flowers](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/corazon-flores.svg)).
- **Photos and paintings get no line:** [ig_bulldog_photo](https://ignitiondrawing.com/Digitizing), [ig_towtruck_photo](https://ignitiondrawing.com/Digitizing), [ig_moose](https://ignitiondrawing.com/Digitizing); the one exception is [es_tiger_painting](https://eshisyu.com/sisyu/紅・刺繍cd企画38-虎の刺繍データ制作♪) (question 3).
- **The size does not change the picture.** In the 39 cases of 80 mm and more, 46 of 63 drawn lines are satin, 6 run lines, 6 kept in a tatami layer or left open, 5 left out.

### Inferences
- The first thing a program needs is not a rule but good eyes: is there a line, on which edges, how thick, and is it a line or a narrow area. One of my own blind misses ([bl_raft](https://eshisyu.com/sisyu/☆和柄刺繍cd企画-その22%E3%80%80浮世絵師%E3%80%80歌川国芳の金), the green pole) was exactly this: a thin dark edge in the print overlooked.
- "All drawn lines are satin" is right for 137 of 144 ordinary drawn lines in studio work (0.95), and for 188 of 233 over all makers (0.81). "Ordinary" leaves out fine strokes, light gaps and drawings made of close hairlines, which have their own ways.

### Gaps
- Whether a line was laid as one satin object or several can be seen only in files; see `outline_dividing.md`.

## 3. Where was a line added that the artwork lacks, and what visible thing explains it? Where was a drawn line dropped, thickened or recoloured?

### Takeaway
A line was added in 32 cases. In 14 of them it is the outer edge of a patch, of a plain shape that carries the motif, or of a whole rectangular picture. Next come inner edges of black areas that were sewn lighter, and figures that belong to an outlined set. "Light on light" and "large letters" did not lead to an added line. Dropped lines are mostly thin inner lines; no professional dropped the outer line of a cartoon figure on light cloth.

### Cited Findings
**Added lines, by what can be seen in the picture**

| Seen in the picture | Line added | Not added | What was sewn |
|---|---|---|---|
| Edge of a patch | 6 (all 9 patches have a satin edge; in 6 it is new) | – | own colour of the ground in [port_caseys](https://github.com/hassanmughal467/OneGoStitch) (white), [ec_polis_front](https://www.erichcampbell.com/how-to-make-patches-embroidery-machine/), [ec_polis_shoulder](https://www.erichcampbell.com/how-to-make-patches-embroidery-machine/) (blue); a colour of the motif in [barthv_kubernetes](https://github.com/BarthV/my-inkstitch) (white, hobby), [es_festival_logo](https://eshisyu.com/sisyu/フェスティバルロゴワッペンを作りました), [oshw_badge](https://github.com/adafruit/OSHW-Embroidered-Badge) (overlocked edge) |
| Plain shape that only carries a motif or letters (cloud, shield, disc, banner), no border drawn | 6 | 2 | own colour, about 3 mm: [hdd_barbie](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/barbie.svg); own colour, narrow: [ig_fsp_volleyball](https://ignitiondrawing.com/Sewoutsample) (banner), [ig_bass](https://ignitiondrawing.com/Digitizing) (disc); white: [hdd_escuela_tecnica](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/Esc_Tecnica_Escudo.svg), [ig_arch_shield](https://ignitiondrawing.com/Sewoutsample), [hdd_buda](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/buda.svg) (pale halo). Not added: [bh_san_martin](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/club-san-martin-escudo.svg) (shield), [es_bean_sprouts](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その26-ユニークな刺繍データ製作♪) (ground under the plants) |
| Whole rectangular picture with its background | 2 | – | red satin frame of about 2 mm: [bl_great_wave](https://eshisyu.com/sisyu/紅・刺繍cd企画14-%E3%80%80富嶽三十六景より神奈川沖浪裏), [es_red_fuji](https://eshisyu.com/sisyu/紅・刺繍cd企画40-赤富士の刺繍データ制作♪%E3%80%80もじ) (same maker) |
| Inner edge of a black area that was sewn lighter than the black line | 4 | – | black satin, joined to the outline: [es_tufted_duck](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その20-ユニークな刺繍データ製作♪), [es_flycatcher](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その20-ユニークな刺繍データ製作♪), [es_mynah](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その20-ユニークな刺繍データ製作♪), [es_duck_dark_wings](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その63%E3%80%80鳥さんのキャラクター製作) |
| Figure without line, or with an open or cut edge, in an outlined set or an otherwise outlined picture | 5 | – | [es_amabie_flat](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その22-ユニークな刺繍データ製作♪) (thin black run line all round; every other figure of the set has a drawn line), [es_parrot](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その20-ユニークな刺繍データ製作♪) (two inner borders), [es_crow_black](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その63%E3%80%80鳥さんのキャラクター製作) (beak), [barthv_trotro](https://github.com/BarthV/my-inkstitch) (cut-off shirt edge, hobby), [bl_hundred_tales](https://eshisyu.com/sisyu/☆和柄刺繍cd企画-その19%E3%80%80浮世絵師%E3%80%80歌川国芳の金) (cat cut off by the picture frame: closed with a ragged black line) |
| Motif cut out of a painting to become a patch | 1 | – | [es_tiger_painting](https://eshisyu.com/sisyu/紅・刺繍cd企画38-虎の刺繍データ制作♪): painted tiger with soft fur edges and no contour; even black satin round body, head, legs and toes, later the cutting line |
| Black shape, bags of the shop are black | 1 | 1 | white satin round the helmet of [hdd_casco](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/casco.svg); nothing round the black horse of [ig_jockey_diamond](https://ignitiondrawing.com/Sewoutsample) on black cloth |
| White letters on a black banner | 1 | – | thin blue run line in [wilcom_mountain_badge](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Automatic/automatic_photos/automatic_photos-12.htm) |
| Light shape on light ground | 0 | 4 | nothing: [ig_rubber_duck](https://ignitiondrawing.com/Digitizing) (yellow on white), [hdd_unicorn_moon](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/unicorn2.svg), [wilcom_bull](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Automatic/vectors/vectors-1.htm), [mlp_apples_butterflies](https://github.com/daniel-cloudspace/mlp_pes) (hobby) |
| Letters without contour, also large ones | 0 satin | 34 | nothing; six of them have letters wide enough for tatami, e.g. [bh_ten](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/10-con-estrellas.svg) (strokes about 20 mm), [es_pcat_logo](https://eshisyu.com/sisyu/ミシン刺繍教室♪%E3%80%80生徒様とロゴデザインを考え), [hdd_kiosco](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/kiosco-galo.svg) |
| No sign found | 6 | – | [t2b_krebs](https://github.com/t2b/embroidery/tree/master/krebs) (black satin round a flat red crab, hobby), a second white line outside the drawn border in [hdd_policia](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/Policia_bonaer_escudo.svg) (dark blue cloth), leaf vein in [wilcom_orange_flower](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/input/input-14.htm), pale wings as run line in [mara_waggle_bees](https://github.com/MaraAlexeev/embroidery-library) (hobby), own-colour rims in [ig_duck](https://ignitiondrawing.com/Digitizing) and on the ears of [ig_shepherd_photo](https://ignitiondrawing.com/Digitizing) |

- Of the 43 pictures without any drawn line, 28 got no line at all, 5 only the strokes that are in the picture (antennae, whip lines, leaf veins, a smoke line, a painted light edge), 4 a rim on the ground shape or patch, 3 a partial or own-colour rim, and only 3 a full outline round the motif: `es_tiger_painting`, `es_amabie_flat`, `t2b_krebs`.

**Dropped lines (18 cases)**

- Thin inner lines and hatching: [hdd_mcqueen](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/rayo-mc-queen.svg) (mouth, lamps), [hdd_dino](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/dino-hongo.svg), `hdd_escuela_tecnica`, [ig_fuego](https://ignitiondrawing.com/Digitizing) (stalks), [emb_skully](https://embrilliance.com/archives/140838) (hatched shadow), `bl_hundred_tales` (net of scales, replaced by a patterned fill).
- Nearly all hairlines of a print with lines too close together: `bl_great_wave` (148 x 100 mm). The foam claws became small pointed white satins; only the white slope of the mountain against pale grey sky kept a black line.
- Black outer line on black cloth: [ec_cap_face](https://www.erichcampbell.com/designing-headwear/). The cloth draws the line; lines between two light areas were kept.
- Stripes and tufts in a dark colour lose their own line and become pointed satins: [as_tiger](https://misinsisyu.com/?p=21031), [as_boar](https://misinsisyu.com/?p=21031).
- Leaves whose own toothed edge is enough: [es_toucan_frame](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その21-ユニークな刺繍データ製作♪). A 38 mm exercise by a pupil dropped nearly all lines: [es_mouth_flower](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その24-ユニークな刺繍データ製作と).
- Contour of middle-sized letters: `ig_fsp_volleyball` (kept and thickened on the large letters), letters inside a small heart: [as_mouse](https://misinsisyu.com/?p=21031). Light gaps closed: `port_caseys`, [port_pcim](https://github.com/JbxIiii/portfolio).
- Tufts drawn inside an ear: [es_kitten_sticker](https://misinsisyu.com/?p=21848). A small black tie became light blue without a line: [as_dog](https://misinsisyu.com/?p=21031).

**Thickened (49 cases, 41 of them from two Japanese studios), recoloured (27 cases)**

- Hairlines of about 0.5 mm and less become about 1 mm: [es_silkie](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その20-ユニークな刺繍データ製作♪), [es_purple_bat_bird](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その63%E3%80%80鳥さんのキャラクター製作) (about 1.1 mm), `es_tufted_duck`. The bold line of [es_lion_frame](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その24-ユニークな刺繍データ製作と) is about 1.3 mm, that of [es_surf_bear](https://eshisyu.com/sisyu/dress-up-dollの刺繍cdの作品のご紹介Ⅱ%E3%80%80character刺繍のオーダー) about 1.6 mm.
- Black line art on dark cloth is turned into a light line: [ig_tree_lines](https://ignitiondrawing.com/Sewoutsample) (white), [ms_rose](https://misinsisyu.com/?p=10876) (white), [lk_line_cat](https://misinsisyu.com/?p=19198) (cream). A navy frame was made lighter on black cloth: `ig_jockey_diamond`.
- The dark brown line of a mascot was made black; eyes, nose and outline then share one thread: `es_surf_bear`.
- Light gaps between colours stay open (6 of 9 cases) and take the colour of the cloth: [ig_nest](https://ignitiondrawing.com/Sewoutsample), [hdd_spiderman](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/hom-arania-entero.svg), [bh_wand](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/pool.svg), [bernina_rose](https://softwarehelp.bernina.com/en/MainHelp/PART_Automatic/automatic/automatic-6.htm).

### Inferences
- The largest group of added lines (14 of 32 cases) lies where the whole object ends, towards the cloth or the cutting line. That can be recognised from the picture and the product.
- That two colours meet is no reason for a line: nothing was sewn there in 64 of 72 cases. A line between two colours was added only in figures that are outlined elsewhere (`es_parrot`, `es_crow_black`, `barthv_trotro`) or got a full outline (`es_amabie_flat`, `es_tiger_painting`), and as a leaf vein in `wilcom_orange_flower`.
- The colour of an added line is mostly taken from the picture: the ground's own colour, white or another colour of the design, or the black of the other lines. Colours that the artwork lacks: the red frame of `bl_great_wave` and the black round the crab of `t2b_krebs`.

### Gaps
- No maker says why a rim was added, except for patches (question 7).
- Light cloth in the artwork is often only the white page; the colour of the later garment is mostly unknown, so "light on light" could not be tested on real garments beyond the 4 cases.

## 4. What happens where a solid area has the same colour as the outline and touches it?

### Takeaway
Wide area: the area is a fill of its own and the satin line runs on over its edge, unbroken and in the same width. Four studios sew the area lighter so that the line can be seen; others keep the thread, and only the stitch direction and shine show the line. Small, narrow or pointed areas and pictures built as one black plate become one object with the line. The line stops only at shadows outside the figure, at loose fur brushes and in hairline drawings.

### Cited Findings
**What was sewn, in places (57)**

| Area in the colour of the line | Places | Line runs on, area sewn lighter | Line runs on, same thread | One object | Line stops | Other |
|---|---|---|---|---|---|---|
| Wide (over about 8 mm), studios | 19 | 12 | 5 | 2 | – | – |
| Wide, small shop | 7 | – | 4 | 3 | – | – |
| Wide, software maker | 1 | – | – | 1 | – | – |
| Wide, hobby | 2 | – | 1 | 1 | – | – |
| Small, narrow or pointed, studios | 11 | – | 1 | 7 | 2 | 1 |
| Small, narrow or pointed, small shop | 4 | – | 1 | 3 | – | – |
| Small, narrow or pointed, software maker | 1 | – | – | – | 1 | – |
| Small, narrow or pointed, hobby | 3 | – | 1 | 2 | – | – |
| Whole picture built as one dark plate | 4 | – | – | 4 | – | – |
| Drawing of close hairlines | 3 | – | – | 2 | 1 | – |
| Cast shadow outside the figure | 1 | – | – | – | 1 | – |
| Area in the colour of the cloth | 1 | – | – | – | – | 1 |
| **Sum** | **57** | **12** | **13** | **25** | **5** | **2** |

**The clearest example (supporting evidence, the drawing itself is not shown): [es_black_bulldog](https://eshisyu.com/sisyu/%e3%83%a2%e3%83%aa%e3%82%b3%e3%82%b3%e3%81%95%e3%82%93%e3%81%ae%e5%88%ba%e7%b9%8dcd%e4%bc%81%e7%94%bb%e2%99%aa%e3%80%80%e3%82%ab%e3%83%bc%e3%83%88%e3%82%92%e6%8a%bc%e3%81%99%e3%83%95%e3%83%ac%e3%83%b3)**

- One drawing of a dog was sewn in seven coat colours. On the white dog the drawn lines can be read off: black line round head, ears, muzzle, arms, legs, toes.
- On the black dog the head (about 33 mm) is black tatami, and an even black satin of about 1.5 to 2 mm runs round it and round both ears without a break, in the **same** black thread, stitches across the edge. The narrow arms (5 to 6 mm) and legs (8 to 10 mm) get the full line too, also where one black leg crosses the other.
- On the pied dogs the black patch meets the white fur **without** a line, because none is drawn there. The outer line passes along black patch and white fur without any change.
- Fine inner lines (wrinkle, eye rings) are black on white fur and white on black fur.

**Line runs on, area sewn lighter**

- [es_tufted_duck](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その20-ユニークな刺繍データ製作♪): solid black head and back, sewn dark grey or charcoal blue, black line unbroken round it; [es_flycatcher](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その20-ユニークな刺繍データ製作♪), [es_mynah](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その20-ユニークな刺繍データ製作♪), [es_crow_black](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その63%E3%80%80鳥さんのキャラクター製作), [es_duck_dark_wings](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その63%E3%80%80鳥さんのキャラクター製作) the same.
- [ig_aeropanda](https://ignitiondrawing.com/Digitizing): the panda's dark ears, glove and lenses became grey-purple, the dark brown jacket red-brown; black satin round all of them.
- [as_cow](https://misinsisyu.com/?p=21031): black patches in charcoal, one step lighter than the line; the black line runs over them and also closes their inner edge where it is drawn.
- [lk_line_cat](https://misinsisyu.com/?p=19198): on purple cloth the black bow became teal and all black lines cream; the cream line runs round the bow.
- Blind cases, foreseen: [bl_bubbles](https://eshisyu.com/sisyu/☆和柄刺繍cd企画-その23%E3%80%80浮世絵師%E3%80%80歌川国芳の金) (black turtle, body about 17 mm, limbs 4 to 6 mm: grey fill, black line round every part) and [bl_eel](https://eshisyu.com/sisyu/☆和柄刺繍cd企画-その26%E3%80%80浮世絵師%E3%80%80歌川国芳の金) (black eel, 9 to 11 mm: grey fill, black line).
- It is also done on a small head of about 9 mm: [es_stinkbug](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その26-ユニークな刺繍データ製作♪).

**Line runs on, same thread**

- Certain, because the stitch file is at hand: [hdd_mickey](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/mickey-cara.svg) (black ears and cap in horizontal tatami, one satin column over their outer edge), [hdd_messi](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/messi-copa.svg) (black stripes and sleeve reaching the silhouette), [hdd_guglieri](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/defensores-guglieri-escudo.svg) (stripes under the shield border), [hdd_mcqueen](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/rayo-mc-queen.svg) (tyres), [aracat_eyes](https://github.com/aracat/plushcraft) (hobby: pupil under the lid line).
- Seen in photos of one studio (Ignition Drawing), less certain because line and area differ only in shine: [ig_fsp_volleyball](https://ignitiondrawing.com/Sewoutsample) (blue ring over blue segments, 0.85), [ig_bass](https://ignitiondrawing.com/Digitizing) (0.7), [ig_steel_dog](https://ignitiondrawing.com/Digitizing) (0.6), [ig_baseball_face](https://ignitiondrawing.com/Digitizing) (0.6).

**One object with the line**

- Small, narrow, pointed: ear shadow in `ig_aeropanda`, toy of about 8 mm in [as_rabbit](https://misinsisyu.com/?p=21031), boots and hands of [as_horse](https://misinsisyu.com/?p=21031), beak half in [ig_owl_mascot](https://ignitiondrawing.com/Digitizing), claws in [hdd_stitch](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/stitch.svg), newts of 3 to 4 mm in [bl_hundred_tales](https://eshisyu.com/sisyu/☆和柄刺繍cd企画-その19%E3%80%80浮世絵師%E3%80%80歌川国芳の金), limbs of the frog in [bl_raft](https://eshisyu.com/sisyu/☆和柄刺繍cd企画-その22%E3%80%80浮世絵師%E3%80%80歌川国芳の金), beaks and feet in [bh_birds](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/pajaritos.svg).
- One dark plate under everything: [ig_pelican_rider](https://ignitiondrawing.com/Home), [bh_butterfly2](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/mariposa2.svg), [t2b_tux_colour](https://github.com/t2b/embroidery/tree/master/tux) (hobby).
- Wide and still merged: [hdd_minnie](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/Minnie-Mouse.svg), [hdd_buda](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/buda.svg), [bh_eyes](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/Ojos.svg) (small shop, everything black is one tatami layer), [bernina_leopard](https://softwarehelp.bernina.com/en/MainHelp/PART_Automatic/automatic/automatic-2.htm) (automatic, 0.65), [ig_hearne](https://ignitiondrawing.com/Digitizing) (letters on a wrench, 0.5), a tadpole of 9 x 16 mm in `bl_bubbles` (0.75), [t2b_club_mate](https://github.com/t2b/embroidery/tree/master/club-mate) (hobby).

**Line stops at the area**

- [ig_yellow_truck](https://ignitiondrawing.com/Digitizing): solid black cast shadow under the truck is a tatami of its own, without rim; the outline ends where it enters the shadow (0.7).
- [es_tiger_painting](https://eshisyu.com/sisyu/紅・刺繍cd企画38-虎の刺繍データ制作♪): the outline of the tail ends where the black brush of the tail tip begins; the tip is made of loose black strokes with a ragged edge (seen in preview and photo, 0.95).
- [ig_semi](https://ignitiondrawing.com/Digitizing) (tyre in a hairline drawing), [bernina_butterfly_drawing](https://softwarehelp.bernina.com/en/MainHelp/PART_Automatic/backdrops/backdrops-2.htm) (thin black body, 0.7), [es_tanuki](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その23-ユニークな刺繍データ製作♪) (small nose).

**The inner edge of the black area, where no line is drawn**

- Same thread: no line. `hdd_mickey` (cap against face), `hdd_guglieri` (stripes against each other), `es_black_bulldog` (patch against white fur).
- Area sewn lighter: the inner edge gets the black line as well, 4 of 4 (`es_tufted_duck`, `es_flycatcher`, `es_mynah`, `es_duck_dark_wings`).

**Lines inside the black area**

- On a black fill they turn light: `es_black_bulldog` (white run line), `ig_steel_dog` (tan run line). On a lightened fill they turn black: `bl_bubbles` (light seams between the parts of the turtle), `bl_eel` (light line along the body).

### Inferences
- What the eye reads as "the outline disappears in the black" is treated by the makers as "the outline goes on, invisible". That is the same reading as step 2 of our rule.
- Order of questions that reproduces the places above: (1) Is the whole picture one dark plate or a hairline drawing? One object. (2) Does the area lie outside the figure as a cast shadow, or is it a loose fur brush? Fill without line, the outline ends there. (3) Is it wider than about 8 mm, or does it belong to a figure that is? Own fill, line over it. (4) Otherwise one object.
- The limit of about 8 mm is an estimate from few measured places: run over at 9, 9 to 11 and 17 mm, one object at 3 to 4 and 8 mm. Two things go against a plain width limit: narrow limbs of a wide black figure follow the figure (turtle, bulldog), and one compact black tadpole of 9 x 16 mm became one object.
- "One shade lighter" changes the colours of the picture. It is a studio habit in 4 of the 11 studios, seen in 11 cases, and it needs the client's consent. With the same thread the line must be carried by the stitch direction, as our rule says.

### Gaps
- No case shows a black shadow inside a figure's limb (as on the client's octopus) in an outlined cartoon with artwork and sharp photo. The nearest are `hdd_messi` (black sleeve and stripes, line runs on), `ig_bass` (tail and belly, line runs on, 0.7) and `bernina_leopard` (shadow under the chin, merged, 0.65).
- Nobody states a reason for running over, stopping or merging.
- In photos black on black could only be judged in brightened crops; the 5 studio places with the same thread have confidences from 0.6 to 0.85.

## 5. What happens at spiky edges (fur, feathers, hair, flames), and does the head get the same treatment as the body?

### Takeaway
If a line is drawn round the tufts, one satin line follows it round every tip and into every notch. If no line is drawn, there is no line: tufts become pointed satins of their own or the fill simply ends. Head and body are treated alike as long as both carry the same drawn line.

### Cited Findings
**What was sewn, in places (90)**

| Seen in the picture | Places | One satin line round every tip | One run line round every tip | Each tuft a pointed satin | Kept in a tatami layer or plate | No line, fill ends | Rim in own colour |
|---|---|---|---|---|---|---|---|
| Line drawn round the tufts, tufts filled in another colour | 42 | 35 | 2 | 1 | 1 | 3 | – |
| ... of these in studio work | 35 | 31 | 2 | 1 | – | 1 | – |
| Tufts are solid in the line colour, or single strokes | 11 | 1 | – | 8 | 2 | – | – |
| Tufts in a drawing of close hairlines | 2 | – | 1 | 1 | – | – | – |
| No line drawn round the tufts | 35 | 1 | – | 21 | – | 12 | 1 |

- **One line round every tip, small cartoon figures:** [es_silkie](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その20-ユニークな刺繍データ製作♪) (feather tufts on head, body and tail, one column of about 1 mm), [es_purple_bat_bird](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その63%E3%80%80鳥さんのキャラクター製作), [es_phoenix](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その63%E3%80%80鳥さんのキャラクター製作), [es_hedgehog](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その23-ユニークな刺繍データ製作♪) (small teeth round the face), [es_parrot](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その20-ユニークな刺繍データ製作♪), [ig_pony](https://ignitiondrawing.com/Digitizing) (flame-like mane and tail), and the fins of eight goldfish pictures such as [bl_kite](https://eshisyu.com/sisyu/☆和柄刺繍cd企画-その25%E3%80%80浮世絵師%E3%80%80歌川国芳の金) and [bl_sword_fish](https://eshisyu.com/sisyu/☆和柄刺繍cd企画-その28%E3%80%80浮世絵師%E3%80%80歌川国芳の金).
- **The same in mascots and emblems:** white line round [ig_lindbergh_eagle](https://ignitiondrawing.com/Sewoutsample) and [ig_tiger](https://ignitiondrawing.com/Digitizing), orange round [ig_fox](https://ignitiondrawing.com/Digitizing), light blue round [ig_hawk](https://ignitiondrawing.com/Digitizing), gold on the dragon of [ec_504th](https://www.erichcampbell.com/listening-to-our-veterans-vietnam-patch/), black round the quills of [hdd_sonic](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/sonic-cabeza.svg) and the spiked collar of [ig_steel_dog](https://ignitiondrawing.com/Digitizing).
- **It is done with a line in the same colour as all other lines.** The line does not have to have a special colour: in `es_silkie`, [es_lion_frame](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その24-ユニークな刺繍データ製作と) and `ig_pony` it is the ordinary black outline.
- **Narrow tufts:** where a tuft is narrower than two line widths, the two sides of the line touch and close to a solid black tip: [es_paradise_bird](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その63%E3%80%80鳥さんのキャラクター製作), [es_owl_spotted](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その21-ユニークな刺繍データ製作♪), `ig_pony`, [mlp_fluttershy](https://github.com/daniel-cloudspace/mlp_pes) (hobby). Only in [bl_great_wave](https://eshisyu.com/sisyu/紅・刺繍cd企画14-%E3%80%80富嶽三十六景より神奈川沖浪裏), with its very dense claws, was the line left out. `ec_504th` made the spikes fewer and larger (following an older patch of the customer); [hdd_carpincho](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/carpincho2.svg) smoothed loose fur strokes away.
- **Tufts that are themselves solid in the line colour, or single strokes:** one pointed satin each, no line round them: mane and tail of [as_horse](https://misinsisyu.com/?p=21031), mane of [as_boar](https://misinsisyu.com/?p=21031), dorsal fin of [ig_bass](https://ignitiondrawing.com/Digitizing), feather points of [ig_owl_mascot](https://ignitiondrawing.com/Digitizing), hairs of [port_kiwi](https://github.com/alishacrevox78-hub/alishaembordiery), lashes of [aracat_eyes](https://github.com/aracat/plushcraft) (hobby).
- **No line drawn:** pointed satins in [wilcom_football_flames](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Automatic/vectors/vectors-5.htm), [ig_racecar](https://ignitiondrawing.com/Digitizing) (flames), [port_shepherd](https://github.com/alishacrevox78-hub/alishaembordiery), [ig_puppy](https://ignitiondrawing.com/Digitizing) (fur in photos), [ec_carousel](https://embrilliance.com/archives/3755) (mane), [hdd_policia](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/Policia_bonaer_escudo.svg) (laurel leaves); the fill simply ends in [hdd_deroense](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/deroense.svg) (sun rays), [ig_leaf_girl](https://ignitiondrawing.com/Digitizing), [bernina_leopard](https://softwarehelp.bernina.com/en/MainHelp/PART_Automatic/automatic/automatic-2.htm).
- **Mascots built on one dark plate:** the light tufts are pointed satins laid on the black: `ig_tiger`, [ig_duck](https://ignitiondrawing.com/Digitizing), `ig_lindbergh_eagle`. The black between them does the drawing. Only the outside of the plate has a line, if one is drawn; `ig_duck` without a drawn line got a rim in its own black (0.7).
- **Head and body:** 36 cases have both a spiky and a smooth drawn line; in 30 both are sewn the same way. `es_lion_frame`: the mane has one satin of about 1.3 mm round all tufts, the same width as on the body, and the body line disappears under the mane line. The six others: [hdd_unicorn](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/unicorn.svg) (the inner half of a very wide line is left as a dark plate), `ig_hawk` (a wide navy band inside the thin outer line is a fill), [es_toucan_frame](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その21-ユニークな刺繍データ製作♪) (leaves of the frame against the bird), [ec_polis_front](https://www.erichcampbell.com/how-to-make-patches-embroidery-machine/) (eagle with a run line, badge line satin), [ec_cap_face](https://www.erichcampbell.com/designing-headwear/) (hair strands as satins, black cloth draws the line), `bl_great_wave`.
- **Exceptions with a drawn line:** run line in `ec_polis_front` (thin white line round an eagle on a patch of about 90 mm) and in the leaves of [bl_festival_fish](https://eshisyu.com/sisyu/☆和柄刺繍cd企画-その27%E3%80%80浮世絵師%E3%80%80歌川国芳の金); line dropped in `es_toucan_frame`, [hdd_escuela_tecnica](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/Esc_Tecnica_Escudo.svg) (flames), [es_mouth_flower](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その24-ユニークな刺繍データ製作と) (hobby).

### Inferences
- Step 4 of our rule comes from teaching material that warns of a border round feathers and fur. The cases show borders round every tip. Both hold, for different pictures: a border that software adds although no line is drawn makes the tips heavy; a line that the artist drew round the tufts belongs to the picture and is kept.
- For the question "border or tapered satins", the program has to look for a line along the tufts, not for the sharpness of the tufts.
- Round small tufts the line was about 1 to 1.3 mm wide where it could be measured. A wider line would close more tufts to solid tips (geometry, not seen).

### Gaps
- No picture shows an outlined cartoon whose head is fur without a line while the body has one. The rule for such mixed figures stays an inference (see also `outline_judgement_teaching.md`, question 6: fuzzy mouse body, smooth legs).
- Whether the line round tufts is sewn as one object or cut at the tips can be seen in files only.

## 6. How do inner lines (folds, fingers, muscles) join the outer outline?

### Takeaway
An inner line starts in the outline (its end lies in or under it) and runs free into the area, where it ends in a point or blunt. It is a separate, short satin, as wide as the outline or narrower as drawn.

### Cited Findings
- Of 41 cases where the ends could be seen, 32 show an inner line that ends in the outline and 21 a free end inside the area (12 show both).
- **One end in the outline, the other free:** arm, cheek and leg of [hdd_carpincho](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/carpincho2.svg) (same width, free end cut blunt), wing line of [es_silkie](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その20-ユニークな刺繍データ製作♪) and [es_crow_grey](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その65%E3%80%80鳥さんのキャラクター製作), legs and toes of [es_lion_frame](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その24-ユニークな刺繍データ製作と), curls of [as_sheep](https://misinsisyu.com/?p=21031), fold of the ear in [es_dog_head](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その24-ユニークな刺繍データ製作と), fingers and folds of the glove in [ig_aeropanda](https://ignitiondrawing.com/Digitizing), mouth, gill and fin folds in [bl_sword_fish](https://eshisyu.com/sisyu/☆和柄刺繍cd企画-その28%E3%80%80浮世絵師%E3%80%80歌川国芳の金), arm of [es_black_bulldog](https://eshisyu.com/sisyu/%e3%83%a2%e3%83%aa%e3%82%b3%e3%82%b3%e3%81%95%e3%82%93%e3%81%ae%e5%88%ba%e7%b9%8dcd%e4%bc%81%e7%94%bb%e2%99%aa%e3%80%80%e3%82%ab%e3%83%bc%e3%83%88%e3%82%92%e6%8a%bc%e3%81%99%e3%83%95%e3%83%ac%e3%83%b3).
- **Free ends are pointed** in [ig_steel_dog](https://ignitiondrawing.com/Digitizing) (wrinkles) and [es_tiger_painting](https://eshisyu.com/sisyu/紅・刺繍cd企画38-虎の刺繍データ制作♪) (toes: short satins that grow out of the outline and end in a point), blunt in `hdd_carpincho` and `es_lion_frame`. The scales of [ig_bass](https://ignitiondrawing.com/Digitizing) are short separate satins with two free ends.
- **Both ends in the outline:** middle line of [es_tick](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その26-ユニークな刺繍データ製作♪), dividing lines of [hdd_bonifacio](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/union-bonifacio-escudo.svg), lines between the sails of [wilcom_opera_house](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Automatic/automatic/automatic-9.htm) (meeting in a Y).
- **Width:** as wide as the outline in `hdd_carpincho`, [as_monkey](https://misinsisyu.com/?p=21031), hair strands of [es_amabie_scales](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その22-ユニークな刺繍データ製作♪); narrower, as drawn, in [es_phoenix](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その63%E3%80%80鳥さんのキャラクター製作) (wing), [es_toucan_frame](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その21-ユニークな刺繍データ製作♪) (zigzag), [as_snake](https://misinsisyu.com/?p=21031) (belly stripes), [es_surf_bear](https://eshisyu.com/sisyu/dress-up-dollの刺繍cdの作品のご紹介Ⅱ%E3%80%80character刺繍のオーダー) (fingers).
- **Pattern stripes that reach the silhouette** are pointed satins; the outline runs over their base: [as_tiger](https://misinsisyu.com/?p=21031), [as_boar](https://misinsisyu.com/?p=21031), `es_tiger_painting`.
- **Where two outlined parts overlap,** the line of the front part stays whole and hides the end of the other: `es_lion_frame` (body line under the mane line).
- **Very fine inner lines** are run lines: [ig_baseball_face](https://ignitiondrawing.com/Digitizing), [ig_yellow_truck](https://ignitiondrawing.com/Digitizing), [ig_hearne](https://ignitiondrawing.com/Digitizing), mouth of `es_surf_bear`.

### Inferences
- For a program: cut the inner line off where it meets the outline, let it reach under the outline, and taper the free end only where the drawing tapers it. How deep it reaches cannot be measured in photos; `outline_dividing.md`, question 4, has measured depths (a quarter to a half of the outline's width).

### Gaps
- Stitch order at the junction is visible in files only; in photos one can see that the outline is unbroken, not when it was sewn.

## 7. Do reasons get stated anywhere?

### Takeaway
Seldom. One studio says why it kept the outline: the embroidery became clearer. Reasons are given for size, for the patch edge and for order. No maker states a rule for black areas, tufts or added rims.

### Cited Findings
- On whether to give a set of bird characters an outline: 「刺繍データに縁取りのアウトラインの刺繍を入れるか途中で迷いましたが、縁取り有りの方がはっきりした刺繍データになったので、迷いましたが入れて良かったと思います」 (I hesitated whether to put in the outline; with it the embroidery became clearer, so I am glad I did) — [E-Shishu Kobo](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その19-ユニークな刺繍データ製作♪)
- On size: 「1回目は小さかったので、刺繍が固く仕上がってしまったので少しサイズを大きく修正して2回目は良い感じになりました」 (the first test was too small and came out stiff, so I made it a little larger, and the second one was good) — [E-Shishu Kobo](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その74%E3%80%80キャラクター刺繍の試し縫). The great wave: 「10㎝以内では無理でした。 試し縫いしたら糸切れ多発で残念でした。」 (it was impossible within 10 cm; the thread kept breaking in the test), sewn at 148 mm — [E-Shishu Kobo](https://eshisyu.com/sisyu/紅・刺繍cd企画16%E3%80%80北斎の刺繍試し縫い致しました)
- On order of work: 「キャラクター刺繍を作る時は、アウトラインの刺繍データから先に作ります。」 (for character embroidery I make the outline data first) — [E-Shishu Kobo, festival blog](https://misinsisyu.com/?p=21848). The same for the goldfish prints: 「アウトラインのデータが出来たら、面縫いのデータを入れて 命を吹き込みたいなと思っています。」 (when the outline data are done, I want to add the fills and breathe life into it) — [E-Shishu Kobo](https://eshisyu.com/sisyu/☆和柄刺繍cd企画-その18%E3%80%80浮世絵師%E3%80%80歌川国芳の金). This is the order of digitizing, not of sewing: in the finished work the lines lie on top.
- On a child's drawing: 「なるべく一筆書きにしてつくりました。サテンステッチ　0.5ｍｍ幅で作りました。」 (made as one continuous stroke as far as possible, satin 0.5 mm wide) — [YY marche](https://misinsisyu.com/?p=25190)
- On the patch edge: "If you can surround your design with a wide (generally more than 3mm) full-density satin-stitch-like edge to capture the fibers in your patch material, you can make a patch with no more than your embroidery machine and a scissor." And: "The main decorative area of the design should usually run before the border." — [Erich Campbell](https://www.erichcampbell.com/how-to-make-patches-embroidery-machine/)
- On outline as a style: an old patch "was classically made with nearly no fill stitching"; later copies "were all created in a modern style; clean, outlined, with multiple colors" — [Erich Campbell](https://www.erichcampbell.com/listening-to-our-veterans-vietnam-patch/)

### Inferences
- "Clearer" (はっきりした) is the only professional reason for an outline found next to a picture. It fits what is seen: thin drawn lines are not dropped at small size but strengthened.

### Gaps
- Ignition Drawing and HDD, with 86 cases, say nothing about outlines on the pages read.

## 8. Which shortest list of judgement rules reproduces the decisions, and how many does it reproduce?

### Takeaway
Eight rules, or in the shortest form one main rule ("copy the drawing") and five exceptions. In the test third both are right on "line or no line" in 165 of 177 places (0.93) and right on the technique too in 156 (0.88); in the blind set in 74 of 83 (0.89) and 60 of 83 (0.72). Reading which lines are drawn does most of the work; the exceptions add the technique and the rare situations.

### Cited Findings
**The rules, as they were tested** (fixed as a small program at 14:36 UTC on 2026-12-27, before any embroidery of the blind set was opened, and not changed since)

- **R1 Ground shape.** If the outer edge belongs to a patch, or to a plain shape that only carries a motif or letters (badge, shield, banner, disc, cloud, whole rectangular picture), and has no drawn border, then sew a satin edge all round: in the shape's own colour, or in a strong second colour of the design. Models: [hdd_barbie](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/barbie.svg), [ig_fsp_volleyball](https://ignitiondrawing.com/Sewoutsample), [ig_arch_shield](https://ignitiondrawing.com/Sewoutsample).
- **R2 No line, no outline.** If no line is drawn, then sew none, whatever the area is: dark, light, photo, letters. Tufts without a line become pointed satins of their own. Models: [ig_rubber_duck](https://ignitiondrawing.com/Digitizing), [port_shepherd](https://github.com/alishacrevox78-hub/alishaembordiery), [wilcom_football_flames](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Automatic/vectors/vectors-5.htm).
- **R3 Light gap.** If two colour areas are separated by a light line or gap, then leave it open; do not sew it as a line. Models: [ig_nest](https://ignitiondrawing.com/Sewoutsample), [hdd_spiderman](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/hom-arania-entero.svg).
- **R4 Colour of the cloth.** If a line or area has the colour of the cloth, then do not sew it; the cloth does the work. Black line art on dark cloth is changed to a light colour. Models: [ec_cap_face](https://www.erichcampbell.com/designing-headwear/), [ig_tree_lines](https://ignitiondrawing.com/Sewoutsample).
- **R5 Drawn line.** If a line is drawn, then sew it as a line of its own on top of the fills: satin in the drawn width, but at least about 1 mm. Fine strokes (whisker, lash, hatching, vein, string) and drawings made of close hairlines are run lines. Models: [as_monkey](https://misinsisyu.com/?p=21031), [es_silkie](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その20-ユニークな刺繍データ製作♪), [ig_boat](https://ignitiondrawing.com/Digitizing).
- **R6 Line round tufts.** If a line is drawn round fur, feathers, hair or flames, then one line goes round every tip. Only where the tufts themselves are solid in the line colour, or single strokes, is each tuft one pointed satin without a line. Models: `es_silkie`, [ig_lindbergh_eagle](https://ignitiondrawing.com/Sewoutsample); [as_horse](https://misinsisyu.com/?p=21031).
- **R7 Area in the colour of the line, touching it.** If it is wide (over about 8 mm), then fill it for itself and let the line run on over its edge without a break; if the area is sewn lighter, its inner edge gets the line too. If it is small or narrow, or if the picture is one dark plate or a hairline drawing, then make one object of area and line. A cast shadow outside the figure is a fill without a line, and the outline ends at it. Models: [hdd_mickey](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/mickey-cara.svg), [es_tufted_duck](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その20-ユニークな刺繍データ製作♪); [as_rabbit](https://misinsisyu.com/?p=21031), [ig_pelican_rider](https://ignitiondrawing.com/Home); [ig_yellow_truck](https://ignitiondrawing.com/Digitizing).
- **R8 Letters.** If letters have no drawn contour, then sew none. A contour on large letters is satin; contours that touch each other become one common plate under the letters ([ig_octopus](https://ignitiondrawing.com/Home), [ig_fox](https://ignitiondrawing.com/Digitizing)); a hairline contour on middle-sized letters is left out (`ig_fsp_volleyball`); a ragged hairline contour is a run line ([ig_hearne](https://ignitiondrawing.com/Digitizing)).

**How it was tested.** Every third case in the order of collecting is the test third (57), the other 116 are the building part. These cases had all been looked at before the rules were worded, so the test third is not fully independent. Therefore a second test: 22 further cases, for which I wrote down the visible features and the prediction from the artwork alone, stored them, and only then opened the embroidery. Both makers of the blind set are also in the building part.

| Set | Cases | Places | Rules: line yes/no | Rules: technique too | "Copy the drawing": line yes/no | "Copy the drawing": technique too |
|---|---|---|---|---|---|---|
| Building part | 116 | 375 | 346 (0.92) | 324 (0.86) | 307 (0.82) | 253 (0.67) |
| **Test third** | **57** | **177** | **165 (0.93)** | **156 (0.88)** | **157 (0.89)** | **137 (0.77)** |
| - studios | 34 | 110 | 104 (0.95) | 101 (0.92) | 99 (0.90) | 89 (0.81) |
| - small shop | 10 | 32 | 28 (0.88) | 25 (0.78) | 26 (0.81) | 22 (0.69) |
| - software makers | 6 | 20 | 20 (1.00) | 20 (1.00) | 20 (1.00) | 18 (0.90) |
| - hobby | 7 | 15 | 13 (0.87) | 10 (0.67) | 12 (0.80) | 8 (0.53) |
| **Blind set** | **22** | **83** | **74 (0.89)** | **60 (0.72)** | **74 (0.89)** | **54 (0.65)** |
| - E-Shishu Kobo | 8 | 46 | 41 (0.89) | 39 (0.85) | 40 (0.87) | 37 (0.80) |
| - small shop | 14 | 37 | 33 (0.89) | 21 (0.57) | 34 (0.92) | 17 (0.46) |

- "Copy the drawing" is the simplest rule possible: a satin line wherever a line is drawn, nothing elsewhere.
- Whole cases without any mistake: test third 46 of 57 (0.81), with technique 40 (0.70), copying the drawing 40 and 29; blind set 16 of 22 (0.73), with technique 10 (0.45), copying the drawing 16 and 9.
- Uncertainty (cases drawn again at random, 95 %): test third 0.89 to 0.97 and 0.83 to 0.93; blind set 0.80 to 0.97 and 0.58 to 0.85.
- Where the rules and "copy the drawing" disagree in the test third and the blind set: on yes/no 18 places, the rules right in 13, copying right in 5; on the technique only the rules right in 30, only copying right in 5. In the blind set alone the rules win nothing on yes/no (74 against 74), only on the technique (60 against 54).
- Nine more places of the blind cases were noticed only in the embroidery and have no prediction. Scored afterwards, the rules are right in 7; the misses are the cut edge of the cat in [bl_hundred_tales](https://eshisyu.com/sisyu/☆和柄刺繍cd企画-その19%E3%80%80浮世絵師%E3%80%80歌川国芳の金) and the tadpole in [bl_bubbles](https://eshisyu.com/sisyu/☆和柄刺繍cd企画-その23%E3%80%80浮世絵師%E3%80%80歌川国芳の金).

**By rule: places, right on yes/no, right on technique**

| Rule | Building part | Test third | Blind set |
|---|---|---|---|
| R1 ground shape, patch edge | 9: 9, 9 | 7: 6, 6 | 1: 0, 0 |
| R2 no line drawn | 100: 86, 86 | 51: 49, 49 | 29: 28, 28 |
| R2 tufts without line | 20: 19, 19 | 9: 8, 8 | 3: 3, 3 |
| R3 light gap | 4: 3, 3 | 3: 2, 2 | 3: 3, 3 |
| R4 colour of the cloth | 2: 2, 2 | – | – |
| R5 drawn line | 133: 129, 109 | 72: 70, 63 | 22: 22, 12 |
| R5 fine stroke | 21: 20, 20 | 11: 10, 9 | 6: 5, 2 |
| R5 drawing of close hairlines | 7: 7, 7 | 1: 1, 1 | 3: 0, 0 |
| R6 one line round the tips | 20: 18, 17 | 13: 11, 10 | 8: 8, 7 |
| R6 solid tufts, single strokes | 8: 8, 8 | 2: 1, 1 | 2: 0, 0 |
| R7 wide area | 21: 17, 17 | 4: 3, 3 | 3: 2, 2 |
| R7 small or narrow area | 12: 10, 10 | 2: 2, 2 | 1: 1, 1 |
| R7 plate, hairline drawing, cast shadow | 5: 5, 5 | 1: 1, 1 | 2: 2, 2 |
| R7 inner edge of a lightened area | 4: 4, 4 | – | – |
| R8 letters with a drawn contour | 9: 9, 8 | 1: 1, 1 | – |

**The shortest form: one main rule and five exceptions** (worked out afterwards, by looking at all three sets)

Main rule, "copy the drawing": every drawn line is sewn, as satin on top of the fills, in the drawn width but at least about 1 mm; also round every tip of fur and feathers, and on over a wide area of its own colour. Where no line is drawn, none is sewn. The table shows how many places each exception wins or loses against the main rule alone: first on yes/no, then on the technique.

| Exception | Building part | Test third | Blind set |
|---|---|---|---|
| 1. Fine strokes, drawings of close hairlines: run line | 0, +27 (of 28) | 0, +9 (of 12) | 0, +1 (of 9) |
| 2. Edge of a patch, plain ground shape, whole picture: satin edge although none is drawn | +9, +9 (of 9) | +5, +5 (of 7) | -1, -1 (of 1) |
| 3. Small or narrow area in the line colour, picture built as one dark plate, cast shadow: no line of its own | +13, +13 (of 17) | +3, +3 (of 3) | +3, +3 (of 3) |
| 4. Light gap between two colours: stays open | +2, +3 (of 4) | 0, +2 (of 3) | 0, +3 (of 3) |
| 5. Tufts solid in the line colour, single strokes: each a pointed satin, no line round it | +8, +8 (of 8) | 0, 0 (of 2) | -2, 0 (of 2) |
| **Main rule with the five exceptions** | **339 (0.90), 313 (0.83)** | **165 (0.93), 156 (0.88)** | **74 (0.89), 60 (0.72)** |

- In the test third and in the blind set the short form does exactly as well as the full list. What the full list has beyond it (R4, the inner edge in R7, the letters with a contour in R8) wins 7 and 11 places in the building part and none elsewhere. It is supported there, but not tested.
- In the blind set exceptions 1, 2 and 5 win little or nothing: the small shop keeps strokes, lashes and stamens in one tatami layer ([bh_eyes](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/Ojos.svg), [bh_flower_corner](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/flores.svg)) and gave its shield no rim ([bh_san_martin](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/club-san-martin-escudo.svg)), and in [bl_great_wave](https://eshisyu.com/sisyu/紅・刺繍cd企画14-%E3%80%80富嶽三十六景より神奈川沖浪裏) the close hairlines were left out altogether.

**Test third: the 17 cases with a mistake**

| Case | Place | Rules said | Sewn | Why (my reading) |
|---|---|---|---|---|
| [es_bean_sprouts](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その26-ユニークな刺繍データ製作♪) | brown ground under the plants | satin rim | nothing | the ground is earth, part of the scene, not a badge |
| [es_surf_bear](https://eshisyu.com/sisyu/dress-up-dollの刺繍cdの作品のご紹介Ⅱ%E3%80%80character刺繍のオーダー) | small nose with a line | satin line | one solid black disc | too small for fill and line |
| [es_toucan_frame](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その21-ユニークな刺繍データ製作♪) | toothed leaves with a thin line | line round the tips | line left out | the satins of the leaf make the teeth themselves; leaves are only the frame |
| [ec_polis_front](https://www.erichcampbell.com/how-to-make-patches-embroidery-machine/) | thin line round the eagle; fold lines of the banner | satin | run line; open gap with the blue ground showing | lines too thin at about 90 mm |
| [hdd_carpincho](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/carpincho2.svg) | loose fur strokes at the edge | pointed satins | smooth outline | simplified |
| [hdd_escuela_tecnica](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/Esc_Tecnica_Escudo.svg) | thin lines round disc and factory; edge of the flames | satin line | left out | small detail on a 72 mm badge |
| [ig_duck](https://ignitiondrawing.com/Digitizing) | toothed edge of the black plate | pointed satins | rim of short satins in the same black (0.7) | the plate style has its own way of making teeth |
| [ig_fuego](https://ignitiondrawing.com/Digitizing) | fine lines in the stalks | run line | partly left out | too small |
| [ig_owl_logo](https://ignitiondrawing.com/Digitizing) | thin ear and icon lines | run line | narrow satin | the lines were wide enough after all |
| [mara_waggle_bees](https://github.com/MaraAlexeev/embroidery-library) (hobby) | pale transparent wings | nothing | run line | the cloth is meant to show through, so the wing is only drawn |
| [port_pcim](https://github.com/JbxIiii/portfolio) | thin light gap between two rings | leave open | closed | too thin to stay open |
| [t2b_krebs](https://github.com/t2b/embroidery/tree/master/krebs) (hobby) | flat red crab | nothing | black satin all round | no sign in the picture, no reason given |
| [hdd_buda](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/buda.svg) | black hair; lines of the robe | line over the hair; satin | one black tatami layer | habit of this shop |
| [hdd_messi](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/messi-copa.svg), [hdd_unicorn](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/unicorn.svg) | inner lines | satin | tatami layer, dark plate | habit of this shop: only the silhouette is satin |
| [t2b_tux_monochrome](https://github.com/t2b/embroidery/tree/master/tux) (hobby) | lines round feet and beak | satin | part of the black tatami | automatic conversion |
| [crunch_fire_flower](https://github.com/Crunch-Lab/Inkstitch_Tuto) (hobby) | ring outline, 23 mm | satin | lowest dark layer or tatami ring | the page teaches stacking of areas |

**Blind set: the 12 cases with a mistake**

- `bl_great_wave` (3 places): the rules said run lines for the hairlines; the lines were left out, and the foam claws became small pointed white satins. Lines closer together than about 2 mm at the sewn size.
- `bl_hundred_tales`: net of scales, run line foreseen, replaced by a patterned fill.
- [bl_raft](https://eshisyu.com/sisyu/☆和柄刺繍cd企画-その22%E3%80%80浮世絵師%E3%80%80歌川国芳の金): pole, no line foreseen, a line sewn. My mistake in reading the print: it does have a thin dark edge.
- [bl_eel](https://eshisyu.com/sisyu/☆和柄刺繍cd企画-その26%E3%80%80浮世絵師%E3%80%80歌川国芳の金): thin light line on the body, run line foreseen, narrow tapered black satins sewn.
- [bl_festival_fish](https://eshisyu.com/sisyu/☆和柄刺繍cd企画-その27%E3%80%80浮世絵師%E3%80%80歌川国芳の金): leaves, satin foreseen, dense narrow run lines sewn.
- [bh_heart_flowers](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/corazon-flores.svg), `bh_flower_corner`, `bh_eyes`, [bh_birds](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/pajaritos.svg), [bh_butterfly2](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/mariposa2.svg), [bh_redondos](https://github.com/hernandezhdd/bordados/blob/main/patrones/13-4-2024/patricio-rey-redondos-logo.svg) (15 places): the small shop sews line art as one tatami layer in one stitch direction, or lets a dark plate show. The lines are there, the technique differs; the pupil of `bh_eyes` is merged with the lid line for the same reason.
- `bh_san_martin`: brown shield without the foreseen rim.

**Building part: the 34 cases with a mistake, by cause**

- Line kept in a tatami layer or as a dark plate instead of satin: `hdd_mickey` (inner lines), [hdd_minnie](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/Minnie-Mouse.svg), [hdd_sonic](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/sonic-cabeza.svg) (inner lines), [hdd_dino](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/dino-hongo.svg), [hdd_stitch](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/stitch.svg), [hdd_stitch_sitting](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/stitch-sentado.svg), [hdd_sirenita](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/sirenita.svg), [hdd_elefante](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/elefante.svg), [t2b_tux_colour](https://github.com/t2b/embroidery/tree/master/tux), [t2b_club_mate](https://github.com/t2b/embroidery/tree/master/club-mate), [wilcom_mountain_badge](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Automatic/automatic_photos/automatic_photos-12.htm), [bernina_leopard](https://softwarehelp.bernina.com/en/MainHelp/PART_Automatic/automatic/automatic-2.htm), `ig_pelican_rider`, [ig_hawk](https://ignitiondrawing.com/Digitizing) (band of 3 mm and more: too wide and uneven for satin).
- Line sewn as run line instead of satin: [wilcom_apple](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Automatic/automatic/automatic-11.htm), [wilcom_orange_flower](https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/input/input-14.htm), [ttsgeb_logo](https://github.com/ttsgeb/EmbroideryFun), [lk_line_cat](https://misinsisyu.com/?p=19198) (moon, stars), `ec_cap_face` (chin, neck).
- Line left out: `hdd_dino`, [hdd_mcqueen](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/rayo-mc-queen.svg) (mouth, lamps), [emb_skully](https://embrilliance.com/archives/140838) (hatching), [es_mouth_flower](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その24-ユニークな刺繍データ製作と) (38 mm, pupil).
- Line added without a sign that the rules know: [barthv_trotro](https://github.com/BarthV/my-inkstitch) (cut-off edge), [es_amabie_flat](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その22-ユニークな刺繍データ製作♪) (the set is outlined), [es_parrot](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その20-ユニークな刺繍データ製作♪), [es_crow_black](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その63%E3%80%80鳥さんのキャラクター製作), [es_amabie_scales](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その22-ユニークな刺繍データ製作♪) (inner borders), [hdd_casco](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/casco.svg) (black on black), `hdd_minnie` (white dots), [hdd_coraceros](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/coraceros-escudo.svg) (ring turned into a line), `wilcom_mountain_badge` (letters), `wilcom_orange_flower` (vein), [ig_shepherd_photo](https://ignitiondrawing.com/Digitizing) (ear), [oshw_badge](https://github.com/adafruit/OSHW-Embroidered-Badge) (rim in the file, not on the photo).
- Same-colour area: merged although wide in `hdd_minnie`, `bernina_leopard`, `ig_hearne`, `t2b_club_mate`; line over it although small in `hdd_sonic` (nose), [t2b_chaospferd](https://github.com/t2b/embroidery/tree/master/chaosr%C3%B6ssle) (tail).
- Light gap closed: [port_caseys](https://github.com/hassanmughal467/OneGoStitch). Whiskers as pointed satins: `lk_line_cat`. Hair strands as satins on black cloth: `ec_cap_face`.

### Inferences
**Additions that the misses suggest. They are NOT tested; each rests on one to three cases.**

1. Drawn lines closer together than about 2 mm at the sewn size: leave the lines out and sew the light shapes between them as small satins (`bl_great_wave`).
2. Narrow limbs of a figure whose body is wide in the line colour get the line like the body; only a small dark part that stands alone becomes one object (`bl_bubbles`, [es_black_bulldog](https://eshisyu.com/sisyu/%e3%83%a2%e3%83%aa%e3%82%b3%e3%82%b3%e3%81%95%e3%82%93%e3%81%ae%e5%88%ba%e7%b9%8dcd%e4%bc%81%e7%94%bb%e2%99%aa%e3%80%80%e3%82%ab%e3%83%bc%e3%83%88%e3%82%92%e6%8a%bc%e3%81%99%e3%83%95%e3%83%ac%e3%83%b3)).
3. A motif that is cut out of a painting to become a patch gets a dark satin outline, which is also the cutting line ([es_tiger_painting](https://eshisyu.com/sisyu/紅・刺繍cd企画38-虎の刺繍データ制作♪)).
4. The open or cut-off edge of an outlined figure is closed with the same line (`barthv_trotro`, `bl_hundred_tales`).
5. A flat figure in a set of outlined figures gets the line of the set (`es_amabie_flat`).
6. A dark band wider than about 3 mm with changing width is an area, not a line (`ig_hawk`).

**Order of looking for the program (mine).** Product and cloth first (R1, R4). Then every drawn line: on which edges, how wide at the sewn size, dark or light, and does it open into an area. Then the style of the whole: outlined cartoon, dark plate, hairline drawing, or flat picture and photo. Then area by area the parts in the line colour (R7), the spiky edges (R6) and the letters (R8).

### Gaps
- The rules need features that were read by eye ("wide", "solid tuft", "fine stroke"). How well a program can measure them is open.
- R3, R4, R8 and the parts of R7 for plate, shadow and inner edge rest on 1 to 10 places each.
- The blind set has only two makers. A blind test on a maker that is not in the building part was not possible.

## 9. Which lines of our present rule do the cases support, which not?

### Takeaway
Most steps hold. Step 4 has to be turned round: not the sharpness of the tufts decides, but whether a line is drawn round them. Steps 0, 1, 3 and 7 need additions; one exception of step 0 (rim on large tatami letters) found no support.

### Cited Findings
| Step of our rule | Support | Against | Proposed change |
|---|---|---|---|
| 0: no line in the picture, make none; dark areas are plain tatami | 33 of 43 pictures without a drawn line got no outline; dark shapes 11 of 12 ([hdd_malevo](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/malevo.svg), [bh_greyhound](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/galgo.svg), [t2b_pesthoernchen](https://github.com/t2b/embroidery/tree/master/pesthoernchen)) | full outline added in [es_tiger_painting](https://eshisyu.com/sisyu/紅・刺繍cd企画38-虎の刺繍データ制作♪), [es_amabie_flat](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その22-ユニークな刺繍データ製作♪), [t2b_krebs](https://github.com/t2b/embroidery/tree/master/krebs) (hobby) | keep; add the two situations "cut out for a patch" and "belongs to an outlined set" as questions to the client |
| 0, exception: edge of large tatami letters | – | 0 of 6 cases with tatami letters got an edge ([es_pcat_logo](https://eshisyu.com/sisyu/ミシン刺繍教室♪%E3%80%80生徒様とロゴデザインを考え), [bh_ten](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/10-con-estrellas.svg)); five of the six come from the small shop | drop the exception or ask |
| 0, exception: patch border | 9 of 9 | – | widen: plain ground shapes 6 of 8, whole rectangular pictures 2 of 2 |
| 0, exception: colour close to the cloth, ask | light on light: 0 of 4 got a line ([ig_rubber_duck](https://ignitiondrawing.com/Digitizing)); black on black: 1 of 2 ([hdd_casco](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/casco.svg) yes, [ig_jockey_diamond](https://ignitiondrawing.com/Sewoutsample) no) | – | asking is right, adding by itself would be wrong |
| 1: drawn lines are all satin, none left out | ordinary lines in studios 137 of 144 | fine strokes are run lines (31 of 37), hairline drawings too (6 of 6); 18 cases dropped some line | add: fine strokes and hairline drawings as run lines |
| 2: same-colour wide area: fill first, outline over it unbroken, same width, other stitch direction | professional 21 of 26 wide places; clearest [hdd_mickey](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/mickey-cara.svg), [hdd_messi](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/messi-copa.svg), [es_black_bulldog](https://eshisyu.com/sisyu/%e3%83%a2%e3%83%aa%e3%82%b3%e3%82%b3%e3%81%95%e3%82%93%e3%81%ae%e5%88%ba%e7%b9%8dcd%e4%bc%81%e7%94%bb%e2%99%aa%e3%80%80%e3%82%ab%e3%83%bc%e3%83%88%e3%82%92%e6%8a%bc%e3%81%99%e3%83%95%e3%83%ac%e3%83%b3) | wide and still merged 5 ([hdd_minnie](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/Minnie-Mouse.svg), [hdd_buda](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/buda.svg), [bh_eyes](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/Ojos.svg), [ig_hearne](https://ignitiondrawing.com/Digitizing), tadpole in [bl_bubbles](https://eshisyu.com/sisyu/☆和柄刺繍cd企画-その23%E3%80%80浮世絵師%E3%80%80歌川国芳の金)) | keep; add: small parts standing alone become one object; cast shadow outside the figure and loose fur brush get no line; offer "area one shade lighter" as an option |
| 3: inner edge of that area without a drawn line: no satin, small overlap | same thread: `hdd_mickey`, [hdd_guglieri](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/defensores-guglieri-escudo.svg), `es_black_bulldog` | area sewn lighter: line added 4 of 4 ([es_tufted_duck](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その20-ユニークな刺繍データ製作♪), [es_mynah](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その20-ユニークな刺繍データ製作♪)) | keep for the same thread; if the area is lightened, sew the line there too |
| 4: no border on spiky edges; pointed satins; exception a line in another colour | no line drawn: pointed satins in 21 of 35 places, plain edge 12; tufts solid in the line colour 8 of 11 | line drawn: one satin round every tip in 35 of 42 places, in the ordinary black as well ([es_silkie](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その20-ユニークな刺繍データ製作♪), [ig_pony](https://ignitiondrawing.com/Digitizing), [es_lion_frame](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その24-ユニークな刺繍データ製作と)) | new wording: "line drawn round the tufts, in whatever colour: one line round every tip, about 1 mm; no line drawn: pointed satins" |
| 5: one part, one way; body line ends under the head | 30 of 36 cases treat spiky and smooth outline alike; `es_lion_frame` hides the body line under the mane line | no clear counterexample | keep |
| 6: stripes and wedges are pointed satins without a border | [as_tiger](https://misinsisyu.com/?p=21031), [as_boar](https://misinsisyu.com/?p=21031), `es_tiger_painting`; the outline runs over their base | – | keep |
| 7: under 1 mm thicken or run; too many lines: inner ones first, silhouette stays | 49 cases thickened, mostly to about 1 mm; dropped lines are mostly inner lines | satin of 0.5 to 0.6 mm exists ([yy_marker_dog](https://misinsisyu.com/?p=25190), [es_amabie_scales](https://eshisyu.com/sisyu/新刺繍cd企画%E3%80%80その22-ユニークな刺繍データ製作♪)); in [bl_great_wave](https://eshisyu.com/sisyu/紅・刺繍cd企画14-%E3%80%80富嶽三十六景より神奈川沖浪裏) the outer hairlines went too | keep; add the limit "lines closer than about 2 mm" (untested) |
| Sewing table: fills first, outline last | 47 cases show the line on top | in 12 cases a lower layer shows as the line, 8 of them from the small shop ([hdd_unicorn](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/unicorn.svg), [hdd_stitch](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/stitch.svg)) | keep |
| Sewing table: patch border 2.5 to 4 mm | about 3 mm in [hdd_barbie](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/barbie.svg), [hdd_escuela_tecnica](https://github.com/hernandezhdd/bordados/blob/main/patrones/svgs/Esc_Tecnica_Escudo.svg); "generally more than 3mm" ([Erich Campbell](https://www.erichcampbell.com/how-to-make-patches-embroidery-machine/)) | frame of about 2 mm round whole pictures | keep |

### Inferences
- For the client's eagle and fox (comments 2, 7 and 8) the first question is now: is a line drawn round the feathers and the fur? If yes, the cases say that it goes round every tip, head and body alike. If no, our present answer stands.
- For the shadows on the octopus and the tiger (comments 18, 19, 26) the cases agree with our answer: the dark area is a fill, the outline runs on over it. The nearest models are `hdd_messi` and [ig_bass](https://ignitiondrawing.com/Digitizing); for an area with a narrow pointed end the cases show nothing direct.

### Gaps
- The client's own pictures were not part of this work, so the two inferences above have to be checked on them.
- None of the added wordings has been sewn out.
