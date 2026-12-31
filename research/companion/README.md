# Normalized twists of local constants and binary rank-eight comparisons

**Komorebi P.** · Preprint and formal companion · 30 December 2026

[Read the paper](output/pdf/Binary-Local-Factors.pdf) · [Results and limitations](publication/RELEASE.md) · [Source](publication/tex/Binary-Local-Factors.tex) · [Lean and tables](publication/README.md)

Theorem 1.1 is the normalized transfer result. For the rank-eight application, begin with the assumptions in Section 8.2 and the combined statement in Corollary 14.5, page 46. This is a conditional comparison of local factors for 9,324 unramified twist families over fields with residue field of order two. All test conductors are allowed in ranks one through four. Section 15 states the reach of formal verification.

This illustrated edition adds eight vector figures. The PDF bookmarks include a guide to them. In this paper the subscript on the binary unit group gives the truncation exponent. In *Reciprocal cuts* it gives the last retained degree.

## Reproduce the edition

From this directory with Python 3.12, the pinned Lean and Lake 4.34.1 toolchain and Tectonic available, run

~~~text
python -B check_files.py
cd publication
python -B verify.py --clean
tectonic --keep-logs --outdir ../output/pdf tex/Binary-Local-Factors.tex
~~~

Check the distributed hashes before generating new files. To keep the original PDF intact, change the output directory to a separate existing directory. The time stamp and PDF identifier can change on a new build. Tectonic may download its TeX bundle on first use. The Lean tests use only the standard library and the Python checks need no third-party packages. Keep Python assertions enabled. The verification command runs the data and boundary checks, builds Lean from source, checks the audit list and reads the axiom report for all 350 public theorems.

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
