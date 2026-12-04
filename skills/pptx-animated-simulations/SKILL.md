---
name: pptx-animated-simulations
description: Generate crisp, codec-free looping animated GIF simulations with Python Pillow (PIL) for PowerPoint slides (physics springs, ODE flows, cooling curves, live multi-sensor dashboards).
---

# PowerPoint Animated Scientific Simulations

## Why Animated GIFs Over Embedded MP4s for Diagrams
- **Zero codec failures**: PowerPoint on Windows and macOS plays animated GIFs natively with zero missing-codec errors.
- **Auto-play & seamless loop**: Loops infinitely in Slideshow mode (`F5`) with zero click delay and zero playback bar clutter.
- **Zero broken media relationships**: Inserted via standard `slide.shapes.add_picture("sim.gif", ...)` with clean `r:embed` image relationships.

## Production Rendering Recipe (Pillow / PIL)
1. **Exact theme colors**: Sample the deck's exact RGB palette (`INDIGO = (42, 32, 107)`, `TEAL = (0, 166, 147)`, `LAV = (138, 136, 179)`, `PANEL = (246, 247, 251)`, `MINTBG = (232, 246, 244)`).
2. **Resolution & frame timing**:
   - Full-width diagram: `960–1140 px` wide, `44–56` frames, `duration=65–75 ms` (~14–15 FPS), `loop=0`.
   - Crisp system typography via `ImageFont.truetype(r'C:\Windows\Fonts\bahnschrift.ttf', ...)` and `segoeui.ttf`.
3. **High-impact scientific patterns**:
   - **Discrete vs Continuous**: Top track staircase step-hold (frame-by-frame) vs bottom track smooth ODE curve with Euler step dots and live sweep cursor.
   - **Physical Cooling / Exponential Decay**: Live curve tracing `90 °C → 20 °C` with pulsing marker popping up at `t = τ` (`37 %` remaining).
   - **Dynamic Leak / Noise-vs-Shock**: Live dual-trace simulation paired with a real-time shrinking gauge bar showing `τ_sys` dropping during a shock.
   - **Oscillating Two-Springs Physics**: Left fixed-stiffness spring (`0`) vs right variable-thickness spring (`A`) with proportional force arrows and a glossy moving mass `x(t)`.
   - **Multi-Sensor Dashboard**: 5 stacked domain tracks (ECG, industrial vibrations, sparse irregular patient dots, traffic spike, air-quality peak) swept by a synchronized vertical time bar.
