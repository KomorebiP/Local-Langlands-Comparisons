# Split comparison above level one

We prove the higher-test calculation for the octic in [Split](Split.md) directly. The residue field has order two, with no restriction on the characteristic or absolute ramification index. We take $t,\psi$ as in that note. First impose prime value one on the octic and take unitary tests. The sign and phase conventions are those of [SixSplit §0](../workclose/SixSplit.md). We use the local split results of [Ueda, R](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf), (7.4), (7.6), (7.9), (7.12)–(7.13), Proposition 18.18(i)–(ii), Steps 4–5 of its proof and the initial occurrence argument in Proposition 18.19. These include the multiplicity and scalar conventions detailed in SixSplit §0.

For any binary polynomial $A$ of degree at most four with constant one, define a product $L_A$ of centered level-one probes. Factor $A=\prod_d(1+dT)$ over the residue closure. For each Frobenius orbit take the induction of the corresponding digit line, shifted by an unramified twist to have determinant one **at the prime**. Repeat according to multiplicity. Use the lower partner in each factor on the split side. Write $k=\deg A$ and interpret the empty product by multiplicativity. Define
$$
 J_Y(A)=\frac{W(L_A\times Y)}{W(Y)^k},\qquad
 J_Y(g_4)=J_Y(g_1)^4,\qquad g_i=1+T^i.
$$
This uses only lower pair laws through $(4,4)$, and makes sense without a Fourier transform over the ground field. Over the equal-characteristic field [Arithmetic, (3)](Arithmetic.md) gives $J_Y(A)=H_Y(A)$ for every irreducible $Y$ above level one.

Let $m\le4$, $w=\operatorname{Sw}(Y)>m$, $y=w/m$ and $h=y-1$. Then $h\ge1/4$. Our formula for the constructed $\Pi$ with label $H$ and $A=A_H$ is
$$
 \boxed{\frac{W(\Pi\times Y)}{W(Y)^8}
  =J_Y(A)\begin{cases}
     H(g_4)J_Y(g_4)&(m,w)=(4,5),\\
     1&\text{otherwise}.
    \end{cases}} \tag{H1}
$$
The pair Swan is $8w$ by unequal levels. For a noncentered octic multiply the right side by its prime central value to the power $w$ in unitary normalization.

## 1. Removing the strict last-column bound

Here is the form of the disjoint integral needed in this calculation. The first row $B$ has rank $r$, field coefficient also denoted by $B$, level $s<y$, polynomial $F_B$ and principal field character $\theta_B$. It is either the octic or one regular probe orbit. For $Y^\vee$ use the field coefficient $D$ and its cyclic companion (denoted by the same letter in matrix expressions), polynomial $P_D$, constant $d_0$, and simultaneous principal field character $\theta_D$. For a scalar twist include its determinant character in $\theta_D$. Evaluate on the initial field module only after the polynomial action has been transported there. Retain the cyclic companion in the graph.

With the rank-$r$ product of trivial characters as null row, the formula is
$$
 \frac{W(B\times Y)}{W(Y)^r}=
 \omega_B(d_0)^{-1}
 \theta_B(P_D(B)/d_0)^{-1}
 \theta_D(F_B(D)D^{-r})\,
 \psi(m\operatorname{tr} B). \tag{H2}
$$
To prove it repeat the two-integral comparison of [Upper §1](../workclose/Upper.md), keeping the variation at the weak boundary. Let $\Delta$ be the first companion minus the nilpotent companion. Its last column has shift **strictly greater than $-y$**, since a coefficient of index $i$ has valuation at least $-is$ and hence shift at least $-y+i(y-s)$. At a weak increment $1+V$ of shift at least $y/2$ in its increment, eliminate from the last pivot as $u_+s_-$. The lower triangular factor is weak back to $s$ and strict there, by the entry bounds in Upper. Its Whittaker variation on changing the row is
$$
 \psi(\operatorname{tr}\Delta(s_--1))=\psi(\operatorname{tr}\Delta V).
$$
Indeed the strictly upper part has zero pairing with the last column, and products of weak increments have shift at least $y$. This uses R (7.4) along the scalar interval, with the common upper Whittaker functional. The reference may include $s$ as an intermediate cut. In R (7.13) take $V=vL'$. The change cancels the graph variation $\psi(-\operatorname{tr}L'\Delta v)$ pointwise.

Put $C=F_B(D)D^{-r}$. This is one plus an operator of positive shift, and commutes with $D$. It can be passed across the weak factor $1+Z=(1+L'v)^{-1}$ on the terminal test vector. In fact $C^{-1}ZC-Z$ has shift strictly greater than $y/2$. The group quotient by $1+Z$ has the same increment up to terms of shift strictly greater than $y$. Its strict trace is zero because $\operatorname{tr}D(C^{-1}ZC-Z)=0$. Thus the commutator acts trivially. Both $F_B(D)$ and the null translation $D^r$ preserve the projections as norm translations, so $C$ acts on the chosen vector by its simultaneous principal field value. This follows from R, Step 4, and 18.18(ii) at the initial cut. For scalar twists it follows by the shifted polynomial coordinate and the determinant character, as in SixSplit §0. The factor $D^{-r}$ need not act by a scalar. Its evaluation is common. Inverting the reverse value leaves $\theta_D(C)$ and the monic frame $\psi(m\operatorname{tr}B)$. The forward translation has its indicated scalar and unit parts by the same projection argument. The leading graded relations, moduli and volumes agree, and R (7.9) gives nonvanishing by the forward value. This proves (H2).

## 2. A common polynomial reference

Choose the probe coefficients $[d]/t$ with multiplicative lifts in the respective unramified fields. Their center on units is the trace digit of $d$ and their principal field character is the trace character there, by [Smaller §3](../workdirect/Smaller.md). Put
$$
 A_*(T)=\prod_d(1-[d]T),\quad
 P(T)=-A_*(T)+T^7,\quad x^8=tP(x),\quad \beta=(tx)^{-1}.
$$
This is one of the allowed choices in Split for the prescribed $H$. The term of degree seven ensures separability. The product of the probe centers agrees with the octic center by the coefficient of degree one and prime normalization. The sum of the probe traces equals $\operatorname{tr}\beta$ exactly, including in mixed characteristic. Thus the center and frame terms in (H2) cancel in the ratio with $J_Y(A)$. We take these exact lifts before reducing any signs.

Set
$$
 z=(tD)^{-1},\qquad
 R(T)=\det(1-zT)=1+\sum_{i=1}^m r_i T^i.
$$
Then $v_F(r_i)\ge\lceil ih\rceil$ and the field value of $z$ has valuation $h$. On the reverse row the quotient of the two normalized translations is
$$
 \frac{-P(z)+z^8/t}{A_*(z)}
     =1+\frac{-z^7+z^8/t}{A_*(z)}. \tag{H3}
$$
On the forward row the octic value is $\Lambda(R(1/x))^{-1}$, and the product of the probe values is
$$
 (-1)^{\sum_{i=1}^m\overline{r_i/t}\,p_{i+1}(A)},\qquad
 p_j(A)=\sum_d d^j.
 \tag{H4}
$$
Indeed the probe argument on the field of $d$ is $R([d])$, and its increment lies at least at level one. In the octic field,
$$
 \overline{\operatorname{tr}x^{-j}}=p_j(A)\qquad (1\le j\le 5)
$$
by logarithmic differentiation of $\det(1-T/x)=-P(T)+T^8/t$. Only integral coefficients through degree five enter.

Outside the exception we have $h\ge1/3$. The two increments in (H3) have valuations at least $7h,8h-1>1+h$, so the reverse correction is one. For every $1\le i\le m$, $\lceil ih\rceil-i/8>9/16$. For $i=4$ use $\lceil4h\rceil\ge2$. Thus the entire forward unit is strict. Its trace gives exactly (H4). This proves (H1) in these cases.


## 3. The quartic of Swan five

Here $z$ is a prime in a totally ramified quartic field. Write
$$
 z^4=tQ_*(z),\qquad Q=\overline{Q_*}=1+q_1T+q_2T^2+q_3T^3,\qquad q_0=1.
$$
The minimal level is prime to the period. Thus the character on increments of shift $>5/8$ is the strict trace of $D$. In (H3) only $z^8/(t A_*(z))$ matters. Its strict exponent is the residue trace of
$$
 z^{-1} Q_*(z)^2/A_*(z).
$$
Only the term of degree $-1$ contributes, with residue trace $q_1$ by the linear coefficient of the quartic. Integral terms have trace in the maximal ideal. This sign is precisely $J_Y(g_4)$. Indeed apply (H2) to the probe $1/t$ and take the fourth power. Its center, forward trace and frame disappear. The reverse unit $(1-z)^4$ agrees with $1+z^4$ up to terms of valuation $>5/4$, even over $\mathbf Q_2$. Its trace exponent is that of $z^{-1}Q_*(z)$, again $q_1$.

For the forward quotient $R(1/x)=1-tx^{-4}Q_*(x)$. Since $t=x^8/P(x)$, its image modulo $x^9$ is the evaluation of
$$
 f(T)=1+T^4Q(T)/\bar P(T)\pmod{T^{10}} .
$$
We lift coefficients after the constant term. The first positive degree is four, so all discrepancies from reduction of those coefficients have grade at least twelve. We may use [Split, (S6)](Split.md) since $\Lambda$ kills grade nine. Put $p(T)=-TA'/A$. The sign in passing from $\Lambda(R(1/x))^{-1}$ to $H(f)$ has exponent
$$
 \begin{aligned} [T^9]\left(\bar P\,\frac{-Tf'}{f}\right)
 &= [T^5]\left((TQ'+Qp)(1+T^4 Q/\bar P)\right)\\
 &=\sum_{i=1}^4 q_{4-i}p_{i+1}(A)+q_1+a_1 .\end{aligned}
$$
For the middle expression only degrees through five are used, where $\bar P=A$ and the signs agree in characteristic two. The sum is exactly (H4), since $\overline{r_i/t}=q_{4-i}$. Finally $f/g_4\in U^5$ and the linear character on this group has exponent
$$
 [T^9]\big(\bar P(f/g_4-1)\big)
   =[T^5]\left((Q+\bar P)/(1+T^4)\right)=q_1+a_1.
$$
Here both polynomials have zero degree-five coefficient. The two extra signs cancel. The forward quotient is $H(g_4)$, as required. This completes (H1) over every binary residue field.

