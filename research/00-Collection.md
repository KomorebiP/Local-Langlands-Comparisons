# Local Langlands comparisons for general linear groups

*Reciprocal cuts, rank change and binary ramification*

**Komorebi P.** · Collected preprints · 30 December 2026

This is the entry point for the four-paper edition. Each paper retains its original numbering. We use Roman numerals for the papers, followed by the local theorem or page number. The [two-page introduction](collection/Introduction.pdf) gives the problem, the reading order and the scope of the claims. [BibTeX entries](collection/References.bib) are included for the collection and each preprint.

| Paper | PDF and source | Main question |
|---|---|---|
| I | [Reciprocal cuts and joint moments](output/pdf/ReciprocalCuts.pdf) · [TeX](standalone/ReciprocalCuts.tex) | Which local factors reduce to a determinant and what do joint moments recover? |
| II | [Normalized twists of local constants](companion/output/pdf/Binary-Local-Factors.pdf) · [TeX](standalone/Binary-Local-Factors.tex) | How does the normalized comparison transfer between characteristics? |
| III | [Rank-eight comparisons and a Fourier identity](output/pdf/LowerLayers.pdf) · [TeX](standalone/LowerLayers.tex) | Which lower Swan conductors enter the scalar families, and how does one Fourier step change the factors? |
| IV | [A split rank change at unequal slopes](output/pdf/RankChange.pdf) · [TeX](standalone/RankChange.tex) | How can we lower the rank and recover the level-one polynomial from the smaller comparisons? |
| A | [Local Langlands in 21 figures](output/pdf/LocalLanglandsFigures.pdf) · [TeX](standalone/LocalLanglandsFigures.tex) | A visual route through I and II. Papers III and IV have eleven and five additional figures. |

## Which statements to use

Start with the [rank-change guide](closure/Extension.md) and [rank-eight guide](closure/README.md) for the latest implications. The earlier [main guide](README.md) and [companion guide](companion/README.md) document the assumptions of those editions. The following results update their open items.

* **Rank eight and Swan eight.** Paper I, Corollary 19.1, treats 9,135 families. Paper III, Theorem 1.1 and Corollary 1.2, supply the Swan-two and Swan-five steps under the same inputs, reaching 9,156. Proposition 7.1 incorporates 70 additional families at Swan four and 98 at Swan six. The total of 9,324 remains conditional on the stated lower correspondences, type realizations and local calculations. The companion treats that same population. The comparison allows all test conductors in ranks one through four. It makes no assertion about pairs of two new rank-eight rows.
* **Level-one polynomials.** Paper IV, Theorem 7.1 and Corollary 7.2, remove the separate digit assumption for binary residue fields under the stated lower comparisons and endpoint formulas. This applies to the plus construction at Swan n − 1 in Paper I and to the odd-rank step at Swan n − 2 in Paper IV.
* **Rank nine and Swan seven.** The count of 64 families is a separate application. It requires the lower system through rank four, a quadratic correspondence over the binary Laurent series field and the local results in IV, Theorem 5.2 and Corollary 6.2. Figure 3 lists six rank and Swan pairs at five slopes.
* **Limits.** General equal-slope collisions, unrestricted noncoprime rank changes, further lower systems and more general residue fields remain open in this program. No claim of a complete local construction, priority or independent human peer review is made.

For the rank-eight local inputs see [the original assumptions](inputs/LowerLayers.md), the [Swan-four calculation](closure/Four.md), [field reductions](closure/FieldFour.md), [Swan-six comparison](closure/Six.md), [reverse integrals](closure/WeakSix.md) and [induced contacts](closure/InducedSix.md). The local count cited in IV is in [Geometry-route, §1](inputs/Geometry-route.md).

## Reproducing the edition

Use Python 3.12 with assertions enabled, PyMuPDF, Tectonic with its TeX resources, Lean 4.24.0 for I, III and IV, and Lean 4.34.1 for II. Run from the extracted root. The first command needs only Python. In the second command replace each toolchain directory with its local bin directory.

~~~text
python -B collection/verify.py --inventory-only
python -B collection/verify.py --main-bin PATH_TO_LEAN_4_24_BIN --companion-bin PATH_TO_LEAN_4_34_1_BIN
~~~

The full command checks the original calculations and formal projects, builds the addenda and reruns the historical checks. It also compiles the six standalone TeX documents in a temporary directory, compares page text and rendering, and builds and checks the collected volume. Use the same command with `--edition-only` for the TeX and PDF checks alone. Differences in the TeX resources, PDF renderer or fonts can affect pixel comparison. To save the collected PDF from the supplied component PDFs, run `python -B collection/assemble.py`. The default destination is `LocalLanglands.pdf` in the extracted root.

| Formal project | What the reference build checks |
|---|---|
| [I](formal/Scope.md) | 18 modules, 202 explicit theorem declarations including private helpers. The kernel replay covers 1,060 constants. The seven compiler-generated executable companions omitted from replay are listed in the log. |
| [II](companion/publication/README.md) | 350 public theorems across 23 modules, including checks of dependencies and tables. The generation module is shared with I. |
| [III and IV](closure/Extension.md) | 75 named theorems across six modules. The kernel replay covers 458 declarations, including generated ones. The interpolation proof includes an explicit inverse. |

These counts use different conventions and overlap. We do not add them. The formal proofs cover selected arguments and implications under hypotheses. The representation theory, geometry and local integrals require mathematical review.

[Reference runs](collection/Verification.txt) · [Collection manifest](COLLECTION-SHA256.txt) · [Main inventory](SHA256SUMS.txt) · [Rank-eight inventory](closure/SHA256SUMS.txt) · [Rank-change inventory](closure/EXTENSION-SHA256.txt)

## Editorial record

We retained all 401 entries of the illustrated rank-eight release unchanged. For Paper IV we clarified which field carries the quadratic basis in the example, distinguished the change-of-base primes from derivatives, identified the six test bidegrees, specified the reciprocity convention, pointed to the full-chain strict-character input and added figure bookmarks. The equations, assumptions and conclusions are unchanged. The collection adds an introduction, individual self-contained TeX files, navigation, a build script and a unified inventory. The earlier guides and transcripts retain their original context.

We used AI assistance in research, drafting, formalization and internal review. The source and verification files are supplied for scrutiny. The authorship credit is Komorebi P.
