# A tensor induction for the rank-four torsion-one row

Arithmetic proof for review · 30 December 2026

I calculate the arithmetic targets of the nine scalar checks in the second bullet of [Standard §4](Standard.md). The calculation applies to every nonarchimedean local field $F$ with residue field $\mathbf F_2$. It uses no Langlands match for these entries. I retain the single-orbit count and the equal-break calculation of [Second-layer](Second-layer.md). The result here is the arithmetic side of the comparisons.

Use a uniformizer $t$, $\psi$ of conductor ideal $\mathfrak p$, root $W$ at $1/2$, and geometric reciprocity. Write $\nu_z(t)=z$ for the unramified character with that value, $\eta=\nu_{-1}$, and $\chi$ for the conductor-two quadratic character trivial at $t$. Let $E/F$ be unramified quadratic, and take the trace additive character over $E$. All determinants are normalized at $t$ unless explicitly stated otherwise.

## 1. Table

Fix the rank-two, Swan-one, determinant-one entry $D$ with $W(D)=1$. Write $T$ for the tame rank-two entry of determinant one. The four rank-two torsion-two Swan-two entries are $S=\operatorname{Ind}_{E/F}\lambda$ with $\lambda(t)=-1$, conductor two and residue unit data not fixed by Frobenius. Specifically
$$
 \lambda|_{[\mathbf F_4^\times]}=\xi,\qquad
 \lambda(1+tx)=(-1)^{\operatorname{Tr}_{\mathbf F_4/\mathbf F_2}(a\bar x)},
 \qquad a\in\mathbf F_4^\times .
$$
Take the two-element orbits of $(a,\xi)$ under simultaneous Frobenius. The last rank-two entry is $D\chi$ of Swan two and torsion one. Indeed twisting back by $\chi$ gives $D$, and the torsion-one count in this rank is one. These entries represent inertial classes.

For each $u$ with $u^4=-1$ there is exactly one normalized rank-four, Swan-two, torsion-one entry $R_u$ with $W(R_u\otimes D)=u^3$. The table is

| Test $B$ | Ordinary conductor of $R_u\otimes B$ | $W(R_u\otimes B)$ |
|---|---:|---|
| $\mathbf1$ | $6$ | $-u^2$ |
| $\chi$ | $8$ | $1$ |
| $T$ | $12$ | $-1$ |
| $D$ | $11$ | $u^3$ |
| $D\chi$ | $16$ | $1$ |
| $S$ (four tests) | $16$ | $W(S)^4=\xi(a)^{-4}$ |

The exponent for the present additive convention is the ordinary conductor minus $4\dim B$. In particular, writing $g=W(R_u\otimes D)$, the first row says $W(R_u)=g^2$ since $u^6=-u^2$. Equivalently the two essential scalar constraints on a centered candidate are $g^4=-1$ and equality of its standard root with $g^2$, in addition to the specified other tests. For the other determinant-one choice $D\eta$ the fourth-row sign reverses, leaving these two constraints unchanged.

## 2. Constructing the underlying orbit

Start over $F=\mathbf F_2((t))$. Take $c\in\mathbf F_4^\times$ of order three. Over $E=\mathbf F_4((t))$ let $A$ be the determinant-one quaternion representation of [Dyadic §2](Dyadic.md) in variable $t/c$. Its two-dimensional alternating form is invariant. The conjugate $A^\sigma$ under Frobenius has variable $t/c^2$. The tensor induction
$$
 R_0=\operatorname{Asai}_{E/F}^+(A)
$$
restricts to $A\otimes A^\sigma$. More explicitly choose a lift $g$ of the nontrivial coset of $W_E$ and let $x\in W_E$ act by $A(x)\otimes A(gxg^{-1})$. Let $g$ act by $v\otimes w\mapsto w\otimes A(g^2)v$. The tensor of the alternating forms is symmetric and preserved. The swap on two two-dimensional spaces has determinant $-1$ and the other operators have determinant one, so $\det R_0=\eta$. The image is finite. As an orthogonal complex representation of a finite group this is realizable over the reals.

Here are details checking that this tensor does not split on wild inertia. Over algebraically closed constants take $v^3=t$ and $\rho^3=c$. The projective wild quotients of the two quaternion entries come from
$$
 y_1^4+y_1=\rho/v,\qquad y_2^4+y_2=\rho^2/v.
$$
Their spaces of Artin–Schreier classes of simple poles are $\rho\mathbf F_4$ and $\rho^2\mathbf F_4$ in coefficient coordinates, by [Wild-route §§4–5](Wild-route.md). They have zero intersection because $\rho$ has order nine. Thus the projective image on wild inertia is the product of the two translation groups. For each factor independently there are operators acting projectively on that factor alone. Lifts of the four translations span $M_2(\mathbf C)$ by the perfect quaternion commutator pairing. Hence on the tensor the wild image spans $M_4(\mathbf C)$.

The last scalar characters at break $1/2$ differ by [Second-layer §1](Second-layer.md) over the residue field $\mathbf F_4$, since the labels are distinct. They have order two. Their product is nontrivial, so $R_0$ has break $1/2$ and Swan two. It is irreducible on wild inertia and therefore has no nontrivial unramified self-twists. This gives the required torsion-one orbit by the count.

For mixed characteristic transfer $R_0$ itself using the [length-one arithmetic equivalence](Binary-transfer.md), as in [Česnavičius–Imai §§2.4–2.11](https://arxiv.org/pdf/1504.02546#page=3). This preserves its finite-group orthogonal representation, unramified determinant, ramification data and root. No transfer of conductor-two characters is used. In either characteristic put $V=R_0|_{W_E}$, which is orthogonal of determinant one.

## 3. Standard sign and the wild character endpoint

By [Deligne (1.4)–(1.5)](https://publications.ias.edu/sites/default/files/Number26.pdf#page=3) applied in characteristic two to $R_0-\eta-3\mathbf1$, and then by transfer, one has
$$
 W(R_0)=W(\eta)=-1 .
$$
The unramified sign is evaluated at exponent $-1$ for this additive conductor. Also $W_E(V)=1$. For instance induction of $V$ gives $R_0\oplus R_0\eta$, whose two roots agree because the standard exponent is two. The unramified induction constant to the fourth power is one.

For a real orthogonal four-dimensional representation $U$ and quadratic line $\alpha$, the splitting principle gives
$$
 w_1(U\alpha)=w_1(U),\qquad
 w_2(U\alpha)-w_2(U)=3w_1(U)w_1(\alpha)+6w_1(\alpha)^2=w_1(U)w_1(\alpha).
$$
This is also $w_2(U\alpha-U)$. Hence $W_E(V\alpha)=1$ for every quadratic line over $E$. Over $F$ we need $U=R_0$, $\alpha=\chi$. In characteristic two the Deligne class vanishes automatically. In mixed characteristic the remaining cup product $\eta\cup\chi$ is zero. Indeed write the field of $\chi$ as $F(\sqrt{b})$. If $v_F(b)$ were odd, scale by a square to valuation one. Then $X^2-b$ is Eisenstein and the different exponent is $2v_F(2)+1$, incompatible with conductor two by the quadratic conductor-discriminant formula. Thus $b$ has even valuation, so is a norm from the unramified quadratic extension. The Hilbert symbol, equivalently the local invariant of this cup product, is trivial. We conclude $W(R_0\chi)=-1$ in both cases.

## 4. Rank-two tests

Since $T$ is tame of trivial determinant, [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) with $T-2\mathbf1$ gives $W(R_0\otimes T)=W(R_0)^2=1$.

The tensor $R_0\otimes D$ is self-dual with trivial determinant, so its root is $\pm1$. Its single break is $3/8$ by [Second-layer §1](Second-layer.md). Replacing $R_0$ by $R_0\eta$ if necessary gives root $+1$, since the pair exponent is three. This choice has no effect on the preceding values or on $V$. It can be selected by a single arithmetic epsilon computation. Since $3/8<1/2$, Deligne–Henniart 4.6 against $\chi$ gives
$$
 W(R_0\otimes D\chi)=W(\chi)^8=1
$$
by quadratic duality.

For $S=\operatorname{Ind}_{E/F}\lambda$ the desired value before normalization is $W_E(V\lambda)$, since the induction constant is raised to the fourth power. Write $\lambda=\alpha\theta$ with $\alpha$ the quadratic line of conductor two having the prescribed last digit, trivial on constants and $t$, and $\theta$ tame of finite order. By §3,
$$
 W_E(V\alpha)=1=W_E(\alpha)^4.
$$
The unramified sign in $\theta$ has no effect on either side, since the twisted exponents are four. For its order-three part, the ratio
$$
 Q(\theta)=W_E(V\alpha\theta)/W_E(\alpha\theta)^4
$$
has order a power of two by [Deligne–Henniart 4.2](https://publications.ias.edu/sites/default/files/Number43.pdf#page=20) applied to $V-4\mathbf1$ against $\alpha\theta$. Here $1/2<1$ and the determinant is trivial. But $Q(\theta)/Q(1)$ has order dividing three by 4.6 for the tame twist of $V\alpha$ and of $\alpha$. Thus $Q(\theta)=1$. As the unramified quadratic induction constant has fourth power one, $W_E(\lambda)^4=W(S)^4$. The rank-one tame twisting element of $\alpha$ is $t/[a]$ modulo principal units by 4.7, so $W_E(\lambda)^4=\xi(a)^{-4}$.

Finally set $R_u=R_0\nu_u$ with $u^4=-1$. This normalizes the determinant, and the four possible choices give all normalized entries. The unramified shift multiplies the preceding roots by $u$ raised to the exponents $2,4,4,3,8,8$, respectively. This proves the table. The orientation of $R_0$ fixes a convenient labeling of the orbit and does not require a predetermined identification with a matrix representation.

## 5. Ancillary classification for arbitrary dyadic residue fields

Here $k=\mathbf F_q$, $q=2^f$, $k_2=\mathbf F_{q^2}$, and $E/F$ is unramified quadratic. Use the absolute trace sign on residues and its trace pullback. Write $D_a$ for a determinant-one rank-two Swan-one entry of label $s=t/[a]$ over the field with the indicated residue, where $a$ belongs to that residue field. Its unramified ambiguity is harmless on wild inertia.

**Claim.** The rank-four, torsion-one, Swan-two inertial classes are indexed by

* unordered pairs $\{a,b\}$ of distinct nonzero elements of $k_2$, stable under $q$-Frobenius, and
* one arbitrary residue character of $k^\times$.

For the split pair use $D_a\otimes D_b$ over $F$. For a conjugate pair use tensor induction from $E/F$ of $D_a$ as in §2. In either case twist by the chosen tame character. The exceptional smaller test of [Second-layer §1](Second-layer.md) has label **$a+b$**. This indexes the test of smaller Swan conductor in the pair table. It does not assert a formula for the standard tame twisting element of the rank-four representation.

### 5.1. Last scalar characters are additive in the label

First work in equal characteristic, allowing a sufficiently large finite unramified extension of the constants. Put $Q=q^2$, $M=Q^3=4^{3f}$, $v^3=t$, and
$$
 Y^M+Y=v^{-1}.
$$
Take constants containing $\mathbf F_M$. For every $a\in k_2^\times$ one can choose $\rho_a\in\mathbf F_M$ with $\rho_a^3=a$, since $3(Q-1)$ divides $M-1$. Set
$$
 y_a=\sum_{j=0}^{3f-1}(\rho_a Y)^{4^j}.
$$
Then $y_a^4+y_a=\rho_a/v$. These are simultaneous projective coordinates for the rank-two parameters in [Wild-route §5](Wild-route.md) with cubic root $v/\rho_a$ of $t/a$. Once $v,Y$ are adjoined, the remaining scalar sign on wild inertia is precisely the Artin–Schreier character of $y_a^3$, by the equation $z_a^2+z_a=y_a^3$ there.

The field generated by $Y$ over the enlarged unramified base contains $v$. Over the cubic field its degree is $M$ by valuations, with uniformizer $Y^{-1}$. All nonidentity translations by $\mathbf F_M$ give difference valuation two on that uniformizer. Thus its sole upper break over the cubic field is one. The cubic step is tame, so the Herbrand function from the base to the field of $Y$ takes $1/2$ to
$$
 \psi_{F(Y)/F}(1/2)=1+M(3/2-1)=1+M/2
$$
with unramified constants suppressed. The base upper group at $1/2$ is contained in the subgroup of the field of $Y$, since the extension has last upper break $1/3$. These are the usual upper subgroup and tower formulas. The tame rotations lift by scaling $Y$ by inverse cube roots of unity.

Expand $y_a^3=y_a y_a^2$. Pole degrees before reduction in $Y$ are $4^i+2\cdot4^j$, $0\le i,j<3f$. Reduction to odd degree divides by the maximal power of two in each degree. The reduced degree is $1+2^{|2i-(2j+1)|}$. The unique largest one is $1+M/2$, from $i=0$, $j=3f-1$. Its coefficient is $\rho_a^{1+M/2}=\sqrt a$, since its square equals $\rho_a^{2+M}=\rho_a^3$. Consequently the last characters $\ell_a$ on the base upper group at $1/2$ satisfy
$$
 \ell_a\ell_b=\ell_{a+b}\qquad(a\ne b).
$$
Indeed the three reduced classes sum to one of strictly lower break, because $\sqrt a+\sqrt b+\sqrt{a+b}=0$. No assertion about their lower digits is needed. For a Frobenius-stable pair $a+b$ lies in $k^\times$, proving the claimed test label.

### 5.2. Distinctness and exhaustion

Over enlarged constants the projective translation spaces have dual Artin–Schreier lines $\rho_a\mathbf F_4$ in the coefficient of $1/v$. These are distinct for distinct $a$. As in §2 any two such lines have zero intersection, giving the independent projective actions and hence wild irreducibility of their tensor. The nontrivial scalar at $1/2$ proves Swan two. Both split and nonsplit constructions are orthogonal, with determinants one and $\eta$ respectively before twisting.

To recover the unordered pair, forget tame twists by restricting to wild inertia. The symmetric form obtained as the tensor of the two alternating forms is unique up to scalar by irreducibility. In two-by-two matrix coordinates its isotropic cone is exactly the set of decomposable tensors, since its quadratic polynomial is a nonzero multiple of the determinant over $\mathbf C$. Its maximal isotropic planes are precisely the two families of spaces $L\otimes V_2$ and $V_1\otimes L'$ for lines $L\subset V_1$, $L'\subset V_2$. Indeed two rank-one matrices sharing neither factor have a sum of rank two. Distinct planes of the same family meet in zero, and opposite families meet in a line. Any intertwiner preserves these intersection dimensions and hence the two families up to exchange. Their action kernels on wild inertia are exactly the two projective kernels of the factors.

Each such kernel recovers its Artin–Schreier line. Over the tame field with algebraically closed constants the degree-four translation extensions are totally wild and their degree-two character classes are simple poles. Their restrictions to wild inertia lose no information, since a difference trivial there is tame and no nonzero simple pole is tame. The lines recover $a,b$ by cubing any nonzero coefficient in each. Thus no two distinct unordered pairs give the same inertial class. The added tame twists are distinct because fourth power on residue characters is bijective and the untwisted determinants are unramified.

There are $(q-1)(q-2)/2$ split and $(q^2-q)/2$ nonsplit pairs. Including the twists gives $(q-1)^3$ classes, exactly the total in [Second-layer §3](Second-layer.md). For fixed $d=a+b\in k^\times$ there are $(q-2)/2$ split pairs and $q/2$ nonsplit pairs by the trace map $k_2\to k$. This independently gives $(q-1)^2$ classes at each exceptional label.

### 5.3. Transfer of the label law

The length-one comparison in [Dyadic §4](Dyadic.md) applies to all the entries above and their tensors. It identifies the unramified subgroups via Frobenius, so the explicit tensor induction action of §2 is preserved. To ensure that the labels over the two fields are measured with a common uniformizer, observe that restricting a rank-two Swan-one row from $F$ to $E$ leaves its label unchanged. Indeed induction back gives $D_a\oplus D_a\eta$. Testing by every tame character downstairs shows that the norm of the upstairs twisting element is the square of the downstairs element modulo principal units. Its leading unit is Frobenius fixed, hence lies in $k$, and the squaring map is injective there.

Use the induced triple comparison on the unramified extension as in [Česnavičius–Imai §§2.6–2.8](https://arxiv.org/pdf/1504.02546#page=4). Relative to any fixed pair of uniformizers, level-one transfer at each residue field scales all residue labels by one common nonzero factor, by the tame-character argument of Dyadic §4. These factors coincide over $k$ and $k_2$ by the preceding restriction check and compatibility of the Weil quotients. A possible Frobenius conjugation over $k$ exchanges the two conjugate labels only. Common scaling and Frobenius both preserve the sum rule. Hence the construction and the exceptional-label statement apply in mixed characteristic too.
