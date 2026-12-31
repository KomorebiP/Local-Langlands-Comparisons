# Completing the proposed binary rank-eight, Swan-eight comparison

30 December 2026 · [Manuscript](../output/pdf/Binary-Local-Factors.pdf) · [Section 14 source](tex/wild-quartic.tex) · [Proof and build guide](README.md)

## What the new argument does

Theorem 14.4 gives a conditional comparison of local factors on the 288 families left by [the 675-family checkpoint](WILD675.md). With the earlier results, this covers the arithmetic inventory of 9,324 families at rank eight, Swan eight and residue cardinality exactly two. We use one partner for each input throughout the tests of ranks one through four, with no bound on the test conductor. The argument works with the same smaller partners in both characteristics.

The count refers to families modulo unramified twist. The 11,802 centered lifts in the [original inventory](../supplement/S8-orbits.md) include 936 in this step. The local results here are mathematical arguments for review. They do not supply a general prime-power system or an independent proof of the full correspondence for all ranks.

| Residual class over the unramified quadratic field | Family indices | Families | Centered lifts | Pair Swan detecting the shift |
|---|---:|---:|---:|---:|
| Swan one | 0–8 | 9 | 36 | 10 |
| Swan two, torsion one | 9–35 | 27 | 108 | 22 |
| Swan two, repeated | 36–53 | 18 | 36 | 12 |
| Swan two, full with torsion two | 54–143 | 90 | 180 | 12 |
| Swan three | 144–287 | 144 | 576 | 14 |
| **Total** | | **288** | **936** | |

## How to read the proof

Let \(K/F\) be unramified quadratic. Fix \(d^2+d+1=0\) in \(\mathbf F_4\), the break-one line \(\rho=\xi_d\), and the quartic residual representation \(R\) over \(K\). The input is \(X=\operatorname{Ind}_{K/F}(\rho R)\).

* [Arithmetic calculation](S82-arithmetic.md). At a disjoint digit, divide the factor by the product for three copies of \(\operatorname{Ind}\rho\) and one of \(\operatorname{Ind}(\rho\det R)\). The ratio is one above level one. At lower or equal levels use the character of \(P(d+T)/P(d)\bmod T^4\), where \(P\) is the test digit polynomial with multiplicities. For a lower test use \(P=Z^m\).
* [Section 14.2](tex/wild-quartic.tex). In the split integral the first norm, the reverse trace and the monic correction combine into equation (14.5). This recovers the same character, including the cubic term. Two linear and two cubic ground probes generate all 64 possible truncated units.
* [Matching quadratic digit](S82-coincident.md). A test with the same digit orbit is induced from \(\rho Q\) with \(\dim Q\le2\). Mackey gives the two actual factors over \(K\). The split calculation compares two smaller integrals with the ground integral using the same field action, including the unramified prime sign. This treats 270 full cases.
* [Section 14.6](tex/wild-quartic.tex). For the remaining 18 take the repeated construction on a rank-four class. Disjoint replacement and the common-orbit calculation have separate proofs. The latter uses the proof of [Ueda R, §21](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=153) at multiplicities two and one with the needed comparisons in degrees two and two. A matching digit by itself does not imply the same wild orbit.

In the 27 torsion-one Swan-two families, a matching line upstairs gives exponent 12. Its powers on the four lifts are \(1,-1,1,-1\). At the exceptional quadratic label the residual pair Swan is three, so the ground exponent is \(2(8+3)=22\). The relative phases are \(1,-i,-1,i\). This recovers the missing shift.

## Table and formalization

The [table](data/wild-quartic.csv) and [checker](check_wild288.py) use the field encoding \(0,1,2,3\) for \(0,1,d,d^2\). In \(\mathbf F_{16}\) take \(\alpha^4=\alpha+1\), \(d=\alpha^5\). The two columns for the larger field store exponents, and delta_exp is the exponent of the tame determinant evaluated at \(d\) in cube roots. An empty label column is inapplicable to that family.

The four initial H4 columns are fourth-root exponents for \(1+T,1+dT,1+T^3,1+dT^3\). The numbered H4 columns give the correction on the irreducible binary masks, with bit zero for the constant term. Mask 7 is excluded because it meets the leading orbit. The contact label is distinct from the second elementary coefficient. In particular the latter vanishes for a repeated quadratic initial polynomial in characteristic two. The p label of a totally ramified Swan-two row indexes the three interior choices of [S4-contact](../supplement/S4-contact.md). The table does not compute a map to a particular tensor presentation of those three choices.

The sw columns give pair Swan conductors. The rel8 columns give exponents in eighth roots of unity relative to a fixed but unspecified lift of each family. The three quadratic columns use the labels \(1,d,d^2\). Computing an absolute matching value requires the interior factors in equation (14.3). The script does not choose those complex values.

* [WildQuartic.lean](lean/BinaryLL/WildQuartic.lean) counts the indexed families from the given count formulas and proves separation and recovery within each family.
* [QuarticBridge.lean](lean/BinaryLL/QuarticBridge.lean) proves the characteristic-two sign identity for disjoint lists, both generating statements and the calibration implication for multiplicative laws.
* [QuarticGraph.lean](lean/BinaryLL/QuarticGraph.lean) proves the finite double sum is positive once reduced to two Walsh signs with the same zero row. It also proves the opposite-phase cancellation and the quarter-step inequalities.

From the publication directory run the following.

~~~text
python -B check_wild288.py
python -B verify.py --clean
~~~

## Proof boundaries

The principal analytic point for further review is the transport of the strict projectors through changing weights in [the matching calculation, §§2–5](S82-coincident.md). The ordinary quarter cut was corrected during internal review. A linear increment can have shift \(1/4\) when testing the Swan-one quartic against a line. The proof now uses the projection error of shift \(3/4\) there. At the closer quadratic meeting the error only has shift \(1/2\), and cycling the trace onto the two-layer test supplies the needed extra quarter step. The independent check of these cases was an internal review.

The higher arithmetic comparison uses the nonbinary Fourier normalization and the ramification reductions for the dyadic slopes \(5/4,4/3,3/2\). It uses [Ueda Q](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf) for the specified smaller tests. In the repeated case a degree-four test digit can split into degree-two sectors over \(K\). The regular quadratic detector there handles even unramified restriction directly. The proof never extracts a sign from an unramified square alone.

The construction of the local representations, identification of their types, evaluation of the integral before the finite sum and extension of the common-orbit calculation are outside the Lean model. The earlier research checkpoints retain their original scope. Reassessment should start with the actual matching integral and the stated local hypotheses, since table coverage alone cannot verify these steps.
