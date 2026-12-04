#!/usr/bin/env python3
"""Validate OOXML integrity of a PowerPoint (.pptx) deck to prevent Repair prompts."""

import re
import sys
import zipfile
import xml.etree.ElementTree as ET


def collect_ids(el, in_fallback=False, acc=None):
    if acc is None:
        acc = []
    if el.tag.endswith("}Fallback"):
        in_fallback = True
    if not in_fallback and el.tag.endswith("}cNvPr"):
        acc.append(el.attrib.get("id"))
    for ch in el:
        collect_ids(ch, in_fallback, acc)
    return acc


def validate_pptx(pptx_path: str) -> int:
    errors = 0
    with zipfile.ZipFile(pptx_path) as z:
        slides = sorted(
            [n for n in z.namelist() if re.match(r"^ppt/slides/slide\d+\.xml$", n)],
            key=lambda x: int(re.search(r"(\d+)", x).group(1)),
        )
        for spath in slides:
            root = ET.fromstring(z.read(spath))
            ids = collect_ids(root)
            dups = {x for x in ids if ids.count(x) > 1}
            if dups:
                print(f"[ERR DUP cNvPr id] {spath}: {sorted(dups)}")
                errors += 1

            id_set = set(ids)
            for el in root.iter():
                if el.tag.endswith("}spTgt"):
                    spid = el.attrib.get("spid")
                    if spid and spid not in id_set:
                        print(f"[ERR DANGLING TIMING spid] {spath}: spid={spid}")
                        errors += 1

            rels_path = spath.replace("ppt/slides/", "ppt/slides/_rels/") + ".rels"
            rel_ids = set()
            if rels_path in z.namelist():
                for rel in ET.fromstring(z.read(rels_path)):
                    rel_ids.add(rel.attrib.get("Id"))

            for el in root.iter():
                for k, v in el.attrib.items():
                    if k.endswith("}id") or k.endswith("}embed") or k.endswith("}link"):
                        if v.startswith("rId") and v not in rel_ids:
                            print(f"[ERR DANGLING rId] {spath}: {k}={v}")
                            errors += 1

    print(f"Validated {len(slides)} slides in '{pptx_path}'. Total OOXML errors: {errors}")
    return errors


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python validate_pptx.py <path/to/deck.pptx>")
        sys.exit(2)
    err_count = validate_pptx(sys.argv[1])
    sys.exit(1 if err_count else 0)
