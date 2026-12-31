# Upper tests on the torsion-one rows at Swan six

Arithmetic argument for review · 30 December 2026

Let $F$ have residue field $\mathbf F_2$ in either characteristic. Use the prime $t$, additive character of conductor ideal $\mathfrak p$ and trace pullbacks of the preceding notes. Let $X$ be a rank-eight centered row of break $3/4$. For an irreducible test $Y$ of rank $m\le4$ and level $y>3/4$, I calculate
$$
 U(X,Y)=W(X\otimes Y)/W(Y)^8 .
$$
Unramified shifts of $Y$ do not affect this quotient. At all levels here its order is a power of two by [Deligne–Henniart 4.2](https://publications.ias.edu/sites/default/files/Number43.pdf#page=20), abbreviated DH. All arguments can use finite-image lifts.

## 1. Levels $y>1$ except $4/3$, for both torsions

I prove $U(X,Y)=1$ here for **both** torsion-one and torsion-two rows. At $y>3/2$ use strict DH. At $y=3/2$ the proof of [S5-Hc §5](S5-Hc.md) applies with the following detail. The possible ranks are two and four. Split first by unramified induction into a test irreducible on inertia. Its wild action is irreducible since the tame orbit order is odd and its rank a power of two. Thus its last group acts by scalars. In central Brauer induction all line fields have permutation breaks below $3/2$ and none can be tame since $3/2$ has even denominator. The strict doubling inequality of that proof and determinant one settle this case. Besides $4/3$ this leaves only $5/4$ by integrality.

### 1.1. An integral boundary calculation

Here is a line calculation I use at $5/4$. Over an auxiliary field let $\gamma$ be a line of break $2a$ for an integer $a>0$, and let $V$ have dimension divisible by four and break $a$ with scalar last action. I claim
$$
 W(V\gamma)/W(\gamma)^{\dim V}=\det V(C^{-1})
$$
for any Tate argument $C$ linearizing $\gamma$ on depth $a+1$. Indeed choose a line $\delta$ of break $a$ agreeing with the last scalar of $V$. Existence follows by the invariant-character bound of [Second-layer §1](Second-layer.md) since the nontrivial line digits exhaust it by reciprocity. Apply strict twisting to $V\delta^{-1}$ against $\gamma\delta$. It remains to check
$$
 \left(\frac{W(\gamma\delta)}{\delta(C^{-1})W(\gamma)}\right)^4=1.
$$
With argument $C$, averaging on depth $a+1$ leaves the units $1+z$ of depth $a$, modulo depth $a+1$. Their summand $f(z)=\gamma(1+z)^{-1}\psi(Cz)$ after removing a common constant is a quadratic function with polar sign $\psi(Czz')$, by multiplication of two such units. This sign gives a perfect pairing on the residue digit. Twisting by $\delta$ translates this finite sum by one digit and multiplies it by the inverse of the corresponding $f$-value. All those values have fourth power one by the polar identity in the elementary abelian digit. This proves the claim.

I also use the formula when $V$ is unramified quadratic induction of a rank-four entry with scalar last action. Over the unramified quadratic the same $C$ linearizes the pulled $\gamma$, by the norm expansion. Induce the formula back in dimension zero, comparing the inducing entry with four trivial lines. The unramified permutation determinant occurs to the fourth power and disappears. Thus the result is again $\det V(C^{-1})$. If the auxiliary field already contains the unramified quadratic, apply the formula to each of the two summands. The rank-eight rows in this note have precisely the required scalar property on their inertia constituents by [S6-top §3](S6-top.md). This property persists at a transformed last group when the permutation jumps of the intervening extensions all precede the last group.

### 1.2. Reduction of the rank-four test

The test at $5/4$ has rank four, irreducible on wild inertia by coprimality. If it admits induction from a rank-two entry over a quadratic field, the latter extension is ramified with break one. Indeed wild inertia permutes the two blocks transitively and the permutation is trivial at $5/4$ by scalarity. The two breaks on restriction and induction become at most $3/4$ for $X$ and exactly $3/2$ for the inducing test. Thus the previously proved endpoint applies over this field. In using a strict inequality here or below, a restriction may have several smaller breaks. They present no problem since the determinant is one.

If the test is induced from a quartic line field with no two-block system, the permutation group is primitive of degree four, hence $A_4$ or $S_4$. Its normal transitive wild subgroup is the regular four-group. There is a single jump $j/3$ with $j=1,2,3$ by integrality on the augmentation and scalarity at $5/4$. The inducing line has break $5-j$ and the restriction of $X$ has largest break bounded by $3-j$ for $j=1,2$ and by $3/4$ for $j=3$. At $j=1$ use §1.1 at $a=2$, and otherwise use strict comparison.

It remains to get a line model for the primitive case. Write $G$ for the finite wild image on the test. Any noncentral characteristic abelian subgroup gives a system of two blocks or four lines by its weights. In the remaining case the group argument of [S4-wild §6](S4-wild.md), up to the construction of the commutator pairing, gives
$$
 G/Z(G)\simeq\mathbf F_2^4,\qquad G'=\{1,-1\}
$$
with perfect alternating commutator form. Indeed the penultimate lower central subgroup would be abelian noncentral in class at least three. In class two, vanishing of the irreducible trace off the center gives projective order sixteen. Perfection bounds the exponent by four, and the subgroup generated by squares is abelian, hence central.

The odd cyclic tame action on this symplectic space has order $e=1,3$ or $5$, allowing fixed vectors here. This follows by decomposing the four-dimensional space into binary irreducibles and pairing inverse eigenvalues. Odd automorphisms acting trivially there and on the scalar center are trivial. Pass to the tame extension by $t^{1/e}$, then an unramified extension of odd degree killing the odd part of the order of Frobenius in the finite projective image. Call the resulting field $T$. The original quotient is raised to $[T:F]$ since in each tame step the permutation determinant is unramified and the exponents on both sides agree. This suffices by two-power descent.

Over $T$ the projective image is a two-group. The actual finite image is the product of a Sylow two-subgroup with central odd scalars. Its faithful representation is monomial by the finite two-group induction theorem, or recursively by taking a noncentral abelian normal subgroup using the second center, and inducing a weight space from its stabilizer. Thus there is a line field of degree four over $T$, totally ramified by transitivity of wild inertia on the four lines. It is a tower of two ramified quadratics since the scalar subgroup fixes the lines. In the second-center construction the process terminates at a line since a faithful irreducible of an abelian group has degree one. Every permutation jump is below the last break of the test.

### 1.3. The possible jumps

For a quadratic of break $j$ put $f_j(s)=s+\max(0,s-j)$. At a step not past the permutation jump use this as an upper bound on the restricted break. If $e=1$ the first quadratic has jump one and §1.2 applies. If $e=3$ start with $(9/4,15/4)$ for the row and test. The first jump is one or three by the quadratic break bound in residue characteristic two. A ramified quadratic jump below twice the absolute ramification index is odd, by squaring units and using the nonzero last digit. At jump three the pair becomes $(9/4,9/2)$ and the second wild step makes the doubling inequality strict. At jump one the pair becomes $(7/2,13/2)$. The second jump is one, three or five, giving respectively $(6,12),(4,10),(7/2,8)$. Use §1.1 for the equality and strict comparison for the rest.

At $e=5$ the projective tame action is irreducible, so the elementary projective wild quotient over $T$ has one positive jump $j$, an odd integer below $25/4$ by the same quadratic rule over unramified constants. The quartic line field has this one permutation jump, so its line has break $25-3j$. For $j=3,5$ the row has break at most $15-3j$ when $j<15/4$ and at most $15/4$ otherwise. This is strictly less than half the line break.

Finally $j=1$ is impossible. On the scalar center of $G$ the square character is trivial on $G'$, so extends to a character of $G$. Among its extensions one is tame-complement invariant by odd-order averaging, and is unique because the projective dual has no fixed vector. This character is Weil invariant by conjugacy of complements and uniqueness. It extends to inertia by giving the odd complement value one, and then to the Weil group by Frobenius invariance. Its break over $F$ is at most one by integrality. On the quartic line field its break is therefore at most zero or exactly $1+4(5-1)=17$, according as the character was tame or wild. Yet the square of the inducing line differs on inertia from this character only by a projective character of break at most one. That square has break eleven by squaring principal units at break twenty-two, since the absolute ramification index on the line field is at least twenty in mixed characteristic. This contradiction finishes the endpoint proof.

## 2. Tests and notation for the remaining levels

From here on $X$ has torsion one. Use the centered families of [S6-wild](S6-wild.md) with the notation of [S6-one-standard](S6-one-standard.md). At $4/3$ the result is $U=1$. For level one put $R,E_2$ equal to the first and second elementary symmetric functions in the inverse leading digits of the test. Here are concrete descriptions of all tests needed, as in [S5-unit §9](S5-unit.md).

* Let $T/F$ be unramified of degree $f$ with residue field $k$ and $\xi$ a line on $T$ of break one and first coefficient $d\in k^\times$ in the absolute sign pairing. Induce $\xi$ to $F$. Set $x=d^{-1}$. The inverse digits are $x,x^2,\dots,x^{2^{f-1}}$.
* Let $T=F(w)$ with $w^3=t$ and $\xi$ a line of break $k_0=3$ or $4$. Induce $\xi$ to $F$. For $k_0=3$ the three inverse digits are all one, so $R=E_2=1$. The case $k_0=4$ accounts for every test at $4/3$, by transitivity on its three distinct wild lines and the uniqueness of the binary totally ramified tame cubic.
* For the residual case over unramified $T$, use $\xi S$ in place of $\xi$ with $S$ irreducible of rank $r=2,4$ and level at most $3/4$, and $fr\le4$. Each inverse digit occurs $r$ times. In particular $R=0$, and $E_2$ is the trace of $x^2$ for $r=2$ and zero for $r=4$.

These level-one descriptions use the top scalar and the inertia decomposition. A tame twist of the test can be discarded in computing $U$, also before unramified induction. Indeed over $T$ the quotient before and after the twist has two-power order by DH 4.2 while the change has odd order for a residue twist by DH 4.6. Unramified shifts cancel. When dealing with a bare $\xi$ over unramified $T$ I can therefore take it quadratic. I use the same freedom for $\xi S$.

For the first two test types put $e=e(T/F)$, so $(e,k_0)$ is $(1,1),(3,3)$ or $(3,4)$. In the first case use $k_0=1$. Let $C\in T$ be a Tate argument of valuation $-k_0$ linearizing $\xi$ on units of depth $\lfloor k_0/2\rfloor+1$. In the unramified case use $[d]/t$. In the cubic cases take $(1+c w)w^{-k_0}$ with $c=0,1$, possible by the binary residue and additive duality. Write $\Psi$ for the absolute trace sign and $\zeta=\exp(2\pi i/8)$.

## 3. The two octic families against the induced lines

Use $L_g=F(u)$ with $u^8=t(1+u^g)$, $g=1,3$. The line $\lambda$ is trivial on $u$, of conductor $7-g$. Its data are
$$
 \begin{array}{c|ccc}
 g&\lambda(1+u)&\lambda(1+u^3)&\lambda(1+u^5)\\ \hline
 1&\zeta^j&(-1)^l&-1\\
 3&i^j&-1&1 .
 \end{array}
$$
The formulas for the first two test types at level one are
$$
 U=\begin{cases}
 \zeta^{-2jR}(-1)^{j(lR+E_2)} & g=1,\\
 (-1)^{jR} & g=3.
 \end{cases}                                                     \tag{2}
$$
Thus in the first row $\zeta^{-2j}=I^2$ by S6-one-standard. Both rows give one at $4/3$.

### 3.1. The field models in either characteristic

I can use the actual indicated octics and line data in either characteristic. The permutation statements of [S5-unit §1](S5-unit.md) apply. To identify these blocks among the transferred orbits, compare the conjugate lines over the splitting field with sufficiently enlarged unramified constants. Write $\pi^7=u$. The change of prime for a nonidentity conjugate is given by
$$
 u'=u(1+\pi^g B),\qquad B\bmod\pi\in\mathbf F_8^\times.
$$
The series of $B$ modulo $\pi^{36}$ agrees with its equal-characteristic version. In fact subtract the two root equations and divide by $u^8\pi^{8g} B$. The terms coming from intermediate binomial coefficients have valuation at least $56-7g$ before accounting for the higher divisibilities of $\binom8j$. For $g=3,j=1$ use the factor eight, and for $j\ge2$ the lower bound is $56-6g\ge38$. The remaining equation has simple roots on the residue field. The seventh root describing $\pi'$ is chosen with leading quotient one for a wild translation. The same series therefore act on principal units in the two characteristics, through the conductor $7(6-g)+1$. Taking norms to the original octic uses the tame seventh-root conjugates and the constant field norm. These agree on the same truncated units since $v(2)\ge56$ upstairs. Thus all comparisons on wild inertia in [S6-wild §4](S6-wild.md) hold, giving precisely the projective jumps $5/7,9/14$, respectively, and distinct wild orbits. The other rows in S6-wild have projective jumps $3/5$ or $2/3$ by §§2–3 there. This identifies both blocks. It does not require transporting the line tests of level one or higher.

The raw determinant is $\lambda(t)=\lambda(1+u^g)^{-1}$ and the raw standard root still has fourth power one. For the latter use the argument $u^{-6}$ as in S6-one-standard. All required traces of $u^{-m}$, $1\le m\le6$, are integral with the same residues by the reciprocal polynomial. The finite unit quotient is unchanged since $v_{L_g}(2)\ge8$, and the induction constant has fourth power one. Thus the displayed relation with $I$ applies to the actual mixed-characteristic labels.

### 3.2. Linearization

Let $K=L_gT$, $B=\xi_K$ and $M=\lambda_K$ by norm pullback. The octic permutation has trivial determinant and break $g/7<1/2$. By strict comparison and induction as in [S5-unit §1](S5-unit.md), the raw quotient is $W_K(BM)/W_K(B)$. Its centered version has the extra factor $\lambda(t)^{-f k_0}$, which cancels $M(C^{-1})$ because $N_{T/F}(C^{-1})$ is $t^{f k_0}$ times a unit.

The break of $B$ is $n=8k_0-ge$ and that of $M$ is $m=(6-g)e$. Write $a=(n+1)/2$. The coefficient $C$ linearizes $B$ on the $a$th unit group at level one by [S5-unit §2](S5-unit.md). The same holds at $k_0=4$, with $a=15,12$ respectively. Indeed the trace of the $a$th ideal lies in the third ideal by the different $7+3g$. In the norm expansion all terms of degree at least three have $T$-valuation at least five. The cross terms of the second sum disappear by $\lfloor(2a+7+3g)/8\rfloor=5$. For the individual digits of valuations $a,\ldots,16$ use $u^5,w^2$ when $g=1$ and $u^4,u^7/w,wu^2,u^5,w^2$ when $g=3$. Their second symmetric sums vanish modulo $w^5$. Indeed $E_2(u^5)=0$ for $g=1$ by weight, and for $g=3$ the weight ten requires two factors $t$. The weights fourteen and four cannot be made from five and eight. Finally $E_2(u^4)=-4t$ and $E_2(w^2)=28w^4$. These checks prove linearization with the same argument $C$.

In each conductor-$2a$ Tate sum average over the $a$th group. The surviving unit for $B$ is one modulo that group. For $BM$ it is $1+h$ with
$$
 \begin{array}{c|cc}
 &g=1&g=3\\ \hline
 e=k_0 & [x]\left(u^2+J u^3\right)& [x]u^2\\
 k_0=4 & w u^2 &0
 \end{array}
 \quad J=j\bmod2 ,
$$
where $x=1$ in the cubic row of level one. Explicitly $M(1+s)=\psi_K(Chs)$ for $v_K(s)\ge a$. For $e=1$ use the fourth and fifth digits when $g=1$, and the third when $g=3$. Their nonzero pairings follow from $\operatorname{Tr}_{K/T}(u^{8-g})=(8-g)t$ with trace zero on the positive lower powers. When $g=1$, $\operatorname{Tr}(u^8)=8t$ does not contribute. For $e=k_0=3$ the $g=1$ digits from 11 through 15 can be taken to be $wu,u^4,u^7/w,wu^2,u^5$. Only $u^4,u^5$ contribute, with signs $(-1)^J,-1$. The other norms to $L_g$ start above depth five by the tame cubic norm, and the corresponding traces against $Ch$ vanish in the additive character. For $g=3$ use $w,u^3$ at depths eight and nine, with only the latter contributing. For $k_0=4$ only the $g=1$ top digit $u^5$ is in range, and both evaluations are negative there.

### 3.3. Evaluation

After centering the remaining quotient is
$$
 M(1+h)^{-1} B(1+h)^{-1}\psi_K(Ch).
$$
The additive value is one by the vanishing traces of $u^2,u^3$. At $k_0=4$ the norm of $1+wu^2$ to $L_1$ is $1+t u^6$ and the norm to $T$ is trivial modulo $w^5$ by the zero first and second sums of $u^2$ and the valuation bound for higher products. Thus this case gives one.

At level one for $g=3$, $B(1+h)=1$ since the norm of $1+[x]u^2$ is one modulo $t^2$ over the unramified base by the zero first sums and the weight bounds (the fourth sum has zero residue at $t$ by squaring). For the cubic take $x=1$ and the same norm over $F$ inside $T$. In the unramified case $M(1+h)=(-1)^{jR}$ by the trace of the first coefficient, and in the cubic case it is $(-1)^{3j}$.

For $g=1$ the norm of $1+[x]\left(u^2+J u^3\right)$ over the unramified base modulo $t^2$ is $1+J[x]^3t$. Indeed only weights seven and eight can contribute. At weight seven the sum with two powers $u^2$ and one $u^3$ is $\operatorname{Tr}(u^7)$ modulo terms with zero trace or zero second sum. At weight eight the only other possible mixed sum has powers $2,3,3$ and reduces to $\operatorname{Tr}(u^8)=8t$, while the fourth sum of the squares vanishes modulo $t^2$. Thus $B(1+h)=(-1)^{JR}$ by $\operatorname{Tr}_{k/\mathbf F_2}(x^2)=R$. In the other direction, modulo $u^6$ the unramified norm is
$$
 1+Ru^2+JRu^3+E_2u^4
 =(1+u^2)^R(1+u^3)^{JR}(1+u^4)^{E_2}(1+u^5)^{JR}.
$$
This gives (2). In the cubic case the first norm is unchanged with $x=1$ and the second is $(1+u^2+J u^3)^3$, the same calculation with three identical digits. This finishes both line levels.

## 4. The six quartic inductions

Here $L/F$ has $u^4=t(1+u)$, and $X$ is induction of $\beta V$ with the centering twist included in $V$. The line $\beta$ has conductor three and $\beta^2=\chi$ on units, the unique first-digit sign. Use the two types $I,J$ of $V$ of Swan three as in [S5-arith §4](S5-arith.md). For either line-test case of §2 at level one I get
$$
 U(X,Y)=
 \begin{cases}
 (-1)^R & V=D(u),\,D(u)\chi,\text{ or type }J,\\
 1 & V\text{ of type }I .
 \end{cases}                                                       \tag{3}
$$
At $4/3$ all six give one.

The description here applies after length-one transfer. Indeed transfer the whole quotient including the quartic block and the separate quartic induction of $\beta$. The field over the new ground field is isomorphic to $L$ by [S5-unit §6](S5-unit.md), and the break of the inducing line is two by the index change. The lower two-dimensional factor and its determinant transfer on the same subgroup. In particular for the Swan-three entries the distinction of trivial and nontrivial determinant on units is preserved. The two possible unit choices of $\beta$ are interchanged by $\chi$ and correspond to replacing $V$ by $V\chi$. Centering gives $(\det(\beta V))|_{F^\times}=1$ by transfer since the quartic permutation sign is squared.

Put $K=LT$, $B=\xi_K$ and $M=\beta_K$. The permutation comparison as in [S5-unit §6](S5-unit.md) and induction in dimension zero give a product
$$
 U(X,Y)=
 \frac{W_K(BM)^2}{W_K(B)^2}
 \frac{W_K(V_K BM)}{W_K(BM)^2}.
$$
At level one $B$ has break $3e$ and is linearized by $C$ on the units of depth $a=(3e+1)/2$. Take $h=[x]u$ for $e=1$ and $h=u$ for $e=3$. Then $M$ is linearized there by $Ch$. Indeed the only digit to check for $e=1$ is $u^2$ with arbitrary residue coefficient. For $e=3$ the fifth and sixth digits may be taken as $u^3/w$ and $u^2$. Their norms in the tame cubic give respectively the trivial and the nontrivial sign, and their traces against $Ch$ give the same by $\operatorname{Tr}(u^3)=3t$, $\operatorname{Tr}(u^4)=4t$.

The first quotient is thus
$$
 M(C^{-1})^2\,M(1+h)^{-2}\,B(1+h)^{-2}\psi_K(Ch)^2
 =M(C^{-1})^2(-1)^R .
$$
Indeed $\operatorname{Tr}_{K/T}(u)=0$ and the norm of $1+[x]u$ over $T$ is $1+t([x]^3-[x]^4)$, equal to one in the cubic case. Thus the $B$-value squares to one. For $M$ use the first digit on the norm to $L$, whose residue is $R$.

For the second quotient the linearizer of $BM$ is $C(1+h)$. The contribution is
$$
 \det V_K((C(1+h))^{-1})
 \begin{cases}
 1 & V=D(u),\,D(u)\chi,\\
 (-1)^R & V\text{ of Swan three}.
 \end{cases}
$$
The first line is strict DH. For the second use the local rank-two calculation [S5-unit §6 (8)](S5-unit.md), since the new linearizer has identical leading digit. In that calculation the auxiliary sign is the trace of the inverse digit times a nonzero residue coefficient. This coefficient is one by Frobenius invariance for the unramified tests, and automatically one in the binary tame cubic. Multiplying, the exterior determinants at $C^{-1}$ cancel by centering since $N_{K/L}(C^{-1})\in F^\times$. The factor at $(1+h)^{-1}$ is $(-1)^R$ precisely for type $J$ and one for the others, giving (3).

At $4/3$ the break of $B$ is thirteen, $M$ has break six and $V_K$ has largest break at most $9/2$. The element $C$ linearizes $B$ at depth seven. The trace has $T$-valuation at least three by the different six. In the norm expansion the second sum vanishes modulo $w^5$ by the trace cross bound $\lfloor(14+6)/4\rfloor=5$ and the two digits $wu,w^2$ with second sums zero and $6w^4$. Higher terms have valuation at least six. Strict twisting now contributes only the determinant at $C^{-1}$, trivial as above.

For all twenty-six induced families and residual tests, [S6p-residual §3](S6p-residual.md) gives the $r$th power of the corresponding unramified line answer. This agrees with (2) and (3) on the repeated digits of §2. In particular when $r=2$ in (2) the square of $\zeta^{-2jR}$ produces exactly the sign of the new $j E_2$ term.

## 5. The two tensor rows

Put $X=R_i\otimes D$ with $R_i,D$ symplectic as in S6-wild. I obtain $U(X,Y)=1$ at both levels one and $4/3$. Unramified recentering has no effect at either level since the exponents $8my$ are multiples of eight.

### 5.1. Removing $D$

At $4/3$ strict comparison gives $W(XY)=W(R_iY)^2$, writing products for tensor products. At one the same equality follows by the half-integral endpoint calculation of [S4-two §§4.2, 4.5](S4-two.md). Here are details of the multiplicity needed for $D$ of dimension only two. Over $T$ from §2 put $Z=(R_i)_T S$ with $S$ omitted for a bare line. Then $Z$ has all breaks below $e$ and dimension divisible by four. Apply ordinary Brauer induction to $Z$ in its finite image, keeping the higher line $\xi$ fixed. In a summand induced from $P/T$ of ramification and residue degrees $a,f'$ the permutation jumps are below $e$. For a wild extension the upper index change satisfies $2\Psi_{P/T}(e/2)<\Psi_{P/T}(e)$, so strict twisting proves the equality for that summand.

For a tame extension the line on $P$ has odd break $b=ae$ with the same last digit as $\xi_P$. Its correction for the rank-two entry $D_P$ is the sign of [S4-two §4.5](S4-two.md), with exponent $\dim D/2=1$. More precisely the sign is $\Psi_{k_P}(\kappa)$ with the same $\kappa$ from the residue field of $T$ in each summand. To see the constancy, take a line decomposition for $D_T$ with common last scalar as there. Its linearizing coefficients $\delta$ at the last grade have a common leading term in a normal compositum, by the trace argument of that proof. The ratio $\overline{\delta^2/C}$ gives $\kappa$. On tame extension the coefficient $C$ still linearizes the top digit of the high line, by norm and trace. The same holds for the $\delta$ on the last digits of the decomposed lines by tame base change and transitivity of trace. Equivalently take the common compositum with the tame fields before comparing the last digits. This leaves $\kappa$ unchanged and gives sign $\Psi_{k_T}(\kappa)^{f'}$. Since $a$ is odd this exponent has the parity of $[P:T]$. Wild terms have even degree, and the signed sum of all degrees equals $\dim Z$. Thus the product is one. This proves the claimed removal on inducing back.

### 5.2. Self-dual residual factors

It remains to prove $W(R_iY)^2/W(Y)^8=1$. If the inducing test over $T$ is self-dual this follows from duality and $\det R_i=1$, with the determinant of the test occurring to the fourth power on both sides. Induction constants cancel in dimension zero. This handles the unramified line tests and all residual tests except the quartic $C_\pm$ companions. Indeed a tame residual factor reduces to lines by unramified induction, a rank-two residual factor is self-dual after a tame twist making its determinant one, and the quartic residual factors irreducible on inertia have only the possibilities $D_4,P_0,R_0,R_1,C_\pm$ up to unramified twist, by the previous counts. Here $P_0$ is the orthogonal rank-four Swan-two entry. The discarded tame twists are harmless by §2. Residual factors induced from smaller ranks over unramified fields are treated over those fields.

### 5.3. The quartic companions $C_\pm$

Use $Y=\xi C_\pm$ with $\xi$ quadratic of break one. Over the quartic $L$ the inducing line is $\alpha=B\beta^{\pm1}$ with $B=\xi_L$ of break three. The line $\rho=\alpha^{-2}=\beta^{\mp2}$ has break one. Take $\beta(u)=1$. By duality it suffices to show that $W_L((R_i)_L\alpha)/W_L(\alpha)^4$ is unchanged on multiplying $\alpha$ by $\rho$, since the two factors from evaluation at $-1$ cancel. On the denominator the change is trivial by strict DH and $\rho^4=1$.

Set $V=(R_i)_L\beta^{\pm1}$. This has break strictly below two, by cancellation of the last scalar at the binary break two, and projective break $4(3/5)-1=7/5$. Use central Brauer induction for $V$ so the inducing fields $P/L$ have last permutation break at most $7/5$. Write $a=e(P/L)$, $\Phi$ for the index change and $p=\Phi(3)$, $s=\Phi(1)$. For each inducing line $\mu$ the break is strictly less than $\Phi(2)$. Put $j=p-s$. Then
$$
 j\ge (3-7/5)a=8a/5,\qquad
 j\ge\Phi(2),\qquad j>s.
$$
For the second inequality use $\Phi(3)-\Phi(2)=a$ and $\Phi(1)\le a$. Take $C'$ linearizing $B$ on the second unit group. It linearizes $B_P\mu$ at depth $j$. Indeed the trace has depth at least two by the trace ideal bound, and all higher norm terms have depth at least $\lceil2j/a\rceil\ge4$. Its valuation is right by the different since three is above every permutation jump. In the two Tate sums with and without $\rho_P$, averaging on depth $j$ forces the surviving units to be one modulo depth $p+1-j=s+1$. This gives just $\rho_P(C'^{-1})$. Multiplying the virtual terms gives $\rho(C'^{-1})^4=1$ on the numerator, as required.

### 5.4. The tame cubic tests at both levels

Now $T/F$ has $w^3=t$ and $\xi$ has break $k_0=3,4$. I need the square of
$$
 V_T=W_T((R_i)_T\xi)/W_T(\xi)^4
$$
to be one. Pass to $K=T(t^{1/5})$. Tame comparison raises the quotient to the fifth power since the permutation determinant is unramified and the exponents agree. This suffices since $V_T$ has two-power order by DH 4.2.

Over $K$ the tower is induced from a line $\mu$ on a totally ramified quartic $N$ of sole permutation jump nine. Indeed after killing the order-five tame action the projective translations have jump $3\cdot3=9$, and a Frobenius-stable maximal isotropic plane supplies the four lines, as in [S6p-residual §1](S6p-residual.md). The wild action is regular on them and the splitting extension is unramified over $N$. In the equal-characteristic tower one can use the subfield plane $\mathbf F_4$, since the projective Frobenius action is squaring on $\mathbf F_{16}$. The permutation and its Frobenius action transfer on the entire quotient in mixed characteristic. The inducing break is $9+4(45/4-9)=18$.

Put $\alpha=\xi_K$, $\rho=\alpha^{-2}$. The respective breaks of $\alpha,\alpha_N$ are $(15,33)$ or $(20,53)$. The breaks of $\rho,\rho_N$ are bounded by $(5,5)$ or $(10,13)$, respectively. This follows by squaring units on $T$ where $v_T(2)\ge3$ in mixed characteristic. Use an argument $D$ linearizing $\alpha$ on depth eight or eleven respectively. On the denominator the change under $\alpha\mapsto\alpha\rho$ is
$$
 W_K(\alpha\rho)^4/W_K(\alpha)^4=\rho(D^{-1})^4,
$$
by strict comparison at the first level and §1.1 at the second.

For the numerator compare the lines $\alpha_N\mu$ and $\alpha_N\mu\rho_N$. The same $D$ linearizes $\alpha_N\mu$ at depth $j=28,40$, respectively. Indeed the different exponent is thirty, so the traces have depth at least fourteen and seventeen. For $z$ of depth $j$, its four conjugates are $z+O(\mathfrak p_N^{j+9})$ over unramified constants by the permutation jump. Thus the second symmetric sum has depth at least $2j+9$ in $N$, using also $v_N(2)\ge60$ in mixed characteristic. The higher sums have depth at least $3j$. Both bounds exceed four times the break of $\alpha$. These norm estimates prove the linearization, with the correct Tate valuation by the different. As $j>18$, the line $\mu$ does not change it.

Average the two sums on depth $j$. The surviving units are one modulo depth $33+1-28=6$ or $53+1-40=14$, respectively. Both are beyond the break of $\rho_N$. Consequently the numerator changes by $\rho_N(D^{-1})=\rho(D^{-1})^4$ as well. By symplectic duality the new quotient is the inverse of the old one since $\alpha\rho=\alpha^{-1}$. This proves the square identity and finishes the tensor rows.

## 6. Summary

For tests of rank at most four and level above one, the quotient $U$ is one on all twenty-eight torsion-one families. For tests of level one the octic and quartic formulas are (2) and (3), including the residual calculation of [S6p-residual](S6p-residual.md), and the tensor rows give one. The reduction for $y>1$ other than $4/3$ applies also to all seventy torsion-two families. The equal-level comparison and lower tests are separate.

For an independent finite check, [S6p1_cubic.py](S6p1_cubic.py) works over binary truncated series in equal characteristic. It computes both norms by determinants in triangular bases and verifies all surviving high digits and unit factors of §§3–4 for 264 combinations of cubic test and inducing line. It does not test the separate residual or group-theoretic arguments.




