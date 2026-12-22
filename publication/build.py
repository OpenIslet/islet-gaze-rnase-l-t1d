#!/usr/bin/env python3
"""Build script for the consolidated Islet-GAZE OI-RES-003 academic preprint PDF.

Compiles template.typ + OI-RES-003-ACADEMIC-PREPRINT.body.typ -> OI-RES-003-ACADEMIC-PREPRINT.pdf
via `uv run --with typst typst compile`, renders PNG previews for visual QA, and runs audit_pdf.py.
"""
from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEM = "OI-RES-003-ACADEMIC-PREPRINT"


def run(cmd: list[str]) -> None:
    print("+", " ".join(cmd), flush=True)
    res = subprocess.run(cmd, cwd=HERE)
    if res.returncode != 0:
        raise SystemExit(f"Command failed ({res.returncode}): {' '.join(cmd)}")


def main() -> None:
    tpl = (HERE / "template.typ").read_text(encoding="utf-8")
    body = (HERE / f"{STEM}.body.typ").read_text(encoding="utf-8")
    combined = HERE / f"{STEM}.typ"
    combined.write_text(tpl + "\n\n" + body, encoding="utf-8")

    # Compile with Typst (Python typst binding via uv if CLI binary not on PATH)
    if shutil.which("typst"):
        run(["typst", "compile", str(combined), str(HERE / f"{STEM}.pdf")])
    else:
        run([
            "uv", "run", "--with", "typst", "python3", "-B", "-c",
            f"import typst; typst.compile(r'{combined}', output=r'{HERE / (STEM + '.pdf')}')",
        ])

    # Render PNG previews of every page for visual inspection
    prev_dir = HERE / "page_previews"
    prev_dir.mkdir(exist_ok=True)
    for old in prev_dir.glob("page_*.png"):
        old.unlink()
    run([
        "uv", "run", "--with", "pymupdf", "python3", "-B", "-c",
        (
            "import pymupdf, pathlib; "
            f"doc = pymupdf.open(r'{HERE / (STEM + '.pdf')}'); "
            f"out = pathlib.Path(r'{prev_dir}'); "
            "print(f'Rendered {len(doc)} pages'); "
            "[p.get_pixmap(dpi=150).save(out / f'page_{i:02d}.png') for i, p in enumerate(doc, 1)]"
        ),
    ])

    # Run automated PDF audit
    run(["uv", "run", "--with", "pymupdf", "python3", "-B", str(HERE / "audit_pdf.py")])


if __name__ == "__main__":
    main()
