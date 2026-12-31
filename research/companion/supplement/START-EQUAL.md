# Rank eight at Swan six, the seventy induced families

30 December 2026 · Local research draft for review

[Equal-level table](swan-six-equal.csv) · [Two-test identification](S6q-decoding.md) · [Earlier unequal levels](START-UNEQUAL.md) · [Earlier comparison criterion](S6p-assembly.md)

**Result proposed here.** Over a nonarchimedean local field $F$ with exactly two residue elements, in either characteristic, consider irreducible rank-eight Weil representations of Swan six with **two unramified self-twists**, counting the identity. These are induced from quartics over the unramified quadratic extension $E/F$. On the split side take the corresponding supercuspidals with the same rank, Swan and self-twist number. I obtain a proposed bijection on these strata, equivariant for unramified twists, preserving determinants as central characters, the standard factors, and the full local factors against every irreducible test through rank four. The construction uses the lower comparisons of [Binary-five §1](Binary-five.md), in particular [Ueda Q, Theorem I.1](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=5), and the split integral results of [Ueda R](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=39). It does not select partners using an existing rank-eight correspondence.

There are 70 families up to unramified twist, giving 280 classes with determinant at the chosen prime equal to one. The proof below is conditional on the cited inputs and the local arguments in this package. The finite checks can be replayed. Verification of those arguments is a separate mathematical task.

## 1. Assembly of the comparison

The [previous stage](START-UNEQUAL.md) covers all 98 families, or 504 centered classes, for the standard factor, all conductors and every unequal-level test through rank four. The common level is $6/8=3/4$. Thus only four tests remain up to unramified twist, namely the Swan-three quartics $R_0,R_1,C_+,C_-$. Fix the ordinary tests in the order and centering of [S6q-matrix §4](S6q-matrix.md). All pair Euler factors are one since the ranks differ. The central root and conductor suffice for the epsilon factor. In our convention the additive character has conductor ideal $\mathfrak p_F$.

I use the assignment of [S6p-upper-two §1](S6p-upper-two.md) with one correction. On the twelve full-degree families with $c=1$ and nonbinary $a$, the residue group acts on a two-dimensional Heisenberg space. The earlier scalar prescription on the entire residue group is invalid there. Use instead the scalar **twist of the determinant-one action**, with twist equal to the arithmetic residue character $\tau$. On a primitive lift the trace is $-\tau$ evaluated there. See [S6q-nonbinary §§1–2](S6q-nonbinary.md). There is no change to the earlier numerical comparisons. The fourth power of the standard root uses a trivial residue argument at $c=1$, and all unequal-level formulas there are independent of this twist. The older file is retained for provenance. The actual scalar prescription still applies in the one-dimensional cases.

On the arithmetic side the four ordered columns divide into three computations over $E$ by restriction of the test and induction of the pair. The induction constant disappears to the sixteenth power.

| Large quartic over $E$ | Ordinary tower test | Ordinary monomial test |
|---|---|---|
| 17 towers | [34 tower pairs](S6q-towers.md) | [34 mixed pairs](S6q-mixed.md) |
| 53 monomials | [106 mixed pairs](S6q-mixed.md) | [72 at pair Swan 24](S6q-monomials.md) and [34 below 24](S6q-monodrop.md) |

Here are the split calculations. The symbols $a,c$ refer to the large interior quartic and $b$ to the binary test. The dual test is used as companion in the integral for the ordinary pair.

| Data | Families | Tests per family | Expressions | Argument |
|---|---:|---:|---:|---|
| $c\ne1$ | 48 | 4 | 192 | [Distinct leading characters](S6q-matrix.md) |
| $c=1$, nonbinary $a$ | 12 | 4 | 48 | [Two-dimensional action](S6q-nonbinary.md) |
| Repeated binary quartic | 4 | 4 | 16 | [Repeated case](S6q-repeated.md) and [mixed square](S6q-cross.md) |
| Exchanged binary characters, $a=b$ | 6 | 2 | 12 | [Meeting at one quarter](S6q-last.md) |
| Same six, $a\ne b$ | 6 | 2 | 12 | [Moving the companion](S6q-opposite.md) |

The arithmetic monomial and mixed computations use characteristic two and transfer the finished low-break representations as in [Dyadic §4](Dyadic.md). The split computations treat both characteristics. In particular the intermediate high-break line calculations are not assumed to transfer.

Let $P$ denote a pair root, $W$ the standard root of a centered large entry, $s$ the pair Swan. In the five rows of the last table compare
$$
 P/W^{(24-s)/2}.
$$
The counts at $s=18,20,22,24$ are respectively $4,16,68,192$. These are exactly the lift-independent coordinates of [S6p-assembly §3](S6p-assembly.md). The [driver](s6q_checks.py) evaluates the two sets of formulas at the **same** assignment for all four tests and checks their equality, including simultaneous Frobenius conjugation of the interior data. In particular the six previously unresolved triples all split into singletons.

For every such family the centered values of $W$ run once over the four roots of $I=W^4$. Choose the unique lifts with equal $W$. All four actual pair roots now agree by the displayed identity. This also gives all centered lifts. Extend by unramified twists on both slots, using the matched conductors and identical unramified stabilizers. The change law for the additive character uses the already matched determinants. This proves the proposed assertion subject to the noted inputs.

## 2. Recognizing the result

Given $W$ and the promise of membership in this stratum, a [lookup procedure](S6q-decoding.md) selects the centered label using at most two further pair tests. With the tests fixed in advance across the stratum, four suffice and three fail even given all four quartic conductors. A minimal fixed list uses ranks one, two, four and four. The proof exhausts even an enlarged set of possible upper columns. Run [the lookup](s6q_decode.py) with an exponent $w$ for $W=\exp(2\pi\mathrm i w/96)$ and supply the requested pair Swan and raw root exponents in the same convention. The label specifies the family and $W$ specifies its centered lift. This is a decoder for local-factor data in this one stratum.

## 3. What is still open

In [the new table](swan-six-equal.csv), the first six columns retain the exact targets of the previous stage. For the 280 evaluated entries the two value columns are exponents on $\exp(2\pi\mathrm i/24)$ of the normalized expression. The **other 112 entries** are blank and marked open. They belong to 28 torsion-one families with 224 centered classes. They have four pairs still tied by the earlier unequal tests, and twenty singletons. All need quartic comparison.

| Remaining class | Families | Quartic expressions |
|---|---:|---:|
| Critical index one, one closest test | 4 | 16 |
| Critical index three, two closest tests | 8 | 32 |
| Critical index five, four pair Swans of 23 | 16 | 64 |

A next calculation is to treat the four index-one families. They have a unique odd pivot of Swan 19. Its expression is $P_{\rm near}^2/W$ since $38\equiv6\bmod8$. The other three are one $P/W^2$ at Swan 20 and two $P/W$ at Swan 22. Try the companion comparison of S6q-opposite for the three more distant tests. The earlier cut now has staggered eighth steps and a nontrivial weak space, so the one-dimensional initial argument there does not carry over directly. The operator in [S6-one-standard §2](S6-one-standard.md) records the extra action. A possible check for the two $R_e\otimes D$ pivots is duality with symplectic lifts, followed by a separate determination of the split sign. No transfer of that sign is assumed.

This leaves the full comparison at rank eight and Swan six open. Even its completion would cover just one conductor layer over binary residue fields. [Ueda R, Theorem B](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=7) requires unequal-degree comparisons without conductor or prime-power bounds over all finite separable extensions, together with its other hypotheses.

## 4. Reproduction

From the extracted directory with Python 3.12 and the standard library run

~~~text
python -B s6q_checks.py
python -B s6q_checks.py --csv
python -B s6p_checks.py
~~~

The first recomputes the finite comparisons and verifies the table. The second writes the table. The third rechecks the preceding layer. See the contract (earlier working file), manifest (earlier working file) and [recorded output](s6q-audit/stdout.txt). The driver includes the mixed pair norm and line sums, the monomial sums, residue computations, a comparison of the two formula sets and an exhaustive test of the decoder. Agreement of two formulas in code cannot validate a shared mathematical assumption or replace the integral proofs.

The previous archive Local-Langlands-Swan-Six-Unequal.zip has SHA-256 digest c593ec8f4e54b6b18f73622bf88bd8424dc271b5ca20a6a2f3b6885920e4dad2. Its 167 members are preserved byte for byte. SWAN6Q-SHA256SUMS.txt lists the digests of all other members of the present archive.
