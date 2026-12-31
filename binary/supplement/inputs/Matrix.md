# A conductor test against every supercuspidal matrix competitor

I work entirely on the general linear group side. The inputs are simple-character theory, the explicit Rankin–Selberg conductor theorem and the unramified compact types of XIV, Classification (earlier working file). The proof uses no identification of a Weil parameter and no comparison of factors across a correspondence.

Let $F$ be a nonarchimedean local field with ring $O$, uniformizer $t$, residue field $k$ of order $q$, and additive character $\psi$ of conductor ideal $O$. Put $\psi_1(z)=\psi(t^{-1}z)$ and $\epsilon(\bar z)=\psi_1(z)$ for $z\in O$. This is the level-one convention for simple characters. Fix $n\ge2$, $N\ge3$, and put
$$
\ell=N-1,\qquad a=\lfloor N/2\rfloor,\qquad b=\lceil N/2\rceil,\qquad h=\lfloor n/2\rfloor.
$$
Write $\operatorname{Ar}(\pi\times\sigma)$ for the Rankin–Selberg conductor exponent, the degree of the epsilon monomial in $q^{-s}$ for our conductor-zero $\psi$. Take complex smooth representations throughout.

For the unramified extension $F_j/F$ of degree $j$, let $\pi_\tau$ be the [Boyarchenko–Weinstein type construction, Theorem 2.5](https://arxiv.org/pdf/1303.5795#page=8) on $\mathrm{GL}_j(F)$ for a primitive character $\tau$ of $F_j^\times$ of conductor $N$. Here primitive means that the last coefficient $u\in k_j^\times$ defined by
$$\tau(1+t^\ell z)=\epsilon(\operatorname{Tr}_{k_j/k}(u\bar z))$$
has degree $j$ over $k$. Indeed the final digit of every nonidentity conjugate ratio is nontrivial exactly under that condition. For $j=1$ simply use $\pi_\tau=\tau$. Every prescribed nonzero last coefficient occurs with $\tau(t)=1$, by extension from a subgroup of the finite unit quotient.

**Matrix conductor theorem.** For an arbitrary irreducible supercuspidal $\pi$ of $\mathrm{GL}_n(F)$, the following are equivalent.

1. It is some $\pi_\tau$ of degree $n$ and conductor parameter $N$, with no restriction on $\tau(t)$.
2. $\operatorname{Ar}(\pi\times\sigma)=njN$ on the rank-$j$ matrix tests of XIV, Separation, §1 (earlier working file) before the common scalar twist. Use all the above $\pi_\tau$ of ranks $1\le j\le h$ with $\tau(t)=1$, and the shallower rank-one characters trivial at $t$.
3. The same conductor equalities hold just for the trivial character and one test of conductor parameter $N$ per Frobenius orbit of nonzero coefficients of full degree $j$ for every proper divisor $j$ of $n$.

No central character condition is needed for this part. An unramified change to a test does not change its conductor. A fixed determinant twist on the competitor is handled by the inverse twist on the tests. The theorem concerns membership in the full primitive family. It does not impose a preassigned terminal character or the extra numerical constraints of an individual XII carrier.

## 1. The matrix conductor formula

I use [Bushnell–Henniart, §§5.1–5.4, especially (5.1.1), (5.4.1) and (5.4.2)](https://arxiv.org/pdf/1510.01528#page=21). Their conductor formula is the reformulation of [Bushnell–Henniart–Kutzko, Theorem 6.5](https://doi.org/10.1090/S0894-0347-98-00270-7). Only the simple-character and matrix-conductor results of §§4–5 are needed.

Write $\Theta_\rho$ for the endo-class of a supercuspidal $\rho$, and $m_\Theta$ for its normalized level. The trivial endo-class has level zero. For $\pi$ of rank $n>1$,
$$\operatorname{Ar}(\pi\times 1)=n(1+m_{\Theta_\pi}).$$
For a supercuspidal $\sigma$ of rank $j<n$ let $x=\mathbb A(\Theta_{\sigma^\vee},\Theta_\pi)$ be the simple-character distance. Then
$$
\operatorname{Ar}(\pi\times\sigma)
=nj\big(1+\Phi_{\Theta_{\sigma^\vee}}(x)\big)
=nj\big(1+\Phi_{\Theta_\pi}(x)\big). \tag{1}
$$
The dual on the distance side is essential. The correction in the Swan formula counts unramified twists identifying one representation with the dual of the other. It vanishes by unequal ranks, even when the endo-classes compared in (1) coincide.

For simultaneous realizations on a hereditary order $\mathfrak A$ of period $e$, write $\mathfrak P$ for its radical and $U_{\mathfrak A}^i=1+\mathfrak P^i$ for $i\ge1$. The distance is the least $s/e$, $s\in\mathbf Z_{\ge0}$, at which the two simple characters restricted to their respective $H^{s+1}=H^1\cap U_{\mathfrak A}^{s+1}$ intertwine. This value is independent of the common realization. Intertwining at that truncation implies conjugacy, as in §5.1. For unequal normalized levels the distance is their maximum. For the trivial class against $\Theta$ it is $m_\Theta$.

By [§§4.1–4.4](https://arxiv.org/pdf/1510.01528#page=15), $\Phi_\Theta$ is strictly increasing and equals the identity from $m_\Theta$ onwards. For a minimal unramified parameter of degree $j$ and level $\ell$ the only normalized jump is $\ell$ and the slope below it is $1/j$. Hence
$$
\Phi_\Theta(x)=\ell(1-1/j)+x/j\quad (0\le x\le\ell). \tag{2}
$$
This includes the scalar case $j=1$, where the derivative does not change at the endpoint.


## 2. Detecting a proper leading residue field

Assume the trivial test gives $nN$. By §1 the endo-class has positive level $\ell$. Choose a maximal simple character $\theta$ contained in $\pi$, attached to a simple stratum $[\mathfrak A,m,0,\beta]$ in $M_n(F)$. I use [Bushnell, §4.3, classification theorem](https://maths.dur.ac.uk/events/Meetings/LMS/2011/GRAF11/papers/bushnell.pdf#page=11) and [Bushnell–Henniart, (4.2.1)](https://arxiv.org/pdf/1510.01528#page=16). Set $E_0=F[\beta]$. The order is $E_0$-pure and $e=e(\mathfrak A)=e(E_0/F)$. Moreover $m=e\ell$ and $v_{E_0}(\beta)=-e\ell$.

For clarity, on $U_{\mathfrak A}^m$ one has
$$
H^m(\beta,\mathfrak A)=U_{\mathfrak A}^m,\qquad
\theta(1+Y)=\psi_1(\operatorname{tr}(\beta Y)). \tag{3}
$$
In fact this holds at every index from $\lfloor m/2\rfloor+1$ onwards. For minimal elements it is [Bushnell, §§3.1–3.2](https://maths.dur.ac.uk/events/Meetings/LMS/2011/GRAF11/papers/bushnell.pdf#page=9). In the nonminimal case [§6.5](https://maths.dur.ac.uk/events/Meetings/LMS/2011/GRAF11/papers/bushnell.pdf#page=20) replaces $\beta$ by an approximant $\gamma$ at an index $r<m$. On this deep subgroup the character of the approximant is multiplied by the trace character for $\beta-\gamma$, giving (3) by induction. In particular minimality of the original $\beta$ is not required.

Take $\alpha$ to be the Teichmüller lift in $O_{E_0}$ of the residue of the unit $t^\ell\beta$, and put $L=F[\alpha]$. Then $L/F$ is unramified of degree $d=[k(\bar\alpha):k]$ and $d\mid [E_0:F]\mid n$. Indeed the root of unity lifting the residue generates the unramified extension of that degree by Hensel lifting its separable residue polynomial factor. This works even if $E_0/F$ has an inseparable part. The element $t^\ell\beta-\alpha$ belongs to $\mathfrak p_{E_0}\subset\mathfrak P$ by purity of the lattice chain. Consequently
$$\beta-t^{-\ell}\alpha\in\mathfrak P^{1-m}.$$

Suppose $d<n$, hence $d\le h$. Choose the indicated test $\sigma=\pi_\vartheta$ of rank $d$ with last coefficient $-\bar\alpha$ up to conjugacy. Identify its unramified field with $L$ so this coefficient is exactly $-\bar\alpha$. The type theorem gives the following explicit simple character of $\sigma^\vee$. Choose $D\in O_L$ such that
$$
\vartheta^{-1}(1+z)=\psi(\operatorname{Tr}_{L/F}(t^{-N}Dz)),\qquad z\in t^b O_L .
$$
It exists by $2b\ge N$ and unramified trace duality, and $\bar D=\bar\alpha$. Thus $\gamma=t^{-\ell}D$ is minimal over $F$ since $e(L/F)=1$ and its normalized residue generates $k_L$. In the maximal order on $L$ as an $F$-space, the minimal simple-character group is $U_L^1 K_{d,b}$ with $K_{d,i}=1+t^iM_d(O)$. On it the character is $\vartheta^{-1}$ on $U_L^1$ and the trace character for $\gamma$ on $K_{d,b}$. This is exactly [Bushnell, §3.2](https://maths.dur.ac.uk/events/Meetings/LMS/2011/GRAF11/papers/bushnell.pdf#page=9), since the centralizer here is the field. The scalar action follows from [Boyarchenko–Weinstein, Theorem 2.5(a),(b)](https://arxiv.org/pdf/1303.5795#page=8) by factoring an element of $K_{d,b}$ into its field-unit and trace-orthogonal parts as in XIV, Classification §2. The inverse character occurs on the dual identity fiber. For $d=1$ the group is simply $U_F^1$, the character is $\vartheta^{-1}$ there, and this argument needs no higher-rank construction.

Transfer that simple character for $\gamma$ onto $\mathfrak A$, which is $L$-pure since $L\subseteq E_0$. This uses [Bushnell, §5.2 and §5.3](https://maths.dur.ac.uk/events/Meetings/LMS/2011/GRAF11/papers/bushnell.pdf#page=12). Transfer preserves the endo-class, and the new stratum has integer index $m$. Because $D-\alpha\in tO_L$, we still have $\beta-\gamma\in\mathfrak P^{1-m}$. Formula (3) gives identical characters on $U_{\mathfrak A}^m$. Indeed $\operatorname{tr}(\mathfrak P)\subset tO$, seen in a lattice-chain basis where the radical reduces to strictly block triangular matrices. Therefore
$$
x\le(m-1)/e<\ell,\qquad
\operatorname{Ar}(\pi\times\sigma)=ndN-n(\ell-x)\le ndN-n/e<ndN. \tag{4}
$$
Here (2) applies to the test side of (1). The strict drop uses only the last coefficient, so one arbitrary extension for each orbit suffices. This also treats $d=1$ and residue characteristic dividing either rank. Thus condition 3 forces $d=n$.

## 3. Full degree recovers the compact type

Now $d=n$. Since $L\subseteq E_0$ and $[E_0:F]\mid n$, we have $E_0=L=E$, the unramified degree $n$ field. The period is one. Identify the space with $E$ and the defining lattice with $O_E$ by rescaling an $O_E$-stable lattice of rank one. Thus $\mathfrak A=\operatorname{End}_O(O_E)$, $K=\mathfrak A^\times$ and $K_i=1+t^i\mathfrak A$. Write $B=t^\ell\beta$. Its reduction generates $k_n$, so $O[B]=O_E$ by reduction and Nakayama. This also makes $\beta$ minimal over $F$.

By [Bushnell, §§3.2, 4.1 and 4.3](https://maths.dur.ac.uk/events/Meetings/LMS/2011/GRAF11/papers/bushnell.pdf#page=9), the simple character lives on $H^1=U_E^1K_b$, its normalizer is $J^+=E^\times K_a$, and its space in $\pi$ affords an irreducible $\Lambda$ with
$$
\pi\simeq\operatorname{c-Ind}_{J^+}^{\mathrm{GL}_n(F)}\Lambda .
$$
In these formulas $\lfloor\ell/2\rfloor+1=b$ and $\lfloor(\ell+1)/2\rfloor=a$. On $H^1$ the representation $\Lambda$ acts by $\theta$, in particular by $\chi_B(1+Y)=\psi(t^{-N}\operatorname{tr}(BY))$ on $K_b$.

Choose a character $\tau$ on $E^\times$ extending $\theta|_{U_E^1}$ and taking the central value $\omega_\pi(t)$ at $t$. It has conductor $N$ and full residue coefficient $\bar B$ by restriction of $\chi_B$. The representation $\Lambda_\tau$ of [Boyarchenko–Weinstein, Theorem 2.5](https://arxiv.org/pdf/1303.5795#page=8) therefore has the same scalar action of $H^1$ as $\Lambda$. We check that the ambiguity in passing to $J^+$ is entirely absorbed by varying $\tau$.

Put $J^1=U_E^1K_a$ and $J=O_E^\times K_a$. For even $N$, $J^1=H^1$. For odd $N$, $J^1/H^1=M_n(k)/k_n$, and the commutator evaluated on $\theta$ is
$$
(X,Y)\longmapsto\epsilon\big(\operatorname{tr}(\bar B[X,Y])\big).
$$
Indeed representatives may be taken in $K_a$, $2a=N-1$, and $3a\ge N$. Its radical before quotienting is the centralizer $k_n$ of $\bar B$, by matrix trace duality and varying $Y$ by all residue scalars. The twisted group algebra for this quotient and scalar character is semisimple by averaging on $J^1/K_N$. Only the identity basis coefficient can appear in a central element, by the commutator formula. This gives a single irreducible $J^1$-representation $\eta$ over $\theta$ in both parities.

The two $J^+$-types each restrict to a sum of copies of $\eta$. A Teichmüller generator $z$ of $k_n^\times$ preserves its isomorphism class. Normalize an intertwiner for its conjugation on $\eta$ to have $(q^n-1)$st power one, possible by Schur's lemma. On each multiplicity space the remaining action of $z$ has an eigenline. As $t$ acts scalarly and $J^+$ is generated by $J^1,z,t$, irreducibility forces multiplicity one. The two extensions thus differ by a character $\mu$ of $J^+/(t^{\mathbf Z}J^1)=k_n^\times$. Write $\Lambda\simeq\Lambda_\tau\otimes\mu$ and inflate $\mu$ also to $E^\times$, trivially on $t$.

In fact $\Lambda\simeq\Lambda_{\tau\mu}$. Both restrict to $\eta$ and have the same scalar $t$. Their trace at $z$ agrees and is nonzero, since it is $\tau(z)\mu(z)$ in even conductor and $(-1)^{n-1}\tau(z)\mu(z)$ in odd conductor by the type theorem. This determines the remaining character of the cyclic quotient. Consequently $\pi\simeq\pi_{\tau\mu}$, including the specified action of the uniformizer. On $F^\times$ the inducing character $\tau\mu$ equals $\omega_\pi$.

For the actual compact constituent, the inertia group in $K$ of $\chi_B$ is $J$. The trace pairing detects $B$ modulo $t^a$, and a matrix commuting with $B$ modulo $t^a$ is multiplication by an element of $O_E/t^aO_E$, since this is the regular rank-one module over the algebra generated by $B$. The units lift to $O_E^\times$. As $t$ acts scalarly, $\Lambda|_J$ is irreducible. Finite Clifford theory on $K/K_N$ now gives the irreducible $\operatorname{Ind}_J^K(\Lambda|_J)$ of XIV, Classification §§2–4 (earlier working file). Its extension by the central character induces to $\pi$ by stages. In the numerical range of a XII carrier, taking $B$ in the basis $1,B,\dots,B^{n-1}$ makes $B_{21}=1$, so the matching terminal data of XIV §5 can be chosen as well. This proves $3\Rightarrow1$.

## 4. The converse by intertwining on one congruence subgroup

Suppose $\pi=\pi_\tau$ has full residue coefficient of degree $n$. Its endo-class has level $\ell$ by the minimal character just described. Every shallower rank-one test has level less than $\ell$, so (1) gives $nN$. Consider a primitive test of conductor parameter $N$ and rank $j<n$. Transfer both simple characters, for $\pi$ and for $\sigma^\vee$, to $M_{nj}(O)$ by taking $j$ copies of the first field module and $n$ copies of the second. These are two unramified realizations on the same maximal order. On $K_{nj,\ell}$ their characters have the form
$$
1+t^\ell X\longmapsto\epsilon(\operatorname{tr}(C_i\bar X)),\qquad i=1,2.
$$
Here $C_1$ has characteristic polynomial a power of an irreducible of degree $n$, and $C_2$ a power of an irreducible of degree $j$.

If $x<\ell$, intertwining persists on restriction to this common subgroup, by the definition of intertwining on the intersection. This forces equal characteristic polynomials, as one can see directly. By Cartan decomposition and conjugating each coefficient by an integral basis change, the intertwiner may be taken to be $g=\operatorname{diag}(t^{u_i})$ with $u_i$ nondecreasing. Compare the first character at $1+t^\ell X$ with the second at $1+t^\ell gXg^{-1}$ whenever both $X$ and $gXg^{-1}$ are integral. For $u_i=u_l$, testing $X=yE_{il}$ with $y\in O$ gives equality of the $(l,i)$ entries of the two matrices. For $u_i>u_l$ the same test gives $(C_1)_{li}=0$. For $u_i<u_l$, testing $X=t^{u_l-u_i}yE_{il}$ gives $(C_2)_{li}=0$. Thus the two matrices are opposite block triangular with identical diagonal blocks. This contradicts the two different irreducible degrees.

Both characters are trivial on $K_{nj,\ell+1}$, so $x=\ell$ and (1) gives $njN$. This proves $1\Rightarrow2$, in fact for all such ranks $j<n$. Since every proper divisor of $n$ is at most $h$, $2\Rightarrow3$ follows immediately.

The conclusion uses the exponent as a function of $s$. A value at $s=1/2$ alone does not supply that exponent. Distinguishing the remaining characters in the primitive family requires the constants as a separate step.

