# The binary prime-power comparison through Swan two

Research theorem proposed for review · 30 December 2026

Let $F$ be a nonarchimedean local field with **two residue elements**, of either field characteristic. Work with complex irreducible Weil representations and supercuspidals as in [Prime-power test](Prime-power-test.md). I obtain the following conclusions using the local results and proposed calculations specified below.

1. The finite prime-power criterion holds for every $k$ on ranks $1,2,4,\ldots,2^k$ at **Swan bound two**, including its actions. The maps can be fixed simultaneously across $k$.
2. At rank eight the rows of Swan at most two match **every supercuspidal test of rank at most four, of any Swan conductor**, using the lower correspondences. Their twists by arbitrary characters do too. In particular [the half-rank comparison](Swan-bound.md) $C_F(8,2)$ holds using [Through-seven](Through-seven.md) in the lower ranks. There is no assertion here of $C_F(8,W)$ for arbitrary $W$.
3. For power-of-two ranks $n\ge8$, and a large row of Swan at most two, all comparisons with an irreducible test of smaller power-of-two rank reduce to the test's standard and determinant data, with the equal-depth Swan-one and tame cases specified below. This is a formula also for deeper tests **if matched**. It does not construct every such smaller row.

These statements use the proposed proofs of this package, the local rank-two input, and local calculations in Ueda's preprints, in particular the split integral calculations of R specified in [Separated](Separated.md). I do not invoke a completed higher-rank local correspondence in assertion 1. The use of existing theorems in constructing the lower ranks for assertion 2 is detailed in Through-seven.

## 1. The assignment

Use a uniformizer $t$ and additive character of conductor ideal $\mathfrak p$. Work first with trivial determinant or center at $t$. In our large ranks at Swan two these characters are trivial also on units, by the level $1/m<1$ and the residue field. Write $W$ for the central epsilon value and $\nu_z$ for the unramified character taking $t$ to $z$.

* In rank one take reciprocity and in rank two take the local theorem as in [Dyadic §4.1](Dyadic.md). In higher ranks at Swan zero or one take [Assembly](Assembly.md). For rank four at Swan two use [Fifty-seven](Fifty-seven.md) with the new direct argument [Four-revisited](Four-revisited.md).
* In rank $n=2m\ge8$ at Swan two the counts in [Second-layer](Second-layer.md) give exactly five inertial classes. For the four with two unramified self-twists take [Standard §2](Standard.md). In the unramified quadratic extension $E/F$ take the Frobenius orbit of the Swan-one residue label $a\in\mathbf F_4^\times$ and residue determinant $\xi$. Write $B_*$ if $a=1$ with regular $\xi$, and $B_i$ if $a=c$ with $c$ of order three and $\xi(c)=\zeta^i$ for $i=0,1,2$ and $\zeta=\exp(2\pi\sqrt{-1}/3)$. The inducing matrix type takes $\beta$ to a scalar $b$ with $b^m=\xi(a)$, and $W=b^{-1}$ selects the lift. There are $m$ normalized choices per orbit.
* For the one remaining orbit $P$ use the explicit wild induction in [Eight-arithmetic §§1–3](Eight-arithmetic.md) and the type in [Eight-matrix](Eight-matrix.md). On **each** side take the self-dual representative giving root one against $D_m$, the rank-$m$ Swan-one entry with trivial determinant or center and standard root one. Each has center or determinant $\nu_{-1}$ and standard root $-1$. Twist both by $\nu_z$ with $z^n=-1$ to get each of the $n$ normalized lifts. Then $W=-z^2$.

The maps are bijective on the indicated rows by the counts, the common self-twist orders and the matching of the actual unramified actions. The auxiliary construction of the two lifted representatives is a finite choice by the nonzero functional equation and the orientation calculation. For $n=8$ there are $4\cdot4+8=24$ normalized new entries.

## 2. Which pairs need a calculation?

Keep $n=2m\ge8$. A tame large row or one of Swan one was already handled for smaller tests through Swan one. For a test of rank $r\le m$ and Swan $w\ge2$ use [Deep-test](Deep-test.md) on the matrix side and strict [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) on the arithmetic side. Indeed $nw>2r$. The normalized answer is the $n$-th power of the test root with exponent $nw$.

For a new large row $V$ of Swan two and an irreducible test $L$ of rank $r\le m$, let $s_0$ be the pair Swan. All Euler factors are one. The ordinary conductor is $nr+s_0$ and the epsilon function is the central value times $2^{-s_0(s-1/2)}$.

| Test | $s_0$ | Central value |
|---|---:|---|
| Tame | $2r$ | $W(V)^r\det L(t^2)$ |
| Wild with $w/r\ge 2/m$ | $nw$ | $W(L)^n$ |
| $D_m$ against $B_*$ | $2m-2$ | $-b^{-(m-1)}$ |
| $D_m$ against $B_i$ | $2m$ | $\xi(a)$ |
| $D_m$ against $P$ | $2m-1$ | $z^{2m-1}$ |
| Rank three and Swan one when $n=8$ | $8$ | $W(L)^8$ times $-1$ on $B_i$, times $1$ otherwise |

An unramified shift of either entry multiplies the answer by the shifting scalar to power $s_0$. The tame determinant in the first row means the central character on the matrix side. Here are the proofs.

**Tame.** Replace the tame test by $r-1$ trivial characters and its determinant. On the arithmetic side use Deligne–Henniart with the dimension-zero determinant-one difference. On the matrix side use the scalar-class case of [R 18.18–19](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=125) and multiplicativity. The determinant is unramified and the standard exponent is two.

**Separated.** On the arithmetic side use $V-n\mathbf1$ and strict stability, or at equality [Eight-arithmetic §4](Eight-arithmetic.md) because $2/m$ has even denominator. On the matrix side use [Separated (1)](Separated.md). Equality at twice the depth is important for rank $m$ and Swan two.

**Equal.** On $P$ this is the orientation already proved. On the other four orbits use [Equal-eight](Equal-eight.md) for the matrix integral. I supply the arithmetic verification in §3.

**The extra test.** For $8$ against $3$ with Swan one use [Eight-arithmetic §§5–6](Eight-arithmetic.md) and [Separated (2)](Separated.md). These give the same nonconstant sign. In particular the second row cannot simply be extended to every strictly deeper test.

These cases exhaust the claimed pairs. Indeed for a smaller power-of-two rank $r<m$, any positive level is at least $2/m$. At $r=m$ the only smaller positive level is that of $D_m$ and its translates. At $n=8$ the only intervening integer rank is three and only its Swan-one tests are left.

## 3. The equal-level arithmetic identity in every power

The following extends [R4-equal §1](R4-equal.md). Let $D_a$ over $E$ be the symplectic Swan-one row of rank $m$ in the variable $t/[a]$ of [Dyadic §2](Dyadic.md), with $D_1$ the restriction of the downstairs $D_m$. In equal characteristic use the constant-term additive character. Write the inducing entry as $A=D_a\theta\nu$, with $\theta(t)=1$ tame, $\theta^m=\xi$ on units, and $\nu$ unramified with $\nu(t)^m=1$. This is possible since $m$ is prime to three and $\det A(t)=1$. Put $Q_{a,d}=D_a\otimes D_d$.

The induction constant for $A\otimes D_1$ is raised to the even power $m^2$, so it suffices to compute $W_E(Q_{a,1}\theta\nu)$. The root of $Q_{a,d}$ is one by [Deligne, (1.4)–(1.5)](https://publications.ias.edu/sites/default/files/Number26.pdf#page=3) as in [Wild-route §6](Wild-route.md). The tensor is orthogonal and lifts through the simply connected product of symplectic groups.

For distinct $a,d$ the tensor is purely wild of break $1/m$, so its tame twisting element has valuation $m$. Write $s_{a,d}$ for this element modulo principal units. Then
$$
 s_{a,d}=t^m/[ad]^{m/2}.
$$
Indeed for the two nonidentity labels, squaring coefficients exchanges the labels, preserving the tensor up to unramified twist, so the leading unit is one. Unramified twists do not change this element. The field substitution $t\mapsto[u]t$ preserves the additive character and sends the labels to $a/u,d/u$. This gives the displayed formula for all three unordered pairs. The calculation transfers to mixed characteristic by the length-one comparison of [Dyadic §4](Dyadic.md), since the representations and all their tame twists have breaks below one. Thus for $a\ne1$ the answer is $\theta(a)^{-m/2}=\xi(a)$ since $-m/2\equiv m\bmod3$.

For $a=1$, write $Q_{1,1}=\mathbf1\oplus S$. By [Second-layer §1](Second-layer.md), $S$ is purely wild with Swan $m-1$, and $W_E(S)=1$. Its twisting element is $t^{m-1}$ modulo principal units, again by coefficient Frobenius and transfer. As $\theta$ is a nontrivial residue character in this orbit, $W_E(\theta)=1$ by the three-term Gauss sum on $\mathbf F_4$. The exponent of this tame ramified line is zero. Thus the pair answer is $\nu(t)^{m-1}$. To fix this value observe
$$
 W_E(D_1)=W_F(D_m)W_F(D_m\nu_{-1})=-1
$$
by quadratic induction of the restriction and the even power of its induction constant. As the tame element of $D_1$ is $t$, we get $b^{-1}=W_E(A)=-\nu(t)$. Hence the answer is $-b^{-(m-1)}$, proving the claim.

## 4. Coherence and consequences

At Swan two in rank $2m$ the pair Swan against $D_m$ distinguishes $B_*,P$ and the set of three $B_i$. On the latter $W^m=\xi(a)^{-1}$ separates the three orbits. On either torsion-two kind $W$ then selects the normalized lift. On $P$ the exponent $n-1$ is coprime to $n$ and the root against $D_m$ selects it. The same separation holds in rank four. Thus a solution on these rows with our lower maps is forced. The standard and detecting tests are among the allowed unequal prime powers.

This proves compatibility with duals and field isomorphisms by applying uniqueness to the transformed maps, using the functional equation, the determinant change law for $\psi$ and the corresponding lower compatibilities. Tame characters here are unramified. A wild character of Swan $h\ge1$ pushes a row of rank $n\ge4$ and Swan at most two to Swan $nh>2$, on each side by the unequal levels. Hence the truncated action records the same exit. In rank two use the full local theorem for all actions, including exits and returns. The old rows retain the actions verified in [Assembly](Assembly.md). Thus actual pair comparisons have been proved with consistent lifts, which implies all the lift-independent products of [Prime-power test](Prime-power-test.md).

In ranks through four the assignment coincides with the lower matches used in Through-seven. In rank four this follows by local converse against every rank-one and rank-two test, using [Four-revisited §3](Four-revisited.md). For the rank-eight conclusion all four test ranks are therefore supplied, at every depth. A twist of a shallow rank-eight input has the corresponding twist as partner because the character can be moved to the test. This is well defined since two presentations differ by an unramified twist, by the exit calculation above. Conversely on this union the same construction on the matrix side inverts it. The center and these tests determine the partner by [Jacquet–Liu, Theorem 1.3](https://arxiv.org/pdf/1601.03656v3#page=3).

None of the arguments gives the unbounded Swan range for the large entries required by [Ueda's Theorem B](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=7). Even in rank eight, Swan three cannot arise from the twists just discussed. This is a separate step, as is the [prescribed packet problem](Packet.md).
