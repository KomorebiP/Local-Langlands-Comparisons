# A residual comparison and the missing ninth digit

30 December 2026 · Argument for review

I treat the effect of the lower-level part of a test at level one. I use the rank-at-most-four inputs of [S5-Q4 §3](S5-Q4.md) and the integral comparisons of [S5-unit §8](S5-unit.md). The new difficulty concerns an elementary symmetric sum one digit beyond its immediate leading bound. I first detect that digit using a separate twist of break nine.

## 1. The auxiliary twist

Let $F$ have two residue elements and let $K=F(u)$ with $u^8=t(1+u)$, in either characteristic. Let $R$ be one of the four rank-four parameters of Swan three over $F$. Choose the unramified lift to have trivial determinant. Write $M=R_K$ or its dual. It has sole break five by the index change at $1/7$. For **every** line $\eta$ of break nine over $K$ I obtain
$$
 W_K(M\eta)=W_K(\eta)^4 .                                          \tag{1}
$$
The choice of additive character does not affect (1). I use the ramification structure in [S6-wild §2](S6-wild.md), [S4-wild §6](S4-wild.md) and [Dyadic §4](Dyadic.md). The two cases below need only the original representation and permutation actions, all below one over $F$, and upper index changes. In particular they apply after length-one transfer of those actions.

For a monomial quartic use $U=K$ and let $e=1$. Its permutation action restricts to a transitive quartic action of sole positive jump $b=8/3-1=5/3$, since the original wild translations at $1/3$ survive. For a tower take $U=K(t^{1/5})$ and $e=5$. Its projective wild translations remain full at $8(3/5)-1=19/5$ over $K$. After killing the tame action the four weights of a Frobenius-stable maximal isotropic plane give a quartic permutation of jump $b=19$ over $U$. Such a plane exists by the odd count in S4-wild §6, or use the subfield plane of the tower. The choice of tame lift of Frobenius is immaterial to the count. The action of wild inertia on these weights is the regular quotient by the plane.

In both cases $M_U=\operatorname{Ind}_{H/U}\gamma$ for a totally ramified quartic with a single positive permutation break $b$, wild translations regular, and tame splitting over $H$. Put $n=9e$, $s=5e$. Then $\gamma$ has break $m=4s-3b$, the pullback of $\eta_U$ to $H$ has break $N=4n-3b$, and
$$
 j=N-m=16e,\qquad N>2m,\qquad n>2b.
$$
For the permutation $\mathcal P$ of $H/U$ strict [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) gives
$$
 W_U(\mathcal P\eta_U)=W_U(\eta_U)^4\det\mathcal P(C^{-1})
$$
where $C$ linearizes $\eta_U$ at depth $\lfloor n/2\rfloor+1$. Here and below use additive conductor ideal $\mathfrak p_U$ and the trace pullback to $H$.

I check that **the same $C$** linearizes $\eta_H$ on depth $j$. Use the valuation giving a prime of $H$ value one. The different exponent is $3+3b$, so the trace of the $j$-th ideal has $U$-valuation at least $\lfloor(j+3+3b)/4\rfloor$, enough in both cases. For $z$ in that ideal, write its conjugates as $z+\delta_i$. Then
$$
 v_H(\delta_i)\ge j+1+b.
$$
Indeed the leading digit of valuation $j$ can be subtracted in $U$ since $4\mid j$. On elements of valuation at least $j+1$ the conjugate difference gains at least $b$, by the single lower jump in the splitting field divided by its tame index over $H$. Equivalently the three nonzero conjugate differences of a prime have equal valuation $1+b$ by the regular translations and single jump. The second elementary sum is
$$
 6z^2+3z\sum_i\delta_i+\sum_{i<l}\delta_i\delta_l.
$$
For the middle term use $\sum\delta_i=\operatorname{Tr}z-4z$. Each displayed term has valuation strictly above $4n$, using $v_H(2)\ge32e$ and $2(j+1+b)>4n$. Higher sums have valuation at least $3j>4n$. The norm expansion proves the assertion, including the correct valuation of $C$ by the different.

Averaging the two Tate sums on depth $j$ thus gives the ratio $\gamma(C^{-1})$ since $N+1-j=m+1$ and $j>m$. Induction and the permutation identity yield $\det M_U(C^{-1})=1$ for the quotient on $U$. The quotient on $K$ raised to $e$ equals this one by tame induction and strict twisting, since the permutation determinant of $U/K$ is unramified and both sides have the same exponents. The original quotient has two-power order by DH 4.2 applied to $M-4$. This proves (1).

## 2. Reading the digit

Use additive conductor ideal $\mathfrak p_K$. For the constituents of $M$ take the field parameters $S_j$ of the rank-at-most-four comparison, using all repetitions, and set $S=\bigoplus S_j$. In a scalar twist use the sum of the scalar linearizer and the lower parameter, as in [S5-unit §8.1](S5-unit.md). I claim
$$
 v_K(E_2(S))\ge-8.                                                  \tag{2}
$$
Here $E_i$ denotes the elementary sum with multiplicities. The initial bounds are $v(\operatorname{tr} S)\ge-2$ from the tame determinant on strict scalar units, $v(E_2)\ge-9$ from S5-unit (11), and $v(E_i)\ge-5i$ otherwise. Indeed on cancelling the common scalar of break five all remaining levels are strictly smaller. The equal leading digit of four eigenvalues contributes zero to $E_2$.

Apply the split comparison against a line of break nine with dual coefficient $D$ of valuation $-9$. Use the nilpotent reference with trivial center in each dimension, multiplying over constituents. The cut nine has only strict increments as all shifts are integers. Thus the graph and strict traces cancel as in S5-unit §8.2. One can alternatively compute directly with the standard Fourier integral of [S6-standard §1](S6-standard.md) for the scalar twist. Choose a maximal lattice order $\mathfrak M$ at a vertex of the chain. On $1+u^5\mathfrak M$ the untwisted character is strict because the least shift is at least $5-3/4$, and the line on determinants is strict as well. Since $S\in u^{-5}\mathfrak M$, the Fourier support of the inverse character is $(S-D)+u^{-4}\mathfrak M=(S-D)(1+u^5\mathfrak M)$. Dividing by four copies of the scalar formula leaves the additive trace of $S$, the inverse character at $1-S/D$, and the inverse line on its determinant. Here the rank-four restriction remains wild irreducible by the surviving projective translations for a tower, or by the distinct weights and transitive action for a monomial. The same calculation works constituent by constituent. In the forward unit $1-S/D$ the shift is at least four, so the inverse character gives $\psi_K(\operatorname{tr}(S^2)/D)$. This is one by $\operatorname{tr} S^2=(\operatorname{tr} S)^2-2E_2(S)$ and $v_K(2)\ge8$. The scalar factors cancel by the product determinant. In the reverse direction the product is
$$
 1-\operatorname{tr} S/D+ E_2(S)/D^2+\cdots.
$$
This has shift at least seven. The first term of its strict phase cancels the monic frame phase. Terms of order three and higher have positive valuation after pairing with $D$. Thus the only remaining sign is $\psi_K(E_2(S)/D)$. For multiple constituents one may first multiply the reverse units as they act on the same line. Formula (1) forces that sign to be one. The residue field is binary, proving (2).

## 3. Residual twists for the induced rows

Write $B$ for a line of odd break $n$ and $P$ for a residual representation with tame determinant, dimension $r\le4$, and levels at most $s$. Write $A$ for the inducing entry of dimension $d$. I prove
$$
 \frac{W(A\otimes BP)}{W(BP)^d}
   =\left(\frac{W(AB)}{W(B)^d}\right)^r                            \tag{3}
$$
in the following situations. The first three rows arise from the indicated fields of [S6-wild](S6-wild.md), with possible unramified scalar extension. Here $P$ comes by restriction from the residual part of an inertia-irreducible test as in S5-unit §9, of rank times unramified degree at most four. In the third row I also allow the quartic $K_j$ of [S6-two](S6-two.md) with $d=1$ and restriction of the binary residual quartic. The last row will be used for the primitive quartic over the unramified quadratic.

| Field | $n$ | $s$ | $d$ | Level $m$ of $A$ |
|---|---:|---:|---:|---:|
| First octic | 7 | 5 | 1 | 5 |
| Second octic | 5 | 3 | 1 | 3 |
| Quartic of jump $1/3$ | 3 | 2 | 1 or 2 | 2 |
| Quartic of jump three over the tame quintic | 11 | 6 | 1 | 6 |

For a line $A$ take a strict linearizer $H$. For $d=2$ take its field parameter $H$, with the scalar of level two added to that of the lower quadratic. For $P^\vee$ take parameters $S_j$ as in §2 and put $S=\bigoplus S_j$. Take $C$ linearizing $B^{-1}$ at depth $(n+1)/2$. Then $C+S_j$ are the scalar-twisted parameters. These choices and the treatment of repeated parameters use [S5-unit §8.1](S5-unit.md). In particular reductions to the field action are made after forming the translating polynomial with its full multiplicities.

I give the comparison at the odd cut $n$ with conductor ideal $\mathfrak p$. The identity is unchanged by additive scaling. Use [Ueda R (7.4), (7.9), (7.12)–(7.13)](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=39) as in S5-unit §8.2. The powers weights have integral differences. Thus even the weak increments are strict, and terms of order two in them pair trivially with the first companion since $m<n$. The two initial relations at the meeting are coprime, so comparison with the nilpotent reference leaves the two translations and the monic phase, which cancels in (3). The forward actions can be multiplied. For the quadratic case absorb any extra line twist of $D(u)$ into the inducing scalar. The original odd-index rank-two type is one-dimensional on its field units and its scalar twist preserves this property.

The forward ratio acts inversely on $A$ and has argument
$$
 1+\sum_{i=1}^r \frac{(-1)^iE_i(S)}{(H-C)^i}.
$$
The first term has shift at least $n-\lfloor s/2\rfloor$ by the tame determinant. The second has shift **strictly above** $m$ in every row. In the first use (2) when the original residual has level $3/4$, necessarily a binary quartic. Otherwise the residual level is at most $2/3$, giving $s\le13/3$ there. In the third row only level $3/4$ can reach $s=2$ and its four equal leading digits improve the second sum just as in §2. Elsewhere the basic bound $2(n-s)$ suffices. All terms of degree at least three have shift above $m$. The first term is strict in each row, giving phase
$$
 \psi\left(-\operatorname{tr}\left(\frac{H}{C-H}\right)\operatorname{tr} S\right).
$$

For $d=1$ the reverse unit is $L(C+S_j)$ with $L(Z)=1-H/Z$. Its central part $L(C)$ has the same total action as with $r$ copies of $B^{-1}$ by tameness of $\det P$. The remaining increment is $HS_j/((C+S_j)(C-H))$, of shift at least $2n-m-s>n/2$. Its strict trace after multiplication by $C+S_j$ cancels the forward phase exactly. For $d=2$ write $L(Z)=1+a_1/Z+a_2/Z^2$, with $v(a_1)\ge-1$ by the strict scalar trace and $v(a_2)=-4$. In fact the lower quadratic has level at most $3/2$ and twice the added scalar has valuation at least $-1$. The forward trace $\operatorname{tr}(H/(C-H))$ has valuation at least two by expansion and the bound on $a_1$, so the phase is one. In $L(C+S_j)/L(C)$ the second coefficient term gains at least two extra digits by squaring, hence has shift at least four. The first has shift at least three and summed strict trace $-a_1\operatorname{tr} S/(C L(C))$ of positive valuation. This proves (3).

For the binary inductions replace the permutation in the denominator by the corresponding number of copies of the test as in S5-unit §§1,6. All permutation jumps are below $1/2$ and the possible unramified permutation sign for the quartic is raised to the even power $d=2$. Induction in dimension zero gives precisely (3) over the compositum. Thus the effect of the original residual of rank $r$ is the $r$-th power of the line answer, including the case when that line answer has order four.
