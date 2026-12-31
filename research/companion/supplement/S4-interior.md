# Twelve further orbits, standard factors and the unequal-level tests

Research argument for review · 30 December 2026

This continues [S4-two §§1–2](S4-two.md) beyond the repeated orbit. I use its notation $E/F$ unramified quadratic, $k_E=\mathbf F_4$, $X=\operatorname{Ind}_{E/F}A$, $A$ a rank-four, torsion-one, Swan-two entry associated to a pair $\{a,b\}$ of distinct nonzero elements of $\mathbf F_{16}$ stable under fourth powers, $d=a+b$. Use $W$ at the central point and additive conductor ideal $\mathfrak p$. I use [Ueda's quartic theorem Q](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=5) on $A$, including its rank-two pair comparisons. I give a proposed assignment for the twelve orbits of types II and III that matches standard factors and tests through rank four **at every other level**. [S4-contact](S4-contact.md) continues the argument at level $1/2$ and fixes the choices left open here.

## 1. Assigning the classes and the standard values

On the arithmetic side forget the tame twist of $A$ for the moment, using the orthogonal lift $A_0$ from [R4-arithmetic §5](R4-arithmetic.md). Call the corresponding matrix class over $E$ the endo-class of the Q-partner. Its exceptional quadratic label is $d$, by the quadratic comparisons. At a given label the three pairs give the three distinct classes. Indeed Q respects tame twists in both directions. At full degree four with trivial residue extension all choices on a fixed class differ by tame twists, since the residual characters differ by fourth powers and prime values are adjusted by unramified twists. Distinct pairs remain distinct under tame twists by the projective kernel argument of R4-arithmetic. These choices commute with Frobenius by uniqueness in Q.

For II and III descend the orbit of these two conjugate matrix classes as in [S4-two §2](S4-two.md). Write $K$ for the degree-eight parameter field with maximal unramified field $E$ and $Y$ for its parameter of valuation $-1/2$ in ground units. Use a simple character $\theta$ realizing that class. Over $E$ the interior realization with parameter $Y$ has the chosen class, taking the appropriate embedding. Here I use the unramified interior lift by restriction in [Bushnell–Henniart §2.3](https://arxiv.org/pdf/1103.5316v2#page=17) and [R §13.2](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=77). In particular the two simple characters agree on $U_K^1$. At the level of the defining recursion the linear terms agree by trace transitivity, and the field principal units lie in both character groups. Use $\overline{tY^2}=d$. The three finite extensions downstairs are a torsor under the characters of $k_E^\times$ by the full-degree type construction.

Here is a way to recover the missing sign in the square of the standard value. Center both over their respective ground fields, so that the central value on $t$ is one. This agrees with induction since the inducing rank is even. For either of these matrix realizations $\Pi$,
$$
 W(\Pi)^6=\theta((tY^2)^3)^{-1}. \tag{1}
$$
Indeed use [R (7.9), (7.12)–(7.13)](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=40) against the trivial line with polynomial $Z$. At the scalar cut $1/2$ the rectangle shifts are half-integral, so the entire weak group is strict. The two linear characters cancel the graph factor, and the translation on the trivial line has value one. The first translation is $Y$. By (7.4) its evaluation can be read on the original inducing space. Thus the Whittaker row there is a left eigenvector of $\Lambda(Y^{-1})$ with eigenvalue the standard value times the monic frame sign. More explicitly the ratio identity holds for all vectors with nonzero numerator and hence by linearity on the space. The common positive factor is one by unitarity of the translation and of the standard value. The frame is a sign since $\operatorname{tr}Y$ is integral. Raising to the sixth power leaves precisely (1), since $d^3=1$ and principal field units act by the simple character. This argument uses no scalar-action assumption about $Y$ itself.

Thus the sixth powers coincide by the common interior character. To match squares, changing the residual extension downstairs by $\xi$ multiplies $W^2$ by $\xi(d)^{-1}$ by R 7.5. The same formula holds upstairs. When $d\ne1$ these are the three possible cube roots, so exactly one finite extension works for each input. When $d=1$, the square is real on both sides. Upstairs choose the orthogonal representative before centering. Its determinant is unramified of order at most two and its root is a sign. Centering changes the square by a sign and any residue twist leaves the square unchanged by the formula above.

Duality preserves the exceptional label and is an involution commuting with Frobenius. Over $E$ all three classes at $d=1$ are self-dual by Q applied to the three orthogonal representatives. Unramified descent therefore makes the class downstairs self-dual. All three centered squares on this class agree by the residual variation formula. Duality inverts this common value since the center at $-1$ is trivial. This proves reality directly. It follows from (1) that the squares agree. Use any bijection of the three residue choices for now, retaining them as a free permutation for the equal-level tests.

Finally the four centered lifts in an orbit have standard values $W,-W,W,-W$ in shift order, because the exponent is four. Match equal values by translating the entire cyclic set. Two choices remain per orbit. They differ by a shift of order two on that set. This shift is invisible at every unequal test level, where the Swan is a multiple of four. I have not imposed duality or transported these free choices as a completed correspondence.

## 2. The unequal-level formulas

For the assignment of §1 the proposed common answers are as follows, with $s=\max(4m,8w)$ for a test of rank $m$ and Swan $w$.

| Test | Central value |
|---|---|
| Tame | $W(X)^m\det L(t^4)$ |
| $D_3,D_4$ of center and root one | $W(X)^m$ |
| Cubic Swan two | $W(L)^8(-1)^{\operatorname{Tr}_{4/2}(d)}$ |
| $w/m\ge3/4$ | $W(L)^8$ |

On the matrix side use the computations of [S4-four §§3–4](S4-four.md). The leading graded polynomial is
$$
 (Z^2+d)^2(Z^2+d^2)^2.
$$
The second coefficient from either end vanishes. The fourth coefficient is $\operatorname{Tr}_{4/2}(d)$. Thus there is only the index-four correction at $2/3$, a strict residue sign. More explicitly in the forward translation all possible traces of the square or fourth power on grades vanish by even multiplicity. In the reverse translation at $2/3$ the absence of coefficient two from the leading polynomial makes the weak character change trivial, and the contribution from coefficient four is precisely the sign of the second field-unit digit of the cubic. The argument at $3/4$ and above needs no identification of an upper test invariant since its multiplier is zero.

On the arithmetic side tame replacement and [S4-two §4.5](S4-two.md) give the tame tests and those of level at least one. All remaining inputs and final tensors have breaks below one, so I can calculate in characteristic two by [Dyadic §4](Dyadic.md). The test $D_4$ has break exactly half that of $X$. Decompose $X$ virtually by induction of lines from subgroups containing the last group with lines nontrivial there, as in S4-two §4.2. Every inducing extension is wild since a tame extension would give a half-integral break on a line. The upper index change is strictly below its endpoint chord at $1/4$ since it has a slope jump between zero and $1/2$. Strict twisting with the determinant-one restriction of $D_4$ gives the fourth power on each line. Induction proves the assertion.

### 2.1. Quartic Swan three

Apply the dichotomy proved in [S4-wild §6](S4-wild.md) to $L$. In the case of permutation break three after a tame quintic, its proof needs only the level, dimension and determinant of $X$ and applies unchanged. Otherwise $L=\operatorname{Ind}_{H/F}\gamma$ with $H$ totally ramified quartic, permutation break $1/3$, and $\gamma$ of break two. Then $X_H$ is induced from $V=A|_{EH}$ over the unramified quadratic $EH/H$. The upper subgroup formula gives $V$ break one with a single last scalar. It agrees there with a quadratic line $\chi$ of break one. Indeed the invariant character bound of [Second-layer §1](Second-layer.md) gives at most $4-1$ nonidentity choices, exhausted by the three distinct simple poles. Take $\chi$ trivial at a field prime and on constants.

Write $\Gamma=\gamma\circ N_{EH/H}$. The largest break of $V\chi$ is strictly below one. Compare it by strict twisting against $\Gamma\chi$. Its determinant is $\det V$ and the twisting element for this tame determinant agrees with that of $\Gamma$ since the last digit is unchanged. That element may be taken in $H^\times$ by unramified pullback of the linearizing coefficient and additive character. The determinant of $V$ is trivial there by the induction determinant identity since the fourth power of the permutation determinant is trivial. The ratio $W(\Gamma\chi)/W(\Gamma)$ is a fourth root of unity. Indeed the conductor-three Tate sum over residue field $\mathbf F_4$ at the same argument for the two lines has a common surviving residue class of units. On the remaining first unit digit the summands form a quadratic function with nondegenerate polarization $\Psi(\ell xy)$, $\ell\ne0$, as in S4-two §4.4. Translation removes the extra linear term, costing at most a fourth root, and the exterior change is a sign. Hence the fourth powers coincide. Induce back. The determinant correction on $H$ is trivial because $\det X_H=1$ and the fourth power of the unramified permutation determinant is trivial. This proves the last row in this case as well.

## 3. Both cubic tests by one calculation

Pass first to $E$. In the lower quotient divide by $W_E(A)^3$ and in the higher by $W_E(L|_E)^4$. Induction constants disappear by even ranks and $W_E(L|_E)^4=W(L)^8$. It suffices to work with $A_0$. A residual twist drops out by the two-power and odd-order argument in [S3-deep-arith §1](S3-deep-arith.md). In the lower quotient use $L|_E-3$ of trivial determinant against each twist of $A_0$. In the higher use $A_0-3-\det A_0$ against the correspondingly twisted test, and that $\det A_0$ is unramified of order at most two. In this last argument $W_E(L|_E)$ itself does not change under a residue twist, since the twisting element of this restricted test is fixed by Frobenius and the unit is one. The adjustments for unramified twists cancel in the lower quotient, and in the upper the centering shift has eighth power one.

We may enlarge the constants of $E$ by degree three. This cubes the quotients by unramified induction, losing no information since the original quotients are of two-power order by the same argument. It also preserves the sign of the absolute trace of $d$. Take cube roots $p^3=a,q^3=b$ in the enlarged or quadratic-enlarged constants, fixed individually or exchanged by Frobenius over the enlarged base, respectively. Indeed over $\mathbf F_{64}$ the two roots for a split pair exist, and in the nonsplit case choose one in $\mathbf F_{4096}$ and take its conjugate. Put $A'=p+q\ne0$, and adjoin $w^3=t$. Denote this tame cubic field by $K$. Its residue field contains $\mathbf F_4$, so its permutation determinant is trivial. The lower test becomes the induction of $\alpha=\operatorname{AS}(1/w)$, and the upper that of a conductor-three line $\beta$ pulled from the binary cubic as in S3-fields §4. The normalizing unramified signs have even pair exponents.

Over $K$ the orthogonal $A_0$ is induced from a quadratic character $\rho$ of break three on a quartic $H$, where
$$
 x^4+x=A'/w+D,\qquad z=1/x,\qquad
 w=A'z^4/(1+z^3+Dz^4)
$$
for a residue constant $D$. To see this, the two projective coordinates $y_1,y_2$ satisfy $y_1^4+y_1=p/w$, $y_2^4+y_2=q/w$. The diagonal of their translation spaces is isotropic and Frobenius stable, also when the two factors are exchanged. Its preimage has four character lines, permuted regularly by the remaining translations. The chosen line stabilizer fixes $x=y_1+y_2$ up to a constant correction as in [S3-deep-arith §5](S3-deep-arith.md). The lines are real by the argument of S4-two §4.3, since diagonal translations lift to involutions on the orthogonal tensor. The permutation break is one and the index change takes $3/2$ to three. Thus for some $e\ne0$ in the residue field
$$
 \rho(1+Xz^2+Yz^3)=\Psi(eY)
$$
where $\Psi$ denotes its absolute sign. The square digit is killed since $\rho$ is quadratic.

For the lower test, $\alpha_H$ reduces to a simple pole plus a constant. It has break at most one. On the units of level two $\rho$ is linearized by $C=e z^{-6}$, since $\mathrm dw/w=z^2\,\mathrm dz/(1+z^3+Dz^4)$. The twisting multiplier $\alpha_H(C^{-1})$ is one, since the argument is a square. Strict twisting and induction prove the lower value. In particular the lower quotient is one before the odd extension as well.

### 3.1. Determining the leading coefficient

Over enlarged constants write $R^4=p/A'$, and $s=y_1+Rx$, up to a constant. Then $s^4+s=(R^4+R)x$ up to a constant. Write $B=R^4+R$, nonzero since $p/q\notin\mathbf F_4$. Over this field the character is the Artin–Schreier sign of $y_1^3+y_2^3$. Modulo terms of pole order at most eight in $s$ it is represented by
$$
 (R^2+R+1)x^3+s^2 x+s x^2.
$$
Constant shifts of $x$ and $y_i$ do not affect the reduced ninth-order term. Substitute $x=(s^4+s)/B$ up to a constant and reduce even powers by Artin–Schreier equivalence. The coefficient of $s^9$ is $(R^2+R+1)/B^3+1/B^2$. On the other hand a quadratic line of leading coefficient $e$ has class $ex^3$ up to lower poles, giving $e/B^3$. Thus
$$
 e=R^2+1+R^4,\qquad (A')^6e^4=(p^3+q^3)^2=d^2. \tag{2}
$$

### 3.2. The upper cubic sum

The denominator $W_K(\beta)^4$ is one since the extension from the binary cubic is unramified of even degree and the original root has eighth power one. The induction constant for $H/K$ is also one since the permutation group acts by translations of four letters. The trace additive differential on $H$ is as above. The pulled-back line $\beta_H$ has break five with Tate argument $w^{-2}$ of valuation $-8$. Averaging on the fourth unit subgroup leaves $1+Xz^2+Yz^3$ as in [S4-two §4.3](S4-two.md). The same linearization holds with arbitrary residue field by the identical different and second-sum bounds.

Put $p_0=w/(A'+Dw)$. From $z^4+p_0 z^3+p_0=0$ Newton sums give
$$
 N_{H/K}(1+Xz^2+Yz^3)
 \equiv1+(X^4+X+XY)w^2/(A')^2\pmod{w^3}.
$$
Indeed the traces of $z^2,z^3,z^5$ are $p_0^2,p_0^3,p_0^5+p_0^2$, the two second sums of $z^2,z^3$ vanish modulo $w^3$, and the pure fourth-power term is the norm of $Xz^2$. Terms of degree three have zero contribution, by squaring the third elementary sum of $z$ for the pure $z^2$ term and the relation for $z$ for mixed terms. The additive sign at this unit is $\Psi(X/(A')^2)$ from the differential. The exterior factor is one since $\rho$ is quadratic and $\beta(w)^8=1$. For residue size $Q_0$ the normalized sum is therefore
$$
 Q_0^{-1}\sum_{X,Y}\Psi\left(eY+\frac{X^4+XY}{(A')^2}\right)
 =\Psi((A')^6e^4)=\Psi(d).
$$
The sum on $Y$ forces $X=(A')^2e$. This proves the claimed sign and finishes the unequal-level calculations.
