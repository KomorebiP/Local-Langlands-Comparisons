# The 22 induced families at quartic contact

We use the hypotheses of [Seven tests](Six.md), including the local type, conductor, translation and joint flag calculations of Ueda R, §§5–7, 16 and 18, used in [the split calculation](../paper/split.tex) and [the multiplicity argument](../paper/multiplicity.tex). We also use the depth-zero evaluation of R, Proposition 21.5. The earlier integral calculations on which we draw are linked at the respective steps. We identify the split labels directly with the Fourier lines.

**Proposition.** Under these local inputs the 22 induced families at contact admit an injective assignment with the stated centers, twists and ordinary factors through rank four. Together with the 48 families in [Seven tests](Six.md), this gives all 70 families with two unramified self-twists, or 280 centered classes.

## 1. A simultaneous assignment

Write $E/F$ for the unramified quadratic extension, $k=\mathbf F_4$, $\Psi(z)=(-1)^{\operatorname{Tr}z}$ and $N z=z^3$, with absolute residue trace. Use the parameters following (11) of [Seven tests](Six.md). In the Fourier coordinate the quadratic is induced from a line of prime value $-1$, residue character $\xi$, last digit one, second digit $a\in k$ and first-unit function $\Lambda$. Take the split character with
$$
 \ell(x)=\Lambda(x)\Psi(a^2x),\qquad
 \ell(x)\ell(y)=\ell(x+y)\Psi(axy).                              \tag{1}
$$
Indeed $xy(x+y)\in\mathbf F_2$ has zero absolute trace, giving the second identity by multiplication of first units. We retain $\xi$, with the action specified below. Write $W$ for the large standard root and $P_Y$ for the ordinary pair root. Use the quartic lifts of [Seven tests](Six.md) and the parameter of the dual
$$
 D=w^{-3},\qquad w^4=t(1+bw+w^3),\quad
 m=\theta_{Y^\vee}(1+w)=s^{-1},\qquad s^2=(-1)^b .
$$
The ordinary first values $s$ in test order are $1,-1,i,-i$, and $W(Y)^4=m^b$. We take $W(Y)=1$ if $b=0$.

For binary $a$, choose a binary quartic $U$ with first-unit value $s_0$ and bit $a$. There is a unique $e\in k$ with
$$
 \ell(x)=s_0^{\operatorname{Tr}x}(-1)^{aNx}\Psi(ex).              \tag{2}
$$
The first two factors are the value on the norm of the first unit, so their quotient into $\ell$ is additive. Reversing $s_0$ adds one to $e$. If $e$ is binary, choose $s_0$ to make $e=0$. Then $\ell$ is fixed and irreducibility requires $\xi$ nontrivial, up to conjugacy. Take the repeated type of $U$ with the finite cuspidal of $\mathrm{GL}_2(\mathbf F_2)$. This gives four families. For nonbinary $e$ use the full field construction of §3. There are two choices of $a$, one conjugate pair of nonfixed $\ell$ for each, and three residue characters, giving six families. Finally for nonbinary $a$, choose one conjugate. Each of the four first-unit choices gives three residue twists in §4, giving twelve families.

Put
$$
 M(x)=\ell(x)\Psi(a^2x)\,m^{\operatorname{Tr}x}(-1)^{bNx},
 \qquad A=a+b .
$$
This is the first-unit value of the twisted Fourier line by (1) and the norm formula of [Seven tests](Six.md). When $a=b$ write
$\ell(x)=m^{\operatorname{Tr}x}(-1)^{bNx}\Psi(dx)$.
Then $M(x)=\Psi(dx)$ since $m^2=(-1)^b$. Define $j=0,2,4$ according as $A=d=0$, $A=0$ and $d\ne0$, or $A\ne0$, respectively. In the last case $d$ is unnecessary. The target has pair Swan $18+j$ and
$$
 \frac{P_Y}{W^{(6-j)/2}W(Y)^{6-j}}=
 \begin{cases}
 -1 & A=d=0,\\
 \xi(d)^{-1} & A=0,\ d\ne0,\\
 -\xi(A)^{-1}\,\dfrac12\displaystyle\sum_{x\in k}M(x)^{-1}
                       & A\ne0 .
 \end{cases}                                                     \tag{3}
$$
This is (10) of [Seven tests](Six.md). For opposite binary bits the last expression is $(s_0m(-1)^a)^{-1}$ on the repeated type and $-1$ for nonbinary $e$. Indeed $M(x)=(s_0m(-1)^a)^{\operatorname{Tr}x}(-1)^{Nx}\Psi(ex)$. For $e=0$ the binary terms cancel, and for nonbinary $e$ the nonbinary terms cancel.

### Standard and unequal-level checks

Use quarter steps for matrix degrees. Over $E$ take the reference parameter $H=v^{-3}$ with $v^4=t(1+[a]v+v^3)$ using multiplicative lifts. On first units take $\ell$, on second units $\Psi(ax)$ and on third units the trivial character, by strict trace. In the repeated case use the determinant on the two copies. The strict Godement–Jacquet calculation of [Seven tests](Six.md) gives $W^4=\ell(a)^{-1}$ since $t^{-3}H^{-4}=(1+[a]v+v^3)^3$. This works also in §3 for $B=H+\Delta$ of difference degree $-1$. The strict characters agree on the second group, so the same test function has dual support $H(1+\mathfrak P^2)$ and $H^{-1}$ acts on the strict eigenspace by the standard phase up to the trace sign. Read its fourth power by (2) and the perturbation character.

The line and the cubic of first value $v_*\in\{i,-i\}$ have normalized quotients
$$
 U_1=\ell(1)^{-1}\Psi(a),\qquad
 q_{v_*}=\ell(1)^{-1}(-1)^{1+[a\ne0]}v_*^{-\operatorname{Tr}a}.       \tag{4}
$$
Indeed the logarithmic coefficients for the line are $\operatorname{Tr}a,\operatorname{Tr}a,0$ and $\theta(1+tH)=\ell(1)\Psi(a)$. For the cubic the small digits are $\operatorname{Tr}a,1+[a\ne0]$ and the large unit $1+t^{-2}H^{-3}$ has first two digits $1,0$. These are the Newton computations of [Seven tests](Six.md) at $c=1$. Replacing $H$ by $B$ in the line changes the strict value by $\psi(\operatorname{tr}(tH\Delta))$. The coefficient $t a_2$ of the ground polynomial changes by the same sign by first variation. For the cubic only $e_2$ changes, by $\overline{\operatorname{tr}(t^{-2}H^{-3}\Delta)}$. The large unit changes by the same strict sign since the three first variations of $H^{-3}$ give the same trace. Each replacement gains two degrees, so the quadratic corrections vanish. See [the representative check](../companion/supplement/S6p-lower-matrix.md) §4.

Arithmetically $W^4=\Lambda(a)^{-1}=\ell(a)^{-1}$, $U_1=\Lambda(1)^{-1}$, and the cubic quotient is
$\Lambda(a)\Lambda(a+1)^{-1}(-v_*)^{-\operatorname{Tr}a}(-1)^{[a\ne1]}$ by the line sum at $c=1$. Equation (1) gives (4). It remains to prove (3).

## 2. Four repeated families

We use the split argument of [S6q-repeated](../companion/supplement/S6q-repeated.md) §§2–4,6 in the required normalization. For centered $U$ with field $K$ let $r(y)$ be the simultaneous action of $yI_2$ in the repeated type divided by the square of its action in $U$. This is unramified on $K^\times$. The index is odd, so the full Heisenberg quotient is trivial, the principal characters multiply on the two diagonal blocks, and the finite cuspidal is trivial on scalar units. Write $\alpha=r(\pi_K)$. Centering gives $\alpha^4=1$ and the strict standard calculation gives
$$
                       W=W(U)^2\alpha^3.                           \tag{5}
$$
The trace phases cancel in the ratio. If $A=d=0$ the dual test has the same one-copy character. Use the same-orbit split calculation of R, Theorem 16.2 and Lemma 16.6. The remaining pair is the depth-zero cuspidal with prime value $\alpha$ against the trivial line over $K$. At conductor ideal $\mathfrak p_K$ its phase is $-1$ by R, Proposition 21.5, since the normalized nontrivial cubic residue sum is one and quadratic induction gives the negative sign. The last coefficient on the powers basis of $H$ has conductor ideal $\mathfrak p_K^{-8}$, since $H^3$ has valuation $-9$ and the powers have distinct valuations modulo four. Scaling has valuation nine. Thus $P_Y=-\alpha^9$ and $P_Y/W^3=-W(Y)^6$, as required.

For disjoint tests replace the repeated row by $U\boxplus U\nu_\alpha$ with $\nu_\alpha(t)=\alpha$. This uses only the split comparison of simultaneous translations in [the multiplicity proof](../paper/multiplicity.tex), applied to the same quartic endo-class on the two presentations. The small-cut Whittaker line of the finite cuspidal and the parabolic section have identical diagonal actions. For every $y\in K^\times$ the product gains $\alpha^{v_K(y)}$, exactly $r(y)$, and the modulus is one. Thus R, Proposition 18.18 gives the same factors against the disjoint test. In particular
$$
              P_Y=W(U\times Y)^2\alpha^{(18+j)/2}.                  \tag{6}
$$
For clarity, the quartic parameter has degree and ramification index four and is minimal at index three. The normalized conductor function up to its first cut has slope $1/4$ and terminal value $3/4$. On a common chain the top invertible symbol agrees for all four quartics. Conjugation by a degree-one increment changes the four next coefficients by cyclic differencing, so their sum is invariant and is the bit of the displayed field model. Equality of these bits aligns the second symbols. The two choices at fixed bit then differ on the first unit, so the full characters disagree while the strict characters coincide. The separation distances are $1/4$ for matching bit and different first character and $1/2$ for opposite bits. In the one-copy pair the Swans are ten and eleven respectively, by the quartic conductor function $9/16+x/4$ at distance $x$, as in [S6-top-matrix](../companion/supplement/S6-top-matrix.md) §1. The same-orbit pair above has Swan eighteen by the scaled depth-zero calculation.

Here are the three needed split squares. For two real-endpoint quartics with different first characters the square is one by self-duality and the functional equation. The dual preserves each first value and the standard root one fixes the centered lift uniquely.

For the same nonreal quartic in both ordinary slots the square is $-1$. Use the two aligned polynomials
$$
 P_B(Z)=Z^4-Z^3-t^{-2}Z-t^{-3},\qquad
 P_D(Z)=P_B(Z)-t^{-1}Z^2 .
$$
They are minimal of index three and have bit one. Put $x=tB,x'=tD$. Let $\lambda,\lambda'$ be their prime actions. Strict standard evaluation gives $W(U)=-\lambda^{-1}$ and $W(U^\vee)=-(\lambda')^{-1}$. The first-unit characters on $1+x,1+x'$ both have value $s_0$ by the defining equations and the minus sign of the second digit in the latter equation. On the common argument $1+x$ their values differ by a sign. Indeed $\Delta=D-B=t^{-1}e_2\otimes\ell_3$, where $\ell_3$ extracts the last coefficient, and $\operatorname{tr}(Dt\Delta)=1$. Thus on the full positive group the ratio is $\psi(\operatorname{tr}(\Delta v))$ at $1+v$. This holds on the generator just checked and on the second group by strict trace. At contact $1/4$ the rectangle is strict and this ratio cancels the graph. The two translations are $-t^{-3}x^2,t^{-3}(x')^2$. Hence the root is $\lambda^{-2}(\lambda')^2=W(U)^4$, whose square is $-1$.

For a nonreal quartic $C$ of first value $p$ and a real quartic $R$ of first value $r_0$, the square is $r_0W(C)^{-2}$. Use their usual parameters $B,D$, with the second for the dual of $R$. At contact $1/2$ the weak columns modulo the strict ones are $0,tD$. Write $J=B-D$. The rank-one last column gives
$\overline{t^2\operatorname{tr}(D^2J)}=1$ and $\overline{t\operatorname{tr}(J^2)}=0$. In the reverse integral the linear strict terms cancel the graph and the remaining variation on a strict increment has degree at least $-2+2+1>0$. The second summand is $\gamma=-p^{-1}r_0$. Indeed replacing $1+tD$ by $1+tB$ in the first character cancels the linear graph trace and leaves the first displayed trace as the sign. The inverse phase of $1+\gamma$ has square $-\gamma$. In the two translations, after removing $t^{-3}$ the first is a field prime times a unit with first digit zero, and the second a field prime times a unit. This follows by substituting the two quartic polynomials, as in [S6q-cross](../companion/supplement/S6q-cross.md) §2. If the prime actions are $l,l'$, then $l^4=p$, $(l')^4=1$, $l^6=W(C)^2$, $(l')^6=1$. Thus $l^{-2}(l')^2(-\gamma)=r_0W(C)^{-2}$. This also gives the reversed pair by symmetry. For the same bit with $d=1$ the quotient in (3) is the square just computed divided by $W(U)^4 W(Y)^4$, giving one for either bit. With opposite bits it is the mixed square divided by $W(U)^2 W(Y)^2$, giving $(s_0m(-1)^a)^{-1}$. This proves (3) for all four repeated rows.

## 3. Six nonfixed characters with binary second digit

Use the quartic $H$ of §1 with bit $a$, the last coefficient $\ell_3$ on its four powers, and $e_2=H^2$. For $e$ in (2) put
$$
 B=H-t^{-1}[e]e_2\otimes\ell_3,\qquad
 F_1(X)=(Z+t^{-1}[e]X^2)(Z+t^{-1}[e^2]X^2),\qquad Z=P_H(X).
$$
The block displacement has degree $-10$ and the rescaled relation $T^2+T+1$ gives a full degree-eight field of critical depth $1/4$ by R, Proposition 6.8. The graded coefficients also show this directly since the four powers have distinct degrees modulo four and the displacement supplies the missing residue basis. The two odd indices three and one leave no Heisenberg quotient. On the positive group, with field symbols of degree one and all increments of degree at least two, take the transferred two-copy character of $U$ times $\psi(\operatorname{tr}((B-H)v))$ on $1+v$ as in R, Lemma 6.9. This gives (2) because pairing with $[x]tH$ gives $\Psi(ex)$. The residue acts by $\xi$. To see explicitly the common domain of the characters, let $K=F[H]$ and $\mathfrak P$ be the chain radical. The group is
$1+(\mathfrak p_K\operatorname{End}_{\mathcal O_K}(\mathcal O_{KE})+\mathfrak P^2)$.
Products of positive increments paired with $B-H$ have positive degree, so the extra trace defines a character. The degree-one symbols over $K$ are constant residue matrices times $tH$. Their pairing with $B-H$ uses the trace of multiplication by $e$ times the residue matrix. This proves the stated change under $e\mapsto e+1$ on the whole group.

When $a=b$ one may start with the dual of the test in place of $U$ and use $d$ instead of $e$. Indeed changing the binary first value by its sign changes the transfer on the degree-one matrix symbol by the absolute sign of its matrix trace, exactly the change of the perturbation when adding one to $e$. The strict action and the action of the common residue lifts are fixed. Thus this change retains the family, including the residue extension. The standard root then selects the centered lift.

At this cut the two blocks $f_0+Z f_1$ are identified with
$f_0(H)-t^{-1}[d]H^2 f_1(H)$, writing $H$ now for the common parameter. Actual evaluation replaces $H^2$ by $B^2$, a relative change of degree at least two. Conjugation by this change preserves the character and the aligned trace on the positive group since $[v,B]$ has degree at least $-1$ there. The graded relations are coprime and the half cut $1/8$ is strict. In the reverse integral the projection is onto the first block. Thus the old diagonal actions cancel and the perturbation trace cancels the graph. The translations are $-t^{-1}[d]B^2$ and $t^{-2}H^4$ by substitution. Taking inverse first and direct second actions gives $P_Y/W^2=W(Y)^4\xi(d)^{-1}$. This gives $j=2$ in (3). See [S6q-last](../companion/supplement/S6q-last.md) §§2–3 for the full powers coordinate change.

For $a\ne b$ compare with the repeated type of $U$, taking the same ordered basis $f_0+Zf_1$ for $F_1$ and $F_0=Z^2$. Use the two cuts $1/4,1/2$ with respective second-block offsets $-10,-11$. At $1/2$ the displacement of the test is nonzero and the large initial relation is the square of the block variable in both cases. This gives $j=4$. The last-column difference $\Delta'$ of the two companions has degree at least $-1$ at both cuts, by the formula
$$
             -t^{-1}\operatorname{Tr}_{E/F}([e])X^2 Z-t^{-2}X^4 .
$$
At $1/4$ the weak group is strict and the two projected characters have ratio $\psi(\operatorname{tr}(\Delta'(g-1)))$ including the common companion carry. At the later cut take $g=1+vL'$ with $L'$ the common reduction modulo $P_D$. Factor $g=u h$ by upper-block elimination. The upper shear has the common Whittaker value. The diagonal and lower entries of $h$ stay weak back to $1/4$ by the offset change, so R (7.4) reads their ratio on the earlier character. The last column of $\Delta'$ kills the upper shear in this trace. Thus the ratio is $\psi(\operatorname{tr}(\Delta'vL'))$, cancelling the graph change pointwise. This is the projector comparison of [S6q-opposite](../companion/supplement/S6q-opposite.md) §§1–2. No claim about a trivial weak quotient at the later cut is needed.

The forward units after extracting the field factor $t^{-2}H'$ are
$1+[z]tH'+(tH')^2$ through degree two with $(H',z)=(H,1),(B,1+e)$ respectively. This follows by subtracting the two quartic polynomials, and the third field digit has trivial action. The first value is $s_0^2$. The second is $s_0$ since replacing $tH$ by $tB$ gives $\Psi(ez)$ and the perturbation on the original unit gives that same sign. The remaining norm evaluation is $s_0^{-1}(-1)^a=s_0$. Thus the inverse forward quotient after dividing by the respective standard roots is $s_0$. The reverse units are the square of $1+tD+(tD)^2$ and the norm of $1+[1+e]tD+(tD)^2$. Their actions are $(-1)^b,m$, hence the direct quotient is $m^{-1}$. Multiplying the repeated value of (3) by $s_0/m$ gives $-1$, as required.

## 4. Twelve nonbinary second digits

Here $a\in k\setminus\mathbf F_2$ and $B=H$ in §1. We spell out the residue action in [S6q-nonbinary](../companion/supplement/S6q-nonbinary.md) since treating all residue lifts as scalars would lose the phase. Put $Z_0=A^2$, with $A=a+b$. In the common powers basis of the quartics take $B$ over $E$ and two copies of $D$ over $F$. The difference $J=B-D$ has only a last column and degree $-2$. In the basis $1,[A]$ write
$$
 A=\begin{pmatrix}0&1\\1&1\end{pmatrix},\qquad Z_0=I+A,\qquad p=tD .
$$
For a constant two-by-two matrix $N_0$ put
$$
 \begin{aligned}
 d(N_0)&=\overline{\operatorname{tr}_F(tDJN_0)}
            =\operatorname{tr}_2(Z_0N_0),\\
 q(N_0)&=\overline{\operatorname{tr}_F(t^2D^2JN_0)}
            =\operatorname{tr}_2(AN_0).
 \end{aligned}
$$
The letter $d$ here denotes a linear form. These identities read the second and third scaled coefficient differences $a^2+b,a+b$ in the last column. Also $\overline{t\operatorname{tr}_F(J^2N_0)}=0$ by the integral trace of the rank-one column over $E$. The first three coefficient residues of the quartic polynomial, at scalings $1,t,t^2$, are $1+a^3,a^2,a$, respectively, from the Newton identities for the reciprocal prime. The graded displacement $P_b(B)$, where $P_b=P_D$, has degree $-11$ and symbol $A t^{-2}D$. Thus the full degree-eight perturbation has critical depth $1/2$ by R, Proposition 6.14, with two conjugate displacement digits and a disjoint zero digit for the test. The conductor formula gives $j=4$. The field principal units and the second group carry the character specified in §1. They agree on the intersection by the strict trace calculation and field units centralize $B$ and normalize the strict lattice. Thus the prescribed simple character extends across their product, as in [S6q-nonbinary §1](../companion/supplement/S6q-nonbinary.md). The two powers blocks are split by $1,[A]$ on grades. Reduction modulo $P_b$ has leading projection $L_0=(1,0)$ and differs from it by degree at least one.

### The marked coefficient

The minimal predecessor and the cut at $1/2$ give weak increments $pN_0$ modulo the strict group of degree at least two. The corresponding column quotient is the set of two-entry binary columns. These are the lattices of R, §§7.1–7.3 for a common quartic with index three and displacement index two. The strict character on the large side is the trace against $B$. Its commutator form is
$\operatorname{tr}_2(A[N_0,N_1])$.
Indeed the degree-two commutator paired with $D$ has zero matrix trace and the degree-three terms pair trivially since $\overline{t^3\operatorname{tr}_4(D^4)}=0$. The radical is the field $k$ acting by multiplication. Its field units give exactly the extension $\ell$ of the strict character. The Heisenberg quotient has order four, so its representation has dimension two. Residue multiplication of order three cycles the three nonzero classes. Its implementing matrix is nonscalar. There is exactly one implementation $C$ of determinant one and order three, with trace $-1$. Take the residue operator at $[A]$ to be $\xi(A)C$, using the **same** determinant-one implementation of the residue group for both $b$. This gives all three possible twists.

Write $\mathcal T$ for the action and $E_0=E_{12}$. Set
$$
 K_0=(-1)^{d(E_0)}\mathcal T(1+pE_0),\qquad K_i=C^iK_0C^{-i}\quad(i=1,2).
$$
The upper shear sends the second block into the first and kills the first as an increment. Its Whittaker sign is $(-1)^{d(E_0)}$ by the last coefficient in the first block. Thus the marked row has eigenvalue one for $K_0$. Choose the corresponding positive eigenvector with row value one. Normalized coefficients are traces against $(1+K_0)/2$. The three involutions anticommute in pairs by the displayed commutator form.

For the sign, the residue matrices $E_i=A^iE_0A^{-i}$ have sum $I$ and $\sum_{i<j}E_iE_j=A$. The product of the three shears differs from $1+tB$ by
$-tJ+p^2 A+p^3E_0E_1E_2$ through degree three. In the strict quotient the degree-two difference must also be multiplied by $-p$. Pairing with $B$ gives
$d(I)+b\operatorname{tr}_2(A)+q(A)+q(I)=d(I)+b$.
The three prefactors cancel $d(I)$ since $d(I)=d(E_0)$. The field action on $1+tB$ is $-\ell(1)$. Thus
$K_0K_1K_2=(-1)^{b+1}\ell(1)$.
The matrix $C^{-1}K_0$ is nonscalar since $C$ permutes the three involutions while $K_0$ fixes itself by conjugation. It has determinant $-1$ and cube $K_2K_1K_0$. For trace $z$ the cube is $(z^2+1)C^{-1}K_0+zI$ by Cayley–Hamilton. Hence its trace in degree one equals the scalar of the cube. The marked coefficient of $C^{-1}$ is consequently
$$
                      \frac{-1+(-1)^b\ell(1)}2.                   \tag{7}
$$

### The reverse sum and translations

In R (7.13) the strict changes of the reverse column cancel against the graph trace. More precisely, after the linear cancellation the only terms of degree zero pair a degree-one column and a strict degree-two increment with the common leading multiplication. They cancel by cyclicity since the column symbol commutes with that multiplication. For the same reason replacing $L'$ by $L_0$ is valid. The linear correction cancels the graph and the next terms are traces of $DvL_0v(L'-L_0)$ and $DL_0v(L'-L_0)v$ with opposite signs. Thus only $v=px$ for binary columns $x$ remain. With $N_0=xL_0$, anticommutation forces the marked coefficient to vanish unless $\operatorname{tr}_2(A[E_0,N_0])=x_1+x_2=0$. The zero column gives one. The other has $N_0=Z_0+E_0$.

Compare $1+pN_0$ with $(1+[Z_0]tB)(1+pE_0)$. Through degree three the latter differs by $[Z_0]\,(tJ+p^2E_0+tJpE_0)$. In the quotient add the first two terms times $-pN_0$. The trace residue is
$$
 d(Z_0)+q(N_0Z_0)+b\operatorname{tr}_2(Z_0E_0)+q(Z_0E_0)+q(E_0Z_0)
       =d(Z_0)+1+b .
$$
The graph and shear add $d(Z_0)$. Including the field and dual actions leaves the reverse sum $1+\gamma$ with
$$
 \gamma=(-1)^{1+b}m\ell(Z_0)\Psi(a^2Z_0),\qquad \gamma^2=-1 .
$$
These degree computations hold also in mixed characteristic because corrections to residue lifts cost four degrees.

The scaled polynomial translations $t^2P_b(B)/([A]B)$ and $t^2P_a(D)/([A]D)$ are both
$1+[A]tH'+[(1+b)/A]\,(tH')^2$ through degree two, at $H'=B,D$ respectively, where $P_a$ is the quartic polynomial over $E$. Indeed the constant terms cancel and the three scaled coefficient differences reduce to $1+b,A^2,A$. The norm of the second unit is $1+w$ through degree two. The forward unit character is $\ell(A)\Psi(a^2A+a(1+b)/A)$. The inverse $B$ action is $W$ by strict evaluation and the zero residue trace. The direct dual action after taking the norm gives $mW(Y)^2$. In the joint flag formulas the frame signs are trivial by even ranks and integral traces, and the remaining modulus and volume factors are positive. Combining (7) with the reverse sum, whose modulus is $\sqrt2$, gives
$$
 \frac{P_Y}{W W(Y)^2}
   =\xi(A)^{-1}\ell(A)^{-1}\Psi(a^2 A+a(1+b)/A)\,m
       \frac{-1+(-1)^b\ell(1)}{1+\gamma}.                          \tag{8}
$$

For an explicit comparison put $L=\ell(1)$ and $Q=\ell(a)$. By (1), $L^2=-1$, $Q^2=1$ and $\ell(a^2)=-LQ$. When $b=0$, (8) divided by $\xi(A)^{-1}$ gives $-1$ if $mQ=1$ and $-L$ otherwise. When $b=1$ it gives $L$ if $L=sQ$ and $-1$ otherwise. These are precisely the last values in (3). Indeed the four terms of $M$ at $0,1,a,a^2$ are
$$
             1,\quad(-1)^{b+1}L,\quad(-1)^b mQ,\quad(-1)^b LmQ .
$$
Taking minus one half the sum of their inverses gives the same two cases. This also checks the residue twist, which cannot be read from the earlier line and cubic comparisons.

## 5. Assembly and scope

The positive groups and the specified residue extensions fix the inertial types. In each case the four centered extensions are obtained by varying the unramified value on the simultaneous field prime, whose ground determinant has valuation two. In the repeated case this is the parameter $\alpha$ of (5). The unramified sign is trivial on the inducing group, and every unramified stabilizer has order dividing both eight and six by the center and the standard shift exponent. Thus $W$ distinguishes the four lifts, and equality of its fourth power allows matching by $W$. Formula (3) then gives the actual quartic roots simultaneously. As an arithmetic check, the 88 entries split into four closest tests, sixteen with equal bit and different first character, twenty opposite binary tests and forty-eight tests of the nonbinary types. We verified (1)–(4) and (8) on the corresponding residue choices by exact root exponents and Gaussian integer sums. The 22 distinct records are checked directly by [the Gaussian sum calculation](six/drop.py). They are disjoint from the 48 full-Swan families by any quartic conductor. Their stabilizers also separate them from torsion-one families. Extend by unramified twists and apply the seven-test proposition.

This removes the separate assumption of a comparison map for these 22 families under the cited local calculations. The argument uses the local integral and type statements as inputs and the Fourier identities proved in [Seven tests](Six.md). It does not use a quartic-by-quartic correspondence. In particular the four repeated cases use only the split squares just evaluated and the depth-zero factor. The claims in this note are mathematical deductions, outside the scope of the Lean verification.

