# The split comparison at a scalar cut

We give the split argument for Lemma 4.1 and Theorem 4.2 of [Direct](../workdirect/Direct.tex), and both the construction and exhaustion at Swan seven. We use the disjoint local integral and simple-type results of [Ueda R](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf). On the arithmetic side we use [Scalar §2](../workdirect/Scalar.md) at the endpoint and [the stability theorem](Restriction.tex) above it. We work with residue field $\mathbf F_2$, prime $t$, and the additive character of conductor ideal $(t)$. We take unitary data and recover unramified translates by the usual change of variable.

## 1. One comparison of two local integrals

Let $\Pi$ be a centered supercuspidal of rank $r$, level $s$ with $0<s<1$. Its center is trivial, as the restriction to units is tame. Let $Y$ be a higher-level supercuspidal of rank $m$ and level $y>s$. In the integral put **$Y^\vee$ in the second slot**, so that the factor under evaluation is the ordinary pair with $Y$. Use the following distinct objects.

* $B$ is the actual lower field coefficient in $K=F[B]$. Write $P=P_{B,\min}^{\,l}=X^r+\sum_{i=1}^r c_i X^{r-i}$ where $l=r/[K:F]$. The operator $A$ is the full cyclic companion on $F[X]/(P)$, and $A_0$ is the nilpotent companion of $X^r$.
* $\theta$ is the value of the simple character on **simultaneous** principal field units. If $\theta_1$ is the one-copy character then $\theta(b)=\theta_1(b)^l$ there. We do not put $l$ more copies into an already transferred character.
* $D$ is the full cyclic companion on the higher, dual side, with $P_D=\sum_{i=0}^m d_i X^i$. We have $v(c_i)\ge-\lfloor is\rfloor$, $v(d_i/d_0)\ge\lceil iy\rceil$ and $v(d_0)=-my$. These follow by symmetric functions of the roots, including repeated roots.

Suppose
$$
 \delta=\min_{1\le i\le r}\big((i-1)y-\lfloor is\rfloor\big)>-y/2. \tag{U1}
$$
Then the pair Swan is $rmy$ and
$$
 \boxed{\displaystyle
 \frac{W(\Pi\times Y)}{W(Y)^r}
 =\theta\!\left(\frac{P_D(B)}{d_0}\right)^{-1}
  \psi\!\left(\sum_{i=2}^r c_i\operatorname{tr}(D^{1-i})\right).
 } \tag{U2}
$$
Here $P_D(B)/d_0$ is a principal unit because $y>s$. The trace in (U2) is the matrix trace, including multiplicities.

### The input from R

We use [R pp. 36–42](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=36), especially Lemmas 7.2–7.3, (7.3)–(7.4), (7.6), (7.9) and (7.12)–(7.13). For polynomial powers use [R pp. 125–130](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=125), Proposition 18.18(i)–(ii), its proof Steps 4–5 and the occurrence argument at the start of the proof of 18.19. In particular the strict character on the initial module occurs by the upper-copy fixed subspace and the finite generic line. Projection to the successive strict characters preserves the Whittaker evaluation. These results apply separately in each integral. Proposition 18.18(iii) by itself compares entries **of the same class**, so it is not the comparison of $A$ with $A_0$.

At the scalar cut $y$ both first graded relations are $X^r$. The second has nonzero constant coefficient. Thus the relations are coprime and $D$ is a norm translation of shift $-y$. The conductor calculation in R (7.6) gives $rmy$. The two Euler factors are one by different levels. Use a centered depth-zero row for $A_0$. Its value is $W(Y)^r$ by scalar replacement. Indeed in the null class the character in 18.18(iii) is trivial by applying the comparison to the scalar $xI_r$ for each $x\in F^\times$ and using the common center. The comparison product of $r$ trivial lines has the asserted factor by multiplicativity.

For a test with scalar leading term one can also produce the terminal test vector directly. If $Y^\vee$ is a scalar twist of a lower-level datum, use the latter's projected vector at $y$ and write $D=D'+hI$, where $h$ linearizes the twisting character on units of depth $>y/2$. For the depth-zero datum $D'$ is nilpotent. For $1+V$ strict, the determinant terms of order at least two have valuation $>y$ by summing shifts round cycles, so the extra character is $\psi(h\operatorname{tr}V)$. The powers bases for $D'$ and $D$ are related by an upper unitriangular change preserving the weighted norm at $y$, since $v(h)=-y$. This gives the required terminal strict character and preserves the upper Whittaker datum. A scalar leading symbol may be removed in this way by twisting down its leading digit. For example for an integral leading level and ground scalar symbol the twist cancels the action on that top grade. This also deals with a line test. No transport of the higher representation prior to that terminal vector enters the comparison below.

### Whittaker values and the graph

At scalar cut $c$ use basis weights $-ic$ starting at $i=0$. An entry in row $i$, column $j$ has shift $v(u_{ij})-(i-j)c$. At $y$, $\Delta=A-A_0$ has only the last column and shift at least $\delta$. The two first vectors projected from their initial modules are normalized to Whittaker value one. They have equal Whittaker functions on the terminal weak group.

To see this, write $1+V=u_+s_-$ with $u_+$ upper unitriangular and $s_-$ lower triangular. Eliminate from the last pivot. Pivot inverses are units, and the products of two weak entries have shift at least $y$, so both factors stay weak. For a lower entry at distance $d$ below the diagonal, $v(V_{ij})\ge(d+1/2)y$, with the same bound for $s_--1$. The bound remains weak at every scalar cut down to $s$, where it is strict since $y/2>s/2$. Apply R (7.4) once with $u_+$, and at all preceding scalar stages with upper factor one. At $s$ both evaluations are strict characters, whose ratio is $\psi(\operatorname{tr}(\Delta(s_--1)))=1$ by (U1), computing the trace using the terminal weights. The reference can include $s$ as an extra stage. The upper multiplier is identical since both companions have the same subdiagonal. Only the scalar interval $[s,y]$ needs this argument. Propagation up to $s$ is the individual one in R, p. 128.

The graph $L'$ in (7.13) sends the numbered first powers to the corresponding powers of $D$ on its cyclic vector, independent of the last column of $A$. Its shift is nonnegative. Hence at every weak rectangular argument $v$ the change $\psi(-\operatorname{tr}(L'\Delta v))$ is trivial by (U1), and $1+vL'$ has the same two Whittaker evaluations just proved. This keeps the full weak rectangle, without replacing its boundary by the strict group.

### Translations, the dual slot and the signs

In (7.12) the first translation is $T=P_D(A)$. Its determinant modulus equals that for $P_D(A_0)$ by the common graded shift. The scalar $d_0$ contributes one by the center. The normalized polynomial $T/d_0$ is an invertible graded unit at $y$ since the first graded variable is nilpotent. It remains a norm unit back to the initial module and commutes with the projectors by R, Step 4, p. 128. By (7.4) its translated Whittaker evaluation can be taken before projection. By 18.18(ii) its initial action is that of the simultaneous unit $P_D(B)/d_0$. The extra strictly lower block factor has strict character one. This is where reduction modulo $P_{B,\min}$ is justified. On the reference the evaluation is at zero and the unit is one. Since (7.12) reads $T^{-1}$ we obtain the inverse character in (U2).

In (7.13) put $S=P(D)=D^r C$, where
$$
 C=1+\sum_i c_iD^{-i},\qquad \operatorname{shift}(C-1)\ge y+\delta>y/2.
$$
The second factor in the integrand acts by $S^{-1}(1+L'v)^{-1}$. The weak element preserves the strict character, hence $C^{-1}$ acts on its translate of the test vector by the strict scalar $\psi(-\sum_i c_i\operatorname{tr}D^{1-i})$. The square of the increment has shift $>y$ before pairing with $D$. There is no assumption that $D^{-r}$ acts by a scalar. Its evaluation is common. The reverse monic factor in (7.13) changes by $\psi(mc_1)$. The forward monic factor in (7.12), the volumes, determinant moduli and the central sign of (7.9) are common. The denominator is nonzero since the forward evaluation is nonzero and (7.9) holds. Inverting the reverse scalar and frame factor cancels $c_1\operatorname{tr}I_m=mc_1$ with exactly this sign. This proves (U2).

## 2. The cutoff and the number of tests

For $y\ge1$, $(i-1)y-\lfloor is\rfloor\ge0$ since $s<1$. For $i>1$ the inequality is strict if $y>1$. In that case the forward terms have shifts $\ge i+1-is>s$. Thus (U2) gives one. If $2s<y<1$ then for $i\ge2$,
$$
 (i-1)y>2(i-1)s\ge is.
$$
The forward terms have shifts $\ge \lceil iy\rceil-is>is\ge s$, again giving one. We retain $y=2s$ if it is below one.

Suppose $y=1$. Define $f=\overline{P_D(T/t)/d_0}=\overline{\det(1-T D^{-1}/t)}$. This records the inverse leading digits of $Y$ with their multiplicities. The sign from the dual is invisible on the residue field. For $f=\prod(1+zT)$ define $p_i(f)=\sum z^i$, equivalently $-Tf'/f=\sum_{i\ge1}p_i(f)T^i$ over $\mathbf F_2$. The determinant identity gives $\overline{\operatorname{tr}((D^{-1}/t)^i)}=p_i(f)$ even for repeated roots and nonsemisimple companions. Thus (U2) is
$$
 H_\Pi(f)=\theta(\widetilde f(tB))^{-1}
 (-1)^{\sum_{i=2}^r h_i p_{i-1}(f)},\qquad h_i=\overline{t^{i-1}c_i}. \tag{U3}
$$
All lifts have constant term one. Changing another coefficient by a full digit costs shift at least $1+(1-s)>s$. For $k=\lfloor1/(1-s)\rfloor$ we have $k(1-s)>s$ and $h_i=0$ for $i>k$. Hence (U3) is a character of $G_k=1+T\mathbf F_2[T]\bmod T^k$, by multiplication of field units and logarithmic differentiation. This argument also works in the lower ranks.

For rank eight the numbers of positive subunit families are one at $1/4$, one at $1/3$, six at $1/2$, two at $2/3$ and four at $3/4$. Here $1/2$ includes the five quartic tests and the unique quadratic, as follows from the two count inversions in the manuscript. Add the standard factor and the first $0,1,2,3$ probes for $k=1,2,4,8$ respectively. Indeed with $g_i=1+T^i$,
$$
 (1+T+T^2)g_1=g_3,\qquad (1+T+T^3)g_1^3g_3g_5=1 \pmod{T^8}.
$$
In $G_8$ the remaining generator $g_7$ is fixed by primitivity. In smaller quotients the higher generators drop out. This proves the list sizes $2,9,15,16,16,17,18$ for $j=1,\ldots,7$. For $j=0$ use the seven tame families and scalar replacement. Given the matching arithmetic bounds of [Scalar §2](../workdirect/Scalar.md) and the leading-digit compatibility of [Smaller](../workdirect/Smaller.md), the group computation extends equality to all level-one tests. For two split candidates the same extension works entirely on the split side. Use multiplicativity, unramified variation, the fixed center and the half-rank local converse theorem to conclude uniqueness.

## 3. Swan seven, including arbitrary split parameters

Here we can prove exhaustion directly by the same converse theorem. For any centered Swan-seven split input the level $7/8$ forces the parameter field to have ramification index eight, since its value group contains $-7/8$ and its degree divides eight. The stratum is minimal by coprimality. Put $x=tB$, a field prime, and write
$$
 x^8=tP_*(x),\qquad P_*(X)=\sum_{i=0}^7 b_i X^i,\qquad
 b_i\in\mathcal O_F,\quad \bar b_0=1.
$$
This allows **all** the high Eisenstein coefficients, including in mixed characteristic. By [R, Local input 16.1, p. 87](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=87), the inducing type is a character $\Lambda$ on $K^\times(1+\mathfrak P^4)$, $\mathfrak P$ the ideal-chain radical. Its strict formula is $\psi(\operatorname{tr}B U)$ on $1+U$ there. Its principal field character $\theta$ kills $U_K^8$.

For $4\le j\le7$ Newton's identities give
$$
 \overline{t^{-1}\operatorname{tr}(x^{j+1})}=(j+1)\bar b_{7-j}.
$$
All products of two nonleading coefficients contribute zero after division and reduction. In (U3) we have $h_i=\bar b_{8-i}$. Only $p_j(g_j)=j\bmod2$ can contribute through degree seven. Thus
$$
 H_\Pi(g_j)=(-1)^{\bar b_{7-j}}\quad(4\le j\le7).
$$
In particular $H_\Pi(g_7)=-1$. Set $P_0(T)=1+\sum_{i=1}^3\bar b_i T^i=A_H(T)$.

**The standard root for an arbitrary polynomial.** The Godement–Jacquet integral on $1+\mathfrak P^4$ gives $W(\Pi)=\psi(\operatorname{tr} B)\Lambda(B)^{-1}$. Indeed the inverse strict character has Fourier support $B+\mathfrak P^{-3}=B(1+\mathfrak P^4)$ by trace duality. The trace phase cancels the inverse coefficient there. The remaining positive normalization is fixed by unitarity. Since $\operatorname{tr} B=b_7$ is integral and the center is trivial,
$$
 W(\Pi)^8=\theta(P_*(x))^{-1}.
$$
It would not be valid simply to drop arbitrary terms of degrees four through six in this last expression. Instead let $G=\bar P_*/P_0-1\bmod T^8$, of order at least four. The ratio of $\theta(P_*(x))$ to $\theta(\widetilde P_0(x))$ is the strict sign of exponent
$$
 \sum_{j=4}^7(j+1)[T^j]G\cdot\bar b_{7-j}
 =[T^7]G\,T P_0'
 =[T^7]\bar P_*\frac{-T P_0'}{P_0}.
$$
The first equality uses $j+1=7-j\bmod2$. The second uses characteristic two and $\deg P_0\le3$. This is precisely the power-sum correction in (U3). Consequently
$$
 W(\Pi)^8=H_\Pi(A_H). \tag{U4}
$$

**Lower tests in the reversed order.** For a centered positive test of rank $m\le4$ and level $b=w/m<1$ denote its ordinary field coefficient by $E$, its full polynomial by $X^m+\sum d_j X^{m-j}$ and its character from (U3) by $H_Y$. Put this test first and $\Pi^\vee$ second. The deeper companion now represents $-B$ and the meeting is at $7/8$. The last-column bound is $\ge-(m-1)/8\ge-3/8>-7/16$, so (U2) applies even to a repeated test. The normalized forward polynomial evaluated at $E$ is
$$
 \frac{P_*(-tE)-(tE)^8/t}{b_0}.
$$
Modulo units of shift $>b$ this is $\widetilde P_0(tE)$ because $4(1-b)\ge1>b$ and $8(1-b)-1\ge1$. Sign and lift changes cost another digit. In the reverse trace the relevant terms are $d_j(-t)^{j-1}\operatorname{tr}(x^{1-j})$. By
$$
 \det(1-Tx^{-1})=(P_*(T)-T^8/t)/b_0
$$
and logarithmic differentiation, the traces through $j-1\le3$ are integral with residues $p_{j-1}(P_0)$. The minus signs vanish on reduction. By symmetry and (U2) this proves
$$
 W(\Pi\times Y)=W(\Pi)^m H_Y(A_H). \tag{U5}
$$
For a tame centered test the second factor is one by tame replacement. For a noncentered test the unramified correction in (U5) is $\omega_Y(t^7)$.

**Construction and comparison.** Every primitive $H$ on $G_8$ occurs. Recover $P_0$ from the high digits and choose $P_*=\widetilde P_0+X^7$. The Eisenstein equation is separable also in characteristic two. Prescribe $\theta$ on principal units by solving (U3), using $T\mapsto x$ modulo $x^8$. The calculation on $g_4,\ldots,g_7$ shows agreement with the required strict trace on $U_K^4$. These elements generate the high subgroup. The character thus extends to the inducing group by choosing the prime value subject to centering. The eight choices differ by the centered unramified twists and their standard roots are distinct because $\gcd(7,8)=1$.

For the arithmetic inverse Fourier input $V$ of rank one and Swan seven write $H=V^{-1}$ on units. If $\lambda$ denotes its prime-one normalization, Scalar (1) gives $W(Z)^8=W(\lambda)$. The normalized Tate sum is over $P(1+u^4 Q)$ with $P(0)=1$, $\deg P,\deg Q\le3$. Summing over $Q$ gives the sum of the signs of $[u^3]\big((P+A_H)Q\big)$, zero unless $P=A_H$ and then exactly $16$. The normalizing factor is $1/16$, giving (U4). In Scalar (2) the smaller transform $N$ has slope $\le3<7/2$. Strict twisting by $V$ reads its determinant at $u^7/A_H(u)$, because $u^{-7} A_H(u)$ linearizes $V$ on $U^4$. Using Scalar (1) the two signs $(-1)^{m-w}$ cancel and the prime factors cancel $W(Y)^7$. This gives (U5) on the arithmetic side.

For $m\le4$, $H_Y$ factors through $G_m$ and is fixed by probes of degree at most $\lfloor m/2\rfloor$. For $m=3$ the first generator already generates $G_3$. For $m=4$ the first two give $g_1,g_3$. Thus the lower pair comparisons of [Smaller](../workdirect/Smaller.md) suffice. In mixed characteristic, use length one only on the subunit inputs and products, and the normalized endpoint transfer of [Scalar §2](../workdirect/Scalar.md) on the lower probes. This avoids transferring the break-one line through length one. The signs in the split reversed order were checked directly above.

Finally any split input with the given $H,W$ has the same lower tests by (U5), the same deeper tests by §2 and the same center. Half-rank converse identifies it with the constructed one. There are $8\cdot4\cdot2=64$ choices of $H$ and eight centered lifts per choice. This proof uses neither a rank-eight inverse correspondence nor a count of unidentified split classes.

