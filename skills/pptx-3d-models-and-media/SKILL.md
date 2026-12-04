---
name: pptx-3d-models-and-media
description: Work safely with embedded 3D .glb models (mc:AlternateContent), MP4 videos, MathJax SVG equations, and photographs in PowerPoint without overlapping or breaking hidden XML layers.
---

# PowerPoint 3D Models & Media Engineering

## Detecting Invisible `mc:AlternateContent` Bounding Boxes
`python-pptx`'s `slide.shapes` API **does not expose** 3D models (`am3d` / `.glb`) wrapped inside `<mc:AlternateContent>`. If you place buttons or titles without scanning raw slide XML, they will collide with 3D models and lose mouse click focus.

Always scan slide XML for 3D bounding boxes before placing top-right or right-column elements:

```python
import re, xml.etree.ElementTree as ET

xml = ET.tostring(slide._element, encoding="unicode")
m = re.search(
    r'name="([^"]*3d[^"]*)"[^>]*>.*?<a:off x="(\d+)" y="(\d+)"/><a:ext cx="(\d+)" cy="(\d+)"/>',
    xml,
    re.I,
)
if m:
    x, y, w, h = [int(v) / 914400 for v in m.groups()[1:]]
    # Example: !!neuron3d occupies (11.87, 0.38) -> (12.88, 1.37)
    # Place top-rail controls at right_x = 11.55 (0.32 in clearance)
```

## Media Formats & Best Practices
- **3D Models (`.glb`)**: Pair with `!!` names (`!!neuron3d`, `!!box3d`) to get hardware-accelerated Morph rotation between slides. Always reserve `max_id + 100` for any new shapes added to slides containing `mc:AlternateContent` (which carries duplicate IDs across `mc:Choice` and `mc:Fallback`).
- **Math Equations (MathJax `.svg`)**: Render LaTeX formulas as clean vector SVGs (matching primary ink `#2A206B`) so equations scale crisply at 4K projector resolution.
- **Videos (`.mp4`)**: Embed natively with a high-res PNG poster thumbnail; keep video bounding boxes clear of legend strips.
- **Real Photographs (`.jpg` / `.png`)**: Crop tightly to match the card grid (`4:3` or `16:9`), remove attribution clutter before embedding, and align edges strictly to the `0.56 in` / `12.78 in` grid rails.
