# Stage 1: the judgment (object plan)

The judge looks at the picture and at the numbered piece map, and writes one
`object_plan.json`. It decides three things together, because none can be
decided alone: what each thing is, how the layers are divided and ordered, and
how each thing should be expressed in thread. Stage 2 turns the plan into
Ink/Stitch objects by the rulebook; the judge does not place stitches.

Inputs
- the picture
- `pieces.jpg`: every piece outlined with its id; `pieces.json`: for each id
  its colour, area mm², widest width mm, length/width, and what it touches
- the finished size in mm and, when known, the fabric

## Order of thought

0. Say what kind of picture it is, before anything else (`picture`, see Output).
   - One colour of thread (a symbol, a flash drawing, a word): a `figure`. All of it is one surface and is sewn in one
     texture. Small one-colour symbols are nearly always all tatami. Satin only when the whole figure can be drawn in
     clean plain satin: every stroke no wider than a plain satin goes (7 mm), of steady width, with smooth edges, no
     sharp corners and no small protruding details - a word, a line drawing. If one object of it is hard to sew in satin,
     the whole figure is tatami, also the objects that could have been satin by themselves. Never satin in the narrow
     places and tatami in the wide ones of one object: that is the named fault of automatic punching (stitch type
     chosen by local width, 'one treatment per surface').
   - Several colours (a mascot, a patch): an `illustration`. Colour surfaces are fills, the outline and the folds are
     satin laid on top; a large black mass (a shadow) is a fill laid first, and the outline laps onto it. Satin and
     tatami are used together by role (surface / line), never by the width of one and the same object.
   - A logo that is a symbol with lettering in one colour: name the symbol and the word as objects and say the type of
     each (the program alone takes the whole picture as one figure).
   Then say what in it is lettering (`lettering`, see Output). A letter is not a shape: whoever reads it knows how many
   strokes it has, which one runs through and which one stops, and the program then builds it stroke by stroke along the
   drawn outline (never by stamping a typeface on it). So lettering goes to its own part of the program and is not named
   among the objects. The program reads plain lines of Latin letters, kana and kanji by itself; it reads Hangul badly, and
   drawn, brushed or decorated letters of any script often not at all: these are yours to name. Name too what only looks
   like lettering (a zip, a row of teeth, a stripe pattern) when the program took it for letters (plan.json, `lettering`).
1. Name the objects. An object is a thing, not a colour: uniform body, sleeve,
   trouser leg, lapel, belt, knot, belt tail, head, ear, eye, muzzle, hand,
   foot, tail, effect mark. Boundaries are where things end, not where lines
   cross them. (rulebook L1)
2. Give every piece to an object. Pieces of one thing that are only separated
   by lines, folds, stripes or shadow drawn on that thing belong to one object.
   The lines stay on top as details. (L2, G4, O7)
3. Order the layers back to front: what is behind or underneath is sewn first.
   Inner clothing before outer, body before what lies on it, face features and
   small marks late, outline last. (L1, L8, G1, Q-rules)
4. Decide the expression of each object, within the limits below:
   - broad surface → one fill; adjoining surfaces of one colour get different
     angles so they read as separate (G1, G2, L4)
   - a band that is a thing in itself (lapel, cuff, belt, belt tail, stripe,
     border) → its own object with stitches across its length (G5, G6)
   - the same kind of thing appearing twice or in a row (two feet, two ears,
     fingers, feathers, dots) → one group, identical treatment (L3)
   - folds, seams, shadow wedges, fur marks → details on top of their object,
     not holes in it (G4); only a dark area that is large in itself is cut out
     of what is under it (O6)
   - faces at small size are not divided further (L5)
5. Check every choice against the limits and change the choice, not the limit.

## Limits the judge must respect (finished size)

| what | limit | then |
|---|---|---|
| satin width | 1.5–7 mm | below: run or thin satin only if short; above: split satin to 10 mm, fill beyond |
| run line | ≤ 0.5 mm single, 0.5–1.0 mm double or triple | |
| full layers at one place | 2 allowed | 3: cut out the lower layer; never 4 |
| detail laid on top | lines, one satin, small shapes | a large shape on a large shape is cut out underneath, leaving 1 mm tucked under |
| smallest sewable shape | about 1 mm across | enlarge it or list it as dropped; never drop silently |

A band wider than the satin limit is still its own object: say `split_satin`
or `fill` with direction `across`, do not merge it back into its neighbour.

## Output: object_plan.json

`{"picture": {...}, "objects": [...], "line_work": {"layer": N}}`.

`picture` (optional; without it the program decides by the number of thread colours):
- `kind`: `figure` (one surface, one texture) | `illustration`
- `texture`: `fill` (tatami) | `satin`, for a figure. `satin` is a wish like the satin types below: if one object of the
  figure cannot be sewn along its strokes, the whole figure is tatami and things.json says which object and why.

`lettering` (optional; without it the program goes by what it reads itself): a list, one entry per line or arc of letters.
Once the list is there it counts as looked at: what one reader alone found and you do not name is not sewn as lettering.
- `text`: exactly what stands there, spaces included, in the letters that are drawn (WOLF, not Wolf)
- `box`: `[left, top, right, bottom]` as shares of the picture's width and height (0..1), just round the line
- `colour`: `"#rrggbb"` of the letters (their fill, not their outline or shadow)
- `"lettering": false` with a `box`: what lies there is no lettering

Fields of an object:

- `name`: what it is, in plain words (`name_ko`: the same in Korean, shown on the layer sheet)
- `pieces`: ids from the piece map. Pieces of one colour named together are one thing and are sewn one way.
- `layer`: integer, lower is sewn earlier and lies underneath. A thing with a layer above `line_work.layer` is sewn
  on top of the line work, at its own size (dots on a dark ground).
- `type`: `fill` | `satin_band` | `split_satin` | `strokes` | `blob` | `default`. `fill` is taken as said. The satin
  types are a wish: the program tries the satin on the very shape that will be sewn. If one column (or one column
  per named piece) covers it and is no wider than a split satin goes, it is sewn so; if not, the whole thing is one
  fill and the plan's `not_honoured` says why. A thing is never part satin and part fill.
- `direction`: degrees, or `along`, `across`, `default`. A number is kept as said.
- `group`: shared name for things that must be treated identically (if one of them has to be a fill, all are).
- `base`: `"line_colour"` for a ground in the line colour that other things lie on (dots in a row are not islands:
  the dark ground is laid whole and the dots go on it). `pieces` are then the pieces that lie on that ground; the
  line colour on and around them becomes one fill, with no outline inside it.
- `why`: one line, the reason; this is what the user corrects and what becomes a rule

`line_work.layer`: where the line colour comes in the order (default: after every colour).

Not used any more: `details`, `with_dark_shapes_on`, `knocked_out_by`. A mark (fold, crease, spot) always lies on
the thing it is drawn on; a dark area wider than a satin goes is always a fill of its own, cut out of what is under it.

Pieces left out are grouped by the program: pieces of one colour joined through the line work on them are one thing.
Uncertain cases are marked `"unsure": true` so they can be shown to a person.
