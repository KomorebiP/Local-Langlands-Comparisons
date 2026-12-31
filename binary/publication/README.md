> This guide describes the original 350 results. See the [current scope and verification commands](../README.md) for the expanded Lean project.

# Normalized twists of local constants and binary rank-eight comparisons

Komorebi P. · Research manuscript and formal companion · 30 December 2026

[61-page manuscript](../output/pdf/Binary-Local-Factors.pdf) · [AMS source](tex/Binary-Local-Factors.tex) · [Build](evidence/build.txt) · [Axiom report](evidence/axioms.txt) · [Previous research checkpoint](../supplement/START-DYADIC.md)

[Final 288 families and scope](WILD288.md) · [936 centered lifts](data/wild-quartic.csv)

[Quartic digits with wild quadratic residuals](WILD675.md) · [1,350 centered lifts](data/wild-quadratic.csv)

[Full degree-eight result, assumptions and formulas](DEGREE-EIGHT.md) · [7,650-row table](data/full-degree-eight.csv)

## Figures

A [guide](../output/pdf/Binary-Local-Factors.pdf#page=60) links fourteen questions with the diagrams. All drawings use native TikZ with the shared [figure style](tex/fig-style.tex). Edit the individual fig-*.tex files in the same folder as the main source. See the new [arithmetic checks](check_figures.py) and [recorded results](evidence/figures.txt). The latter check examples and draw on the three Swan-eight tables and the calculations in the paper. The original formal verification is unchanged.

## What is proved where

The manuscript gives a proof of transfer of a dimension-zero normalized twist when the twisting line meets or exceeds the truncation length. Proposition 6.2 gives the conditional comparison below level one. Section 8.2 states the hypotheses for Corollary 14.5 on page 48, which combines all six cases of the Swan-eight comparison. Neither the manuscript nor the code claims an independent construction in every rank. Paper XI's H1–H4 realization and the H5 comparison for the same candidate are separate obligations.

* **Section 5** gives a half-rank generating set and the exact minimum number of evaluations of a primitive character of the binary group of length \(2h\). The minimum is \(h-1\), allowing adaptive point queries. The proof uses factorization, digit correction and the quadratic characters.
* **Sections 6 and 7** give a filtered coefficient sum, the three-value decoder and an obstruction even with the standard root supplied. For \(n=8\), the eight primitive quadratic characters all allow root one. Two adaptive evaluations give at most four transcripts on this set. Three particular probes recover the family. This is a statement in a specified model of character queries.
* **Section 9** computes the break-two character test on unramified line rows with the stated center and principal-unit action. The extra factor \(Q(D)^{-1}\) comes from the polar form of a finite Gaussian weight. The argument covers the endpoint omitted by strict twisting.
* **Sections 10–12** give a conditional comparison on the entire interval of levels above one and at most two. The first test is rank two and Swan three. The general proof uses the split integral, trace duality and a tower of unramified extensions of degrees 5, 10, 20 and 40. [Theorem and notation](tex/norm-descent.tex) · [Integral and detector](tex/split-integral.tex) · [Descent](tex/residue-tower.tex).
* **Section 13** constructs the quartic-digit partner with wild quadratic residual, compares the disjoint tests and evaluates the matched pair of Swan 28. The [conditional proof](tex/wild-quadratic.tex) also gives a finite inverse from the matching orbit, a squared line value and two quartic phases.
* **Section 14** compares all 288 wild quartic interiors. The [proof](tex/wild-quartic.tex) uses the [arithmetic calculation](S82-arithmetic.md) and [two interior integrals](S82-coincident.md) for the full cases, with a separate repeated-class calculation for eighteen families.
* **Section 15** [identifies the partners](tex/identification.tex) using the established correspondence, unramified induction and a finite selection rule. [Scope and reviews](../IDENTIFICATION.md).
* **Section 16** specifies which proof steps have Lean counterparts. The field realizations, Fourier sheaves, local functional equations, applications of type theory and construction of the smaller partners have not been formalized.

## Reproduce

Use Python 3.12 or later, Lean and Lake 4.34.1, and Tectonic for the paper. There are no external Lean packages or Python package dependencies for these checks. The Lean toolchain file is pinned. Start in the publication directory.

~~~text
python -B check_figures.py
python -B verify.py --clean
tectonic --keep-logs --outdir ../output/pdf tex/Binary-Local-Factors.tex
~~~

The first command checks the CSV translation, the boundary and induction sums and the audit list, builds the project from source and checks every listed public theorem. The distributed evidence was captured with the additional flag `--record`. On a memory-constrained Windows machine the build can use `$env:LEAN_NUM_THREADS = "2"` before invocation. The build was tested with this setting. To run just Lean, from the lean directory use the following commands.

~~~text
lake build
lake env lean Audit.lean
~~~

The project contains 365 public theorems in 25 modules. Lean reports only the standard dependencies `propext`, `Classical.choice` and `Quot.sound`. Forty-four public theorems use no axioms, including `BinaryLL.Certificate.checked`. The report covers the public theorems listed in [Audit.lean](lean/Audit.lean). It makes no claim about the truth of external hypotheses.

| Module | Lean result and boundary |
|---|---|
| [Twists](lean/BinaryLL/Twists.lean) | Finite sums, comparison with a marked prime factor, selection, cross product and ratio, with explicit conditions on the charts. See [details](notes-twists.md). |
| [Generation](lean/BinaryLL/Generation.lean) | Constancy of a truncated invariant under binomial and trinomial moves, for all lengths \(s\le2h+1\). The paper supplies polynomial factorization. |
| [Minimal](lean/BinaryLL/Minimal.lean) | Counting argument for a binary transcript. The direct decomposition of the unit group is in the paper. |
| [Optimal](lean/BinaryLL/Optimal.lean) | Two adaptive probes fail for eight distinct valid tuples with a common standard root, even for arbitrary products of generators. |
| [Fourier](lean/BinaryLL/Fourier.lean) | Full and filtered Walsh sums including the sign. The paper identifies their polynomial variables. |
| [Bounds](lean/BinaryLL/Bounds.lean) | Slope inequalities, numerical ramification branches and odd-degree descent arithmetic. See [details](notes-bounds.md). |
| [Decoder](lean/BinaryLL/Decoder.lean) | Acceptance, rejection, inversion and indexed coverage, plus implications from the generator formulas. See [details](notes-decoder.md). |
| [Certificate](lean/BinaryLL/Certificate.lean) | Embedded data for 64 families and 512 centered lifts, all seven probe columns and the lower formulas. The [generator](generate_certificate.py) connects the provided CSV bytes to Lean source. |
| [Gauss](lean/BinaryLL/Gauss.lean) | Translation and comparison of two sums given the polarization identities, matched shift values and nonzero denominators for ratios. |
| [Quartic](lean/BinaryLL/Quartic.lean) | Three binary coefficients, degree-one and degree-two probes, and polynomial products on multisets. |
| [SwanThree](lean/BinaryLL/SwanThree.lean) | The rank-two phase, determinant sign and numerical bounds, under explicit character hypotheses. |
| [Jet](lean/BinaryLL/Jet.lean) | Five binary coefficients, unique cyclic coordinates and reconstruction from three specified values. |
| [TraceSpan](lean/BinaryLL/TraceSpan.lean) | Separation of linear, cubic and fifth trace moments over finite characteristic-two fields of size greater than 16. |
| [Descent](lean/BinaryLL/Descent.lean) | Three quadratic steps and inversion of the fifth power on eighth roots. Requires the norm maps, generation and calibration hypotheses. |
| [Octics](lean/BinaryLL/Octics.lean) | Factor checks for the thirty masks, exact enumeration of the 7,650 mask and tame-index pairs, and their polynomial exponents. |
| [Application](lean/BinaryLL/Application.lean) | The conditional descent and readout for every row, including the rank-two Swan-three specialization. |
| [Wild675](lean/BinaryLL/Wild675.lean) | Explicit four-bit field arithmetic, the joint Frobenius action and the bijection of 675 indices with orbits of triples. |
| [WildSign](lean/BinaryLL/WildSign.lean) | Comparison of disjoint phases in characteristic two, allowing repeated digits, descent of the arguments and the logarithmic derivative identity. |
| [WildLift](lean/BinaryLL/WildLift.lean) | Reconstruction of the centered quadruple in the observation model for every index from 0 through 1349. |
| [WildMatch](lean/BinaryLL/WildMatch.lean) | Equality of the finite split and arithmetic expressions at coincidence for either prime bit, followed by the centered inverse. |
| [WildQuartic](lean/BinaryLL/WildQuartic.lean) | Inventory of 288 families, 936 centered lifts and separation within each family from conductor inputs. |
| [QuarticBridge](lean/BinaryLL/QuarticBridge.lean) | Trace identity for arbitrary disjoint lists, two four-probe generating systems for the 64 truncated units and character calibration. |
| [QuarticGraph](lean/BinaryLL/QuarticGraph.lean) | Orthogonality and positivity for the reduced graph sum, opposite-sign cancellation and shift inequalities. |
| [BoundedRule](lean/BinaryLL/BoundedRule.lean) | Numerical counts, strict cutoff arithmetic and uniqueness from stability and separation. |
| [InductionSign](lean/BinaryLL/InductionSign.lean) | Hyperbolic and norm sums on the residue spaces. The [matrix calculation](check_induction.py) checks 172 traces independently. |

The [degree-eight checker](check_degree_eight.py) regenerates the new CSV and compares it byte for byte. It verifies all full digits and all four possible values of the normalized quadratic probe. The [boundary check](evidence/boundary.txt) compares every residue digit in degree eight in two representations and directly sums matrices through size four. [Earlier rank-eight replay](evidence/s7_checks.txt) and [dyadic replay](evidence/s7q_checks.txt) were run on an extraction of the prior archive. Reproduce these from the [supplement](../supplement/HISTORY.md) directory with `python -B s7_checks.py` and `python -B s7q_checks.py`. The 21 parameter cases in the latter script test finite identities. They do not certify the strict ramification bound in Theorem 1.1 for each tower.

## The direct argument at rank eight and Swan eight

Here a family means an orbit under unramified twists. Complete coverage in this table means the **proposed comparison** for every irreducible test of ranks one through four and unrestricted conductor. All entries depend on the indicated earlier inputs. They are mathematical arguments for external review. Counts are arithmetic counts, with no inference of a correspondence from the counts alone.

| Leading orbit | Residual case | Families | Scope of the proposed proof |
|---|---|---:|---|
| 1 | All | 291 | All tests by moving the [scalar twist](../supplement/S8-orbits.md) to the smaller partner. |
| 2 | Tame | 60 | All tests using the [determinant correction](S8-replacement.md) and [common-orbit calculation](S8-equal.md). |
| 4 | Tame | 360 | All tests by the determinant-adjusted replacement, the two-step descent and the earlier equal-level argument. |
| 8 | Tame | 7,650 | All tests by the three-step descent together with the earlier outer and equal-level arguments. |
| 4 | Wild | 675 | All tests under the [Section 13 inputs](WILD675.md), including the matching quartic for each orbit. |
| 2 | Wild | 288 | All tests under the [Section 14 inputs](WILD288.md), with 270 full and 18 repeated cases. |

The proposed all-conductor range now comprises **9,324 of 9,324** families. Read [the combined argument](DEGREE-EIGHT.md) with the [outer ranges](S8-outer.md), [equal-level calculation](S8-equal.md), [replacement](S8-replacement.md) and [break-two calculation](S8-boundary.md). Older notes retain their original scope, including the gaps open when each was written.

## Scope of the two proofs

Theorem 15.1 proves the comparison for the indicated rule without assuming the earlier local comparisons. It uses established local Langlands in rank eight. For the independent approach the following obligations remain.

The [current review notes](WILD288.md#proof-boundaries) distinguish local mathematical arguments from the Lean statements. In particular the comparison at the matching quadratic digit uses the full integral and the movement of the character projectors. The new CSV records relative lift phases. Its arithmetic checks do not establish the absolute matching identity.

For the general correspondence the unresolved obligation is a compatible system at all prime-power degrees over the necessary extensions, including the pair identities for the same constructed partners. The bounded binary result cannot be substituted for that input to Ueda's reduction. The [prior review](referee.md) addresses specific proof passages. It is an internal mathematical review, separate from publication or outside refereeing.
