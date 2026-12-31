# Normalized twists of local constants and binary rank-eight comparisons

**Komorebi P.** · Preprint and formal companion · 30 December 2026

[Read the paper](output/pdf/Binary-Local-Factors.pdf) · [Results and limitations](publication/RELEASE.md) · [Source](publication/tex/Binary-Local-Factors.tex) · [Lean and tables](publication/README.md)

**Illustrated edition, 61 pages.** Read [the new argument and its scope](IDENTIFICATION.md). Theorem 15.1 on page 49 uses established local Langlands, including rank eight, to identify the partners for all 9,324 unramified twist families of rank eight and Swan eight over residue field of order two. Tests of ranks one through four may have any conductor. The separate direct argument in Corollary 14.5, page 48, retains the Section 8.2 assumptions. Theorem 1.1 is the normalized transfer result. Section 16 describes the reach of formal verification.

## Fourteen figures

The [guide on page 60](output/pdf/Binary-Local-Factors.pdf#page=60) links each question to the corresponding figure. All diagrams are vector drawings typeset with the paper. Their [editable TeX sources](publication/tex/fig-guide.tex) share a [common style](publication/tex/fig-style.tex). The new examples include the two phases on page 3, the masks 283 and 379 on page 20 and the inverse from 1,350 rows on page 36. The [figure checks](publication/check_figures.py) verify the arithmetic separately. The original hypotheses and formal project are unchanged.

## Reproduce the edition

From this directory with Python 3.12, the pinned Lean and Lake 4.34.1 toolchain and Tectonic available, run

~~~text
python -B check_files.py
cd publication
python -B check_figures.py
python -B verify.py --clean
tectonic --keep-logs --outdir ../output/pdf tex/Binary-Local-Factors.tex
~~~

Check the distributed hashes before generating new files. To keep the original PDF intact, change the output directory to a separate existing directory. The time stamp and PDF identifier can change on a new build. Tectonic may download its TeX bundle on first use. The Lean tests use only the standard library and the Python checks need no third-party packages. Keep Python assertions enabled. The verification command runs the data, boundary and induction checks, builds Lean from source, checks the audit list and reads the axiom report for all 365 public theorems.

For the two historical experiments, start again at the root and run

~~~text
cd supplement
python -B s7_checks.py
python -B s7q_checks.py
~~~

These earlier experiments have a separate scope described in the [reader’s guide](publication/RELEASE.md). The [build log](publication/evidence/build.txt) records the current formal run.

## Supporting calculations

The mathematical notes cited in the bibliography are supplied as Markdown.

* The earlier inputs begin with [the inventory](supplement/S8-orbits.md), [assembly through Swan seven](supplement/S7q-assembly.md), [Fourier calculation](supplement/S7-fourier.md), [reciprocity](supplement/S7-reciprocity.md), [upper tests](supplement/S7-upper.md) and [dyadic transfer](supplement/S7q-twists.md).
* The new rank-eight calculations are indexed by [degree eight](publication/DEGREE-EIGHT.md), [quartic digits](publication/WILD675.md) and [quadratic digits](publication/WILD288.md).
* For the matching case read [arithmetic](publication/S82-arithmetic.md) and [the two integrals](publication/S82-coincident.md) alongside Section 14.

The supplement contains reading copies of earlier drafts. Their dates, first-person voice, past open questions and provisional conclusions belong to their respective stages. The paper and reader’s guide give the current claims. Earlier run manifests, unrelated working papers and nested archives are omitted. References to omitted working files are plain text. The hash list covers this edition.
