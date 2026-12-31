# Local Langlands comparisons for general linear groups

**Komorebi P.** · 30 December 2026 · Collected preprints

[Read the collected volume](LocalLanglands.pdf) · [Electronic supplement](LocalLanglands-Sources.zip) · [Standalone TeX](LocalLanglands-TeX.zip) · [Abstract and metadata](Deposit.md) · [BibTeX](References.bib)

The [collected volume](LocalLanglands.pdf) opens with linked contents and a two-page introduction. It has separate bookmarks and page labels for each paper. A reference such as IV, Theorem 7.1 refers to the fourth paper's own numbering. The header on each page of the visual guide links to the original figure.

## Individual papers

| Part | Document | Volume pages |
|---|---|---:|
| I | [Reciprocal cuts and joint moments of local factors in the local Langlands correspondence for general linear groups](Papers/ReciprocalCuts.pdf) | 3–90 |
| II | [Normalized twists of local constants and binary rank-eight comparisons](Papers/Binary-Local-Factors.pdf) | 91–139 |
| III | [Rank-eight local Langlands comparisons and a Fourier identity for local factors](Papers/LowerLayers.pdf) | 140–160 |
| IV | [A split rank change for local Langlands comparisons at unequal slopes](Papers/RankChange.pdf) | 161–172 |
| A | [Local Langlands in 21 figures](Papers/LocalLanglandsFigures.pdf) | 173–193 |

## Where to find the latest conclusions

**Rank eight.** Start with III, Corollary 1.2 and Proposition 7.1. The first gives 9,156 families under the inputs of I, including the prescribed lower comparisons. The second uses further Swan-four and Swan-six local calculations to reach the conditional total of 9,324. Paper II uses a different treatment of the same families. The totals overlap completely.

**Rank change.** Start with IV, Theorem 1.1 and Figure 2. The example shows the sign correction on the two field lines. Theorem 5.2 and Corollary 6.2 give the odd-rank application, including rank nine at Swan seven. Theorem 7.1 and Corollary 7.2 recover the level-one polynomial in every binary rank under the lower comparison hypotheses. This discharges the regular-digit input of the plus family in I. Other local and lower-rank assumptions remain in force.

## Electronic supplement

Extract [the source archive](LocalLanglands-Sources.zip) and start with `00-Collection.md`. It identifies the current statements and relates them to the earlier guides. The directory `standalone` contains the four papers, the visual guide and the introduction as separate self-contained TeX sources. Each main document uses its own filename. The [small TeX archive](LocalLanglands-TeX.zip) contains just those six files.

From the extracted root, run `python -B collection/verify.py --inventory-only` to check the file hashes. The full check uses Python 3.12 with PyMuPDF, Tectonic, Lean 4.24.0 and Lean 4.34.1. The instructions in `00-Collection.md` describe the two toolchains, the scope of the proofs and the command to rebuild the volume.

[Reference runs](Verification.txt) · [Full run from the extracted source archive](Reproduction.txt) · [Release checksums](SHA256SUMS.txt)

These are research preprints. The formal checks cover selected arguments and implications under stated hypotheses. The assembly of the local analytic and geometric results remains subject to independent mathematical review.
