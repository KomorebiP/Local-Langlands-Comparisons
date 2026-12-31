# Matching the torsion-one assignments

I use the arithmetic models of [S4-wild](S4-wild.md) and the split models of [S4-types](S4-types.md) with the choices there. The raw arithmetic representatives are $J,Q,M_r$ with $r\in\{1,-1,i,-i\}$. In this note $Q$ denotes a representation. When I invoke the quartic theorem I mean [Ueda, Theorem I.1](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=5).

## 1. Choosing a common lift

Match $J$ to $B$, $Q$ to $C$, and $M_r$ to $A_{r^{-1}}$. Before centering, the determinants at $t$ are $1,1,r^{-1}$. Put $u=r^{-1}$. Choose the arithmetic odd-exponent signs so that the roots against $D$ on $J,M_r$ are respectively $1,u$, and the root of $Q$ against $P_0$ is one. This is possible by [S4-wild §§2–4](S4-wild.md). In particular $g_r^2=r^2=u^2$. Starting at $g_r=r$ requires the unramified quadratic twist when $r^2=-1$. The other displayed comparisons have even exponents, so this change fixes them all.

The two sides now give this same table before centering. Here $\zeta$ and $B_j$ are as in [S4-types](S4-types.md). The sign of $P_0$ in the $Q$ test is coordinated with the odd-exponent normalization above.

| Row | $W$ | $D$ | $B_*$ | $B_j$ | $P_0$ |
|---|---|---|---|---|---|
| $J$ | $1$ | $1$ | $1$ | $\zeta^j$ | $1$ |
| $Q$ | $-1$ | $1$ | $1$ | $\zeta^j$ | $1$ |
| $M_r$ | $r$ if $r^2=1$, otherwise $-1$ | $r^{-1}$ | $r^2$ | $-r\zeta^j$ | $1$ |

There is a normalization trap in the $B_j$ comparison of S4-types §1. Its centered formula at $B_j$ has multiplier $-u$. Removing the twist $z^8=r$ divides by $z^{16}=r^2$, giving $-r$ on the raw row. The standard exponent is four. Shifting both models by the same $z$ with eighth power the inverse determinant therefore identifies all 48 centered lifts, including the standard value and all equal-level comparisons. The conductor is always the pair dimension plus the indicated pair Swan. Since the odd test root uniquely fixes the centered lift inside a given orbit, dualizing the assignment or transporting it by a field isomorphism gives the same match. In making this last assertion also use $W^2/\det(t)$ to distinguish the four $M_r$ on both sides, and the usual transformation of local constants under a change of additive character with equal centers. All other comparisons must hold on this fixed assignment.

## 2. Common ranges

For a tame test of rank $m$ the answer is $W^m\det L(t^4)$ by the argument of [Binary-two §2](Binary-two.md). Suppose $y=\operatorname{Sw}(L)/m\ge1$ and the large row is centered. The answer is $W(L)^8$. On the split side see S4-types §5. Arithmetically use [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) for $y>1$. For equality apply [S4-two §§4.2 and 4.5](S4-two.md) with a single rank-eight entry in the tame part of the Brauer decomposition. Its last action is through one scalar by irreducibility on wild inertia and centrality of the last lower group in the wild group. This remains so on tame restriction. The common last-digit sign in §4.5 is raised to $8/2=4$ and the determinant evaluates to one. This includes mixed characteristic. No positive-depth character comparison remains.

## 3. The four intervening tests for $J,Q$

For the next calculations take the normalized Swan-one rows $D_3,D_4$ with root one. I work in equal characteristic and transfer just the final comparisons below one by [Dyadic §4](Dyadic.md).

**The cubic of Swan one.** Take $D_3=\operatorname{Ad}D$. The adjoint is irreducible since the tame cubic acts transitively on the three nonidentity quaternion characters. It has Swan one, determinant one and root one by [R4-equal §1](R4-equal.md). As a representation of wild inertia $D\otimes D_3$ consists of three copies of $D$, by uniqueness of the quaternion constituent with the given central sign. Thus $D\otimes D_3=D\otimes U$ for a tame $U$ of dimension three, by evaluating the wild intertwiner space. Its determinant is unramified of square one. Hence $W(J\otimes D_3)=W(J)^3$ by tame twisting at exponent four. On $L_4$ the projective action of $D$ on wild inertia is trivial by S4-wild §1, so $D_3|_{L_4}$ is tame of determinant one. The same comparison on the inducing row, with the same induction constants by dimension, gives $W(Q\otimes D_3)=W(Q)^3$.

**The quartic of Swan one.** In $J\otimes D_4$ the factor $\operatorname{End}(D_4)$ has largest break $1/5<1/4$ by [Wild-route §5](Wild-route.md) and determinant one. Thus strict twisting against $D$ gives $W(D)^{16}=1$. The product $Q\otimes D_4$ is orthogonal of determinant one as a tensor of two symplectic entries. Its root is one by [Deligne (1.4)–(1.5)](https://publications.ias.edu/sites/default/files/Number26.pdf#page=3) in characteristic two.

**The cubic of Swan two and the quartic of Swan three.** Let $y=2/3$ or $3/4$. The lower comparisons over $F$ and the single-quadratic calculations of [S4-four §§3–4](S4-four.md) imply
$$
 W(D\otimes L)^4=W(L)^8.
$$
Indeed for a single quadratic the correction is a fourth root at the cubic and a sign at the quartic. Strict twisting by $D_4$ against $D\otimes L$ gives the desired result for $J$, since $1/4<y/2$.

For $Q$ put $U=\operatorname{Ind}_{L_4/F}\chi_u$ with $\chi_u$ as in S4-wild §1. The break of $L|_{L_4}\chi_u$ is $4y-1>1$. Thus strict comparison with the determinant-one rank-two inducing factor over $L_4$ and induction in equal dimensions give
$$
 W(Q\otimes L)=W(U\otimes L)^2.
$$
On wild inertia $U$ consists of two copies of $D$. Indeed its restriction is induction from the index-four wild subgroup of the scalar character of $D$ there. Frobenius reciprocity gives two copies since that restriction of $D$ is twice the scalar. Hence $U=D\otimes T$ with $T$ tame of dimension two. Here $\det U$ is unramified quadratic or trivial by induction, as $\chi_u$ is quadratic and the degree-four permutation determinant is a sign, both tame on ground units in this computation. In detail $\chi_u$ vanishes on $1+tO_F$ and the permutation determinant is trivial on the wild translations of four letters. Hence $(\det T)^4=1$ and $\det T$ is unramified. Tame comparison for $T$ against $D\otimes L$ contributes $\det T(t)^{2\operatorname{Sw}(L)}$, whose square is one. This gives $W(Q\otimes L)=W(D\otimes L)^4$ as claimed.

## 4. The four octic inductions

Use [S4-wild §§5–6](S4-wild.md) for $M_r$. At the cubic of Swan two it is essential to multiply the result on the raw lift by $z^{16}=r^2$. At the quartic of Swan three one instead has $z^{24}=r^3$. Section 6 works on the **centered** row directly. In particular there is no additional $r^3$ factor to apply to that section. The dichotomy there uses monomial induction or the projective group of order sixteen with a symplectic pairing. All cases give $W(L)^8$ at these two levels. The tests $D_3,D_4$ give the third and fourth powers of the centered standard value. This matches [S4-types §§1,5](S4-types.md).

Combining §§1–4 with the conductor tables gives the proposed comparison on all six torsion-one families. The argument uses the contact computations of S4-types §7 including the Whittaker row at the weak cut and the octic computations of S4-wild §§3–6. The finite code checks selected coefficients, signs and chain identities. It does not independently prove the projected functional identities.
