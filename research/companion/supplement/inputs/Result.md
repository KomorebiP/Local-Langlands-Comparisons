# Which representation passes H5?

**Research XVI · 30 December 2026.** I obtain a finite characterization for a family of wild supercuspidals. The target has a special form. The competitor can be **any supercuspidal of that rank and center**, or on the other side **any irreducible Weil representation of that rank and determinant**. Both assertions are separate from the general local Langlands correspondence (LLC).

The previous finite separation (earlier working file) began inside a prescribed list of inducing characters. I force membership by a conductor drop independently on each side. This explains why the central epsilon values alone in XIV require more care against outside competitors.

## 1. The actual pair and the tests

Let $F$ be a nonarchimedean local field, $t$ a uniformizer, $k$ the residue field, $\psi$ of conductor ideal $O_F$. Use complex representations, geometric reciprocity and the normalization in XV (earlier working file). Let $n\ge2$, $N\ge2$. Let $F_j$ be unramified of degree $j$ and $\xi_j$ its unramified character with $\xi_j(t)=(-1)^{j-1}$. For a character $\tau$ of $F_n^\times$ of conductor $N$ require that the final coefficient on $U^{N-1}/U^N$ generate $k_n/k$. Let $\nu$ be any scalar character of $F^\times$. Set
$$
R=\nu\otimes\operatorname{Ind}_{W_{F_n}}^{W_F}(\xi_n\tau),\qquad
P=\pi_\tau\otimes(\nu\circ\det).
$$
Here $\pi_\tau$ is the actual compact induction of [Boyarchenko–Weinstein, Theorem 2.5](https://arxiv.org/pdf/1303.5795#page=8), with the extension specified by $\tau$, before identifying any Weil label. The determinant and center agree by transfer and cancellation of the permutation sign.

For $1\le d\le\lfloor n/2\rfloor$ take every character $\vartheta$ of $F_d^\times$ trivial at $t$, of conductor $N$ and last degree $d$. For $d=1$ include all shallower characters trivial at $t$. Pair the tests as
$$
D=\nu^{-1}\otimes\operatorname{Ind}_{W_{F_d}}^{W_F}(\xi_d\vartheta),
\qquad S=\pi_\vartheta\otimes(\nu^{-1}\circ\det).
$$
Use $\pi_\vartheta=\vartheta$ in degree one. To use the literal unrectified Weil list of XIV, replace the matrix testing character by $\xi_d^{-1}\vartheta$ before constructing its type. The two conventions differ by a fixed unramified twist per degree on both sides. Indeed a base unramified character with $d$th power $(-1)^{d-1}$ at $t$ restricts to $\xi_d$. On the matrix type its determinant twist preserves compact data and changes the central uniformizer by that sign. The functions of $s$ translate together. At conductor $ndN$ for $\psi$ the extra multiplier is $(-1)^{(d-1)nN}$. For the scaled $\psi_*$ of XV it is one.

**Finite characterization theorem.**

* For every displayed test pair, $P\times S$ and $R\otimes D$ have equal $L$, epsilon and gamma functions. Their conductor is $ndN$, and both $L$-factors are one.
* Within rank $n$ and fixed center, any supercuspidal with this table is isomorphic to $P$. Within rank $n$ and fixed determinant, any irreducible Weil representation with this table is isomorphic to $R$.
* It suffices to retain all central epsilon values together with conductors for the trivial test and one test per nonzero final coefficient up to Frobenius for each proper divisor of $n$, all understood before scalar correction.

This is pointwise at these target tables. Two outside objects need not be separated from one another. Minimum (earlier working file) proves a sharp bound for the conductor step with unrestricted center. Reading a drop (earlier working file) explains how to recover the remaining break if membership fails.

## 2. Proof

Cancel the opposite scalar twists. For $N\ge3$ the comparison follows from XIV, Direct (earlier working file) in degree one, XV, Pairs (earlier working file) in higher even level, and Middle (earlier working file) with [Absolute](Absolute.md) in higher odd level. Odd level uses global cyclic induction to normalize one finite constant and a local calculation to transport that value across all fields. The direct local checks (earlier working file) also reach the nonregular rank-eight example without that globalization.

The Weil conductor proof (earlier working file) and [matrix conductor proof](Matrix.md) force any competitor meeting the smaller conductor test to have the displayed form for some primitive character $\tau'$. The unramified test signs do not affect conductors. Every conductor is therefore fixed, allowing the central values to be converted to the XIV convention. In the matrix case apply the absolute comparison just proved to $\pi_{\tau'}$ as well. Both uniqueness questions reduce to equality of two Weil tables. The interpolation in Conductor, §3 (earlier working file) first recovers the leading polynomial, then chooses the common orientation, then recovers the character. Field conjugation acts by an integral basis change and transports the type with its prescribed traces. The matrix inductions are therefore isomorphic too.

**Boundary $N=2$.** The component chapters keep the old $N\ge3$ notation. Here is the check at the extra endpoint.

1. The type theorem starts at two. Both half-level indices are one and the type is a character. The matrix conductor proof has $\ell=1,m=e$. Agreement on $U_{\mathfrak A}^m$ tests distance at $(m-1)/e$, including zero. Full degree gives $H^1=J^1=K_1$ and the same cyclic extension argument. The Weil proof uses $r=1$, within its norm calculation. After polynomial recovery the character ratio is already trivial on principal units, so only the polynomial-ratio argument for residue units remains.
2. In the even calculation of XV the basis and the single field class are computed modulo $t$, with both rectangle and quotient volume ratios equal to one. The character on $K_1$ is exactly the trace pairing because products of two digits disappear modulo $t^2$. Thus §§2–6 there apply for $d\ge2$.
3. For $d=1$ use the same even integral with $P(X)=X+y$, where $y$ represents the test on $U^1$, including $y=0$. The smaller group is $F^\times$ with no unipotent restriction. The leading block is $-y$, the support of the denominator is $g\in1+tO$, and the one-dimensional bottom span in the dual forces the larger field unit to be $c/(B+y)$ modulo $t$. The top unitriangular rows set $c=1$ and the bottom entry sets $Y=-Q(-y)^{-1}$ modulo $t$. This works also for $n=2$ with the empty rectangle. The cancelling digit phases give exactly XV §6 with $d=1$. The field sum has the same single unit class since $B+y$ is a unit. This proves the comparison at this endpoint.

## 3. What this resolves

On the reading in [Paper XI, §16](https://github.com/KomorebiP/The-Komorebi-Program/blob/f8291c47d045467c90bdf3e0729cfe6054466ea6/papers/paper-xi/current/publication/source/traditional/Paper_XI_Traditional_Final.tex#L1886-L1925) allowing an applicable characterizing family, the displayed tests now characterize this actual pair against the full supercuspidal and irreducible classes. This gives H5 on that family. The [quaternion chapter](Quaternion.md) gives a second route outside the primitive class. There the rank is two and every rank-one twist is computed.

The proof does not assert that a finite table is literally every pair factor. If all pairs with arbitrary test partners are required, the geometric argument (earlier working file) supplies that extension using an imported geometric bijection. In fact its agreement with our explicit primitive choices follows by induction on rank. For rank one use class field theory. The lower-rank explicit tests have the asserted geometric partners by induction and twist compatibility. The geometric inverse of $R$ therefore has the computed table and center, so matrix uniqueness identifies it with $P$. This argument does not invoke a separate explicit LLC identification for the types.

Use XV's construction (earlier working file) on that very representation for compatible represented packets with projection permitted. A different fixed candidate can fail and a prescribed native marking needs separate verification. For general sources the [finite search](Catalogue.md) below gives a candidate selection using geometric trace inputs. Neither the finite data alone nor this general linear argument resolves enhanced packets for arbitrary reductive groups.
