# Swan five from a cubic Fourier transform

We obtain the $16$ families and all $128$ centered rows of [Binary-five, §§2–3](../Binary-five.md) from [Scalar, (1)–(3)](Scalar.md). This removes the case distinction between the old octic, quartic and primitive arithmetic constructions. We use the established lower partners and Ueda's split integral formulas specified below. No rank-eight Langlands map enters the selection. We do not identify the old raw inducing names.

## 1. The sixteen labels

Work on the Fourier line $B=\mathbf F_2((u))$, and put $K=\mathbf F_2((s))$, $s^3=u$, $\zeta=\exp(2\pi i/8)$. For $h\bmod 8$ and $e\bmod 2$ take $\lambda$ trivial on $s$ and $U_K^6$, with values
$$
  \lambda(1+s)=\zeta^h,\quad \lambda(1+s^3)=(-1)^e,\quad
  \lambda(1+s^5)=-1.
$$
These generators have orders $8,2,2$ modulo $U_K^6$. Write $V_0=\operatorname{Ind}_{K/B}\lambda$. It is irreducible since its pure slope $5/3$ forces the rank of every constituent to be divisible by three. After adjoining $\mathbf F_4$, restriction to the cubic field gives the three conjugate lines with distinct leading coefficients. The leading coefficient one singles out the original line up to unramified twist, since the unramified norm is onto on units. This gives sixteen distinct families. By Fourier inversion and the count in rank eight, Swan five, they exhaust the possibilities.

The trace additive character on $K$ is the constant-coefficient sign. The cubic permutation representation is $1$ plus unramified quadratic induction of a nontrivial residue character of order three with prime value one. Its determinant is the unramified sign, its induction constant $-1$ since the quadratic constant is $-1$ and the normalized residue Gauss sum is $(1-\omega-\omega^2)/2=1$ for a primitive complex cube root $\omega$. Hence, writing $\ell=W_K(\lambda)$,
$$
 W(V_0)=-\ell,\qquad \det V_0(u)=-1,\qquad
 \det V_0(1+u)=(-1)^e,\quad \det V_0|_{U_B^2}=1 .
$$
Use the centered inverse transform $X$ of $V=V_0\nu_c$ where $\nu_c(u)=c$ and $c^8\ell=1$. Scalar (1) gives $W=W(X)=c^5\ell=c^{-3}$. Up to positive twists define
$$
 a=h\bmod 2,\qquad b=a+e\bmod 2,\qquad
 U=(-1)^{1+(1+a)b}\zeta^{(1-2a)h},\qquad z=((-1)^a W)^{13}.
 \tag{5.1}
$$
Here $z$ is the split prime value. We show below that $\ell=\zeta^{-h(a+2e)}$. Thus $U^4=(-1)^a$, $W^8=\ell^3=U^{5(a+2b)}$, $z^8=U^{a+2b}$ and $W=(-1)^a z^5$. At fixed $a,b$ the four $h$ of parity $a$ give the four allowed $U$, and the eight $c$ give the eight $z$. Multiplying $c$ by an eighth root multiplies $z$ by that root. Undo centering by the same twist on both sides.

## 2. Line tests after transformation

For $Y$ centered of rank $m$ and Swan $w=m-1>0$ write $Q=W(Y)$ and $N=\chi\nu_{-Q^{-1}}$ for its Fourier transform. Scalar (1) gives $Q^{w+1}=W_B(\chi)$. Write $\chi(1+u)=i^A$, $\chi(1+u^3)=(-1)^J$, $\chi(u)=1$, and put
$$
 L_{A,J}=W_K(\lambda\,(\chi\circ N_{K/B})).
$$
We use $\chi$ trivial on $U_B^4$. For $w=1,2,3$ the pairs $(A,J)$ are respectively $(2,0)$, $(A\text{ odd},0)$, $(A,1)$. For the cubic $B(v)$ we have $v=i^{-A}$. For the quartic $A\bmod2$ is the split digit $R_Y$. These identifications are checked below. Substitution into Scalar (2) uses $\operatorname{Sw}(V_0\chi)=\max(5,3w)$ and gives
$$
\begin{array}{c|c|c}
 w& \text{normalized arithmetic phase}&\text{value}\\ \hline
1&W(XY)/W^2=L_{2,0}/\ell&g=U^{-2}(-1)^{a(1+b)}\\
2&W(XY)/Q^8=-L_{A,0}/W_B(\chi)^3&
 -\zeta^{(2a-1)h}v^{b-1}\\
3&W(XY)/Q^8=L_{A,1}/W_B(\chi)^3&
 (-1)^{a+e R_Y}.
\end{array} \tag{5.2}
$$
The cubic value is $U^{-1}v^{b-1}(-1)^{b(1+a)}$.

Here are direct Tate evaluations. For a line $\eta$ with prime value one and break $k$ the unit sum has summand $\eta(x)^{-1}(-1)^{[s^k]x}$ and scale $2^{-(k+1)/2}$. Split $x$ as a polynomial representative times a unit in $U^{\lceil(k+1)/2\rceil}$. The inner additive sum forces the coefficients of the representative by orthogonality. For the norm pulls use $N(1+s^i)=1+u^i$ for $3\nmid i$ and $(1+u^{i/3})^3$ otherwise.

* For $k=5$ the forced representative is $1+as+(e+d)s^2$ with binary $d=0,1$ for the untwisted and quadratic sums. On $1+r s+p s^2$ the norm has linear coefficient $r^3+rp$. Thus $\ell=\lambda(1+as+e s^2)^{-1}$ and $L_{2,0}=(-1)^{ae}\lambda(1+as+(e+1)s^2)^{-1}$. Use $\lambda(1+as+p s^2)=\zeta^{(a+2p)h}(-1)^{ap(e+1)}$, from factoring the unit modulo $s^6$. This gives $\ell$ and $g$ as stated.
* For $k=6$ the forced representatives are $P=1+s+a s^2$ and $P+s^3$. The ratio of the two character values is $(-1)^{e+1}i^A$. Indeed the quotient of units is $1+s^3+s^4+(1+a)s^5$ modulo $s^6$ and its cubic norm has character value $i^A$. Also $N(P)=1+(1+a)u+a u^2$. Hence
$$
 L_{A,0}=\lambda(P)^{-1}v^{1-a}(-1)^a
          (1+(-1)^e i^A)/\sqrt2,\qquad
 W_B(\chi)=(1+v)/\sqrt2 .
$$
Using $W_B(\chi)^2=v$ gives the second row.
* For $k=9$ the forced representative is $1+\alpha s^3+s^4$, $\alpha=A\bmod2$. Indeed on the five unit grades $5,\ldots,9$ the character signs have exponents $1,\alpha,0,0,1$. The norm of that representative is $(1+\alpha u)^3+u^4$. Consequently $L_{A,1}=(-1)^{a+\alpha e}i^{\alpha A}$ and $W_B(\chi)=i^{-\alpha A}$, giving the last row.

## 3. All remaining arithmetic tests

Tame centered tests give $W^m$. For $m=3,4$ and $w=1$ the transform $N$ has slope at most $1/2<5/6$ and unramified determinant of prime value $(-1)^{m-1}/Q$. Strict twisting in Scalar (2) therefore gives $W^m$ as well.

For $m=4,w=2$, $N$ has rank and Swan two with $\delta_N=Q^{-1}$. Scalar (2) gives
$$
 W(XY)/W^4=\ell^{-2}\delta_N^{-5}W(V_0N).
$$
If the digit of $N$ is scalar, remove the binary digit line. The residual has slope at most $1/2$ and unramified determinant. Strict twisting gives $g^2=(-1)^a$. Otherwise $N$ is induction from $L=\mathbf F_4((u))$ of a digit line $\xi_d$ of prime value one times a tame character $\tau$, with $d\in\mathbf F_4-\mathbf F_2$. Write $M=\mathbf F_4((s))$. Then $\delta_N=-\tau(u)$. The cubic extension $M/L$ has induction constant one by the inverse tame Gauss pair. The unramified quadratic constant in $W(V_0N)$ is $(-1)^3$, and the tame pull of $\tau$ to $M$ is unramified since the residue norm raises to the third power. The signs and $\tau(u)^5$ therefore cancel against $\delta_N^5$. The remaining sum on $M$ is that of $(\lambda\circ N_{M/K})(\xi_d\circ N_{M/L})$.

The forced unit is $x=1+a s+(e+d)s^2$ by the same three high grades at $k=5$, using the nondegenerate residue trace. Its norm to $K$ is $1+(1+a)s^2+a s^3+s^4$, while the digit sign from $r^3+rp$ is $(-1)^{ae}$. Thus the line root is $\zeta^{2h}$ for $a=0$, and $-1$ for $a=1$. After division by $\ell^2$ the answer is $(-1)^a g=U^{-2}(-1)^{ab}$.

For $y=w/m=1$, Scalar (3) gives $W(XY)/Q^8=(-1)^{eR_Y}$ since the determinant of $V$ has only its linear unit digit. For $y>1$ this quotient is one by Scalar §2. This also handles the mixed characteristic endpoint $5/4$. Below one only length-one transfer of the original pair is used. In every case the Swan is $\max(5m,8w)$ since $5/8$ is impossible for these tests, and the Euler factors are one by unequal ranks.

## 4. Split comparison and the weak cut

We use the types of [S5-matrix §§2–3](../S5-matrix.md), with field prime $\pi$ satisfying $\pi^8=t(1+a\pi+b\pi^2+\pi^7)$ and row companion $B$ of $\pi^{-5}$. We use [Ueda R, pp. 38–42](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=38), especially (7.4), (7.9), (7.12)–(7.13), and [pp. 125–130](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=125), Proposition 18.18(i)–(ii), proof Steps 4–5, and the initial vector in the proof of 18.19. These are imported local integral and type results. We do not use 18.18(iii) to change between different endo-classes.

For a shallower test use its dual companion $D$ of polynomial $P_D$ including repetitions. At the meeting $5/8$ every rectangular shift lies in $\tfrac18\mathbf Z$, excluding $5/16$. The strict traces thus cancel the graph on the entire reverse rectangle. In [S5-matrix §4](../S5-matrix.md) the test translation $P_B(D)/P_B(0)$ is already strict at the test's scalar cut. For $y=1/2$ the only possible trace terms come from powers one and three, and vanish by the even multiplicities in the leading square and fourth power. Smaller positive levels have no such terms. For a tame test take nilpotent $D$ at a sufficiently small positive cut. The centered constant factor acts trivially.

For $y=1/2$ write $\rho=\overline{t[Z^{m-2}]P_D}$. On the rank-eight side the unit $P_D(B)B^{-m}$ is
$$
 1+\rho(\pi^2+a\pi^3+b\pi^4)+\mathbf1_{m=4}\pi^4
 \pmod{\pi^5}.
$$
This uses only the leading square coefficient and the quartic constant, so includes the repeated quadratic polynomial for $B_*$. Apply the inverse inducing character, using its values $U,(-1)^a,(-1)^a,1$ on $1+\pi^j$ for $j=1,3,4,5$. This gives $g$ for the quadratic, $(-1)^a$ for $\rho=0$ in rank four and $(-1)^ag$ for $\rho=1$. Smaller levels have unit one modulo $\pi^5$.

Here is the detail justifying the weak comparison of [S5-deep §2](../S5-deep.md). On the scalar interval from $5/8$ to $y\ge2/3$ compare the row with the nilpotent companion $B_0$ of a centered depth-zero reference. Its factor is $Q^8$ by scalar replacement, or by tame unramified induction as in [the projection proof](induction.md). The powers weights are $-ic$ at cut $c$. For $\Delta=B-B_0$ the only changed column is the last and
$$
 (j-\tfrac12)y-\lfloor5j/8\rfloor\ge0 .
$$
Thus $\Delta$ has shift $\ge-y/2$, allowing equality at $j=2,5,8$ when $y=2/3$. Write $1+V=u_+s_-$ for a terminal weak increment, with $u_+$ upper unipotent and $s_-$ lower triangular. Elimination preserves the weak bound since pivot inverses are units and product shifts add. Every lower entry of $s_--1$ retains shift $\ge y/2$ at all earlier cuts. Hence $s_-$ belongs to every successive weak intersection and is strict at $5/8$. Apply (7.4) first with $u_+$ and then with upper factor one at each earlier stage. On the initial strict group the difference is the trace phase of $\Delta(s_--1)$. The upper factor pairs trivially with the last column and products of two weak increments pair trivially by positive shift. Consequently the ratio of the two normalized row evaluations is $\psi(\operatorname{tr}\Delta V)$. At $V=xL'$ this cancels the change of graph character in (7.13) pointwise, including all three equality indices.

The forward translation $P_D(B)/P_D(0)$ and its reference preserve every projector by the graded unit calculation in R, p. 128. On the reference it acts trivially by starting at a small cut. The reverse correction $C=P_B(D)D^{-8}$ is strict for $y\ge3/4$, hence scalar on the entire test weak orbit. At $2/3$ it is a principal cubic field unit acting by the inducing character on that orbit. The remaining translations in [S5-deep §§3–4](../S5-deep.md) give the cubic factors $U^{-1},v^{b-1}(-1)^{a+b+ab},(-1)^a$ from the forward, reverse and frame terms. For $y\ge3/4$ their combined exponent is $a\mathbf1_{y=3/4}+(a+b)R_Y$ for $y\le1$ and zero for $y>1$. These are (5.2) and the upper formulas.

**Checking the smaller labels.** Write $\xi$ for the binary break-one line with prime value one. By Scalar (3), $W(Y\xi)/W(\xi)^m=\det N(1+u)^{-1}$ for centered $Y$. At $y=1/2$ the same scalar-cut comparison with this line has forward action trivial by the strict trace $t\operatorname{tr}(D^2)$, which vanishes in the residue field. In the reverse unit the linear coefficient cancels the monic sign, so the remaining sign is $(-1)^\rho$. This identifies precisely the scalar Fourier digit with $\rho=0$ in rank four, since the nonscalar orbit has sum one. For the cubic with parameter $w_0^{-2}$, $w_0^3=t$, the forward unit contributes $v^{-1}$ and the reverse unit $1+t$ contributes $-1$. Hence $\chi(1+u)=v^{-1}$.

For a quartic of Swan three the forward field unit $1+tD'$ for its ordinary coefficient $D'$ has character square $\psi(t^2\operatorname{tr}((D')^3))$ by the strict trace. Indeed $2tD'$ has shift at least $5/4$ and is invisible. All other factors in the comparison with $\xi$ are signs. Newton's identity and the leading constant valuation $-3$ give this square as $(-1)^{\overline{t^{-1}\operatorname{tr}((D')^{-1})}}=(-1)^{R_Y}$. This identifies $A\bmod2$ without choosing one of the two quartics with the same answer. The level-one leading class uses the lower compatibility in [Smaller](Smaller.md).

Thus the assignment agrees for every required test relative to the indicated split results. As a finite check we enumerated the binary Tate sums and the two nonbinary residue-digit sums over $\mathbf F_4$ directly, and compared all $128$ centered numerical tuples with [swan-five.csv](../swan-five.csv), excluding the old arithmetic names and their raw twist choices. They agreed exactly. The finite check concerns these numerical values. The integral comparison uses the argument above.

