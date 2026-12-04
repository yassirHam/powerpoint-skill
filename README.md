<p align="center">
  <img src="assets/hero-banner.png" alt="powerpoint-skill banner" width="100%" />
</p>

<p align="center">
  <a href="https://github.com/yassirHam/powerpoint-skill/stargazers"><img src="https://img.shields.io/github/stars/yassirHam/powerpoint-skill?style=flat-square&color=00A693" alt="GitHub Stars" /></a>
  <img src="https://img.shields.io/badge/skills-6-2A206B?style=flat-square" alt="6 Skills" />
  <img src="https://img.shields.io/badge/standard-Agent%20Skills-00A693?style=flat-square" alt="Agent Skills Standard" />
  <img src="https://img.shields.io/badge/OOXML-0%20Repair%20Errors-1E2433?style=flat-square" alt="Zero Repair Errors" />
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue?style=flat-square" alt="MIT License" /></a>
</p>

<p align="center">
  <strong>Production-grade AI agent skills for engineering Swiss-grid PowerPoint (<code>.pptx</code>) decks programmatically.</strong><br/>
  Morph choreography · 3D <code>.glb</code> models · Looping scientific GIF simulations · Hidden annex hyperlinks · Zero-repair OOXML validation.
</p>

---

## Why `powerpoint-skill`? (Key Benefits)

Most AI-generated PowerPoint scripts produce broken layouts, overlapping elements, unclickable transparent buttons, and PowerPoint's dreaded **"PowerPoint found a problem with content... Repair"** dialog. These skills eliminate every one of those failure modes:

| Problem with default AI `.pptx` scripts | Fixed by `powerpoint-skill` |
| --- | --- |
| Generic pastel pill buttons & cramped default bullets | Strict 16:9 Swiss editorial grid (`Sitka Display` + `Bahnschrift` `spc="160"`) & left-accent cards |
| Shapes overlap hidden 3D `.glb` models (`mc:AlternateContent`) | Raw XML bounding-box scanning keeps every element clear of `!!neuron3d` / `!!box3d` |
| Deleting animated shapes triggers PowerPoint's Repair prompt | `<p:timing>` `spid` checks + unique `max_id + 100` `cNvPr` allocation + CLI validator (`0` errors) |
| Embedded `.mp4` videos fail with missing codecs on other PCs | Native auto-playing looping Pillow GIF simulations (zero codec dependencies) |
| Transparent (`noFill`) hyperlink buttons miss mouse clicks | Solid-fill bidirectional hyperlink buttons (`ppaction://hlinksldjump`) wired to hidden `show="0"` annexes |

---

## Short End-to-End Demonstration

<p align="center">
  <img src="assets/workflow-demo.gif" alt="powerpoint-skill 4-step workflow demo" width="100%" />
</p>

```bash
# 1. Install skills into Claude Code, Cursor, Antigravity, or Codex
npx skills add yassirHam/powerpoint-skill

# 2. Ask your agent to build or upgrade slides (see practical recipes below)

# 3. Verify zero OOXML corruption before opening in PowerPoint
python skills/pptx-ooxml-integrity-validator/scripts/validate_pptx.py deck.pptx
# -> Validated 66 slides in 'deck.pptx'. Total OOXML errors: 0
```

---

## Live Output Showcase

Every visual below was generated and embedded directly into PowerPoint using the skills in this repository—auto-playing natively in Slideshow mode with zero missing codecs and zero OOXML repair prompts.

<table>
  <tr>
    <td align="center" width="50%">
      <img src="assets/demo-two-springs.gif" alt="Animated Two Springs Physics" width="100%" /><br/>
      <sub><b>Oscillating Two-Springs Physics</b> — <code>pptx-animated-simulations</code></sub>
    </td>
    <td align="center" width="50%">
      <img src="assets/demo-5-signals.gif" alt="5-Domain Multi-Sensor Dashboard" width="100%" /><br/>
      <sub><b>5-Domain Live Sensor Dashboard</b> — <code>pptx-animated-simulations</code></sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="assets/demo-leak-shock.gif" alt="Dynamic Leak vs Shock Simulation" width="100%" /><br/>
      <sub><b>Dynamic Leak & Noise-vs-Shock Gauge</b> — <code>pptx-animated-simulations</code></sub>
    </td>
    <td align="center" width="50%">
      <img src="assets/demo-discrete-vs-continuous.gif" alt="Discrete vs Continuous Flow" width="100%" /><br/>
      <sub><b>Frame-by-Frame vs Continuous ODE Flow</b> — <code>pptx-animated-simulations</code></sub>
    </td>
  </tr>
</table>

---

## Quick Start

Install all 6 skills into **Claude Code**, **Cursor**, **Antigravity**, **Codex**, or any agent supporting the open `.agents/skills` standard:

```bash
npx skills add yassirHam/powerpoint-skill
```

Install a single skill selectively:

```bash
npx skills add yassirHam/powerpoint-skill --skill pptx-ooxml-integrity-validator
```

Run the bundled standalone OOXML validator on any `.pptx` deck:

```bash
python skills/pptx-ooxml-integrity-validator/scripts/validate_pptx.py path/to/deck.pptx
```

---

## How Agent Skills Work (Progressive Disclosure)

Following the [Agent Skills specification](https://github.com/anthropics/skills), each skill is a self-contained directory that avoids bloating your agent's context window:

1. **Discovery (~100 tokens):** The agent scans only YAML frontmatter (`name` and `description`).
2. **Activation:** The full `SKILL.md` instructions load strictly when your task involves PowerPoint layout, Morph transitions, 3D models, animations, or OOXML editing.
3. **Execution:** Helper scripts (`scripts/validate_pptx.py`) run on demand to verify zero-error output.

---

## Included Skills (`6`)

### Layout & Editorial Craft
| Skill | What it teaches your agent |
| --- | --- |
| [`pptx-swiss-grid-layout`](skills/pptx-swiss-grid-layout/SKILL.md) | 16:9 (`13.33 × 7.50 in`) editorial grid, typography pairing (`Sitka Display` / `Bahnschrift` `spc="160"` / `Segoe UI`), chrome rails, background-aware contrast, and anti-slop rules |

### Motion, Morph & Scientific Simulation
| Skill | What it teaches your agent |
| --- | --- |
| [`pptx-morph-choreography`](skills/pptx-morph-choreography/SKILL.md) | PowerPoint Morph (`p159:morph`) via `!!` persistent object-identity naming (`!!field`, `!!title`, `!!neuron3d`) and safe `<p:timing>` preservation |
| [`pptx-animated-simulations`](skills/pptx-animated-simulations/SKILL.md) | Generating crisp, codec-free, looping Pillow GIF simulations (ODE flows, exponential cooling, oscillating springs, multi-sensor dashboards) |

### 3D Models, Media & Interactive Navigation
| Skill | What it teaches your agent |
| --- | --- |
| [`pptx-3d-models-and-media`](skills/pptx-3d-models-and-media/SKILL.md) | Scanning invisible `<mc:AlternateContent>` bounding boxes for `.glb` 3D models, embedding `.mp4` videos, MathJax `.svg` formulas, and tight photo crops |
| [`pptx-interactive-annex-navigation`](skills/pptx-interactive-annex-navigation/SKILL.md) | Hidden backup/example slides (`show="0"`), solid-fill clickable hyperlink buttons (`ppaction://hlinksldjump`), and deterministic `← RETOUR · SLIDE XX` return buttons |

### OOXML Reliability & Validation
| Skill | What it teaches your agent |
| --- | --- |
| [`pptx-ooxml-integrity-validator`](skills/pptx-ooxml-integrity-validator/SKILL.md) | Eliminating PowerPoint's "Repair" dialog: `mc:AlternateContent`-aware `cNvPr id` allocation, safe animated-shape clearing, and automated CLI validation |

---

## Practical Usage Recipes

**1. Add a hidden interactive backup slide with a looping simulation**
```text
Create a hidden backup slide (show="0") illustrating 5 irregular sensor streams
with a looping Pillow GIF, add a solid-fill hyperlink button on Slide 4 clear of
!!neuron3d, wire a "← RETOUR · SLIDE 4" return button, and run validate_pptx.py.
```

**2. Rebuild a concept slide with animated physics**
```text
Rebuild Slide 15 on the 16:9 Swiss grid with a looping animated two-springs GIF
matching our #2A206B / #00A693 palette, clear <p:timing> safely, and preserve
all other slides untouched.
```

**3. Audit & repair an existing deck before a live defense**
```text
Run pptx-ooxml-integrity-validator on presentation.pptx, fix any duplicate cNvPr
IDs colliding with 3D .glb models or dangling <p:timing> spid references, and
re-verify 0 OOXML errors.
```

---

## Repository Structure

```text
powerpoint-skill/
├── assets/
│   ├── hero-banner.png
│   ├── demo-two-springs.gif
│   ├── demo-5-signals.gif
│   ├── demo-leak-shock.gif
│   └── demo-discrete-vs-continuous.gif
├── skills/
│   ├── pptx-swiss-grid-layout/SKILL.md
│   ├── pptx-morph-choreography/SKILL.md
│   ├── pptx-3d-models-and-media/SKILL.md
│   ├── pptx-animated-simulations/SKILL.md
│   ├── pptx-interactive-annex-navigation/SKILL.md
│   └── pptx-ooxml-integrity-validator/
│       ├── SKILL.md
│       └── scripts/validate_pptx.py
├── LICENSE
└── README.md
```

## License

[MIT](LICENSE) — © 2026 Yassir Hamri
