# A local construction for GL₈ at Swan six over a binary residue field

30 December 2026 · Research draft for independent review

[Reconstruction in three tests](S6r-separation.md) · [392 normalized comparisons](swan-six-comparison.csv) · [504 centered classes](swan-six-centered.csv) · [Decoder](s6r_decode.py) · [Previous checkpoint](START-EQUAL.md)

## 1. Proposed statement

Let $F$ be a nonarchimedean local field with exactly two residue elements, in either characteristic. I obtain a proposed bijection between the irreducible complex Weil parameters of rank eight and Swan conductor six and the corresponding supercuspidal representations of $\mathrm{GL}_8(F)$. It preserves determinants as central characters, commutes with unramified twists, and preserves the $L$ and epsilon factors against **every irreducible test of ranks one through four**, with unrestricted test conductor. This is the comparison $C_F(8,6)$ in the project. It includes $F=\mathbf Q_2$ and $F=\mathbf F_2((t))$.

I use the lower-rank maps and conventions of [Binary-five §1](Binary-five.md), in particular [Ueda Q, Theorem I.1](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=5) and the split integral machinery of [Ueda R, §§7, 16 and 18](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=35). I make no use of a previously chosen rank-eight correspondence to assign the partners. The statement rests on the local arguments cited below. The finite calculations are reproducible. Independent mathematical review is outstanding.

The new work covers the 28 families with no nonidentity unramified self-twist. Each contributes eight centered classes. The [preceding calculation](START-EQUAL.md) covered the 70 families with two self-twists, including the identity, each contributing four centered classes.

| Self-twist number | Families | Centered classes | Equal-level expressions compared |
|---|---:|---:|---:|
| One | 28 | 224 | 112 |
| Two | 70 | 280 | 280 |
| Total | 98 | 504 | 392 |

Here a centered parameter has determinant one on the chosen prime $t$. Centering on the split side has the same meaning for the central character. All these characters are unramified by the level bound and the binary residue field.

## 2. Proof of the assignment

I use geometric reciprocity, the additive character of conductor ideal $\mathfrak p_F$, the ordinary pair, and $W$ for the standard root at $1/2$. Use $P_Y$ for the pair root against $Y$. In the split integral the companion represents the dual of the second entry. Use $R_0,R_1$ with symplectic roots one, and $C_\pm$ with $W(C_\pm)=\exp(\mp2\pi\mathrm i/16)$, as in [S6r-five §1](S6r-five.md). These fix the test lifts in the table.

The counts and conductors are from [START-SIX](START-SIX.md). The standard and unequal-level comparisons are from [S6p-assembly](S6p-assembly.md), with the correction on twelve residue actions in [S6q-nonbinary](S6q-nonbinary.md). As the common level is $6/8=3/4$, the only equal-level tests through rank four are the four named quartics and their unramified twists. For self-twist number two the remaining identities and exact choice of residue extension were proved in [START-EQUAL §§1–2](START-EQUAL.md).

For self-twist number one, the [arithmetic inventory](S6-wild.md) and [split models](S6-models.md) give the following three cases. The tables in the cited arguments have the same four coordinates, in the order specified in [S6p-assembly §3](S6p-assembly.md).

| Critical index | Families | Pair Swans | Arithmetic calculation | Split calculation |
|---|---:|---|---|---|
| 1 | 4 | 19, 20, 22, 22 up to order | [Two tensors and two inductions](S6r-one-arith.md) | [Closest quartic](S6r-one.md) |
| 3 | 4 | 21, 21, 22, 22 | [Second octics](S6r-octic.md) | [Two tower tests](S6r-three.md) |
| 3 | 4 | 22, 22, 21, 21 | [Quartic inductions](S6r-quadratics.md) | [Two monomial tests](S6r-three.md) |
| 5 | 16 | 23, 23, 23, 23 | [First octics](S6r-octic.md) | [Four tests at one cut](S6r-five.md) |

Here is the explicit choice of the split family.

* At index one the unique nearest test determines it. If the predecessor is $U$, the nearest ordinary test is $U^\vee$. The pivot formula is $P_{U^\vee}^2/W=W(U^\vee)^2$.
* At index three I write $L=\theta(1+h)$ for the remaining first-unit value of [S6r-three §1](S6r-three.md). For the second octics $L3.j$ put $a=0$, $b=j\bmod 2$ and $L=\mathrm i^{(-1)^b j}$. Substitution in (1) there gives $\mathrm i^{bj},\mathrm i^{-j}$ for the first two columns. Formula (2) gives $w_\pm^{22}\mathrm i^{-j}(\pm\mathrm i)^{1-b}$ for the other two, as in [S6r-octic (3)](S6r-octic.md). For the quartic inductions use $a=1$, $b=1$ on $I$ and $b=0$ on $J$. Take $L=\mathrm i$ for $I0,J2$ and $L=-\mathrm i$ for $I4,J6$. The four resulting tuples are exactly [the induction table](S6r-quadratics.md). Thus all four pairs left tied by unequal levels are separated.
* At index five write $L1.j.l$ with $0\le j<8$, $0\le l<2$. Take $b=j\bmod2$, $c=l+b\bmod2$, and choose the unique extension at these bits with $I=W^4=\exp(2\pi\mathrm i\,3j/8)$. The two formulas agree since $1-l=(1+b+c)\bmod2$. The [mixed-characteristic calculation](S6r-transfer.md) checks that the digit used in the actual upper-level probe agrees with the transferred digit even when $j$ is odd.

For every family this gives simultaneous equality of the normalized expressions and all earlier invariants. To see why this suffices, write $s_j$ for the four pair Swans. At torsion one let $p$ index the **first odd** $s_j$. First match centered lifts with identical $W$. Each value of $W$ occurs twice. Equality of $P_p^2/W^{k_p}$ gives equality of $P_p$ up to sign. The unramified sign twist fixes $W$, interchanges those two lifts and reverses $P_p$. Thus exactly one lift has the prescribed pivot. The remaining three ratios $P_j/(P_p^{s_j\bmod2}W^{k_j})$ now give equality of the actual roots. The exponents $k$ lie between zero and three and are fixed by the congruences in S6p-assembly §3. At torsion two each $W$ already occurs once per family, and all the pair Swans are even.

This prescription is equivariant under centered twists by the conductor law, and extends to every unramified twist because the stabilizers agree. The pair Euler factors are one by irreducibility and the unequal ranks. The already matched conductors and roots give the entire epsilon functions, including all unramified changes of the tests. The common determinant and central characters give the same change of additive character. This completes the proposed deduction under the local inputs.

## 3. How to use the tables

The [comparison table](swan-six-comparison.csv) records one row per family and test. The two columns ending in **_48** are exponents on $\exp(2\pi\mathrm i/48)$ of the indicated normalized expression, including the old data converted from twenty-fourths. Raise the named pair root to the column power, divide by the indicated other pair root if present, then divide by $W$ to the specified power. The split label gives the assignment above. **I48** and **L48** in that label are exponents on the same forty-eighth root.

The [centered table](swan-six-centered.csv) gives the actual roots in **192nds**. For a pivot square of exponent $2z$ modulo 192, take the unique $0\le z<96$ and use $z+96\,\text{pivot_sign}$ for the actual pivot exponent. The sign bit records the choice of lift. The two cubic columns use representatives with determinant one at $t$. I use ordinary pair Swans throughout. Add $8m$ for the ordinary conductor of a rank-$m$ test.

The [identification proof](S6r-separation.md) counts the standard factor as one test. It gives six fixed tests of minimum total rank eighteen, and an adaptive rule using at most three tests. The decoder reads roots and conductors supplied in the indicated conventions. It does not compute a local factor from an arbitrary representation presented by matrices.

## 4. Audit and corrections

* The raw octic phase lists printed in [S6-one-standard §1](S6-one-standard.md) contain transcription errors. Use [S6r-octic (1)](S6r-octic.md). The corrected lists agree with the previous executable and an independent evaluation of all twenty sums. The fourth powers used earlier are unchanged.
* The trial calculation for [S6r-quadratics §3.2](S6r-quadratics.md) first allowed extra choices of tower digits. The fifteenth norm digit shows that some would require greater precision. The final code checks that digit explicitly and uses just the two actual orientations. The four answer rows were unchanged.
* The earlier [residue-action correction](S6q-nonbinary.md) at self-twist number two remains in force. The previous files, including the old open-target tables, are kept unchanged for provenance.

From the extracted directory use Python 3.12 with assertions enabled.

~~~text
python -B s6r_checks.py
python -B s6r_checks.py --csv
python -B s6q_checks.py
python -B s6p_checks.py
python -B s6r_decode.py 0 22 24 19 96
~~~

The [driver](s6r_checks.py) first checks finite sums, mask actions, determinant and trace calculations, and equality of the new formulas. It reads the previously checked torsion-two entries. It then reconstructs the centered lifts, checks all twist orbits and performs the separation search. The second command regenerates both new tables. See the contract (earlier working file), run manifest (earlier working file) and [output](s6r-audit/stdout.txt).

I used separate AI derivations and challenge passes. None constitutes human refereeing. The critical places for mathematical review are the transfer of the two marked lines through the earlier cut, the rank-two boundary sign in [S6r-one-arith §4](S6r-one-arith.md), the inducing-line and norm calculations, and the mixed-characteristic transport. The code cannot certify those steps. For the Ueda inputs the local reference copies of GLn_Red.pdf and GL4_Complete.pdf have SHA-256 digests 69abbf709659bd9c2b81b2a013d65ccb89d4ef07908a757790f0c817aab0f34a and b36826fee5b22abab592718be24c7159a8f231b9a78bf801852a3a71df69c028 respectively.

## 5. Scope and continuation

This supplies the proposed Swan-six layer after [Swan five](START-FIVE.md). The next conductor is seven. At level $7/8$ there is no equal-level test through rank four, since the reduced denominator is eight. The inventory, split construction and unequal-level identities would still need to be established there. The unbounded prime-power hypotheses over all finite separable extensions in [Ueda R, Theorem B](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=7) are much broader. This calculation does not establish the full local Langlands correspondence independently.

The preceding archive Local-Langlands-Swan-Six-Equal.zip has SHA-256 digest 266d9d48c2bcb1cbb89efa69d06ca6c02b13a9f1fa7b7a602c61cf549ac90ba1. The current archive preserves its 192 members byte for byte. SWAN6R-SHA256SUMS.txt lists every other member.
