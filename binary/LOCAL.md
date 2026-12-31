# Four probes and eleven line tests at Swan nine in binary rank eight

Komorebi P. · Research draft · 30 December 2026

[Integrated manuscript, 70 pages](output/pdf/Binary-Local-Factors-Swan-Nine-Local.pdf) · [Standalone AMS source](supplement/worklocal/Local.tex) · [Outstanding comparisons](supplement/worklocal/remaining.csv) · [Formal companion](publication/lean/BinaryLL.lean)

## What is proved and what is open

Theorem 1.1 covers the rank-eight Swan-nine problem over fields with two residue elements, with irreducible tests through rank four and no bound on their conductors. The 256 unramified families have 2,048 prime-normalized members. The full proof still uses the global comparison of monomial factors described in §§16–21. The sign under consideration is the quotient **after** the predicted correction, which may itself be a fourth root.

Our new arithmetic argument over Q2 reduces the independent verification to eleven specific line identities per octic. It proves all of them on 218 families. The remaining 38 families have 418 such pairs, represented after symmetry by 114 comparisons. These are sufficient conditions. We do not claim they are independent or that any of the signs is negative. The fixed rows now have an arithmetic proof without automorphic induction.

The arithmetic argument still uses the preceding transfer theory and the equal-characteristic identities. Section 2 proves the latter using a geometric Fourier transform and a product formula. A proof confined to local inputs throughout would also have to address that dependence. The paper does not claim a purely local proof of the full theorem, nor a construction for all ranks and conductors.

| Location | Mathematical step |
|---|---|
| §§2–6 | Equal-characteristic formulas, split construction, mixed-characteristic transport, signs and symmetries |
| §7.3 and §8 | Even and odd quartic labels at the exceptional test of Swan five |
| §§9–11 | Rank-two Swan-three tests, the later quartic jump and the other quartic tests |
| §§12–13 | Twists of a high line and reduction to 7 unramified and 4 tame cubic columns |
| §14 | 248 inducing characters on ten octic fields, 2,728 exact comparisons including repetitions, 212 distinct labels |
| §15 | Quadratic induction in the first slot, six further labels and the cancellation of two negative signs at cubic break four |
| §§16–21 | Independent global completion, two odd inductions and scope of the verification |

## Reading the evidence

* [Initial representatives](supplement/worklocal/local_cases.csv) list 486 orbits of 2,816 pairs, including the fixed rows. [After Tate sums](supplement/worklocal/after_tate.csv) retains 174 representatives. [After the quadratic argument](supplement/worklocal/remaining.csv) retains 77 unramified, 15 cubic break-four and 22 cubic break-five representatives on 11 octic rows. Their orbit sizes sum to 418. These lists are obligations at successive stages, with no assigned sign values.
* The five H columns give exponents modulo 16 at the indicated generators. A fixed label is invariant under the binary weak twist. For a line the mask encodes the minimal polynomial of the leading digit S, with bit i the coefficient of degree i. The probe convention uses inverse roots. For a cubic column the label gives the exponent modulo eight on 1 + π, with π³ = 2. We take trivial values on 1 + π³ and 1 + π⁶, and minus one on 1 + π⁵ precisely at break five.
* [Tate sums](supplement/worklocal/tate.csv) use the mask of P in §14, a zero-based index in the inducing character enumeration and the mask of the recovered A. The four phase columns record the raw quotient, permutation contribution, corrected quotient and separately calculated prediction, as exponents modulo 16. Omitting the permutation contribution breaks eight comparisons. The proofs for the six extra labels use §15, so they do not appear as fabricated numerical entries.
* [Formal build](publication/evidence/build.txt) · [Axiom report](publication/evidence/axioms.txt) · [Exact arithmetic run](publication/evidence/local.txt). The companion contains 468 public theorems across 34 modules. The additions in Translation, Breaks, Shift, Monomial and Fixed prove algebraic and numerical steps, check the supplied phases and count labels. Python regenerates the finite inputs. Lean does not derive those inputs from Weil representations or prove the transfer, analytic, geometric or global arguments.

## Reproduction

Use Python 3.12 with the standard library, Lean and Lake 4.34.1 and Tectonic. Run the integrity check first because rebuilding generates files.

~~~text
python -B check_files.py
python -B supplement/worklocal/check_local.py
python -B supplement/worklocal/monomial.py
python -B supplement/worklocal/certify.py
python -B supplement/worklocal/assemble_local.py --check
python -B publication/verify.py --clean
tectonic supplement/worklocal/Local.tex
~~~

The local scripts compare to the supplied data by default. The --write option regenerates the CSV tables or, for certify.py, the Monomial module in the supplement. The assembled source is self-contained. The [previous guide](ODD.md) explains the earlier global completion and its reproductions. Earlier PDFs and guides are historical and remain unchanged.

## Further mathematical work

The 38 remaining labels have stationary masks 5 and 21 (16 each), or 1 and 17 (six in total). The first two have a nonzero quadratic coefficient and zero cubic coefficient. The lemma in §15.4 rules out ramified quadratic self-twists after every unramified extension for all 38 labels. Section 15.5 proves existence of a three-step quadratic tower after an odd tame extension for every octic. The remaining problem is to identify its fields and characters from the label and verify the four quotients, or prove the product formula uniformly. The predicted side is already known. Searching additional binary polynomials with last permutation break below one gave no further labels. That search does not exclude general induction data.
