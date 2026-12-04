---
name: pptx-interactive-annex-navigation
description: Build hidden backup and example slides (show="0") wired with reliable solid-fill bidirectional PowerPoint hyperlinks (ppaction://hlinksldjump) and deterministic return buttons.
---

# PowerPoint Interactive Annex Navigation

## Hidden Slide Architecture
Keep main presentation slides concise, and place deep proofs, full tables, and animated examples after the Conclusion as **hidden slides**:

```python
slide._element.set("show", "0")
```

In Slideshow mode (`F5` / `Shift+F5`), PowerPoint skips hidden slides automatically when advancing normally—**but clicking an internal slide-jump hyperlink opens the hidden slide immediately**.

## Solid-Fill Clickability Rule (Critical)
- **Never use `noFill` (`shp.fill.background()`) on a clickable hyperlink button.** PowerPoint makes empty interiors transparent to mouse hit-testing, causing clicks to miss or fall through.
- Always apply a **solid fill** (`shp.fill.solid()`) so the entire rectangle catches clicks reliably.
- Use `shp.click_action.target_slide = target_slide` (generates `<a:hlinkClick r:id="rIdX" action="ppaction://hlinksldjump"/>` on the shape without turning text default underlined blue).

## Theme-Matched Button Specs
- Shape: `MSO_SHAPE.ROUNDED_RECTANGLE` with subtle architectural radius `shp.adjustments[0] = 0.18` (never `0.5` pill slop).
- Height: `0.28 in`, placed on top rail `y = 0.34 in` (or `y = 0.18 in` on slides with high 3D boxes).
- Horizontal clearance: `right_x = 11.55 in` on slides containing top-right `!!neuron3d` (`x = 11.87`), else `12.78 in`.
- Typography: `Bahnschrift SemiBold 8.0 pt`, uppercase, `spc="140"`.
  - **Forward button**: `+  LABEL` (`#F4F5FA` fill, `#00A693` border, `#00A693` `+`, `#2A206B` text; or `#2A206B` fill + white text on mint/lavender panels).
  - **Return button on every hidden slide**: `←  RETOUR · SLIDE XX` (`#2A206B` solid fill, `#00A693` `←`, `#FFFFFF` text) pointing deterministically back to its parent main slide.
