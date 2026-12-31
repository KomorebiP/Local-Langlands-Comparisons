# Swan seven, lower arithmetic tests on the 44 octic inductions

30 December 2026 · Arithmetic calculation for review

I keep the labels of [S7-wild §1](S7-wild.md) and the ordinary tests of [S7-matrix §1](S7-matrix.md). Over $F=\mathbf F_2((t))$ put
$$
 H=F(u),\qquad u^8=tA(u),\quad A(u)=1+h u^4+u^g,
 \qquad X=\operatorname{Ind}_{H/F}\lambda.
$$
Take $\zeta=\exp(2\pi i/8)$ and
$$
 \lambda(u)=1,\qquad
 \lambda(1+u)=\zeta^j,\qquad
 \lambda(1+u^3)=i^l,\qquad
 \lambda(1+u^5)=(-1)^r
$$
with the ranges there. The line has break $7-g$. Use constant-coefficient sign and trace pullbacks. For a smaller test $Y$ of rank $m$ and level below $7/8$ write
$$
 Q_Y=\frac{W_F(X\otimes Y)}{W_F(X)^m\det Y(t^7)}.
$$
Both sides of the comparison permit unramified translation of either input. All final factors here transfer by [Dyadic §4](Dyadic.md) since their largest breaks are below one. This transfers the lower signatures as a whole. Identifying extra inducing digits by tests at level one is a separate question.

## 1. Results through rank three and at quartic Swan at most two

| Octic | $D$ and $B_j$ | $B_*$ and $P$ | $L(v)$, $v=\pm i$ |
|---|---:|---:|---:|
| $g=1$ | $-1$ | $1$ | $(-1)^r v$ |
| $g=3$ or $5$ | $1$ | $1$ | $1$ |

All tame tests and the Swan-one cubic and quartic give one by strict twisting since $1/3<7/16$. Here I use [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) as in [S6p-lower-one §1](S6p-lower-one.md). The determinant contribution is the indicated power of $t$ by the shift exponent seven and trivial binary tame units.

## 2. Half level

For $D$ and $P$ choose centered lifts with determinant one. Induction of the dimension-zero difference reduces the quotient to the same comparison over $H$ with $\lambda$ and $Y|_H$. For the quartics $B_*,B_j$ first work over the unramified quadratic $E$. As in [S5-arith §3](S5-arith.md) these tests are induced from $\tau D_z$, with $D_z$ a determinant-one quadratic of Swan one over $E$. Here $z=1$ for $B_*$ and $z$ is primitive in $\mathbf F_4$ for $B_j$. The residue twist $\tau$ may be taken trivial on $t$. The test determinant at $t$ is one. We have
$$
 Q_Y=\frac{W_E(X|_E\otimes \tau D_z)}{W_E(X|_E)^2}
    =\frac{W_{EH}(\lambda_{EH}(\tau D_z)|_{EH})}
            {W_{EH}(\lambda_{EH})^2}.
$$
Indeed $W_E(X|_E)=-W_F(X)^2$ by the unramified sign at exponent seven, and the induction constant disappears in dimension sixteen. For the second identity use induction in dimension zero, with $\lambda_{EH}$ the norm pullback. Thus work over $H_k=k((u))$ for $k=\mathbf F_2$ or $\mathbf F_4$. Write $\lambda_k$ for the corresponding line, $T$ for the restricted test of dimension $d=2$ or $4$, and $\Psi$ for the absolute trace sign of $k$.

In strict comparisons here the possible residue twist contributes one. The differential on $H_k$ is $u^{g-1}\mathrm du/A(u)$ and $\lambda_k$ has last digit $1+z u^{7-g}\mapsto\Psi(z)$ by the unramified norm. Thus its twisting coefficient has valuation $-7$ with leading residue one. The same holds after any twist of lower break. Also $N_{EH/E}(u)=t$. Consequently $\tau^2$ is trivial on the twisting element.

The octic permutation jump is $g/7$ by [S7-wild §2](S7-wild.md). The restricted test has break $3,1,1/2$ for $g=1,3,5$ respectively, by the index change $y\mapsto8y-g$ above the jump and identity below it. For $g=3,5$ strict twisting applies immediately against $\lambda_k$ of break $4,2$.

For $g=1$ the last test action is scalar at break three. Indeed the original quadratics and $P$ have projective break $1/3$ by [Second-layer §1](Second-layer.md) and [S4-wild §1](S4-wild.md), and the scalar restrictions are unchanged on the group corresponding to $1/2$ above the octic jump. The scalar can be removed by a quadratic line $\alpha$ of break three with
$$
 \alpha(u)=1,\qquad \alpha(1+z u^3)=\Psi(ez),\qquad e\in k^\times .
$$
In fact the quadratic lines $\operatorname{AS}(e/u^3)$ give all nontrivial possibilities by the last-group bound of Second-layer §1. One can adjust the unramified value freely. Over the binary field $e=1$. Over $\mathbf F_4$ the binary quadratic restriction gives $e=1$ by unramified pullback and the other two labels give the two nonbinary values. Distinctness follows from the distinct last characters of the three quadratics and the upper group identification above the octic jump. The twisted test $T\alpha$ has breaks strictly below three, with determinant unchanged. Strict comparison against $\lambda_k\alpha$ therefore gives
$$
 \frac{W_{H_k}(\lambda_k T)}{W_{H_k}(\lambda_k)^d}
     =\left(\frac{W_{H_k}(\lambda_k\alpha)}
                    {W_{H_k}(\lambda_k)}\right)^d .                 \tag{1}
$$

To evaluate the square on the right take the Tate argument $u^{-7}$. Averaging over depth four fixes a common unit $z_0$ modulo $u^3$, since the character and additive pairing on $u^4/u^7$ determine its first three digits. The first residue is one. The remaining units are $z_0(1+X u^3)$ for $X\in k$. After factoring out the term at zero the denominator has summands
$$
 f(X)=\lambda_k(1+Xu^3)^{-1}\psi_{H_k}(u^{-7}z_0 X u^3).
$$
Their multiplication law is $f(X+Y)=f(X)f(Y)\Psi(XY)$ by the sixth digit. In the numerator the new multiplier is $\Psi(eX)$ up to a common sign. Translating $X$ by $e$ proves that the squared ratio is $f(e)^{-2}=\Psi(e^2)$. It is $-1$ for the binary quadratic and for the nonbinary labels over $k=\mathbf F_4$, and $1$ for the binary label there. Its square is always one, proving also the assertion for $P$. The [finite check](S7_lower_octic.py) verifies the middle sums over both residue fields for the two possible third digits and all additive linear parts.

## 3. Cubic Swan two

Use $L(v)=\operatorname{Ind}_{F(w)/F}\beta$ with $w^3=t$, $\beta(w)=-1$, $\beta(1+w)=v$ and $\beta(1+w^2)=-1$ as in [S4-four §4](S4-four.md). This is centered. In the compositum $M=F(s)$ take
$$
 s^3=u,\qquad w=s^8 A(s^3)^{-1/3}.
$$
The two fields give one tensor factor by the coprime degrees. The product permutation has determinant one, as the octic permutation is even and the cubic sign is raised to the eighth power. By [Deligne (1.4)–(1.5)](https://publications.ias.edu/sites/default/files/Number26.pdf#page=3) in characteristic two its induction constant is one, as is that of the octic. Thus the quotient is the root of the product line on $M$ divided by the cube of the root of $\lambda$ on $H$.

On $M$ the first line has break $3(7-g)$. The restriction of the other has smaller break by the upper-group index change. Explicitly the octic over $F(w)$ has jump $3g/7$ by tame base change, so the second break is $16-3g$ for $g=1,3$ and $2$ for $g=5$. Write $n=1+3(7-g)$ for the product conductor. The differential $\mathrm dt/t$ becomes
$$
 s^{3g-1}\mathrm ds/A(s^3),
$$
so the Tate argument is $s^{-21}$. The exterior factor is **$-1$**. Indeed $N_{M/H}(s)=u$, and $N_{M/F(w)}(s)^3=t$ since $u$ has norm $t$. The latter prime norm is $w$ as there is no nontrivial cube root of unity over the binary field. This gives $\beta(w)^{21}=-1$.

For reproducibility, for a line $\sigma$ with conductor $n$ and differential unit $J$, sum over
$$
 z=\prod_{i\in S}(1+s^i)\pmod{s^n},\qquad S\subseteq\{1,\ldots,n-1\}.
$$
With differential order $D$ the sum is
$$
 2^{-n/2}\sigma(s)^{n+D}
   \sum_z \sigma(z)^{-1}(-1)^{[s^{n-1}]zJ}.
$$
Use $J=A(s^3)^{-1}$ and $D=3g-1$ for the product, and use the same formula with $u,n=8-g,J=A(u)^{-1},D=g-1$ in the denominator. The character exponents on $1+u^i$ for $1\le i<8-g$ are the indicated initial segment of $(j,2j,2l,4j,4r,4l)$ modulo eight. For the product compute the norm of each generator by the determinant of multiplication on the $s$-power basis of degree three or eight, respectively. For a base prime $p=u,w$ of degree $d$ and precision $p^m$, use the reductions on $p^i s^j$ with $0\le i<m,\ 0\le j<d$. Their leading exponents are consecutive, so triangular elimination is exact. Use $m=8-g$ or $3$ respectively. This includes the extra fourth digit in $A$ at $g=5,h=1$.

The [script](S7_lower_octic.py) uses [S6r_octic](S6r_octic.py) for this determinant routine and the exact Tate sum. It checks the full sums in the integral basis $1,\zeta,\zeta^2,\zeta^3$ as well as the middle-digit evaluation since $n\le19$. The exponents of the resulting quotients are
$$
\begin{array}{c|cc}
 &v=i&v=-i\\ \hline
 g=1 &2+4r&6+4r\\
 g=3,5 &0&0
\end{array}
\pmod 8 .
$$
This is the cubic column in §1.

## 4. Lower signatures including the quartic tests

Combining §§1–3 with the [quartic arithmetic calculation](S7-octic.md) and [S7-matrix §1](S7-matrix.md) gives the following matching of the three split bits and the centered invariant $I=W^8$ from S7-wild.

| Source | $(a,b,c)$ | $I$ | Lower groups with $I$ | Size within the octics |
|---|---|---|---:|---:|
| $g=1$ | $(1,r,j\bmod2)$ | $\zeta^{-j}$ | 16 | 2 |
| $g=3$ | $(0,0,1)$ | $(-1)^{l/2}$ | 2 | 4 |
| $g=5$ | $(0,0,0)$ | $1$ | 1 | 4 |

Indeed the cubic reads $a,b$ and the $R_0$ sign $(-1)^{a+ab+c}$ reads $c$. Substitution gives the other three quartic values as well. The remaining ambiguity within the 44 families consists of $l$ at $g=1$, $j$ at $g=3$, and both $h,j$ at $g=5$. These are arithmetic multiplicities **among the octic inductions**. At $(0,0,0)$ the corresponding split group has size eight, leaving four places for other constructions. Determining the full assignment requires the upper tests.
