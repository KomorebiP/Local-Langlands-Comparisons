# Inducing towers and local factors at Swan nine in binary rank eight

Komorebi P. · Research draft · 30 December 2026

[Integrated manuscript, 83 pages](output/pdf/Binary-Local-Factors-Swan-Nine-Towers.pdf) · [AMS source](supplement/worktower/Towers.tex) · [114 representatives](supplement/worktower/tower.csv) · [Lean](publication/lean/BinaryLL.lean)

## Result and scope

Theorem 16.1 identifies the two kinds of inducing field. Theorem 17.1 evaluates the product of the four normalized line quotients on both branches. This completes the arithmetic sign argument over Q2 for the rank-eight Swan-nine problem with binary residue field and tests through rank four. We retain the original global proof separately in §§18–23.

The new calculation avoids Henniart's global comparison of induced automorphic representations. It uses the equal-characteristic identities of §2, proved using geometric Fourier transformation and a product formula. Other inputs include the normalized-twist theorem, ramification transfer, lower pair laws and the split calculation. The scope does not extend to a proof from exclusively local foundations or to arbitrary ranks and conductors.

| Branch | Families | Representatives | Pairs before symmetry | Main step |
|---|---:|---:|---:|---|
| Quartic | 32 | 84 | 352 | Last-jump parity and induction from rank two of Swan seven |
| Weak | 6 | 30 | 66 | Translation space, odd unramified restriction and permutation correction |
| Total | 38 | 114 | 418 | Odd descent |

The other 218 families are treated in §§14–15. The six new weak families acquire their twists over larger constants. They are distinct from the six fixed families removed in §15.

## Correction

The historical [local guide](LOCAL.md) records a mistaken obstruction for the last six labels. Exponents 4 and 12 modulo 16 on g1 both give +1 at g4 and −1 at g2. Only the first 32 labels satisfy the earlier nonexistence argument. Section 15.4 corrects the statement and §16.3 uses the recovered translations. The earlier PDFs and numerical records remain unchanged. The historical monomial script checks the partition of labels. We corrected its diagnostic to distinguish the six weak candidates.

## Checking the construction

* [Last quadratic equations](supplement/worktower/quartic_fields.csv) give all coefficients of the right side of the quadratic equation in §16.2, including the leading one. The 52 candidates give 720,896 prime-normalized line candidates with multiplicity. The first steps use the cubic resolvent and the two quadratic factors of the quartic.
* [Weak equations and flags](supplement/worktower/weak_fields.csv) give all 2,805 invariant candidate three-spaces across the three cases in §16.6. The first two columns give the signs at g3 and g5 as exponents of −1. The modulus gives the binary polynomial for the field of degree f. Residues are binary coefficient masks. A, B, C specify Z⁸ + A Z⁴ + B Z² + C Z. The ordered flag entries span increasing digit spaces. Use the reciprocal prime equations of §16.4 with d fixed by the nth Frobenius.
* The lists include redundant candidates. Section 16.5 supplies the selection procedure from a label. The proof evaluates the product uniformly without enumerating every inducing character or choosing one particular field for every label.
* [Product table](supplement/worktower/tower.csv) extends the [prior list](supplement/worklocal/remaining.csv). The phase columns are exponents of the sixteenth root of unity for the lower prediction and its odd power. The theorem gives equality. These columns do not constitute independent numerical measurements of the octic factors.
* [Structural proof](supplement/worktower/Structure.tex) · [Product proof](supplement/worktower/Products.tex) · [Finite checks](publication/evidence/tower.txt) · [Clean build](publication/evidence/build.txt) · [Axiom report](publication/evidence/axioms.txt)

## From representatives to all pairs

The [expanded table](supplement/worktower/expanded.csv) indexes 38 families against all 11 tests. The representative column points to the one-based data row in [tower.csv](supplement/worktower/tower.csv). Eleven octic labels occur there after symmetry. We use a binomial expansion of the digit substitution to reconstruct the full orbits independently of the original substitution loop. We check that the 114 orbits partition the 418 pairs and recompute each lower target.

Odd powering multiplies the target exponent modulo 16. In the quartic branch the quadratic twist toggles the degree-four digit of A. The degree-four contribution is 8 on the two cubic tests of break four and zero elsewhere, as in the p4 row of Table. The upstairs degree is odd, so the same sign change occurs there. This checks covariance of the lower targets. The identities with octic factors require the written argument of §17.

## Reproducibility

Use Python 3.12 with its standard library, Lean and Lake 4.34.1, and Tectonic. From the extracted root run the integrity check before rebuilding.

~~~text
python -B check_files.py
python -B supplement/worklocal/check_local.py
python -B supplement/worklocal/monomial.py
python -B supplement/worklocal/certify.py
python -B supplement/worktower/verify_tower.py
python -B supplement/worktower/equations.py
python -B supplement/worktower/expand.py
python -B supplement/worktower/assemble.py --check
python -B publication/verify.py --clean
tectonic supplement/worktower/Towers.tex
~~~

The new finite scripts compare regenerated bytes by default. Their --write option refreshes the supplement copies only. The Lean project contains 535 public theorems in 38 modules. The 18 theorems in WeakFields check the coefficient recursion, uniqueness, the Artin-Schreier identity and the Frobenius calculations. The 49 new results in Tower, Parity and Table cover abstract induction, odd descent, translation calculations, the correction, the parity contradiction, possible jumps, numerical transfer windows and finite phase targets. The Weil representations, full local constants, projective classification, geometric and analytic inputs and the passage to actual products remain mathematical arguments outside Lean. This is a research draft for expert review.
