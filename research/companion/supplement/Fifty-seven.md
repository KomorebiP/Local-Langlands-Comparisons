# The binary rank-four table through Swan two

Research proof for review · 30 December 2026

**Conclusion.** All 57 conditions from [Standard §4](Standard.md) follow using Fukuhiro Ueda's local quartic theorem. The proof identifies the previous compact-induction labels, including the scalar choices. For 28 entries there are also direct matrix derivations bypassing that theorem. The other 29 conditions use it here.

I use [Ueda, *Local Constructions for the Local Langlands Correspondence for GL4*, Theorem I.1 and (I.1), pp. 5–6](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=5) with its stated local inputs. It gives a bijection carrying determinant to center, equivariant for character twists and matching epsilon factors against every rank-one and rank-two generic test, in both characteristics. The proof is assembled [in §26.1, pp. 1416–1418](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=1416). This input was missing from the previous checkpoint. I have checked its statement, normalization and applicable cases without independently auditing the entire preprint.

## 1. Conventions and entries

Take any local $F$ with residue $\mathbf F_2$, uniformizer $t$, and $\psi$ of conductor ideal $\mathfrak p$ inducing the residue sign. Use $W$ for the central epsilon value at $1/2$. Normalize centers and determinants to one on $t$. The unequal ranks have trivial Euler factors. The ordinary conductor $a$ and central value give the function $W\,2^{-(a-4r)(s-1/2)}$ against rank $r$. I specify one lift per inertial class. Use unramified shifts and determinant scaling for other lifts and additive characters.

Let $E/F$ be unramified quadratic, choose $c\in\mathbf F_4^\times$ of order three, put $\zeta=\exp(2\pi i/3)$, and write $\xi_j(c)=\zeta^j$, $j=0,1,2$. Let $\chi$ be the conductor-two quadratic character with $\chi(t)=1$.

* In rank two take the normalized tame $T$ and the Swan-one $D$ with $W(D)=1$. The five new test orbits are $D\chi$, $T\chi$ and $S_j$ for $j=0,1,2$. Here $S_j$ is induction of the line with prime value $-1$, last digit $c$ and tame units $\xi_j$ over $E$. On $1+tx$ its value is $(-1)^{\operatorname{Tr}(c\bar x)}$. The scalar case $T\chi$ has last digit one and a regular residue character. Use the local rank-two theorem on these columns.
* The old rank-four rows are the tame $L_1,L_3,L_7$, indexed by exponents of regular characters on $\mathbf F_{16}^\times$ with prime value $-1$, and $X$ of Swan one with standard root one.
* The new torsion-two rows are $B_*$ with $a=1$, regular residue character and $W=1$, and $B_i$ with $a=c$, residue character $\xi_i$ and $W=\zeta^i$, for $i=0,1,2$. These choices satisfy [Standard §2](Standard.md) since $(\zeta^i)^2=\xi_i(c)^{-1}$. The matrix value at $\beta$ is $W^{-1}$.
* The last orbit $P$ has torsion one. Let $u=\exp(2\pi i/8)$ and take $P=R_u$ in [R4-arithmetic §1](R4-arithmetic.md). Its root against $D$ is $g=u^3$. Write $P$ also for the matrix representative determined in §4 below.

## 2. The 57 conditions

The entries are central values. An empty cell indicates a previously settled comparison. Each indexed $i$ represents three rows.

| Rank four | $T$ | $D$ | $D\chi$ | $T\chi$ | $S_j$ for each $j=0,1,2$ |
|---|---|---|---|---|---|
| $L_1,L_3,L_7,X$ | | | $1$ | $1$ | $\zeta^{-j}$ |
| $B_*$ | $1$ | $-1$ | $1$ | $1$ | $\zeta^{-j}$ |
| $B_i$ | $\zeta^{-i}$ | $\zeta^i$ | $1$ | $1$ | $-\zeta^{-j}$ |
| $P$ | $-1$ | $g$ | $1$ | $1$ | $\zeta^{-j}$ |

The two extra entries are $W(P)=g^2=-u^2$ and $W(P\chi)=1$. Their ordinary conductors are six and eight. Every displayed pair with a new small entry has ordinary conductor 16. For the new large entries against $T$ the conductor is 12. Against $D$ it is 10 on $B_*$, 12 on $B_i$ and 11 on $P$ by [Second-layer](Second-layer.md). Counting the orientation condition at $(P,D)$ once gives $20+28+7+2=57$.

## 3. Arithmetic derivation

The two scalar twists $T\chi,D\chi$ have fourth power of the standard root one by the character formulas. The elliptic tests satisfy $W(S_j)^4=\xi_j(c)^{-4}=\zeta^{-j}$ by [R4-arithmetic §4](R4-arithmetic.md). For every old large row the break is strictly less than half the break one of a new small entry. [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) gives the fourth power of the smaller root. The direct matrix proofs for these twenty entries are in [R4-level-one](R4-level-one.md). The values for $B_*,B_i$ against $T,D$ are proved on both sides in [R4-equal](R4-equal.md). The entire $P$ row follows arithmetically from [the tensor induction](R4-arithmetic.md). I give the remaining twenty arithmetic calculations here.

Write $B=\operatorname{Ind}_{E/F}A$ for any of $B_*,B_i$ with residue label $a$ and determinant character $\xi$ on units upstairs. All additive characters upstairs are trace pullbacks. For $S=\operatorname{Ind}_{E/F}\lambda$ of last digit $b$, with $b=1$ or $c$, the tensor root is
$$
 W_E(A\lambda)W_E(A\lambda^\sigma),
$$
since the outer induction constant has fourth power one. The rank-two endpoint formula of [Dyadic §4.1](Dyadic.md) and [Character twists (1)](Character-twists.md) supplies the determinant terms $\xi(b)^{-1}\xi(b^2)^{-1}=1$ and the extra sign
$$
 (-1)^{\operatorname{Tr}_{\mathbf F_4/\mathbf F_2}(a(b^{-1}+b^{-2}))}.
$$
This is negative precisely when both $a$ and $b$ are nonidentity. The line factors give $W_E(\lambda)^4=W_F(S)^4$ by conjugation invariance. This covers sixteen entries.

For the last four take the test $D\chi$. Over $E$, write $A=D_a\theta$ for a determinant-one rank-two row times a tame character with prime value $\pm1$. Let $V=D_a\otimes D|_{W_E}$ and $\alpha=\chi\circ N_{E/F}$. Then $W_E(V\alpha)=1$. Indeed $(D_a\alpha)\otimes D|_{W_E}$ is the tensor of two determinant-one symplectic representations. Its orthogonal action lifts through the spin cover as in [R4-equal §1](R4-equal.md). To restore the order-three part of $\theta$, the ratio $W_E(V\alpha\theta)/W_E(\alpha\theta)^4$ has two-power order by [Deligne–Henniart 4.2](https://publications.ias.edu/sites/default/files/Number43.pdf#page=20) applied to $V-4\mathbf1$ against the line of break one. Here $V$ has largest break at most $1/2$. The ratio changes by an odd-order root under the order-three twist by 4.6, so stays one. The fourth power of the line root stays one since the twisting element of $\alpha$ is $t$ modulo principal units. The unramified sign is killed by the exponent four. Induction back has fourth power of the induction constant, hence the desired root is one.

## 4. Why these are the matrix entries selected earlier

Use the existence part of Ueda's Theorem I.1. Any partner it supplies has the right Swan conductor by the trivial test. Its unramified stabilizer is the same by bijectivity and twist compatibility. Its pair conductors and standard root agree by (I.1). The rank-two partner is the one fixed here by rank-two uniqueness. I now show that the listed data suffice to recover the chosen matrix rows.

1. For the old tame rows the rank-four algebraic induction in [Ueda (1.1.3) and Proposition 1.1.19](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=36) has the unramified correction $-1$ on the inducing uniformizer as in the Green prescription. Alternatively the standard values separate these three cases. For $x$ a root of $X^4+X+1$ and $\epsilon$ a primitive fifteenth root, the sums $G_j=\sum_{l=0}^{14}(-1)^{\operatorname{Tr}(x^l)}\epsilon^{-jl}$ have $G_3=4$, $G_1+G_7=2$, $G_1G_7=16$. These follow by reducing powers modulo $X^4+X+1$ and the fifteenth cyclotomic polynomial. The normalized roots have the same common normalization on both sides by [Ueda, Proposition 21.5](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=157). The old Swan-one row is fixed by its standard root since there is only one inertial class.
2. Among the new torsion-two rows the pair conductor against $D$ singles out $B_*$. On the other three $W^2$ has three distinct values by [Standard §3](Standard.md), so all inertia assignments are forced. In each such orbit the exponent two makes $W$ distinguish the two normalized lifts. Thus the partner given by the theorem is exactly the type in Standard with the stated rotation value.
3. There is precisely one new torsion-one inertial orbit on each side. Fix **any** normalized matrix representative $\pi_0$ in it, and put $h=W(\pi_0\times D)$. The supplied partner is a normalized twist of $\pi_0$, so $g/h\in\mu_4$. This is the required fourth-root condition from Standard, which concerns a **ratio**. The absolute target satisfies $g^4=-1$. With $\nu_z(t)=z$ the unramified character, take
$$
 \pi_P=\pi_0\nu_{(g/h)^3}.
$$
The pair exponent is three, and $3^2\equiv1\bmod4$. Consequently this is the unique normalized lift with the required pair root against $D$. All other entries in the row follow for this same representative from the theorem. The choice is computable by a single reference pair evaluation with [Local computation §§4–6](Local-computation.md).

This proves the alignment of the table and verifies the 57 conditions relative to the stated inputs. No direct matrix evaluation for the 29 theorem-dependent conditions is asserted. For a numerical orientation check one can vary the reference through all four normalized lifts. This checks the inverse exponent once the root condition is known, and does not establish that condition on its own.

## 5. What can be replayed

The [exact table script](r4_table.py) enumerates all cells and calculates the displayed targets as powers of a primitive 24th root. It checks the small-field signs and the finite Gauss identities, while [the shell script](r4_shell.py) replays the two residue-ring calculations of R4-level-one. The [CSV](rank-four.csv) includes the conductor, exponent, phase and proof route of every condition. The scripts neither compute arbitrary Rankin–Selberg integrals nor verify the imported theorems.
