# A source missed by every summand

The following obstruction works even if every choice of depth, twist, terminal character, comparison map and summand remains free in XII–XIII. It tests two rank-one twists directly. The field and the original group action come from Research VI, §3 (earlier working file). Here the issue is H5 itself, even with arbitrary represented comparison maps.

## 1. A direct two-twist obstruction

Suppose $n=2$. Write $\eta$ for the unramified quadratic character of $F^\times$. Every representation in our family is fixed by $\eta\circ\det$, because this character is one on $F^\times K$. Consequently the two matrix epsilon factors for any character $\alpha$ and $\eta\alpha$ are equal as functions of $s$.

If $\rho\otimes\alpha$ has odd Artin conductor, its two Weil epsilon factors are negatives of each other by the unramified twist rule. The correction for the additive character is even in dimension two. Epsilon factors are nonzero. This proves failure on at least one of the two twists **without invoking any correspondence**. It proves failure on any other characterizing family as well, by uniqueness and established compatibility. The scalar contradiction is two_twists (earlier working file). The identification of the two sides is ordinary mathematics.

More generally, an order $n$ unramified self-twist forces $n$ to divide $a(\rho\otimes V)$ for every tested Weil twist $V$ for which we also test the corresponding unramified translate on both sides. Here the matrix-side test must pair an actual twist representation with its unramified translate. This follows by the same rule since $n$ divides the dimension of the tensor product. It is a necessary filter. It need not select a candidate.

## 2. A rank-two source of conductor three

Take $F=\mathbf F_2((t))$, let $c\in\mathbf F_4^\times$ have order three, and over the extension of constants take
$$s_0^3=t,\qquad y^4+y=s_0^{-1},\qquad z^2+z=y^3.$$
The successive ramified degrees are $3,4,2$, forced by the denominators of the valuations at each step. The normalized final valuations of $y,z$ are $-2,-3$. Over $\mathbf F_4((s_0))$ the eight maps
$$T_{a,b}:(y,z)\longmapsto(y+a,z+a^2y+b),\qquad
 a,b\in\mathbf F_4,\quad b^2+b=a^3$$
form $Q_8$. The square for every $a\ne0$ is the central sign $T_{0,1}$, also the commutator for distinct nonzero labels. An element $u$ of order three sends $s_0$ to $cs_0$ and $y$ to $c^{-1}y$, fixing $z$ and the constants. It rotates the noncentral pairs. The involution $v$ squaring the constants fixes $s_0,y,z$ and inverts $u$. These give all $48$ automorphisms by counting their actions on the successive generators.

Extend the faithful two-dimensional complex representation of $Q_8$ to this group. Uniqueness of the irreducible representation with that central sign gives implementers for both automorphisms. There is a unique determinant-one implementer of $u$ with cube one, by changing the sign after determinant normalization. Scale the implementer of $v$ to square one. The conjugation relation follows from the uniqueness for the inverse rotation. The resulting Weil representation $X_0$ is irreducible even on wild inertia and has trivial determinant on inertia.

The element $y/z$ is a uniformizer. The difference under $T_{a,b}$ has numerator $az-a^2y^2-by$ and denominator $z(z+a^2 y+b)$. For $a\ne0$ the unique lowest numerator valuation is $-4$, giving difference valuation two. For the central sign the valuation is four. The other inertia elements have valuation one by the nontrivial action of $u$ or $u^2$ on the leading digit. The lower ramification group orders starting at zero are therefore $24,8,2,2,1$. Every nontrivial group in this list contains the sign, so there are no invariants. Hence
$$\operatorname{Sw}(X_0)=2(8+2+2)/24=1,\qquad a(X_0)=3.$$
The two positive upper jumps are $1/3$ and $1/2$. The nonzero symplectic label quotient $Q_8/Z(Q_8)$ disappears at the first one.

Thus for **every** scalar twist $\rho=X_0\otimes\nu$ use $\alpha=\nu^{-1}$ in §1. The obstruction holds on this entire line of sources. Changing the carrier size cannot repair it.

## 3. A matched finite datum with actual arithmetic lifts

Here is an explicit version where even the finite scalar images agree. We specify the marks to avoid assuming an independent choice of native positions. The scope is the supplied represented H1–H4 data in [Paper XI](https://github.com/KomorebiP/The-Komorebi-Program/blob/f8291c47d045467c90bdf3e0729cfe6054466ea6/papers/paper-xi/current/publication/source/traditional/Paper_XI_Traditional_Final.tex#L1836-L1865).

Use the unramified quadratic matrix field $E=\mathbf F_4((t))$. Write $A$ for multiplication by $c$. Take $D=r=1$, $m=2$, $N=3$, with additive character reading the $t^{-1}$ coefficient. Use the type from Classification (earlier working file) with
$$\tau(1+t)=i,\quad \tau(1+tc)=1,\quad
 \tau(1+t^2 e)=(-1)^{\operatorname{Tr}_{4/2}(ce)},\quad
 \tau(c)=1,\quad \tau(t)=\det X_0(t).$$
It is trivial on $U_E^3$. These specifications agree on squares, as checked also in the example (earlier working file). On $K_2$ the scalar character before any correction is $\theta_0(1+t^2Y)=(-1)^{\operatorname{tr}(A\bar Y)}$. On $H_1=U_E^1K_2$ extend it by $\tau$. The containing group is $J_1=K_1$ and $J_1/H_1=M_2(\mathbf F_2)/\mathbf F_4$. Both are actual arithmetic subgroups.

Take a character $\lambda$ on $F^\times$ trivial on $t$ with $\lambda^2=\tau|_{U_F^1}$ on the units. More precisely choose $\lambda(1+t)=\exp(2\pi i/8)$ and $\lambda(1+t^3)=1$ modulo $U_F^5$. The two generators have orders eight and two, with independent cyclic subgroups, exhausting this order-sixteen quotient. Thus $a(\lambda)=5$. Choose $\nu$ trivial on $t$ of order sixteen on $U_F^1/U_F^9$, primitive on $1+t$. It exists because $1+t$ has order sixteen and the whole quotient has exponent sixteen. Extend the cyclic character in the finite abelian group.

Use $\rho=X_0\otimes\nu$ and twist the arithmetic type by $\chi\circ\det$ with $\chi=\nu/\lambda$. The center is exactly $\det\rho$, on units by $\tau\chi^2=\nu^2$ and at $t$ by construction. Write $\theta=\theta_0(\chi\circ\det)$ on $H_1$. Its image is $\mu_{16}$, the sixteenth roots of unity. Indeed the norm of $1+tc$ is $1+t+t^2$, whose eighth power equals $(1+t)^8$ modulo $t^9$. The eighth powers of the other contributions to $\theta$ are one.

**Check of the simple character.** The quotient above also comes from an actual maximal simple character. Here is the verification using [Mayeux–Yamamoto, §2, Definitions 2.3, 2.10, 2.12 and Lemma 2.11](https://arxiv.org/pdf/2112.12367#page=7). This uses the preliminaries on simple strata only. Put $\mathfrak A=M_2(O)$ and $\psi_1(x)=\psi(t^{-1}x)$, trivial on $tO$. The character $\chi$ has conductor nine. Write $\chi(1+x)=\psi_1(\gamma x)$ on $t^5 O$ with $v(\gamma)=-8$ by additive duality. Put $B=\gamma I+t^{-2}A$. This is the stratum parameter for the twisted character, distinct from the untwisted residue parameter.

We have $F[B]=E$, $v_{\mathfrak A}(B)=-8$, and $E^\times$ normalizes $\mathfrak A$. Its critical exponent is $-2$. Indeed the commutator $[B,X]=t^{-2}[A,X]$ lies in $t^{-2}\mathfrak A$ for every integral $X$. Membership in $t^{-1}\mathfrak A$ forces $\bar X$ into the field centralizer, exactly the reduction of $O_E$. These two tests give the last index at which the commutator lattice is not contained in $O_E+t\mathfrak A$. Thus $[\mathfrak A,8,0,B]$ is simple with defining sequence ending in $[\mathfrak A,8,2,\gamma I]$, since the difference has valuation $-2$ and the latter parameter is scalar. The centralizer order $O_E$ is maximal.

The group formulas give $J^1=U_E^1K_1=K_1$ and $H^1=U_E^1 K_2$. At the scalar step $\chi\circ\det$ on $K_2$ is a simple character of index one. It factors through determinant and agrees on $K_5$ with $\psi_1(\operatorname{tr}(\gamma Y))$ on $1+Y$ by linearization. At the preceding step one multiplies this restriction on $K_2$ by $\psi_1(\operatorname{tr}(t^{-2}AY))$, exactly $\theta_0$. The extension $\theta$ to $H^1$ is invariant under $E^\times$ by trace invariance and the commutativity of field units. The reduced norm condition in the centralizer is automatic because that centralizer is $E$. This verifies the defining conditions including the determinant correction.

For explicit plane lifts let $R$ be the binary Frobenius matrix on $\mathbf F_4$, and take $1+tR$ and its two conjugates by $A$. The three labels are the three nonzero elements of the quotient since the endomorphisms are the direct sum of multiplication maps and multiples of Frobenius. Multiply each lift by the same field unit in $U_E^2$ whose norm cancels its determinant $1+t^2$. The norm exists by the digit argument of Selection (earlier working file). The new lifts have determinant one and still rotate cyclically. Their squares have $\theta$-value $-1$ since $R^2=1$ and $\operatorname{tr}A=1$. The commutator of two distinct lifts also has value $-1$, by the nondegenerate alternating pairing on the plane. The product of the three lifts is in $K_2$ since the three leading matrices add to zero. It has determinant one, hence acts by a sign. Thus they generate a quaternion subgroup in $J_1/\ker\theta$. Together with the scalar image they give exactly
$$J_1/\ker\theta\simeq (Q_8\times\mu_{16})/\langle(-1,-1)\rangle.$$

On the source side the image of wild inertia has the same description. In an upper group strictly between $1/3$ and $1/2$, $X_0$ is scalar with values in the signs. By the ramification theorem of local reciprocity, $\nu$ still has full image there. Multiplying a primitive sixteenth root by a sign preserves its order. Thus all scalars are already present, and the quotient by them is the quaternion plane. The filtration on labels has one drop at $1/3$. The remaining groups act scalarly and their characters are retained. More explicitly the central image on $1/3<u\le1$ is all of $\mu_{16}$, and for $u>1$ it is $\nu(U_F^{\lceil u\rceil})$.

Identify scalars identically and match the cyclic triples on the two sides. Changing all three lift signs together matches their triple product. This gives an equivariant extension isomorphism with all square values. The order-three tame phase on the arithmetic type is the determinant-one choice since its trace at $A$ is $-1$ and $A^3=1$. On the source the order-three lift may be chosen in the finite inertia image, with scalar character trivial on its odd-order subgroup. The faithful two-dimensional representations now agree by the central sign and the normalized rotation. The type occurs in the identity coset of its induction. This supplies a marked plane, its central values, the tame action and the phase on the selected subspace. Take the singleton transport with identity maps. For deeper scalar groups use the indicated scalar subgroups of the extension. The full compact type and scalar completion are retained for recovery.

The choices specify the intrinsic group filtration on the source and a supplied type-side quotient with compatible markings. There is no requirement here that a positive upper jump equal an independently prescribed congruence depth, or that these marks come from a canonical rule for every source. A separately restricted class of admitted atoms must be checked against its own definition.

## 4. A single failed twist for the entire family

The functional comparison is stronger than the fixed-value contradiction in §1. At $\nu^{-1}$, the source has conductor three. Every candidate in the family has even conductor at this twist. In fact, writing $\nu'$ for its own determinant adjustment, Direct (earlier working file) gives $2\max(N,a(\nu'/\nu))$. Thus this one test fails as an identity of meromorphic functions for every candidate. Equivalently the unramified quadratic self-twist makes the matrix epsilon function invariant under translation by $i\pi/\log 2$ in $s$, whereas the Weil function changes sign.

The preceding candidate belongs to the $N=3$ family and the multiplicity calculation (earlier working file) places it over the chosen terminal character. Test it at $\nu^{-1}$. On the source side this leaves $X_0$ of conductor three. On the arithmetic side this leaves the original type twisted by $\lambda^{-1}$ of conductor five. The direct calculation (earlier working file) gives conductor $2\max(3,5)=10$. The epsilon functions already have different powers of $q^{-s}$. This identifies one specific failed twist, even before using the two-twist obstruction against every other candidate.

This is a failure of H5 on the elliptic family. The existence statement of Conjecture 66 imposes no H5 condition. A different inducing group can change the self-twist obstruction.
