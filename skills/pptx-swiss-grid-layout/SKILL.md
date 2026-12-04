---
name: pptx-swiss-grid-layout
description: Design and position PowerPoint (.pptx) slides on a strict 16:9 Swiss editorial grid with intentional typography, background-aware contrast, and zero AI-slop visual clutter.
---

# PowerPoint Swiss Grid Layout

## Canvas & Margins (16:9 Widescreen)
- Canvas size: `13.333 × 7.500 in` (`12192000 × 6858000` EMU).
- Outer safe margins: left `0.56 in`, right edge `12.78 in` (`width = 12.22 in`), top rail `0.40 in`, bottom folio `7.03 in`.
- Header chrome rail (`y = 0.40–0.58 in`):
  - `!!mark_ring` at `(0.56, 0.42)`, `0.20 × 0.20 in`, no fill, `1.2 pt` primary ink stroke.
  - `!!mark_dot` at `(0.68, 0.46)`, `0.11 × 0.11 in`, solid accent fill.
  - `!!run` running section eyebrow at `(0.92, 0.40)`, uppercase `Bahnschrift SemiBold 8.0 pt`, letter spacing `spc="160"`.
- Slide title (`!!title`): `y = 0.68–0.75 in`, `Sitka Display Semibold 23–24 pt` (or `Segoe UI Bold 30–32 pt` for visual hero slides), primary ink.
- Bottom folio (`!!folio`): right-aligned at `(11.94, 7.03)`, `0.83 × 0.22 in`, `Bahnschrift SemiBold 9.0 pt`.

## Typography Pairing
- **Display / Slide Titles**: `Sitka Display Semibold` (`23–24 pt`).
- **Micro-navigation / Eyebrows / Folios**: `Bahnschrift SemiBold` (`8.0–9.0 pt`), ALL CAPS, OOXML tracking `rPr.set('spc', '160')`.
- **Hero Numbers / Metrics**: `Bahnschrift SemiBold Condensed` (`68–150 pt`).
- **Body / Annotations**: `Segoe UI` (`11.0–12.5 pt`), dark ink (`#2A206B` or `#3B3F5C`).

## Background-Aware Palette Rules
Always inspect full-bleed background panels (`!!field`, `!!field2`) under `(x, y)` before choosing foreground colors:
- **White canvas (`#FFFFFF`)**: Primary ink `#2A206B`, accent `#00A693`, muted `#8A88B3`, soft card surface `#F5F7FB`, hairline `#DDE1EE`.
- **Mint panel (`#A4E3D9` / `#E6F6F3`)**: Use deep `#2A206B` ink and `#2A206B` solid badges (never pastel green on mint).
- **Lavender / dark panel (`#8A88B3` / `#2A206B`)**: Use `#FFFFFF` ink and `#2A206B` or `#00A693` high-contrast accents.

## Anti-Slop Rules
- Never slap generic full-radius pastel pills (`adjustments[0] = 0.5`) over arbitrary slide corners. Use subtle architectural radius (`0.06–0.18`).
- Never place text or buttons without first scanning all existing shape bounding boxes (including `mc:AlternateContent` 3D models).
- Never use raw default PowerPoint bullets or vertical-gridline tables; use clean left-accent cards (`0.07 in` vertical accent bar) and horizontal-only hairlines.
