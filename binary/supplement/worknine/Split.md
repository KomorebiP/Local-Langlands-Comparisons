# The rank-eight split calculation at Swan nine through level one

We work over a nonarchimedean local field $F$ with residue field $\mathbf F_2$, in either characteristic. We use a prime $t$ and a nontrivial additive character $\psi$ of conductor ideal $(t)$. Its restriction to the valuation ring reads the residue sign. First take unitary data. Write $W$ for the phase at the center and $\omega$ for the central character. A prime value $\delta$ below means $\omega_\Pi(t)$. Unramified shifts recover the general factors from the conductor and the unitary calculation.

The local inputs are [Ueda R, pp. 36–42](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=36), [Local input 16.1, pp. 87–88](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=87) and [Proposition 18.18(i)–(ii), Steps 4–5 of the proof and the occurrence argument of Proposition 18.19](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=125). The copy used has SHA-256 69abbf709659bd9c2b81b2a013d65ccb89d4ef07908a757790f0c817aab0f34a. In particular we use the opening and closing of the support in the local coefficient integral, including for polynomial powers. We use neither the rank-eight correspondence nor a transfer of the level $9/8$ parameter to another characteristic.

## 1. Statement and convention for the digits

Put
$$
 G=(1+T\mathbf F_2[T])\bmod T^{10},\qquad g_j=1+T^j.
$$
Call a character $H$ of $G$ primitive when $H(g_9)=-1$. Write
$$
 H(g_{9-i})=(-1)^{a_i}\quad(0\le i\le4),\qquad
 A_H=\sum_{i=0}^4 a_i T^i.
$$
In particular $a_0=1$. We construct a rank-eight supercuspidal $\Pi$ of Swan nine for every such $H$, every prime value $\delta$ and each of the eight roots
$$
 \boxed{\quad W(\Pi)^8=\delta^9\omega_\Pi(-1)H(A_H)^{-1}.\quad} \tag{S1}
$$
Its center is trivial on $1+t^2\mathcal O_F$ and satisfies $\omega_\Pi(1+t)=(-1)^{a_1}$. Thus $\omega_\Pi(-1)$ is $(-1)^{a_1}$ when $v_F(2)=1$ and is one otherwise, with $v_F(0)=+\infty$.

For a supercuspidal $Y$ of rank $m\le4$ and slope at most one take its **ordinary** residue digit polynomial $f_Y(T)$. At slope one with digits $d$ of multiplicities $m_d$ it is $\prod_d(1+dT)^{m_d}$. Below one put $f_Y=1$, including tame tests and unramified characters. Then
$$
 \boxed{\quad W(\Pi\times Y)=W(\Pi)^m\omega_Y(t)^9 H(f_Y),\qquad
          \operatorname{Sw}(\Pi\times Y)=9m.\quad} \tag{S2}
$$
The equality of these polynomials on the lower arithmetic and split sides is the smaller-rank result of [Smaller §§2–5](../workdirect/Smaller.md). The test bound here is by slope. It includes all rank-four tests of Swan four, even with nontrivial residual wild data. Tests above one need a further argument.

## 2. The minimal type and its center

Choose integral $b_i$, with $b_0=-1$, and let
$$
 \begin{gathered} R(X)=X^8-tP(X),\qquad P(X)=\sum_{i=0}^7 b_i X^i,\\
 R(x)=0,\quad K=F[x],\quad \beta=(tx)^{-1}.\end{gathered}
$$
We may take $b_7=1$ to ensure separability in characteristic two. This Eisenstein equation gives $v_K(x)=1$ for the normalized valuation of $K$. Since $v_K(\beta)=-9$ is prime to eight and $k_K=k_F$, the coefficient is minimal of degree eight. Let $\mathfrak P$ be the radical of the complete ideal chain. By R, Local input 16.1, its extended maximal simple type is a character $\Lambda$ of $K^\times(1+\mathfrak P^5)$, with
$$
 \Lambda(1+V)=\psi(\operatorname{tr}\beta V)\qquad(V\in\mathfrak P^5).
$$
Indeed the strict and weak exponents coincide at five for level nine in chain units, the centralizer has multiplicity one and the finite factor is trivial. The field character must agree on $U_K^5=1+\mathfrak p_K^5$. Conversely each such field character gives an extension, since multiplication by $K^\times$ preserves the chain up to translation and commutes with $\beta$. Compact induction gives $\Pi$ and restriction to $F^\times$ gives its center.

We have $N_{K/F}\beta=t^{-9}$ and $\operatorname{tr}\beta=b_1/t$ by the constant and linear terms of $R$. The trace of any integral field element reduces to eight times its residue, hence zero. Consequently $\Lambda$ kills $U_K^9$, because $\beta V$ is integral there. In particular $\omega_\Pi$ kills $1+t^2\mathcal O_F$. At $1+t$ the strict exponent is $\operatorname{tr}(x^{-1})=b_1$, so $\omega_\Pi(1+t)=(-1)^{\bar b_1}$. The sign at $-1$ now follows from $-1=1-2$.

The ordinary root is
$$
             W(\Pi)=\psi(b_1/t)\Lambda(\beta)^{-1}. \tag{S3}
$$
For this calculation use the inverse strict character on $1+\mathfrak P^5$ as a Godement–Jacquet test function. Trace duality for the complete chain gives Fourier support $\beta+\mathfrak P^{-4}=\beta(1+\mathfrak P^5)$. The inverse matrix coefficient on that coset cancels the variable trace, leaving the constant in (S3) up to a positive factor, fixed by unitarity. The exponent of an unramified twist is nine, equivalently $v_F(N\beta)=-9$. We do not replace $\psi(b_1/t)$ by a residue sign in mixed characteristic.

## 3. The local coefficient through level one

Apply R (7.9), (7.12) and (7.13) with $Y$ in the first slot and $\Pi^\vee$ in the second. Thus the second companion is $D=-\beta$ on $K$, with field character $\Lambda^{-1}$. Let $E$ be the cyclic companion in the first slot with monic polynomial $P_E$, including multiplicities. At cut one it has shift at least $-1$ in the powers norm with weights $-i$. Then
$$
                  f_Y(T)=\overline{\det(1+T tE)}.
$$
Below level one the graded relation at one is nilpotent. For a level-one test it is the characteristic relation of the leading digit on all copies. Negation leaves the residue digits unchanged.

We detail the intermediate vector at cut one because this avoids requiring a lower pole estimate at the endpoint. For nonscalar data use the projected vector of R with strict character $\psi(\operatorname{tr}EV)$ on increments of shift $>1/2$, normalized to Whittaker evaluation one. For repeated parameters take the cyclic polynomial power, using the initial occurrence and projections cited above. The depth-zero case starts with the null repeated relation. If $Y$ has scalar leading digit, twist it down by the prime-one break-one line $\xi$ with $\xi(1+tz)=(-1)^{\bar z}$. In the ranks considered the lower residual exists by the digit description in Smaller, or by cancellation on the top stratum. At cut one take the residual vector and shift its companion by $t^{-1}I$. For increments of shift $>1/2$, all terms of the determinant of order at least two have valuation $>1$ by summing shifts around the permutation cycles. Thus the twist gives exactly the extra trace at $t^{-1}I$. Replacing the residual powers basis by powers of the shifted companion is upper unitriangular and preserves the weighted norm at cut one by the binomial expansion and its inverse. It preserves the Whittaker character and gives the required vector. This includes a character test by taking the one-dimensional null relation before twisting.

The meeting is at $9/8$, where the graded relations are $X^m$ and a polynomial with nonzero constant term. They are coprime. The conductor calculation R (7.6) gives pair Swan $9m$ and the Euler factors and their duals are one. The graph comparison is particularly simple. Both terminal powers norms have shifts in $\frac18\mathbf Z$. There is no rectangular degree $9/16$, so every weak increment in the reverse integral is strict. For the graph $L'$ of R (7.13), an upper rectangle $v$ gives factors
$$
 \psi(-\operatorname{tr}((L'E-DL')v)),\qquad
 \psi(\operatorname{tr}EvL'),\qquad
 \psi(-\operatorname{tr}DL'v).
$$
They cancel by cyclicity. Indeed $L'$ has nonnegative shift and all products of two strict increments have shift $>9/8$, so the reverse inverse has the displayed linear reading. The remaining volume and modulus terms are positive.

The first translation $P_D(E)$ is $t^{-9}U$ with
$$
 U=\det\nolimits_{K/F}(1+t E x)
   =1-t\sum_{i=0}^7 b_i(-tE)^{8-i}. \tag{S4}
$$
Here the determinant uses the $K$ factor only, giving a polynomial in $E$. The identity follows by reversing $R$. To evaluate $U^{-1}$, propagate it back only to cut one. At a cut $c$ between $1$ and $9/8$, its nonconstant terms have shifts at least $1-(8-i)(c-1)$. These are positive except possibly $i=0$ at $c=9/8$, where the term is nilpotent on grades. Thus $U$ is a norm unit all the way and commutes with $E$, so it preserves each strict projector. At cut one the increment has shift at least one and its inverse is read by the strict trace. This proves that the first translation contributes
$$
 \omega_Y(t)^9\,
 \psi\left(\sum_{i=0}^7 b_i(-1)^{8-i}\operatorname{tr}((tE)^{9-i})\right).
 \tag{S5}
$$
All traces here are integral. There is no use of a simple character on a unit outside its strict domain.

The second translation is $P_E(-\beta)=(-\beta)^m\det(1+x tE)$. Inverting the reverse integral contributes $\Lambda(P_E(-\beta))^{-1}$. The monic frame quotient is $\psi(m\operatorname{tr}\beta+8\operatorname{tr} E)$, of which the second summand is invisible since $v_F(\operatorname{tr} E)\ge-1$. The central sign from (7.9) cancels the factor $\Lambda(-1)^{-m}$ from $(-\beta)^m$. Combining with (S3) and (S5) proves (S2) with
$$
 H(f)=\Lambda(\widetilde f(x))^{-1}
     (-1)^{\sum_{i=0}^7 \bar b_i p_{9-i}(f)},\qquad
 \frac{-Tf'}{f}=\sum_{j=1}^9 p_j(f)T^j\bmod T^{10}. \tag{S6}
$$
Indeed logarithmic differentiation gives $p_j(f_Y)=\overline{\operatorname{tr}((tE)^j)}$, also for repeated roots. The lift $\widetilde f$ has constant term one. A change of a positive coefficient by $t$ costs at least nine in $K$-valuation, hence does not change the field value. This also proves multiplicativity of the field evaluation. The logarithmic derivative is additive under multiplication, proving the character assertion.

## 4. The high digits and the standard power

For $5\le j\le9$ the strict trace on $1+x^j$ has residue
$$
 \overline{t^{-1}\operatorname{tr}(x^{j-1})}=(j-1)\bar b_{9-j}.
$$
This is the integral Newton identity for $R$, since the other products of coefficients and positive power sums are divisible by $t^2$. In (S6) only $p_j(g_j)=j\bmod2$ can contribute through degree nine. Therefore $H(g_j)=(-1)^{\bar b_{9-j}}$, proving primitivity and giving $A_H=\bar P\bmod T^5$.

By (S3) and $x^8=tP(x)$,
$$
 W(\Pi)^8=\delta^9\Lambda(P(x)).
$$
Here $\psi(8b_1/t)=1$. The constant $b_0=-1$ contributes $\omega_\Pi(-1)$. To evaluate the unit put $G=\bar P/A_H-1\bmod T^{10}$, of order at least five. The ratio of $\Lambda(P(x)/b_0)$ to $\Lambda(\widetilde A_H(x))$ is the strict sign of exponent
$$
 \begin{aligned}
 \sum_{j=5}^9 (j-1)[T^j]G\cdot\bar b_{9-j}
 &=[T^9]\big(G T A_H'\big)\\
 &=[T^9]\left(\bar P\,\frac{-T A_H'}{A_H}\right)
   =\sum_{i=0}^7 \bar b_i p_{9-i}(A_H).
 \end{aligned}
$$
The first equality uses $j-1\equiv9-j\bmod2$, the second uses $\deg A_H\le4$. This is precisely the extra sign in (S6), giving (S1). Choosing the constant $-1$ at the start is useful in mixed characteristic. It fixes the norm sign in (S4) and keeps the central correction visible in (S1).

## 5. Construction, separation and counts

Given $H$ primitive take the lifts $b_i$ of $a_i$ for $1\le i\le4$, take $b_5=b_6=0$, $b_7=1$ and $b_0=-1$. Solve (S6) for the field character on $U_K^1$. The map $f\mapsto\widetilde f(x)\bmod U_K^9$ is surjective with kernel $\{1,g_9\}$, by the successive prime digits and the lift independence just proved. The prescription is trivial on this kernel since $H(g_9)=-1$ and $\bar b_0=1$. Its restriction at $5\le j\le9$ is exactly the strict trace by the preceding calculation. The corresponding unit generators suffice by increasing degree and the trace is trivial on $U_K^9$. Thus the field character exists. Choose $\Lambda(x)$ subject to $\Lambda(x)^8=\delta\Lambda(P(x))$. By (S3) the eight choices give distinct standard phases and exhaust (S1). All correspond to genuine inducing types by §2.

To see that the constructions are distinct, the ordinary test with $Y=1$ gives $W$, and four level-one probes give $H$ by (S2). Their digit polynomials are $g_1$ and
$$
 a=1+T+T^2,\qquad b=1+T+T^3,\qquad c=1+T^2+T^3.
$$
Use the unramified orbits of the corresponding line digits, which are regular since the three polynomials are irreducible. We have
$$
 a g_1=g_3,\qquad bc g_1=g_7,\qquad
 b g_1^3 g_3 g_5=g_1^8 g_9 \pmod {T^{10}}.
$$
The values on $g_1,g_3,g_5,g_7,g_9$ thus follow from those probes and primitivity. They generate $G$ with orders $16,4,2,2,2$, since their successive squares have initial terms in every degree from one to nine exactly once. Hence there are $256$ primitive characters. At fixed $\delta$ each has eight distinct standard roots. There are no nontrivial unramified self-twists, since one preserving the center and the standard root has prime value both an eighth and a ninth root of unity. Consequently the constructions give $256$ distinct unramified families and $2,048$ individual representations at prime value one.

For exhaustion one may apply [Henniart, Theorems 1.2 and 1.3](https://www.numdam.org/article/ASENS_1988_4_21_4_497_0.pdf#page=3). In the numerical sum the difference at $j=9$ and $j=8$ for $n=8$ has no terms with proper divisors, because $8$ and $9$ are coprime. Thus it counts $2^9-2^8=256$ families. The numerical bijection preserves the unramified stabilizer and conductor. On the arithmetic side irreducibility on inertia follows from trivial stabilizer by Clifford theory, with the same two coprime exponents. This identifies the count just used with the entire split count. No assertion that every Eisenstein polynomial has constant term $t$ is needed.
