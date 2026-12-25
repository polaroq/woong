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

A list of objects. Fields:

- `name`: what it is, in plain words
- `pieces`: ids from the piece map
- `layer`: integer, lower is sewn earlier and lies underneath
- `type`: `fill` | `satin_band` | `split_satin` | `strokes` | `blob` | `default`
- `direction`: degrees, or `along`, `across`, `default`
- `group`: shared name for things that must be treated identically
- `details`: `on_top` | `knock_out` | `default` for line work and dark shapes on it
- `why`: one line, the reason; this is what the user corrects and what becomes a rule

Pieces left out keep the geometric default, and the plan records that.
Uncertain cases are marked `"unsure": true` so they can be shown to a person.
