# Arithmetic realization on the selected representation

Research proof for review · 30 December 2026 · packet branch

I separate three requirements in Paper XI §16 (earlier working file), lines 1836–1925. The supplied finite datum has an intrinsic break decomposition, the specified bridges to actual type quotients, the compatible central extensions, phases and markings, and the transport diagram. I write H1–H4 for these inputs. H5 asks for the factor identities for the **same completed representation**. I do not construct canonical H1–H4 data from an arbitrary Weil representation here.

**Results.**

1. With enlargement, scalar pushout, arithmetic group-algebra operators and a finite Hecke projector allowed, the represented version of Conjecture 66 is local. It holds on *every* correctly centered supercuspidal of the given rank $n\ge2$. I recall the construction of Research XV and give a recovery formula for arbitrary embedded compact modules. In particular one can attach the packet to the output of [Reconstruction](Reconstruction.md), obtaining H5 as well under its stated inputs.
2. When actual compact matrices are required, over $k((t))$ an entire finite compact matrix model with the scalar compatibility of §5 can be moved into the **specified** supercuspidal. This includes the full order-48 action for the quaternion example, with its rotation, on the conductor-three representation. Section 7 gives a different sufficient condition over every local field.
3. If placements on a specified compact open subgroup are fixed in advance, §4 is a necessary and sufficient finite decision procedure for occurrence, with a recovery projector on success. A change of embedding as in §5 does not pass that fixed-placement test by default.

These statements distinguish the represented comparison from the stronger single-matrix requirement and the still stronger fixed-position requirement. They apply to the arithmetic carrier after H2. They do not declare that carrier to be a replacement maximal simple character with its own canonical beta extension.

## 1. A local supply of correctly centered candidates

Write $G=\mathrm{GL}_n(F)$, $Z=F^\times I_n$, $O=O_F$, $t$ a uniformizer, $K=\mathrm{GL}_n(O)$ and $K_j=1+t^j M_n(O)$ for $j\ge1$. All representations are smooth over $\mathbf C$. The following elementary construction from Research IX, Host §§1–2, suffices if H5 is not required.

For a prescribed smooth central character $\omega$, choose $l\ge1$ large enough that $U_F^l=1+t^lO$ contains no nontrivial $n$th root of unity. Choose $A\in M_n(k)$ with irreducible characteristic polynomial and a nontrivial additive character $\epsilon$ of $k$. On $K_l$ take
$$
\theta(1+t^l X)=\epsilon(\operatorname{tr}(A\bar X)).
$$
Extend the central restriction to a character $\omega_0$ of $F^\times$ agreeing with $\omega$ on $\mu_n(F)$. The two prescriptions agree on the intersection, so the extension follows from finite abelian character extension and a choice on $t$. Take an irreducible constituent $\lambda$ of induction of this combined character from $O^\times K_l$ to $K$ modulo $K_{l+1}$. Extend to $ZK$ by $\omega_0$.

The restriction of $\lambda$ to $K_l$ has only the conjugates of $\theta$. For any proper coordinate split each conjugate is nontrivial on the whole upper rectangular root subgroup at depth $l$, and likewise on the lower one. Otherwise the opposite matrix block of a conjugate of $A$ would vanish, violating irreducibility of its characteristic polynomial. At a positive gap in a diagonal Cartan representative, conjugation in one direction takes such a rectangle into $K_{l+1}$. Thus there is no intertwining outside $ZK$. In compact induction, projection to the $\lambda$-isotype isolates the identity fiber by the double-coset formula. A nonzero invariant subspace has, after translation, a section with nonzero value at one. Evaluation there is $K$-equivariant, so this projection keeps that value. Hence the subspace contains the whole identity fiber and its translates. This proves irreducibility.

A right $K_j$-fixed section vanishes at a Cartan representative with any gap greater than $j+l$ by the same rectangle argument. Only finitely many cosets modulo center and $K_j$ remain, giving admissibility. The pairing with compact induction of the dual fiber is nondegenerate by summation over cosets. It gives the smooth dual by averaging over compact opens and using finite-dimensional invariants. All these coefficients have compact support modulo center by finite support of the sections. Thus this is a supercuspidal.

On $n$th powers define $\nu(x^n)=\omega(x)/\omega_0(x)$. This is well defined. The unit-power subgroup is compact, and the descended character is continuous by the quotient topology. It kills the intersection with a sufficiently deep open unit subgroup. Extend on a finite unit quotient, then on valuations by an $n$th root. Twisting the induction by $\nu\circ\det$ gives the required center. In particular this step also handles $p\mid n$. This creates a candidate of the desired center, with no inference about its factors.

## 2. Recovery for any prescribed embedded compact module

Now fix an actual compact induction $\pi=\mathrm{c\!-\!Ind}_N^G\Lambda$ as in [Local computation §4](Local-computation.md). Here $N$ is open containing $Z$, compact modulo $Z$, and $\Lambda$ acts on a finite-dimensional space $V$. Keep the full extension on $N$. Write functions with left covariance and right translation. Given a compact open $P$, put $M=ZP$. Suppose $W\ne0$ is an actual finite-dimensional smooth $M$-module with the center of $\pi$ and an $M$-equivariant injection $j:W\to\pi$. This occurrence may involve several double cosets.

After a common unramified twist the center is unitary. The inducing module has an invariant positive form by compact averaging modulo the center. Give $\pi$ the corresponding sum norm and $W$ the form pulled back by $j$. On $X=\mathrm{c\!-\!Ind}_M^G W$ define
$$
Af=\sum_{g\in M\backslash G}\pi(g^{-1})j f(g),\qquad
(Bv)(g)=j^*\pi(g)v.
$$
Covariance makes the sum independent of representatives. Both maps are $G$-linear and $Bv$ has finite support modulo $M$ by compact support of supercuspidal matrix coefficients modulo $Z$. In fact, for a basis of $jW$ supported in finitely many $N$-cosets, support of any coefficient is bounded directly by intersection of two finite supports. Thus computations on the finite fibers are finite.

By Schur's lemma $AB=cI_\pi$. Let $i:V\to\pi$ be the identity fiber. For compatible Haar volumes on $G/Z$,
$$
c\dim V\,\operatorname{vol}(M/Z)
=\int_{G/Z}\operatorname{tr}(i^*\pi(g)^*jj^*\pi(g)i)\,dg
=\dim W\,\operatorname{vol}(N/Z).
$$
The first equality expands the sum over $M\backslash G$. For the second, cycle the trace to $W$ and sum over $G/N$. The projections $\pi(g)ii^*\pi(g)^*$ are the mutually orthogonal coset projections with sum the identity. Only finitely many contribute on $jW$. In particular $c>0$ and
$$
e=c^{-1}BA,\qquad e^2=e,\qquad eX\simeq\pi.
$$
The inverse maps on the image are $A$ and $c^{-1}B$. On the identity fiber, $A$ is exactly $j$, so all the specified operators on the embedded sector are retained. The idempotent is determined by finite sections on a finite basis. Undo the twist. This generalizes the single-intersection formula of Research XV, Recovery §§1–3, without an irreducibility condition on $W$. Volume ratios can be computed by indices after intersection.

## 3. Represented attachment without a size bound

Here is the arithmetic part of Research XV, Plane and Marks, with the recovery in §2. The data are the finite Heisenberg tensor packet of XI §15 with nondegenerate represented commutator on the elementary labels, prescribed scalar character, compatible actual lift markings and implementing operators on the supplied module. Zero-dimensional labels give a line. The construction uses no local correspondence.

Write $u(y)=1+yE_{12}$ and $d(a)=\operatorname{diag}(a,1,\dots,1)$. The intersection $S$ of $N$ with the root group is compact open as an additive subgroup of $F$ since the determinant-valuation-zero part of $N$ is compact. On $S$ choose an eigenvector of $\Lambda$ and extend its eigencharacter to a nontrivial additive character $\chi$ of $F$. One can extend over a strictly larger fractional ideal on a finite quotient, using the extra digit if initially trivial, and then over successive larger ideals. Write $c_0$ for the least integer with $\chi(t^{c_0}O)=1$.

Conjugate the pair by $d(t^{2r-c_0})$ for $r$ arbitrarily large. Its intersection with $u(O)$ is the scaled old intersection, and the old eigencharacter there now equals $\theta(y)=\chi(t^{c_0-2r}y)$. The identity-fiber section of the chosen eigenvector is fixed by $d(1+t^rO)$ for sufficiently large $r$ because these matrices commute with the conjugation. Average this section against $\theta^{-1}$ on $u(O)$. The result $w$ has weight $\theta$, is fixed by $d(1+t^{2r}O)$, and is nonzero because its value at one is the original vector times the volume of the scaled intersection.

For $R=O/t^rO$ take $w_x=\pi(d(1+t^r\widetilde x))w$. Write $\Theta(z)=\theta(t^r\widetilde z)$. On their span,
$$
T_z w_x=w_{x+z},\qquad \pi(u(y))w_x=\theta(y)\Theta(-x\bar y)w_x,
\qquad T_z=\pi(d(1+t^r\widetilde z)).
$$
These identities follow by conjugation modulo $t^{2r}$. The last digit makes the pairing $\Theta(xy)$ perfect, so the weights are distinct and this is an irreducible arithmetic Heisenberg action. Thicken its compact group by a normal $K_j$ killing this finite span and apply §2. The scalar preimage before thickening is given by the zero translation and $y\in t^rO$.

To isolate elementary stages even in mixed characteristic, use the actual arithmetic projectors
$$
Q_x=|R|^{-1}\sum_{y\in R}\Theta(xy)\theta(\widetilde y)^{-1}\pi(u(\widetilde y)).
$$
Orthogonality gives $Q_xw_z=[x=z]w_z$. Fix residue digit representatives and let $s_{i,a}(x)$ change digit $i$ by $a\in k$ with the others fixed. The simultaneous stage operators are
$$
\sum_x T_{s_{i,a}(x)-x}Q_x,\qquad
\sum_x\theta(-t^{2r-1}\widetilde{x_i}\widetilde b)Q_x .
$$
They have the residue translation and modulation laws separately on each column, including when adding ordinary lifts would carry. On the sums over suffixes with zero prefix they agree with the actions of the diagonal digit of depth $r+i$ and the root digit of depth $r-i-1$ after removing the latter's scalar. Thus their arithmetic construction precedes the comparison map. A dual pair of prime-field bases on each digit supplies $r[k:\mathbf F_p]$ symplectic planes.

Use the supplied bridges to match a symplectic basis of every break to coordinate pairs, holding spare positions fixed. Increase $r$ as needed. Rescale each ordered generator to match its prescribed $p$th power via the scalar pushout. The commutators already agree. Every element has an ordered word up to a central element, so these rules give the full represented action, including each prescribed lift by its actual central difference. In particular all square cross-terms at two are kept. A label in the kernel pairs trivially with every label and hence is zero. On the center precisely the original character kernel remains.

Averaging rectangular matrix units over the common label action on maps yields a nonzero intertwiner $C$ after trying a basis. Scalar ambiguities cancel, and the intertwining space is one-dimensional since both ordered word systems span the full matrix algebra with identical multiplication tables. For a stabilizer $S$ with marked automorphism $\alpha$, average arithmetic matrix units $D$ by $|V_{\rm lab}|^{-1}\sum_x T(\alpha(\widehat x)) D T(\widehat x)^{-1}$ on the packet sector, where $\widehat x$ is a chosen lift and $T$ is the matched operator on actual lifts. Include the central difference between $\alpha(\widehat x)$ and the lift chosen for $\alpha x$. Even an automorphism inducing the identity on the labels can change these signs. This produces a nonzero implementer $B$ for some $D$. Rescale it by
$$
\operatorname{tr}(R_{\rm src}(x)S)/\operatorname{tr}(T_x B)
$$
for any word making the denominator nonzero. The trace pairing and the word basis guarantee one exists. The result is exactly $CSC^{-1}$ by the one-dimensional intertwining line. Every arithmetic matrix unit here is available from $T_{z-x}Q_x$ in the original translation notation. Use disjoint spare coordinates for different vertices as needed. On each edge put $C_j U_{ij} C_i^{-1}$ in these same matrix units. Intermediate identifications cancel under composition, retaining the prescribed loops and phases.

This proves the represented comparison on the full allowed carrier with the supplied data. Applying §2 recovers the chosen $\pi$. Rank one requires a line with its compatible scalar action by reciprocity. The local construction of §1 therefore settles existence on this represented reading, and attaching instead to the representation selected by the reconstruction theorem gives the simultaneous H5 conclusion **under the inputs of that theorem**. The operators of this paragraph can be sums of actual compact translations. The stronger cases below do not presume that a sum is one group element.

## 4. A finite decision procedure for prescribed native occurrence

Fix an actual compact open subgroup $P$ and a finite smooth representation $D$ of $P$ on the supplied sector. The native requirement here is an injection of that whole module into the specified $\pi$, with those exact operators on that embedding. Conjugate coordinates so $P\subset K$, possible by summing the lattices in a finite compact orbit. Take $K_j\subset\ker D$. Everything can be done with finite congruence tables as in [Local computation §4](Local-computation.md).

**Exact test.** Compute $E_j=\pi^{K_j}$ as below. Check the scalar intersection $D|_{P\cap Z}=\omega I$. For every irreducible $\tau$ of the finite group $P/K_j$ require
$$
[\tau:D]\le [\tau:E_j].
$$
Necessity follows since every embedding lands in $E_j$. Sufficiency is finite semisimplicity. Construct the injection in each multiplicity space, extend to $ZP$ by the center, and use §2. A nonzero Hom alone would not suffice for a reducible packet.

Here is an explicit truncation for $E_j$. Take $B\ge0$ bounding denominators of entries of $N_0=\{x\in N:v(\det x)=0\}$, and $a\ge1$ with $K_a\subset\ker\Lambda$. For a Cartan representative $g=k_1\operatorname{diag}(t^{u_i})k_2$, $0=u_1\le\cdots\le u_n$, a section fixed on the right by $K_j$ and supported on $NgK_j$ is determined by a vector fixed by $\Lambda(N\cap gK_jg^{-1})$. I claim no nonzero such vector occurs if an adjacent gap is at least $j+a+B+1$.

Indeed, in the $k_1$-conjugated coordinates $x\in k_1^{-1}N_0 k_1$ the membership conditions on $x-I$ are entrywise valuations at least $j+u_i-u_h$ in position $(i,h)$. Across such a gap the upper-right conditions are automatic, while the lower-left entries have valuation at least $a+B$. Setting that lower rectangle to zero leaves the matrix in the same compact group with identical $\Lambda$ value. To see this, increase $B$ at the start if needed to bound inverse entries as well, so the relative change lies in $K_a$. The modified matrix works for every larger gap, and the same argument in reverse proves the operator sets equal. Thus any nonzero section here would give nonzero sections for unbounded spreads. They give infinitely many distinct double cosets since spread is bounded on each $NgK_j$ by compactness modulo center. This contradicts admissibility.

It suffices to take $u_n\le(n-1)(j+a+B)$, $k_1$ modulo $K_a$ and $k_2$ modulo $K_j$. Remove repetitions by testing membership in $NgK_j$ using finite reduction, or refine $K_j$ for the test of two given representatives until multiplication by the residual subgroup conjugates into $K_a$. Compute each fiber and the action of $P$ by translation. All intersection conditions reduce to finite tables of $N_0$ and $\Lambda$ with precision exceeding $j+u_n+a+B$.

For finitely many prescribed compact open actions on the **same** source space take a common $K_j$ inside all their kernels in the original coordinates. Each intertwining equation for an unknown injection $L$ is linear in $L$. It suffices to test finite right-coset representatives modulo $K_j$ in each subgroup. If these do not preserve $E_j$, compute the equation in the span of the finitely many translated sections and $E_j$. Exact rank is decided by checking whether at least one maximal minor on the solution space is a nonzero polynomial. Over an infinite field such a polynomial has a nonzero value. The same construction handles prescribed arrows by linear equations $L_jU_{ij}=B_{ij}L_i$ and simultaneous injectivity by a product of nonvanishing minors. For recovery take the span under one compact open group containing the prescribed actions when available, or the span under $K$ of all images, which is finite-dimensional by smoothness and compactness. The recovered copy in $\pi$ retains the original equations.

This criterion needs a specified ambient action or a specified finite-dimensional fixed space. If a requirement instead asks to construct a previously unspecified native simple character with a particular numerical filtration, the admissible choices must also be found. There is no inference that every placement passes.

## 5. Moving a compact matrix model into the chosen supercuspidal

**Theorem.** Suppose $F=k((t))$, $n\ge2$, and $H\subseteq K$ is a closed subgroup with a smooth finite-dimensional representation $\tau$. Assume
$$
\tau(zI)=\omega(\bar z)I\quad (zI\in H\cap Z),
$$
where $\bar z$ is regarded as a constant unit in $F$. After replacing the matrix entries $t\mapsto t^m$ for an explicit sufficiently large $m$, $\tau$ occurs on an actual sector of $\pi$. For reducible $\tau$ one can take finitely many disjoint translated supports as below. The operation moves the compact embedding. In particular it is available when the requested lifts are individual arithmetic matrices whose native positions are free. The center and completion of $\pi$ stay fixed.

**Proof.** For arbitrary closed $H$ this is an existence statement. Computing the bound requires effective access to the finite images of $H$ and its prescribed module. By compactness choose $A\ge1$ such that
$$
h\in H,\quad h\equiv zI\bmod t^A
\quad\Longrightarrow\quad \tau(h)=\omega(\bar z)I .
$$
Otherwise a sequence of counterexamples with increasing precision has a scalar limit in $H$ contradicting local constancy. Let $a,B$ be as in §4. Write $d_i=3^{i-2}$ for $2\le i\le n$ and $E=d_n$. Choose
$$
m>2E+a+B,\qquad L=mA-a,\qquad
S=I+\sum_{i\ge2}t^{d_i}E_{i1},\qquad
g=\operatorname{diag}(t^L,1,\ldots,1)S^{-1}.
$$
Write $\phi(h)=h(t^m)$. For $i\ge2$ the $(i,1)$ entry of $S^{-1}\phi(h)S$ equals
$$
\phi(h_{i1})+\sum_{j\ge2}t^{d_j}\phi(h_{ij}-\delta_{ij}h_{11})
-\sum_{j\ge2}t^{d_i+d_j}\phi(h_{1j}).
$$
For fixed $i$ the offsets $0,d_j,d_i+d_j$ are distinct modulo $m$ by ternary expansion. If $h$ is nonscalar modulo $t^A$, at least one of the displayed entries has valuation at most $m(A-1)+2E$, by absence of cancellation between offsets. Conjugation by the diagonal subtracts $L$ from that valuation, giving a value strictly below $-B$. Therefore $g\phi(h)g^{-1}\notin N$.

Conversely, if $h$ is scalar modulo $t^A$, then $g\phi(h)g^{-1}\in\phi(h_{11})I\,K_a$. The scalar is congruent to $\bar h_{11}$ modulo $t^m$. Thus the exact intersection criterion and scalar action are
$$
g\phi(h)g^{-1}\in N\ \Longleftrightarrow\ h\text{ scalar modulo }t^A,
\quad\Lambda(g\phi(h)g^{-1})=\omega(\bar h_{11})I.
$$
The same test holds on thickening by $K_{mA}$ because $gK_{mA}g^{-1}\subseteq K_a$. Thus $\tau$ descends to $P=\phi(H)K_{mA}$ by killing the new congruence subgroup.

For an irreducible $\tau$ choose a nonzero linear map $l:\tau\to V$. The sections on $NgP$ given by
$$
j(v)(xg\phi(h)k)=\Lambda(x)\,l(\tau(h)v),\qquad x\in N,\quad k\in K_{mA},
$$
and zero elsewhere are well defined by that exact intersection computation. They intertwine $P$ and give a nonzero map, hence an injection. For more copies keep $m$ fixed and increase $A$, which preserves the original scalar test. The spreads of $g$ go to infinity, so one can choose as many disjoint $NgK$ as necessary. Kill $K_{mA_{\max}}$ on all these copies. Section 2 now gives the projector.

The theorem works in particular for $H=K$ and any compact model with the correct constant center and trivial principal scalar action. For the earlier equal-characteristic constructions in Research IX, Spectrum and Bands, it suffices to take the finite inducing model with center agreeing on constants and trivial on principal units, **when that instance supplies the requested actions**. If a supplied model has a nontrivial principal scalar action the displayed hypothesis must be checked on the actual subgroup used. Dilating an unchanged wildly ramified central character would erase information.

**Truncated variant.** The same proof on a finite model works over mixed characteristic if $v_F(p)\ge mA$ and the scalar condition at precision $A$ holds. The ring $O/t^{mA}$ then has characteristic $p$, hence contains its coefficient field $k$ via the unique roots of $X^{|k|}=X$. Successive digits give the truncated polynomial ring. Substitute $t^m$ in the finite source matrices modulo $t^A$ and take the full inverse image in $K$ modulo $t^{mA}$. All higher errors disappear in $K_a$ after conjugation, so neither multiplicative lifts nor an embedded coefficient field in $F$ are needed. Using several copies requires the inequality at the largest precision actually used.

## 6. Actual quaternion, rotation and unramified generator on the conductor-three candidate

Take the binary source in [Research XIV §2](source/Counterexample.md) and the actual conductor-three inductions of [Research XVI, Quaternion §§4–5](inputs/Quaternion.md). The earlier obstruction in XV, Edge, applies when the **whole** compact induction from a proposed two-dimensional fiber must be irreducible. I retain a recovery projector and now obtain the rotation itself by one matrix.

Over $\mathbf F_2[[t]]$ let $H$ be the closed group generated by
$$
g_0=\begin{pmatrix}1+t&t\\t^2&1+t+t^2\end{pmatrix},\qquad
U=\begin{pmatrix}0&1\\1&1\end{pmatrix},\qquad
S_0=\begin{pmatrix}1&1\\0&1\end{pmatrix}.
$$
All have determinant one. In the quotient modulo $t^3$ put $g_j=U^j g_0 U^{-j}$ and $z=(1+t^2)I$. Direct multiplication gives
$$
g_j^2=z,\quad g_0g_1g_2=1,\quad U^3=S_0^2=1,\quad
S_0 U S_0^{-1}=U^{-1},\qquad S_0g_0S_0^{-1}=g_0^{-1}.
$$
The first two identities imply $g_1g_0=z g_0g_1$. The three linear coefficients are distinct and nonzero, so the subgroup on the $g_j$ is $Q_8$. The other generators give $S_3$ already on reduction. They normalize this quaternion group and their intersection with it is trivial. Thus the order is $48$.

For the source write $c^2+c=1$ and $T_{a,b}$ as in XIV. Composition as field automorphisms gives the central coordinate $b+b'+(a')^2a$ in $T_{a,b}T_{a',b'}$. Accordingly $g_j\mapsto T_{c^j,c}$ has the displayed product and squares. The tame element $u$ cycles these three generators, and the constant-field generator $v$ takes $T_{1,c}$ to its inverse and $u$ to its inverse. Take $U\mapsto u$ and $S_0\mapsto v$. This identifies the entire finite group, including the noncentral square markings. Use the given $X_{0,\kappa}$ on this quotient to define $\tau$ for either sign $\kappa$. Thus a choice of the sign on the unramified generator is retained explicitly.

The scalar test in §5 holds with $A=5$. A determinant-one matrix scalar modulo $t^5$ has scalar square one there, hence scalar one modulo $t^3$. For the actual compact induction of Quaternion §4 the determinant-valuation-zero subgroup is the upper Iwahori and the inducing character kills $K_2$. Thus $B=0$, $a=2$, $m=5$, $L=23$ and thickening by $K_{25}$ suffice. In particular the matrices $g_0(t^5),U,S_0$ act on a common two-dimensional sector with precisely the given quaternion and stabilizer action. This is an action on a sector through a quotient. These matrices need not form a finite subgroup in the ambient local field.

### An obstruction after changing the unramified generator

The normalized rows of [First table §3](First-table.md) use $X_{0,\kappa}$ twisted by the unramified character of value $i$. The quaternion and rotation operators are unchanged, so their individual compact matrices still work on the matching normalized $\pi$. The optional stronger demand that the normalized unramified generator **also** be one matrix is impossible, even allowing noncompact matrices.

Indeed its required operator $V'$ satisfies $(V')^2=-I$ and $V'U(V')^{-1}=U^{-1}$ on the packet, where $U$ here denotes the nontrivial order-three operator. The normalized central character of $\pi$ is trivial. The tempting replacement $S_1=(1+t)S_0$ has square $(1+t)^2 I$ and so gives the wrong sign. The obstruction is intrinsic to this stronger demand.

Suppose two ambient matrices acted on a common sector by $U,V'$. Their group acts there through the finite group $\Gamma=\langle U,V'\rangle$ of order $12$ with quotient $S_3$ by $\{\pm I\}$. Its image in $G/Z$ is relatively compact. For each possible operator a suitable nonzero matrix coefficient on the sector has nonzero value on all elements acting by it, and each coefficient has compact support modulo center. Since the center is trivial on $\pi$, the compact projective closure still acts onto $\Gamma$ by smoothness.

All determinant valuations in this closure must be even modulo scalars. Otherwise in its full preimage the determinant-valuation-zero subgroup $H_0$ is compact and normal and an element $b$ of valuation one exists. For an $H_0$-stable lattice $L$, $b^2L=tL$. Then $L'=L+bL$ and $bL'$ are both $H_0$-stable, with $tL'\subset bL'\subset L'$ of successive indices two. Thus $H_0$ reduces into a line stabilizer in $\mathrm{GL}_2(\mathbf F_2)$ and is pro-two. The projective group is then an extension of a pro-two group by a group of order at most two, impossible.

Normalize the determinant valuation to zero and take this compact preimage $H_0$ in a lattice basis. The kernel of reduction is pro-two, so its image in $S_3$ is trivial. Consequently the reduction is all of $\mathrm{GL}_2(\mathbf F_2)$ and the kernel $J$ of $H_0\to\Gamma$ lies inside the pro-two congruence kernel. Choose a lift $u$ of $U$ of order three. Any two order-three complements over $\langle U\rangle$ are conjugate by $J$. For existence and conjugacy one can argue modulo successive congruence subgroups inside $J$. In each finite preimage the Sylow three-subgroups have order three and are conjugate by the two-kernel, since the target complement can absorb the remaining factor of a conjugator. The closed nonempty conditions at increasing precision give a solution by compactness.

It follows that a lift $v'$ of $V'$ can be multiplied by an element of $J$ so that $v' u (v')^{-1}=u^{-1}$ exactly. The matrix $u$ generates the unramified quadratic field since $X^2+X+1$ is irreducible modulo $t$. On its one-dimensional field space $v'$ is semilinear for the nontrivial field automorphism. Its square is scalar, the norm of its multiplier. It must therefore act trivially on the packet. This contradicts $(V')^2=-I$.

The obstruction concerns simultaneous *individual* ambient representatives of the extra unramified operator and the rotation. It does not apply to the required tame stabilizer alone, a group-algebra comparison, or the arithmetic **recovery** of the prescribed noncompact extension. In particular the represented construction and its H5 comparison are unaffected.

## 7. A simultaneous single-matrix construction in both characteristics

Here is a different sufficient condition in arbitrary characteristic. Let $C$ be a finite prime-to-$p$ group with a faithful integral action $c\mapsto A_c\in\mathrm{GL}_{b}(O)$, $b=n-2>0$. Let $V_*$ be the supplied symplectic label space over $\mathbf F_p$, with $C$-action. Assume a $C$-linear injection
$$
\iota:V_*\longrightarrow k^b
$$
for the reduction of $A$. The finite Heisenberg action has $p$-power scalar image after retaining its marked central characters, and the supplied compatible stabilizer acts honestly on its irreducible packet. Then in **any** chosen compactly induced supercuspidal $\pi$ as above the represented Heisenberg lifts and the joint $C$-action can be effected by individual compact matrices on one sector.

For instance a faithful cyclic tame action on $V_*$ with $\dim_{\mathbf F_p}V_*\le n-2$ suffices. Extend scalars to $k$, add trivial coordinates and lift each cyclic factor of $X^{|C|}-1$ by coprime factor lifting to $O$, using multiplication by $X$ on that factor. The action reduces to the original one and is faithful. Requiring an invariant Lagrangian of $V_*$ is unnecessary.

**Construction of the orbit.** Use block sizes $1,1,b$. Let $u(y_0,y)$ be the upper row unipotent, with $y$ a row of length $b$. Start as in §3 with the entire row group, a simultaneous eigenvector of its compact intersection with $N$, and a nontrivial extension of that character to the additive row space. In a lower block basis it is $\psi(y_0)$ with $\psi$ of conductor ideal $O$. Here one uses the trace duality of a local field, or directly the perfect pairings on successively larger finite boxes for a fixed nontrivial additive character, which identify the coefficients as a nonzero column. Conjugate by the lower block basis change and rename the pair.

A preliminary shear ensures that the stabilizer orbit has **free multiplicity**. In the lower $1+b$ block conjugate the matrices $\operatorname{diag}(1,A_c)$ by $\left(\begin{smallmatrix}1&v\\0&I\end{smallmatrix}\right)$. The resulting upper row beyond the first entry is $v(A_c-I)$. Take the row $v$ outside all the finitely many proper kernels for $c\ne1$, then scale it to make every such row larger in norm than the bound for the lower blocks in $N_0$. Multiplication by any upper row unipotent leaves that lower block unchanged. Conjugate the inducing pair by the inverse shear. The row character is unchanged because the first coordinate column is fixed. In the new coordinates no element of $N$ belongs to the product of the row group and $c^\sharp=\operatorname{diag}(1,1,A_c)$ for any $c\ne1$.

Conjugate again by $\operatorname{diag}(t^L,1,I_b)$ for large $L$. Average the identity-fiber vector over the integral row group with weight $\psi(t^{-L}y_0)$ as in §3, giving $w\ne0$. The vectors $\pi(c^\sharp)w$ have disjoint supports, by the shear property and stability of the integral row group under $C$. They have the same row weight. Define
$$
T(x)=\begin{pmatrix}1&0&0\\0&1&0\\0&t^{L-1}\widetilde x&I_b\end{pmatrix},
\quad D(a)=\operatorname{diag}(a,1,I_b),\quad
w_{x,c,a}=\pi(T(x)D(a)c^\sharp)w
$$
for $x\in k^b$ and $a\in (1+tO)/(1+t^LO)$. These vectors are independent of the lifts. Changes by the corresponding depth-$L$ matrices fix the original identity vector by smoothness, since these matrix blocks commute with the last conjugation. They fix the projected weight as well. This holds on all $C$-translates by increasing $L$ once for the finite group.

The row weight on $w_{x,c,a}$ is
$$
\psi(t^{-L}a^{-1}y_0)\,\epsilon(\bar y x),\qquad
\epsilon(\bar z)=\psi(t^{-1}z).
$$
Conjugation by $T(x)D(a)$ gives this formula since $a\equiv1\bmod t$. These weights distinguish $(x,a)$, while the $c$-vectors within each weight are independent. Thus the span has the basis just written. The matrices $T(z)$ translate $x$, the rows $u(0,y)$ modulate it, $D$ translates $a$, and $c_0^\sharp$ sends $(x,c)$ to $(\bar A_{c_0}x,c_0c)$. In particular on the chosen operators the last two factors give regular multiplicities. We use only rows with first entry zero for the next step.

**Embedding the supplied action.** Fix a primitive $p$th root $\zeta$ and write $\epsilon(\bar z)=\zeta^{\ell(\bar z)}$. Let $\beta$ be the alternating form giving the desired commutator in this convention. Take a bilinear form $B_*$ with $B_*-B_*^t=\beta$ by a triangular choice in a basis followed by averaging over $C$. This also works in characteristic two. A $C$-equivariant retraction of $\iota$ exists by averaging. The nondegenerate row-column pairing $\ell(yx)$ now gives a $C$-equivariant choice of rows $r(v)$ with
$$
\ell(r(v)\iota(w'))=B_*(v,w').
$$
The operators $L_v=T(\iota(v))u(0,\widetilde{r(v)})$ on our span have multiplication cocycle $\zeta^{B_*(v,w')}$. Their commutator is the required one. They are carried to $L_{cv}$ by $c^\sharp$.

Match powers and central differences exactly as in §3 by $p$-power roots of unity. The discrepancy between the resulting lift identification and its conjugate by $c$ is a character of $V_*$ with values in $\mu_p$ because the two identifications have the same labels, products and central action. These discrepancies form a $1$-cocycle in $V_*^\vee$. A common correction exists by averaging over the prime-to-$p$ group $C$ to obtain a fixed point for the resulting affine action. This yields an equivariant correspondence of the marked generators after adjoining finitely many $p$-power scalars.

Every needed scalar can be supplied by one $D(a)$ on a common eigenline in the regular unit factor. Indeed the exponent of $(1+tO)/(1+t^LO)$ tends to infinity. In equal characteristic use $(1+t)^{p^j}=1+t^{p^j}$. In mixed characteristic start at depth $r>v_F(p)/(p-1)$, where the binomial expansion increases the depth by exactly $v_F(p)$ on taking a $p$th power. Choose $L$ large enough initially, and take a character attaining the required order by finite abelian character extension. This step concerns the finite scalar marking, chosen before $L$. All the corrected Heisenberg operators are products of single matrices preserving the same space.

For the regular $C$ factor write $P_c$ for the permutation on $k^b$ and $S_c$ for the prescribed stabilizer on the source. There is an embedding $i$ of the irreducible packet into $\mathbf C[k^b]$ for the corrected Heisenberg operators since their central action and nondegenerate label multiplication give a full matrix algebra. On the selected unit eigenline the map
$$
v\longmapsto\sum_{c\in C}P_c i(S_c^{-1}v)\otimes [c]
$$
is injective by its identity component. Equivariance of the marked lifts gives the desired Heisenberg action on every component. Reindexing gives exactly the prescribed $C$ action, including its phase. The group generated by the displayed lifts lies in $K$. Thicken by a normal congruence subgroup fixing the sector, and apply §2 to its actual embedding. The full image algebra on this sector is supplied by its Heisenberg words, so any transported operator on this same sector has a finite expression. Arbitrary graph arrows are not asserted to be individual matrices. This theorem requires no scalar correction on the target representation and no replacement of its inducing subgroup before recovery.

## 8. Evidence, scope and follow-up

The boundary I used is Paper XI §16 lines 1836–1925, the [traditional appendices J.7.5 and O.1–O.6](https://github.com/KomorebiP/The-Komorebi-Program/blob/f8291c47d045467c90bdf3e0729cfe6054466ea6/papers/paper-xi/current/publication/pdfs/Paper_XI_Traditional_v1.1.0.pdf#page=107) and the [progress companion §§1.1–1.3, 10.10 and 12.2](https://github.com/KomorebiP/The-Komorebi-Program/blob/f8291c47d045467c90bdf3e0729cfe6054466ea6/papers/paper-xi/current/publication/pdfs/Paper_XI_Conjecture66_Progress_v0.4.0.pdf#page=6). The earlier research files are in the prior archive with their original directories. In particular the local construction of §1, the root and digit construction of §3, the earlier rank-two lift problem, and the individual-matrix hypotheses of Research IX are inherited. Sections 2 and 4–7 give further arguments for review. I have not made a priority determination.

* The quaternion matrix check used exact multiplication in $\mathbf F_2[t]/(t^3)$. Encoding $a+bt+ct^2$ by $a+2b+4c$, the matrices $g_j$ in row order are $(3,2,4,7)$, $(3,4,2,7)$ and $(5,2,2,1)$. Their squares are all $(5,0,0,5)$ and their ordered product is the identity. Closing under multiplication by $g_0,U,S_0$ gives 48 elements. The discarded $S_1$ also gives 48 modulo $t^3$. Its scalar-square failure shows exactly why counting is insufficient. No general local theorem relies on a search over rings.
* The fixed-position test returns a decision on prescribed subgroup modules and named arrows. It does not universally assert that all possible independently named native simple characters occur. Research VIII, Native, and XV, Edge, give earlier obstructions under stronger requirements. Even with freely movable positions §6 exhibits an obstruction to requiring an additional unramified generator as one matrix. The tame stabilizer in the same example does occur by single matrices.
* H5 is supplied by the finite reconstruction **if** its hypotheses hold. For the quaternion character comparisons one can instead use the earlier explicit factor proof. The projection retains the completed candidate in both cases. None of these arguments proves a purely local simultaneous match for all ranks and Swan conductors. That task remains distinct from attachment. The remaining mixed-characteristic single-matrix problem outside §7 should first be tested on an actual marked source whose $C$-module does not fit in $k^{n-2}$ and whose prescribed central character prevents simple dilation.
* These are written, self-reviewed arguments and a small ring check. The existing Lean proof of the earlier finite-index recovery lemma does not check the new construction, finite bound, or the general arithmetic comparison.

SHA-256 of the base and selected inputs follows. The research series uses the local copies from 29–30 December 2026.

~~~text
237f814020d46011038fc15674cab497a4e7a7546f8283744516d482c3429b46  Paper-XI-Ueda-Reconstruction.zip
a579be9790f04c3738f74ec02a1fdc3e1ae82f664cc00fc450535208ea832a23  source/Paper_XI_Traditional_Final.tex
a15f5ba78334f3b9ea5969b9de53c72b17af55c16151f4c2b619b014052b0210  Traditional v1.1.0 PDF
608bf94c6f41fc2ed1bc6d0898375d3295b6d7b84f8f79bbe2bb15177062669a  Conjecture 66 progress v0.4.0 PDF
d665182bdf62af5d9d09c24a841e959894c8a723436bec854e443c9aeab11c32  Research-IX/Host.md
6a92f46a37c392a752d0ab94a65c9a65ec46421785bba57fe9ed20933c9571d1  Research-IX/Bands.md
d0caa48eb499d689415810d924c4c7fcd878d3dbce2b74bd7cd5799b4adcdba5  Research-IX/Spectrum.md
c4154300247da71c4d1fdcf61a1b7ebe3e7ee76191491f71366509c4aca91d50  Research-XV/Target.md
5b9e65d6b24243aa74a368819cececbf9c585793ff1dbd1fbedc54b3be99b9de  Research-XV/Recovery.md
c073efcceb848ae663d271e82a007d0209433fe8a6c57fafd78ce96422f5a3b3  Research-XV/Plane.md
21479c6be5bf665d2d067b42347256aada49aa05578bd62f8dd363f6b6e07bd7  Research-XV/Marks.md
6d1f0705ffbc2f037f7684e02ba96ccfc094a023f7f1fdf0531988ba5e84068d  Research-XV/Edge.md
f0d18a8131b886cee5d174cc943440119af4cdf0a76fee73f788d0511d4c7cb2  source/Counterexample.md
70b8db447b719df8b33c5276534a3137ce0a50b50f887f5e77f72e8e8cc3ae76  inputs/Quaternion.md
3c574c737b77064535cd0f17d6245e24aa4f36cd3e06d41b86a505ddfff1b474  Reconstruction.md
ef0cd1d487df5819f5403c9e8de14ba2b37d63fef03f81078f7cf7eaa7e74b51  Local-computation.md
~~~
