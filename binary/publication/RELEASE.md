# Reader’s guide to the preprint

**Normalized twists of local constants and binary rank-eight comparisons**  
Komorebi P. · 30 December 2026

The [paper](../output/pdf/Binary-Local-Factors.pdf) has three principal statements. Theorem 1.1 on page 2 compares normalized twists across truncation. Corollary 14.5 on page 48 gives the conditional rank-eight comparison. Section 8.2 collects the hypotheses of that direct approach. Theorem 15.1 on page 49 gives a second proof of the comparison for the partner rule specified there. See [what changes](../IDENTIFICATION.md). We use the same partner for every test of a given arithmetic representation.

## Illustrated edition

The [guide on page 60](../output/pdf/Binary-Local-Factors.pdf#page=60) leads to the fourteen diagrams. Figure 6 compares two irreducible polynomials with identical low coefficients. The distinguishing test is explained in Section 12.2. Figure 9 gives a complete numerical inverse for one centered lift. The [figure checker](check_figures.py) checks finite data and arithmetic. It does not certify the representation theory. The theorem numbering and logical scope are unchanged.

## How to read the results

| Statement | What it establishes | What it uses |
|---|---|---|
| Theorem 1.1 | Matching a specified segment of a deep twisting character suffices in virtual dimension zero. | Corresponding finite quotients, induction in dimension zero, transfer of truncated data and Tate sums. |
| Sections 5–7 | Sharp probe count for a specified character problem and a three-value inverse in rank eight. | Polynomial factorization and the finite character model. Proposition 6.2 explicitly assumes local identities. |
| Section 9 | The break-two phase for the indicated unramified line inductions. | The stated central character and vector, the Godement–Jacquet equation and a finite Gaussian sum. |
| Corollary 14.5 | Equality of pair factors for all 9,324 rank-eight Swan-eight families over residue field of order two and all irreducible tests of ranks 1–4. | Earlier comparisons through Swan seven, compatible smaller partners, and the local, Fourier and type calculations of Section 8.2. |
| Theorem 15.1 | Identification of the specified non-scalar types and the bounded scalar choices for all 9,324 families. | Established local Langlands including rank eight, unramified induction, stability and local converse. This proof avoids the Section 8.2 assumptions. |
| Section 16 | Machine-checked finite statements and conditional implications. | Explicit hypotheses on finite models. Local realization and analytic identities require separate mathematics. |

The last comparison has no bound on the **test** conductor. The first representation has rank eight and Swan conductor eight throughout. We make no claim of a general prime-power construction, a new proof of the full local Langlands correspondence or priority over the literature.

## Reading the supplements

The [companion index](README.md) connects each proof module to the corresponding argument. The [degree-eight discussion](DEGREE-EIGHT.md) gives the versions and SHA-256 digests of the two Ueda preprints. The [outer](S8-outer.md), [equal-level](S8-equal.md) and [replacement](S8-replacement.md) calculations cover different parts of the tame residual argument. The [675 families](WILD675.md) and [288 families](WILD288.md) have different data conventions. An arithmetic count alone establishes no comparison of local factors.

* The two Swan-seven tables contain 64 families and 512 centered lifts. The generator translates the files into Lean. Lean checks the embedded entries.
* The full-degree table has 7,650 **family** rows. Each degree-eight orbit carries 255 tame labels.
* The quartic-digit table has 1,350 **lift** rows, including the two prime signs. Its comparison with the integral is conditional on the local formula.
* The quadratic-digit table has 936 **lift** rows. It gives relative shift exponents. Absolute matching phases require the two interior factors in equation (14.3). The three interior choices in a totally ramified Swan-two case are indices. The script supplies no tensor presentation for them.

## Revision and checks

We fixed the finite-quotient hypothesis in Theorem 1.1, specified the exact residue degree in Corollary 5.2 and made irreducibility explicit in Proposition 6.2. A reducible test of average level below one may have a constituent of level one. The proof uses the single level of an irreducible test. We also distinguished the general functional equation from the epipelagic convention in Section 9 and made the choice of field operators explicit in the repeated case of Section 14.

The Gaussian comparison in Section 16 requires agreement of the two weight values at the shifts, and division requires nonzero unshifted sums. Both conditions appear in [the Lean theorem](lean/BinaryLL/Gauss.lean). The [build transcript](evidence/build.txt), [axiom report](evidence/axioms.txt) and [formal file digests](evidence/formal.sha256) document the formal checks. The [decoder example](notes-decoder.md) can be run separately.

The [earlier dyadic experiment](evidence/s7q_checks.txt) evaluates finite sums for 21 parameter choices. One choice, (a,e,g,m) = (1,4,3,2), illustrates why these are exploratory checks. For the equal-characteristic equation u⁴ = t(1+u³) the different exponent is 6. If all permutation breaks were below 1, the final affine formula would give Ψ(1) = 1 with slope 4 immediately to its left, contradicting Ψ(x) ≥ x. We do not use this case to verify the ramification hypothesis. The proof of Theorem 1.1 imposes it directly.

The reviews and computational checks were internal and AI-assisted. For Section 15 the main points for scrutiny are the relative sign on a field prime, the positive-group comparison and the repeated extension. A [matrix check](check_induction.py) sums 595,984 terms in the finite trace formula. For the direct method the main points for independent scrutiny are the earlier scalar comparisons, the applicability of the smaller assignments over the auxiliary fields, the two integral evaluations and the normalization of the common-orbit calculation. No external refereeing is represented here.
