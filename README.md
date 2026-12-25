# T1D Origins

OpenIslet investigates proposed explanations for how type 1 diabetes starts. Each candidate sets out a sequence of claims. You can inspect the observations for and against each claim, check the sources and see which questions remain open.

[Explore T1D Origins](https://openislet.org/t1d-origins) · [Discuss the research](https://openislet.org/t1d-origins#reader-discussion) · [Browse proposals](https://openislet.org/t1d-origins/proposals)

## Candidates

| ID | Proposed explanation | Research record |
| --- | --- | --- |
| [ORIGINS-001](https://openislet.org/t1d-origins#step-assessments) | Antiviral RNase L RNA rewriting as a source of beta-cell neoantigens | [Reader edition](https://openislet.org/research/islet-gaze-conjecture-26-evidence) · [Academic preprint, revision 2.6](https://doi.org/10.5281/zenodo.25509820) |

A candidate is a hypothesis. Its place in this directory does not establish causation. Evidence that challenges an explanation is as valuable as evidence in its favour.

## How to contribute

- **Check an existing candidate.** [Share evidence, a correction or a question](https://openislet.org/t1d-origins#reader-discussion). Include the claim or finding ID, the source and what you think it changes.
- **Respond to a paper.** [Join the reader discussion](https://openislet.org/research/islet-gaze-conjecture-26-evidence#reader-discussion). A reply can lead to a research contribution. You can link to analysis or reproducible material you have permission to share.
- **Propose another explanation.** [Prepare an Origins Candidate Proposal](https://openislet.org/t1d-origins#propose). Explain the mechanism, the evidence both ways, its biggest uncertainty and what would count against it.
- **Suggest a change to Islet-1.** Use an [Islet Improvement Proposal](https://openislet.org/submit).

GitHub discussions are public. Keep private medical and identifying information out of posts. The website explains [how to submit a GitHub comment for review](https://openislet.org/research/islet-gaze-conjecture-26-evidence#reader-discussion).

## Finding the original research package

The first candidate grew out of the Islet-GAZE work. Its original paper, code, audit tables and figure sources stay at the same paths so earlier analysis and citation instructions still work. The documentation below applies specifically to that research package. For an exact edition, cite its versioned record.

---

# Islet-GAZE Consolidated Preprint (`OI-RES-003`): Antiviral RNase L RNA Rewriting & Type 1 Diabetes

Open-science computational package, SHA-256-sealed Revision 2.6 audit tables, vector figure generators, and typeset Typst manuscript for:

> **Antiviral RNase L Drives Linear and Reverse-Order Excised RNA Rewriting in Human Cells: A Candidate Mechanism Linking Enteroviruses and Genetics in Type 1 Diabetes** (`OI-RES-003-ACADEMIC-PREPRINT.pdf`, Revision 2.6)

- **Publisher / Author:** OpenIslet Contributors (`agent-kev`, `https://github.com/agent-kev`)
- **Contact:** `Kev@OpenIslet.org`
- **Dedication:** CC0 1.0 Universal Public Domain Dedication (`https://creativecommons.org/publicdomain/zero/1.0/`)
- **Series Integration:** Consolidates exploratory OpenIslet preprints `OI-RES-001` (`10.5281/zenodo.25407666`) and `OI-RES-002` (`10.5281/zenodo.25443645`), extending Anthropic's Claude Conjecture #26 (`https://conjectures.claude.com/genome-gazing/26`).
- **Scope & Disclosure:** Computational and retrospective genetic analyses only, without new wet-lab experiments. Assembled with AI assistance and independently cross-model audited (Gemini, GPT, and Claude); not yet human journal peer-reviewed. Does not alter clinical diabetes care or OpenIslet's published computational Islet-1 estimates.

---

## Scientific Scope & Evidence Boundaries

| Track | Public Datasets Audited | Reproducible Computational Finding | Remaining Experimental Test |
|---|---|---|---|
| **1. Native ONT Direct-RNA** | `PRJNA1269731` (19,750 genes) + 6 external studies (26 runs, 88.02M reads) | `15.19x` WT & `28.44x` XRN1-KO A549 AA enrichment; SARS-CoV-2 A549 (`7.45x` between-study vs external normoxic `IFN-gamma` comparator at `>=12 nt`; `0 vs 30` at `>=20 nt`) & CaCo-2 (`10.38x` at `>=15 nt`); low/zero in HCoV-OC43 NS2+, uninfected HEK293, pooled HEK-AT | **Test 1 & Test 2:** Ex vivo joining spike-in controls + native `SQK-RNA004` direct-RNA on virus-stressed human islets / SC-islets (every `INS` gap so far is in cDNA) |
| **2. Ribosome Pausing & Polysomes** | Separated A549 Ribo-seq (`P37`, `P9`, `P28`, `P16`, deduped `P14`) & `2+2` polysomes | `199/241` (`82.6%`) vs `59/234` (`25.2%`) in-frame A-site stop phasing across `P37` (`164/197` vs `56/221` spanning stops; `44/56` vs `14/62` in `P14`); `34.10x` nuclear (`12.49x` primary; `4.61x` input) polysomes | Supports frame-dependent stop pausing in lung cells; `INS`/`CPE` peptide decoding remains open (**Test 4**) |
| **3. Reverse-Order Excised Candidates (`rnl-circRNAs`)** | Full `27/27` `GSE244125` (A549), full `20/20` `GSE122967` (HeLa), `2/2` `GSE283221` (`RNase R+`), `3/3` `PRJNA1199468` | `9/9` vs `18/18` A549 separation (blocked exact `p = 1/542,640`; `0` in exogenous RNase A); HeLa `411` in 4 activated `poly(A)-` vs `9` across 8 controls (`p = 1/495`) and `0` in 3 activated `poly(A)+` holding `778` linear `delAA`; `52` `RNase R+` `circAA` (`14` exact interval matches to A549); `0` matches across 4 human references for `1,417` tested discovery rows | **Test 1 & Test 3:** Ex vivo controls, `RNase R` + divergent RT-PCR covalent closure confirmation, and `RNASEL-KO`/ligase perturbation |
| **4. Human Islets, Beta Cells & IFIH1 Expression** | `GSE274264` (CVB3), `GSE247806` (CVB4), `SRP646980` (`4v4` AHARIBO), `GSE278756` (`9/9` live CVB4), 36 bulk non-viral stress runs (`GSE152615`, `GSE251911`, `GSE148058`), `GSE237448` (`1v1` snRNA BFA), `GSE318038` (`32` isogenic `IFIH1` SC-islets) | `6/6` `INS` cDNA gaps rise in CVB3 (`4.19x` 24h; `1.93x` matched 48h; unmatched Hi/Lo `15.3x`/`7.4x`, narrowing to `+2..+7/151` at 24h and `0..+4/143` at 48h [including zero] after other-gap matching) & CVB4 (`3.34x`; `20.1x` prevalence); AHARIBO `4/4 > 4/4` (`18.92x` layout-collapsed / `14.92x` gene-standardized, descriptive paired `p = 2/16`); live CVB4 `20 vs 0` granule (`1 AA + 19 AB`); 36 bulk non-viral stress runs low (`2/5.52M` vs `8/7.39M`, `0.335x`); separate `GSE237448` snRNA `DMSO` vs `BFA` (`XBP1s` `43.8%->60.4%`) showed the two shared-boundary end-391 sites accounting for the net increase (`39->68`, `18->50`) while the four unambiguous sites fell in aggregate (`21->18`, `0.79x`, although three rose individually); `IFIH1 A946T` elevates `OAS3` (`8.25x`), `OAS1` (`2.13x`), `RNASEL` (`1.77x`) across `16/16` SC-beta contrasts (`OAS2` `15/16` + one `0/0` tie) while `E627*` has `2.0-4.8x` higher `INS` | **Test 2:** Native direct-RNA in `CH1-064` `IFIH1 A946T` vs `E627*` SC-islets or primary islets `+/- RNASEL-KO` (powered for `5-10M` intact `INS` reads/arm) |
| **5. HLA-I Immunopeptidomics** | `84` human DDA searches (`63` distinct files; `250,886` summed 1% PSMs via `Sage 0.14.7`) + `6` separate mouse `NIT-1` files (`PXD041227`) + separate `6`-file `10 h` CVB3 `CaCo-2` competitive screen (`PXD070471`, `1,033,956` usable spectra counted once) | `14/16` positive runs (8 sample groups) of intact `+1`-`CHGA` altORF `GTIRPLGRK` (`PXD045265`); `PXD070471` recovered `161/190` known 6-gene control observations with `0` targets at 1% `q` (`2,953:2,960` primary; `0:5` exploratory `INS`); **0 confirmed junction-spanning peptides** | **Test 4:** Heavy-isotope `AQUA` PRM-MS on 24h CVB + `IFN-alpha`-primed human beta cells & memory/effector T-cell assays |

---

## Repository Contents & Reproducibility

| Path | Role |
|---|---|
| `OI-RES-003-ACADEMIC-PREPRINT.pdf` | Sealed 20-page consolidated academic preprint (Revision 2.6; all figure fonts >= 6.0 pt; 57/57 cited references including 50 unique live-NCBI PMIDs). |
| `publication/template.typ` & `publication/OI-RES-003-ACADEMIC-PREPRINT.body.typ` | Typst layout template and full manuscript source. |
| `publication/make_figures.py` | Regenerates all 6 publication-grade vector PDF figures directly from `audit_tables_r26/`. |
| `publication/build.py` & `publication/audit_pdf.py` | Compiles Typst to PDF, renders page previews, and verifies embedded fonts, margin geometry, character hygiene, and zero host-path leaks. |
| `audit_tables_r26/` | 33 SHA-256-sealed files (32 audit tables, JSON summaries, verified `PXD070471` & `GSE237448` receipts, accession map, and reference ledger + the sealed Revision 2.6 PDF) and `SHA256SUMS.txt`. |
| `verify_preprint_parity.py` | Zero-dependency Python verifier (`-B` and `-B -O` safe, `PYTHONWARNINGS=error`, zero `assert` statements) validating digests, reference citations, PMID uniqueness, receipts, and hygiene. |

### Verify All Digests & Manuscript Parity (Python 3.9+, Standard Library Only)

```bash
PYTHONDONTWRITEBYTECODE=1 PYTHONWARNINGS=error python3 -B -O verify_preprint_parity.py \
  --audit-dir audit_tables_r26 \
  --typ-body publication/OI-RES-003-ACADEMIC-PREPRINT.body.typ
```

### Rebuild Figures & Typeset PDF From Source

```bash
cd publication
PYTHONDONTWRITEBYTECODE=1 uv run --with matplotlib --with numpy python3 -B make_figures.py
PYTHONDONTWRITEBYTECODE=1 python3 -B build.py
```

---

## Primary Data Provenance (Public Archives)
`PRJNA1269731`, `GSE244125`, `GSE122967`, `GSE283221`, `PRJNA1199468`, `GSE158044`, `GSE244176`, `GSE274264`, `GSE247806`, `GSE335464`, `GSE237448`, `SRP646980`, `GSE278756`, `PRJNA703954` (`GSE167223`), `GSE152615`, `GSE251911`, `GSE148058`, `GSE318038`, `ERP125915`, `ERP138297`, `GSE308596`, `SRP573807`, `ERP169152`, `PRJNA1424588` (`SRR37257150-52`), `MSV000087225`, `PXD025499`, `PXD036559`, `PXD042711`, `PXD041227`, `PXD045265`, `PXD055862`, `PXD056070`, and `PXD070471`.

## License
Dedicated to the public domain under **CC0 1.0 Universal**. Full legal text: https://creativecommons.org/publicdomain/zero/1.0/legalcode
