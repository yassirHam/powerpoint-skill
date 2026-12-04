---
name: pptx-ooxml-integrity-validator
description: Prevent PowerPoint Repair prompts after python-pptx edits by enforcing unique cNvPr IDs across mc:AlternateContent, preserving <p:timing> spid targets, and validating all slide relationships.
---

# PowerPoint OOXML Integrity Validator

## The 3 Silent Causes of PowerPoint's "Repair" Dialog
When editing `.pptx` files with `python-pptx`, three subtle OOXML bugs immediately trigger PowerPoint's content-repair prompt:

1. **Duplicate `cNvPr id` with `mc:AlternateContent`**: `python-pptx` does not scan inside `<mc:AlternateContent>` (used by 3D `.glb` models and modern transitions) when assigning new shape IDs. Always compute `max_id` across the entire `slide._element.iter()` and assign `max_id + 100 + i` to every new shape or picture.
2. **Dangling `<p:spTgt spid="..."/>` in `<p:timing>`**: Deleting a shape that participates in a slide animation leaves an orphan `spid` reference. Always check `<p:timing>` before deleting, or clear text/fill instead of removing the XML node.
3. **Dangling `r:id` / `r:embed` / `r:link` attributes**: Every `rId*` referenced in `ppt/slides/slideN.xml` must exist in `ppt/slides/_rels/slideN.xml.rels`.

## Automated CLI Validation
Run the bundled validator after every programmatic `.pptx` edit:

```bash
python scripts/validate_pptx.py path/to/presentation.pptx
```

Exit code `0` guarantees zero duplicate shape IDs (outside `mc:Fallback`), zero dangling animation `spid` targets, and zero broken relationship IDs across every slide.
