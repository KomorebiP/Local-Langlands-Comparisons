# Swan six, the sixteen critical-index-five types

30 December 2026 · Split equal-level calculation for review

I treat all 64 pairs of the sixteen $r=5$ families with the four ordinary quartic tests. The split calculation uses the simple characters of [S6-models](S6-models.md), their standard factors as in [S6-one-standard](S6-one-standard.md), and the joint flag of [Ueda R, §§7.1–7.5](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=35). It applies over either characteristic with binary residue field. I use the lower quartic correspondence to name the tests. No rank-eight correspondence is used.

## 1. Result

Keep the prime $t$ and the additive character of conductor ideal $\mathfrak p_F$. Write $W=W_F(\Pi)$ for the centered standard root of the large type, $I=W^4$ and $P_Y=W_F(\Pi\times Y)$ for a centered ordinary test $Y$. Use symplectic lifts with $W(R_0)=W(R_1)=1$. The unramified quadratic twist reverses a symplectic standard sign since the shift exponent is three. For $C_\pm$ put $p=\pm i$ and $w_\pm=\exp(\mp2\pi i/16)$ as in [S6q-monodrop §1](S6q-monodrop.md).

Use $b,c$ for the **large** bits of [S6-models §1](S6-models.md), with $I^4=(-1)^b$. The four choices of $I$ for each $b,c$ distinguish the four extensions. Put $\epsilon=(1+b+c)\bmod 2$ with values in $\{0,1\}$. I obtain the following normalized tuple of [S6p-assembly §3](S6p-assembly.md):
$$
 \boxed{\displaystyle
 \frac{P_{R_0}^2}{W}=I^{b+2c},\qquad
 \frac{P_{R_1}}{P_{R_0}}=(-1)^c,\qquad
 \frac{P_{C_\pm}}{P_{R_0}}=
 W(C_\pm)\,(p^{-1})^\epsilon\, I^{1-2b}(-1)^{bc}.}              \tag{1}
$$
All four Swans are 23 and all Euler factors are one. To compare with the first octics of the earlier unequal-level assignment, substitute $I=\exp(2\pi i\cdot 3j/8)$, $b=j\bmod 2$, $c=(l+b)\bmod 2$ with the mixed-characteristic convention of S6p-assembly §1.1.

In the indicated monomial lifts $W(C_\pm)=w_\pm$. Indeed over the equal-characteristic field the permutation representation has unramified quadratic determinant as in [S6q-matrix §4.2](S6q-matrix.md). Subtract this determinant and three trivial lines. The remaining virtual orthogonal representation has rank zero and trivial determinant, so its root is one by [Deligne (1.4)–(1.5)](https://publications.ias.edu/sites/default/files/Number26.pdf#page=3) in characteristic two. Hence the permutation root is $-1$. The inducing line contributes $(p^{-1}-1)/\sqrt2$ and the shift contributes $w_\pm^3$. This gives the claimed standard root, carried over with the centered test by [Dyadic §4](Dyadic.md). Formula (1) leaves this root visible to keep track of choices of test lifts.

## 2. The polynomial and the meeting

Use degrees in eighth steps, so $t$ has degree eight. With the shift and source masks of S6-models put
$$
 B=\delta^{-6}+[-5,\{0,1\}]+b[-4,\{0\}]+c[-3,\{0\}],\qquad
 x=tB,\qquad \rho=t^3 B^4-1 .
$$
Then $K=F[B]$ is the totally ramified octic and $\rho$ is a prime. Put $\Delta(Z)=t^3Z^4-1$. The exact characteristic polynomial is
$$
 t^6 P_B(Z)=\Delta(Z)^2-tZ(1+b\Delta(Z)+ctZ),\qquad
 \rho^2=x(1+b\rho+cx).                                             \tag{2}
$$
For an integral check expand $\det(Z-B)$ by the eight source columns. A source $j$ can contribute a diagonal $Z$ or a permitted shift $k$ with coefficient $-t^{\lfloor(j+k)/8\rfloor}$. Keeping distinct targets and multiplying by $t^6$ gives the coefficient list
$$
 t^6 Z^8-2t^3 Z^4+1+(b-1)tZ-bt^4 Z^5-ct^2 Z^2 .
$$
The [finite check](S6r_five.py) performs the integer expansion for all four choices.

Write $q=0$ for the two towers and $q=1$ for the monomial tests. In the second slot of R use the coefficient $D$ of the **dual** test with polynomial
$$
 P_q(Z)=Z^4-t^{-3}-qt^{-2}Z,\qquad y=tD,\qquad y^4=t(1+qy).
$$
As in [S4-types §2](S4-types.md) inseparable minimal parameters are allowed. The initial shift is $-6$, with minimal index three on the quartic. The first correction in $t^3D^4$ gives second label $q$ of [S6-top-matrix §2](S6-top-matrix.md). The two choices of first-unit value give exactly the two classes in that group. Write $\Lambda_D$ for the inducing character. In our lifts
$$
 \Lambda_D(y)=W(Y),\qquad
 m=\Lambda_D(1+y)=
 \begin{cases}
 (-1)^i & Y=R_i,\\
 p^{-1} & Y=C_\pm .
 \end{cases}                                                     \tag{3}
$$
Indeed $D$ has trace zero, so the strict standard calculation gives the first formula by duality and centering. For $q=1$ the field equation gives $m=W(Y)^4=p^{-1}$. For $q=0$ compare to [S6q-matrix §4.1](S6q-matrix.md) in the basis of powers of $w$, where $w^4=t(1+w^3)$. In that basis multiplication by $w$ differs from the shift $y$ only on the last vector, by a map of degree eight. Also $w^{-3}=w/t-1$, so its difference from $D$ has nonnegative degree. The strict characters agree, the full groups agree, and the change of argument from $1+w$ to $1+y$ is invisible. This proves (3) with the original tower ordering.

At the separation $5/8$ take the common predecessor with polynomial $P_0$. The full polynomial frame consists of two blocks
$$
 f_0(Z)+P_0(Z)f_1(Z),\qquad \deg f_i<4
$$
with offset $-23$ on the second block. The weights on the first are $0,-6,-12,-18$. A cyclic vector of grade zero in the original chain identifies these blocks with the actual field powers. Indeed $P_0(B)=t^{-3}\rho$ has degree $-23$, so the eight weights are distinct modulo eight. The first block occupies even grades, the second odd. The test has one block. Its displacement $P_0(D)$ has degree at least $-22$, hence zero initial displacement at this cut. In contrast the first relation in (2) has nonzero initial constant term relative to the block variable, giving coprime initial relations. The two companions differ from the repeated predecessor by maps of degree at least $-5$, by the last-column rule of [R, Proposition 6.8](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=27).

On the full space the terminal weak group is $1+\mathfrak P^3$. The terminal strict group adds to $1+\mathfrak P^4$ precisely the degree-three symbols constant on each source parity. These follow from the strict and weak recursive cuts at $5/2$ and $3$ in eighth steps. On the test the two groups coincide and start at degree four. In the rectangle from the test to the large space the weak increments have degree at least three, with all four source digits allowed at degree three. These statements use the binary one-dimensional grades, with only even grades on the test.

The prescribed characters are aligned also in the powers frame. On the large strict group the character is the trace against $B$, including periodic degree-three increments by [S6-one-standard §2](S6-one-standard.md). This assertion survives the frame change since periodicity is a condition on the graded action and trace is invariant under transport. The transferred predecessor has the same rule with its own coefficient. In fact a periodic degree-three symbol lifts to the two off-diagonal quartic entries. The field determinant differs from one by at least three quartic digits, where the quartic character is trivial, and the trace against the predecessor on the off-diagonal entries is zero. Higher entries have the strict trace rule. The test is already strict on its second quartic group. Thus the ratios of the strict characters are exactly the required trace perturbations in both slots. On the full line the cut is its first endpoint, so the inducing space supplies the terminal vectors. On the test all prior projections retain its character line.

## 3. The marked line and field translations

Write $\Lambda$ for the inducing representation and $\theta$ for its simple character. For a degree-three increment $X$ of source mask $h$, use
$$
 A(h)=\psi(-\operatorname{tr}(BX))\Lambda(1+X).
$$
The value depends only on the symbol. By [S6-one-standard §2](S6-one-standard.md),
$$
 A(h)A(j)=(-1)^{f(h,j)}A(h+j),\quad
 f(h,j)=\sum_i h_{i+3}j_i,\qquad A(h)=1\text{ for periodic }h.
$$
Write $\mathcal E,\mathcal O$ for masks supported on even, respectively odd, sources. On each of these subspaces the operators are multiplicative. Modulo the one constant mask on each support the two subspaces are perfectly paired by the commutator. Indeed the radical condition is $h_{i+3}=h_{i-3}$ for every $i$. The Heisenberg dimension is eight since the quotient has order $2^6$.

The Whittaker row $\lambda$ on the inducing space is fixed by $A(o)$ for every $o\in\mathcal O$. Such a symbol can be represented by a shear from the second powers block to the first, so its Whittaker value is precisely the trace phase removed in $A$. The block basis is a monic upper unitriangular change from the ordinary powers basis. The row is nonzero by [R, Lemma 7.3](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=38). Choose a unit vector $v$ on the corresponding fixed line, normalizing $\lambda$ to the inner product with $v$. The eight vectors $A(e)v$, with $e$ running over $\mathcal E$ modulo its constant mask, are orthonormal by the commutator pairing. This proves the line assertion and shows that the opposite fixed line has unit vector
$$
 v'=\frac1{\sqrt8}\sum_e A(e)v,\qquad \lambda(v')=1/\sqrt8 .
$$

For $g\in K^\times$, conjugation by $\Lambda(g)$ transports $A(h)$ by rotation of the sources by $v_K(g)$. This follows from trace invariance and the binary leading map of a translation. If this valuation is even, $\Lambda(g)$ preserves both fixed lines and acts by the same scalar on both, since their inner product is nonzero. If it is odd, $\Lambda(g)$ exchanges the lines and the two scalars are again equal, since their inner product is positive real. These common scalars form a character $\eta$ of $K^\times$. In particular
$$
 \lambda(\Lambda(g)v)=
 \begin{cases}
 \eta(g)& v_K(g)\ \text{even},\\
 \eta(g)/\sqrt8 & v_K(g)\ \text{odd}.
 \end{cases}                                                      \tag{4}
$$
On principal units $\eta=\theta$, and $\eta(t)=1$.

For the standard factor the half-cut operator of S6-one-standard §2 is a positive multiple of
$$
 \psi(\operatorname{tr} B)\sum_h A(h)^{-1}\Lambda(B^{-1}).
$$
The trace of $B$ is zero. The coefficient $\sum_h\lambda(A(h)^{-1}v)$ is 16. To see this, write $h=e+o$ with even and odd parts. Only the two periodic choices of $e$ survive the pairing against $v$. For $e=0$ all sixteen terms are one, and for $e$ equal to the full even mask the sign is $(-1)^{\sum_i o_i}$, summing to zero. Therefore the standard phase is exactly
$$
 W=\eta(B^{-1}).                                                  \tag{5}
$$
The sign in this identity matters before taking fourth powers.

## 4. The reverse integral

Use the translations $T=P_q(B)$ and $S=P_B(D)$. The reduction $L'$ modulo $P_q$ has nonnegative degree. Its initial map is the projection onto the first block, since $P_0(D)$ has degree strictly greater than the second-block offset. Take the initial vector $v$ from §3 in the large slot. In [R, (7.13)](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=41) let $V$ denote the upper rectangle variable. Then $VL'$ has degree at least three with degree-three symbol $e$ on even sources only. The endomorphism $L'V$ of the test has degree at least four by rounding to its even grid. Consequently the two unit actions, omitting the fixed translation, contribute
$$
 \psi\big(\operatorname{tr}(BVL')-\operatorname{tr}(DL'V)\big)
          \lambda(A(e)v).
$$
The inverse-unit correction on the test has degree at least eight before pairing. The graph phase in (7.13) cancels the displayed trace exactly by cyclicity. The remaining coefficient is zero unless $e$ is constant on the even sources, in which case it is one. Hence the remaining integral is positive, including the open set of degree at least four.

The forward value has phase $\eta(T)^{-1}$ by (4). In the reverse value the translated test contributes $\Lambda_D(S)^{-1}$. All monic frame signs are one since both traces are zero, and the central sign is trivial. The modulus factors are positive. Taking the quotient of phases in [R, (7.9)](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=40) now gives
$$
 P_Y=\eta(T)^{-1}\Lambda_D(S).                                    \tag{6}
$$

## 5. Two units in the octic field

By (2) and the test relation, the two translations are
$$
 T=t^{-3}(\rho-qx),\qquad
 S=-t^{-6}y\big(1+(bq+c-q)y\big).
$$
The coefficient $bq+c-q$ can be reduced modulo two in the unit action since an extra ground digit is invisible. Write $h_q=(bq+c-q)\bmod 2$. Equations (3), (5), (6) imply
$$
 P_Y=\eta(\rho-qx)^{-1}\, W(Y)m^{h_q},\qquad
 \frac{P_{R_0}^2}{W}=\theta(1+b\rho+cx)^{-1}.
$$
Here the second calculation uses $B/\rho^2=t^{-1}(1+b\rho+cx)^{-1}$. The ratio for $R_1$ in (1) follows at once. For $C_\pm$ the remaining large-type factor in the ratio is $\theta(1-x/\rho)^{-1}$.

For completeness set $V_0=1+b\rho+cx$ and $U_0=1-x/\rho$. All units are needed through the sixth digit only. In this range calculations modulo two are valid also in mixed characteristic since $v_K(2)\ge8$. From (2) we get $\theta(1+\rho)=I^{-1}$ by (5). Thus digits $1,2,4$ contribute $I^{-1},I^{-2},I^{-4}$ respectively. For $n=3,4,5,6$ the trace rule gives
$$
 \overline{\operatorname{tr}(B\rho^n)}=(b+c,\ b,\ 1,\ 0)
$$
in that order. Indeed $\rho^3$ has periodic leading mask, and all later powers are strict. The script below checks these traces by Laurent-matrix multiplication. The trace calculation works over the residue field because $B\rho^n$ has degree at least $-3$ and all entries in the displayed model have integral Laurent coefficients in $t$. Its trace is the sum of the constant diagonal terms modulo the prime.

In the next table a digit set $D'$ means the product of $1+\rho^j$ for $j\in D'$ modulo $\rho^7$ on units. I obtain the digits by solving $x(1+b\rho+cx)=\rho^2$ modulo $\rho^8$ with $x$ of degree two, then removing nonzero digits in increasing order. Uniqueness follows successively from the constant one of the coefficient of $x$.

| $b$ | $c$ | $V_0$ | $U_0$ | $\theta(V_0)^{-1}$ | $\theta(U_0)^{-1}$ |
|---:|---:|---|---|---|---|
| 0 | 0 | $\varnothing$ | $1$ | $1$ | $I$ |
| 0 | 1 | $2,4,6$ | $1,3,4,5,6$ | $I^2$ | $I$ |
| 1 | 0 | $1$ | $1,2,4$ | $I$ | $I^{-1}$ |
| 1 | 1 | $1,2,6$ | $1,2,3,4,5$ | $I^3$ | $-I^{-1}$ |

Using $I^4=(-1)^b$ proves (1). The [exact check](S6r_five.py) tests the four determinants, the eight-dimensional mask model and rotation, the two relevant sums, and both unit actions for every one of the sixteen families. It verifies the finite calculations. The passage to the local factors uses the character and integral arguments above.
