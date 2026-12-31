# Full degree eight at Swan eight

Komorebi P. · 30 December 2026 · Research argument for outside review

[Manuscript, §§10–12](../output/pdf/Binary-Local-Factors.pdf) · [Degree-eight inventory](data/full-degree-eight.csv) · [Lean entry point](lean/BinaryLL/Application.lean) · [Formal scope](README.md)

## What changed

Let \(F\) be a nonarchimedean local field with residue field exactly \(\mathbf F_2\), \(t\) a prime and \(F_j/F\) unramified of degree \(j\). Use geometric reciprocity, an additive character of conductor ideal \((t)\) and trace pullbacks. The new calculation is for \(X=\operatorname{Ind}_{F_8/F}(\xi_d\tau)\) where \(d\) has degree eight, the wild line has break one, and \(\tau\) is tame. The split partner is the **same compact induction** as in [S8-outer §1](S8-outer.md), with center \(\omega=\det X\).

The gap concerned tests \(Y\) of ranks \(m\le4\) and Swan \(w\) satisfying \(1<w/m\le2\). The old strict estimate cannot discard the first-column contribution at all these slopes. Proposition 11.3 keeps its phase and cancels it against the reverse graph. The correction on the second space need only be of positive shift. Commuting it through the weak group contributes a strict commutator with vanishing trace character.

**The rank-two result.** Write \(P=\prod_{i=0}^7(1+d^{2^i}T)=1+aT+bT^2+cT^3+\cdots\). Put \(q=W_F(Y\xi_1)/W_F(Y)\) and \((-1)^e=(\det Y)(1+t)\). For \(m=2,w=3\), Corollary 10.2 gives \(q^2=(-1)^e\) and
\[
 \frac{W_F(X\otimes Y)}{W_F(Y)^8}
 =\frac{W_F(\Pi_X\times\Pi_Y)}{W_F(\Pi_Y)^8}
 =\omega(t)^3 q^a(-1)^{eb+ab+c}.
\]
The pair Swan is 24 and its conductor exponent is 40. Two supplementary derivations are the [quadratic arithmetic calculation](S83-arithmetic.md) and the [direct quadratic comparison](S83-split.md). The main proof in the manuscript does not require the separate primitive-projective classification argument in the first note.

**Higher ranks.** Theorem 10.1 uses two normalized smaller probes and one explicit sign. Let \(Y_j=Y|_{W_{F_j}}\), \(R_j(z)=W(Y_j\xi_z)/W(Y_j)\), and choose \(\alpha\in\mathbf F_4\setminus\mathbf F_2\). The three character values on \(1+T,1+T+T^2,1+T^5\) are \(R_1(1),R_2(\alpha),(-1)^{[(m,w)=(4,5)]}\). The third value needs no extra test. The derivation of that digit is necessary. At \(5/4\) a character of the five-digit group need not be determined by the first two values alone.

| Test rank | Test Swans in the interval | Highest possible digit |
|---:|---|---|
| 1 | 2 | 2 |
| 2 | 3, 4 | 3, 2 |
| 3 | 4, 5, 6 | 4, 2, 2 |
| 4 | 5, 6, 7, 8 | 5, 3, 2, 2 |

These are the bounds \(h=\lfloor w/(w-m)\rfloor\). The new proof overlaps the [break-two character proof](S8-boundary.md) and does not require the latter's suggested extension to a residual test of level exactly one.

## Why the descent works

1. The integral gives an actual character on units modulo \(T^6\) over every needed residue field. A change of one lift in the linear coefficient is canceled by the monic-frame phase. Higher errors are invisible. This calculation is local to each field.
2. The supplied rank-one and rank-two comparisons calibrate that character on linear and irreducible quadratic polynomials. For a quadratic induction the sign \((-1)^w\) occurs both in the denominator and in the split calculation.
3. Above 16 residue elements the linear probes generate the whole group. Modulo squares, the profiles \((x,x^3,x^5)\) span by trace duality and a polynomial of degree at most 16. Consequently calibration proves equality with norm pullback at each quadratic step from \(F_5\) through \(F_{10},F_{20},F_{40}\).
4. On the binary subfield the two probes and the fifth digit identify the restriction of the auxiliary character as the fifth power of the ground one. Frobenius fixes the nonzero fifth coefficient in the exceptional case. The eight conjugates of \(d\) are simply reordered by the step of size five.
5. All normalized character values here have eighth power one. Taking fifth powers is its own inverse on this group. Tame variation is restored using smaller character tests and Galois invariance of the determinant class. The proof does not assume a base-change formula for the smaller split types.

## Reading the CSV

The table uses \(\mathbf F_{256}=\mathbf F_2[z]/(z^8+z^4+z^3+z^2+1)\), with \(z\) of order 255 as checked by the script. An integer encodes polynomial coefficients with constant term in the low bit. Each orbit is represented by the least integer encoding a conjugate of \(d\). The column P_mask encodes the orbit product \(P\), not the conventional monic polynomial with root \(d\) unless that polynomial is self-reciprocal. The tame exponent \(j\) means that the residue character sends \(z\) to \(\exp(2\pi i j/255)\). The unramified value is free.

For each row, with columns \(u,v,w5\), form
\[
 R_1(1)^u \big(R_1(1)R_2(\alpha)\big)^v
     (-1)^{w5\,[(m,w)=(4,5)]}.
\]
Multiply by \(\omega(t)^w\) to get the normalized answer. For rank two at Swan three the final four columns give the exponent of \(i\) before the center multiplier when \(q=i^j\) with \(j=0,1,2,3\), respectively. The table stores formulas for arbitrary tests. It does not tabulate all representations of the smaller ranks.

The first row has mask 283, digit 55, tame exponent zero and coefficient triple \((1,1,0)\). At Swan three its variable phase is \(-q\). The [Python check](check_degree_eight.py) derives the masks from all conjugates and independently checks factorization. The [Lean inventory](lean/BinaryLL/Octics.lean) tests the entire degree-eight mask space by division and carryless multiplication. Index labels in Lean use a finite residue-character count. The identification with induced representations is a paper argument.

## Assumptions and checks

The earlier comparisons below level one, at level one and above two are in [S8-outer](S8-outer.md) and [S8-equal](S8-equal.md). The argument for the extra 360 families with leading digit of degree four uses [S8-replacement](S8-replacement.md). Its earlier warning about a full quartic pair concerns replacement alone. The two-step version of the new descent avoids invoking such a pair.

Two independent internal reviews checked the arithmetic and split computations, including the quadratic induction sign, Frobenius invariance, nonzero functional condition, scalar-leading perturbations and the weak commutator. We checked the following author-hosted preprints against the local PDF hashes on 30 December 2026.

* [Ueda R](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf), SHA-256 69abbf709659bd9c2b81b2a013d65ccb89d4ef07908a757790f0c817aab0f34a. The proof uses (6.9), (7.4), (7.9), (7.12)–(7.13), the initial type construction and the proof of 18.18(ii) on pp. 125–130. The second variable in the integral is dualized. Ordinary pairs thus use the negative second parameter. The reference replacement is an application within the null class. The change from the null class to the digit row has its own calculation.
* [Ueda Q](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf), SHA-256 b36826fee5b22abab592718be24c7159a8f231b9a78bf801852a3a71df69c028. Theorem 25.2.21 on p. 1415 includes both rank two and rank three against two. Theorem I.1 on pp. 5–6 covers rank four against one and two. Section 11.2 of the manuscript checks the detector by line twists.

These are source checks of the needed results and conventions. We have not independently proved every theorem in these preprints. The proposal uses smaller-rank input and the cited local integrals. General local Langlands, a rank-eight comparison theorem and a quartic-by-quartic comparison are not used as inputs to the new descent. The resulting all-conductor conclusion also depends on the earlier supplements. No outside review or novelty determination is claimed.

## Wild residuals

The 963 families outside this argument require a residual action on the extended type. [Section 13](WILD675.md) treats the 675 quartic digits with wild quadratic residuals. [Section 14](WILD288.md) treats the other 288 and brings the six cases together in Corollary 14.5 under the hypotheses of Section 8.2.
