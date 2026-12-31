# Local Langlands comparisons for general linear groups

*Reciprocal cuts, rank change and binary ramification*  
**Komorebi P.** · 30 December 2026 · Expanded research edition v1.1.0

[**Read the 303-page collection**](edition/LocalLanglands-Complete.pdf) · [**Download the full ZIP**](https://github.com/KomorebiP/Local-Langlands-Comparisons/releases/download/v1.1.0/LocalLanglands-Complete-v1.1.0.zip) · [Lean and tables](binary/README.md) · [BibTeX](edition/References.bib) · [Release](https://github.com/KomorebiP/Local-Langlands-Comparisons/releases/tag/v1.1.0)

We ask how to construct a supercuspidal partner whose local factors agree against every prescribed test through half rank. The reading copy binds the original four papers and figure atlas with three later preprints. Parts V–VII are reading labels for this edition. Each paper retains its own theorem numbers.

## Where to start

| Part | Paper | Source and guide |
|:--|:--|:--|
| VII | [Inducing towers and local factors at Swan nine in binary rank eight](binary/output/pdf/Binary-Local-Factors-Swan-Nine-Towers.pdf) | [AMS source](binary/supplement/worktower/Towers.tex) · [Scope](binary/README.md) |
| VI | [Restriction, stability and the binary rank-eight correspondence](binary/output/pdf/Binary-Local-Factors-Extension.pdf) | [AMS source](binary/supplement/workclose/Extension.tex) · [Scope](binary/EXTENSION.md) |
| V | [Short tests and a Fourier reduction for binary rank eight](binary/output/pdf/Binary-Local-Factors-Direct.pdf) | [AMS source](binary/supplement/workdirect/Direct.tex) · [Scope](binary/DIRECT.md) |
| II, illustrated | [Normalized twists of local constants and binary rank-eight comparisons](binary/output/pdf/Binary-Local-Factors.pdf) | [AMS source](binary/publication/tex/Binary-Local-Factors.tex) · [Figures](binary/ILLUSTRATED.md) |

The [original volume](publication/LocalLanglands.pdf) and [its files](research/00-Collection.md) remain unchanged. The original four papers are linked below. We include the 61-page illustrated revision of Paper II separately to avoid printing the paper twice. See the [edition guide](edition/README.md) for earlier versions, corrections and build commands.

## Swan nine

Part VII treats 256 twist-minimal families at rank eight and Swan conductor nine over fields with two residue elements. Tests run through rank four. After 218 families, the argument splits the last 38 into 32 quartic and six weak cases. Sections 16–17 give the inducing towers and two uniform product calculations. Section 15.4 corrects the translation obstruction for the six weak labels in an earlier draft.

The [114 representatives](binary/supplement/worktower/tower.csv) expand to [418 pairs](binary/supplement/worktower/expanded.csv). We verify the orbit partition and the lower target phases. Equality with the octic products is a written argument. The [quartic equations](binary/supplement/worktower/quartic_fields.csv) and [weak equations](binary/supplement/worktower/weak_fields.csv) list candidates. Section 16.5 specifies the selection procedure.

The first proof over the 2-adic field uses equal-characteristic Fourier identities and a geometric product formula. The second uses a global comparison. Both rely on earlier results including lower pair laws. A construction from exclusively local foundations for all ranks remains open.

## Checking the expanded edition

The [expanded Lean project](binary/publication/lean/BinaryLL.lean) contains **535 public theorems across 38 modules**. This count includes the original 350. [WeakFields](binary/publication/lean/BinaryLL/WeakFields.lean) adds 18 theorems on the coefficient recursion, Artin–Schreier identity and Frobenius computations. See the [clean build](binary/publication/evidence/build.txt) and [axiom report](binary/publication/evidence/axioms.txt). The formal results cover selected steps. They leave the representation theory, geometric inputs and full local-factor comparison to the manuscript.

With Python 3.12, then Lean and Lake 4.34.1, run from the repository root

~~~sh
python -B edition/verify.py
python -B binary/publication/verify.py --clean
~~~

The first command checks inventories, regenerates the tower source in memory, compares the finite tables and cross-checks the shared Lean files. The original projects also require Lean 4.24.0. Their instructions follow below.

We used AI assistance in research, drafting, formalization and internal review. These are research preprints awaiting independent human peer review.

---

## Original four-paper edition · v1.0.0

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
