# The sixteen split families of pair Swan 23

We give the split realization of the sixteen torsion-one records at the first quartic drop in [the Swan-six comparison](Six.md). We use its conventions, [the split formula](../paper/split.tex), [the reverse formula](../paper/binary.tex), and Ueda's local type and flag results [R §§6–7 and Local Input 16.1](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=35). In particular we use the last-coefficient description also for inseparable parameters. Our large rows are the index-five types of [S6-models](../companion/supplement/S6-models.md). We develop the fixed lines of [S6r-five](../companion/supplement/S6r-five.md) and determine both the boundary and contact readings in the same field coordinate. This lets us order the tests directly by their Fourier characters.

## 1. The claim and the smaller rows

Use a uniformizer $t$, a binary residue field in either characteristic, and an additive character of conductor ideal $\mathfrak p_F$. We center every row by setting its central character to one on $t$. Write $W$ for the standard root of the large row, $I=W^4$, $P_Y$ for its ordinary root against $Y$, and $H_Y=H_{Y,1}(1+T)$ for the forward character evaluated on the first generator. Let $U$ be this last value on the large row. Write $(-1)^\alpha,q_v$ for the normalized readings against the rank-two Swan-one row and the rank-three Swan-two row with $H_Y=v$, respectively.

Use this order of the quartics of Swan three. Write $p=\pm i$ in the last column. The character $\chi$ is the normalized Fourier line in [Six.md](Six.md), with prime $u$. The forward determinant identity gives $\chi(1+u)=H_Y^{-1}$.

| Test | $R_0$ | $R_1$ | $C_\pm$ |
|---|---|---|---|
| $H_Y$ | $-1$ | $1$ | $p^{-1}$ |
| $\chi(1+u)$ | $-1$ | $1$ | $p$ |
| $W(Y)$ | $1$ | $1$ | $\exp(\mp 2\pi i/16)$ |

**Proposition.** For each $b,c\in\{0,1\}$ and $I^4=(-1)^b$ we obtain a rank-eight, Swan-six type with no nonidentity unramified self-twist. These sixteen inertial classes have
$$
 U=I^2(-1)^{b(1+c)},\qquad
 \alpha=1-b,\qquad
 q_v= I^2 v^{b-1}(-1)^{1+(1-b)c}.                            \tag{1}
$$
Each of the four quartics has pair Swan 23, ordinary conductor 55 and trivial Euler factor. With $\epsilon$ the representative of $1+b+c\bmod 2$ in $\{0,1\}$ the contact readings are
$$
 \frac{P_{R_0}^2}{W}=I^{b+2c},\qquad
 \frac{P_{R_1}}{P_{R_0}}=(-1)^c,\qquad
 \frac{P_{C_\pm}}{P_{R_0}}
 =W(C_\pm)(p^{-1})^\epsilon I^{1-2b}(-1)^{bc}.                \tag{2}
$$

We first justify the ordering independently of the field models used before Fourier transformation. In the dual slot of R take the minimal quartic parameter
$$
 P_q(Z)=Z^4-t^{-3}-qt^{-2}Z,\qquad D=y/t,\qquad
 y^4=t(1+qy),\qquad q=0,1 .
$$
The equation for $y$ is Eisenstein. The minimal index is three, and the strict group starts at the second quartic digit. The two extensions on the first unit have $m=\Lambda_D(1+y)$ with $m^2=(-1)^q$, by the strict trace of $y^3/t$ and $\operatorname{tr}(y^3)=3qt$. The term with $2y$ in the square has degree greater than the conductor cut. The odd-index standard integral of the dual type gives $W(Y)=\Lambda_D(y)$, since the trace of $D$ vanishes and the center is trivial. Indeed Fourier transformation of the inverse trace character on the second group gives support $D$ times that group. Duality inverts its phase. Thus $W(Y)^4=m^q$ and the indicated fourth roots can be attained by centered unramified shift.

The ordinary parameter is $-D$. At $1+T$ the field part of the forward formula is $m$, since $1-y$ and $1+y$ differ by an invisible digit. The logarithmic part is $(-1)^{1+q}$ from the third and fourth coefficients. Therefore $H_Y=(-1)^{1+q}m$. For $q=0$ take $m=(-1)^i$ on $R_i$ and for $q=1$ take $m=p^{-1}$ on $C_\pm$. These four distinct characters exhaust the lower quartics. Likewise for the ordinary cubic use $w^3=t$, parameter $w^{-2}$, and $v=\theta(1+w)=\pm i$. Its square is $-1$ by strict trace. The logarithmic sign at $1+T$ is $-1$, so $H_Y=-v^{-1}=v$. These choices use only prescribed lower comparisons with characters. In particular we need no separate mixed-characteristic transportation rule for a label of a tower.

## 2. The octic type and its two fixed lines

Measure degrees in eighths of the ground valuation, so $t$ has degree eight. On the complete chain $\delta e_j=e_{j+1}$, $e_{j+8}=te_j$, write $[k,S]e_j=\mathbf 1_{j\bmod8\in S}e_{j+k}$. Put
$$
 B=\delta^{-6}+[-5,\{0,1\}]+b[-4,\{0\}]+c[-3,\{0\}],
 \qquad x=tB,\quad \rho=t^3B^4-1 .
$$
Writing $\Delta(Z)=t^3 Z^4-1$ we have
$$
 t^6P_B(Z)=\Delta(Z)^2-tZ(1+b\Delta(Z)+ctZ),\qquad
 x^4=t(1+\rho),\qquad \rho^2=x(1+b\rho+cx).                 \tag{3}
$$
For example expansion by source columns gives $t^6 Z^8-bt^4Z^5-2t^3Z^4-ct^2Z^2+(b-1)tZ+1$. The degree-one symbol of $\rho$ is the full shift. Indeed the four possible placements of the degree $-5$ term among the degree $-6$ terms use the four translates by even indices of $\{0,1\}$. Thus the powers of $\rho$ have all eight value classes and $K=F[B]$ is a totally ramified octic with prime $\rho$. If an order-preserving operator commutes with $B$ modulo degree $-4$ inclusive then its graded diagonal commutes with the initial $\rho$, since its commutator with $\rho$ has degree at least two. It must be scalar on grades. Projection onto the even grades fails this criterion one step earlier. This proves the critical index five, with predecessor $\gamma=\delta^{-6}$ on two staggered quartic copies.

Write $U^j=1+\mathfrak P^j$ for the chain filtration. The type recursion at $5/2$ and the predecessor half-index three gives
$$
 J^1=U_K^1U^3,\qquad H^1=U_K^1((U^3\cap Z(\gamma))U^4),
$$
where $Z(\gamma)$ denotes the invertible centralizer. At degree three the centralizer symbols are constant on each parity of the sources, since $\gamma$ translates by $-6$. They lift to off-diagonal quartic maps. The determinant over the quartic of one plus these two off-diagonal terms differs from one by at least three quartic digits. The predecessor character there is trivial by the even leading trace on four grades. The off-diagonal trace against $\gamma$ is zero. Thus the continuation by the trace of $B-\gamma$ gives the trace of $B$ on these symbols as well as on $U^4$. In particular the restriction to $U_K^3$ is fixed. By R Lemma 6.9 the character extends by any compatible character on $U_K^1$. There are four choices since $U_K^1/U_K^3$ is cyclic of order four generated by $1+\rho$. The residue field has trivial multiplicative group and the free prime value allows centering. The type construction has ramification index eight and torsion one.

Let $\Lambda$ be the extended type and $\theta$ its principal field action. Divide the action on $1+X\in U^3$ by $\psi(\operatorname{tr}(BX))$, calling the result $A(h)$ for the degree-three source mask $h$. Higher digits cancel since their products with $X$ have degree at least seven. The product in degree six gives
$$
 A(h)A(j)=(-1)^{f(h,j)}A(h+j),\qquad
 f(h,j)=\sum_i h_{i+3}j_i .
$$
The commutator radical is exactly the parity-constant masks by $h_{i+3}=h_{i-3}$, and $A$ is one there by the preceding calculation. Even-source and odd-source masks form complementary isotropic spaces modulo this radical. Each quotient has order eight, which is also the dimension of the inducing space.

For the joint flag use the powers blocks $1,Z,Z^2,Z^3$ and their multiples by $P_0(Z)$ in that order. Their weights are $0,-6,-12,-18$ and these four shifted by $-23$, since $P_0(B)=t^{-3}\rho$. The weights are distinct modulo eight. The basis change from ordinary powers is upper unitriangular. In particular odd-source symbols have upper block shear lifts. Their Whittaker character is precisely the trace removed in $A$. The Whittaker row on the inducing space is nonzero by [R Lemma 7.3](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=38), and is fixed by the odd-source operators. With a unitary realization write it as pairing with a unit vector $v_0$ after normalization. The eight translates $A(e)v_0$ for even masks modulo the constant even mask are orthonormal by the perfect commutator pairing. Thus the odd fixed line is unique, and the even fixed line has unit vector
$$
 v_1=8^{-1/2}\sum_e A(e)v_0,\qquad
 \langle v_1,v_0\rangle=8^{-1/2}.
$$

Field translations rotate the masks by the field valuation. This is exact after dividing out the trace since they commute with $B$ and the leading coefficient is binary. Even valuations preserve the two lines, odd valuations exchange them. The strictly positive real overlap forces the same scalar on both vectors in either case. These scalars define a character $\eta$ of $K^\times$ with $\eta|_{U_K^1}=\theta$ and $\eta(t)=1$. The row evaluated at $\Lambda(g)v_0$ is $\eta(g)$ or $\eta(g)/\sqrt8$ according to parity.

For the standard integral the inverse strict trace on $U^4$ has Fourier support $BU^3$. The inverse matrix coefficient cancels the linear trace, and $\operatorname{tr}B=0$. The remaining operator up to positive normalization is
$$
 \left(\sum_h A(h)^{-1}\right)\Lambda(B^{-1}).
$$
The first factor paired at $v_0$ has value 16. For $h=e+o$ only the two constant even masks contribute. At zero the sixteen odd terms are one, and at the full even mask the signs are $(-1)^{\sum o_i}$ and sum to zero. Since $B^{-1}$ has even valuation, the standard phase is exactly $W=\eta(B^{-1})$. This proves $I=\theta(1+\rho)^{-1}$ and retains the sign before taking fourth powers.

## 3. The contact integral

The meeting is at $5/8$. Indeed $P_0(D)=qt^{-2}D$ has degree at least $-22$, above the block weight $-23$. Its initial displacement vanishes. In the large relation (3) the constant term in the block polynomial has nonzero initial value from $tB$. Hence the initial relations are coprime. The two multiplications are within degree $-5$ of the repeated predecessor by the last-column rule, and the strict characters agree after the trace perturbation as checked in §2. In particular the parity calculation holds in the powers frame since both complete chains have the same norm and binary one-dimensional grades. The quartic test has the strict trace on its second unit group, independent of the first unit extension. Thus [R Lemma 7.2 and the endpoint identification](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=36) apply. The normalized Swan function at this distance is $9/16+(5/8)/4=23/32$, since the minimal quartic has slope $1/4$ below $3/4$ and meets the identity there.

On the rectangle from the small space to the large space the weak increments $V$ start at degree three, with all four source coordinates available there from the preceding weak group. On the small space the weak and strict groups both start at degree four because its grades are even. On the large space this is the first endpoint. Its strict group acts on the initial vector by the required character, so the corresponding projections preserve $v_0$. In the small space the earlier projections retain the character line. This uses the strict group of the **joint cut**, not a strict formula on every degree-three mask.

In [R (7.11)–(7.13)](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=41) the reverse graph $L'$ reduces polynomials modulo $P_q$. Its initial map is projection to the first block by the bound on $P_0(D)$. Consequently $VL'$ has degree-three symbol supported on even sources only. The product $L'V$ has degree at least four and its square has degree at least eight. The two unit evaluations thus give
$$
 \psi(\operatorname{tr}(BVL')-\operatorname{tr}(DL'V))\,
 \langle A(e)v_0,v_0\rangle
$$
after removing the fixed translation. The graph phase cancels the trace pointwise. The last coefficient is the indicator of the constant even masks. Its integral is positive since it includes all sufficiently deep increments. This establishes the reverse sign even though part of the integrand vanishes.

The frame phases vanish by zero trace, and the central sign is one. Polynomial translations are evaluated on the original spaces by R (7.4). With $T=P_q(B)$ and $S=P_B(D)$ the numerator has phase $\eta(T)^{-1}$, while the denominator has phase $\Lambda_D(S)^{-1}$. The positive moduli and the positive overlap do not change this quotient. Thus (7.9) gives
$$
 P_Y=\eta(T)^{-1}\Lambda_D(S),\qquad
 T=t^{-3}(\rho-qx),\quad
 S=-t^{-6}y\big(1+(bq+c-q)y\big).                              \tag{4}
$$
The final two expressions follow by substitution in (3). A correction by twice a field digit is invisible since $v_F(2)\ge1$ in mixed characteristic. Put $V_0=1+b\rho+cx$ and $U_0=1-x/\rho$. It follows that
$$
 P_{R_0}^2/W=\theta(V_0)^{-1},\quad
 P_{R_1}/P_{R_0}=(-1)^c,\quad
 P_{C_\pm}/P_{R_0}=W(C_\pm)m^\epsilon\theta(U_0)^{-1}.
$$

## 4. The boundary readings and the four units

For the quadratic use the reverse formula at $h=2$. Its exponent is the residue of $t^{-1}\operatorname{tr}(B^{-1})$, equal to $1-b$ by (3). The break-one line uses the forward formula, giving
$$
 U=(-1)^b\theta(1+x)^{-1}.
$$
Indeed the logarithmic terms of indices one, two and three come from the coefficients of $Z^6,Z^5,Z^4$ with residues $0,b,0$ after the indicated scaling.

For the cubic put its ordinary parameter $w^{-2}$ first and $-B$ second in the unequal-level formula. Both traces vanish. The small-field argument is
$$
 t^6P_B(-w^{-2})\equiv 1+(1-b)w+(1+b+c)w^2\pmod{w^3}
$$
by (3), with coefficients read modulo two. The large-field argument is $1+t^{-2}B^{-3}=1+x/(1+\rho)$. Its character is the inverse principal action because this slot is dual. Hence
$$
 q_v=v^{b-1}(-1)^{1+b+c}\theta(1+x/(1+\rho))^{-1}.
$$

For an independent trace calculation put $s_n=\overline{t^{\lfloor3n/4\rfloor}\operatorname{tr}(B^n)}$. In Newton's identities only products whose two floor exponents add to $\lfloor3n/4\rfloor$ contribute. Explicitly, with $d_j=\lfloor3j/4\rfloor$ and
$(a'_1,\ldots,a'_8)=(0,0,b,0,0,c,1-b,1)$ the scaled coefficient residues, we obtain
$$
 s_n=\sum_{\substack{1\le j\le\min(n,8)\\d_j+d_{n-j}=d_n}}
 a'_j\begin{cases}s_{n-j}&j<n,\\ n&j=n.\end{cases}
$$
This gives, in increasing order for $i=0,\ldots,6$,
$$
 (s_{4i+1})_i=(0,0,b(1+c),c(1+b),b,1+b,bc).
$$
Since $d_{4i+1}=3i$, binomial expansion of $B\rho^n$ gives residue traces $(b+c,b,1,0)$ at $n=3,4,5,6$. For $n=3$ the full constant leading symbol is in the radical from §2. For the rest the strict formula applies. In particular
$$
 I^4=\theta(1+\rho^4)^{-1}=(-1)^b .
$$
The four extensions therefore realize precisely the four choices of $I$ for each $b,c$.

In the table a string of indices means the product of the corresponding $1+\rho^i$ through degree six. We work modulo $\rho^7$ on units, with one extra digit for $x$ before the division by $\rho$. This precision is valid in both characteristics. Solve $x(1+b\rho+cx)=\rho^2$ successively from the constant coefficient, then divide each unit by $1+\rho^i$ when its degree-$i$ digit is nonzero.

| $b$ | $c$ | $1+x$ | $1+x/(1+\rho)$ | $V_0$ | $U_0$ |
|---|---|---|---|---|---|
| 0 | 0 | 2 | 234 | empty | 1 |
| 0 | 1 | 246 | 235 | 246 | 13456 |
| 1 | 0 | 234 | 24 | 1 | 124 |
| 1 | 1 | 2356 | 26 | 126 | 12345 |

The inverse readings at digits $1,2,4$ are $I,I^2,I^4$ and at digits $3,5,6$ they are $(-1)^{b+c},-1,1$. Substitution proves (1) and (2). In particular the same $c$ is used at the upper endpoint, the cubic and the quartic contacts.

## 5. Matching and scope

The inertial invariant $I$ recovers $b$, and the ratio on the two real-endpoint quartics recovers $c$. This separates all sixteen types without a second conjugacy calculation. For each record there are eight centered lifts. Twisting by $z\in\mu_8$ multiplies $W$ by $z^6$ and each contact root by $z^{23}$. Once $W$ is matched, the remaining sign matches $P_{R_0}$ because the squares agree. All the other entries then agree with this same lift. The reduction in [Six.md](Six.md) supplies the unrestricted test range.

We ran the [archived finite calculation](../companion/supplement/S6r_five.py) with assertions enabled in a fresh directory. It checks the integer determinants, mask representation and rotation, both fixed-vector sums and the two contact units. The following comparison, run from the project root with Python 3.12, also checks the joint readings directly against the [quadratic calculation](six/quadratic.py). We compare multisets of whole records in exponents modulo 48. We use neither the archived phase tables nor a choice of which arithmetic label should correspond to $c$.

~~~python
import sys
sys.path.insert(0, "closure/six")
from itertools import product
from quadratic import rows

def records():
    for j,c in product(range(8),range(2)):
        b,I = j%2,6*j
        U = 2*I + 24*b*(1+c)
        def cubic(v):
            return 2*I + (b-1)*v + 24*(1+(1-b)*c)
        def mono(p):
            return -p//4 - p*((1+b+c)%2) + (1-2*b)*I + 24*b*c
        yield tuple(x%48 for x in (
            I,U,24*(1-b),cubic(12),cubic(-12),
            23,(b+2*c)*I,23,24*c,23,mono(12),23,mono(-12)))

S = list(records())
A = [v for k,v in rows() if v[5::2] == (23,)*4]
assert len(A)==len(S)==len(set(A))==16 and sorted(A)==sorted(S)
print("16 distinct signatures agree")
~~~

All sixteen distinct records agreed, including the 64 quartic entries. The split argument requires the stated local type, flag and endpoint inputs. We have not used a rank-eight correspondence. The finite checks do not certify those inputs, the analytic arguments or the arithmetic derivation of the quadratic records.
