# Local Langlands comparisons for general linear groups

*Reciprocal cuts, rank change and binary ramification*  
**Komorebi P.** · 30 December 2026 · Four collected preprints

[**Read the 193-page collection**](publication/LocalLanglands.pdf) · [**Download the complete ZIP**](https://github.com/KomorebiP/Local-Langlands-Comparisons/releases/download/v1.0.0/LocalLanglands-Publication.zip) · [Browse the proofs and data](research/00-Collection.md) · [Cite the collection](publication/References.bib)

We ask whether local methods can construct a single supercuspidal partner for an irreducible Weil representation so that its local factors agree against **every prescribed test through half rank**. The papers study the dependence among these tests, the effect of a Fourier transform on their factors, and a change of rank on the split side.

The collected volume opens with linked contents and a guide to the results. Each paper keeps its own page numbers and theorem numbers.

## The papers

| Part | Paper | Self-contained source |
|:--|:--|:--|
| I | [Reciprocal cuts and joint moments of local factors in the local Langlands correspondence for general linear groups](publication/Papers/ReciprocalCuts.pdf) | [TeX](research/standalone/ReciprocalCuts.tex) |
| II | [Normalized twists of local constants and binary rank-eight comparisons](publication/Papers/Binary-Local-Factors.pdf) | [TeX](research/standalone/Binary-Local-Factors.tex) |
| III | [Rank-eight local Langlands comparisons and a Fourier identity for local factors](publication/Papers/LowerLayers.pdf) | [TeX](research/standalone/LowerLayers.tex) |
| IV | [A split rank change for local Langlands comparisons at unequal slopes](publication/Papers/RankChange.pdf) | [TeX](research/standalone/RankChange.tex) |
| A | [Local Langlands in 21 figures](publication/Papers/LocalLanglandsFigures.pdf) | [TeX](research/standalone/LocalLanglandsFigures.tex) |

[All six standalone TeX files](publication/LocalLanglands-TeX.zip) · [Full electronic supplement](publication/LocalLanglands-Sources.zip) · [Abstract and classification](publication/Deposit.md)

## Results and assumptions

**Rank eight.** Over a local field with two residue elements, Paper I covers 9,135 inertial families at rank eight and Swan conductor eight under its local inputs. Paper III adds five and sixteen families at lower Swan conductors two and five. The final 168 use additional calculations at four and six.

$$
9{,}135 + 5 + 16 + (73-3) + 98 = 9{,}324.
$$

The full count is conditional on the prescribed lower correspondences, type realizations and local calculations. The comparison allows every test conductor in ranks one through four. Paper II treats the same population. See [the rank-eight guide](research/closure/README.md) and [the proof of the conditional assembly](research/closure/Assembly.tex).

**Rank change.** Paper IV changes the base prime from $t$ to $u=t\beta$ for coprime rank $n$ and Swan conductor $0<v<n$ over the binary Laurent series field. The new rank is $n-v$. In the application to odd $n\ge5$ with $v=n-2$, it is two. The case $(n,v)=(9,7)$ contributes a separate 64 families under the stated lower and quadratic comparisons and local inputs.

**Recovery at level one.** A quadratic twist gives a second reading of a binary polynomial. The two readings and the center determine the polynomial, including repeated digits. Theorem 7.1 and Corollary 7.2 of Paper IV remove a separate polynomial assumption in two induction steps. See [the latest scope guide](research/closure/Extension.md) and [the two-point argument](research/closure/TwoPoints.tex).

A general local construction in all ranks and levels remains open in this program.

## Lean and reproducibility

| Project | Toolchain | Reference checks |
|:--|:--|:--|
| [Paper I](research/formal/Scope.md) | Lean 4.24.0 | 18 modules, 202 explicit theorem declarations including private helpers, 1,060 constants replayed |
| [Paper II](research/companion/publication/README.md) | Lean 4.34.1 | 350 public theorems across 23 modules, certificate and table checks |
| [Papers III and IV](research/closure/Extension.md) | Lean 4.24.0 | 75 named theorems across six modules, 458 declarations replayed |

The projects share some material and use different counting conventions. Lean covers selected arguments and conditional implications. The representation theory, geometry and local integrals remain written proofs.

For a quick check from the repository root, run

~~~sh
python -B research/collection/verify.py --inventory-only
~~~

For full reproduction, see the [build instructions](research/00-Collection.md#reproducing-the-edition), [reference runs](publication/Verification.txt), [clean extraction transcript](publication/Reproduction.txt) and [checksums](publication/SHA256SUMS.txt). The source tree is laid out exactly as in the electronic supplement. The latest guide in that tree is [00-Collection.md](research/00-Collection.md).

## Citation and review

Komorebi P., *Local Langlands comparisons for general linear groups. Reciprocal cuts, rank change and binary ramification*, collected preprints, 30 December 2026, 193 pp. [BibTeX for the collection and each paper](publication/References.bib).

We used AI assistance in research, drafting, formalization and internal review. These preprints have not undergone independent human peer review.
