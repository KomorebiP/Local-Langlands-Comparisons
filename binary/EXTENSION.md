# Restriction, stability and the binary rank-eight correspondence

Komorebi P. · Research draft · 30 December 2026

[Read the new paper](output/pdf/Binary-Local-Factors-Extension.pdf) · [AMS source](supplement/workclose/Extension.tex) · [Earlier direct comparison](output/pdf/Binary-Local-Factors-Direct.pdf) · [Illustrated manuscript](output/pdf/Binary-Local-Factors.pdf) · [Formal additions](publication/lean/BinaryLL/Closure.lean)

## Result and limits

Theorem 1.1 gives a proposed proof for irreducible rank-eight Weil representations and supercuspidals over local fields with residue field of order two. It compares the full pair factors against irreducible tests of ranks one through four at every conductor. The domain consists of objects having a nontrivial unramified self-twist or a character twist of Swan at most eight. Corollary 5.1 gives 9,324 families at Swan eight and 11,802 individual classes with prime determinant value one. The unit part of the determinant is unrestricted.

The proof uses the full lower correspondence through rank four, including pairs of ranks (4,4), analytic automorphic induction, global arguments, Henniart's numerical theorem, local converse and the cited local results in Ueda's reduction preprint. We use no rank-eight correspondence as an input to the new construction. The treatment of nontrivial self-twists obtains the final factors directly by quadratic induction. It bypasses the separate verification of the earlier nonbinary compact-induction labels and integrals. The old identification proof in illustrated §15 uses the established rank-eight correspondence.

Twist-minimal rank-eight inputs of Swan greater than eight with trivial unramified stabilizer remain outside the theorem. The argument does not settle general rank, give a purely local proof or compare arbitrary pairs of rank eight. The mathematical arguments are research drafts. Neither the scripts nor the Lean build constitute independent mathematical refereeing.

## Following the proof

| Question from the earlier drafts | Where we address it |
|---|---|
| Why do the arithmetic tests above level one agree in both characteristics? | [§§2–3](supplement/workclose/Restriction.tex) compare restrictions over a possibly more deeply ramified extension. At level one itself keep the digit formula of [Scalar §2](supplement/workdirect/Scalar.md). |
| What supplies the split calculation for repeated parameters? | [§4](supplement/workclose/Blocks.tex) and [Upper](supplement/workclose/Upper.md) distinguish the scalar comparison from the comparison within a single class. |
| How are the small exceptional phases fixed? | [Low](supplement/workdirect/Low.md), [Four](supplement/workdirect/Four.md), [FourSplit](supplement/workclose/FourSplit.md), [Five](supplement/workdirect/Five.md) and [SixSplit](supplement/workclose/SixSplit.md). For Swan seven see [Upper §3](supplement/workclose/Upper.md). |
| Where do the lower labels and the projection formula enter? | [Smaller](supplement/workdirect/Smaller.md) and [Induction](supplement/workdirect/induction.md). Use the projection formula there with a quadratic extension. The later identification of particular compact types is unnecessary here. |
| Why is the map one-to-one and onto? | [§5](supplement/workclose/Extension.tex) recovers the inducing orbit or the measured finite label, applies the numerical theorem at fixed Swan and stabilizer, then extends by twisting. |

Two details supersede earlier calculations. In the Swan-four type C reverse integral the source change supplies blocks 12 and 32. The corrected reverse sum is 16 and the sign remains positive. In the rank-four check of Low §3 the fourth power of the binary line phase is one in mixed characteristic. The phase itself need not be one. We retain earlier material for comparison in [Direct](DIRECT.md), [Illustrated](ILLUSTRATED.md) and [Identification](IDENTIFICATION.md). Historical verification counts in those notes refer to their own editions.

## Verification

From the extracted root use Python 3.12, Lean and Lake 4.34.1, and Tectonic. Run the file check before rebuilding.

~~~text
python -B check_files.py
python -B supplement/workclose/replay.py
python -B publication/verify.py
tectonic supplement/workclose/Extension.tex
~~~

The [calculation transcript](publication/evidence/extension.txt) includes the two independent formulas for the 224 centered Swan-six tuples with trivial stabilizer, evaluated before reading any historical tables. The [build](publication/evidence/build.txt), [dependency report](publication/evidence/axioms.txt) and [formal checksums](publication/evidence/formal.sha256) cover 379 public theorems in 27 modules. The seven additions check the finite counts, inequalities, root separation and abstract orbit and twist implications. The analytic, geometric and representation-theoretic steps are proved on paper. The two copies of Closure.lean are identical. The build uses the copy in publication/lean/BinaryLL.
