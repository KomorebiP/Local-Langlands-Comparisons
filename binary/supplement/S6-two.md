# Seventy torsion-two arithmetic orbits at rank eight and Swan six

Local research argument for review · 30 December 2026

I work over $F$ with two residue elements. I take $E/F$ unramified quadratic, $k=\mathbf F_4$, $c\in k^\times$ of order three. I first construct the representations in characteristic two with a common uniformizer $t$ and the constant-coefficient additive sign, using its trace pullbacks. The length-one comparison of [Dyadic §4](Dyadic.md) gives the same results in mixed characteristic, since the final representations and their tensors have breaks at most $3/4$. All counts are modulo unramified twist. The construction uses the arithmetic count of [Geometry-route](Geometry-route.md) and local ramification theory.

## 1. Result

Use the tests $R_0,R_1,C_+,C_-$ of [S6-wild §§1–2](S6-wild.md), also denoted $H_0,H_1,A_+,A_-$. The two $R$ are the symplectic towers. The two $C$ are induced from the quartic $u^4=t(1+u)$ by characters of break two taking $1+u$ to $\pm i$ respectively. Thus $C_+^\vee=C_-$ up to unramified twist. Entries in the table are $\operatorname{Sw}_F(X\otimes L)$ for the **ordinary tensor**, so dualizing the test interchanges the final two columns. Add 32 to get the ordinary conductor.

Each row specifies the inducing entry $A$ in $X=\operatorname{Ind}_{E/F}A$. In the first four rows take a nontrivial cubic residue twist of the indicated restriction. In all later rows include every residue twist, counting Frobenius orbits as explained below.

| Inducing family over $E$ | Orbits | $R_0$ | $R_1$ | $C_+$ | $C_-$ |
|---|---:|---:|---:|---:|---:|
| $R_0|_E$ with regular twist | 1 | 18 | 20 | 22 | 22 |
| $R_1|_E$ with regular twist | 1 | 20 | 18 | 22 | 22 |
| $C_+|_E$ with regular twist | 1 | 22 | 22 | 20 | 18 |
| $C_-|_E$ with regular twist | 1 | 22 | 22 | 18 | 20 |
| Other towers $R_{1,e}$ with $e=c,c^2$ | 3 | 20 | 20 | 22 | 22 |
| Other lines on $K_1$ with the same last digit | 3 | 22 | 22 | 20 | 20 |
| $K_c,K_{c^2}$ with matching last character | 12 | 22 | 22 | 22 | 22 |
| All different last characters | 48 | 24 | 24 | 24 | 24 |

There are $22$ orbits in the first seven rows. In particular there are **twelve** cases with a strict reduction by two at every test. The upper characters at $3/4$ alone do not distinguish that row from the six preceding rows.

There are four centered lifts in each orbit, hence 280 in all. The standard value has shift exponent six at additive conductor ideal $\mathfrak p_F$, so it separates the four lifts once the inertial class is fixed. At different levels the pure-break rule gives pair Swan $\max(6r,8w)$ at rank $r$ and Swan $w$. The four indicated tests exhaust equal levels in ranks at most four. I do not identify matrix partners or prove phase equalities here.

## 2. Why rank four over the quadratic field suffices

By Clifford theory the two-self-twist condition is exactly induction from an orbit of size two on inertia-irreducible entries $A$ over $E$. The rank of $A$ is four and its Swan is three. Conversely every such $A$ is irreducible on inertia by coprimality, and then on wild inertia since the tame orbit has odd length dividing four and the stabilizer modulo wild inertia is cyclic on the finite image. Thus on the last upper group the action is by one scalar character. For each test $L$,
$$
 \operatorname{Sw}_F(X\otimes L)
   =2\operatorname{Sw}_E(A\otimes L|_E).
 \tag{1}
$$
This follows directly by restriction to inertia and conjugacy of the two summands. The count over $E$ is $(4-1)^2 4^2=144$ by [Geometry-route (1)](Geometry-route.md), using the arithmetic count at depth strictly less than one. I give models exhausting this number. The characters of $k^\times$ act freely by tame twisting since fourth power is invertible on them. Such twists leave all the Swan computations unchanged.

## 3. Twelve towers before residue twists

For $r\in k^\times$, $e\in k$ take
$$
 v^5=t,\qquad y^{16}+y=r(v^{-3}+e v^{-8}),\qquad
 Z^2+Z=y^5+r^5 e/t.
 \tag{2}
$$
Write $R_{r,e}$ for the corresponding rank-four entry over $E$. The cases $R_{1,0}$ and $R_{1,1}$ restrict the two binary towers. The second parameter $e$ is allowed to lie outside the binary field. The factor $r^5$ in the correction term is important.

After enlarging the unramified constants, the projective translations form $\mathbf F_{16}$ of sole break three over the $v$ field. Indeed trace to each binary quotient gives the reduced Artin–Schreier classes
$$
 (\alpha r)v^{-3}+(\alpha r e)^{1/8}v^{-1},
 \qquad \alpha\in\mathbf F_{16}.
$$
The leading coefficients are distinct. These spaces distinguish $e$ since each leading coefficient has a unique accompanying second coefficient. Tame rotation by a fifth root $\zeta$ sends $y$ to $\zeta^{-3}y$ and fixes $Z$. Translations of $y$ change the central equation by the same polynomial differences as in [Wild-route §5](Wild-route.md) with $h=4$. As there, once the central sign is nontrivial, the group of wild lifts has its irreducible four-dimensional representation with that sign. Its commutator is nondegenerate, and its Frobenius–Schur indicator is negative because six elements of the translation space (including zero) have lifts squaring to the identity. Indeed the square character is the absolute sign of the norm to $\mathbf F_4$. Use the symplectic intertwiners of Wild-route for tame rotation and fourth-power Frobenius. The rotation has a unique such lift of order five, so the Frobenius conjugation relation holds exactly. The resulting representation is irreducible on wild inertia. Its projective image is already full on $G^{3/5}$, and the action above $3/5$ is scalar.

### 3.1. Two central digits

Over common constants set
$$
 Y^{16}+Y=v^{-3},\qquad T^{16}+T=v^{-1},\qquad
 y=r(Y+eT^8),\qquad b=r^5 .
$$
The central right side of (2) is equivalent modulo Artin–Schreier differences to
$$
 bY^5+b^2 e T^5+b^2 e^2 Y^8/v.                            \tag{3}
$$
To check this, the mixed terms $beY^4T^8+beY T^{32}$ reduce to $beY/v^2$. Adding $be/v^5$ replaces $Y$ by $Y^{16}$ in this expression. Taking a square root gives $b^2 e^2 Y^8/v$ since $b,e\in\mathbf F_4$. The pure $T$ term has reduced coefficient $(b e^5)^{1/8}=b^2 e$. 

In the field of $Y$ take a prime $\pi$ with $Y=\pi^{-3}$, choosing the leading root compatibly with
$$
 v^{-1}=\pi^{-16}(1+\pi^{45})^{1/3}.
$$
Then $Y^5$ has odd pole order fifteen, and $Y^8/v$ has reduced pole order five since its only polar term before reduction is $\pi^{-40}$. On the upper groups at indices $x>3$ of the $v$ field the index in the $Y$ field is $3+16(x-3)$. These groups already fix $Y,T$. The $T^5$ character is invisible there, since in the $T$ field it has break five, corresponding to $1+(5-1)/16=5/4$ over the $v$ field. Thus the two relevant upper indices over $v$ and then over $E$ are
$$
 3+(15-3)/16=15/4\ \longmapsto\ 3/4,\qquad
 3+(5-3)/16=25/8\ \longmapsto\ 5/8 .
$$
This proves nontriviality of the central sign and Swan three. The last scalar characters distinguish the three values of $r$ by the distinct coefficients $b$. For equal $r$ and different $e$, the first term of (3) cancels in the product, and the last term retains nonzero coefficient. Hence the whole tensor has break $5/8$ and Swan ten over $E$. For identical towers the tensor has the wild action of the endomorphism representation. It has a single invariant line and fifteen dimensions of break $3/5$, since the lifts of the translations on $G^{3/5}$ span the matrix algebra. The Swan over $E$ is then nine. This establishes all tower-against-tower comparisons.

## 4. Thirty-six monomial families before residue twists

For $j\in k^\times$ set $K_j=E(u_j)$ with
$$
 u_j^4=t(1+j u_j).
$$
Use all the lines $\beta$ of break two on $K_j$ trivial on the prime and on residue units. Specify their top digit by
$$
 \beta(1+x u_j^2)=\Psi(h\bar x),\qquad
 h\in k^\times,\qquad \Psi(z)=(-1)^{\operatorname{Tr}_{k/\mathbf F_2}z}.
$$
For each $h$ there are four choices because the quotient of the first unit group by the second is additive $k$. Put $M_{j,\beta}=\operatorname{Ind}_{K_j/E}\beta$. Changing prime values gives unramified twists, and residue twists are accounted for at the end.

For the ramification calculation let $w^3=t$, choose $\rho^3=j$ in enlarged constants and put $x_j=u_j/(\rho w)$. Then
$$
 x_j^4+x_j=\rho^{-4}/w.
$$
Thus the normal closure has one positive break $1/3$ and the wild action on the four letters is regular by translations. The index change above this break is $4x-1$. Hence the induction has a single break $3/4$ and Swan three, and is irreducible by the denominator of this break. The distinct values of $j$ give distinct kernels of these permutation actions on wild inertia. In fact the simple-pole coefficient spaces $\rho^{-4}\mathbf F_4$ are different, since equality of two such lines implies equality of $j$ after cubing a nonzero coefficient. Distinct simple poles remain distinct on wild inertia, by the impossibility of a tame nonzero simple pole.

### 4.1. Identifying the last character

The last scalar equals that of $C_\pm|_E$ precisely when $h=j$. Here are two ways to see the normalization. The trace differential is $\mathrm dt/t=j\,\mathrm du_j/(1+j u_j)$, so the top digit of $\beta$ is read by
$$
 C_j=(h/j) u_j^{-3}.
$$
The tame ratio in [S6-top §1](S6-top.md) is therefore evaluation at $N_{K_j/E} C_j^{-1}$, of leading unit $(j/h)^4$ since $N_{K_j/E}u_j=t$. The last-character label there is $j/h$, hence equals the fixed binary label one exactly as asserted.

Alternatively take the compositum of the normal closures of $K_j$ and $K_1$ over common unramified constants. Its last positive upper jump over $E$ is $1/3$. Thus the upper group at $3/4$ is already inside its Weil group, at an index corresponding to the second unit digit over each $K_j$. By [Deligne–Henniart 3.8](https://publications.ias.edu/sites/default/files/Number43.pdf#page=18) the norm is the trace on this digit, so the pulled-back characters are read by these same $C_j$ with the common trace sign. The values $u_j/u_1$ have residue one by the fourth-power equations. Consequently the leading coefficients agree precisely when $h/j$ agrees. This also gives three distinct last characters as $h$ varies. The two binary tests have the same last character by the invariant-character bound of [Second-layer §1](Second-layer.md), applied over the binary field to all four tests. This identifies the matching monomial label with the matching tower label.

### 4.2. Comparing lines on the same quartic

Consider first the restriction to $G^{2/3}$, in the upper numbering of $E$. After enlarging constants the field of $x_j$ over the $w$ field is also a tame cubic extension of the field of $u_j$. It has prime $q=1/x_j$ and translations
$$
 q\longmapsto q/(1+\ell q),\qquad \ell\in\mathbf F_4 .
$$
The pulled-back line has break six. Its translate by any $\ell\ne0$ divided by the original line has break five. The arguments at $1+zq^5$ differ multiplicatively by $1+z\ell q^6$ modulo the next digit, and the sixth digit is unchanged. Choosing the residue of $z$ detects the nontrivial leading functional. The index five here corresponds to $2/3$ over $E$, since $(4(2/3)-1)3=5$. Thus the four character weights on $G^{2/3}$ are distinct, and above it the action is scalar. Lines for the same $j,h$ with different first digits induce the same set of weights there, since their quotients have break at most one over $K_j$.

For two lines $\beta,\beta'$ on the same $K_j$ with the same top digit, let $s_1$ be zero if $\beta\beta'$ is tame and one otherwise. The ordinary tensor of the two inductions has Swan over $E$
$$
 4+5+s_1=9+s_1 .                                                 \tag{4}
$$
Indeed project onto $K_j$ using the first induction. The restriction of the second has one summand $\beta'$ and the other three conjugate lines, grouped as in [S5-Q4 §1](S5-Q4.md). After tensoring by $\beta$ the first contributes $s_1$, and each other line has break $5/3$ over $K_j$ by the preceding translation calculation. The factor $\beta\beta'$ has break at most one and cannot change this latter break. The different exponent of $K_j/E$ is four by differentiation, so induction adds $(4+1-4)\cdot4=4$. This proves (4). It also distinguishes the four choices at each top digit even up to tame twists, by testing against the induction of the inverse line.

## 5. Why the intermediate value is eleven

Take two entries over $E$ with the same last character. Suppose one is monomial and the other is either a tower or a monomial from a different $K_j$. I claim the tensor has no $G^{2/3}$-invariants. With a tower the latter acts by a scalar, whereas the four monomial weights are distinct and permuted transitively by wild inertia. If one were the inverse scalar, all would be. With two monomials, a single common weight after inverting one side would force coincidence of the entire two four-element sets by transitivity. In that case the wild permutation kernels on the two sets would agree. They are exactly the kernels on the four corresponding cosets, because the weights are distinct. Section 4 rules out this equality for different $j$.

The entire tensor has break strictly less than $3/4$ by the common last character. The absence of invariants just proved bounds its Swan below by $16\cdot 2/3$, and the strict inequality bounds it above by $12$ exclusively. The only integer in this interval is **eleven**. In fact the action is scalar above $2/3$ on either factor, so the tensor has pure break $11/16$. This also distinguishes the monomial and tower constructions. If the last characters differ, the tensor instead has break $3/4$ and Swan twelve.

## 6. Exhaustion and descent

We have $3\cdot4=12$ towers, $3\cdot3\cdot4=36$ monomials, and three residue twists on each. These $144$ entries are pairwise distinct modulo unramified twist by §§3–5, the different last characters, and the free action on determinants. Hence the count of §2 proves exhaustion.

Use the squaring action of $\operatorname{Gal}(E/F)$ on the labels. Among towers in the binary last-character fiber, $e=0,1$ are fixed and $e=c,c^2$ exchanged. For the monomials in this fiber $h=j$. The fields $K_c$ and $K_{c^2}$ are exchanged. For $K_1$ two of the four lines are the norm pullbacks of the binary lines $\beta_\pm$ defining $C_\pm$. These are distinct on principal units by surjectivity of the unramified norm. Starting from the pullback of $\beta_+$, index the four lines by the additional characters on $1+xu_1$ with sign $\Psi(b\bar x)$ for $b\in k$. Conjugation squares $b$, fixing precisely $0,1$ and exchanging the other two. This also shows that (4) gives nine for opposite binary subscripts and ten for identical subscripts or for the additional pair against either binary test.

Each of the four fixed entries before residue twists gives one orbit after taking the two nontrivial twists. Each exchanged pair gives three, and the two exchanged monomial fields contribute $4\cdot3=12$. These are the $4+3+3+12=22$ entries in the first seven rows. The remaining $144-48=96$ upstairs entries have one of the two other last characters, exchanged by squaring, and give 48 orbits. Applying (1) proves the whole table. This calculation concerns the arithmetic side only. The sets of sizes three, three, twelve and forty-eight still require finer comparisons for an assignment by local factors.

## 7. A further arithmetic invariant on the centered lifts

Let $W$ denote the central epsilon value for the stated additive convention. For each fixed inertial class the four centered values of $W(X)$ are the four roots of the invariant $I=W(X)^4$. Let $\tau$ be the residue twist of the stated inducing entry, trivial on $t$. For the monomials write $q_\beta(j)=\beta(1+j u_j)$. I obtain
$$
 I=
 \begin{cases}
 \tau(r),& R_{r,e}\tau,\\
 q_\beta(j)^3\,\tau(j/h),&M_{j,\beta}\tau.
 \end{cases}                                                     \tag{5}
$$
Centering is understood on the resulting rank-eight induction. In particular the twelve constant-$22$ families split evenly between $I=1$ and $I=-1$. In the constant-$24$ row the twelve towers give the three cube roots four times each. The other thirty-six entries give each of $\pm i$ times each cube root six times.

Here are details fixing the labels and the effects of centering. The last scalar of $R_{r,e}$ agrees with that of the monomial at $h/j=r^5$. To check the coefficient over the field of $Y$ in §3, use a finite enlargement of constants throughout, and $Y=\pi^{-3}$ as there. Its trace additive character has conductor ideal exponent $-44$ by the different of the degree-sixteen extension (sole jump three). The differential $\mathrm dt/t$ has leading term $\pi^{44}\mathrm d\pi$. On the last digit the Artin–Schreier character of $bY^5=b\pi^{-15}$ therefore has linearizing coefficient $b\pi^{-60}$, by the logarithmic residue formula. The lower terms in (3) are trivial there after common restriction. In a common compositum of the projective fields of §3 and the normal closure of $K_j$ the last permutation break over $E$ is at most $3/5$. Thus the norm-trace argument of §4.1 applies to this digit as well. The ratio $u_j/\pi^{20}$ has residue one, since $u_j^4/t$ and $\pi^{80}/t$ do. This identifies the monomial coefficient $(h/j)u_j^{-3}$ with the tower coefficient exactly at $h/j=b$. The label of [S6-top §1](S6-top.md) on the tower is consequently $b^{-1}=r$.

The unramified induction constant to the fourth power is one, so the standard root downstairs is the standard root of the inducing entry. Before residue twist the tower has determinant one and root a sign by symplecticity. For the monomial the permutation determinant is one. Over the four-element residue field the nonzero translations of the four letters are even, and the linear action on the translations is by multiplication in $k^\times$ since fourth-power Frobenius fixes $k$. The determinant on $t$ is consequently $\beta(t)=q_\beta(j)^{-1}$. The standard root of the monomial before centering has fourth power one. Indeed the induction constant squares to one by duality in characteristic two. The line's Tate sum at $C_j$ has a single surviving residue class of units by averaging on the second digit. With the residue one fixed, the second digit cancels between the line and the additive character. The remaining normalized sum is a sum of four fourth roots divided by two, since the principal quotient has exponent four and the prime and residue data are trivial. A Gaussian integer of absolute value two is one of $\pm2,\pm2i$. This proves the fourth-power statement.

A residue twist contributes $\tau(r)^4$ or $\tau(j/h)^4$ to the standard root by the label rule, hence $\tau(r)$ or $\tau(j/h)$ to its fourth power. It leaves the determinant at $t$ unchanged. A centering twist of value $z$ on $t$ contributes $z^{24}=(z^8)^3$ to the fourth power, giving (5).

Finally $q_\beta(j)^2=\Psi(hj^2)=\Psi(h/j)$. Each square root occurs twice among the four choices because the additional first-digit characters separate $j\ne0$. For $K_1$ at $h=1$ both norm pullbacks have $q_\beta(1)=-1$, and both remaining choices have $q_\beta(1)=1$. Thus the first four singleton rows of §1 have $I=1,1,-1,-1$ respectively. Both three-orbit rows have $I=1$. The other multiplicities follow by the free residue choices and Frobenius pairing. These formulas specify the arithmetic targets for the standard factors. They do not supply their comparison with matrix phases.
