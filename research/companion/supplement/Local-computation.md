# Finite catalogues and evaluation of local factors

Implementation appendix for the Paper XI comparison · 30 December 2026

I give finite procedures on the two sides separately. For a fixed local field, rank, conductor bound and normalized determinant or center, I can list the irreducible Weil representations and the supercuspidal matrix representations, removing duplicates. For given entries on **one** side I can evaluate the factors of a pair on that side. No step below asks for a geometric label. **Existence of a matching row is a separate theorem.** In particular, termination of these evaluations by itself gives no assertion that the two lists agree.

I use [Research XVI.1, Catalogue §§1–2](inputs/Catalogue.md) (SHA-256 `63c9aca6c6acb70b9a9f56d320c25f1e663fd733f6c0161853e1ab8b24194d72`) for the starting matrix construction. I supply the enumeration, equality tests, integration bounds and arithmetic evaluator here. These are written algorithms and proofs. I have not implemented the full search or assessed practical running times.

## 1. Input, output and normalizations

Let $F$ be a nonarchimedean local field with normalized valuation $v$, uniformizer $t$, integers $O$, residue size $q$, and $|t|=q^{-1}$. Write $U_F^0=O^\times$ and $U_F^a=1+t^aO$ for $a>0$. Use geometric Frobenius, local reciprocity carrying $t$ to geometric Frobenius modulo inertia, normalized parabolic induction and a nontrivial additive character $\psi$ of conductor ideal $O$. Thus the self-dual additive Haar measure gives $O$ volume one. Write $T=q^{-s}$ and evaluate functions as rational functions in $T$, with the positive square root of $q$.

The following specifications are sufficient.

* Use an effective presentation of $F$ and its finite extensions. I require arithmetic on finite residue rings, lifts from a dense exact subfield, valuation and equality there, finite extension and residue field arithmetic, separable polynomial factorization or equivalent root tests, and computations with lattices, norms, traces and finite field embeddings. One may use finite extensions of $\mathbf Q_p$ given by algebraic defining data or Laurent series over a finite field with a chosen parameter. Elements needed only modulo ideals may be computed to requested precision. The character $\psi$ is supplied on finite additive quotients, compatibly, or given by a trace or residue formula.
* A normalized Weil input is a finite Galois extension and a representation of its Galois group, given by exact matrices, or by its character when only the class is needed. Use common composita and restriction maps for joint calculations. A matrix input is a compact induction with the finite tables below or data already converted to such a presentation. The output is an isomorphism class described by such data. Searching for a type in an unspecified black-box representation is outside these conventions.
* Finite group computations use algebraic numbers with equality, linear algebra, and roots of unity. For example one can split the regular representation over a splitting field by decomposing its semisimple algebra, or enumerate algebraic matrices until pairwise inequivalent irreducibles have squared dimensions summing to the group order. Test the commutant for irreducibility and intertwining for equivalence. Complete reducibility and the existence of algebraic models guarantee termination.
* Allow an additional **separate unramified scalar** on each input. For a rank $n$ object twist so that its determinant or central character takes value one on $t$. This requires one $n$th root. Keep the choice and undo it on output. A twist with value $z$ at $t$ replaces $T$ by $zT$ in the untwisted factor, and twists on two entries multiply. No equality test on arbitrary black-box complex numbers is intended. For exact comparisons involving several such scalars, supply arithmetic with equality or keep the scalars as common formal variables when the identities are formal. The compact parts of smooth characters have finite image.

Rank one is ordinary local reciprocity and Tate's calculation. For $n>1$, an irreducible Weil representation $V$ has no inertia invariants, since an irreducible unramified representation is one-dimensional. Each ramification subgroup is normal, so $V$ has a single positive break if wild. Write $b=0$ in the tame case. Then $a(V)=n(1+b)$. The analogous standard conductor on the matrix side is computed independently in §4. When supplied a common standard conductor $c$, take $b=c/n-1$. A negative value gives an empty list for $n>1$.

## 2. A bounded Weil catalogue, including in equal characteristic

For rank $n$ and upper breaks at most $b\ge0$ set

$$
J=(1+8n)^{2n^2},\qquad C=q^{J(1+\lfloor Jb\rfloor)},\qquad
B=nJ^2 C^2,\qquad D=\lceil B(1+b)\rceil .
$$

These very loose bounds serve only to make the enumeration finite. I spell out why normalizing the Frobenius eigenvalues is essential.

**Image bound.** Fix a Frobenius lift $\Phi$ with image $\operatorname{rec}_F(t)$ in the abelianization. Some positive power centralizes the finite inertia image. That power acts by a scalar by Schur's lemma and its determinant is one. The image $G$ is therefore finite. Such a Weil representation extends to the absolute Galois group. Equivalently, after killing the inertia kernel one uses the finite inertia quotient and the continuous extension of the Frobenius powers from $\mathbf Z$ to $\widehat{\mathbf Z}$. Write $I$ for the image of inertia.

Here is an elementary index bound. Conjugate $G$ into the unitary group. For $u>0$ let $S_u$ consist of elements at operator norm distance less than $u$ from the identity, and $N_u=\langle S_u\rangle$. These subgroups are normal. Since

$$
\|[x,y]-1\|=\|xy-yx\|\le2\|x-1\|\,\|y-1\|,
$$

commuting the generators modulo the normal subgroup $N_{2uv}$ gives $[N_u,N_v]\subseteq N_{2uv}$. For $u=1/(4n)$ the lower central series of $N_u$ terminates by finiteness. If its class were $c_0\ge2$, some commutator of $x\in S_u$ with an element of the penultimate nontrivial term would be nonidentity and central in $N_u$. On an irreducible block of $N_u$ on which this commutator is nontrivial it is scalar of determinant one. Its distance from one is at least $2\sin(\pi/d)\ge 4/n$ for that block's dimension $2\le d\le n$. The norm estimate gives at most $4u$, a contradiction. Thus $A=N_u$ is abelian. Representatives of distinct cosets are at least $u$ apart. Pack open balls of radius $u/2$ in the real normed space of complex matrices, of dimension $2n^2$, inside the ball of radius $1+u/2$. This gives $[G:A]\le J$.

Let $E/F$ be the field fixed by $A$ in the extension cut out by the representation. Restriction to $W_E$ splits into characters. The upper numbering subgroup rule gives break at most $\psi_{E/F}(b)\le e(E/F)b$, where this $\psi_{E/F}$ is the inverse Herbrand function. Its slopes are at most the ramification index. By the conductor filtration of reciprocity, the entire inertia image on restriction factors through $O_E^\times/U_E^{1+\lfloor e(E/F)b\rfloor}$. Hence $m=|A\cap I|\le C$. For $j$ the order of $\Phi$ modulo $A$, every conjugate of $\Phi^j$ differs from it by an element of $A\cap I$. These elements commute with $\Phi^j$, so $\Phi^{jm}$ is central and $\Phi^{jmn}=1$ by the determinant normalization. Now $|I|\le Jm$ and $|G/I|\le jmn$, proving $|G|\le B$.

**Field bound.** The faithful normalized representation kills all ramification above $b$, so its entire splitting extension has last upper break at most $b$. The Artin conductor of the regular representation equals the discriminant exponent and is at most $|G|(1+b)\le D$ by integrating codimensions of invariants. For the ramification and different formulas see Serre, *Local Fields*, Chapters III–IV and VI, and for conductor conventions see [Milne, Class Field Theory, Chapter I, 1.8–1.11](https://www.jmilne.org/math/CourseNotes/CFT.pdf#page=32). I invert Milne's reciprocity map to use geometric Frobenius. This leaves its kernels and unit filtrations unchanged.

For every $ef\le B$ take the unramified extension $F_f/F$ of degree $f$. Include $F_f$ itself for $e=1$. For $e>1$ enumerate monic Eisenstein polynomials of degree $e$ over $F_f$ modulo $t^{2D+2}$ with one lift each, retaining separable normal extensions over $F$. Indeed, a uniformizer $\alpha$ of a target extension $L/F_f$ has Eisenstein polynomial $P$ with $v_L(P'(\alpha))$ equal to the different exponent, at most $D$. A chosen congruent polynomial $Q$ satisfies

$$
v_L(Q(\alpha))\ge e(2D+2)>2v_L(Q'(\alpha)),\qquad
v_L(Q'(\alpha))=v_L(P'(\alpha)).
$$

Hensel's lemma supplies a root in $L$, which generates $L/F_f$ by degree. Enumerate the irreducibles of each finite Galois group. Check dimension, breaks, conductor and determinant. To compute lower ramification groups, for each nonidentity automorphism $\sigma$ take the minimum of $v_L(\sigma(x)-x)$ on an integral $O$-basis. This is its minimum on $O_L$ by linearity. Membership in the lower group of index $i\ge0$ means that the minimum is at least $i+1$. Compute the upper numbering by integrating the reciprocal inertia indices, and take invariants by linear algebra.

Compare by inflating to the compositum and comparing characters. A lift of an abelian reciprocity element to a finite Galois group can be obtained by taking a preimage in the finite group. The determinant and the action on inertia invariants do not require knowing any distinguished nonabelian lift. For a rank-one list up to depth $b$, enumerate characters of $O^\times/U_F^{1+\lfloor b\rfloor}$ with uniformizer value one.

## 3. Arithmetic evaluation with no correspondence lookup

**Reciprocity on cyclic quotients.** All linear characters needed below factor through cyclic local extensions $L/H$. For $\sigma\in\operatorname{Gal}(L/H)$ choose $a>0$ such that $\sigma$ acts on residue by geometric Frobenius to exponent $a$. Put $M=a\,\operatorname{ord}(\sigma)$, a multiple of $f(L/H)$. In the compositum of $L$ and the unramified extension $H_M/H$, the compatible pair $g=(\sigma,\Phi_H^a)$ generates a subgroup of order $\operatorname{ord}(\sigma)$ injecting into the residue group. Its fixed field $J_0$ has residue degree $a$ over $H$. The compositum is unramified over $J_0$ and $g$ is its geometric Frobenius. Norm compatibility gives

$$
\operatorname{rec}_H(N_{J_0/H}\varpi_{J_0})|_L=\sigma .
$$

To compare an arbitrary element with these representatives, test whether the quotient is a norm from $L$. The valuation must be divisible by $f(L/H)$. Remove that power of the norm of a uniformizer of $L$. For units, take $k\ge1$ strictly above the last upper break, so $U_H^k$ lies in the norm group. Tabulate unit norms modulo $U_H^k$ from $O_L^\times/U_L^{e(L/H)k}$ by multiplying conjugates. This suffices since each conjugate of $1+\mathfrak p_L^{e k}$ is one modulo $\mathfrak p_H^k O_L$. This uses the local norm theorem and functoriality of reciprocity, as in [Milne, Chapter I](https://www.jmilne.org/math/CourseNotes/CFT.pdf). For the inverse rank-one task from a given multiplicative character, after normalization, one may search finite abelian extensions for its kernel by the same norm test and the existence theorem of local class field theory.

**Induction with virtual dimension zero.** For a finite-image tensor product $V$ on a common Galois quotient $G$, compute

$$
L(s,V)=\det(1-T\Phi\mid V^I)^{-1}.
$$

I compute $\epsilon$ by expressing $V-\dim(V)\,1_G$ as an integral sum of $\operatorname{Ind}_H^G(\chi-1_H)$ with $\chi$ linear. Here is a proof that such an expression can always be found in this setting.

The group is solvable by the wild inertia, tame inertia and residue filtration. Brauer induction reduces the assertion to the permutation defects $\operatorname{Ind}_H^G1_H-[G:H]1_G$. Induct on the index, simultaneously for finite solvable groups. For an intermediate proper subgroup $K$ the defect is the induction of the defect in $K$ plus $[K:H]$ times the defect for $K$ in $G$. For maximal $H$, divide by its core, inflating back afterwards. A minimal nontrivial normal subgroup $A$ of this faithful primitive solvable permutation group is elementary abelian. Its orbits form a block system, hence it is transitive. An abelian transitive faithful group is regular, so $G=A\rtimes H$ in the quotient. Fourier decomposition of $\mathbf C[A]$ gives the trivial line and one summand $\operatorname{Ind}_{A\rtimes H_\chi}^G\tilde\chi$ per nontrivial $H$-orbit of characters of $A$, with $\tilde\chi$ trivial on the stabilizer $H_\chi$. Subtract the induction of the trivial character of each such subgroup. The residual permutation defects have index $[H:H_\chi]\le |A|-1<[G:H]$. This completes the induction. The required coefficients can be found by exhaustive integer search with exact character tests.

For each term let $K$ be the fixed field of $H$ and $\Psi=\psi\circ\operatorname{Tr}_{K/F}$. The contribution is

$$
\frac{\epsilon_K(s,\chi,\Psi)}{\epsilon_K(s,1,\Psi)} .
$$

Raise these ratios to the indicated integer powers and multiply by $\epsilon_F(s,1,\psi)^{\dim V}$. This is the dimension-zero induction law, so no separate induction constants are required. For $Q=|k_K|$, let $h$ be the largest integer such that $\Psi$ kills $\mathfrak p_K^{-h}$, and let $a$ be the conductor exponent of $\chi$. Take $v_K(c)=a+h$. Then

$$
\epsilon_K(s,\chi,\Psi)=Q^{-a/2}\,(Q^{1/2-s})^{a+h}
\begin{cases}
\displaystyle\sum_{u\in O_K^\times/U_K^a}\chi^{-1}(u/c)\Psi(u/c),&a>0,\\
\chi(c),&a=0 .
\end{cases}
$$

Here $Q^{-s}=T^{f(K/F)}$. Use $\gamma=\epsilon L(1-s,V^\vee)/L(s,V)$. For the conventions and induction theorem see [Ueda, *Half-rank twists*, §2.2, (2.1)–(2.5)](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/Half_rank.pdf#page=5). These are properties of Weil factors alone.

## 4. A matrix catalogue and decision of equivalence

Write $G_n=\mathrm{GL}_n(F)$, $Z_n=F^\times I_n$, $K_n=\mathrm{GL}_n(O)$, and $K_{n,l}=1+t^lM_n(O)$ for $l\ge1$. Fix the standard conductor $c\ge n$ and smooth central character $\omega$, normalized by $\omega(t)=1$.

Enumerate hereditary orders $\mathfrak A$ by lattice chains. A chain between a lattice and its multiple by $t$ is a flag in the reduction. Its successive dimensions form a composition of $n$, giving finitely many standard models. Write $\mathfrak P$ for the radical, $e$ for the period, and $B$ for the normalizer. The normalizer shifts the lattice chain, has kernel $\mathfrak A^\times$ on the translations, and the shift by $e$ is multiplication by $t$. In particular, $B/Z_n$ is compact. For each shift modulo $e$ preserving the dimensions one can use adapted bases for the shifted and the original chain to give a representative.

Keep $m=e(c/n-1)$ integral and set $U=1+\mathfrak P^{m+1}$. Enumerate the irreducibles $\lambda$ of the finite group $B/(t^{\mathbf Z}U)$ with central character $\omega$. All quotients are computable by the lattice models and ordinary reduction. For a depth bound $b$ with no center fixed, run over integers $n\le c\le n(1+b)$ and all possible central characters of these finite groups. In rank one use the unit characters of §2.

**Coverage.** Use the extended maximal simple type of a supercuspidal, [Bushnell §§4.1–4.3](https://maths.dur.ac.uk/events/Meetings/LMS/2011/GRAF11/papers/bushnell.pdf#page=10), and the matrix conductor formula [Bushnell–Henniart §§5.1–5.4](https://arxiv.org/pdf/1510.01528#page=21), as in [XVI, Matrix §1](inputs/Matrix.md). Its order has stratum index $m$ as above. The extended type subgroup lies in $B$ by purity of the order and the maximal centralizer order. The simple character is trivial on $U$ since on this deep group its trace parameter satisfies $\beta\mathfrak P^{m+1}\subseteq\mathfrak P$ and the trace of the radical lies in $tO$ in the level-one convention. At level zero use the trivial character of $1+\mathfrak P$. Thus the entire inducing representation is trivial there. Induce first to $B$. Normality preserves triviality on $U$. The resulting representation is irreducible since any direct sum would persist upon induction to $G_n$, and the normalized finite group is semisimple over $\mathbf C$. This produces an entry in the list.

**Intertwining and deduplication.** A candidate survives precisely when there is no intertwining outside $B$. To see this, the restriction of the compact induction to $B$ splits over double cosets. The $\lambda$-isotypic subspace is the identity copy alone exactly under this condition, by Mackey theory. In any nonzero invariant subspace translate a nonzero section to have nonzero value at one and project onto the $\lambda$-isotypic subspace by averaging over $B/Z_n$ with the central action compensated. Evaluation at one is $B$-equivariant, so that value survives. The subspace contains the identity copy and its translates span. Conversely a nonidentity intertwining double coset gives a nonscalar endomorphism, impossible for an irreducible smooth representation here. Irreducibility implies admissibility for these groups, and the identity-fiber coefficient is compact modulo the center, giving supercuspidality by the usual matrix coefficient criterion. Between two surviving entries with equal center, the same double-coset test decides equivalence by existence of a nonzero intertwiner. Finally retain exact standard conductor $c$ by §6 with the trivial rank-one partner.

Here are bounds for these double-coset tests. Take $L\ge1$ large enough for both entries that $K_{n,L}\subseteq U$ and each $b\in B$ normalized by $0\le v(\det b)<n$ has entries and inverse entries in $t^{-L}O$. One obtains $L$ by taking the maximum over the finitely many translation representatives times the lattice order units and their inverses. For $M>2L+n+1$ tabulate normalized elements modulo $t^M M_n(O)$ and their operators. Every lift of a listed residue has that same value, since the relative difference belongs to $K_{n,L}$.

By Cartan decomposition use $g=k_1 A k_2$ up to center with $A=\operatorname{diag}(t^{a_i})$, $0=a_1\le\cdots\le a_n$. The outside factors range modulo $K_{n,L}$. For normalized $b$ in the first group with $g^{-1}bg$ in the second, put $Y=k_1^{-1} b k_1$ and $Z'=k_2(g^{-1}bg)k_2^{-1}$. In the two conjugated finite tables require

$$
Z'_{ij}=t^{a_j-a_i}Y_{ij}.
$$

This is a scalar congruence-intersection test per entry. For $a_j-a_i\ge M+L$ the second residue must be zero and the first is unrestricted within its table. For $a_j-a_i\le-M-L$ interchange them. Every compatible pair lifts entrywise since membership and the operator are constant on each whole tabulated box. Thus capping each adjacent gap at $M+L$ preserves all pairs of operators. Central powers cancel in the intertwining equations. For the single-group test the cap also preserves being outside $B$, since a capped spread exceeds $2L$ whereas normalized elements of $B$ have spread at most $2L$. It suffices to take $a_n\le(n-1)(M+L)$ and solve finitely many simultaneous linear intertwining equations.

## 5. Exact Whittaker functions from an inducing table

Let $N_d$ be the upper unitriangular subgroup of $G_d$. Write $\theta(u)=\psi(\sum_{i<d}u_{i,i+1})$ or its inverse, according to the sign of the model. For $x\in G_d$ let $h(x)$ be the least nonnegative integer bounding the denominators of both $x$ and $x^{-1}$, so all their entries belong to $t^{-h(x)}O$. We have $h(xy)\le h(x)+h(y)$.

Take a surviving induction $\pi=\mathrm{c\!-\!Ind}_{B}^{G_d}\lambda$ from §4, acting by right translation. Look for $D\in G_d$ and a nonzero row $\ell$ on the inducing space satisfying

$$
\ell\lambda(D^{-1}uD)=\theta(u)\ell
\qquad (u\in N_d\cap DBD^{-1}).
$$

Then for a vector $v_0$ define

$$
W_{v_0}(uDb)=\theta(u)\ell\lambda(b)v_0,\qquad
W_{v_0}(x)=0\quad(x\notin N_dDB).
$$

The equations give well-definedness, and right $K_{d,L}$-invariance gives smoothness everywhere. This map from the inducing space is $B$-equivariant, so compact Frobenius reciprocity extends it to a nonzero map from $\pi$ into the smooth Whittaker induction. Irreducibility identifies its image with a Whittaker model. Conversely a Whittaker embedding exists by genericity of supercuspidals of $\mathrm{GL}_d$. Evaluate the images of the sections supported on $B$ at a point $D$ where one is nonzero. The resulting row satisfies the displayed equations. Smoothness allows $D$ in the enumerated dense subgroup. A finite algebraic linear system having a nonzero complex solution has a nonzero algebraic solution. Thus I can search for $D$ and take any basis vector with $\ell v_0\ne0$. Rank one simply uses the character.

**Finite tests.** To evaluate at $y$, put $z=\lfloor(v(\det y)-v(\det D))/d\rfloor$ and test $b_0=t^{-z}D^{-1}u^{-1}y$ against the normalized table. Whenever a solution exists,

$$
u^{-1}=Dt^zb_0y^{-1},\qquad
R=h(D)+h(y)+L+|z|
$$

give a lower valuation bound $-R$ on its entries. Enumerate the strictly upper entries of $u^{-1}$ in $t^{-R}O/t^P O$ with $P=M+|z|+h(D)+h(y)$. The table lookup is constant on every box. The character is also constant there since the first superdiagonal of the inverse is the negative of the original one. Any successful box gives the value and an empty search gives zero. For the row equations use $y=D$ and enumerate $u$ in place of $u^{-1}$, retaining all successful boxes. This proves their finiteness.

**Translation and duality.** The translates $\rho(a)W(x)=W(xa)$ of one such nonzero function span the whole model by irreducibility. Dense arithmetic translates suffice by right invariance. The support lies in $N_d Z_d C$ with $C=D B_0$ for the compact set $B_0$ of normalized elements, and $h(c)\le A=h(D)+L$ there. Translation replaces $C$ by $Ca^{-1}$, increases the bound by at most $h(a)$, and permits right level $L+2h(a)$ by conjugation. With $w_d$ the antidiagonal identity, the contragredient function is

$$
\widetilde W(x)= W(w_d\,{}^t x^{-1}).
$$

It uses the opposite sign, and the new compact part is $w_d\,{}^t C^{-1}$ with the same bound and level. Indeed $w_d\,{}^t u^{-1} w_d$ lies in $N_d$ with character inverted, and inverse transpose preserves $K_{d,L}$. The model and functional equation conventions are those of [Jacquet–Liu, §2, Theorem 2.3](https://arxiv.org/pdf/1601.03656#page=6).

## 6. Unequal ranks and the standard conductor

Take supercuspidals $\pi,\tau$ of ranks $n>r\ge1$, and use functions $W,W'$ with signs $\psi,\psi^{-1}$. Put $b=n-r$. For $0\le j\le b-1$ and $X\in M_{j,r}(F)$, let $X'$ denote $X$ with $b-j$ zero rows appended. Set

$$
H(g,X)=\begin{pmatrix}g&0\\X'&I_b\end{pmatrix},
\qquad
Z_j(s,W,W')=\int_{N_r\backslash G_r}\int_{M_{j,r}(F)}
W(H(g,X))W'(g)|\det g|^{s-b/2}\,dX\,dg.
$$

The two characters cancel on $N_r$. Use self-dual measure on each additive entry. Use the same quotient measure in the two integrals of the [Jacquet–Piatetski-Shapiro–Shalika functional equation, as in Jacquet–Liu (2.1)–(2.2)](https://arxiv.org/pdf/1601.03656#page=6),

$$
Z_{b-1-j}\big(1-s,\rho(\operatorname{diag}(I_r,w_b))\widetilde W,\widetilde{W'}\big)
=\omega_\tau(-1)^{n-1}\gamma(s,\pi\times\tau,\psi) Z_j(s,W,W').
$$

**Support bounds.** Take common integers $A,l\ge1$ bounding the compact parts and the right levels from §5. The following argument applies to both integrals. If the integrand is nonzero, write $H=u z c$ with $u\in N_n$, central scalar $z$ and $h(c)\le A$. Its last row is $e_n$, so $|v(z)|\le A$ by applying the bounds on $c$ and $c^{-1}$ to that row. Hence $|v(\det g)|\le2nA$. The bottom block gives

$$
(X',I_b)=z u_{22}(c_{21},c_{22}),\qquad
X'=c_{22}^{-1}c_{21},\qquad \det(c_{22})=z^{-b}.
$$

The cofactor bound puts every entry of $X$ in $t^{-2bA}O$. Similarly $g=u'z'c'$ from the smaller support has $|v(z')|\le(2n+1)A$ by its determinant. Thus modulo $N_r$ it admits a representative of height at most $H_0=(2n+2)A$.

**Haar sums.** Normalize $K_r$ and $N_r(O)$ to volume one on their respective groups. For left $N_r$-invariant integrands the quotient rule from Iwasawa decomposition is

$$
\int_{N_r\backslash G_r} f(g)\,dg
=\sum_{a\in\mathbf Z^r}\delta(t^a)^{-1}\int_{K_r} f(t^a k)\,dk,\qquad
\delta(t^a)=\prod_{i<j}|t^{a_i-a_j}|,
$$

where $t^a$ is diagonal. The inverse modulus is the left Haar weight in upper triangular coordinates $u t^a$, from conjugation on the upper entries. Diagonal units are absorbed in $K_r$. The normalizing constant is one by applying the group formula to the indicator of $K_r$.

Only $|a_i|\le2r H_0$ are needed. Indeed the minimum valuation of the minors on the last $i$ rows is invariant under left $N_r$ and right $K_r$, and equals the sum of the last $i$ exponents. A representative of height $H_0$ bounds this minimum between $-iH_0$ and $iH_0$ by applying the $i$th exterior powers of the matrix and its inverse. Subtract successive sums.

For each $a$ average over $K_r/K_{r,R}$ with $R=l+2bA$. Sum the entries of $X$ over $t^{-2bA}O/t^lO$ with volume $q^{-ljr}$ per matrix box. Indeed, for $k_0\in K_{r,R}$ and a perturbation $Y-X$ with entries in $t^lO$,

$$
H(g,X)^{-1}H(gk_0,Y)
=\begin{pmatrix}k_0&0\\Y'-X'k_0&I_b\end{pmatrix}\in K_{n,l}.
$$

The smaller function is unchanged as well. These instructions compute a Laurent polynomial in $T$, including for $j=0$ when the matrix integral has mass one. To evaluate the dual integral replace its variable by $q^{-1}T^{-1}$.

**Nonzero denominator.** Enumerate pairs of translates of the two fixed functions from §5, testing $Z_0$ for nonvanishing as a Laurent polynomial. For each fixed $j$ the JPSS integrals span a nonzero fractional ideal. Bilinearity and the spanning assertion in §5 therefore force the search to terminate. For that same pair compute the dual integral with $j$ replaced by $b-1$ and divide by $\omega_\tau(-1)^{n-1}Z_0$. This yields $\gamma$. The two $L$-factors are one for unequal supercuspidal ranks by [JPSS, Proposition 8.1](https://www.math.columbia.edu/~hj/Rankin%20Selberg%20convolutions.pdf), so the result is also $\epsilon$. With $r=1$ and $\tau=1$ the exponent of $T$ in this monomial is the standard conductor of $\pi$ in the normalization of §1. This completes the filter in §4 without using a correspondence.

## 7. Equal ranks

For completeness the same method works at $r=n$. The JPSS integral is

$$
Z(s,W,W',f)=\int_{N_n\backslash G_n}
W(g)W'(g) f(e_n g)|\det g|^s\,dg.
$$

The dual integral $Z(1-s,\widetilde W,\widetilde{W'},\widehat f)$ equals $\omega_\tau(-1)^{n-1}\gamma(s,\pi\times\tau,\psi)Z(s,W,W',f)$ with the positive self-dual Fourier transform. See [JPSS, §2](https://www.math.columbia.edu/~hj/Rankin%20Selberg%20convolutions.pdf) and [Ueda, §2.3, (2.6)](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/Half_rank.pdf#page=6). Take indicators of $x_0+t^mO^n$ for integral $m$ and dense arithmetic centers. Their transforms are $q^{-mn}\psi(x_0\,{}^ty)1_{t^{-m}O^n}(y)$. For either function choose $P\ge1$ so its support lies in $t^{-P}O^n$ and it is constant modulo $t^PO^n$. It suffices to bound $|m|$ and the denominators of the entries of $x_0$ by $P$ in valuation units.

Write $g=t^j g_0$ with $g_0=t^a k$ and $a_n=0$. The minimum valuation of the last row of $g_0$ is zero. If $W(g_0)\ne0$, the last-row argument of §6 gives a representative modulo $N_n$ of height at most $2A$. Thus $|a_i|\le4nA$ suffices. The Haar weight is independent of $j$. For $j<-P$ the test function vanishes. For $j\ge P$ it takes the value $f(0)$. Thus the sum from $P$ on is its first term divided by

$$
1-\omega_\pi(t)\omega_\tau(t) T^n.
$$

The formula follows first in the domain of convergence and then as rational functions. Average over $K_n/K_{n,\max(l,2P)}$ since the last row after scaling has entries of valuation at least $-P$ for the relevant finite range. Repeat for the dual integral. The box indicators span the Schwartz space, so the denominator search of §6, now also enumerating boxes, terminates by the equal-rank fractional ideal theorem.

To extract $\epsilon$ separately use [JPSS, Proposition 8.1](https://www.math.columbia.edu/~hj/Rankin%20Selberg%20convolutions.pdf),

$$
L(s,\pi\times\tau)^{-1}
=\prod_{z:\ \tau\simeq\pi^\vee\otimes(\chi_z\circ\det)} (1-zT),
$$

where $\chi_z$ is unramified with $\chi_z(t)=z$. Only $z^n=\omega_\tau(t)\omega_\pi(t)$ can occur, and the unit parts of the centers must be inverse. For normalized inputs these are finite tests by §4. The contragredient uses the dual inducing table by the invariant pairing obtained by summing the fiberwise pairings over $B\backslash G_n$ and irreducibility of the two admissible inductions. Twisting multiplies the operators by the indicated determinant character. Compute the dual $L$-factor likewise and apply the definition of $\gamma$ from §3.

The output of this appendix consists of finite lists and exact rational functions for any specified finite collection of pairs. A rule specifying sufficient test rows, a separation theorem and a proof that a matching row exists must be supplied to turn these computations into a correspondence.
