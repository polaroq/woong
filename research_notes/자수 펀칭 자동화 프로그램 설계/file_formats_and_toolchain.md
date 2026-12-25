# File formats, machine-level constraints and output toolchain (embroidery punch files + Adobe Illustrator .ai)

Researcher notes, 2026-12-25. Scope: file formats, machine constraints, libraries/licences for *writing* the outputs. Digitizing craft, commercial software comparison and algorithms are covered by other researchers.

**Access caveat for the report writer.** Several primary hosts were unreachable from this research session (network allow-list): `edutechwiki.unige.ch`, `inkstitch.org`, `wilcom.com`, `docs.wilcom.com`, `help.wilcom.com`, `www.manualslib.com`, and the GitHub REST API. Where a finding from one of those hosts is cited, it is **search-snippet level only** (marked "snippet"). The DST/PEC/TBF/U01 byte-level facts below were instead verified by reading the pyembroidery source code directly (downloaded from raw.githubusercontent.com), which is a reverse-engineered implementation, not a Tajima/Brother official spec. Items I know from background knowledge but could not source in this session are listed under "Gaps" and labelled *unverified*.

---

## 1. Tajima DST: exact structure, encoding, limits, and how colours are conveyed

### Takeaway
DST is a 512-byte ASCII header followed by 3-byte relative-move records in 0.1 mm units using a balanced-ternary bit layout (±1, ±3, ±9, ±27, ±81 → max ±121 units = 12.1 mm per axis per record); it has only three control states (jump, colour-change/stop, end), no real trim code and no thread colours. Trims are conveyed by a run of consecutive jumps that the machine (or reading software) converts to a trim according to a "jumps-to-trim" setting, so writer and machine must agree (3 is the common default).

### Cited Findings
**Header (as written by pyembroidery's DstWriter — reverse-engineered implementation)**
- Header is padded to exactly 512 bytes (`DSTHEADERSIZE = 512`); units are 10 per mm (`PPMM = 10`), i.e. 0.1 mm. — [pyembroidery DstWriter.py](https://github.com/EmbroidePy/pyembroidery/blob/main/pyembroidery/DstWriter.py)
- Fields are ASCII `XX:value` terminated with carriage return (0x0D), written in this order and width: `LA:%-16s` (label/design name, 16 chars left-justified, space padded), `ST:%7d` (stitch count, 7 digits), `CO:%3d` (colour-change count, 3 digits), `+X:%5d`, `-X:%5d`, `+Y:%5d`, `-Y:%5d` (extents from origin in 0.1 mm, 5 digits each), `AX:+%5d`, `AY:+%5d` (signed position of the last stitch relative to the start), `MX:+%5d`, `MY:+%5d` (written as 0; used for multi-volume designs), `PD:%6s` (written as `******`). After the fields a 0x1A byte is written and the rest of the 512 bytes is filled with spaces (0x20). — [pyembroidery DstWriter.py](https://github.com/EmbroidePy/pyembroidery/blob/main/pyembroidery/DstWriter.py)
- pyembroidery's `CO` value is `pattern.count_color_changes()` (number of colour changes, not number of colours) and `ST` is `pattern.count_stitches()`. — [pyembroidery DstWriter.py](https://github.com/EmbroidePy/pyembroidery/blob/main/pyembroidery/DstWriter.py)
- An optional non-standard "extended" header (`settings={"version": "extended"}`) appends `AU:` (author), `CP:` (copyright) and one `TC:<hex colour>,<description>,<catalog number>` line per thread inside the 512-byte header; the reader parses `LA`, `AU`, `CP`, `TC` and stores any other 2-letter prefix as metadata. — [pyembroidery DstWriter.py](https://github.com/EmbroidePy/pyembroidery/blob/main/pyembroidery/DstWriter.py); [pyembroidery DstReader.py](https://github.com/EmbroidePy/pyembroidery/blob/main/pyembroidery/DstReader.py)

**3-byte stitch record (bit numbering: bit 0 = LSB). Verified against both encoder and decoder in pyembroidery.**

| Bit | Byte 0 | Byte 1 | Byte 2 |
|---|---|---|---|
| 7 | y +1 | y +3 | **jump flag** |
| 6 | y −1 | y −3 | **colour-change / stop flag** |
| 5 | y +9 | y +27 | y +81 |
| 4 | y −9 | y −27 | y −81 |
| 3 | x −9 | x −27 | x −81 |
| 2 | x +9 | x +27 | x +81 |
| 1 | x −1 | x −3 | always 1 |
| 0 | x +1 | x +3 | always 1 |

- Source for the table: `decode_dx`/`decode_dy` in the reader and `encode_record` in the writer. In the file, +Y is "up"; pyembroidery flips Y on read and write because its internal model is +Y down. — [pyembroidery DstReader.py](https://github.com/EmbroidePy/pyembroidery/blob/main/pyembroidery/DstReader.py); [pyembroidery DstWriter.py](https://github.com/EmbroidePy/pyembroidery/blob/main/pyembroidery/DstWriter.py); [pyembroidery README (coordinate system)](https://github.com/EmbroidePy/pyembroidery)
- Maximum displacement per record is 121 units per axis (1+3+9+27+81): `MAX_JUMP_DISTANCE = 121`, `MAX_STITCH_DISTANCE = 121`; the writer raises `ValueError` if a delta cannot be reduced to zero. The README states "DST files support a maximum stitch length of 12.1mm, and this is set automatically." — [pyembroidery DstWriter.py](https://github.com/EmbroidePy/pyembroidery/blob/main/pyembroidery/DstWriter.py); [pyembroidery README](https://github.com/EmbroidePy/pyembroidery)
- Control encodings of byte 2: normal stitch = `xx xxxx 11` with bits 7,6 clear (0x03 base); jump = bit 7 set (0x83 base); colour change and STOP are the **same code**, `0b11000011` (0xC3); END = `0b11110011` (0xF3); sequin-mode toggle = `0b01000011` (0x43). The reader tests in the order END (mask 0xF3) → colour change (0xC3) → sequin mode (0x43) → jump (0x83) → stitch. — [pyembroidery DstWriter.py](https://github.com/EmbroidePy/pyembroidery/blob/main/pyembroidery/DstWriter.py); [pyembroidery DstReader.py](https://github.com/EmbroidePy/pyembroidery/blob/main/pyembroidery/DstReader.py)
- Sequins: after a sequin-mode toggle (0x43), jump records are interpreted as "sequin eject" until the mode is toggled off; pyembroidery notes DST is the only format it supports that fully encodes sequins, and the sequin is ejected at the destination of the dx,dy move. — [pyembroidery DstReader.py](https://github.com/EmbroidePy/pyembroidery/blob/main/pyembroidery/DstReader.py); [pyembroidery README](https://github.com/EmbroidePy/pyembroidery)

**Trims**
- DST has no trim record. pyembroidery writes a TRIM as `trim_at` (default 3) consecutive small jump records that net to zero displacement (e.g. +2,+2 / −4,−4 / +2,+2 units); on reading it calls `interpolate_trims(count_max=3, …)` so that 3 consecutive jumps are interpreted as a trim. Both sides are configurable (`trim_at`, `trim_distance`, `clipping`). — [pyembroidery DstWriter.py](https://github.com/EmbroidePy/pyembroidery/blob/main/pyembroidery/DstWriter.py); [pyembroidery DstReader.py](https://github.com/EmbroidePy/pyembroidery/blob/main/pyembroidery/DstReader.py)
- Brother PR-series manual (snippet): with Tajima .dst data the machine converts a run of jump codes to a trim when the count reaches a user setting; "if 3 is specified, sequential 3 jump codes will be converted to the trim code" while 2 sequential jumps are sewn as a feed; valid range 1–8; factory setting ON with "3" on the PR-620; the value should match the one used when the file was created, otherwise "unexpected trim or no trimming at trim expected point will happen". — [Brother PR-620 manual p.166 (snippet)](https://www.manualslib.com/manual/22136/Brother-Pr-620.html?page=166)
- Melco DesignShop (snippet): default is 2 jumps to make the machine trim. — [Melco: Adjusting Jump Stitches for Trim](https://melco.zendesk.com/hc/en-us/articles/11964093610765-Adjusting-Jump-Stitches-for-Trim)
- Janome MB-4 (snippet): machine trims the jump thread automatically after the specified number of jump stitches. — [Janome MB-4 manual p.71 (snippet)](https://www.manualslib.com/manual/79033/Janome-Mb-4.html?page=71)
- Wilcom help (snippet): if the number of jumps for trim is changed on the machine, change the number of jumps in the software too. — [Wilcom EmbroideryStudio: Trim functions (snippet)](https://docs.wilcom.com/embroiderystudio/27/en/OnlineHelp/Setup/machines/machines-4.htm)

**Colours**
- DST carries no colour information: "In some cases like .dst files, no colors exists so this will simply be ignored (except if extended headers are requested…)"; a COLOR_CHANGE read from DST is "unknown thread, unknown needle". — [pyembroidery README](https://github.com/EmbroidePy/pyembroidery)
- Korean reference (snippet): "DST 파일에는 색상이 들어 있지 않고, 벡터도 포함되지 않습니다" (DST contains neither colours nor vectors). — [filext.com (ko) DST](https://filext.com/ko/pail-hwagjangja/DST)
- Sidecar colour files that pyembroidery reads and writes "as helpers for formats without colors": `.col`, `.edr`, `.inf`. Layouts as implemented: `.col` = text, first line thread count then `index,R,G,B` per line (CRLF); `.edr` = 4 bytes per thread (R,G,B,0); `.inf` = big-endian binary with header ints (1, 8, length, thread count) then per-thread record: length, index, R, G, B, needle number, NUL-terminated description, NUL-terminated chart name. — [pyembroidery README (Related formats)](https://github.com/EmbroidePy/pyembroidery); [ColWriter.py](https://github.com/EmbroidePy/pyembroidery/blob/main/pyembroidery/ColWriter.py); [EdrWriter.py](https://github.com/EmbroidePy/pyembroidery/blob/main/pyembroidery/EdrWriter.py); [InfWriter.py](https://github.com/EmbroidePy/pyembroidery/blob/main/pyembroidery/InfWriter.py)

### Inferences
- Summing the fixed fields gives 124 bytes (LA 20, ST 11, CO 7, four extent fields 9 each, AX/AY/MX/MY 10 each, PD 10) + 0x1A = 125 bytes; the remaining 387 bytes are spaces. The field widths imply hard ceilings in a strictly conforming header: 16-character name, 9,999,999 stitches, 999 colour changes, ±9,999.9 mm extents.
- Because STOP and COLOR_CHANGE are the same byte in DST, the file alone cannot distinguish "change to next needle" from "stop for appliqué/frame-out"; that distinction lives on the machine (needle-sequence programming) or in the run sheet. A program that emits appliqué stops must document them in the worksheet.
- The record stream starts at the implicit origin (0,0) = needle start position, so "where the design starts relative to its centre" is decided entirely by the writer (e.g. leading jump records from centre to first stitch) and AX/AY tell the machine where the end lies relative to the start. A generator should deliberately choose start/end (commonly design centre) rather than leave it to chance.
- Long moves must be split into multiple jump records of ≤121 units; a naive split can accidentally create ≥3 consecutive jumps and thus an unintended trim on machines set to "3 jumps = trim" (and conversely a writer using 3 jumps will not trim on a machine set to a higher count). The jumps-to-trim number should be a user-visible export setting.
- The `extended` header with `TC:` lines is a pyembroidery/Ink/Stitch-ecosystem convention; real machines generally ignore bytes after the standard fields, but compatibility with old controllers is not guaranteed — keep it optional and default off for factory delivery.

### Gaps
- No official Tajima specification of DST was reachable; the EduTech Wiki "Embroidery format DST" page (the usual public reference) was blocked. Everything above is from the reverse-engineered pyembroidery implementation.
- *Unverified background knowledge:* many older Tajima-compatible controllers and floppy/USB emulators display or accept only 8-character (8.3) file names, so short ASCII file names are customary; the `LA` field is 16 chars but pyembroidery truncates the equivalent PEC label to 8 ([PecWriter.py](https://github.com/EmbroidePy/pyembroidery/blob/main/pyembroidery/PecWriter.py) uses `name[:8]`). I found no source for a specific machine-side stitch-count or colour-change limit other than the header field widths.
- *Unverified:* the precise semantics of `MX`/`MY` (multi-volume continuation) and `PD` (previous-design name) in Tajima's own documentation.
- Whether Korean-market machines (SWF, Tajima, Barudan units in Korean factories) are typically left at 3 jumps-to-trim was not found.

---

## 2. Other machine ("stitch"/expanded) formats and where they are used; what Korean factories ask for

### Takeaway
DST is the lingua franca of commercial multi-needle machines (Tajima natively; SWF, and "most embroidery machines" read it), while home/prosumer brands use colour-carrying containers (Brother PES/PEC, Janome JEF, Husqvarna/Pfaff VP3). For a factory-oriented tool, DST is the mandatory target; PES/JEF/VP3/EXP/U01/TBF come almost free via pystitch/pyembroidery.

### Cited Findings
- pyembroidery (and its fork pystitch) **write** `.pes, .dst, .exp, .jef, .vp3, .u01, .pec, .xxx, .tbf, .gcode` and **read** those plus `.10o, .100, .bro, .dat (barudan & sunstar), .dsb, .dsz, .emd, .exy, .fxy, .gt, .hus, .inb, .jpx, .ksm, .max, .mit, .new, .pcd, .pcm, .pcq, .pcs, .phb, .phc, .sew, .shv, .stc, .stx, .tap, .zhs, .zxy`. — [pyembroidery README](https://github.com/EmbroidePy/pyembroidery)
- The pyembroidery reader list explicitly labels `.dat` as "barudan & sunstar", i.e. SunStar (SWF) has a DAT stitch format that the library can read but not write. — [pyembroidery README](https://github.com/EmbroidePy/pyembroidery)
- Wilcom (snippet): "Wilcom EmbroideryStudio supports the following SWF Embroidery Machine file formats: SWF *.EBD", and SWF machines, "like most embroidery machines", also support Tajima *.DST. — [Wilcom: working with SWF machines (snippet)](https://wilcom.com/swf)
- Wilcom's format list (snippet) names Tajima as DST, DSB, DSZ, TBF; Barudan as U01; ZSK TC as Z01. — [Wilcom Help Center: Supported file formats (snippet)](https://help.wilcom.com/portal/en/kb/articles/supported-file-formats)
- Third-party blog (secondary, marketing): EBD is SWF's native format and DST the broadly compatible option; both transferable to SWF machines. — [HoopTalent: SWF embroidery file formats](https://www.hooptalent.com/blogs/news/swf-embroidery-file-formats-complete-guide-to-ebd-dst-machine-compatibility)
- Format limits as implemented in pyembroidery writers: Tajima TBF and Barudan U01 use `MAX_STITCH_DISTANCE = 127` (12.7 mm) and 3-byte records; TBF command bytes: 0x80 stitch, 0x90 jump, 0x40 stop, 0x86 **trim**, 0x81 needle set, 0x8F end (so TBF, unlike DST, has an explicit trim and explicit needle numbers, and pyembroidery can also write a companion `.ct0` file). — [TbfWriter.py](https://github.com/EmbroidePy/pyembroidery/blob/main/pyembroidery/TbfWriter.py)
- Barudan U01: 0x80-byte header region, records `[cmd, |dy|, |dx|]` with sign bits in the command byte (0x40 / 0x20), jump flag 0x01, and speed flags (FAST 0x02, SLOW 0x04); pyembroidery supports `FAST`/`SLOW` "for .u01 only". U01 may encode colour changes either as explicit needle sets or as STOP commands depending on the producing software. — [U01Writer.py](https://github.com/EmbroidePy/pyembroidery/blob/main/pyembroidery/U01Writer.py); [pyembroidery README](https://github.com/EmbroidePy/pyembroidery)
- Brother PES: pyembroidery writes PES version 1 (`#PES0001`) and version 6 (`#PES0060`), each also in a "truncated" variant (`"1t"`, `"6t"`); the v1 header has a hoop flag commented as "0 = 100x100, 130x180 hoop". The stitch payload is a PEC block: values in −64…63 are written as one 7-bit byte, larger values as a 12-bit two-byte form with flag bits for jump/trim; colour change is `0xFE 0xB0`; `MAX_STITCH_DISTANCE = 2047` (204.7 mm) for PEC/PES; PEC embeds 1-bit thumbnail graphics and an 8-character label. — [PesWriter.py](https://github.com/EmbroidePy/pyembroidery/blob/main/pyembroidery/PesWriter.py); [PecWriter.py](https://github.com/EmbroidePy/pyembroidery/blob/main/pyembroidery/PecWriter.py)
- Converting an object file to a stitch format loses the outline data permanently (Korean converter page, snippet, on PXF→DST). — [convert.guru (ko) PXF](https://convert.guru/ko/pxf-byeonhwangi)
- Korean market evidence (search-snippet level; exact gig URL not mapped): a Korean embroidery factory listing describes the deliverable as "펀칭 파일 즉 dst파일" sent by e-mail after the punching fee is paid, usable to continue work with another factory. — [Kmong embroidery listings, e.g.](https://kmong.com/gig/300767)
- Typical overseas digitizing-service intake: customer sends JPG/PNG/PDF/AI artwork plus required size and preferred format "(DST, PES, JEF, etc.)". — [Fiverr digitizing listing (example)](https://www.fiverr.com/arsystudio/do-embroidery-digitizing-dst)

### Inferences
- Recommended target set for a Korea-focused product: **DST (default)**, plus PES (Brother PR/home), JEF, VP3, EXP, U01, TBF via the same library; SWF `.EBD` cannot be written by any open library found — use DST for SWF machines.
- TBF is worth offering for Tajima shops because it carries explicit trims and needle numbers (removing the jumps-to-trim ambiguity of DST), but the open writer is reverse-engineered and should be validated on a real machine.
- "펀칭 파일" in Korean trade usage effectively means the DST; any colour information must travel separately (작업지시서/run sheet).

### Gaps
- No Korean primary source (manufacturer manual or factory spec sheet) was found listing which formats SunStar/SWF controllers read (DST, DSB, SST, EBD, DAT …). The SunStar manual should be checked directly; `wilcom.com/swf` was not fetchable.
- *Unverified background knowledge:* DSB (Barudan) and DSZ (ZSK) reuse the DST-style 512-byte header with different stitch encodings; Melco EXP is a headerless stream of signed-byte dx,dy pairs with 0x80 escape codes and ±12.7 mm range; JEF embeds a Janome thread-index list and a hoop code; VP3 (Husqvarna/Pfaff) embeds RGB colours and thread names; PES embeds a PEC palette index (≈64 Brother colours) and, from v5/6, RGB thread data; Brother PR hoop maxima (e.g. 200×300 / 200×360 mm), Happy `.TAP`, ZSK `.Z??`, Bernina `.ART` (proprietary object format), Ricoma (reads DST) — none of these could be sourced in this session.
- No source found quantifying which formats Korean embroidery factories request; the DST evidence is anecdotal (marketplace listings).

---

## 3. Outline/object (editable) formats vs stitch formats; can an open tool write EMB/PXF; interchange with human punchers

### Takeaway
Professional masters are object files (Wilcom EMB, Pulse PXF, etc.) that store outlines + stitch parameters + colours, and stitch files are one-way exports. No open-source library was found that writes EMB/PXF/EOF; the realistic "editable hand-off" to a human puncher is clean vector artwork (EPS/AI/SVG/CDR) that Wilcom imports and converts to embroidery objects, plus (for open-source users) Ink/Stitch SVG.

### Cited Findings
- Wilcom (snippet): "EmbroideryStudio uses its own native EMB embroidery file format which combines the advantages of design files and machine files" — outlines, stitches, thread colours and other data are stored together; outlines allow object-based scaling/editing while stitch data preserves manual stitch edits. Design files contain "digitized shapes and lines, selected stitch types and stitch values and effects"; machine files "generally contain stitches and machine functions and are only suited to specific embroidery machines". Other formats are converted internally to EMB on open. — [Wilcom EmbroideryStudio help: file formats (snippet)](https://docs.wilcom.com/embroiderystudio/27/en/OnlineHelp/Management/formats/formats-5.htm)
- pyembroidery/pystitch format lists contain no EMB, PXF, POF, EOF, ART or JAN writer (EMB/PXF are absent even from the read list; only `.emd` (Elna) appears). — [pyembroidery README](https://github.com/EmbroidePy/pyembroidery)
- Wilcom vector import (snippet): EmbroideryStudio's Import Graphic dialog lists "BMP, PNG, EPS, etc."; "for native CDR and other vector file types, use the CorelDRAW Graphics Suite import function"; on EPS import the user is prompted to import text as text or as curves; vector graphics can then be converted to embroidery objects "using a variety of input methods or with the Auto-Digitizing tools". — [Wilcom help: Import vector graphics (snippet)](https://docs.wilcom.com/embroiderystudio/27/en/OnlineHelp/Automatic/vectors/vectors-7.htm)
- Wilcom marketing (snippet): the bundled CorelDRAW integration works with "AI, EPS, PDF, SVG, and more"; CorelDRAW features require a paid EmbroideryStudio licence. — [Wilcom: CorelDRAW for embroidery digitizing (snippet)](https://wilcom.com/coreldraw-for-embroidery-digitizing)
- Wilcom's TrueSizer/web tooling can save EMB in the current or earlier EMB versions, and converts to machine formats such as DST and PES (snippet). — [Wilcom Help Center: Supported file formats (snippet)](https://help.wilcom.com/portal/en/kb/articles/supported-file-formats)
- Ink/Stitch's master file is an Inkscape SVG; its exporter converts the stitch plan to a `pystitch.EmbPattern` and writes machine formats, taking the design origin from an "origin" command in the SVG or, by default, the bounding-box centre, and jumping to a "stop_position" command point before each STOP. — [inkstitch lib/output.py](https://github.com/inkstitch/inkstitch/blob/main/lib/output.py)
- pyembroidery offers lossless CSV and JSON dumps of stitch data (stitch-level, not object-level). — [pyembroidery README](https://github.com/EmbroidePy/pyembroidery)

### Inferences
- EMB/PXF should be treated as closed, proprietary formats: a program cannot hand a Wilcom user a native object file. If Wilcom opens the program's DST, it has to reconstruct objects from stitches (stitch-processing), which pros generally regard as inferior to re-digitizing from outlines; therefore the **vector artwork (.ai/EPS/SVG) is the "editable" deliverable for a human puncher**, and the DST is the "ready-to-run" deliverable.
- The program should keep its own object-based master (e.g. JSON or SVG with per-object stitch type, angle, density, underlay, pull-comp, sequence, trims) and regenerate stitch files from it — mirroring the pro workflow of EMB master → DST export. Emitting Ink/Stitch-attributed SVG as an additional export gives an open, object-level editable file.
- For hand-off into Wilcom, EPS is the one vector format confirmed in Wilcom's own import dialog; AI/SVG/PDF/CDR go through the CorelDRAW bridge (paid tiers). Shipping EPS alongside AI is cheap insurance.

### Gaps
- No source confirming whether EMB, PXF/POF or Embird EOF have any public documentation or third-party reverse-engineered writer; my searches found none, and the absence from pyembroidery/libembroidery lists is indirect evidence only.
- Ink/Stitch's SVG attribute namespace/parameter list (for writing Ink/Stitch-compatible SVG programmatically) could not be fetched (`inkstitch.org` blocked).
- Whether Brother PES "object data" (PE-Design sections of PES) can be written by any open tool: pyembroidery writes PES v1/v6 with stitch-block (CSewSeg) data only per its writer; no evidence of object-level PES writing. — basis: [PesWriter.py](https://github.com/EmbroidePy/pyembroidery/blob/main/pyembroidery/PesWriter.py)
- The Wilcom "conversion grade A/B/C/D" classification of how much object info a format carries was searched for but not found.

---

## 4. Machine behaviours the file must respect

### Takeaway
The file must be written for the target format's maximum record length (12.1 mm DST, 12.7 mm TBF/U01), with long moves split into jumps, trims expressed the way that format/machine expects (jump-run for DST, explicit code for TBF/PEC), tie-in/tie-off stitches around trims, colour changes mapped to needle sequence by the operator, and an explicit decision about origin/centering and end position.

### Cited Findings
- Per-format maxima in pyembroidery writers: DST 121 units (12.1 mm); TBF and U01 127 units (12.7 mm); PEC/PES 2047 units. The encoder applies these automatically ("max_stitch, max_jump, full_jump, round, needle_count, thread_change_command, and sequin_contingency properties are appended by default depending on the format being written"). — [DstWriter.py](https://github.com/EmbroidePy/pyembroidery/blob/main/pyembroidery/DstWriter.py); [TbfWriter.py](https://github.com/EmbroidePy/pyembroidery/blob/main/pyembroidery/TbfWriter.py); [PecWriter.py](https://github.com/EmbroidePy/pyembroidery/blob/main/pyembroidery/PecWriter.py); [pyembroidery README](https://github.com/EmbroidePy/pyembroidery)
- Encoder defaults (must be overridden for production quality): `tie_on` = NONE, `tie_off` = NONE (optional `CONTINGENCY_TIE_ON_THREE_SMALL` / `TIE_OFF_THREE_SMALL`), `explicit_trim` = False ("Setting this to True will include a trim if we are going to perform a thread-change action"), `long_stitch_contingency` = `CONTINGENCY_LONG_STITCH_JUMP_NEEDLE` (over-long stitches are bridged with jumps; alternative `SEW_TO` subdivides into stitches), default `needle_count` 5 for needle-set formats. — [EmbEncoder.py](https://github.com/EmbroidePy/pyembroidery/blob/main/pyembroidery/EmbEncoder.py); [pyembroidery README](https://github.com/EmbroidePy/pyembroidery)
- Ink/Stitch's production exporter sets `"full_jump": True` ("forces a jump at the start of the design and after each trim, even if we're close enough not to need one"), translates by `-origin`, and scales px→0.1 mm; origin defaults to the bounding-box centre. — [inkstitch lib/output.py](https://github.com/inkstitch/inkstitch/blob/main/lib/output.py)
- Jumps-to-trim is a machine-side setting for DST (Brother PR: 1–8, default 3; Melco DesignShop default 2; Janome MB-4 configurable), and software and machine must match. — [Brother PR-620 manual (snippet)](https://www.manualslib.com/manual/22136/Brother-Pr-620.html?page=166); [Melco support](https://melco.zendesk.com/hc/en-us/articles/11964093610765-Adjusting-Jump-Stitches-for-Trim); [Janome MB-4 manual (snippet)](https://www.manualslib.com/manual/79033/Janome-Mb-4.html?page=71); [Wilcom trim functions (snippet)](https://docs.wilcom.com/embroiderystudio/27/en/OnlineHelp/Setup/machines/machines-4.htm)
- Colour change vs needle: pyembroidery models thread changes as `COLOR_CHANGE` (next thread), `NEEDLE_SET` (explicit needle, used by U01/TBF-type formats), or `STOP`; U01 producers differ on whether they emit needle sets or STOPs. Its command word can carry thread and needle indices (`0bnnnnnnnn tttttttt cccccccc`). — [pyembroidery README](https://github.com/EmbroidePy/pyembroidery); [EmbConstant.py](https://github.com/EmbroidePy/pyembroidery/blob/main/pyembroidery/EmbConstant.py)
- Special functions available in the open model: `SEQUIN_MODE`, `SEQUIN_EJECT` (DST), `SLOW`/`FAST` (U01), a middle-level `FRAME_EJECT` command constant, `STOP`. — [EmbConstant.py](https://github.com/EmbroidePy/pyembroidery/blob/main/pyembroidery/EmbConstant.py)

### Inferences
- Minimum set of export options a pro-grade writer needs: target format, jumps-per-trim (DST), max stitch length (≤ format max; usually set lower by the digitizing layer), tie-in/tie-off on/off, start/end point policy (centre / first stitch / return to origin), and optional leading/trailing jump to origin.
- In DST, a colour stop only tells the machine "advance to the next programmed needle"; the needle↔thread mapping is entered at the machine from the run sheet. Hence the colour-sequence worksheet is not optional for DST deliveries.
- Hoop/field limits are not encoded in DST (only ±X/±Y extents in the header); the generator should validate extents against a user-chosen hoop/field table and warn, rather than rely on the format. PES v1 does carry a hoop flag (see §2).

### Gaps
- Could not fetch Wilcom's "Stitch & jump length settings" page ([URL](https://docs.wilcom.com/embroiderystudio/27/en/OnlineHelp/Setup/machines/machines-3.htm)) for per-machine max/min stitch and auto-jump values, nor any Tajima/SWF/Barudan manual for field sizes, "return to origin", frame-out, speed-change or auto-trim parameters. These remain unsourced.
- *Unverified background knowledge:* machines commonly ignore or skip stitches shorter than ~0.3–0.5 mm, borer/boring, appliqué frame-out and chenille/cording functions use format-specific codes; none verified here.

---

## 5. Open-source libraries (embroidery I/O, generators, preview rendering) and licences

### Takeaway
The practical foundation is **pystitch** (MIT; actively maintained 2025–2026 fork of pyembroidery by the Ink/Stitch team) or the original **pyembroidery** (MIT; last PyPI release March 2024). Ink/Stitch (GPL-3.0) is the only mature open digitizing engine but its licence constrains closed-source embedding; libembroidery (zlib) is still alpha.

### Cited Findings
| Library | Language | Licence | Status as of Dec 2026 | Notes | Source |
|---|---|---|---|---|---|
| pyembroidery (EmbroidePy) | Python | MIT | Latest PyPI release 1.5.1 (2024-03-27); 1.5.0 (2023-11-06); repo shows 392 commits, no GitHub Releases | Writes 10 embroidery formats, reads 40; plus .col/.edr/.inf/.pmv, CSV/JSON, PNG/SVG/TXT writers | [PyPI](https://pypi.org/project/pyembroidery/); [GitHub](https://github.com/EmbroidePy/pyembroidery) |
| pystitch (inkstitch/pystitch) | Python ≥3.9 | MIT (PyPI `license_expression`; LICENSE file "MIT License") | 1.0.0 (2025-07-26), 1.0.1 (2026-06-19); "updated fork of the original pyembroidery" | Same API/format set; used by Ink/Stitch | [PyPI](https://pypi.org/project/pystitch/) |
| Ink/Stitch | Python, Inkscape extension | GPL-3.0 ("GNU GPL version 3.0 or later" in source headers) | Very active: 3,930 commits; development builds published 17–21 Dec; depends on `pystitch`, shapely, networkx, numpy, inkex, wxPython, flask, jinja2, fonttools, trimesh | Object-based SVG → stitch plan → pystitch export | [GitHub](https://github.com/inkstitch/inkstitch); [releases](https://github.com/inkstitch/inkstitch/releases); [requirements.txt](https://github.com/inkstitch/inkstitch/blob/main/requirements.txt); [lib/output.py](https://github.com/inkstitch/inkstitch/blob/main/lib/output.py) |
| libembroidery (Embroidermodder) | C | zlib | "v1.0-alpha … Under construction, please wait for v1.0 release"; README reports 61 of 138 tests passing (44.2%); copyright 2018–2026 | Claims "over 45" embroidery formats; no per-format stability table | [GitHub](https://github.com/Embroidermodder/libembroidery) |
| PEmbroider | Java (Processing) | Dual GPLv3 **and** Anti-Capitalist Software License 1.4 — "expressly forbidden" to use to profiteer | Copyright 2020 CMU STUDIO for Creative Inquiry | Generates .DST, .EXP, .JEF, .PEC, .PES, .VP3, .XXX using file writers adapted from EmbroidePy's MIT-licensed Java **EmbroideryIO** | [GitHub](https://github.com/CreativeInquiry/PEmbroider) |
| EmbroideryIO (EmbroidePy) | Java | MIT (per PEmbroider README) | not checked | Java sibling of pyembroidery | [PEmbroider README](https://github.com/CreativeInquiry/PEmbroider) |
| TurtleStitch | JavaScript (Snap!-based web app) | see Gaps | — | Exports Melco/EXP and Tajima/DST and SVG | [GitHub](https://github.com/backface/turtlestitch) |
| p5.embroider | JavaScript (p5.js) | LGPL-2.1-or-later (npm metadata) | npm 0.3.3 | Exports DST and G-code; PES export function contributed separately | [npm](https://www.npmjs.com/package/p5.embroider) |
| rustitch | Rust | MIT (per search summary of crate metadata) | 0.2.2, updated 2026-04-03 | "PES embroidery file parser and thumbnail renderer"; parses PES, DST, EXP, JEF, VP3; schematic thumbnails; no writer seen | [docs.rs](https://docs.rs/crate/rustitch/latest) |
| embroidery_tools | Rust | not verified | 0.2.0 | Writes PEC and PES (v1, v6) only | [docs.rs](https://docs.rs/crate/embroidery_tools/0.2.0) |

- pyembroidery data model: `EmbPattern` with `stitches` (list of `[x, y, command]`, units 1/10 mm, +Y down), `threadlist` (EmbThread objects: colour, description, catalog number, chart …) and `extras` (metadata). Low-level commands: `STITCH=0, JUMP=1, TRIM=2, STOP=3, END=4, COLOR_CHANGE=5, SEQUIN_MODE=6, SEQUIN_EJECT=7, NEEDLE_SET=9, SLOW=0xB, FAST=0xC`; middle-level commands resolved by the encoder: `SEW_TO`, `NEEDLE_AT`, `STITCH_BREAK`, `SEQUENCE_BREAK` ("inserts a trim and jumps to the next stitch"), `COLOR_BREAK`, `TIE_ON`, `TIE_OFF`, `FRAME_EJECT`, matrix transforms. — [pyembroidery README](https://github.com/EmbroidePy/pyembroidery); [EmbConstant.py](https://github.com/EmbroidePy/pyembroidery/blob/main/pyembroidery/EmbConstant.py)
- Writer settings dict keys: `max_stitch, max_jump, full_jump, round, needle_count, thread_change_command, long_stitch_contingency, sequin_contingency, tie_on, tie_off, explicit_trim, writes_speeds, translate, scale, rotate, encode`; per-format `version` (e.g. DST `"extended"`, PES `6`, `6t`). — [pyembroidery README](https://github.com/EmbroidePy/pyembroidery)
- pyembroidery includes a PNG writer and SVG writer for stitch previews (line rendering). — [pyembroidery README](https://github.com/EmbroidePy/pyembroidery)
- Ink/Stitch maps its stitch plan to pystitch commands `JUMP, TRIM, COLOR_CHANGE, STOP, NEEDLE_AT`, adds one thread per colour block, and passes the SVG file name as the DST header title. — [inkstitch lib/output.py](https://github.com/inkstitch/inkstitch/blob/main/lib/output.py)

### Inferences
- Licence implications for a commercial product: MIT (pyembroidery/pystitch/EmbroideryIO/rustitch) and zlib (libembroidery) allow closed-source commercial use with attribution. GPL-3.0 (Ink/Stitch) requires any derivative/combined work that is distributed to be GPL; reusing Ink/Stitch's fill/satin algorithms inside a proprietary binary is not permissible, though running unmodified Ink/Stitch as a separate process on a server (SaaS, no distribution) is a commonly used pattern — this needs legal review. PEmbroider's additional ACSL explicitly bars commercial profiteering; avoid. p5.embroider (LGPL) can be linked dynamically with conditions.
- Recommended toolchain core: Python + **pystitch** for all stitch-file I/O (pin version; fall back to pyembroidery API-compatibly), own stitch-generation engine (or GPL-isolated Ink/Stitch service), Shapely/NetworkX-style geometry stack (as Ink/Stitch itself uses).
- No open library was found that produces a photo-realistic thread render out of the box; pyembroidery's PNG and rustitch's thumbnails are schematic. A realistic preview (thread shading, twist texture, fabric background) would have to be built (or borrowed conceptually from Ink/Stitch's realistic stitch-plan preview).

### Gaps
- Latest *tagged* Ink/Stitch release number/date could not be confirmed (the releases page listing was dominated by development builds; the GitHub API and inkstitch.org were blocked). The year of the "17–21 Dec" dev builds is presumed 2026 from page context.
- TurtleStitch's licence text was not retrieved (README only confirms it is based on Snap!; *unverified*: Snap! is AGPL-3.0, which would make TurtleStitch AGPL).
- Embroidermodder 2 (GUI) status, and any C#/Go/Swift embroidery libraries, were not researched for lack of tool budget; none surfaced in searches.
- Could not confirm from a primary page whether Ink/Stitch's realistic preview / PDF print-out code is separable; it is GPL in any case.

---

## 6. Adobe Illustrator .ai: what it is, and feasible ways to write one programmatically

### Takeaway
A modern .ai is a PDF wrapper (the part other apps read) plus Illustrator's proprietary private data (the part Illustrator itself reads for layers, swatches, live text etc.); there is no open writer for the private part. The only way to get a *true* native .ai is to drive Illustrator itself (scripting / Adobe's hosted Illustrator API); the pragmatic alternatives are a vector PDF (optionally named .ai), SVG or EPS, which Illustrator opens as editable paths but without native layer/swatch fidelity guarantees.

### Cited Findings
- File signature per the UK National Archives' PRONOM registry: `%PDF-1.` (3/4, later 1.5 from Illustrator 13), then an `AIPrivateData` marker followed by `%!PS-Adobe-3.0` and `%AI5_FileFormat` version marker — i.e. a PDF containing a private PostScript-like Illustrator stream. — [PRONOM fmt/559](https://www.nationalarchives.gov.uk/PRONOM/fmt/559); [PRONOM fmt/558](https://pronom.nationalarchives.gov.uk/fmt/558)
- Adobe: AI is a proprietary format; "you'll need to use Illustrator to create, edit, and save an AI file"; AI files must be saved with "Create PDF-compatible file" on to be opened in other applications, and other apps "will only be able to open the PDF part". Before Illustrator 9 the format was PostScript-based. — [Adobe: AI files](https://www.adobe.com/creativecloud/file-types/image/vector/ai-file.html)
- Illustrator reads its own layers from the Illustrator (private) part of the file; PDF "layers" are Optional Content Groups, and users report that PDFs from other producers (AutoCAD, Archicad) open in Illustrator without their layer structure; a PDF saved without "Preserve Illustrator Editing Capabilities" loses layers and other Illustrator features on reopening. — [Adobe Community: Illustrator flattens existing layers when opening PDF](https://community.adobe.com/questions-652/illustrator-flattens-existing-layers-when-opened-pdf-811921); [Adobe Community: importing files maintaining layer information](https://community.adobe.com/questions-652/importing-files-into-illustrator-maintaining-layer-information-767452)
- Inkscape cannot export .ai: "Inkscape can't export into Adobe's proprietary file format. That's why I suggest to Save as… → PDF"; when Inkscape opens a (v9+) .ai it simply calls its PDF importer; pre-9 PostScript .ai files may need renaming to .eps + Ghostscript. — [Inkscape forum](https://inkscape.org/forums/questions/canva-to-ai); [Inkscape wiki: Inkscape for Adobe Illustrator users](https://wiki.inkscape.org/wiki/Inkscape_for_Adobe_Illustrator_users); [Logos by Nick](https://logosbynick.com/open-save-ai-files-inkscape/)
- Inkscape's PDF export uses the Cairo backend. — [Inkscape wiki: Current PDF support](https://wiki.inkscape.org/wiki/Current_PDF_Support)
- Adobe community guidance on generating AI without Illustrator: generate a simple PDF from scratch with a scripting language; Adobe staff state there is no "Illustrator server"; Adobe's Firefly Services **Illustrator API** offers hosted operations including rendition, data merge and *custom script*. — [Adobe Community: how to programmatically create and manipulate AI files](https://community.adobe.com/questions-652/how-to-start-programmatically-create-and-manipulate-ai-files-822139); [Adobe Firefly Services: Illustrator API](https://developer.adobe.com/firefly-services/docs/illustrator)
- Third-party SDKs such as Aspose.PSD read/convert AI to raster/PSD rather than author it, and only for certain versions. — [Aspose: AI format](https://docs.aspose.com/psd/net/ai-adobe-illustrator-format)
- Market practice in Korea (search-snippet level; exact listing URL not mapped): some Korean design sellers explicitly deliver "일러스트레이터에서 열어 고치실 수 있는 벡터 PDF와 SVG" instead of an .ai original; another states that for badges, metal key-rings and embroidery "AI 파일이 있어야 제작이 가능합니다"; print hand-off guidance stresses 글자 아웃라인 처리 (outlined text) so files open identically without fonts. — [Kmong listings (examples)](https://kmong.com/gig/839530); [Adobe Community (ko): 실무 납품 파일](https://community.adobe.com/질문-372/ai로-만든-시안을-클라이언트-실무-납품-파일로-변환하는-방법-1560590)

### Inferences
Ranked practical routes for the product:
1. **True native .ai (highest fidelity):** generate SVG/PDF, then automate Illustrator (desktop ExtendScript/UXP script on a licensed Win/Mac machine, or Adobe's hosted Illustrator API "custom script") to open it, create layers/swatches, and `saveAs` AI with PDF compatibility. Requires Adobe licensing and is not purely server-side open source.
2. **PDF-with-.ai-extension:** write a clean vector PDF (Cairo/pycairo, ReportLab, PyMuPDF, pdf-lib) and name it `.ai`. Because Illustrator's own PDF-compatible AI files are PDFs and third-party apps read only that part, such a file opens in Illustrator as editable paths; but expect: no Illustrator layers (everything in one layer, possibly wrapped in clipping groups), no artboard metadata beyond page box, text only if outlined. Spot/named colours would need PDF `Separation` colour spaces, which ReportLab supports and Cairo does not natively — to be tested.
3. **SVG (and EPS) as companion deliverables:** Illustrator opens both; SVG preserves groups/ids and is the most transparent to generate; EPS is the format Wilcom's own import dialog lists (see §3).
- In Korean trade usage "AI 파일 주세요" functionally means "editable vector artwork that opens in Illustrator, with text converted to outlines", not specifically a byte-native AI; a PDF-compatible/vector file satisfying that will usually be accepted, but a legacy-version save (CS-era) request can only be honoured exactly via route 1.

### Gaps
- I found no authoritative test or documentation confirming exactly how current Illustrator versions treat a third-party PDF renamed `.ai` (does it open silently? are OCG layers mapped to layers? are Separation colours added as spot swatches?). Community threads suggest layers are *not* preserved; spot-colour behaviour is unverified. **This must be tested empirically** with the chosen PDF library.
- *Unverified background knowledge:* (a) the legacy PostScript-based AI format (AI 3–8) was publicly documented by Adobe ("Adobe Illustrator File Format Specification", AI7, 1998) and includes layer (`%AI5_BeginLayer`) and custom/spot colour operators, so writing a legacy AI8/EPS-style file that Illustrator opens with real layers and named colours is a known technique; (b) Illustrator scripting exposes `IllustratorSaveOptions` (`compatibility`, `pdfCompatible`, …) and can open SVG/PDF and save AI in older-version compatibility; (c) Illustrator maps SVG top-level groups/ids to named groups (and Illustrator-authored SVG layer ids back to layers). None of these could be sourced in this session; the legacy-AI route in particular is worth a dedicated verification spike because it is the only fully offline path to real layers + spot swatches.
- No Korean source was found that specifies the exact AI requirements of embroidery/printing shops (Illustrator version such as CS-era compatibility, CMYK/Pantone conventions); only general "outlined text / vector" guidance was found.
- Ghostscript, svglib, pdf-lib, PyMuPDF capabilities and licences were not individually researched (*unverified*: Ghostscript and PyMuPDF are AGPL/commercial dual-licensed, Cairo is LGPL/MPL, ReportLab open-source edition is BSD, pdf-lib is MIT — verify before adoption).

---

## 7. Related vector formats and colour/thread definitions in the embroidery workflow

### Takeaway
EPS is the vector format Wilcom's own importer confirms; CDR/AI/SVG/PDF flow through CorelDRAW (bundled with higher Wilcom tiers). Thread colours are exchanged as small sidecar palettes (.inf/.edr/.col) or inside colour-capable formats, with catalogue numbers from thread charts.

### Cited Findings
- Wilcom Import Graphic supports EPS directly; native CDR "and other vector file types" via CorelDRAW Graphics mode; marketing lists AI, EPS, PDF, SVG for the CorelDRAW integration. — [Wilcom help: Import vector graphics (snippet)](https://docs.wilcom.com/embroiderystudio/27/en/OnlineHelp/Automatic/vectors/vectors-7.htm); [Wilcom CorelDRAW page (snippet)](https://wilcom.com/coreldraw-for-embroidery-digitizing)
- pyembroidery thread objects carry hex colour, description, catalog number and chart name (seen in the DST `TC:` line and the .inf writer), allowing brand/catalogue codes to be carried into PES/JEF/VP3 and sidecars. — [DstWriter.py](https://github.com/EmbroidePy/pyembroidery/blob/main/pyembroidery/DstWriter.py); [InfWriter.py](https://github.com/EmbroidePy/pyembroidery/blob/main/pyembroidery/InfWriter.py)
- Ink/Stitch depends on `colormath2` (colour-difference maths), indicating nearest-thread matching by colour distance in its palette handling. — [inkstitch requirements.txt](https://github.com/inkstitch/inkstitch/blob/main/requirements.txt)
- Inkscape imports modern AI via its PDF importer and exports PDF via Cairo; it does not write AI. — [Inkscape wiki](https://wiki.inkscape.org/wiki/Inkscape_for_Adobe_Illustrator_users); [Inkscape wiki: PDF support](https://wiki.inkscape.org/wiki/Current_PDF_Support)

### Inferences
- A sensible vector deliverable bundle is `.ai` (PDF-compatible) + `.svg` + `.eps`/`.pdf`, all generated from one internal path model, with colours limited to the thread palette so that vector colours correspond 1:1 with needle/colour stops.
- Pantone→thread mapping tables are vendor data (Madeira, Isacord, Robison-Anton, and for Korea likely local polyester/rayon thread brands); the program needs an internal thread-chart database (RGB/Lab + catalogue code) and should match by ΔE, printing the catalogue code on the run sheet.

### Gaps
- No sources were retrieved on thread-chart file formats (e.g. Ink/Stitch GIMP-palette `.gpl` thread palettes, Wilcom thread chart files, Embird), on licensing of Pantone data, or on DXF usage. *Unverified background knowledge:* Ink/Stitch ships manufacturer palettes as `.gpl` files; Pantone libraries are licensed and cannot be freely embedded.

---

## 8. Sidecar deliverables that accompany a punch file

### Takeaway
Because DST carries no colours, a professional delivery is a bundle: the stitch file(s), a colour-sequence/production worksheet, and a preview image; open tooling can already emit colour sidecars (.inf/.edr/.col), stitch previews (PNG/SVG) and lossless stitch dumps (CSV/JSON).

### Cited Findings
- pyembroidery/pystitch writes colour sidecars `.col`, `.edr`, `.inf` (described as helpers "for formats without colors"), preview `.png` and `.svg`, and `.txt`, `.csv`, `.json` dumps. — [pyembroidery README](https://github.com/EmbroidePy/pyembroidery)
- The DST header itself gives the numbers a worksheet needs: stitch count (ST), colour changes (CO), extents (+X/−X/+Y/−Y in 0.1 mm → design size), end offset (AX/AY). — [DstWriter.py](https://github.com/EmbroidePy/pyembroidery/blob/main/pyembroidery/DstWriter.py)
- Ink/Stitch bundles a web stack (flask, jinja2) in its dependencies, consistent with its HTML-based print-out/preview features. — [inkstitch requirements.txt](https://github.com/inkstitch/inkstitch/blob/main/requirements.txt)
- Digitizing marketplaces list deliverables by format (DST, PES, EMB, etc.) and intake by artwork + size + format. — [Fiverr listing example](https://www.fiverr.com/kennethhallx/do-embroidery-digitizing-into-dst-pes-emb-files-and-3d-puff-embroidery)

### Inferences
- Recommended bundle per job: `design.dst` (+ optional `.pes/.jef/.exp/.tbf`), `design.inf`/`.edr` (so Embird/Wilcom-type viewers show right colours), `design_worksheet.pdf` (작업지시서: preview image, finished size in mm, stitch count, colour-stop sequence with thread brand/code and RGB chip, number of trims, start/end position, jumps-to-trim setting used, estimated run time at a stated rpm, fabric/backing/needle notes), `design_preview.png` (realistic render), `design.ai/.svg/.eps` (vector artwork), and the program's own editable master.
- Estimated run time can be computed from stitch count ÷ machine speed plus per-trim and per-colour-change overhead; the overhead constants are machine-specific and should be configurable.

### Gaps
- No primary source was retrieved describing the exact contents of Wilcom's "Production Worksheet" or Ink/Stitch's print-out (operator vs client views); the worksheet field list above is inference/background knowledge.
- No source on Korean-specific 작업지시서 conventions for embroidery factories.

---

## 9. Summary decision table (inference, for the report writer)

### Takeaway
Choose DST as primary stitch target written with pystitch (MIT); keep an internal object-level master; deliver vectors as PDF-compatible `.ai` + SVG + EPS, with an optional Illustrator-automation step for true native AI; treat EMB/PXF as unreachable.

### Cited Findings
- All supporting facts are cited in sections 1–8 above (principal sources: [pyembroidery source/README](https://github.com/EmbroidePy/pyembroidery), [pystitch on PyPI](https://pypi.org/project/pystitch/), [Ink/Stitch repo](https://github.com/inkstitch/inkstitch), [PRONOM AI signature](https://www.nationalarchives.gov.uk/PRONOM/fmt/559), [Adobe AI file page](https://www.adobe.com/creativecloud/file-types/image/vector/ai-file.html)).

### Inferences
| Decision | Recommendation | Rationale |
|---|---|---|
| Primary punch format | Tajima DST, standard 512-byte header, 3-jump trims (configurable 1–8) | Universal; only format every factory machine reads; trim convention must match machine setting |
| Secondary formats | PES (v1/v6), JEF, VP3, EXP, U01, TBF, PEC, XXX | Free via pystitch; TBF/U01 give explicit trims/needles |
| Not writable (open source) | Wilcom EMB, Pulse PXF/POF, Embird EOF, Bernina ART, SWF EBD | No open writer found |
| Stitch I/O library | pystitch (MIT) — fallback pyembroidery 1.5.1 (MIT) | Maintained 2026; same API; commercial-friendly |
| Digitizing engine | Own engine, or Ink/Stitch isolated as GPL service | GPL-3.0 prevents proprietary linking |
| Editable hand-off to human puncher | Vector artwork (EPS + AI/PDF + SVG); optionally Ink/Stitch-compatible SVG | Wilcom imports vectors and converts to objects; no open EMB writer |
| .ai output | (a) vector PDF named .ai as baseline; (b) Illustrator scripting / Adobe Illustrator API for native AI with layers & swatches; (c) investigate legacy-AI/EPS writer | Only Illustrator writes AIPrivateData |
| Colour info with DST | Worksheet PDF + .inf/.edr sidecar (+ optional extended `TC:` header) | DST has stops only |
| Preview | Custom realistic renderer; pystitch PNG as fallback | No open realistic renderer found |

### Gaps
- Empirical validation needed on real hardware/software: (1) DST output on Tajima/SWF/Barudan controllers at the factory's jumps-to-trim setting; (2) TBF writer correctness; (3) how Illustrator (current CC and a CS-era version) opens the generated PDF-as-.ai, SVG and EPS — layers, groups, spot swatches, artboard size; (4) how Wilcom EmbroideryStudio/CorelDRAW imports the generated EPS/AI/SVG.
- Hosts that must be allowed for follow-up verification: edutechwiki.unige.ch, inkstitch.org, wilcom.com, docs.wilcom.com, help.wilcom.com, www.manualslib.com, api.github.com.
