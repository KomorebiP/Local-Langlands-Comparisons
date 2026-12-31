# Rank-eight local Langlands comparisons and a Fourier identity for local factors

Komorebi P. · December 30, 2026 · Research revision for review

[Read the addendum](../output/pdf/LowerLayers.pdf) · [AMS source](LowerLayers.tex) · [Original paper](../output/pdf/ReciprocalCuts.pdf) · [Original statement of the four inputs](../inputs/LowerLayers.md) · [Replay log](verification.log)

## Reading the illustrated revision

The PDF bookmarks include a **Guide to the figures**. Each bookmark opens the relevant construction. The numbering of the theorems and equations is unchanged.

| Pages | Figures | Calculation to follow |
|---|---|---|
| 2–3 | 1–2 | Follow a centered twist around a circle, then read the three possible pair conductors from the last Fourier step. |
| 5 | 3 | Multiply the marked row and column to obtain the marked entry of the squared operator. |
| 8, 10 | 4–5 | Regroup the coordinates, then follow the forced zero column to the determinant shell and its phase. |
| 11, 14–15 | 6–8 | Pass to the cubic cover, cancel opposite eighth roots in two 64-term sums and count permutations in the reverse unit. |
| 18 | 9 | Track the rank and Swan conductor when a quartic probe becomes a line. |
| 19–20 | 10–11 | Distinguish the cumulative count of families from the number of centered rows over those families. |

The additions explain the same conditional comparison as the preceding edition. The original paper, companion, notes on local inputs and Lean sources retain their earlier contents.

## What changes

We study the complex comparison over nonarchimedean local fields with exactly two residue elements. For each rank-eight irreducible Weil row we seek a single supercuspidal partner, preserving the determinant as central character and respecting unramified twists. The tests are all prescribed irreducible rows of ranks one through four, of arbitrary conductor. We compare ordinary local factors, including the spectral variable. In the table the lower Swan is the conductor before twisting by the ground break-one line.

| Lower Swan | Inertial families | Already in Corollary 19.1 | Additional | Where we give the argument |
|---|---:|---:|---:|---|
| 2 | 5 | 0 | 5 | Addendum §§2–4 |
| 5 | 16 | 0 | 16 | [Cubic cover](five/Proof.tex) and [verification](Five.md) |
| 4 | 73 | 3 | 70 | [Half-level comparison](Four.md) |
| 6 | 98 | 0 | 98 | [Seven tests](Six.md) and the four supporting proofs below |
| **Total** | **192** | **3** | **189** | Addendum §7 |

Theorem 1.1 and Corollary 1.2 give 9,156 families with the inputs of the main paper. Proposition 7.1 also uses the local calculations in the accompanying notes and gives the conditional count 9,324. The original 9,135 already include three families at lower Swan four. The full set of 291 scalar preimages is therefore 102 + 189. This revision preserves the earlier papers and their explicit assumption records as written.

Theorem 6.1 is an arithmetic identity in arbitrary unequal ranks over the binary Laurent series field for positive slopes below one. It gives a common normalization for standard and tensor roots after one Fourier transform, even when the conductor drops. The identity is proved from the cited Fourier recursion, tame twisting and standard-power results. We transfer only the original low-slope rows for the applications in mixed characteristic.

## What the Swan-six calculation needs

* [Seven tests and the determinant formula](Six.md) gives the reduction, the comparison on the 48 families with full quartic Swan, and the arithmetic calculation on the 22 other induced families.
* [The induced contact cases](Contact22.md) gives the split evaluation on the latter 22, including the two-dimensional action.
* [The quadratic calculation](Quadratic.md) uses only rank two after Fourier transform to evaluate the 28 arithmetic families with trivial unramified stabilizer. The exponent of the first odd normalized square at pair Swan 19 includes the fourth power of the standard root, since the recorded denominator is the first power.
* [The twelve split families](Contact12.md) and [the sixteen split families](Contact16.md) supply the corresponding split calculations at critical indices one, three and five. We compare all normalized readings on the same row before choosing any of the eight centered lifts.

The calculations of [the 48](six/induced.py), [the 22](six/joint22.py) and [the 28](six/joint.py) permit comparison of the formulas independently of the earlier rank-eight tables. The last two programs use no stored phases. In the first, the equations for individual probes are checked before the additional archived multiset comparison. [The orbit check](six/check.py) then tests recovery and equivariance on the stored 504 centered records.

## Hypotheses and review status

We rely on the lower correspondences of [Ueda's reduction](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf) through rank three, including PP1–PP3 there, and the compatible [quartic construction](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf). We use the local counts, type theory, projectors and flag integrals, local converse, Fourier and product formulas, and close-fields transfer specified in the main paper and the individual notes. In particular the contact arguments need the asserted occurrence and behavior of the types on the relevant weak subgroups. The additional depth-zero calculation is identified in Contact22. The finite checks establish consequences of the formulas. Identifying these formulas with actual local integrals is part of the written argument.

We checked the change of variables, signs, orbit counts and assembly. Separate agent reviews examined the Swan-five proof, both orders of the Fourier identity and the weak Whittaker calculations of Four §§5 and 6.4. This was an internal review with shared inputs. The sources, the complete Swan-four field reductions and all moving integrals in the Swan-six notes have not had a full independent audit. The highest priority for a referee is to check the received R hypotheses against the precise subgroups and translated vectors in those notes. No priority claim or unconditional all-rank result is made. The finite table also involving ranks five to seven still needs the separate lower system specified in Corollary 19.3 of the original paper. Pairs of two new rank-eight rows are outside the conclusion.

## Reproduction

From the root of the extracted archive use Python 3.12 with assertions enabled and Lean 4.24.0. The PDF option also uses Tectonic.

~~~text
python -B closure/verify.py --pdf
python -B closure/verify.py --finite-only
~~~

The first command builds the three new modules in a temporary directory, replays their compiled constants in a fresh Lean environment importing Init and Std, runs eleven finite checks and compiles the paper. The second runs just the finite checks and the manifest check. The reference log records the successful build. The original paper has a separate verifier and the companion has its own toolchain.

The [figure checks](illustrations.py) reconstruct the signed matrices, the two histograms and the permutation counts and regroup the recorded quartic conductors. Run `python -B closure/illustrations.py` to compare those results with the TeX inputs for Figures 3, 7, 8 and 11. The last check uses the [98 recorded families](../companion/supplement/swan-six-unequal.csv) as data. Section 8 describes the scope of verification.

| Lean module | Scope |
|---|---|
| [SwanTwo](SwanTwo.lean) | Periodic displacements, parity deduction, centered signature bijection and twist action |
| [SwanFive](SwanFive.lean) | Inverse relabeling, standard power, cubic separation and centered shifts |
| [Fourier](Fourier.lean) | Integer coefficients in the two Fourier orders and at quartic contact |
| [KernelCheck](KernelCheck.lean) | Replay checker adapted from the original verifier, with no compiler companion exceptions |

The three modules have 20 named theorem statements. The replay counts also include generated declarations. The arithmetic geometry, representation theory and local integral proofs remain outside Lean.
