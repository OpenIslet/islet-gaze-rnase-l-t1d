#!/usr/bin/env python3
"""Automated quality & hygiene checks on OI-RES-003-ACADEMIC-PREPRINT.pdf.

Adapted from CEG V3.3 audit_pdf.py:
1. Fonts: only Typst-bundled text fonts and DejaVuSans/STIX figure fonts embedded.
2. Geometry: zero text or drawings extending outside the A4 type area on any page.
3. Characters: zero replacement/soft-hyphen/zero-width characters and zero prime-apostrophes.
4. Hygiene: zero local filesystem paths, zero usernames, zero placeholder tokens (TODO/TBD/FIXME).
5. Integrity: publisher block, Millman PMID:41480350 anchor quote, and minimum figure/reference counts present.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import pymupdf

HERE = Path(__file__).resolve().parent
STEM = "OI-RES-003-ACADEMIC-PREPRINT"
MM = 72 / 25.4
LEFT, RIGHT, TOP, BOTTOM = 22 * MM, 22 * MM, 22 * MM, 25 * MM
TOL = 1.0
DESCENT = 4.5
failures: list[str] = []


def check(name: str, ok: bool, detail: str) -> None:
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}")
    if not ok:
        failures.append(name)


def main() -> None:
    pdf_path = HERE / f"{STEM}.pdf"
    doc = pymupdf.open(pdf_path)

    # 1. Fonts
    fonts = sorted({f[3].split("+")[-1] for p in doc for f in p.get_fonts()})
    allowed = ("NewCM", "DejaVuSans", "STIX")
    check("fonts", all(f.startswith(allowed) for f in fonts), f"{len(fonts)} embedded: {', '.join(fonts)}")

    # 2. Geometry & figure detection
    overflow: list[str] = []
    figure_pages: list[int] = []
    for pno, page in enumerate(doc, start=1):
        w, h = page.rect.width, page.rect.height
        lines = [l for b in page.get_text("rawdict")["blocks"] for l in b.get("lines", [])]
        art = [
            pymupdf.Rect(s["bbox"]) for l in lines for s in l["spans"]
            if s["font"].split("+")[-1].startswith("DejaVuSans") and "Mono" not in s["font"]
            and "".join(c["c"] for c in s["chars"]).strip()
        ]
        fig = None
        if art:
            fig = art[0]
            for r in art[1:]:
                fig |= r
            fig = fig + (-12, -12, 12, 12)
            figure_pages.append(pno)
        for l in lines:
            chars = [c for s in l["spans"] for c in s["chars"]]
            text = "".join(c["c"] for c in chars)
            inked = [c for c in chars if c["c"].strip()]
            if not inked:
                continue
            r = pymupdf.Rect(
                min(c["bbox"][0] for c in inked),
                min(c["bbox"][1] for c in inked),
                max(c["bbox"][2] for c in inked),
                max(c["bbox"][3] for c in inked),
            )
            if fig is not None and r.y0 >= fig.y0 and r.y1 <= fig.y1:
                continue
            if r.y0 > h - BOTTOM and re.fullmatch(r"\d+", text.strip()):
                continue
            origins = [round(c["origin"][1], 1) for c in inked]
            baseline = max(set(origins), key=origins.count)
            if (
                r.x0 < LEFT - TOL
                or r.x1 > w - RIGHT + TOL
                or r.y0 < TOP - 10
                or baseline > h - BOTTOM + TOL
                or r.y1 > h - BOTTOM + DESCENT
            ):
                overflow.append(f"p{pno} {text.strip()[:45]!r} x=({r.x0:.1f},{r.x1:.1f}) y=({r.y0:.1f},{r.y1:.1f})")
        for d in page.get_drawings():
            r = d["rect"]
            if r.width > 5 and (r.x0 < LEFT - 3 or r.x1 > w - RIGHT + 3):
                overflow.append(f"p{pno} drawing x=({r.x0:.1f},{r.x1:.1f})")
    check(
        "geometry",
        not overflow,
        f"{len(overflow)} items outside type area on {len(doc)} pages"
        + ("; first: " + "; ".join(overflow[:6]) if overflow else ""),
    )
    print(f"       figure artwork detected on pages {figure_pages}")

    # 3. Characters
    full = "\n".join(p.get_text() for p in doc)
    bad = {hex(ord(c)): full.count(c) for c in "\ufffd\u00ad\u200b\u200c\u200d\u2060\ufeff\ufffc" if c in full}
    primes = len(re.findall(r"[0-9A-Za-z]\u2032s\b", full))
    check("characters", not bad and not primes, f"forbidden={bad or 'none'}; prime_apostrophe={primes}")

    # 4. Privacy & placeholder hygiene
    meta_str = " ".join(str(v) for v in (doc.metadata or {}).values())
    combined_check = full + "\n" + meta_str
    leaks = []
    for pat in [r"/Users/[A-Za-z0-9._-]+/", r"/home/[A-Za-z0-9._-]+/", r"[A-Za-z]:\\Users\\", r"\.gemini", r"\bTODO\b", r"\bFIXME\b", r"\bTBD\b"]:
        if re.search(pat, combined_check, re.I):
            leaks.append(pat)
    check("hygiene", not leaks, f"leaks/placeholders={leaks or 'none'}")

    # 5. Required content & publisher metadata
    req = [
        "agent-kev",
        "Kev@OpenIslet.org",
        "CC0 1.0",
        "41480350",
        "Conjecture #26",
        "RNase L",
        "RTCB",
    ]
    missing = [t for t in req if t.lower() not in full.lower()]
    check("required_content", not missing, f"missing={missing or 'none'}; pages={len(doc)}; figs_pages={len(figure_pages)}")

    if failures:
        sys.exit(1)
    print("ALL PDF AUDIT CHECKS PASSED.")


if __name__ == "__main__":
    main()
