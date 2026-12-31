# The sixteen arithmetic families at Swan five

Local research argument for review · 30 December 2026

I work first over $F=\mathbf F_2((t))$ with constant-coefficient sign and trace pullbacks. Write $W$ for the root at $1/2$, $\eta$ for the unramified sign, $\nu_z(t)=z$, $\epsilon=\exp(2\pi i/8)$, and $\operatorname{AS}(f)$ for the quadratic line of $X^2+X=f$. After making the constructions and calculating the factors below, use [Dyadic §4](Dyadic.md) with the common uniformizer and residue convention. All final entries and tensors in this note have breaks strictly below one. Auxiliary lines of higher conductor are used only in equal characteristic.

## 1. Inventory and phase table

Use $D,D_3,D_4$ of Swan one, determinant and root one, and the quartics $B_*,B_j,P_0$ of [S4-wild](S4-wild.md), with $\det P_0=\eta$. Let $B(v)$ be the cubic of Swan two induced from $w^3=t$, with line $\beta(w)=-1$, $\beta(1+w)=v=\pm i$, $\beta(1+w^2)=-1$. It has determinant one and $W(B(v))^8=1$ by [S3-fields §4](S3-fields.md).

I take the following representatives $X$ before centering.

* $M_{r,h}$ is induced from $u^8=t(1+u)$ by the line $\lambda(u)=1$, $\lambda(1+u)=\epsilon^r$, $\lambda(1+u^3)=(-1)^h$ of conductor five, for $r=1,3,5,7$ and $h=0,1$. Its determinant at $t$ is $\epsilon^{-r}$.
* $N_r$ is induced from $u^8=t(1+u^3)$ by $\lambda(u)=1$, $\lambda(1+u)=\epsilon^r$ of conductor three, $r=2,6$. Its determinant is one.
* Take $L/F$ given by $u^4=t(1+u)$ and induce each binary rank-two Swan-three entry $A$ of $L$, one per inertial orbit. The two $I$ have $\det A=1$. The two $J$ have $\det A=\operatorname{AS}(1/u)$, with value one at $u$. Their induced determinants at $t$ are respectively $1,-1$.
* $H_e$, $e=0,1$, are the two symplectic primitive towers of §2. Choose standard root one in each.

Center each by $\nu_z$ with $z^8=\det X(t)^{-1}$. Then $W=W(X)z^5$. In this note put $G(v)=W(X\nu_z\otimes B(v))/W(B(v))^8$, independent of centered shift. The matrix labels $a,b,U$ predicted by the calculations are as follows, writing $U$ for the unit label to distinguish it from the field variable $u$.

| Source | $a$ | $b$ | $U$ |
|---|---:|---:|---|
| $M_{r,h}$ | 1 | $1-h$ | $\epsilon^{(1+2b)r}$ |
| $N_r$ | 0 | 0 | $\epsilon^{-r}$ |
| $I,J$ | 0 | 1 | $-G(i)^{-1}$, respectively $\pm1,\pm i$ |
| $H_e$ | 0 | 0 | $(-1)^e$ by [the tower comparison](S5-Hc.md) |

The normalized standard invariant is $W^8=U^{5(a+2b)}$. In all cases the cubic quotient is
$$
 G(v)=U^{-1}v^{b-1}(-1)^{b(1+a)}.
$$
I prove the tower comparison at this level in [S5-Hc](S5-Hc.md). The following table applies to **all** rows. Put $R(Y)=W(X\nu_z\otimes Y)/W^{\dim Y}$. For the ranks and representatives here the quotient is unchanged if I use $X$ in both places.

| Test | $R(Y)$ |
|---|---|
| Tame, any rank up to four | $\det Y(t^5)$ |
| $D_3,D_4$ | $1$ |
| $D$ | $U^{-2}(-1)^{a(1+b)}$ |
| $B_j$ | $U^{-2}(-1)^{ab}$ |
| $B_*$ | $(-1)^a$ |
| $P_0$ | $-(-1)^a$ |

The pair Swan for a rank-$m$ test of Swan $s$ here is $\max(5m,8s)$ by unequal breaks. This also gives the exponent for any unramified shifts. Tame replacement follows by [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22), abbreviated DH. Strict twisting gives $D_4$ because $1/4<5/16$.

## 2. Breaks and the primitive groups

For $L$ and the first octic field the permutation breaks and index changes are as in [S3-fields §2](S3-fields.md). For the second octic field the sole positive permutation break is $3/7$. Indeed differences $Z$ between $u$ and another root satisfy
$$
 Z^7=t(Z^2+uZ+u^2).
$$
Every difference has $u$-valuation $10/7$ by the Newton polygon. Over unramified constants containing $\mathbf F_8$, adjoining a seventh root of $u$ splits this equation by simple-root lifting. Conversely the denominator forces degree seven over the octic. In this closure the wild group has order eight and acts regularly on the roots. A nonidentity wild element changes $u^{1/7}$ in valuation four, since the relative change of $u$ has valuation three in the splitting field and the tame seventh root has the same relative change valuation. Hence all positive lower groups through three are the full wild group. The subgroup index change above $3/7$ is $x\mapsto8x-3$. The wild group is elementary abelian by the single lower jump. The full permutation action normalizes the regular wild group and so is affine on three binary coordinates, with trivial determinant as in S3-fields. Thus the two octic determinant formulas follow by transfer.

The upper index at $5/8$ becomes $4,2,3/2$ respectively in the first octic, second octic and quartic fields, exactly the three inducing breaks. Since the group at this index fixes the cosets, the inductions have single break $5/8$. Every constituent must have rank divisible by eight by Swan integrality. Coprimality also forces inertia irreducibility and then wild irreducibility as in S3-fields. There are exactly sixteen inertial families by [Geometry-route §1](Geometry-route.md), with eight centered lifts each.

For $H_e$ use
$$
 v^9=t,\qquad y^{64}+y=v^{-5}+e v^{-32},\qquad Z^2+Z=y^9+e/t .
$$
Over enlarged unramified constants the projective extension has degree 64 and sole positive break five over the $v$ field. Its additive characters have reduced pole terms $\alpha v^{-5}+e\alpha^2 v^{-1}$ for $\alpha\in\mathbf F_{64}$, by tracing the additive equation to degree two. Thus the projective kernels differ between $e=0,1$.

Here the extra term $e/t$ in the central equation is essential. To compute the break set $Y^{64}+Y=v^{-5}$, $T^{64}+T=v^{-1}$, $y=Y+eT^{32}$. Modulo Artin–Schreier differences the central right side becomes
$$
 Y^9+e(T^9+Y^{16}/v).
$$
Indeed the cross terms reduce to $Y T^4+Y T^{256}=Y/v^4$, and adding $v^{-9}$ gives $Y^{64}/v^4$. In the field of $Y$, choose $\pi$ with $Y=\pi^{-5}$. Then $v^{-1}=\pi^{-64}(1+\pi^{315})^{1/5}$ with a compatible constant choice. The pole of $Y^{16}/v$ reduces to order nine, while $Y^9$ has pole order 45. The central sign of the $Y$ tower has break $5+(45-5)/64=45/8$ in the $v$ field. The $T$ tower has break $9/8$. Both projective fields have last break at most five, so the upper subgroup at $45/8$ fixes them both. In their compositum the upper subgroup at $45/8$ in the original $v$ field therefore sees precisely the nontrivial $Y^9$ character and all higher groups are trivial. In particular the central extension above $y$ has degree two.

The wild lifts and their symplectic degree-eight representation are those of [Wild-route §5](Wild-route.md), since translations of $y$ give the same differences of $y^9$ and the same central relation. Tame scaling by $\lambda^9=1$ acts on $y$ by $\lambda^{-5}$ and fixes $Z$. Frobenius squares constants. The intertwiner argument there gives a symplectic lift whose sole break is $(45/8)/9=5/8$. The root is a sign by duality, changeable by unramified sign. The projective tame action is irreducible of order nine. This distinguishes the towers from the induced systems, since a transitive system of four or eight blocks would give a proper nonzero quotient of the elementary projective translations stable under tame action. In fact the translations act transitively on blocks by wild irreducibility and a regular quotient would have order four or eight.

Against $D$ each tower gives root one by the symplectic tensor argument of [Wild-route §6](Wild-route.md). The same argument applies to $D_c$ over the unramified quadratic. For $D_3$ and $P_0$ pass to $v^9=t$. The quotient $R$ then goes to its ninth power, since the tame permutation determinant is unramified and test and baseline have identical exponents. Over the $v$ field choose the maximal isotropic translation plane $\mathbf F_8\subset\mathbf F_{64}$ as in [S3-fields §4.2](S3-fields.md). Frobenius preserves this plane and the eight lines of its abelian preimage are permuted transitively by the translations. Thus the stabilizer of one line defines a totally ramified octic of sole permutation break five. The line has break $5+8(45/8-5)=10$. The two tests have restricted breaks at most $3$ and $9/2$ respectively. Strict twisting applies and gives the determinant multiplier at the original standard exponent 45, by the induction determinant and additive conductor rule. This yields $1$ and $-1$. Both original quotients are signs by duality.

## 3. Unramified quadratic tests

For $B_j$ it suffices to calculate over the unramified quadratic $E$, against its determinant-one quadratic $D_c$ with $c\in\mathbf F_4$ of order three. The desired value is
$$
 \frac{W_E(X_E\otimes D_c)}{W_E(X_E)^2}.
$$
In fact $W_E(X_E)^2=W(X)^4$ by unramified induction, and the residual twists of $D_c$ disappear. To see the latter, $D_c-2$ has virtual determinant one and smaller break than $X_E$. By [DH 4.2](https://publications.ias.edu/sites/default/files/Number43.pdf#page=20) the comparison quotient has two-power order, before and after a cubic twist on $X_E$. Its change has odd order by tame twisting, hence is trivial. The twisting element of $X_E$ on units is Frobenius fixed, so its unit part is one modulo principal units. Upper unramified signs vanish at exponent ten. With $D|_E$ in place of $D_c$ this gives $B_*$, now equal to $R(D)^2$ by the same induction rule. These arguments also justify the use of the quadratic spin comparison in §2.

## 4. The four quartic inductions

Over $L$ there are four rank-two Swan-three families by [Geometry-route §1](Geometry-route.md). Their determinant on units is either trivial or $\chi=\operatorname{AS}(1/u)$ since its break is at most $3/2$. Choose determinant one at the prime $u$. The unramified sign changes the standard root, leaving its square fixed. The determinant of the induction to $F$ now has the stated value by $t=u^4/(1+u)$.

I need the following line models of $A$. For $I$ take either $d=0,1$ in
$$
 s^{-2}+s^{-1}=P/u+d,\qquad P=1,
$$
and induce a line $\mu$ of conductor three with $\mu(1+s)=i$. Choose $\mu(s)$ to give determinant one on $u$. The value at $1+u$ is also correct because $u\equiv s^2\bmod s^3$ and the quadratic permutation line is negative there. These have break $3/2$ by the subgroup formula and hence are irreducible. Their cubic tests below will distinguish them.

For $J$ first construct a lift over $L_3=k((u))$, $k=\mathbf F_8$. Let $P$ be a nonzero element of absolute trace zero, so $P^3=P+1$. Use the same quadratic equation $s^{-2}+s^{-1}=P/u$ and take the following conductor-three line on its field, writing $\Psi$ for the absolute trace sign.
$$
 \mu(s)=\mu(1+s)=1,\qquad \mu|_{k^\times}=1,\qquad
 \mu(1+Xs^2)=\Psi(CX),\qquad C=1+P^{-1}=P^2 .
$$
The prescriptions agree on $(1+s)^2$ since $C$ has trace zero. Extend to the finite unit quotient arbitrarily. The induced $A'$ has sole break $3/2$ and determinant $\chi|_{L_3}$ by transfer, using $u=Ps^2/(1+s)$ and $PC+P=1$.

The projective kernel is cut out by $\operatorname{AS}(P/u)$ and $\operatorname{AS}(P^2/u)$. Indeed on the quadratic subgroup the eigenvalue ratio is $\mu^2/\chi|_{k((s))}$. It has value one at $s$ and simple pole coefficient
$$
 \sqrt C+P^{-1}+\sqrt{P^{-1}}=P+\sqrt P ,
$$
the coefficient of the second displayed character on restriction. Elements outside this subgroup exchange the lines. Thus the projective quotient is a four-group and the kernel is Frobenius stable because $P^4=P+P^2$.

To descend, take the finite set of isomorphism classes with this projective kernel, determinant $\chi|_{L_3}$ and break $3/2$. They are exactly the twists of $A'$ by quadratic characters of break at most one, including unramified characters of order dividing two. Indeed embeddings of a given four-group in $\operatorname{PGL}_2(\mathbf C)$ are conjugate. Diagonalize the first involution, then rescale the exchanging matrix of the second by diagonal conjugation. Thus any other lift differs by a character, quadratic by determinant, and of break at most one by integrality. Conversely such twists preserve all the conditions. The set therefore has size a power of two. Frobenius acts with order dividing three on these classes, so some class is fixed. Choose any such twist by finite enumeration. It extends to $L$ by taking an intertwiner for Frobenius and rescaling its cube to the prescribed third power, possible by irreducibility. Of the three extensions exactly one has determinant $\chi$ since squaring permutes the cubic characters of the quotient. This gives one $J$ and I take its dual for the other. Over $L_3$ both still have the indicated inducing equation, with conductor-three lines having the same last digit by transfer.

Thus with $k=\mathbf F_2$ for $I$ and the larger $k$ for $J$, the line has trivial tame part and
$$
 \mu(1+Xs^2)=\Psi(CX),\quad C=1\ (I),\quad C=1+P^{-1}\ (J).
$$
Indeed the determinant's first digit has coefficient $PC+P$ by transfer. Write $e=0,1$ for $I,J$ respectively. For a quadratic line $\delta$ of break one, over $L$ or its unramified quadratic extension, with coefficient $j$ on the first digit, I obtain
$$
 \left(\frac{W(A\delta)}{W(A)}\right)^2=\Psi(e j^2),                  \tag{1}
$$
using the corresponding restricted $A$ and the absolute sign of the field in question. Here is a direct line proof. Pass to the unramified cubic for $J$, raising the ratio to the third power. The squared ratio has two-power order by DH 4.2 applied to $2\delta-2\mathbf1$ against $A$, so an identity with sign on the right descends. In the inducing field the twist is quadratic of first digit $r=j/P+\sqrt{j/P}$. This also works for $I$ by $P=1$. On the conductor-three line sum the squared ratio is
$$
 \Psi(r^2/C)
 =\Psi\left(j^2(C+1)/(P^2C^2)\right).
$$
Indeed, after averaging the last digit there is one surviving residue unit. On the remaining digit $x$ of $1+xs$ the character has cross term $\Psi(Cxy)$ for translation by $y$, the additive sign is affine, and the twist adds $\Psi(rx)$. Translate by $r/C$ and square to obtain the stated expression since the other factors are signs. The coefficient on the right is zero for $I$ and equals $1/(P(P+1)^2)=1$ for $J$ by $P^3=P+1$.

Self-duality gives $W(A)^2=1$ for $I$. For $J$ use $A^\vee=A\chi$ and (1), giving $W(A)^4=-1$. Thus there are two distinct dual $J$ families, since at fixed determinant duality cannot change a root just by sign in this case. Together with the two $I$ distinguished below these exhaust the four. These statements hold with the trace additive character as well. The induction constant squared is one. This proves the normalized standard invariant. The test $D_3$ restricts tamely over $L$ with trivial determinant by [S4-assembly §3](S4-assembly.md), giving ratio one. Against $D,D_c,P_0$ the restricted break is one. The last scalar can be removed by a quadratic character of break one, leaving breaks at most $1/2$. For $D$ and $P_0$ this is explicit in [S4-wild §1](S4-wild.md), with the remainder for $P_0$ actually of break $1/2$. For clarity, the argument for $D_c$ is as follows. The upper subgroup at one has scalar action and its invariant character agrees with a unique simple pole by the bound of [Second-layer §1](Second-layer.md). Its coefficient $j$ is nonbinary by distinctness from $D$ and compatibility of upper groups above $1/3$. The remainder has projective break at most $1/3$ by restriction, and break strictly below one. A break in $(1/3,1)$ on a rank-two entry could only be $1/2$ by integrality. This weaker bound suffices in every case.

Thus after removing the scalar, strict DH against $A\delta$ gives (1) for the two quadratic tests. The quartic gives the fourth power with an additional sign $-1$ because the unramified determinant is $\eta$ and the shifted exponent of $A$ over $L$ is five (different exponent four and additive ideal $O_L$). This proves all lower ratios.


### 4.1. The cubic test on the quartic inductions

Put $K=L(v)$ with $v^3=u$ and $w^3=t$. Write $q=w/u$. Then
$$
 q^4=w(1+q^3),\qquad q^3=u/(1+u).
$$
The pullback $\beta_K$ is quadratic, since $\beta^2=\operatorname{AS}(1/w)$ and $u/w$ solves $X^4+X=1/w$. The norms of $1+q^j$ for $j=1,\ldots,5$ to the $w$ field modulo $w^3$ are $1,1,1,1,1+w^2$ by determinants of multiplication in the displayed quartic. Its break is five by the subgroup formula. The logarithmic residue rule therefore identifies it up to an unramified sign with
$$
 \operatorname{AS}(q^{-5}+q^{-1})=\operatorname{AS}(v^{-5}),
$$
since $q^{-5}=v^{-5}+v^{-2}+O(v)$ and $q^{-1}=v^{-1}+O(v)$. The value at $q$ is $-1$ for both choices of $\beta$. The pair factor is $W_K(A_K\beta_K)$ by induction, since the induction constant is squared in characteristic two. Its exponent over $K$ is $12+2\cdot2=16$ by the differential $\mathrm dt/t=\mathrm du/(1+u)$. Neither the sign ambiguity nor centering affects the answer.

Over the compositum put $z^3=s$, $a_0^3=P$ in $k$, so that
$$
 v=a_0 z^2(1+z^3+d z^6)^{-1/3},\qquad
 \frac{\mathrm dt}t=H z^8\,\mathrm dz,\qquad
 H=\frac{P}{(1+z^3+d z^6)(1+z^3+(d+P)z^6)} .
$$
Write $B=a_0^{-5}$. The principal part of $v^{-5}$ modulo Artin–Schreier differences is
$$
 Bz^{-7}+ B^{1/2}z^{-5}
 +\big((B(d+1))^{1/4}+B\big)z^{-1}.
$$
The lifted $\mu$ has break six. In the conductor-eight line sum use argument $z^{-16}$. Averaging over $1+z^4O$ leaves the unique unit modulo $z^4$
$$
 V=(B/P)(1+xz+yz^2),\qquad x=C/B,\quad y=B^{-1/2}.
$$
Indeed the four coefficients read on digits $7,6,5,4$ are $B,C,B^{1/2},0$ by residue and tame cubic norm. These must be the first four coefficients of $HV$. The norm of $V$ to the $s$ field is $(B/P)^3(1+Zs+y^3s^2)$, $Z=x^3+xy$. The exterior line factor is trivial because $\mu(s)^{16}=1$ by the determinant on $u$ and the fourth-power bound on unit values.

For $I$ we have $x=y=1$ and $Z=0$. Changing $d$ reverses the simple-pole sign on $V$. The additive sign is unchanged since $H=P+P(P+1)z^6+O(z^9)$. The quadratic induction constant is unchanged since its permutation sign differs by an unramified twist at exponent $4+2=6$. Hence these two real pair roots are opposite. For $J$ compare the two dual lines $\mu,\mu^{-1}$. Their quotient on the norm of $V$ is $\Psi(CZ^2)=-1$ for each of the three $P$ by substitution in $k$ (also checked in [S5a_checks.py](S5a_checks.py)). Thus the quotient of the original pair roots has cube $-1$ by unramified induction. It has two-power order by DH 4.2 applied to $A_K-\mathbf1-\det A_K$ against $\beta_K$, since the remaining quadratic roots are signs. The roots are inverse by duality, hence $i,-i$. This proves the asserted $G$ labels on all four quartic inductions.

## 5. Octic inductions

### 5.1. Standard and both cubic levels

Set $f=1+u^j$ with $j=1,3$ respectively. I give the finite calculation, including a reproducible version in [S5a_checks.py](S5a_checks.py) using the elementary field routines in [s3_checks.py](s3_checks.py). All exponents in the following table are on $\epsilon$, modulo eight. The first phase is before centering. The two cubic quotients include the centering factor.

| Source | $r$ in order | $W(X)$ | $G(i)$ | $G(-i)$ |
|---|---|---|---|---|
| $M_{r,0}$ | $1,3,5,7$ | $6,6,2,2$ | $5,7,1,3$ | $5,7,1,3$ |
| $M_{r,1}$ | $1,3,5,7$ | $5,3,5,3$ | $5,3,1,7$ | $1,7,5,3$ |
| $N_r$ | $2,6$ | $7,1$ | $0,4$ | $4,0$ |

For the standard root use the Tate line sum in [S3-fields §3](S3-fields.md) with conductor $\ell=6-j$ and argument $u^{-5}$, since the additive differential is $\mathrm df/f$. The induction constant is one by the permutation determinant. For the cubic put
$$
 v^3=u,\qquad w=v^8 f(v^3)^{-1/3}.
$$
The $\beta$ pullback has break $16-3j$ by the subgroup rule over the $w$ field. The $\lambda$ pullback has break $15-3j$. Thus take conductor $n=17-3j$ and argument $v^{-16}$ since the additive differential has order $3j-1$. The exterior line factor is trivial since $N_{v/u}v=u$ and $N_{v/w}v=w$. Indeed the cube of the latter norm is $t$. The permutation representation of the compositum is the tensor of the octic and cubic permutations, of trivial determinant. Multiply the resulting phase by $z^{16}$. For $D_3$ compare the lift of $\lambda$ alone to its product with the lift of $\beta^2$. Both sums now use conductor $16-3j$ and argument $v^{-15}$. The two signs from the permutation determinant of the tame cubic and the normalizing twist cancel as in [S3-fields (1)](S3-fields.md). The sums agree in every row.

Here are precise enumeration rules for the last assertions (function `line_values`). At conductor $n$ use all subset products of $1+v^m$, $1\le m<n$, multiplying their inverse character values. Multiply each term by the sign of the coefficient of $v^{n-1}$ in the unit divided by $f(v^3)$. Divide the sum by $2^{n/2}$. For the standard sum replace $v$ by $u$ and $f(v^3)$ by $f(u)$. For the cubic sum the generator norm to $u$ is $1+u^m$ if $3\nmid m$, and $(1+u^{m/3})^3$ otherwise. For its norm to $w$ take the determinant of multiplication modulo $w^3$ on $1,v,\ldots,v^7$, expanding in $w^b v^i$ by successive lowest terms through degree 23. Only $w\bmod v^{24}$ is needed. The standard unit group is enumerated by powers of $1+u$ and, at conductor five, $1+u^3$. These rules give the displayed table and the equalities for $D_3$ by finite addition.

### 5.2. The second octic against the level-half tests

For $N_r$ the restriction of $D,D_c,P_0$ to the octic, with unramified constants as necessary, has break $8/2-3=1$ and projective break at most $1/3$. This uses the unchanged lower indices below $3/7$. As for the quartic field in §4, remove the last scalar by $\delta=\operatorname{AS}(j_0/u)$, with $j_0=1$ for $D,P_0$ and $j_0$ nonbinary for $D_c$. The remainder has break at most $1/2$ by rank-two integrality and for $P_0$ by its tensor description over the unramified quadratic in [R4-arithmetic §2](R4-arithmetic.md).

Strict twisting against $\lambda\delta$ now applies. In the conductor-three sum I have
$$
 \left(W(\lambda\delta)/W(\lambda)\right)^2=\Psi(j_0^2).
$$
Indeed the additive argument can be chosen with unit differential factor one, as the change of scale contributes only a sign to the ratio. On the surviving digit $x$ of $1+xu$, replacing $x$ by $x+j_0$ absorbs the new linear sign by the cross term $\Psi(xj_0)$ of the character, leaving a factor with square $\lambda(1+j_0^2u^2)$. This proves the identity over both residue fields. Thus the two quadratic ratios are $-1$ and the quartic ratio is $-1$ by the unramified determinant at exponent five.

### 5.3. The first octic against the quadratic tests

Use $k=\mathbf F_2,\mathbf F_4$, with $a_0=1,c$ respectively, $d=a_0^2$ and $\delta=1,0$ in the field description of [S3-deep-arith §§1–2](S3-deep-arith.md). Put
$$
 u=d v^3,\quad p=v^8(1+d v^3)^{-1/3},\quad b^2+b=1/p+\delta,\quad
 w=1/b,\quad \pi=v^3(b+v^{-4}+v^{-2}+v^{-1}).
$$
Over $k((v))$ the restricted test is induced from $T=k((\pi))$ by the norm pullback $\rho_T$ of a line on $w$ of conductor three with $\rho(1+Yw^2)=\Psi(Y)$. This quadratic induction has permutation break five. Denote the permutation by $\Theta$.

Write $\lambda_v,\lambda_T$ for the norm pullbacks and use the coefficient
$$
 C=u^{-5}(1+(1+h)u).
$$
It linearizes $\lambda$ against $\mathrm du/(1+u)$ on $1+u^3O$, by evaluation at the third and fourth digits. It also linearizes $\lambda_v$ on $1+v^7O$, by the norm expansion (products of two terms have $u$-valuation at least five). The breaks of $\lambda_v,\lambda_T$ are $12,19$. By tame cubic restriction the ratio to calculate goes to its cube. The permutation determinant is unramified with equal exponents, so cancels. Over the $v$ field induction and strict twisting of $\Theta$ against $\lambda_v$ give the cube
$$
 \det\Theta(C^{-1})\,\frac{W_T(\lambda_T\rho_T)}{W_T(\lambda_T)}.
$$
In the two conductor-twenty sums the differential $\mathrm dp/p$ has order ten and the argument $C$ has valuation $-30$. The exterior factor $\rho_T(C^{-1})$ cancels the permutation determinant since the test has determinant one.

For verification use [S4-wild §3 (1)](S4-wild.md), with $H=\pi^{20}C\,\mathrm dp/(p\,\mathrm d\pi)$. The coefficient of $\pi^{19-m}$ in $VH$ for $10\le m\le19$ is determined by the character on $1+X\pi^m$, for a binary basis of $X\in k$. The unique surviving units $V$ modulo $\pi^{10}$, denominator then numerator, are
$$
 1+a_0\pi^7,\qquad 1+a_0\pi^6+a_0\pi^7+d\pi^9 .
$$
Taking the ratio of the summands gives $\epsilon^{-2r}$ over $\mathbf F_2$ and $\epsilon^{2r}$ over $\mathbf F_4$. For reproducibility, function `doQ` uses the series
$$
 d v=\pi^2+\pi v^3+d^2v^4+v^5+\delta v^6+v^7+O(v^{22}),\quad
 w=v^4/(1+v^2+v^3+\pi v)
$$
from the quadratic equation. Compute modulo $\pi^{40}$. To get the $\lambda_T$ digit reduce in the quadratic basis $1,\pi$ over $v$ and take the norm modulo $v^{13}$, then the cubic norm and the constant field norm if necessary. To get the $\rho_T$ digit take the multiplication determinant modulo $w^3$ using $\pi$ in place of $v$ in §5.1. All units needed here have vanishing $w$ coefficient in this norm. On each surviving $V$ the summand is the inverse line value times $\Psi([\pi^{19}]VH)$. This verifies the two cube values by arithmetic in the indicated finite rings. DH 4.2 gives two-power order before cubing. Thus the ratios are $\epsilon^{2r}$ and $\epsilon^{-2r}$, as in §1.

### 5.4. The first octic against the torsion-one quartic

Over $L=\mathbf F_2((u))$ write $\lambda'=\lambda\operatorname{AS}(u^{-3})$. This changes $(r,h)$ to $(r+4,h+1)$ by logarithmic residue. Hence
$$
 W_L(\lambda')^4/W_L(\lambda)^4=-1
$$
by §5.1. Pass to $K=\mathbf F_8((v))$, $v^3=u$. This raises equal-exponent ratios to their ninth powers. Use [S4-wild §4](S4-wild.md) for the induced description $P_0|_K=\operatorname{Ind}_{N/K}\rho$ from a quartic with permutation break five. In that description the line $\rho'=\rho\operatorname{AS}(v^{-9})|_N$ has break fifteen. The permutation determinant is $\eta$ because translations of $\mathbf F_4$ are even and Frobenius over $\mathbf F_8$ transposes two elements. Also $\det(P_0|_K)=\eta$.

Now $\lambda'_K$ has break twelve and $\lambda'_N$ has break $5+4(12-5)=33$. Let $C'$ linearize $\lambda'_K$ on units of index seven as in §5.3, so its valuation is $-15$ in $K$. It also linearizes $\lambda'_N$ on units of index seventeen. Indeed the trace of the seventeenth ideal lies in the eighth by the different exponent eighteen. In the norm expansion all terms from degree three on have $K$-valuation at least thirteen. The same holds for the second elementary symmetric function. To see it write the quartic prime equation as $\pi^4+(v^4/Z)\pi^3+v/Z=0$ with $Z$ a unit, as follows from the equation for $x$ and $\pi$ in S4-wild. For $\pi^j$, $j\ge17$, its second elementary function is homogeneous of weight $2j$ in the coefficients with weights one and four. It vanishes when the first coefficient vanishes, and parity forces divisibility by that coefficient squared. Its $N$-valuation is therefore at least $2j+30$. For sums, the cross terms are products of traces plus a trace of a product, the latter of $K$-valuation at least $\lfloor(34+18)/4\rfloor=13$.

By induction and strict comparison on $N$ against $\rho'$ and on $K$ against the permutation, the quotient $W_K(\lambda_K P_0|_K)/W_K(\lambda'_K)^4$ equals
$$
 \rho'(C'^{-1})\,\det(\operatorname{Ind}_{N/K}\mathbf 1)(C'^{-1})
 =\det(P_0|_K)(C'^{-1})=-1 .
$$
The twist on $P_0$ has fourth power one. The earlier sign thus gives $R(P_0)^9=1$. DH 4.2 against $P_0-3\mathbf1-\eta$ and the unramified formula give two-power order, proving $R(P_0)=1$.

Together these arguments and [S5-Hc](S5-Hc.md) give the inventory and phases of §1. The ordered pair $G(i),G(-i)$ determines $b$, then $a$ by taking a fourth power, then $U$. The standard root distinguishes the eight centered lifts in each family because $\gcd(5,8)=1$.

