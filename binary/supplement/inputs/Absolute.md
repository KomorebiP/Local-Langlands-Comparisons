# Fixing the absolute phase by cyclic induction

**Theorem.** Take precisely the representations and normalization of XV, Pairs, §1 (earlier working file). For every $2\le d\le\lfloor n/2\rfloor$, every common primitive conductor $N\ge3$ and every residue characteristic,
$$
\gamma(s,\pi_\tau\times\pi_\vartheta,\psi_*)=
\gamma(s,\operatorname{Ind}(\xi_n\tau)\otimes\operatorname{Ind}(\xi_d\vartheta),\psi_*).
$$
Here induction on the right is Weil induction from the respective unramified local extensions, with characters interpreted by reciprocity and $\xi_j$ unramified with $\xi_j(t)=(-1)^{j-1}$. The odd finite expressions in Middle, §1 (earlier working file) satisfy $M=W$ exactly. Scaling gives the prescribed additive character. In these unequal ranks the $L$-factors on both sides and for the duals are one, so this compares epsilon factors as well.

The even comparison is already local in XV. I give a global argument to determine the residue constant in the odd case. The only global representations constructed here are over function fields. The proof uses the trace formula for cyclic automorphic induction and stability of highly twisted factors. It requires neither preservation of pair factors under local Langlands nor compatibility of automorphic induction with the local correspondence. I use those parts of the type construction and trace formula that precede those identifications.

## 1. Local identification by one twisted character

First let $F=k((t))$ and let $E/F$ be unramified of degree $j\ge2$. Let $\tau$ be unitary of the specified primitive kind in degree $j$. The type of [Boyarchenko–Weinstein, Theorem 2.5 and §5.4](https://arxiv.org/pdf/1303.5795#page=8) gives the actual compact induction $\pi_\tau$ used in XV. Its center acts by $\tau|_{F^\times}$. Take an unramified character $\kappa$ with kernel the norm group, hence of order $j$. On induction from $E^\times K_{j,a}$ the determinant valuations of the inducing subgroup lie in $j\mathbf Z$. Multiplication of inducing functions by $\kappa(\det g)$ or its inverse, according to intertwiner direction, exhibits $\kappa$-stability. The intertwiner is one on the inducing cosets in $F^\times\mathrm{GL}_j(O)$.

For a unit $x\in O_E^\times$ of full residue degree, the twisted trace for this intertwiner is
$$
c_j\sum_{\sigma\in\operatorname{Gal}(E/F)}\tau(\sigma x),
\qquad c_j\ne0
$$
with constant independent of $x$. Here is the trace justification. Induce first to $F^\times\mathrm{GL}_j(O)$ as in XIV, Classification (earlier working file). A lattice stable under $x$ is an $O_E=O[x]$-module, hence is homothetic to $O_E$ by a power of $t$. The same unique vertex works throughout a small open neighborhood inside the maximal compact since irreducibility of the residue polynomial is open and the generated order is maximal unramified. Test by functions supported there. The operator is finite rank by admissibility and smoothness of the test. On the direct sum indexed by vertices only the base vertex can have a nonzero diagonal block. The intertwiner acts there as one. The finite trace on that block is computed by the Galois cosets as in XIV, using the type trace on full-degree units. This proves the formula as a local character identity.

Use Henniart–Lemaire, [Chapter III, §§2.2–2.6](https://numdam.org/item/10.24033/msmf.436.pdf#page=148) and [§3.10, corollary](https://numdam.org/item/10.24033/msmf.436.pdf#page=158), with their $m=1$ and extension degree $j$. Since $\pi_\tau$ is generic and unitary, it is a $\kappa$-lift of a unitary character $\chi$ of $E^\times$. On the units above, both absolute discriminants are one. In the torus case the transfer product $\Delta'$ of §2.2 is the product of differences of distinct conjugates up to ordering sign, hence a unit. The auxiliary $e$ can be a unit, so $\kappa(e\Delta')=1$. The Galois conjugations are represented by integral invertible matrices, also of $\kappa$-value one. The character identity and uniqueness of the intertwiner up to scalar therefore give
$$\sum_\sigma\chi(\sigma x)=C\sum_\sigma\tau(\sigma x),\qquad C\ne0.$$

Fix a Teichmüller unit $u$ generating the residue multiplicative group. Vary $x=uv$ over $v\in U_E^1$. The $j$ restrictions of the conjugates of $\tau$ are already distinct on the final nontrivial digit by trace duality. All $j$ Fourier coefficients are nonzero. Consequently all $j$ characters on the left must occur once and, after conjugating $\chi$, its principal-unit restriction equals that of $\tau$. Reading the corresponding coefficient gives $\chi(u)=C\tau(u)$. The square $u^2$ still has full residue degree since $(q^j-1)/2>q^{j/2}-1$. The same coefficient at $u^2$ forces $C^2=C$, hence $C=1$. We have equality on all units. Finally the central character identity of §2.6, remark (3), gives
$$
\tau(t)=\kappa(t)^{j(j-1)/2}\chi(t)=(-1)^{j-1}\chi(t).
$$
Thus the inducing character is precisely $\xi_j\tau$ up to conjugacy. In particular the sign here is fixed before any epsilon comparison.

## 2. Simultaneous global data

Take $K=k(u)$, the rational place $o$ at $u=0$, and $K_j=k_j(u)$, identifying $u$ with $t$ locally. Use $j=n,d$ separately. These cyclic extensions are inert at $o$. A large-degree place of degree coprime to $j$ is inert, and one of degree divisible by $j$ splits completely. There are such places outside any finite list.

I use the construction in [Henniart–Lemaire, III.4.1 and III.4.6–4.9](https://numdam.org/item/10.24033/msmf.436.pdf#page=165) with prescribed local character $\chi_j=\xi_j\tau_j$, where $\tau_n=\tau$ and $\tau_d=\vartheta$. It provides a Hecke character $X_j$ of $K_j$ with that component and a cuspidal $\Pi_j$ over $K$ such that

* at $o$, $\Pi_{j,o}$ is the $\kappa$-lift of $\chi_j$ and hence is the compact induction above by uniqueness in III.2.6,
* away from finitely many places the unramified Satake parameter of $\Pi_j$ is the induction from $X_j$, with all places above the base place included.

More explicitly, III.4.7 supplies concordant cuspidal tests at a large inert auxiliary place. III.4.8 uses a split place to isolate the geometric term and a pseudo-coefficient at $o$. For $\mathrm{GL}_1$ the local character is square integrable modulo center. III.4.9 arranges a nonzero contribution with concordant tests. III.4.6 gives the unramified induction and the lift at the distinguished place, which is distinct from the inert auxiliary place. This is an existence assertion for a specially chosen globalization. It makes no assertion about an arbitrary extension of the local character. The two constructions can have different auxiliary places. Only $K,o$ must be common. The later compatibility theorem IV.1.9 would import the correspondence being avoided here.

## 3. Isolating the place without a global Langlands parameter

Let $A_{j,v}$ be the direct sum of the local Weil inductions from the characters $X_{j,w}$ for $w\mid v$. Its determinant is the component of a global character. Indeed it is the restriction of $X_j$ to the base idèles times the permutation sign of the extension, by the transfer formula for determinants of induced representations. The latter sign is a character of the degree in this constant extension. This determinant agrees with $\omega_{\Pi_j}$ at every good place by Satake, therefore everywhere. A quotient supported at finitely many places that is trivial on $K^\times$ is trivial by weak approximation.

Fix a global additive character $\Psi$ using residues of the differential $du$ and a nontrivial additive character of $k$. Its conductor exponent at finite places is zero and at infinity is even. Take a finite set $S$ containing $o$, infinity and all bad places for both sets of data. Choose a global finite-order character $\zeta$ trivial at $o$ and as deep as needed at every $v\in S$ other than $o$, unramified elsewhere. Indeed specify arbitrarily deep unit characters at these places trivial on residue units. The product is trivial on $k^\times$. On the rational curve the degree-zero idèle classes are the product of all unit groups modulo diagonal constants since every degree-zero divisor is principal. Split degree by the uniformizer idèle at $o$ and assign it value one. This gives the required character, including the value on the entire target multiplicative group.

Consider the two systems
$$
(\Pi_n\otimes\zeta)\times\Pi_d,\qquad
(A_n\otimes\zeta)\otimes A_d .
$$
For the first use the global Rankin–Selberg functional equation in [Henniart–Lomelí, Theorem 2.2(vii) and §2.6](https://arxiv.org/pdf/1305.5452#page=3), using the JPSS factors. For the second the identical form of partial functional equation follows just by multiplying Tate functional equations. Indeed $K_n\otimes_K K_d$ is the product of $\gcd(n,d)$ copies of $k_{\operatorname{lcm}(n,d)}(u)$. On each factor use the product of $X_n,X_d$ pulled back by the two norms belonging to that factor, times $\zeta$ pulled back by the base norm. At every $v$, local Mackey decomposition and reciprocity give exactly the displayed tensor as the direct sum of the corresponding local inductions. This follows as well by tensoring the two permutation bases and grouping the pairs into orbits. Trace is used for the additive character. All local extensions here are unramified, and the induction constant is the permutation sign raised to the additive conductor exponent. It is one even at infinity. The induced $L$-factors agree by the induction formula. This proves the required equation without any global Galois association theorem.

The two partial $L$-functions outside $S$ coincide, also for duals. At $v\in S$ other than $o$, choose lists of characters $\alpha_i$ and $\delta_h$ of lengths $n,d$ with products the two original local central characters. For sufficiently deep $\zeta_v$ the automorphic gamma factor is
$$
\prod_{i,h}\gamma(s,\zeta_v\alpha_i\delta_h,\Psi_v)
$$
by [Jacquet–Shalika, Proposition 4.1 and §4.2(1), p. 326](https://www.math.columbia.edu/~hj/Highly%20ramified.pdf#page=9). At infinity first use a conductor-zero character as in their section 1.1. Scaling back multiplies both compared expressions by the same factor since their central data coincide. The same product is obtained on the Weil side. Apply [Deligne–Henniart, Theorem 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) to the virtual difference
$$
A_{n,v}\otimes A_{d,v}-\bigoplus_{i,h}\alpha_i\delta_h .
$$
It has rank zero and determinant one. Choose the break of $\zeta_v$ greater than twice all relevant upper breaks and positive. This works also after the unramified shift for $s$. No inertia invariants survive on either side or for duals, so epsilon equality gives gamma equality. The finitely many depths may be chosen simultaneously. Dividing the two partial functional equations as meromorphic identities leaves equality at $o$ because $\zeta_o=1$. Additive rescaling follows by the two determinants as in XV, §9 (earlier working file).

## 4. Returning to arbitrary fields

Take an arbitrary odd-level input in the theorem. Retain just $k,\epsilon,\beta,\gamma$ of Middle (earlier working file). Over $k((t))$ take level three and lift the two final characters with these parameters and signs. Use the additive character reading the coefficient of $t^{-1}$ through $\epsilon$. The characters on $U^2/U^3$ extend to the finite abelian unit quotients by divisibility of $\mathbf C^\times$. Take them unitary with uniformizer value one. The full residue degrees ensure primitivity. Sections 1–3 give the desired equality there, and hence $M/W=1$ for these residue data. The invariance in Middle, §5, transports the exact number one to the original field, level, characters and lifts. This argument also covers arbitrary unramified parts since they divide out before the finite comparison. This final transfer requires no close-fields limit or bound on absolute ramification. The earlier trace formula has its own inputs, including the fundamental lemma discussed in III.2.4.

In positive characteristic §§1–3 themselves do not require the common level or the rank inequality for the gamma comparison between these primitive unitary types. Unramified twists remove unitarity by shifting $s$. The finite transport to mixed characteristic proved here uses exactly the integral range of XV. In particular, the rank-eight example with a torus element of degree four causes no loss of information. The character identity in §1 was evaluated at unrelated full-degree units for selection only.

Combined with XIV, Direct (earlier working file) and XIV, Separation (earlier working file), this proves the absolute factor comparisons needed for that finite separating family in **both** parities. Its separation assertion still quantifies over the specified list. Extending that assertion to all supercuspidals would require a different argument.
