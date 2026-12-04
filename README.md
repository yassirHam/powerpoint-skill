# powerpoint-skill

Curated collection of AI agent skills for engineering publication-grade **PowerPoint (`.pptx`)** decks programmatically — combining Swiss editorial grid layout, `!!` Morph choreography, embedded 3D `.glb` models and MathJax SVGs, looping animated scientific GIF simulations, hidden-annex bidirectional hyperlink navigation, and zero-repair OOXML integrity validation.

## Included Skills (`6`)

### Layout & Editorial Craft
| Skill | Role |
| --- | --- |
| [`pptx-swiss-grid-layout`](skills/pptx-swiss-grid-layout/SKILL.md) | 16:9 (`13.33 × 7.50 in`) editorial grid, typography hierarchy (`Sitka Display` / `Bahnschrift` tracking / `Segoe UI`), chrome rails, and anti-slop rules |

### Motion, Morph & Simulation
| Skill | Role |
| --- | --- |
| [`pptx-morph-choreography`](skills/pptx-morph-choreography/SKILL.md) | PowerPoint Morph (`!!` persistent identity naming), cross-slide object interpolation, and `<p:timing>` animation preservation |
| [`pptx-animated-simulations`](skills/pptx-animated-simulations/SKILL.md) | Codec-free, auto-playing looping scientific GIFs via Pillow (ODE flows, cooling curves, oscillating springs, multi-sensor dashboards) |

### 3D Models, Media & Interactive Navigation
| Skill | Role |
| --- | --- |
| [`pptx-3d-models-and-media`](skills/pptx-3d-models-and-media/SKILL.md) | Embedding `.glb` 3D models (`mc:AlternateContent`), `.mp4` videos, MathJax `.svg` formulas, and collision-free bounding-box placement |
| [`pptx-interactive-annex-navigation`](skills/pptx-interactive-annex-navigation/SKILL.md) | Hidden backup/example slides (`show="0"`), solid-fill clickable hyperlink buttons (`ppaction://hlinksldjump`), and deterministic `← RETOUR` links |

### OOXML Reliability & Validation
| Skill | Role |
| --- | --- |
| [`pptx-ooxml-integrity-validator`](skills/pptx-ooxml-integrity-validator/SKILL.md) | Preventing PowerPoint's "Repair" dialog: `mc:AlternateContent`-aware `cNvPr id` allocation, safe animated-shape clearing, and automated CLI validator |

## Usage

Install into any agent supporting the `.agents/skills` standard:

```bash
npx skills add yassirHam/powerpoint-skill
```

Or copy individual skill directories from `skills/` into your local `~/.agents/skills/` folder.

### Standalone OOXML Validator

```bash
python skills/pptx-ooxml-integrity-validator/scripts/validate_pptx.py path/to/deck.pptx
```

## License

MIT
