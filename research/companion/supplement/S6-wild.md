# The 28 torsion-one arithmetic orbits at rank eight and Swan six

Local research argument for review · 30 December 2026

I construct the orbits and compute the four equal-level pair conductors. I work first in $F=\mathbf F_2((t))$ and use [Dyadic §4](Dyadic.md) for the finished representations and break data in mixed characteristic. All the final representations, duals and tensors have largest break at most $3/4$. I use $\operatorname{AS}(f)$ for the sign of the Artin–Schreier equation with right side $f$. Calculations with an enlarged residue field can always be made over a finite unramified extension. In particular, when computing positive breaks I may discard integral terms of an Artin–Schreier class.

## 1. Result

The rows are indexed up to unramified twist. Write $D$ for the binary rank-two Swan-one parameter and $D(u)$ for the corresponding row over the field of $u$. Three totally ramified fields used separately below are
$$
 L:\ u^4=t(1+u),\qquad L_1:\ u^8=t(1+u),\qquad L_3:\ u^8=t(1+u^3).
$$
Write $\beta$ over $L$ for the conductor-three line with $\beta(u)=1$ and $\beta(1+u)=i$, and $\chi=\operatorname{AS}(1/u)$. The quartic tests are $C_+=\operatorname{Ind}_{L/F}\beta$, $C_-=\operatorname{Ind}_{L/F}\beta^{-1}$ and two symplectic towers $R_0,R_1$ specified in §2. The $\pm$ subscripts are literal, so $C_+^\vee=C_-$. The entries are $\operatorname{Sw}(X\otimes Y)$, **without dualizing the test**. Add 32 to obtain ordinary conductors.

| $X$ | Orbits | $R_0$ | $R_1$ | $C_+$ | $C_-$ |
|---|---:|---:|---:|---:|---:|
| $R_0\otimes D$ | 1 | 19 | 20 | 22 | 22 |
| $R_1\otimes D$ | 1 | 20 | 19 | 22 | 22 |
| $\operatorname{Ind}_{L/F}(\beta D(u))$ | 1 | 22 | 22 | 20 | 19 |
| $\operatorname{Ind}_{L/F}(\beta\chi D(u))$ | 1 | 22 | 22 | 19 | 20 |
| $\operatorname{Ind}_{L/F}(\beta V)$, $V$ rank two of Swan three | 4 | 22 | 22 | 21 | 21 |
| $\operatorname{Ind}_{L_3/F}\lambda$, line of conductor four | 4 | 21 | 21 | 22 | 22 |
| $\operatorname{Ind}_{L_1/F}\lambda$, line of conductor six | 16 | 23 | 23 | 23 | 23 |

Every row admits eight lifts with prescribed determinant at $t$. Each has an odd pair Swan, hence that pair's root distinguishes its eight such lifts since the unramified shifts multiply the root by a faithful power of the eighth root of unity. This does not determine the starting root. Also, the conductor vectors leave three sets of sizes four, four and sixteen unresolved internally. I make no matrix matching or epsilon-identity claim here.

For the ramification arguments I use the following two facts. If $B$ is scalar on the upper groups $G^s$ for $s>b$ and $A$ is irreducible, the invariant space of $A\otimes B$ at each such index is either zero or the full tensor. Indeed the matching scalar weight on $A$ is Weil stable. In particular once there are no invariants at some index above $b$, the tensor has a sole break. Also, if $A\otimes B^\vee$ has all breaks strictly below the pure break of $B\otimes T$, then $A\otimes T$ has that pure break. It occurs as a summand of the product with the two $B$ factors, which has the asserted break. I use the same observation with the roles of the two tensors exchanged.

## 2. Four quartic tests

For $e=0,1$ use
$$
 v^5=t,\qquad y^{16}+y=v^{-3}+e v^{-8},\qquad Z^2+Z=y^5+e/t.
$$
The projective translation coordinates have sole break three over the $v$ field. Indeed for $\alpha\in\mathbf F_{16}$ their quadratic classes have pole terms
$$
 \alpha v^{-3}+e\alpha^2 v^{-1}.
$$
These span four binary dimensions and are distinct spaces for the two $e$. The tame scaling $v\mapsto\zeta v$, $\zeta^5=1$, acts on $y$ by $\zeta^{-3}$ and fixes $Z$. The translations and their central sign have the same equations on differences as the degree-four tower of [Wild-route §5](Wild-route.md). Once the central sign is nontrivial, the same intertwiner construction gives the symplectic lift $R_e$ since tame order is odd and Frobenius squares the constants. The lifts of the translations span the full matrix algebra. In particular $R_e$ remains irreducible on $G^{3/5}$, and is scalar above this group.

Here is the central calculation, including the difference between the two towers. In a common extension put
$$
 Y^{16}+Y=v^{-3},\qquad T^{16}+T=v^{-1},\qquad y=Y+eT^8.
$$
The central class reduces to
$$
 Y^5+e(T^5+Y^8/v).
$$
Indeed the cross terms reduce to $Y(T^2+T^{32})=Y/v^2$. Adding $1/t=v^{-5}$ changes this to $Y^{16}/v^2$, whose square-root representative is $Y^8/v$. The extension of the $v$ field defined by $Y$ has break three and degree sixteen. Taking $Y=\pi^{-3}$ gives $v^{-1}=\pi^{-16}(1+\pi^{45})^{1/3}$ up to compatible choice of constants. Thus the pole of $Y^8/v$ has order forty, reducing to exactly five. The upper index over the $v$ field is $3+(5-3)/16=25/8$. The pole of $Y^5$ has order fifteen, giving $3+(15-3)/16=15/4$. The $T^5$ class in the other tower lasts only to $1+(5-1)/16=5/4$. In comparing these characters, both projective fields are fixed by the upper groups above three. Thus the two larger indices computed separately are actual indices for the central restrictions on those groups, with no loss on the compositum.

After division by five the towers both have break $3/4$, and their product has sole break $5/8$ by cancellation of $Y^5$ and survival of $Y^8/v$. This proves nontriviality, irreducibility and distinction as claimed. Also $\operatorname{End}(R_e)$ consists of the invariant line and fifteen dimensions of break $3/5$, since only scalars commute with the action at that group.

The other two tests $C_\pm$ have break $3/4$ by the quartic index change $s\mapsto4s-1$ above $1/3$. They are irreducible by Swan integrality, and irreducible on wild inertia by coprimality as in [S3-fields §2](S3-fields.md). Their last projective break is $2/3$. More explicitly put $w^3=t$ and $x=u/w$. On the splitting field $x^4+x=1/w$, and the prime $q=1/x$ is changed to $q/(1+a q)$ by a nonzero translation $a\in\mathbf F_4$. The pullback of $\beta$ has break six there. The two arguments $1+q^5$ and $1+(q/(1+a q))^5$ differ by a factor $1+a q^6$ modulo the seventh digit, with the analogue for a residue multiple of $q^5$. They agree to the necessary precision at the sixth digit. Thus different conjugates differ by a line of exact break five, giving $5/3$ over $L$ and $(5/3+1)/4=2/3$ over $F$. The argument with residue multiples uses the nondegenerate trace pairing. The two choices $\beta,\beta^{-1}=\beta\chi$ stay distinct on wild inertia at identical translates and differ by a lower-break twist, so the inductions are distinct. In particular
$$
 C_+|_{W_L}=\beta\oplus\beta T_3,\qquad T_3\text{ of rank three and pure break }5/3,
$$
as in [S5-Q4 §1](S5-Q4.md). By [Geometry-route §1](Geometry-route.md) the four quartic orbits exhaust the tests of Swan three.

The product $C_\pm\otimes R_e$ has no invariants at $2/3$ because $R_e$ is scalar there and $C_\pm$ is not. The last characters at $3/4$ cancel by the common binary last-character argument of [Second-layer §1](Second-layer.md). Indeed in a common finite quotient the last group is central in wild inertia and there is at most one nontrivial invariant character on it. The tensor has a sole break and its Swan lies in $[16(2/3),12)$, hence is eleven. Its break is $11/16$.

## 3. The two tensor rows and the six quartic inductions

The tensor $R_e\otimes D$ is irreducible on wild inertia. The commutant at $3/5$ consists of endomorphisms of the second factor since $R_e$ remains irreducible there and $D$ is trivial there. Further commuting with all of wild inertia leaves only scalars. The break is $3/4$. Against $R_e$ the Swan is $1+30(3/5)=19$ by the endomorphism calculation. Against the other tower and against $C_\pm$ the pure breaks $5/8$ and $11/16$ exceed the break of $D$, giving twenty and twenty-two.

Now take $V$ over $L$ wild-irreducible of rank two and break strictly below $5/3$. There are exactly six such orbits, one each at Swan one and two and four at Swan three by [Geometry-route §1](Geometry-route.md). They are $D(u)$, $D(u)\chi$ and the four entries of [S5-arith §4](S5-arith.md). The induction $X_V=\operatorname{Ind}_{L/F}(\beta V)$ has pure break $3/4$. On $G^{2/3}$ its four weights are the distinct translates of $\beta$, with multiplicity two, since $V$ is trivial at the corresponding index $5/3$. Wild inertia is transitive on the cosets, and the wild inertia of $L$ acts irreducibly on the marked weight space. Thus $X_V$ is irreducible on wild inertia. A Weil isomorphism up to unramified twist must match the marked $\beta$ space on restriction to $W_L$ and hence the corresponding $V$ up to unramified twist. Conversely each unramified shift on $L$ comes from $F$ by total ramification.

By projection and the different exponent four, induction adds eight to the Swan of the rank-eight inducing tensor against either $C$ test. Thus
$$
 \operatorname{Sw}(X_V\otimes C_-)=8+\operatorname{Sw}(V)+6(5/3)=18+\operatorname{Sw}(V),
 \qquad
 \operatorname{Sw}(X_V\otimes C_+)=18+\operatorname{Sw}(V\chi).
$$
Here the three-dimensional summands divided by the indicated line have break $5/3$ in both dual tests. The twist by $\chi$ exchanges the first two families and preserves Swan three on the others. Both tensor products are trivial above $2/3$ by the common scalar action of the four translates there, with inversion on the dual. Against $R_e$ the break is therefore $11/16$ by §1, using $C_+\otimes R_e$ as the higher tensor.

## 4. The two octic fields

For $j=1,3$ use $L_j$ as in §1. Their permutation breaks are $j/7$ and changes above them are $s\mapsto8s-j$ by [S5-arith §2](S5-arith.md). Use $\lambda$ of conductor $7-j$, trivial on $u$. This gives pure break $3/4$ for $X_\lambda=\operatorname{Ind}_{L_j/F}\lambda$. The line $\operatorname{AS}(u^{-(6-j)})$ serves as a base, and all other choices are obtained by multiplying by lines of break at most $5-j$. The binary unit quotients thus give sixteen choices for $j=1$ and four for $j=3$.

**First octic.** With $v^7=t$ and $x=u/v$ the splitting equation is $x^8+x=1/v$. The base class is $(x^7+1)^5$, reducing to $x^{35}+1$ since $x^{28}$ reduces to $x^7$. Under a nonzero translation $x\mapsto x+b$ the difference has reduced pole exactly 33. The term in degree 34 reduces to 17 and the coefficient of degree 33 is $b^2$. All other inducing twists have break at most 28 in the splitting field. Hence the last projective index is $(1+(33-1)/8)/7=5/7$.

**Second octic.** The splitting field over sufficiently enlarged constants has prime $\pi$ with $\pi^7=u$. At each other root $u'=u(1+\pi^3 B)$ the difference equation gives
$$
 B^7=(1+\pi^3B+\pi^6B^2)/(1+\pi^{21}),\qquad
 B=b+b^2\pi^3+O(\pi^6),\quad b\in\mathbf F_8^\times.
$$
Consequently the difference of the base classes
$$
 \pi^{-21}((1+\pi^3B)^{-3}+1)
$$
has poles eighteen and fifteen with nonzero coefficients $b,b^2$. Indeed the coefficient of the square term in the binomial series is zero. The leading pole reduces to nine. This gives exact reduced pole fifteen, above the bound fourteen for all lower twists. The last projective index is $(3+(15-3)/8)/7=9/14$.

In both cases all translates are thus distinguished on wild inertia of the splitting field, even for different choices of the line. At the identical translate distinct lines have different wild restrictions because the splitting extension over $L_j$ is tame after enlarging constants. Transitivity gives wild irreducibility, and the disjoint weight sets give mutual distinction for that field. For the first octic every quartic test is scalar at $5/7$, whereas the octic is nonscalar. The binary last characters cancel at $3/4$. Thus there is a sole break, and the Swan is the unique integer in $[32(5/7),24)$, namely 23.

## 5. The second octic and the primitive quartics

To obtain the precise index here, restrict $R_0$ of §2 to $L_3$ and twist by the inducing line. For the base line adjoin $s^5=u$, and take
$$
 v=s^8(1+s^{15})^{-1/5},\qquad
 v^{-3}=s^{-24}+s^{-9}+O(s^6).
$$
Write $y=U^8+B$, where
$$
 U^{16}+U=s^{-3},\qquad B^{16}+B=s^{-9}+O(s^6)
$$
with the error chosen to make the displayed substitution exact. These projective fields have breaks three and nine over the $s$ field by their simple additive equations and the odd leading poles. The twisted central class reduces as follows modulo integral terms:
$$
 y^5+s^{-15}\ \sim\ U^5+B^5+s^{-3}B^8 .
$$
Indeed the cross terms reduce to $(U^{32}+U^2)B=s^{-6}B$. Adding $s^{-15}$ gives $s^{-6}B^{16}$ modulo integral terms, and one Artin–Schreier reduction gives the last term displayed.

In the field of $B$ take $B=\pi^{-9}$. Then $s^{-1}=\pi^{-16}(1+O(\pi^{135}))$ with compatible constants, by substituting in its equation. Thus $s^{-3}B^8$ has only the pole of order 120 before reduction, of reduced order fifteen. Its upper index over the $s$ field is $9+(15-9)/16$. The $B^5$ term instead has pole 45 there, giving $9+(45-9)/16=45/4$. The $U^5$ term lasts only to $15/4$. The largest index is above both projective breaks so its nontrivial scalar survives on the common upper group. Consequently $R_0|_{W_{L_3}}\lambda$ has pure break $9/4$ after descending the tame quintic. The other inducing choices differ by breaks at most two and leave this unchanged.

Induction from $L_3$ has Swan increment $3\cdot4=12$ here. Hence $\operatorname{Sw}(X_\lambda\otimes R_0)=12+4(9/4)=21$. Its break is purely $21/32$ by the subgroup index formula, since $9/4$ is above the permutation threshold transported to $L_3$. As $5/8<21/32<11/16$, the products with $R_1$ and $C_\pm$ have respective breaks $21/32$ and $11/16$ by §1. This yields the final missing conductor vector.

All rows are distinct by the table and the within-family arguments. They exhaust the $2^5-2^2=28$ torsion-one orbits by [Geometry-route §1](Geometry-route.md). Every test and row has pure break $3/4$ before tensoring, and the Euler factors of all the tabulated pairs are one by unequal ranks and irreducibility.
