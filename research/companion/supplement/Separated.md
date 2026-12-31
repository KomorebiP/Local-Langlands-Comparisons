# Separated levels in the second layer

Research argument for review · 30 December 2026

I use the local integral calculations of [Ueda, R §§7 and 18.7](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=40) in the conventions of [Through-seven](Through-seven.md). In particular I use his proof with two different first polynomials. The statement of his Proposition 18.18(iii) alone requires the same class, so would not justify this replacement.

## 1. Result

Let $F$ have residue field $\mathbf F_2$, $\psi$ conductor ideal $\mathfrak p$, and $t$ be a uniformizer. Consider any rank $n=2m$ supercuspidal $\pi$ of Swan two with trivial center, where $m$ is a power of two at least four. Write $b=1/m$ for its normalized level. Let $\tau$ be a supercuspidal of rank $r$ with Swan $w>0$ and level $y=w/r$. I obtain
$$
 \gamma(s,\pi\times\tau,\psi)=\gamma(s,\tau,\psi)^n\quad\text{if } y\ge 2b.
 \tag{1}
$$
I also obtain for $n=8,r=3,w=1$
$$
 W(\pi\times\tau)=(-1)^\epsilon W(\tau)^8,
 \qquad
 \epsilon=\begin{cases}
 1 & \text{torsion two with }a\notin\mathbf F_2,\\
 0 & \text{otherwise}.
 \end{cases} \tag{2}
$$
Here the labels are those of [Standard §2](Standard.md). All Euler factors in these displays are one and the exponent is $nw$ by the unequal-level formula. I prove the identities for unitary data, sufficient by unramified shifts.

## 2. Coordinates for the comparison

I compare $\pi$ with a rank-$n$ depth-zero supercuspidal $\pi^0$ with trivial center. Such a row exists by the regular finite-field characters and unramified normalization. Against any positive-depth test its answer is the right side of (1). Indeed [R 18.18–18.19, pp. 125–130](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=125) replaces it by $n$ copies of the trivial line. For the scalar class the translation quotient is trivial by the common center. See also [a direct integral argument](Deep-test.md) for $r<n$.

Put the test in the dualized slot, so the second space $Y$ carries $\tau^\vee$. Let $A,D$ be the companion matrices in the powers frames of R for $\pi,\tau^\vee$. Include multiplicity by taking the corresponding power of the field polynomial, as on pp. 125–129. Write
$$
 P_A(Z)=Z^n+\sum_{j=1}^n a_j Z^{n-j},\qquad
 P_D(Z)=\sum_{i=0}^r d_i Z^i,\qquad d_r=1.
$$
For the reference first space use the nilpotent companion $N$ of $Z^n$. The two reference frames have the same numbered powers bases. By the valuations of all conjugate roots,
$$
 v_F(a_j)\ge-\lfloor jb\rfloor,\qquad
 v_F(d_0)=-ry,\qquad v_F(d_i/d_0)\ge\lceil iy\rceil .
$$
The meeting is at the scalar cut $y$. On either space give the basis vector of index $i$ weight $-ic$ at a scalar cut $c$. Thus an entry in row $i$, column $j$ has shift $v_F(x_{ij})-(i-j)c$. Use the least of these for a map. At $y$ the two first graded relations are both $Z^n$ and the test relation has nonzero constant term. In particular $D$ translates by $-y$, and its inverse by $y$. The rectangular lattices, measures and conductor powers are the same for both comparisons.

At the scalar cut $c$ the strict and weak groups are one plus increments of shifts $>c/2$ and $\ge c/2$, respectively. On the strict group the character for a companion $L$ is $\psi(\operatorname{tr}(L(g-1)))$. I use Whittaker vectors in the sense of [R, Lemma 7.3 and (7.3)–(7.4), pp. 38–39](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=38), and for repetitions the initial space and propagation in Proposition 18.18(i), Steps 1–4. At the first scalar cut $b$ for $A$ and at $y$ for $D$, these give strict eigenvectors of nonzero Whittaker value. In the reference row use the nilpotent propagation up to $b$. Normalize values to one.

If the test is a scalar character twist of depth zero, take its scalar linearizing coefficient $h$ of valuation $-y$ on units of depth $>y/2$. In the basis $(Z-h)^i$ the test companion is $hI$ plus the nilpotent companion. The monic change is upper unitriangular and preserves the weighted norm at $y$. Use the nilpotent propagation to $y$ and multiply the group action by the scalar twist. On strict increments $V$, minors of order at least two have valuation $>y$ by adding shifts around cycles. Hence the extra character is $\psi(h\operatorname{tr}V)$ as required, and the Whittaker normalization is unchanged. This includes a character in rank one.

## 3. Values on the first weak group

For $A$ and $N$ project from $b$ to $y$ by the scalar-cut projectors of R (7.4). In this interval the powers norm is the one just written, since every nonleading coefficient is bounded by its weight at $b$. Let $u$ be the resulting first vector with Whittaker functional $\lambda$. On the whole terminal weak group the two functions $g\mapsto\lambda(\pi(g)u)$ agree.

Indeed factor $g$ into an upper unitriangular factor and a lower triangular factor by elimination from the last pivot. Positive shifts ensure unit pivots and preservation of the bound under each elimination product. The upper factor contributes only the common Whittaker character. For the lower factor $1+V$ every entry on or below the diagonal, at distance $l\ge0$ from it, has valuation at least $(l+1/2)y$. Its shift at $b$ is therefore strictly greater than $b/2$, and it stays in every weak group back to $b$. Formula (7.4) transports the unshifted evaluation back to the initial strict character. The difference of these two characters is trivial since $A-N$ has last column with entries $-a_j$ in rows $n-j$, and
$$
 (j-1/2)y>\lfloor jb\rfloor\qquad(1\le j\le n).
$$
For (1) use $b<1$ for $j=1$, then $y\ge2b$ for $j>1$. For (2) use $(j-1/2)/3>\lfloor j/4\rfloor$ for $1\le j\le8$.

## 4. Two translated values

Here are the changes to the two Jacquet evaluations in [R, (7.9), (7.12)–(7.13)](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=41) and [the repeated version on pp. 128–130](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=128). The quotient is forward divided by reverse. Their support proof uses coprime graded relations and the product of the two rectangular volumes, available here by the unequal levels. The fixed central sign uses the second entry only. These formulas can therefore be used separately for each pair.

**Forward.** The translation $T=P_D(A)$, or $P_D(N)$, divided by $d_0$ is $1+U$ with
$$
 \operatorname{shift}_b(U)\ge\min_{1\le i\le r}(\lceil iy\rceil-ib).
$$
It normalizes the projectors from $b$ to $y$. Indeed at each such cut $c$ it and its inverse after scalar division have nonnegative shift, since $A$ has shift at least $-c$ and the terminal initial polynomial in the nilpotent variable is a unit. It commutes with the companion, preserving the strict character. Hence the evaluation after $T^{-1}$ is its initial evaluation by (7.4). The scalar $d_0^{-1}$ acts trivially.

In (1) this minimum exceeds $b$ even for $i=1$ since $2b$ is nonintegral. For (2) the only possible equality with $b$ is $i=3$, giving $\psi(-\operatorname{tr}(A^4)/d_0)$ for the inverse translation. This equals one. Indeed the fourth Newton sum has only $-4a_4$ possibly nonintegral since $a_1,a_2,a_3$ are integral. Dividing by $d_0$ kills it in the residue character. For $N$ the trace is zero. Higher powers of $U$ have shift $>b$. The forward evaluations agree and are nonzero. The subleading coefficient of $P_D$ is common.

**Reverse.** The map $L'$ sends the first powers basis to powers of $D$ on the cyclic vector, independently of $A$ or $N$. It has nonnegative shift at $y$. The term $1+vL'$ gives equal first values by §3 for every rectangular $v$ of shift $\ge y/2$. The change in its additive factor has argument up to sign $\operatorname{tr}(L'(A-N)v)$. This lies in $\mathfrak p$, since $A-N$ has shift at least $\min_j((j-1)y-\lfloor jb\rfloor)>-y/2$.

Put $C=P_A(D)D^{-n}=1+\sum_j a_j D^{-j}$. Its increment has shift $>y/2$ by the same inequality. In the test value the change replaces $D^{-n}$ by $D^{-n}C^{-1}$ before $(1+L'v)^{-1}$. The weak group preserves the strict character by the shift bounds. Thus one may move $C^{-1}$ onto the test vector with scalar
$$
 \psi\left(-\sum_j a_j\operatorname{tr}D^{1-j}\right).
$$
Quadratic terms have shift $>y$ before multiplication by $D$. The $j=1$ term cancels the factor $\psi(ra_1)$ of the monic frame in (7.13).

In (1), $(j-1)y>\lfloor jb\rfloor$ for $j\ge2$, using the nonintegrality of $2b$ at $j=2$. Hence all remaining terms vanish in $\psi$. In (2) the only exception is $j=4$. On grades $D^3$ acts by $-d_0$, since $d_1,d_2$ are integral by the depth bound. Thus the remaining phase is $\psi(3a_4/d_0)$. It is its own inverse.

## 5. The rank-three sign

Compute $\overline{t a_4}$ from the leading characteristic polynomial in any lattice basis, since the offsets telescope in each determinant term. For torsion one the leading chain map is $\delta^{-2}$ of [Eight-matrix](Eight-matrix.md), giving $(Z^4+1)^2$ after setting the graded $t$ to one. For torsion two the block model of [Standard §2](Standard.md) gives $(Z^4+a)(Z^4+a^2)$, with $a=1$ allowed. Thus the coefficient is one precisely for $a\notin\mathbf F_2$. Since $td_0$ is a unit the phase is exactly (2).
