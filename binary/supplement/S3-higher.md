# The third Swan layer in all higher binary power-of-two ranks

Proposed extension for independent review · 30 December 2026

Let $F$ have residue field $\mathbf F_2$. Write $n=2^s\ge16$, $m=n/2$, $h=n/4$. Fix $t$ a uniformizer and $\psi$ of conductor ideal $\mathfrak p$. As in [the rank-eight argument](S3-shallow.md), $W$ denotes the epsilon value at $1/2$ and $\nu_z(t)=z$ an unramified character.

**Claim.** I can match the rank-$n$ Swan-three entries for the unequal power-of-two comparisons. The assignment preserves the specified actions but does not identify which of two self-dual orbits must correspond in a full solution. I keep this choice explicit in §5.

## 1. Arithmetic construction

Work in characteristic two first. Keep the notation $D_j$ for the symplectic Swan-one arithmetic entry of [Wild-route §5](Wild-route.md) in a power-of-two rank $j>1$. The following list generalizes [S3-fields §§1–3](S3-fields.md).

* $H_n$ is $D_n$ in variable $T$ restricted along $T=t^3$.
* $Q_n$ is induced from $D_2$ in variable $u$ on $L_m$, with $u^m=t(1+u)$.
* $M_\pm$ are induced on $L_n$, now $u^n=t(1+u)$, from $\lambda_\pm$ of conductor three with $\lambda_\pm(u)=1$ and $\lambda_\pm(1+u)=\pm\mathrm i$.

For $L_j$ in this list the upper index change beyond $1/(j-1)$ is $x\mapsto jx-1$ by the translation calculation of S3-fields §2. Both of these last permutation breaks are strictly below $3/n$. The inducing breaks are $m(3/n)-1=1/2$ and $n(3/n)-1=2$. All four rows have only break $3/n$. They are irreducible by integrality of Swan and irreducible on wild inertia since $\gcd(3,n)=1$ and $n$ is a power of two.

The first two rows are symplectic. Choose root one by an unramified quadratic twist if needed. They are distinct even up to unramified twist. Indeed the **projective** inertia image of $Q_n$ permutes its inducing blocks as in the action on the roots of $u^m=t(1+u)$. The order of this permutation group is divisible by $m-1$, since over unramified constants the root differences generate a tame extension of that degree. On $H_n$ the odd part of the projective inertia order divides $n+1$ by the explicit Swan-one tower. But $m-1>3$ and $\gcd(m-1,n+1)\mid3$.

Write $v=\pm\mathrm i$ on the last two rows. Their determinant at $t$ is $v^{-1}$ by transfer and the even affine permutations of [Eight-arithmetic §1](Eight-arithmetic.md). The same four-term sum as in S3-fields gives
$$
 W(M_\pm)=-(1+v)/\sqrt2.
$$
Indeed the different exponent is $n$, the inverse polynomial is $X^n+X^{n-1}+t^{-1}$, the three required inverse power traces are one and the permutation induction constant is one. Consequently on twisting by $\nu_z$ with $z^n=v$, the normalized $n$-th power of the root is $v^3=-v$. This distinguishes the last two inertial classes from each other and from the first two, on which that invariant is one. These four exhaust the count by [Geometry-route (1) and §1.3](Geometry-route.md).

## 2. The matrix choices

Repeat [S3-shallow §2](S3-shallow.md) using
$$
 \varpi^n=t(1+a\varpi+\varpi^{n-1}),\qquad B=\varpi^{-3},\qquad a=0,1.
$$
The same minimal stratum has $H^1=J^1=U_K^1U^2$ on the complete ideal chain of $K=F(\varpi)$. With inducing character $\Lambda$ on $K^\times U^2$, put $u=\Lambda(1+\varpi)$, $z'=\Lambda(\varpi)$. Then
$$
 u^2=(-1)^a,\quad (z')^n=u^a,\qquad
 W(\pi)=(-1)^a(z')^3,\qquad W(\pi)^n=u^{3a}.
$$
The inverse polynomial $X^n+aX^{n-1}+X-t^{-1}$ gives traces $(-a)^j$ through $j=3$, and the Godement–Jacquet support remains $B U^2$. For each $u$ all $n$ normalized roots occur once.

To see that $u=\pm1$ do not merge, consider an intertwiner of the inducing characters, hence of their common character on $U^2$. By affine Bruhat decomposition write it between two Iwahori factors as an affine permutation $p$ on the periodically numbered basis, with $p(i+n)=p(i)+n$. The Iwahori equals $U^1$ since the residue units are trivial. The character on $U^3/U^4$ is unchanged by these factors and nonzero on every grade-three slot. A shift $p(i+3)-p(i)>3$ is impossible since the corresponding elementary shear would be sent to $U^4$ after removing the two Iwahori factors, with the characters conjugated accordingly. These differences have average three, so all equal three. Coprimality forces a translation. Removing the corresponding power of $\varpi$ leaves an intertwiner $g\in U^1$. By trace duality on $\mathfrak P^2$ it has $[B,g]\in\mathfrak P^{-1}$. The grade-one coefficients of $g-1$ must therefore be constant along the step-three cycle. Removing a field unit leaves $U^2$. The intertwiner lies in the inducing group itself. Conjugation there preserves the character, proving the distinction even after unramified twist. The other pairs are distinguished by the normalized $n$-th powers above. The matrix count in Geometry-route now gives exhaustion.

## 3. Matrix comparisons

Write $V$ for a normalized rank-$n$ Swan-three row and $A$ for a test of smaller power-of-two rank $r$, Swan $w$. Use $y=w/r$ and $b=3/n$. The levels cannot agree. The target central values on both sides are
$$
 \begin{cases}
 W(V)^r\det A(t^3)&w=0,\\
 W(V)^m & A=D_m\text{ normalized with root one},\\
 W(A)^n & y\ge4/n .
 \end{cases} \tag{1}
$$
For the middle line all translates are understood using the unramified exponent $3m$. On the matrix side $\det$ means center. The pair Swan is $\max(3r,nw)$ by the different levels. The table exhausts the pairs since the only smaller positive level is $1/m$.

Use scalar-class replacement as in [Separated §2](Separated.md) for the tame line. For the deeper tests apply the same proof as Separated §§2–4. Its three strict inequalities hold here:
$$
 (j-1/2)y>\lfloor 3j/n\rfloor,\qquad
 (j-1)y>\lfloor 3j/n\rfloor,\qquad
 \lceil i y\rceil-3i/n>3/n.
$$
The first is for $1\le j\le n$, the second starts at $j=2$, the last is for $1\le i\le r$. The first two follow at $4/n$ by comparison for $j>4$ and integrality for $j\le4$. In the last inequality, $i\le n/4$ gives at least $1/4$, and $i>n/4$ gives at least $i/n>1/4$. Both are strictly above $3/n$. This proves the third line.

For the middle line interchange the roles in that proof with smaller level $1/m$ and deeper level $3/n$. The only nonzero floor for the first two inequalities is now at $j=m$, and $(m-1)3/n>1$. Also
$$
 \lceil 3i/n\rceil-i/m\ge i/n,\qquad
 \lceil 3i/n\rceil-i/m\ge 1-i/m.
$$
Their maximum is at least $1/3>1/m$. This proves the required comparison of the rank-$m$ row to depth zero also when the test has larger rank. The two local coefficient evaluations apply with either order of dimensions, as does the depth-zero replacement in R 18.18. This completes (1) on the matrix side.

## 4. Arithmetic comparisons

The tame comparison follows by [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22). For the positive levels I give the argument first in characteristic two.

### 4.1. The shallower row $D_m$, including $n=8$

Here $n\ge8$, $m=n/2$. On either symplectic lift the central value of the tensor is one by the orthogonal theorem of [Deligne (1.4)–(1.5)](https://publications.ias.edu/sites/default/files/Number26.pdf#page=3), agreeing with the $m$-th power of the standard sign.

For $M_\pm$ restrict $D_m$ to $L_n$. Its break becomes one by $n/m-1=1$. Its last action is scalar since the projective break $1/(m+1)$ becomes $n/(m+1)-1<1$. The last character coincides with $\lambda_\pm^2$, which has break one since it sends $1+u$ to $-1$ and kills $1+u^2 O_{L_n}$. Indeed on a common finite quotient of last break one there is only one nontrivial invariant character of the final group over the binary residue field, by the last-group argument of [Second-layer §1](Second-layer.md). Hence
$$
 Y=D_m|_{W_{L_n}}\otimes\lambda_\pm^2
$$
has all breaks strictly below one, and determinant one since $m$ is even. The desired inducing tensor is $Y\otimes\lambda_\pm^{-1}$. Strict Deligne–Henniart gives $W_{L_n}(\lambda_\pm^{-1})^m$. By duality this equals $W_{L_n}(\lambda_\pm)^m$, since the latter line root is an eighth root of unity and $8\mid2m$. The induction constants cancel against the $m$-th power of the induced standard value. This proves (1) after restoring the normalizing shift as well.

### 4.2. All levels at least $6/n$

Return to $n\ge16$. For $y>6/n$ use strict Deligne–Henniart against $V-n\mathbf1$. Equality has even reduced denominator and is covered by [Eight-arithmetic §4](Eight-arithmetic.md). There is no test level strictly between $4/n$ and $6/n$ for the prescribed ranks since $r\mid m$.

### 4.3. A Swan-one test of rank $h=n/4$

I use the following consequence of the explicit symplectic tower. Over a finite binary constant extension let $D_{h,a}$ be the rank-$h$ Swan-one row in variable $t/a$ as in [Dyadic §2](Dyadic.md). For any determinant-one irreducible input $Z$ of rank $n$ and single break $x<1/(h+1)$,
$$
 W(Z\otimes D_{h,a})=W(D_{h,a})^n. \tag{2}
$$
Here it is enough to take $x=3/n$, for which the strict comparison is $3(h+1)<4h$, true for $h\ge4$.

Pass to $C$ by adjoining $v$ with $v^{h+1}=t/a$. By induction and Deligne–Henniart 4.6 the quotient of (2) over $C$ is the $(h+1)$-st power of the original quotient. The tame permutation determinant is unramified since tame inertia permutes the roots cyclically in odd degree. Its correction cancels since the tensor exponent is $n$ times that of $D_{h,a}$. The quotient over the base field has two-power order by [Deligne–Henniart 4.2](https://publications.ias.edu/sites/default/files/Number43.pdf#page=20) applied to $Z-n\mathbf1$ against $D_{h,a}$. Thus odd-degree descent will suffice.

Over $C$ the tower over enlarged constants has
$$
 y^{h^2}+y=v^{-1},\qquad z^2+z=y^{h+1}.
$$
The translations by $\mathbf F_h$ are maximal isotropic in the projective translation space $\mathbf F_{h^2}$ for the absolute trace commutator form in [Wild-route §5](Wild-route.md). Their abelian preimage has $h$ weight lines, permuted transitively by translations by nondegeneracy. Frobenius preserves the set since it preserves this translation subspace and the central sign. Thus the stabilizer of a line defines a totally ramified extension $M/C$ of degree $h$, and the representation over $C$ is induction from a line $\theta$ over $M$. The inertia action on the lines is the regular translation quotient by $\mathbf F_h$. The only positive break of this permutation action is one, by the simple pole in the displayed equation, and there is no further tame inertia action. Consequently the upper index change to $M$ is the identity up to one and $u\mapsto1+h(u-1)$ above one. This calculation can also be made after the unramified extension splitting the translations.

The inducing character has break two from $(h+1)/h$ over $C$. The restriction of $Z$ to $C$ has break $(h+1)x<1$ and on $M$ still has all breaks strictly below one. Strict Deligne–Henniart against $\theta$ gives the identity on $M$. Induction of this virtual dimension-zero comparison gives (2) over $C$ and hence over the original field.

### 4.4. A Swan-two test of rank $m$

The four torsion-two orbits are induced from tame twists of $D_{h,a}$ over the unramified quadratic field. Apply (2) there to the restriction of $V$, which is still irreducible on wild inertia. The quotient is unchanged by unramified shifts. Variation by a residue twist multiplies it by an odd-order root by Deligne–Henniart 4.6. Both quotients have two-power order by 4.2, so this change is one. Induce in dimension zero.

For the torsion-one orbit use the actual induction of [Eight-arithmetic §1](Eight-arithmetic.md) from $L_m$, with inducing line $\rho=\operatorname{AS}(1/u)$ of break one. Up to unramified shift this is precisely the one remaining orbit. The upper index change at $3/n>1/(m-1)$ gives
$$
 m\cdot 3/n-1=1/2 .
$$
The last group of the restriction of $V$ acts by a single nontrivial scalar character, since it is the same upper group as downstairs where $V$ is irreducible on wild inertia. The determinant is trivial. Apply the half-integral endpoint lemma of [S3-deep-arith §4](S3-deep-arith.md) with $l=1$, $d=n$. This gives $W_{L_m}(V|_{W_{L_m}}\otimes\rho)=W_{L_m}(\rho)^n$, as desired after induction. These are all possibilities at $y=4/n$.

Transfer the finished comparisons at breaks below one using [Dyadic §4](Dyadic.md). The higher-depth strict comparisons use Deligne–Henniart directly over the given field. This proves (1) in either field characteristic.

## 5. What the comparisons determine

On $M_\pm$ use $u=\pm\mathrm i$, respectively. Match $H_n,Q_n$ to $u=1,-1$ respectively as **one choice**, interchangeable on these tests. In every orbit match $W$. The sets of normalized roots agree by §§1–2, and raising an unramified shift to the third power permutes the $n$-th roots of unity. Thus these are bijections respecting unramified twists, with the same pair values by (1). The dual on matrix labels takes $u$ to its inverse, since the linearized character has order two and the inducing character is inverted. On the Weil side the symplectic orbits are self-dual and the two monomial lines interchange. Duality of epsilon factors therefore identifies the representatives as well.

Here are details for field transport. For the equal-characteristic binary field a change of uniformizer acts trivially on the length-one triple, which uses just the residue field and $\mathfrak p/\mathfrak p^2$. Thus it preserves the arithmetic classes under the length-one comparison. The same holds in mixed characteristic, and this gives a consistent convention by transport on isomorphic fields. On the matrix side replace $t$ by $t'$ with $t'/t\in1+\mathfrak p$. Use the companion realizations of $\varpi,\varpi'$ in the numbered power bases. Only the last column changes, by shifts of at least $n+1$, so $\varpi'\varpi^{-1}$ and $(1+\varpi')(1+\varpi)^{-1}$ are in $U^n$. The two inducing groups coincide since each is generated by its prime, its first unit and $U^2$. The two parameters differ by a shift at least $n-3$, so they give the same character on $U^2$. The additive character used there matters only on $O_F$ since $B\mathfrak P^2$ has shifts at least $-1$ and hence integral traces. Its residue sign is preserved. Consequently both labels and the normalized lifts are transported consistently. Finally a wild twist of break $j\ge1$ takes the row to Swan $nj>3$ on both sides. This supplies the truncated action data.

The two choices on self-dual rows really are invisible to the smaller power-of-two tests in (1). This includes all depths of such smaller tests once supplied. It does not imply that the two choices are indistinguishable at intervening ranks, nor that both will survive comparisons with larger rows. In particular I make no claim to have determined the full correspondence by these restricted pair tests.
