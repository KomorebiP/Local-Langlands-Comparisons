# A common choice for the seventy torsion-two families

30 December 2026 · Local argument for review

Let $E/F$ be unramified quadratic with residue field $k=\mathbf F_4$ over the binary field. Use trace additive characters of conductor ideal $\mathfrak p$ and $\Psi(x)=(-1)^{\operatorname{Tr}_{k/\mathbf F_2}x}$. For each of the seventy entries $X=\operatorname{Ind}_{E/F}A$ of [S6-two](S6-two.md) I choose one matrix family. I verify the standard value, the ordered conductor vector, and all tests of level **above** $3/4$ for the same choice.

## 1. The assignment

Center $X$ by $\det X(t)=1$, so $\det A(t)=1$. Use [Ueda Q, Theorem I.1](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=5) over $E$ to write $\sigma=\operatorname{rec}_{4,E}^{-1}(A)$. This uses rank-four comparison with lines and rank two, including the determinant and twist identities. Transport by Frobenius commutes with this map by the characterizing identities, using equivariance of the lower maps. Take the quartic simple character $\theta$ and residue restriction $\xi$ of the central character of $\sigma$, as in [S6-top §2](S6-top.md). Write
$$
 u^4=t(1+[a]u+u^3),\qquad B=[c]u^{-3},\qquad
 \ell(x)=\theta(1+[x]u),\quad x\in k.
$$
The pair (quartic endo-class, $\xi$) runs over the nonfixed Frobenius orbits. Indeed the quartic has trivial unramified stabilizer, and its remaining freedom after fixing the simple character and the residue extension is just unramified twisting.

* For a nonfixed endo-class take the full-degree rank-eight type of [S6-top-matrix §3](S6-top-matrix.md) with this interior class and character. Prescribe $\xi$ as the **actual action** on the Teichmüller subgroup of $E^\times$. This is possible since the three extensions differ by all three residue characters as in [S6-standard §2](S6-standard.md).
* For a fixed endo-class the residue character is nontrivial, up to conjugacy. Use the repeated row for the binary quartic giving the wild part of $A$, with its unique regular residue orbit. The binary test is read using the lower comparison over $F$. Below I check the binary group $a=0,1$ for this choice. In calculations using just the binary first digit of the lifted character, $\ell(1)=(-1)^a$ for **both** fixed lifts in that group by S6-standard §2. This equals the action on two copies of the binary unit. Thus the choice of ordering of the two fixed lifts inside a group does not enter these calculations.

The standard value satisfies $W_F(X)=W_E(A)$ by induction since the unramified induction constant has fourth power one. On $\sigma$, the strict Fourier calculation of S6-standard §1 gives $W_E(A)^4$ as the action of $t^{-3}B^{-4}$. The same calculation gives exactly this fourth power on the chosen full-degree type by interior restriction on the principal unit and the prescribed residue action. In the fixed case $c=1$ and the action is $(-1)^a$ by S6-standard §§2–3. In each family the four centered lifts have distinct standard values. Choose the unique matching one, and extend by unramified twists. The rule is bijective by the orbit description and the four distinct binary wild inputs for the repeated cases.

## 2. Checking the second digit with a line

The last label of $A$ in S6-top is $c^{-1}$ by the tame ratio, so $c\ne1$ already gives the all-24 vector. I give a determination of $a$ independent of the sizes of the conductor groups. It also checks which of the binary groups occurs in §1.

Take a line $\chi_d$ over $E$ of break one with first digit $\Psi(dx)$, $d\in k^\times$, trivial on the prime and residue units. For this calculation first twist $A$ to have determinant one. This takes only a tame twist since fourth power is invertible on residue characters. By the rank-four identity with a line and the cut-one calculation of [S6p-upper-matrix §1](S6p-upper-matrix.md) in degree four,
$$
 \left(\frac{W_E(A\chi_d)}{W_E(\chi_d)^4}\right)^2
    =\theta(1+tB/[d])^{-2}=\Psi(a d).                             \tag{1}
$$
Indeed the reverse and monic factors are signs, the scalar factor is trivial, and $t^2\operatorname{tr}(B^3)$ has residue $c^3a=a$. Here $d^{-2}=d$. The integral justification in degree four is identical since the last-column bounds there hold already for $1\le j\le4$.

Now let $A$ be monomial, induced by $\beta$ on a quartic with prime $q$ satisfying $q^4=t(1+[j]q)$, and let $\Psi(hx)$ be its second unit digit. In either characteristic one can use this form. The transferred four-line system has different exponent four. Scale any prime to make the leading constant one. The derivative valuation forces a nonzero linear digit $j$, and the successive correction in [S5-unit §6](S5-unit.md) works with $[j]$ in place of one. The resulting $j$ is unique since primes so scaled agree modulo the square of the prime ideal and their fourth powers agree through relative digit one. In particular the quartic of the binary monomials has $j=1$. The permutation determinant is tame, possibly unramified with a sign.

Use the trace additive character on this quartic, of conductor ideal $\mathcal O$. The pullback of $\chi_d$ has break three with linearizer $C=[d]/t$ on the second unit group by the norm calculation of S5-unit §6. The line $\beta$ is linearized there by $H=[h/j]q^{-3}$, since the residue of the trace of $q^{-1}$ is $j$. In the two Tate sums with argument $C$ the surviving unit classes modulo the second group are $1$ and $1+H/C$, respectively. The exterior factor together with the permutation contribution is $\det A(C^{-1})$ by strict twisting at $1/3<1/2$. The additive term $\psi_E(\operatorname{Tr} H)$ has square one since the trace is integral, and $\chi_d$ on units has order two. Hence squaring leaves
$$
 \beta(1+H/C)^{-2}=\Psi\left(h(h/(jd))^2\right)=\Psi(jd).
$$
This proves $a=j$ by trace duality.

Here are details that keep the counts valid through transfer. For each of the three choices of $j$ one has the indicated quartic and its twelve wild line choices, four for each $h$. Its normal closure over sufficiently large unramified constants is tame of degree three over the quartic, with regular wild translations as in S5-unit §6. The translates of a line of break two remain distinct on the fifth group of that closure, by the argument of [S6-two §4.2](S6-two.md). In fact a prime there changes by a nonzero second digit and taking the fifth power detects the sixth digit, in either characteristic. Distinct choices with the same $h$ differ by break one, and cannot give a different translate. Distinct top digits have different last labels $j/h$ by the tame formula with $H$. Thus these choices exhaust the twelve simple characters per nonzero $a$ before residue twists, and the remaining towers have $a=0$. The transferred monomials and towers are disjoint by their respective last projective breaks $2/3,3/5$. For $c=1$ the nonbinary $a$ therefore gives the all-22 group, the exchanged choices at $a=0,1$ give the two groups of three, and the fixed choices are exactly the four binary inputs. The latter are assigned by the binary test itself, with the dual in the matrix distance formula. This proves the ordered conductor assertion by S6-top-matrix §§2–3 and S6-two §§3–5, including the fixed assignments used in §1.

## 3. Tests at level one split over the unramified quadratic

For any irreducible test $Y$ of positive level above $3/4$ put $V=Y|_E$. Induction gives
$$
 \frac{W_F(X\otimes Y)}{W_F(Y)^8}
       =\frac{W_E(A\otimes V)}{W_E(V)^4}.                          \tag{2}
$$
Indeed the unramified permutation sign for $Y$ disappears to the fourth power. At level one let $R,E_2,P_3$ denote the binary symmetric functions of the inverse leading digits in S6p-upper-matrix. If $V$ splits into constituents of dimensions at most two, Q applies to each. The inverse digits over $E$ concatenate to the original multiset. This follows from unramified restriction and the level-one description of [S5-unit §9](S5-unit.md), including multiplicities after removing a scalar. For the tests induced from lines the digits are read directly from the line or its conjugates.

In applying the degree-four form of S6p-upper-matrix §1, multiply the forward units **before** evaluating $\theta$. The scalar part acts trivially in product since its valuation is a power of the prime and the product of its leading units is binary. The remaining unit up to increments above $3/4$ is
$$
 1+R tB +E_2 t^2B^2+E_3 t^3B^3
$$
with $E_3$ the third elementary sum. Signs of lifts make no difference at these shifts. Its inverse action is $Q_0^{-R}\Psi(a E_2)$ with $Q_0=\theta(1+tB)$ since the fourth power trace vanishes at the relevant digit. In the reverse trace the contributions are additive in the power sums, giving $\Psi(ca R+a R+cP_3)$ by the quartic coefficient calculation of S6p-upper-matrix §3. Thus (2) equals
$$
 \ell(c)^{-R}\Psi\big(a(R+E_2)+cP_3\big),                           \tag{3}
$$
since $Q_0=\ell(c)\Psi(ca)$. This includes the repeated cases and is the required matrix value.

In the next sections I treat the two cases of level one left by S5-unit §9, a wild irreducible quartic and a totally ramified cubic. The latter argument also treats level $4/3$.

## 4. Quartic with a residual representation

Write $Y=\chi P$ with $\chi$ the binary line of break one and $P$ of rank four and level at most $3/4$, so its determinant is tame. I show that (2) is the fourth power of the answer for $\chi$, thus one, as required by (3). For monomial $A$ this follows directly from [S6p-residual §3](S6p-residual.md) on its quartic. The permutation term can be removed by strict twisting since the jump is $1/3$. Its determinant is unramified, so the comparison with four repetitions cancels this term.

For a tower use $U=E(t^{1/5})$. It suffices to prove the identity on $U$. Indeed the two quotients over $E$ are the corresponding binary quotients by (2), hence have two-power order by [DH 4.2](https://publications.ias.edu/sites/default/files/Number43.pdf#page=20) since $\det X=1$. They are raised to the fifth power upon restriction since the tame permutation determinant is unramified and the exponents in each ratio coincide.

On $U$, $A_U=\operatorname{Ind}_{N/U}\gamma$ with $N/U$ a totally ramified Galois four-group extension of jump three and $\gamma$ of break six. In the tower of S6-two §3 take the plane $\mathbf F_4$ in the translation space $\mathbf F_{16}$. It is isotropic by polarization of the trace of the norm on the plane. Frobenius over $E$ acts by fourth power, trivial on the quotient by the plane since $x^4+x\in\mathbf F_4$. The action on the four weights therefore centralizes the regular translation quotient, so is itself the translation group. The tame fifth root kills the order-five action. These permutation and representation data transfer together also in mixed characteristic. The break of the line is $3+4(15/4-3)=6$.

Write $B=\chi_U$ of break five. On $N$ the pulled-back line has break eleven and $P_N$ has levels at most six. Thus S6p-residual §3 proves the scalar residual identity on $N$. After induction it remains to prove the same comparison over $U$ for the permutation representation of $N/U$ in place of $A_U$.

This is a sum of the four quadratic lines $\delta$, including the trivial one. Use the line calculation of S6p-residual §3 with $n=5$, $m\le3$, $s=15/4$, $C$ the linearizer of $B^{-1}$, and $H_\delta$ linearizing $\delta$ on depth two. Now the first forward term has shift at least four, and the reverse increment has shift at least $10-3-15/4>5/2$, with the same cancellation as there. Terms of order at least three in the forward ratio have shift strictly above three. The second elementary sum can have valuation $-7$, giving exactly one possible extra phase
$$
 \psi_U\left(-H_\delta E_2(S)/C^2\right).
$$
Indeed the increment has shift at least three, and replacing $(C-H_\delta)^2$ by $C^2$ in the denominator changes no residue. The leading coefficients of $H_\delta$ add to zero as $\delta$ runs over the two-dimensional space, by linearity on the third digit. Therefore the product of these phases is one. This proves the permutation comparison and finishes the quartic case.

## 5. Cubic tests over a tame extension

Put $T=E(w)$ with $w^3=t$. The two cubic cases are induced from a line $\beta$ over $F(w)$ of break $n=3,4$ respectively. Use the same letter for its restriction to $T$. Its last digit is binary. By (2) and induction in dimension zero we need
$$
 \frac{W_T(A_T\beta)}{W_T(\beta)^4}.                                \tag{4}
$$
The trace additive character on $T$ has conductor ideal $\mathfrak p_T$. The quartic $A_T$ remains irreducible by Swan nine and sole break $9/4$. Its determinant is tame, trivial on $w$ by the norm and centering. Apply Q over $T$ and take a minimal matrix parameter $S$ of level $9/4$. Write $P_S(Z)=Z^4+\sum b_j Z^{4-j}$. The bounds I use are
$$
 v_T(b_1)\ge-1,\qquad v_T(b_2)\ge-3,\qquad
 v_T(b_3)\ge-6,\qquad v_T(b_4)=-9.                                \tag{5}
$$
For the trace use tame determinant on scalar units of depth two. For $b_2$ the raw bound is $-4$. The digit at $-4$ is intrinsic. Indeed on a period-four chain equality of the strict character at shift five determines the parameter up to shift $-4$. This changes the second coefficient by valuation at least $\lceil(-9-4)/4\rceil=-3$. For two realizations of the same representation, intertwining the strict characters gives an intersection of the corresponding parameter cosets by trace duality, as in [S6-top §2](S6-top.md). A common element recovers the chain up to translation by coprimality. Now $A_T$ is invariant under $w\mapsto[\omega]w$ for a primitive cube root $[\omega]$ in $E$, as is the trace additive character. Q and its characterizing identities imply invariance on the matrix side too. An invariant digit of degree $-4$ must vanish. This proves (5).

For the dual line coefficient $D$ of valuation $-n$, the large unit is $1-S/D$. The scalar factor acts trivially because $D$ has binary leading unit and the determinant is tame and trivial on $w$. The reverse unit is $P_S(D)/D^4$. Its increment has shift at least $n-1>n/2$. At $n=3$ all weak increments are strict. At $n=4$ the last-column difference from the nilpotent reference has shift at least $-1$, so pairs trivially even with shift two. The first slot is strict there, and the reverse translation is strict. Thus the same graph comparison as in S6p-upper-matrix §1 applies, with the $b_1$ trace canceled by the monic phase. In the reverse trace the remaining terms $b_jD^{1-j}$ depend only on the leading digit for $n=3$ and vanish for $n=4$ by (5).

At $n=4$ the forward increment has shift $7/4>9/8$ and its strict trace vanishes since $v_T(\operatorname{tr} S^2)\ge-3$. Thus (4) is one. At $n=3$ replace $D$ by another linearizer $D'$ with the same leading coefficient. The forward ratio has increment of shift at least $7/4$. Its strict trace vanishes. Indeed the first two terms after pairing use $\operatorname{tr} S^2$ and $\operatorname{tr} S^3$ with coefficients of valuations at least four and seven, respectively. The traces have valuations at least $-3,-6$ and higher terms already have positive total shift after pairing. Therefore (4) is unchanged. We may take $\beta$ to be the pullback of the binary line $\chi$ of break one. By tame induction the result is the cube of (2) for $\chi$, since the cubic permutation has trivial determinant. This equals (3) with $R=E_2=P_3=1$ by $\ell(c)^2=\Psi(a)$. This proves both cubic assertions.

Together with [S6p-upper-one §1](S6p-upper-one.md) for the other levels above one, this verifies the upper tests. No step here compares a general rank-four test of **equal** level against the rank-eight entry.

## 6. Direct recovery of the monomial digit

There is a sharper version of (1). With $q,j,h$ as in §2 and $c=h/j$, I get
$$
 \boxed{\ell(z)=\beta(1+[z]q)\quad(z\in k).}                        \tag{6}
$$
In particular the quartic field models on the two sides can differ and still use the same line values on the indicated units. Use actual monomial coefficients over the field at hand. For a length-one transport one can always read off the inducing line there by the four distinct weights of S6-two §4.2. Tame twists and the centering adjustment are trivial on the indicated units.

For $z\ne0$ set $d=c/z$. In the **unsquared** version of (1) the matrix calculation gives
$$
 \theta(1+[z]u/(1+[j]u+u^3))^{-1}
 \Psi\left(c^2j^2/d+j/d^2+c/d^3\right)
   =\ell(z)^{-1}\Psi(cjz^2+c).
$$
Here the quartic coefficients are the individual ones before absolute trace in S6p-upper-matrix §3.1. The change in the unit from $1+[z]u$ has second digit $jz$, giving $\Psi(cj^2z)$ and canceling the first trace term.

On the arithmetic side $H/C=[z]q/(1+[j]q)$. The exterior and permutation terms were removed by normalizing the determinant in §2. The displaced unit contributes $\beta(1+[z]q)^{-1}\Psi(cj^2z)$. The additive factor is $\Psi(c)$ since $\operatorname{Tr}_{K_j/E}(q^{-3})$ reduces to $j^3=1$. Finally the pulled-back $\chi_d$ on this unit contributes $\Psi(c(j+z)^3)$. Indeed $N(1+yq)=1+t([j]y^3-y^4)$, and the denominator at $y=[j]$ has norm one. The last two terms combine with the displacement sign to give $\Psi(cjz^2+c)$ by expanding the cube and using $j^3=z^3=1$. This proves (6), the zero case being automatic.

For a tower the same probes determine $\ell$ effectively without a choice of enumeration of the towers. With $a=0$ and determinant normalized as above, the ratio at $d=c/z$ is $\ell(z)^{-1}\Psi(c)$ for $z\ne0$. The explicit answer $\ell(z)=\Psi(r^2e z)$ for $R_{r,e}$ is derived in [S6p-tower](S6p-tower.md), including the transport of the digits on both kinds of quartics. This identifies the tower coordinates used in the finite table.
