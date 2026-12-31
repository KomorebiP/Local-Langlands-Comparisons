# Rank eight over the residue field of two elements

**Komorebi P.** · Illustrated edition · 30 December 2026

[Manuscript](output/pdf/Binary-Local-Factors.pdf) · [Section 15 source](publication/tex/identification.tex) · [Formal project](publication/README.md) · [Build transcript](publication/evidence/build.txt)

## What changes

Theorem 15.1 identifies a fixed partner for every irreducible complex Weil parameter of dimension eight and Swan conductor eight. The ground field has residue field of order two, in either characteristic. The comparison applies to all irreducible tests in dimensions one through four, with no conductor restriction. The partner is chosen before the test. Counts are up to unramified twist.

We give a second proof using established local Langlands, **including rank eight**. It removes the need for the unproved comparisons in Section 8.2 for this statement. The direct approach in Corollary 14.5 still has its original hypotheses.

| Input | Families | How Section 15 identifies the partner |
|---|---:|---|
| Scalar digit | 291 | Remove the break-one line, use the bounded matching rule and restore the twist. |
| Non-scalar digit with tame residual | 8,070 | Compute the residue label and the prime sign for unramified line induction. |
| Quartic digit with wild quadratic residual | 675 | Compare the normalized extensions and the Fourier action at the half-grade. |
| Quadratic digit with wild quartic residual | 288 | Use the same comparison for 270 full classes and compute the operator and scalar on the 18 repeated classes. |

For the 9,033 non-scalar families the proof compares the specified types, taking the established interior partners. [Bushnell and Henniart, §5](https://arxiv.org/pdf/1103.5316v2#page=36) gives the normalization and [formula (9.6.5)](https://arxiv.org/pdf/1103.5316v2#page=62) determines the induction correction. Section 15 computes the relative sign on the larger Heisenberg space. The determinant there counts every copy. Its valuation at the field prime is one or two, giving opposite signs. Matching just the center would not fix that sign.

For the 291 scalar families we use the [earlier finite rule](supplement/Swan-bound.md) with actual pair gamma functions. For residual Swan j and test rank r the cutoff is floor(rj/4), including equality. [Deligne and Henniart, Theorem 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) handles larger breaks, and [Jacquet and Liu, Theorem 1.3](https://arxiv.org/pdf/1601.03656#page=3) gives uniqueness. Existence uses the established correspondence. [Henniart’s count](https://www.numdam.org/article/ASENS_1988_4_21_4_497_0.pdf#page=2) gives a uniform list of 325 test families. We make no optimality claim. We have not evaluated all these local functions numerically or certified every earlier lookup rule.

## What is checked

* [BoundedRule](publication/lean/BinaryLL/BoundedRule.lean) checks the numerical inventory and cutoffs and proves a uniqueness implication with separation and stability as hypotheses.
* [InductionSign](publication/lean/BinaryLL/InductionSign.lean) checks the relevant finite sums. A [second calculation](publication/check_induction.py) uses binary matrices for 172 traces and 595,984 diagonal terms.
* The full Lean audit covers 365 public theorems in 25 modules, including the earlier work. The analytic arguments, field and type identifications and applications of local Langlands remain mathematical proofs for review. The reviews were internal and AI-assisted.

## Further calculations for the direct approach

These working notes examine more specific choices in the earlier drafts. They are supplied for review. Theorem 15.1 does not depend on these supplementary arguments.

* [Scalar choices at Swan 0, 1, 2, 3, 5 and 7](comparisons/Scalar.md), [Swan four](comparisons/Four.md), [the additional two-probe calculation](comparisons/Probe.md) and [Swan six](comparisons/Six.md).
* [Compatibility of the smaller assignments](comparisons/Smaller.md) and [the tame and repeated types](comparisons/Types.md).

To recover the earlier independent route one must justify the scalar choices without importing the answer in rank eight, establish the compatible smaller inputs in the exact ranges used, and verify the stated local type, projection, Fourier and integral identities on the same partners. Equality of final factors alone does not establish those intermediate identities.
