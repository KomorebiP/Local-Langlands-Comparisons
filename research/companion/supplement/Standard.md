# Standard factors beyond the first layer

Research proof for review · 30 December 2026

I work with $\psi$ of conductor ideal $\mathfrak p$ as in [Dyadic](Dyadic.md), $W$ the standard central epsilon value and $t$ a uniformizer. Two results go beyond [the conductor comparison](Second-layer.md). The first applies to arbitrary Swan conductors.

## 1. A direct stability argument for character tests

Let $\pi$ be supercuspidal of rank $n>1$ and normalized level $b$ over any nonarchimedean local field, and let $\chi$ have conductor $h+1$, $h\ge1$. If $h>2b$ then for any irreducible Weil entry $R$ of the same rank and level with determinant $\omega_\pi$,
$$
 \varepsilon(s,\pi\chi,\psi)=\varepsilon(s,R\chi,\psi).
$$
The claim concerns standard twists. It does not imply the identical bound on higher-rank matrix pairs.

Here is a local proof. I use the classical Godement–Jacquet functional equation with Fourier kernel $\psi(\operatorname{tr}(XY))$, inverse matrix coefficient on the dual integral and self-dual measure, and standard multiplicativity on principal series. Compare the convention in [Bushnell–Henniart §2.2](https://arxiv.org/pdf/1302.4304#page=6). Choose an order $\mathfrak A$ of period $e$ and radical $\mathfrak P$ as in [Local computation §4](Local-computation.md), so $l=eb$ is an integer and $\pi$ has a vector fixed by $1+\mathfrak P^{l+1}$. Choose its matrix coefficient equal to one on this group. At depth zero use period one. The trace dual of $\mathfrak P^L$ for $\psi$ is $\mathfrak P^{1-L}$, immediately in block order coordinates.

Compare with the normalized principal series with characters $\omega_\pi,1,\ldots,1$, using unitary data after normalization. It is irreducible since no quotient of two unitary inducing characters is $|\cdot|^{\pm1}$. It also has such a vector. Indeed $\omega_\pi$ is trivial on the central units in this group, and the diagonal entries of an upper triangular element of this group lie in $1+\mathfrak p^{\lceil(l+1)/e\rceil}$. Use a section supported on the product of the Borel and the subgroup.

Put $L=\lfloor eh/2\rfloor+1$, $L'=eh+1-L=\lceil eh/2\rceil$. Both are at least $l+1$. Take $c$ of valuation $-h$ with $\chi(1+x)=\psi(cx)$ for $v_F(x)>h/2$ by additive duality. For $X\in\mathfrak P^L$,
$$
 \chi(\det(1+X))=\psi(c\operatorname{tr}X).
$$
Indeed a principal minor of order $i$ has valuation at least $\lceil iL/e\rceil$, by adding the lattice weights around each permutation cycle. For $i\ge2$ this is at least $h+1$.

Use the test function supported on $1+\mathfrak P^L$ with value $\psi(-c\operatorname{tr}X)$ at $1+X$. The direct integrals for the two twisted entries coincide and are nonzero. The Fourier transform is supported on
$$
 cI+\mathfrak P^{1-L}=c(1+\mathfrak P^{L'}).
$$
On that entire coset the inverse matrix coefficients agree by the common center and fixed vectors. The dual integrals agree, hence the gamma functions agree. All Euler factors here are trivial. For the principal series this follows from $h>b$ and the bound on the center. By multiplicativity and [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) applied to $R-(\omega_\pi\oplus\mathbf1^{n-1})$ against $\chi$, the principal-series answer equals the Weil answer. The exponents agree by the unequal-break rule. This proves the claim. If the center is tame the central value simplifies to $\omega_\pi(c^{-1})W(\chi)^n$.

## 2. All the torsion-two standard labels at Swan two

Return to residue characteristic two and $n=2m$, $m=2^j\ge2$. Normalize the center or determinant on $t$ to one. Use only rows of Swan two with self-twist count two. I claim the choices in [Second-layer §3](Second-layer.md) for these rows can be made to preserve **all character tests** in addition to the conductors.

On the Weil side take the unramified quadratic extension $E$ with residue field $k_2$. The inducing entry $A$ of rank $m$ has Swan one. Its labels over $E$ are
$$
 a\in k_2^\times,\quad s_A=t/[a],\quad
 \xi=\det A|_{O_E^\times},\quad z=W_E(A),\quad z^m=\xi(a)^{-1}.
$$
Here the additive character is $\psi\circ\operatorname{Tr}_{E/F}$. The unramified induction sign for determinants and the induction constant for roots are both raised to the even power $m$, so $\det A(t)=1$, $\omega|_{O^\times}=\xi|_{k^\times}$, and $W_F(R)=z$. In using the label relation of Dyadic §4 one can return to any uniformizer since $W(A)^m=\det A(s_A)$ is intrinsic. The pair $(a,\xi)$ has orbit of length two under simultaneous residue Frobenius, and one takes this orbit. Every such orbit occurs. The twisting element of $R$ is $t^2/[N_{k_2/k}a]$ by norm compatibility. Restriction of a downstairs rank-$m$ label to $E$ retains its residue label. To see this independently of choices in the transfer, use unramified induction of the restriction, equal to $D_a\oplus D_a\eta$ for the quadratic unramified line $\eta$. Comparing after every downstairs tame twist gives the norm of the upstairs twisting element equal to the square of the downstairs element modulo principal units. The upstairs label is Frobenius fixed, and squaring is injective on $k^\times$. Thus the exceptional conductor label in Second-layer occurs exactly when $a\in k^\times$.

### 2.1. Matrix realization

Use a chain of period $m$ with blocks of size two. In the field algebra of unramified degree two let $C$ be the integral multiplication matrix of $[a]$, scalar if $a\in k^\times$. Let $\beta$ shift blocks down one place and have $t^{-1}C$ in its top-right block, so $\beta^m=t^{-1}\operatorname{diag}(C,\ldots,C)$. It has trace zero. For a separable parameter one can replace $\beta$ by $\beta+Y$ with $Y$ the projection to the last block. The new block companion satisfies $X^m-X^{m-1}-t^{-1}[a]$ over the unramified field generated by $[a]$. The inverse polynomial $U^m+(t/[a])U-t/[a]$ is Eisenstein and separable, the residue of $tX^m$ generates the indicated residue field, and the two operators differ by $\mathfrak A$. They give the same stratum character on $1+\mathfrak P$. In particular this is a minimal stratum of index one with degree $2m$ for $a\notin k$ and $m$ otherwise.

For clarity the type data used here are the elementary index-one case of the extended maximal simple type construction [Bushnell §§4 and 9](https://maths.dur.ac.uk/events/Meetings/LMS/2011/GRAF11/papers/bushnell.pdf#page=10). Both $H^1$ and $J^1$ are $1+\mathfrak P$, with scalar action $\psi(\operatorname{tr}(\beta X))$ on $1+X$. The compact quotient $J/J^1$ is $k_2^\times$ in degree $2m$, and $\mathrm{GL}_2(k)$ in degree $m$. The constant multiplication matrices of the residue lifts in the first case, and the simultaneous diagonal copies of $\mathrm{GL}_2(O)$ in the second case, realize these quotients. They commute with the parameter, and the scalar character is trivial on their intersection with $J^1$ by block trace. Thus one can take their action to be $\xi$ in the first case and the finite cuspidal representation with regular Green orbit $\{\xi,\xi^q\}$ in the second. Here $a\in k^\times$ forces regularity of $\xi$ by the orbit condition.

The extended group is generated by these elements, $J^1$ and $\beta$. Indeed the separable parameter differs from $\beta$ by multiplication by an element of $1+\mathfrak P$. Conjugation by $\beta$ fixes the character and commutes with the chosen compact lifts. It acts on the inducing space by an arbitrary scalar $b$ subject to $b^m=\xi(a)$ for the normalized central character, using the finite cuspidal central character in the scalar case. To check that the extensions give genuine types, choose an extension $\kappa$ intertwined by the centralizer $B^\times$ as in [Bushnell §§9.2–9.3](https://maths.dur.ac.uk/events/Meetings/LMS/2011/GRAF11/papers/bushnell.pdf#page=28). It is one-dimensional since $H^1=J^1$. In degree $m$ it is trivial on each elementary unipotent in the simultaneous $\mathrm{GL}_2(O)$ lifts. Conjugate that element into the first principal congruence subgroup over the parameter field by a diagonal element of $B^\times$. Its new value is one since the simple character there factors through the centralizer determinant. Intertwining identifies the two values. Hence on the finite lifts $\kappa$ factors through determinant, even for $\mathrm{GL}_2(\mathbf F_2)$. Dividing our extension by $\kappa$ therefore leaves a cuspidal finite quotient with its scalar extension. In degree $2m$ this is automatic for the one-dimensional residue group. The tensor decomposition of §9.3 applies. Distinct unordered labels with the stated orbit convention give distinct inertial classes. The leading grade character recovers the conjugacy class of $C$ by taking the product around the block cycle, and the residual cuspidal type recovers the stated character data once the leading matrix is fixed. Equivalently use intertwining of the maximal simple types and conjugacy for the common chain. The counts are those of Second-layer §3.

The standard root is $b^{-1}$. Indeed take a coefficient equal to one at the identity on the inducing space. Use the test function on $1+\mathfrak P$ inverse to the scalar character there, zero elsewhere. Its Fourier transform on $\beta+\mathfrak A=\beta(1+\mathfrak P)$ is a positive volume times $\psi(\operatorname{tr}Y)$ at $Y=\beta(1+X)$. This cancels the inverse coefficient's additive term, leaving $b^{-1}$ since $\operatorname{tr}\beta=0$. The direct integral is positive. Unitarity gives the asserted central value, exactly as in the index-one computation of [Bushnell–Henniart §2.2](https://arxiv.org/pdf/1302.4304#page=6). Adding a tame twist $\theta$ multiplies the root by $\theta(\det\beta)^{-1}=\theta(t^2/[N a])$.

Consequently match $b=z^{-1}$, with the same orbit $(a,\xi)$. This matches the centers, standard roots and tame twists. It respects the exceptional conductor test since in degree $m$ the affine label of the smaller approximation is $a$. Every wild character comparison is already proved by §1 except $m=2,h=1$. Here is the endpoint.

### 2.2. The endpoint of rank four

Let $m=2$ and let $\chi$ have conductor two. Write $\delta$ of valuation $-1$ for the linearizing coefficient on $\mathfrak p$ and $d=\overline{t\delta}$. Use §1 with $L=2$, $L'=1$ and compare with the same principal series. The original coefficient is trivial on $1+\mathfrak P^2$ and on the dual support contributes the additional inverse character $\psi(-\operatorname{tr}(\beta X))$ for $Y=\delta(1+X)$, $X\in\mathfrak P$. The principal-series coefficient may be chosen trivial on $1+\mathfrak P$ since the center is tame.

Apart from constants the principal-series dual integrand on this group is
$$
 f(1+X)=\psi(\delta\operatorname{tr}X)\chi(\det(1+X))^{-1}.
$$
For $Z=-\delta^{-1}\beta\in\mathfrak P$,
$$
 f((1+Z)(1+X))=f(1+Z) f(1+X)\psi(-\operatorname{tr}(\beta X)).
$$
Haar translation gives the ratio of matrix roots as $f(1+Z)^{-1}$. Since $\operatorname{tr}\beta=0$ this is
$$
 \chi(\det(1-\delta^{-1}\beta))
 =\chi(\det(I_2-\delta^{-2}t^{-1}C))
 =\Psi\big(\operatorname{Tr}_{k_2/k}(a)/d\big).
$$
Indeed $\delta^{-2}t^{-1}\equiv t/[d]^2\bmod\mathfrak p^2$ and $\chi(1+tx)=\Psi(d\bar x)$, leaving exactly $1/d$ in the last expression. The sign of the trace is immaterial in residue characteristic two.

On the arithmetic side pass to $E$. The lifted test has the same last-digit coefficient $d$ by the unramified norm and residue trace. Apply the rank-two formula of [Dyadic §4.1](Dyadic.md) and [Character twists (1)](Character-twists.md) to $A$. The extra factor is exactly $\Psi(\operatorname{Tr}_{k_2/k}(a)/d)$. For the remaining factors, $W_E(\chi_E)^2=W_F(\chi)^4$ since unramified quadratic induction gives $\chi\oplus\chi\eta$, and the two possible unramified signs disappear on squaring. The determinant evaluates on $t/[d]$ by restriction to $F$. The principal-series baseline is $W(\omega\chi)W(\chi)^3=\omega(t/[d])W(\chi)^4$ by Deligne–Henniart 4.6–4.7 applied to $\omega-\mathbf1$ against $\chi$. That comparison has strict inequality because $\omega$ is tame. The result agrees with the matrix calculation. This completes the endpoint.

## 3. What this removes over the binary field

For $q=2$ the three tied classes in [Second-layer §4](Second-layer.md) have $a\in\mathbf F_4^\times-\{1\}$. Fix one such $a$ to represent the two-element Frobenius orbit. As $\xi$ runs over the three residue characters,
$$
 W(R)^m=\xi(a)^{-1}
$$
runs bijectively over the cube roots of unity. It is independent of the normalized lift because the standard exponent is two for the additive convention here. Thus a **single standard invariant** separates the three classes after the conductor tests. For the remaining torsion-two class $a=1$, the regular residue characters form one orbit. The standard root then chooses the normalized lift in every torsion-two case. These statements persist at all ranks $2m$ under consideration.

The unique torsion-one class for $q=2$ is already fixed on inertia by [Second-layer](Second-layer.md), so in this residue field the inertial permutation for Swan two at powers of two has no remaining ambiguity once these comparisons are required. The unramified correction in that last class and the higher-rank phase comparisons still require proofs. Choosing the only candidate does not prove its identities.

## 4. The residual finite test when $q=2$

In fact the inertial actions at the new rows of rank $2m\ge4$ are automatic for this choice over a field with binary residue. Tame twists are unramified and wild twists leave the table since their Swan on the row becomes at least $2m$. The single torsion-one class and the special torsion-two class are intrinsic from the conductor pattern. For the other three, field automorphisms preserve the invariant $W^m$ by the additive change law, since the determinant or center is trivial on units. An unramified renormalization changes the root by a square of a $2m$-th root of unity and hence preserves its $m$-th power. Duality inverts this invariant. Thus all inertial action conditions agree. The remaining identities are the phase conditions of [Prime-power test §2](Prime-power-test.md).

Here is a finite specification for the first unresolved table in these degrees, at ranks $1,2,4$ and $W=2$. Use normalized representatives, one per inertial orbit. Rank two is supplied by the local theorem. There are seven rank-two test orbits. There is one tame orbit, one Swan-one orbit, one torsion-one Swan-two orbit and four torsion-two Swan-two orbits. For the last number use the unramified quadratic calculation with rank-one inducing entries upstairs. For the torsion-one count use the split formula of [Geometry-route (1)](Geometry-route.md) and rank-two bijectivity. The old rank-four rows still need checks against the five **new** rank-two orbits.

* The new four torsion-two rank-four rows are now matched on all character tests. Check their $4\cdot7=28$ pair roots against the seven orbits.
* For the single new torsion-one rank-four orbit choose any centered representative on each side. Let $u$ be the required arithmetic root divided by the matrix root against the rank-two Swan-one test. Require $u^4=1$ and twist the matrix representative at the uniformizer by $u^3$ since $11^{-1}=3\bmod 4$ in the conductor-ideal-$O$ convention. In the present conductor-ideal-$\mathfrak p$ convention the exponent is $11-8=3$, giving the identical choice. Check the other six rank-two roots and the two rank-one checks of Swan zero and one. Swan-two character tests are covered by §1.
* The old rank-four rows are one Swan-one orbit and three tame orbits. The latter are the Frobenius orbits of size four in the fifteen characters of $\mathbf F_{16}^\times$, with three characters removed. Thus $4\cdot5=20$ further checks against the new rank-two rows suffice.

The resulting list has **57 scalar tests**, counting the fourth-root condition. It is a sufficient list before using further symmetries, not a lower bound. All pair conductors here are already controlled. Other lifts follow from shifts. I have not evaluated this list. A successful run over one field would establish that table only.
