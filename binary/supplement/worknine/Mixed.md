# Arithmetic probes of Swan nine in mixed characteristic

Let $F$ have characteristic zero, residue field $\mathbf F_2$ and fixed prime $t$. Put $F_0=\mathbf F_2((t_0))$. Use geometric reciprocity, an additive character of conductor ideal the maximal ideal, and the constant-term character on $F_0$. Let $X$ be irreducible of rank eight and Swan nine with $\det X(t)=1$. It then has finite image, since a power of Frobenius centralizes the inertia image so acts by a scalar of finite order. The determinant has integral break at most one.

For the unramified extension $T_n/F$ of degree $n$, write $\xi_a$ for the character trivial on $t$ and residue roots with
$$
 \xi_a(1+tz)=(-1)^{\operatorname{Tr}(a\bar z)},\qquad a\in\mathbf F_{2^n}.
$$
We use $\operatorname{Tr}$ for residue trace to $\mathbf F_2$. Thus $\det X=\xi_c$ with $c\in\mathbf F_2$. Use the same conventions with subscript zero in equal characteristic. When $F=\mathbf Q_2$ take $t=2$.

## 1. Statement

There is a matching $X\leftrightarrow X_0$ of centered irreducibles of rank eight and Swan nine preserving determinant digits. Fix $f$ divisible by $1,2,3,4$, for example $12$. For all $n\mid f$, with $\epsilon=1$ for $\mathbf Q_2$ and $\epsilon=0$ otherwise, after a sign choice explained below, we have
$$
 W_F(X)=\mathrm i^{\epsilon c} W_{F_0}(X_0),\qquad
 \frac{W_{T_n}(X|_{T_n}\xi_a)}{W_{T_n}(X|_{T_n})}
 =
 (-1)^{\epsilon\operatorname{Tr}(ca)}
 \frac{W_{T_{n,0}}(X_0|_{T_{n,0}}\xi_{a,0})}
 {W_{T_{n,0}}(X_0|_{T_{n,0}})}. \tag{M1}
$$
All additive characters upstairs are obtained by trace. With $H_{X_0}$ of [Arithmetic §2](Arithmetic.md) the corresponding ordinary digit reading is
$$
 H_X(g)=(-1)^{\epsilon c [u]g}H_{X_0}(g)
 \quad\text{on}\quad 1+u\mathbf F_2[[u]]\bmod u^{10}. \tag{M2}
$$
The correction is a character of the first digit and preserves primitivity.

For $v_F(2)\ge2$ use [Česnavičius–Imai §§2.4–2.11](https://arxiv.org/pdf/1504.02546#page=3) at length two with $t_0$ sent to $t$. Write $\psi_F(t^{-1})=(-1)^b$, possible since $2/t\in\mathfrak p$. The additive character then corresponds on $\mathfrak p^{-1}/\mathfrak p$ to the constant-term character scaled by $1+bt_0$. The determinant change gives $(-1)^{bc}$. Over $T_n$ the sign for both numerator and denominator has exponent $nbc$. Restore equality of standard roots by a centered unramified twist of prime value $(-1)^{bc}$ on $X_0$ since nine is odd. The remainder concerns $\mathbf Q_2$.
## 2. A weakly ramified auxiliary field

Write $T=T_f$, $k=\mathbf F_q$, $q=2^f$, and $[a]$ for a multiplicative residue lift. Take
$$
 u^q-u=-1/2,\quad z=u^{-1},\quad K=T(u).
$$
The equal characteristic model is $u_0^q-u_0=-1/t_0$, $z_0=u_0^{-1}$, $K_0=T_{f,0}(u_0)$. These variables are independent of the one in (M2). The polynomials for the primes $z,z_0$ are Eisenstein. Normalize $v_K(z)=1$. The roots of the equation in $u$ are
$$
 \sigma_a u=u+[a]+O(z^{q/2}),\qquad a\in k.
$$
Indeed the constant error at $u+[a]$ has valuation at least $q/2$, since
$$
 q\,v_2\binom qi-q+i=q(f-v_2(i))-q+i\ge q/2\qquad(0<i<q).
$$
The polynomial in the increment about $u$ is integral with simple residue roots, so Hensel's lemma applies. This also gives the addition law. Each nonidentity $\sigma_a$ has $v_K(\sigma_a z-z)=2$. The lift of residue Frobenius fixing $u$ acts by squaring $a$. Thus $K/F$ and $K_0/F_0$ have the same group $k^+\rtimes\operatorname{Gal}(k/\mathbf F_2)$ with sole positive jump one. In particular $\Psi_{K/F}(s)=1+q(s-1)$ for $s\ge1$. The triples of length $q$ match via $z\leftrightarrow z_0$ since $v_K(2)=q$. The actions correspond at length $L=q/2+1$ since $\sigma_a z=z/(1+[a]z)$ modulo exponent $q/2+2$. We need no equivariance at length $q$.

For each nonzero $d\in\mathbf F_{2^n}$, $n\mid f$, construct a quadratic field $P=P_{n,d}$ over $T_n$ inside $K$. Put
$$
 A_d=\sum_{i=0}^{f-1}([d]u)^{2^i},\qquad
 u_d^2-u_d=-[d]/2,\qquad \pi_d=1/u_d
$$
using the root satisfying $v_K(u_d-A_d)\ge q/4$. Indeed the terms in $A_d^2-A_d$ telescope apart from the cross products, each of valuation at least $q-q/2-q/4=q/4$. The translated linear coefficient $2A_d-1$ is a unit. Hensel's lemma gives this unique root in the indicated neighborhood. The Frobenius power fixing $\mathbf F_{2^n}$ and $u$ fixes the root. Moreover
$$
 \sigma_a A_d-A_d\equiv\operatorname{Tr}(ad)\pmod{\mathfrak p_K}.
$$
The mixed terms on raising to each $2^i$ power have positive valuation. The stabilizer is the kernel of this trace functional together with the indicated Frobenius powers. The same assertions hold with $u_{d,0}=A_{d,0}$ over $K_0$, so the subgroups defining $P,P_0$ match.

The prime $\pi_d$ has trace and norm $2/[d]$. The field $P/T_n$ has ramification index two and break one by the lower group calculation for $K$. Its quadratic character is $\xi_d$. Indeed the norms of $1+[b]\pi_d$ have unit digit $(b+b^2)/d$, forming a hyperplane with annihilator $d$. The norm of the prime accounts for the trivial value at $2$ since the character is trivial on residue roots. The same proof gives the equal-characteristic assertion. We shall need
$$
 \pi_d/z^{q/2}\quad\text{and}\quad\pi_{d,0}/z_0^{q/2}
   \quad\text{agree modulo exponent }3q/4. \tag{M3}
$$
The unit polynomial $z^{q/2}A_d$ has matching coefficients, and multiplication by $z^{q/2}$ puts the Hensel error in that ideal. Invert the two units.
## 3. Simultaneous descent on a common finite quotient

Take a finite Galois extension $M/F$ containing $K$ through which all centered $X$ factor, with breaks at most $9/8$. This is possible by finiteness of these classes. Write $h=e(M/K)$ and choose a prime $\beta$ of $M$. Realize $M_0/K_0$ at length $q$ by a matched Eisenstein equation of $\beta$ over the maximal unramified part over $K$. This identifies the length-$qh$ triples on top, taking $\beta$ to $\beta_0$. The Galois property over $K_0$ and preservation of filtration there follow from [Česnavičius–Imai §§2.4–2.7](https://arxiv.org/pdf/1504.02546#page=3). The last break over $K$ is $1+q/8<L$.

We recall an elementary precision observation. In a Galois extension of ramification index $h$, let a prime have minimal polynomial $P$ over the maximal unramified part and different exponent $\Delta$. Use the extension valuation. If $b$ lies strictly past the last upper break, the different formula gives
$$
 h(1+b)-\Delta=1+\Psi(b).
$$
If $v(P(w))\ge h(1+b)$, choose the root nearest to $w$. The valuations of the differences of $w$ from the other roots sum to at most $\Delta$, since they are bounded by the contacts of those roots with the chosen root. Thus one root has contact with $w$ at least $1+\Psi(b)$, strictly larger than the contact between distinct roots. It is unique, hence belongs to the field containing $w$ and the coefficients. This works also for a conjugate of the equation and for nonintegral $b$.

For $g\in\operatorname{Gal}(M/F)$ take the matching automorphism on $K_0$ and extend it on the unramified part by the residue action of $g$. Denote the resulting automorphism by $\tau_0$. Transport $g\beta$ through the top triples. For the matched Eisenstein polynomial $P_0$, the transported element is a root of $\tau_0 P_0$ to precision $h(1+L)$. Every nonleading coefficient has positive valuation and its image under the base action matches through the length-$L$ prime module, i.e. modulo exponent $L+1$ over the base. To see the precision on top, divide the equation by $\beta^h$, use $g\beta/\beta$ and the coefficient units after removing $z$, and transport modulo exponent $hL$. The required $z/\beta^h$ agrees to that precision by the length-$qh$ extension of triples. Equivalently divide the matched Eisenstein equation for $\beta$ by $\beta^h$ and solve for $z/\beta^h$. Passing to unramified parts preserves these calculations by using multiplicative residue lifts.

The precision observation gives an automorphism $g_0$ of $M_0$ over $F_0$ inducing the specified action on the unramified part over $K_0$ and taking $\beta_0$ to the unique nearby root. The actions agree on triples at length
$$
 B=\Psi_{M/K}(L).
$$
The congruence on a prime and the residue action suffice by expansion in that prime. Since this precision singles out the root, composition of lifts agrees with lifting composition. The map is injective since its kernel fixes $K$, acts trivially on residues and moves $\beta$ by valuation at least $1+B$, past the final lower break over $K$. Equality of extension degrees gives the full Galois group over $F_0$. In particular this construction resolves the extension cocycle. The correspondence preserves the residue action. Above one it preserves the upper filtration by restriction to $K$ and the same Herbrand change of index. On that subgroup it agrees with ordinary length-$L$ Deligne transfer, since the latter identifies the action on the prime at length $B$ by [Aubert–Varma, Remark 2.2.1(ii)](https://mathweb.tifr.res.in/~sandeepv/tori_compatibility.pdf#page=8). Consequently the transported $X_0$ is irreducible of rank eight and break $9/8$.
## 4. Compatibility with each quadratic comparison

Fix $P=P_{n,d}$ from §2, with correspondent $P_0$. We verify that §3 restricted to the subgroup over $P$ agrees with length-two Deligne transfer for $\pi_d\leftrightarrow\pi_{d,0}$. This is a separate assertion since we have only (M3). Write $D=e(M/P)=qh/2$. The last upper break of $M/P$ is $5/4$ since $\Psi_{P/F}(9/8)=5/4$. Also
$$
 B=\Psi_{M/P}(2),\qquad \Psi_{K/P}(2)=1+q/2=L,
$$
by the break-one calculation for the subgroup of $K/F$ over $P$. The same formulas hold over $P_0$ by §3.

Let $Q$ be the Eisenstein equation of $\beta$ over the maximal unramified part of $P$ in $M$ and $Q_0$ its matched equation for ordinary length-two transfer over $P_0$. Let $N_0/P_0$ be this latter extension. We embed $N_0$ in $M_0$ using the residue identification. By (M3) the unit $\pi_d/\beta^D$ agrees with $\pi_{d,0}/\beta_0^D$ modulo exponent $3qh/4=3D/2$. Indeed this is the product of $\pi_d/z^{q/2}$ with $(z/\beta^h)^{q/2}$. The nonleading coefficients of $Q$ divided by $\pi_d$ match modulo $\pi_d^2$ in their own prime coordinates. Substituting the matched primes gives matching coefficients to at least the required $3D/2$ digits on top. Dividing $Q(\beta)=0$ by $\beta^D$ and transporting gives
$$
 v_{M_0}(Q_0(\beta_0))\ge D+3D/2.
$$
Use the precision observation for $N_0/P_0$ at $b=3/2$, strictly past $5/4$. There is a unique root of $Q_0$ in $M_0$ agreeing with $\beta_0$ modulo exponent $1+\Psi_{M/P}(3/2)$. This embeds $N_0$ over $P_0$ in $M_0$ and equality of degrees gives equality of the fields.

The transported actions on this root agree to the same precision. Expand $g\beta$ through degree $\Psi_{M/P}(3/2)$ using multiplicative residue representatives for $g$ fixing $P$. Both transported actions use these coefficients since both are compatible through length $B$ and $\Psi_{M/P}(3/2)\le B$. Substitution of the two nearby primes makes these expansions agree up to exponent $1+\Psi_{M/P}(3/2)$. This is past the last distinct-root contact for the residue conjugate of $Q_0$, so the actions coincide. This proves compatibility. The strict inequality $5/4<3/2$ is used here. For an original break of $5/4$ the corresponding inequality would be an equality.
## 5. Determinant and root corrections

The determinant lines restrict compatibly over every $P$, by §4 and local reciprocity at length two. On the prime $\pi_d$ the restriction of a centered $\xi_c$ is trivial, and on $1+[b]\pi_d$ it is
$$
 (-1)^{\operatorname{Tr}(c(b+b^2)/d)}.
$$
For $P_{1,1}$ this forces the prime determinant of $X_0$ to be one since the norm of the prime is $t_0$. For $d\ne0,1$ over $T_f$ it forces the same digit $c$ on $X_0$. Indeed the displayed character for $c=1$ is nontrivial since the trace annihilator of $\{b+b^2\}$ is $\mathbf F_2$. The same norm calculation for any $a$ shows the restriction of $\xi_a$ to $P$ corresponds at length two to the restriction of $\xi_{a,0}$.

The trace additive character on $P$ has conductor ideal $\mathcal O_P$ by the different exponent two. At length two compare on $\mathfrak p_P^{-2}/\mathcal O_P$. The traces to $T_n$ of $u_d,u_d^2$ are respectively $1,1-[d]$, whereas the equal-characteristic counterparts are $1,1$. For a lifted residue multiplier these formulas show that the transferred character is the trace character over $P_0$ scaled by $1+d\pi_{d,0}$. The two powers tested give all elements of the quotient. Hence the phase change for the restriction of $X\xi_a$ is
$$
 (-1)^{\operatorname{Tr}(c(1+d))}. \tag{M4}
$$
This uses the determinant change law, since the eighth power of $\xi_a$ is trivial.

The induction constant for $P/T_n$ has eighth power one. Indeed the quadratic induction of the trivial line is $1+\xi_d$ and the phase for the trivial line is one. The two-digit Tate sum for $\xi_d$ reduces by orthogonality on the principal digit to $\psi_{T_n}([d]/2)$ since $\xi_d$ is trivial on the prime and residue roots. This has fourth power one. The same argument works in equal characteristic. Thus for
$$
 R_n(a)=\frac{W_{T_n}(X|_{T_n}\xi_a)}
                  {W_{T_{n,0}}(X_0|_{T_{n,0}}\xi_{a,0})}
$$
induction and (M4) give
$$
 R_n(a)R_n(a+d)=(-1)^{\operatorname{Tr}(c(1+d))}
 \qquad(d\ne0). \tag{M5}
$$
If $2^n\ge4$, use a common third point to deduce $R_n(a)/R_n(0)=(-1)^{\operatorname{Tr}(ca)}$.

For $n=1$ the third-point argument needs an additional step. Unramified base change gives $R_n(0)=R_1(0)^n$ by the unramified twist formula and identical Swan exponents. The induction constants cancel, since the unramified induction of one decomposes into the same unramified lines. For $n=2,3$, (M5) and the known ratios imply $R_n(0)^2=(-1)^{nc}$. Dividing the equations for degrees three and two gives $R_1(0)^2=(-1)^c$. Now (M5) for degree one gives $R_1(0)R_1(1)=1$, yielding the desired ratio also in degree one. We may choose the remaining sign of $R_1(0)$ to give $\mathrm i^c$ by a centered unramified twist on $X_0$ of prime value $-1$. Since the change is by the odd exponent nine, exactly one of the two choices works. This leaves every ratio in (M1) unchanged.

Before this adjustment the map is injective on centered entries and commutes with the unramified quadratic twist by the residue action. The required sign is the same on the two members of every such orbit since both roots change by $-1$. Thus the adjustment preserves injectivity. Centered counts agree by [Henniart, Theorems 1.2–1.3](https://www.numdam.org/article/ASENS_1988_4_21_4_497_0.pdf#page=3). Only the resulting matching on isomorphism classes is needed.
## 6. From probes to every test of slope at most one

For an irreducible $Y$ of rank $m\le4$ and slope at most one let $g_Y$ be the ordinary polynomial of its nonzero digits including multiplicity, as in [Arithmetic §2](Arithmetic.md). With $\delta_Y$ the phase of the determinant on the prime, we obtain
$$
 W_F(XY)=W_F(X)^m\delta_Y^9 H_X(g_Y). \tag{M6}
$$
For slopes strictly below one apply [the stability theorem](../workclose/Restriction.tex) to the determinant-one sum $Y+\det(Y)^{-1}$ with $X$ as the high representation. The determinant is unramified over the binary field, so the unramified twist law proves (M6) with $g_Y=1$.

At slope one write $Y=\operatorname{Ind}_{T_n/F}(\xi_a S)$ for a single digit orbit and a representation $S$ of rank $r=m/n$ with slopes below one. This is the last-group calculation of [S7q-upper §1](../S7q-upper.md). Its determinant is tame. For $V=X|_{T_n}\xi_a$, the same stability theorem applied to the determinant-one sum $S+\det(S)^{-1}$ gives
$$
 W_{T_n}(VS)=W_{T_n}(V)^r \delta_S^9
$$
provided the residue-character part of $\det(S)$ has no effect. We justify this point over the possibly nonbinary field $T_n$.

For any tame residue character $\tau$ trivial on $t$, the ratio $W(V\tau)/W(V)$ is unchanged on removing $\xi_a$. In fact apply [induction retaining the last action](../workclose/Restriction.tex) to $X|_{T_n}$, or to each irreducible summand. On each inducing field the line $\eta$ has break at least $\Psi(9/8)$ whereas the restriction of $\xi_a$ has break at most $\Psi(1)$. The ratio for multiplication by the tame pullback of $\tau$ depends only on the break and final digit of $\eta$. In the Tate sum, partition units by their residue and sum over the last principal digit. Orthogonality selects precisely one nonzero residue since the last character is nontrivial and linear on that grade. The tame multiplier is constant there. This proves both independence and multiplicativity in $\tau$. Induction constants cancel in the ratio. For $X|_{T_n}$ itself the multiplicative function of $\tau$ is invariant under $\tau\mapsto\tau^2$ by descent of $X$ and the trace additive character. Hence its value is one.

The unramified induction constant has eighth power one, and
$$
 W_{T_n}(X|_{T_n})=(-1)^{9(n-1)}W_F(X)^n,\qquad
 \delta_Y=(-1)^{(n-1)r}\delta_S.
$$
These follow by induction of the trivial representation as a sum of the $n$ unramified twists and by the determinant of the cyclic permutation of the blocks. Equation (M1) and the equal-characteristic probe formula of [Arithmetic §2](Arithmetic.md) therefore give (M6) since $[u]\prod_\sigma(1+a^\sigma u)=\operatorname{Tr}(a)$. This calculation has no higher-test assumption.
Finally (M2) leaves the coefficients of $A=A_{H_X}$ unchanged since they read the grades five through nine. By [Arithmetic (5)](Arithmetic.md) we get $a_1=c$ and
$$
 W_F(X)^8=H_{X_0}(A)^{-1}
   =(-1)^{\epsilon c}H_X(A)^{-1}
   =(\det X)(-1)H_X(A)^{-1}. \tag{M7}
$$
The middle equality uses $[u]A=c$. Thus the apparent first-digit correction in (M2) supplies exactly the central sign in [Split (S1)](Split.md). Unramified twists restore the prime determinant to the ninth power in (M7), and the pair Swan in (M6) is $9m$ by unequal slopes.
