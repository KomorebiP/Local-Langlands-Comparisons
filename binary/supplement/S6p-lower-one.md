# Swan six, shallow arithmetic comparisons on the 28 torsion-one families

30 December 2026 · Calculation for review

Use the arithmetic models of [S6-wild](S6-wild.md) and the tests of [S6p-lower-matrix §1](S6p-lower-matrix.md). I work over $F=\mathbf F_2((t))$ with constant-coefficient sign and its trace pullbacks. The final tests, entries and tensors all have largest break below one, so the finished comparisons apply in mixed characteristic by [Dyadic §4](Dyadic.md). The intermediate line sums use equal characteristic. In mixed characteristic the table uses the common choice of digits described in [the assembly argument](S6p-assembly.md), distinguishing transferred from actual inducing digits where necessary.

For a rank-$m$ test $Y$ of level below $3/4$ let
$$
 Q_Y(X)=W(X\otimes Y)/(W(X)^m\det Y(t^6)).
$$
The pair Swan is $6m$, so the expression is invariant under unramified shifts on either side. I use the raw representatives. Denote the centered fourth power of the standard root by $I$, and let $q_v=Q_{L(v)}$ at the Swan-two cubic test, $v=\pm i$. Write $\zeta=\exp(2\pi i/8)$. The octic parameters are those of [S6-one-standard §1](S6-one-standard.md). In particular for $g=1$ write $\lambda(1+u)=\zeta^j$, $\lambda(1+u^3)=(-1)^l$, and for $g=3$ use $\lambda(1+u)=i^j$.

I obtain $Q_Y=1$ for all tame tests, all Swan-one tests of rank three or four and both quartics $B_*,P$. On the quadratic $D$ and each $B_j$ I obtain $(-1)^\alpha$ with the same $\alpha$. The simultaneous choices of matrix bits are as follows. For type names in the first column, $I,J$ refer to rank-two inducing parameters as in [S5-arith §4](S5-arith.md).

| Arithmetic family | $r,a$ | $b,c$ when used | $\alpha$ | $q_v$ |
|---|---|---|---|---|
| $R_e\otimes D$ | $1,0$ |  | 0 | $-1$ |
| Quartic induction with $D(u)$ or $D(u)\chi$ | $1,1$ |  | 0 | $-1$ |
| Quartic induction with type $I$ | $3,1$ | $b=1$ | 0 | $1$ |
| Quartic induction with type $J$ | $3,1$ | $b=0$ | 0 | $-1$ |
| Octic $g=3$ | $3,0$ | $b=j\bmod2$ | 0 | $(-1)^{1+b}$ |
| Octic $g=1$ | $5,0$ | $b=j\bmod2,\ c=l+b$ | $1+b$ | $I^2 v^{b-1}(-1)^{1+(1-b)c}$ |

The bits agree with [S6p-upper-matrix (2)](S6p-upper-matrix.md) and the line-test calculations of [S6p-upper-one](S6p-upper-one.md). For $g=1$ the cubic fixes $c$ when $j$ is even. The upper line fixes $c$ when $j$ is odd. At $r=3$ both choices of the remaining extension still have the same unequal-level factors and $I$. I do not assign the equal-level phases here.

## 1. Reductions

Use [Deligne–Henniart §§4.2, 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=20), abbreviated DH. For levels at most $1/3$ strict comparison applies since $1/3<3/8$. This gives the stated value by the determinant convention and the binary residue field. The only remaining levels are $1/2,2/3$.

For $B_*,B_j$ use the unramified quadratic $E/F$. The comparison is the ratio over $E$ against the determinant-one quadratic $D_a$ of Swan one, with $a=1$ or $a$ a generator of $\mathbf F_4^\times$, respectively. Indeed unramified induction gives $W_E(X_E)^2=W(X)^4$. Residue twists of $D_a$ have no effect by [S5-arith §3](S5-arith.md). In detail the tame twisting element for $X_E$ is Frobenius fixed, so its unit part is trivial modulo principal units. DH 4.2 gives two-power order for each quotient, and DH 4.6 gives an odd-order change under residue twists. At $a=1$ this quotient is the square of $Q_D(X)$ by unramified induction. I use $P_0$ with determinant the unramified sign for $P$, since the determinant at $t^6$ is unchanged.

Below I pass at times to tame extensions of odd ramification index. For the equal-dimension, equal-break ratios used here the result is the original ratio to the power of the degree. This follows by induction on the difference and strict comparison with the tame permutation, whose determinant is unramified. I take only odd degrees for descent of these ratios. DH 4.2 gives two-power order whenever the lower virtual test has determinant one. An unramified determinant sign is harmless by the unramified shift formula. Thus the resulting odd powers determine these ratios.

## 2. The two tensor rows

Put $R=R_e$. After the tame quintic $U/F$ of [S6-wild §2](S6-wild.md), the representation $R_U$ is induced from a line $\rho$ over a totally ramified quartic $K/U$ of permutation break three. Indeed the translation subgroup $\mathbf F_4\subset\mathbf F_{16}$ is maximal isotropic and Frobenius stable. The abelian preimage has four weight lines permuted transitively by the translations. Their stabilizer gives the stated field as in [S4-wild §6](S4-wild.md). The break of $\rho$ is $3+4(15/4-3)=6$.

For any half-level test $T$ in §1 the restriction of $D\otimes T$ to $K$ has breaks at most $5/2$ and trivial determinant. Here the index change below the single permutation jump three is the identity. The same applies over the unramified quadratic for $D_a$. By strict comparison against $\rho$ and induction, $W(R\otimes D\otimes T)=W(R)^{2\dim T}$, first to the fifth power and then exactly. Likewise $W(R\otimes D)=W(R)^2$.

For the cubic $Y=L(v)$, the restriction $Y_K$ has break $3+4(10/3-3)=13/3$. Thus $\rho\otimes Y_K$ still has break six and $D_K$ is strictly below half. This gives
$$
 W(R\otimes Y\otimes D)=W(R\otimes Y)^2 .
$$
I evaluate this square by the repeated quartic comparison of [S6p-lower-two (1)–(2), §§3–4](S6p-lower-two.md). Indeed unramified quadratic induction gives
$$
 \frac{W(R\otimes Y)^2}{W(R)^6}
 =\frac{W_E(R_E\otimes Y_E)}{W_E(R_E)^3}.
$$
The unramified signs cancel since the corresponding exponents are nine and three. In the last ratio one may twist $R_E$ by a nontrivial residue character of order three. Both ratios have two-power order by DH 4.2 applied to $Y_E-3$ against the quartic, and the change has odd order by DH 4.6. Now $R_E$ with this twist gives precisely a repeated quartic entry over $F$, as in [S6-two §1](S6-two.md). Its data are $c=1,\ a=0,\ \ell(1)=1$ by the repeated case of [S6p-lower-matrix §5](S6p-lower-matrix.md) and the assignment in [S6p-upper-two §1](S6p-upper-two.md). Formula (1) of S6p-lower-two is $-1$ here. This proves the first row. The proof of that formula uses the quartic theorem only against lines and quadratics, so this step requires no general quartic-by-cubic correspondence.

## 3. The six quartic inductions

Let $H=F(u)$ with $u^4=t(1+u)$, and $\beta(u)=1,\ \beta(1+u)=i$ of conductor three. Write $X=\operatorname{Ind}_{H/F}(\beta V)$ for the rank-two $V$ of S6-wild §3. By induction the desired ratios are computed against $\beta V$ over $H$ with the restricted tests. Use the additive differential $\mathrm du/(1+u)$.

### 3.1. Half level

Over $H$, using the unramified quadratic as needed, write each restricted test of §1 as $\delta T$ where $\delta$ is a quadratic line of break one and $T$ has breaks at most $1/2$. This is [S5-arith §4](S5-arith.md), including the case of $P_0$. Against $\beta\delta V$ of break two the remaining $T$ is strict. Its determinant is trivial or, for $P_0$, the unramified sign, which contributes one at shift exponent six. It suffices to show
$$
 (W_H(\beta V\delta)/W_H(\beta V))^2=1
$$
with the same convention on constants.

For $V=D(u)$ or $D(u)\chi$ absorb $\chi$ into $\beta$ as appropriate and apply strict twisting against the line. The required result is the fourth power of the ratio on translating a conductor-three line by a quadratic of break one. It is one by the middle-digit translation in [S5-arith §5.2](S5-arith.md).

For types $I,J$ use [S5-arith §4](S5-arith.md), passing to the unramified cubic for $J$. The quadratic inducing field of prime $s$ has permutation break one and the inducing line $\mu$ has break two. The pullback of $\beta$ has break three and that of $\delta$ has break at most one. Thus the quotient on the inducing line is a sign by strict twisting after cancelling the common induction factors. The original quotient has two-power order by DH 4.2 applied to $\delta-\mathbf1$ against $\beta V$, since the residual determinant factor is a sign. This proves the square identity also before the odd extension.

### 3.2. Cubic test on the first two rows

Put $K=H(v_0)$, $v_0^3=u$, with $w^3=t$. Use $\xi$ for the line inducing $L(v)$ over $F(w)$, so $\xi(1+w)=v$. As in [S5-arith §4.1](S5-arith.md), the line $\xi_K$ is $\operatorname{AS}(v_0^{-5})$ up to an unramified sign. The sought quotient is
$$
 W_K(\beta_K V_K\xi_K)/W_K(\beta_K V_K).
$$
Indeed compare the cubic induction with the permutation induction in the numerator and denominator. The latter contributes the determinant of the tame cubic permutation at shift exponent six, which is one. The shift exponent on $K$ is eighteen, so the ambiguity in the unramified sign disappears.

For $V=D(u)$ or $D(u)\chi$ absorb $\chi$ into $\beta$ again. The remaining quadratic has break $3/2$, strictly below half the break six of either line. The quotient is the square of the ratio of two conductor-seven line sums at $v_0^{-9}$. With additive differential $v_0^2\,\mathrm dv_0/(1+v_0^3)$ the exponents on $\zeta$ before and after the twist are $(3,5)$ for $\beta$ and $(5,3)$ for $\beta^{-1}$ using the specified Artin–Schreier representative. For verification enumerate the subset products of $1+v_0^j$ for $1\le j\le6$. Their respective generator norms to $H$ are $1+u^j$ when $3\nmid j$ and $(1+u^{j/3})^3$ otherwise. The Artin–Schreier twist is negative just at $j=1,5$. The additive sign reads digit six of the unit divided by $1+v_0^3$. This gives the required square $-1$.

### 3.3. Cubic test on types $I,J$

Use the unramified cubic for $J$. Since the initial quotient has two-power order by §1, the sign computed there determines the original quotient. In the notation of S5-arith §4 the residue field $k$ is binary for $I$ and $\mathbf F_8$ for $J$. Write $\Psi$ for its absolute trace sign. Use the quadratic prime $s$ and then $z$ with
$$
 u=Ps^2/(1+s+d s^2),\qquad z^3=s,\qquad
 v_0=a_0 z^2(1+z^3+d z^6)^{-1/3},\qquad a_0^3=P .
$$
For $I$ take $P=1,\ d=0,1,\ C=1$. For $J$ take $P^3=P+1,\ d=0,\ C=1+P^{-1}$. The inducing line $\mu$ has $\mu(1+Xs^2)=\Psi(CX)$. Put $B=a_0^{-5}$. On the $z$ field the different and Artin–Schreier calculation of S5-arith §4.1 gives
$$
 \frac{\mathrm dt}t=
 \frac{P z^8\,\mathrm dz}{(1+z^3+d z^6)(1+z^3+(d+P)z^6)},
 \qquad
 v_0^{-5}\sim Bz^{-7}+\sqrt B z^{-5}+\text{a simple pole}.
$$
The omitted simple pole is immaterial on the units used below. The pullbacks of $\beta,\mu,\xi$ have respective breaks $9,6,7$. Indeed the quadratic step after the tame cubic has permutation break three. Use conductor ten and Tate argument $z^{-18}$ in both sums. The exterior change is trivial on this square.

Write $K_0=C+P^{-1}+P^{-2}$. On $1+Xs^2+Ys^3$ the product $\mu\beta_{k((s))}$ gives
$$
 \Psi(K_0 X+P^{-2}Y).
$$
Indeed the quadratic relation is $s^2+b_0s+b_0=0$ with $b_0=u/(P+du)$. The norm to the $u$ field through digit two is $1+(X+X^2+Y)b_0^2$. This gives the formula by absolute trace. On the $z$ field the untwisted product on digits five through nine therefore has only digits six and nine with coefficients $K_0,P^{-2}$. The twist adds coefficients $B,\sqrt B$ on seven and five. Averaging on the fifth unit group picks out the following two units modulo $z^5$,
$$
 U_0=P^{-3}(1+qz^3),\qquad
 U_1=P^{-3}(1+xz^2+qz^3+yz^4),\qquad
 q=K_0P^2,\quad x=BP^2,\quad y=\sqrt B P^2 .
$$
The additive signs coincide since only powers divisible by three occur in the unit of the differential. The cubic norm of $U_1/U_0$ is $1+m s^2+n s^3$ modulo $s^4$ with $m=x^3+xy,\ n=qx^3$, by multiplying the three conjugates. The twist on $U_1$ reads the logarithmic derivative. Consequently the quotient is the product
$$
 \Psi(K_0 m+n/P^2)\ \Psi\!\left(Bq(x^2+y)+\sqrt B qx\right).
$$
For $P=1$ the two signs are $-1,-1$. For $P^3=P+1$ they are $+1,-1$ by substitution, as also checked in [S6p_lower_one.py](S6p_lower_one.py). This proves the two cubic values without knowing the first-digit extension of $\mu$.

## 4. The twenty octic inductions

Write $H_g=F(u)$, $u^8=t(1+u^g)$ with $g=1,3$. The test quotient is the one against $\lambda$ upstairs by induction. For $g=3$ the half-level tests have restricted breaks at most one, strictly below half the inducing break three. Their determinant contributions are one, including the sign on $P_0$ at exponent six. I treat the cubic on both octics first.

### 4.1. Cubic

As in §3.2 replace three copies by the tame cubic permutation in the denominator. Equivalently compute the tensor as a single induction over $v_0^3=u$, with
$$
 w=v_0^8(1+v_0^{3g})^{-1/3},\qquad w^3=t .
$$
The permutation of the compositum is the tensor of the octic and cubic permutations and has determinant one. Its induction factor is one by [Deligne (1.4)–(1.5)](https://publications.ias.edu/sites/default/files/Number26.pdf#page=3) in characteristic two, as is the octic factor. The pullbacks of $\lambda,\xi$ have respective breaks $18-3g,16-3g$. The Tate argument is $v_0^{-18}$ and the exterior factor is trivial by the norms of $v_0$ to $u,w$ and the even exponent. Use $n=19-3g$ and the additive sign reading digit $n-1$ of the unit divided by $1+v_0^{3g}$.

Here are the resulting exponents of $Q_{L(v)}$ on $\zeta$, with columns $v=i,-i$. They repeat on changing $j$ by four.
$$
\begin{array}{cc|cc|cc|cc|cc}
 &&\multicolumn{2}{c|}{j=0}&\multicolumn{2}{c|}{j=1}
 &\multicolumn{2}{c|}{j=2}&\multicolumn{2}{c}{j=3}\\
 g&l&&&&&&&&\\ \hline
 1&0&2&6&2&2&6&2&6&6\\
 1&1&6&2&2&2&2&6&6&6\\
 3& &4&4&0&0&4&4&0&0
\end{array}
$$
For a finite verification use the subset products of $1+v_0^m$, $1\le m<n$. Their norms to $u$ use the cubic rule of §3.2. To $w$ use the determinant of multiplication modulo $w^3$ on $1,v_0,\ldots,v_0^7$, reducing successively on $w^a v_0^b$ for $8a+b<24$ as in [S5-arith §5.1](S5-arith.md). The summand is the inverse product character times the indicated additive sign. Divide by $2^{n/2}$ and by the cube of the raw standard root from S6-one-standard. Function `octics` of the linked script performs these operations in the integral basis $1,\zeta,\zeta^2,\zeta^3$. Substitution of $I=\zeta^{3j}$ when $g=1$ gives the claimed table with $c=l+b$.

### 4.2. First octic against the two quadratic tests

Use the same quadratic induction as in [S5-arith §5.3](S5-arith.md), over constants $k=\mathbf F_{2^f}$, $f=1,2$. Put $a=1$ or a generator in the respective fields, $d=a^2$, $\delta=1,0$ respectively, and
$$
 u=d v_0^3,\quad p=v_0^8(1+d v_0^3)^{-1/3},\quad
 b_0^2+b_0=1/p+\delta,\quad w=1/b_0,\quad
 \pi=v_0^3(b_0+v_0^{-4}+v_0^{-2}+v_0^{-1}).
$$
Over $K=k((v_0))$ the test is induced from $N=k((\pi))$ by $\rho_N$, the norm pullback of a line on $w$ of conductor three with second digit $\rho(1+Yw^2)=\Psi(Y)$. Denote the quadratic permutation by $\Theta$. It has break five. The octic line lifted to $K,N$ has breaks fifteen and twenty-five respectively.

Against the trace character the coefficient
$$
 C=u^{-6}\big(1+(1+j)u+(j+l)u^2\big)
$$
linearizes $\lambda$ on depth three, since the signs at digits three through five are given by $l,j,1$. This also works after unramified pullback by the norm expansion. It linearizes $\lambda_K$ on depth eight since second elementary terms have $u$-valuation at least six. Passing to the tame cubic raises the desired ratio to its cube. By induction and strict twisting of $\Theta$ against $\lambda_K$, this cube is
$$
 \det\Theta(C^{-1})\,\frac{W_N(\lambda_N\rho_N)}{W_N(\lambda_N)}.
$$
The Tate argument $C$ has valuation $-36$ on $N$, where the differential $\mathrm dp/p$ has order ten, and the common conductor is 26. The exterior change $\rho_N(C^{-1})$ cancels the permutation sign by the test determinant.

Set $H=\pi^{26}C\,\mathrm dp/(p\,\mathrm d\pi)$. Averaging over depth thirteen selects a unique unit modulo $\pi^{13}$ in each sum. The survivors in the denominator and numerator and their phases after removing the exterior factors are respectively
$$
\begin{array}{c|c}
 1+d\pi^{10}&1\\
 1+d\pi^{10}+\pi^{12}&(-1)^{1+j}.
\end{array}
$$
Here are details for reproducing the finite calculation, implemented by `quads` in [S6p_lower_one.py](S6p_lower_one.py). Use
$$
 dv_0=\pi^2+\pi v_0^3+d^2v_0^4+v_0^5+\delta v_0^6+v_0^7+O(v_0^{22}),
 \qquad w=v_0^4/(1+v_0^2+v_0^3+\pi v_0)
$$
where $dv_0$ in the first expression is the product $d\cdot v_0$. Iterate to precision $\pi^{40}$. For each character $\sigma$ of the two sums, solve
$$
 \sigma(1+X\pi^m)=\Psi(X[\pi^{25-m}]UH),\qquad 13\le m\le25,\quad X\in k,
$$
for $U$ through degree twelve by residue trace duality. For $\lambda_N$ compute the quadratic norm in the basis $1,\pi$ over $v_0$ modulo $v_0^{16}$, then take the cubic norm to $u$ modulo $u^6$ and the residue-extension norm. For $\rho_N$ use the multiplication determinant modulo $w^3$ as in §4.1 with $\pi$ replacing $v_0$. The first $w$ digit vanishes for all units required here. The phase is $\Psi([\pi^{25}]UH)\sigma(U)^{-1}$. This verifies the signs in both residue fields. The odd-power reduction therefore gives $(-1)^{1+j}$ in each case.

### 4.3. First octic against $P_0$

Write $\lambda'=\lambda\operatorname{AS}(u^{-3})$. Both lines have the same break five and both raw standard roots have fourth power one by S6-one-standard. Over $K=\mathbf F_8((v_0))$, $v_0^3=u$, the restriction of $P_0$ has an inducing line $\rho$ on a quartic $N/K$ of permutation break five. By [S5-arith §5.4](S5-arith.md), citing [S4-wild §4](S4-wild.md), the line $\rho'=\rho\operatorname{AS}(v_0^{-9})|_N$ has break fifteen. The permutation determinant and $\det(P_0|_K)$ are unramified signs. Now $\lambda'_K$ has break fifteen, $\lambda'_N$ has break $5+4(15-5)=45$ and the two twists by the Artin–Schreier line cancel.

Choose a Tate argument $C'$ of valuation $-18$ on $K$ linearizing $\lambda'_K$ on depth eight. It also linearizes $\lambda'_N$ on depth thirty. Indeed the different exponent is eighteen, so traces have $K$-valuation at least twelve. Terms of order at least three in the norm are invisible. The second elementary term has valuation at least fifteen and at valuation fifteen its residue vanishes, since all four conjugates have the same leading coefficient and $\binom42$ is even. Thus when comparing $\lambda'_N\rho'$ with $\lambda'_N$ the same argument is valid in the quotient. Averaging on depth thirty leaves only units of depth $46-30=16$, invisible to $\rho'$.

Induction and strict comparison with the permutation on $K$ give
$$
 \frac{W_K(\lambda_K P_0|_K)}{W_K(\lambda'_K)^4}
 =\rho'(C'^{-1})\,\det(\operatorname{Ind}_{N/K}1)(C'^{-1})
 =\det(P_0|_K)(C'^{-1})=1.
$$
Here the extra quadratic line on $P_0$ has trivial fourth power. The change back to $\lambda$ in the denominator gives one by the fourth-power identity and odd-degree induction. Descent gives $Q_{P_0}=1$, completing the lower comparisons.

The [finite checks](S6p_lower_one.py) use the local arithmetic routines of [S5a_checks.py](S5a_checks.py) and [s3_checks.py](s3_checks.py). They verify the displayed line sums and residue signs. The induction, twisting and lower-rank comparison steps are mathematical arguments for review.
