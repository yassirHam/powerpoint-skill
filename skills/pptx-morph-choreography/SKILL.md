---
name: pptx-morph-choreography
description: Engineer smooth PowerPoint Morph transitions using the !! persistent object-identity naming convention while preserving <p:timing> entrance animations without OOXML corruption.
---

# PowerPoint Morph Choreography

## Persistent Identity Naming (`!!`)
PowerPoint's Morph transition (`p159:morph`) smoothly interpolates position, scale, rotation, and color between consecutive slides **even across different shapes or text boxes** when both slides give the object the exact same name prefixed with `!!`:

- `!!field`, `!!field2` — split-screen colored background panels that slide horizontally or vertically between slides.
- `!!title` — persistent slide headline.
- `!!run`, `!!folio`, `!!mark_ring`, `!!mark_dot` — persistent header/footer chrome that locks cleanly in place during Morph.
- `!!chnum`, `!!chword`, `!!chword2` — chapter cover typography that morphs into subsequent layouts.
- `!!neuron3d`, `!!box3d`, `!!latent3d` — 3D `.glb` models that smoothly rotate and zoom across consecutive slides when given matching `!!` names.

## Enabling Morph in OOXML
Each morphed slide contains an alternate-content `<p:transition>` block with `<p159:morph option="byObject"/>` (or `"byWord"` / `"byChar"` for typographic transitions). Keep `spd="med"` or `p14:dur="700"` for crisp 0.7 s transitions.

## Preserving `<p:timing>` Animations Safely
PowerPoint entrance/exit/motion animations live in `<p:timing>` and target shapes by numeric `spid` (`<p:spTgt spid="9"/>`).

**Critical rule**:
- **Never delete a shape whose `cNvPr id` is referenced by `<p:timing>`**, or PowerPoint will trigger a Repair dialog on open.
- Before removing any shape programmatically, scan `<p:spTgt spid="..."/>`:
  - If referenced: clear its text runs (`r.text = ''`) and set `fill.background()` + `line.fill.background()` so it becomes invisible while keeping `spid` valid.
  - If rebuilding an entire slide from scratch: strip the slide's `<p:timing>` element cleanly before removing shapes.
