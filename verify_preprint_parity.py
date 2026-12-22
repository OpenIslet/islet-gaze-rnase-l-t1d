#!/usr/bin/env python3
"""Zero-dependency parity and integrity verifier for the OI-RES-003 consolidated preprint.

Safe under both `python3 -B` and `python3 -B -O` with `PYTHONWARNINGS=error`
(uses explicit failure collection rather than `assert` statements).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import re
import sys


FORBIDDEN_TOKENS = (
    "TNF-\u03b1",
    "TNF-alpha",
    "MSFragger",
    "Percolator",
    "4.20\u00d7",
    "4.20x",
    "40777276",
    "/Users/",
    "/home/",
    ".gemini",
    "\u2032",  # bare Unicode prime in Typst prose causes font fallback
    "Gate 0",
    "Gate 1A",
    "Gate 1B",
    "Gate 2",
    "Engine 9",
    "private draft",
    "release_authorized",
    "live_wetlab_credit",
)


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def check_audit_dir(audit_dir: pathlib.Path, errors: list[str], notes: list[str]) -> None:
    manifest = audit_dir / "SHA256SUMS.txt"
    if not manifest.is_file():
        errors.append(f"Missing SHA256SUMS.txt in {audit_dir}")
        return

    listed: dict[str, str] = {}
    for lineno, raw in enumerate(manifest.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line:
            continue
        parts = line.split(None, 1)
        if len(parts) != 2:
            errors.append(f"Malformed manifest line {lineno}: {raw!r}")
            continue
        digest, fname = parts[0].lower(), parts[1].lstrip("*").strip()
        listed[fname] = digest
        target = audit_dir / fname
        if not target.is_file():
            errors.append(f"Manifest target missing: {fname}")
            continue
        actual = sha256_file(target)
        if actual != digest:
            errors.append(f"SHA-256 mismatch for {fname}: expected {digest}, got {actual}")

    # Verify no unlisted stray files (e.g., duplicate 'SHA256SUMS 2.txt')
    actual_files = {
        p.name for p in audit_dir.iterdir() if p.is_file() and p.name != "SHA256SUMS.txt" and not p.name.startswith(".")
    }
    unlisted = sorted(actual_files - set(listed))
    if unlisted:
        errors.append(f"Unlisted stray files in {audit_dir}: {unlisted}")
    notes.append(f"SHA256SUMS.txt verified: {len(listed)} sealed files, 0 unlisted stray files")

    # Cross-check key JSON invariants
    j09_path = audit_dir / "09_modal_engine9_summary.json"
    if j09_path.is_file():
        j09 = json.loads(j09_path.read_text(encoding="utf-8"))
        split = j09.get("species_split_audit_r23", {})
        if split.get("human_only_searches") != 84 or split.get("human_only_distinct_files") != 63:
            errors.append(f"09 JSON human search/file split unexpected: {split}")
        if split.get("human_only_1pct_psms") != 250886:
            errors.append(f"09 JSON human 1% PSMs != 250886: {split.get('human_only_1pct_psms')}")
        if split.get("mouse_pxd041227_nit1_h2kd_files") != 6:
            errors.append(f"09 JSON mouse files != 6: {split.get('mouse_pxd041227_nit1_h2kd_files')}")
        for field in ("subgroup_fdr_verdict", "verdict"):
            txt = str(j09.get(field, ""))
            if "Percolator" in txt or "MSFragger" in txt or "subgroup FDR >= 100%" in txt:
                errors.append(f"09 JSON stale string in {field}: {txt[:120]}")
        notes.append("09_modal_engine9_summary.json species split & Sage-only verdict verified")

    t15_path = audit_dir / "15_gse148058_ifna_12runs.tsv"
    if t15_path.is_file():
        lines = [ln.split("\t") for ln in t15_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
        hdr = lines[0]
        if "rphk_delXX" not in hdr or "XBP1u_left" not in hdr:
            errors.append(f"Table 15 missing expected columns: {hdr}")
        else:
            idx_cond = hdr.index("condition")
            idx_xx = hdr.index("rphk_delXX")
            idx_xl = hdr.index("XBP1u_left")
            idx_xr = hdr.index("XBP1u_right")
            ifna_xx = sum(int(r[idx_xx]) for r in lines[1:] if "ifn" in r[idx_cond].lower())
            ctrl_xx = sum(int(r[idx_xx]) for r in lines[1:] if "ctrl" in r[idx_cond].lower() or "control" in r[idx_cond].lower())
            xl_sum = sum(int(r[idx_xl]) for r in lines[1:])
            xr_sum = sum(int(r[idx_xr]) for r in lines[1:])
            if (ifna_xx, ctrl_xx) != (683, 966):
                errors.append(f"Table 15 rphk_delXX mismatch: got ({ifna_xx}, {ctrl_xx}), expected (683, 966)")
            if (xl_sum, xr_sum) != (42248, 42444):
                errors.append(f"Table 15 XBP1u mismatch: got ({xl_sum}, {xr_sum}), expected (42248, 42444)")
            notes.append("Table 15 (GSE148058) exact rphk_delXX (683 vs 966) and XBP1u (42,248 / 42,444) verified")

    j18_path = audit_dir / "18_pxd070471_final.json"
    if j18_path.is_file():
        j18 = json.loads(j18_path.read_text(encoding="utf-8"))
        if j18.get("status") != "COUNT_CHECKS_PASS" or j18.get("usable_spectra") != 1033956:
            errors.append(f"18_pxd070471_final.json unexpected header: {j18.get('status')}, {j18.get('usable_spectra')}")
        if j18["results"]["primary"]["targets_at_q01"] != 0 or j18["results"]["exploratory_insulin"]["targets_at_q01"] != 0:
            errors.append("18_pxd070471_final.json unexpected targets_at_q01 != 0")
        notes.append("18_pxd070471_final.json verified (COUNT_CHECKS_PASS, 1,033,956 spectra, 0 targets at 1% q)")

    j19_path = audit_dir / "19_gse237448_nuclear_final.json"
    if j19_path.is_file():
        j19 = json.loads(j19_path.read_text(encoding="utf-8"))
        dmso_6 = j19["runs"]["SRR25288244"]["groups"]["index_six"]["site_spots"]["spots"]
        bfa_6 = j19["runs"]["SRR25288246"]["groups"]["index_six"]["site_spots"]["spots"]
        dmso_4 = j19["runs"]["SRR25288244"]["groups"]["index_four_unambiguous"]["site_spots"]["spots"]
        bfa_4 = j19["runs"]["SRR25288246"]["groups"]["index_four_unambiguous"]["site_spots"]["spots"]
        if (dmso_6, bfa_6, dmso_4, bfa_4) != (39, 68, 21, 18):
            errors.append(f"19_gse237448_nuclear_final.json counts mismatch: {(dmso_6, bfa_6, dmso_4, bfa_4)}")
        notes.append("19_gse237448_nuclear_final.json verified (6INS 39->68; 4 unambiguous 21->18)")

    pycs = list(audit_dir.rglob("*.pyc"))
    if pycs:
        errors.append(f"Found bytecode files in audit dir: {pycs}")


def check_typst_body(body_path: pathlib.Path, errors: list[str], notes: list[str]) -> None:
    if not body_path.is_file():
        errors.append(f"Missing Typst body file: {body_path}")
        return

    body = body_path.read_text(encoding="utf-8")
    expected_title = (
        "Antiviral RNase L Drives Linear and Reverse-Order Excised RNA Rewriting in Human Cells: "
        "A Candidate Mechanism Linking Enteroviruses and Genetics in Type 1 Diabetes"
    )
    norm_body = re.sub(r"\s+", " ", body.replace("#linebreak()", " "))
    if expected_title not in norm_body:
        errors.append("Expected canonical R2.4 title missing from Typst body")

    ref_idx = body.find("== References")
    if ref_idx == -1:
        errors.append("Missing '== References' section")
        return

    main_text = body[:ref_idx]
    ref_text = body[ref_idx:]
    ref_nums = [int(m) for m in re.findall(r"(?m)^(\d+)\.\s+", ref_text)]
    if ref_nums != list(range(1, 58)):
        errors.append(f"Reference numbering mismatch: found {len(ref_nums)} entries (expected 57)")

    cited: set[int] = set()
    for grp in re.findall(r"\[([0-9,\-\u2013\s]+)\]", main_text):
        for tok in re.split(r",\s*", grp.strip()):
            tok = tok.strip()
            if not tok:
                continue
            m = re.match(r"^(\d+)[\-\u2013](\d+)$", tok)
            if m:
                for k in range(int(m.group(1)), int(m.group(2)) + 1):
                    cited.add(k)
            elif tok.isdigit():
                cited.add(int(tok))

    uncited = sorted(set(range(1, 58)) - cited)
    if uncited:
        errors.append(f"Uncited references in manuscript body: {uncited}")

    pmids = re.findall(r"PMID:\s*(\d+)", ref_text)
    if len(pmids) != 50 or len(set(pmids)) != 50:
        errors.append(f"PMID uniqueness check failed: total={len(pmids)}, unique={len(set(pmids))}")

    for tok in FORBIDDEN_TOKENS:
        if tok in body:
            errors.append(f"Forbidden token found in Typst body: {tok!r}")

    notes.append("Typst body verified: canonical title, 57/57 sequential cited refs, 50/50 unique PMIDs, 0 forbidden tokens")


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify OI-RES-003 audit bundle & manuscript parity.")
    parser.add_argument("--audit-dir", type=pathlib.Path, required=True)
    parser.add_argument("--typ-body", type=pathlib.Path, required=True)
    args = parser.parse_args()

    errors: list[str] = []
    notes: list[str] = []
    check_audit_dir(args.audit_dir, errors, notes)
    check_typst_body(args.typ_body, errors, notes)

    for note in notes:
        print(f"[PASS] {note}")
    if errors:
        for err in errors:
            print(f"[FAIL] {err}", file=sys.stderr)
        return 1
    print("ALL OI-RES-003 PARITY AND INTEGRITY CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
