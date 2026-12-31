# The quaternion example by direct local factors

**Result.** For the two possible extensions $X_0$ in XIV, Counterexample, §2 (earlier working file), I construct the two inducing characters explicitly. Their compact inductions match $X_0$ on every rank-one twist. This includes the conductor-two twist, where the answer has an extra minus sign. Tensoring by the fixed scalar character $\nu$ gives the answer for the marked source in §3 of that chapter. No identification or preservation of factors by the local Langlands correspondence is used.

Write $F=\mathbf F_2((t))$, $\psi(x)=(-1)^{[t^{-1}]x}$, $\eta(t)=-1$ with $\eta$ unramified, and $i=\sqrt{-1}$ with positive imaginary part. Use geometric reciprocity. Write $W(V)$ for $\varepsilon(1/2,V,\psi)$ and use the trace character over extensions. Letters $W$ with a matrix argument below also denote Whittaker functions. The distinction will be explicit. Every twist here is a smooth complex character. The comparison for $X_0$ is

$$
\begin{array}{c|c|c}
m=a(\alpha)& a(X_0\otimes\alpha)&W(X_0\otimes\alpha)\\ \hline
0&3&-\kappa i\,\alpha(t)^3\\
2&4&-W(\alpha)^2\\
m\ge3&2m&(-1)^m W(\alpha)^2 .
\end{array}
$$

There is no conductor one. The sign $\kappa=\pm1$ comes from restriction to a cyclic subgroup in §1. Both standard $L$-factors and the factors of their duals are one. Thus the table gives the full functions upon multiplication of the last column by $2^{-a(X_0\otimes\alpha)(s-1/2)}$.

## 1. A virtual induction with two totally ramified fields

Retain the tower and automorphisms of XIV, writing $s_0^3=t$, $y^4+y=s_0^{-1}$, $z^2+z=y^3$. Denote the top field by $D$, the group by $G$, and the central involution by $Z_0=T_{0,1}$. Let $c^2+c=1$. As in XIV the inertia is $Q_8\rtimes\langle u\rangle$ of order 24. The lower group orders from zero are $24,8,2,2,1$. In particular $a(X_0)=3$ and the last upper break is $1/2$. The involution $v$ acting on constants is nonscalar in $X_0$, so $\det X_0=\eta$. Each of the two choices of sign for its implementer gives a different representation, exchanged by $\eta$.

Use the following two elements, fields, and stabilizers.
$$
\begin{aligned}
 w&=(y^2+y+c)^{-1}, & B&=F(w),&
 s_0&=\frac{w^2}{1+w+w^2},\\
 x&=s_0 y, & M&=F(x),&
 t&=\frac{x^4}{1+x}.
\end{aligned}
$$
The normalized valuations in $D$ are $4,6$ for $w,x$. The equations give degrees at most six and four over $F$, so the valuations force equality and total ramification. The stabilizer of $w$ is cyclic of order eight. Indeed $T_{c,c}v$ fixes $w$ and its square is a quaternion element with label $c+c^2=1$, of order four. The stabilizer of $x$ is $\langle Z_0\rangle\times\langle u,v\rangle=C_2\times S_3$. Let $\beta$ be the character on this latter group equal to the sign on $Z_0$ and trivial on $u,v$. It cuts out $M(z)$ with $z^2+z=1+x^{-1}$. It has conductor two since the uniformizer $z^{-1}$ has difference of valuation two under the involution. Thus $\beta(1+x)=-1$. Also $\beta(x)=-1$ since the norm of $z$ is $(1+x)/x$.

Use the same notation for finite abelian Galois characters and their reciprocal characters on multiplicative groups. On $\operatorname{Gal}(D/B)$ the two characters of $X_0$ are faithful because the central involution acts by $-1$. Their conductors are three. Indeed intersecting the lower groups with this subgroup gives orders $4,4,2,2,1$, so a faithful line has conductor $1+1+1/2+1/2$. On inertia the characters are inverse by the determinant. Choose $\lambda$ to be the one with $\lambda(1+w)=i$. This distinguishes them since $1+w$ generates the units modulo $1+w^3O_B$.

There is an identity in the complex representation ring
$$
 X_0=\operatorname{Ind}_B^F\lambda-\operatorname{Ind}_M^F\beta . \tag{1}
$$
Here induction denotes Weil induction, computed in the displayed finite group. To prove it, quotient $G$ by $Z_0$. This is the affine permutation group on the four labels, isomorphic to $S_4$. The stabilizer of $x$ maps to a point stabilizer. Thus there is just one other double coset for that subgroup. Take $T_{1,c}$ as representative. The involution $v$ is in the intersection and conjugation by this representative changes it by $Z_0$. Hence $\beta$ and its conjugate disagree on the intersection, proving irreducibility of its four-dimensional induction by the finite Mackey criterion. The two representations $X_0,\eta X_0$ and this four-dimensional representation exhaust the irreducibles over the nontrivial central sign, since $4+4+16=24=|G|/2$. Only $X_0$ of the two degree-two representations contains $\lambda$, and it does so once. Indeed the two unit characters differ, and multiplying by $\eta|_B$ changes the uniformizer value while preserving the units. Frobenius reciprocity now gives (1).

Write
$$
 \Theta=\operatorname{Ind}_B^F 1-\operatorname{Ind}_M^F 1
       = T+(\eta-1)S . \tag{2}
$$
Here $S$ is the standard three-dimensional representation of $S_4$ and $T$ is the degree-two representation through $S_3$, induced from a nontrivial cubic residue character $\omega$ over the unramified quadratic field $E$ with $\omega(t)=1$. The sign of $S_4$ is $\eta$, since its alternating subgroup is the image of inertia. For (2), the four-point permutation representation is $1+S$. The degree-six one is induction from a cyclic group generated by a four-cycle. It contains $1,T,\eta S$, each once by taking fixed vectors of that cycle, and their dimensions sum to six. Note $a(S)=4$ since wild inertia acts through the transitive four-group and the last break on $S$ is $1/3$.

In particular $\det\Theta=1$ since $\det T=\eta$ and twisting $S$ multiplies its determinant by $\eta^3$. Taking determinants in (1) gives
$$
 (\lambda|_{F^\times})/(\beta|_{F^\times})=\eta .
$$
Indeed dividing each induced determinant by the permutation determinant leaves the character evaluated on transfer, which is restriction to $F^\times$ under reciprocity. Now $\beta(t)=-1$, so $\lambda(t)=1$. With $t=w^6/(1+w+w^2)^3$ and $\lambda(1+w+w^2)=-i$, this implies
$$
 \lambda(w)^2=-i,\qquad \lambda(w)=\kappa\exp(-2\pi i/8).
$$
This is the promised sign prescription, including the dependence on the choice in XIV. Equivalently fix the original extension by requiring the plus sign. The other extension changes that sign.

## 2. Exact Weil constants

For a field $A$ among $F,B,M,E$ let $\psi_A=\psi\circ\operatorname{Tr}_{A/F}$ and write $\delta_A$ for the integer such that the largest ideal killed by $\psi_A$ is $\mathfrak p_A^{-\delta_A}$. For a ramified character $\xi$ of conductor $r$ we use
$$
 W_A(\xi)=q_A^{-r/2}\xi(\varpi_A)^{r+\delta_A}
 \sum_{h\in O_A^\times/U_A^r}\xi(h)^{-1}\psi_A(\varpi_A^{-r-\delta_A}h),\qquad
 U_A^r=1+\mathfrak p_A^r . \tag{3}
$$
Here $q_A$ is the residue cardinality and $\varpi_A$ a uniformizer. The trivial character has root number one with self-dual measure. Induction in virtual degree zero and (1) give
$$
 W(X_0\otimes\alpha)
 =W(\Theta\otimes\alpha)
 \frac{W_B(\lambda\alpha_B)}{W_B(\alpha_B)}
 \frac{W_M(\alpha_M)}{W_M(\beta\alpha_M)},\qquad
 \alpha_A=\alpha\circ N_{A/F}. \tag{4}
$$
Thus no unknown induction constant for either wild extension occurs.

First take $\alpha=1$. We have $W(\Theta)=1$. The quotient of the root numbers for $\eta S$ and $S$ is $(-1)^4=1$, and $W(T)=W_E(\omega)=1$ by unramified induction and the cubic Gauss sum on $\mathbf F_4$. Its three terms sum to two because the trace is zero on $1$ and one on the other two units. The induction constant is one as $\psi$ has conductor zero.

Here are direct trace checks in the other two fields. For $B$ take $b=w^{-1}$, so $b^2+b=s_0^{-1}+1$. The traces to $F(s_0)$ of the successive powers satisfy $p_0=0,\ p_1=1,\ p_j=p_{j-1}+(s_0^{-1}+1)p_{j-2}$. Their $s_0^{-3}$ coefficient is the $t^{-1}$ coefficient of the trace to $F$. For $j=1,\ldots,9$ these bits are $0,0,0,0,0,0,1,0,0$. For $M$ the polynomial of $x^{-1}$ is $X^4+X^3+t^{-1}$, giving trace bits $0,0,0,0,1,0$ in degrees one through six by Newton identities. Consequently $\delta_B=6,\delta_M=4$ and
$$
 \psi_B(w^{-9}(1+aw+b'w^2))=(-1)^{b'},\qquad
 \psi_M(x^{-6}(1+ax))=(-1)^a
$$
for binary digits. Formula (3) gives
$$
 W_B(\lambda)=\lambda(w)^9(1-i)/\sqrt2=-\kappa i,\qquad W_M(\beta)=1.
$$
This proves the unramified row by (4) and the unramified twist rule.

For ramified twists we can take $\alpha(t)=1$ first. The following elementary localization in (3) will be used repeatedly. If $a(\xi)=r\ge 2h$, $a(\zeta)\le h$ and
$$
 \xi(1+u)=\psi_A(Cu)\quad(u\in\mathfrak p_A^{r-h}),\qquad v_A(C)=-r-\delta_A ,
$$
then $W_A(\xi\zeta)/W_A(\xi)=\zeta(C)^{-1}$. Indeed average the summands over multiplication by $1+u$. Orthogonality leaves only arguments $\varpi_A^{-r-\delta_A}h'$ in $C\,U_A^h$. The added factor is constant there.

For $m\ge2$ the break of $\alpha$ exceeds that of $S$, hence $a(S\otimes\alpha)=3m$. On the unramified quadratic extension the top digit of $\alpha_E$ is the trace character by linearizing the norm on $1+t^{m-1}O_E$, so localization with $C=t^{-m}$ and $h=1$ removes $\omega$. Therefore
$$
 W(T\otimes\alpha)=W_E(\alpha_E)=W(\alpha)W(\eta\alpha)
 =(-1)^m W(\alpha)^2,\qquad
 W(\Theta\otimes\alpha)=W(\alpha)^2 .
$$
The last equality uses the second sign $(-1)^{3m}$ from (2).

## 3. The exceptional conductor-two digit

For $A=B,M$ put $e=[A:F]=\delta_A$. Take $h=3$ over $B$ and $h=2$ over $M$, the conductors of $\lambda$ and $\beta$. Set $r=e(m-1)$. The norm twist $\alpha_A$ has conductor $r$. In fact for $u\in\mathfrak p_A^l$, all terms of order at least two in $N(1+u)$ have valuation at least $\lceil2l/e\rceil$ in $F$, since every conjugate of $u$ has valuation at least $l/e$. For $l=r-1$ this is at least $m$. The trace is in $t^{m-1}O$ there and in $t^mO$ for $l=r$, by the trace duality just checked. More explicitly $\operatorname{Tr}(\mathfrak p_A^l)=t^{\lfloor(l+\delta_A)/e\rfloor}O$, by testing against scalar powers of $t$ and using the annihilator. This proves the conductor assertion.

For $m\ge3$ the same linearization works at $l=r-h$. The quadratic lower bound is $2m-3\ge m$, and the trace stays in $t^{m-1}O$. Since the top unit digit over $F$ has only one nontrivial character, we may take $C=t^{-m}$ in both localizations. Thus the two quotients in (4) multiply to $\eta(t^{-m})^{-1}=(-1)^m$ as claimed.

For $m=2$ the relevant dimensions are $r=6,h=3$ over $B$ and $r=4,h=2$ over $M$. Now the quadratic term may contribute. Over $B$ put $d=s_0/(1+s_0)$, the trace and norm of $w$ over $F(s_0)$. The traces of $w^3,w^4,w^5$ down to $F(s_0)$ are
$$d^3+d^2,\quad d^4,\quad d^5+d^4+d^3.$$
Their $s_0^3$ bits are $1,0,1$. The corresponding norms of $1+w^j$ are $1+d^2,1,1+d^4+d^3$. The first is a square, the last is $1+s_0^3$ modulo $s_0^4$, which norms to $1+t$ modulo $t^2$ since the cubic is tame. Therefore on the three generating digits the bits of $\alpha_B(1+w^j)$ are $0,0,1$, with bit one meaning sign $-1$. Comparing with the trace bits gives exactly
$$
 C_B=t^{-2}(1+w^2).
$$
Indeed multiplication by $w^2$ adds the fifth trace bit to the third, and higher terms are killed. Over $M$, $1+x^2$ is a square and the norm of $1+x^3$ is $1+t$ modulo $t^2$ by $\operatorname{Tr}(x^3)=t$ and the quadratic valuation bound. Also $\operatorname{Tr}(x^2)=0$. Hence
$$C_M=t^{-2}.$$
Localization gives the extra factor $\lambda(1+w^2)^{-1}=-1$. This proves the exceptional row of the table. The conductors of $X_0\otimes\alpha$ for $m\ge2$ are $2m$ since $m-1>1/2$. In each case the deeper representation acts without invariants on the last nontrivial group, also after dualizing. This proves the $L$-factor assertion on the Weil side. Unramified variation multiplies the results by the value at $t$ raised to the corresponding conductor, so arbitrary $\alpha(t)$ is covered.

## 4. The affine generic line

Take $G_2=\mathrm{GL}_2(F)$, the upper Iwahori $I\subset\mathrm{GL}_2(O)$, the center $Z=F^\times I_2$ of $G_2$, and set
$$
 \Phi=\begin{pmatrix}0&1\\t&0\end{pmatrix},\qquad N=ZI\langle\Phi\rangle .
$$
Define the following character of $N$:
$$
 \xi(zI_2)=\eta(z),\qquad
 \xi(g)=(-1)^{\bar g_{12}+\overline{t^{-1}g_{21}}}\quad (g\in I),\qquad
 \xi(\Phi)=\kappa i.
$$
The diagonal residues are one, conjugation by $\Phi$ swaps the two digits and $\Phi^2=tI_2$. These facts prove consistency and multiplicativity. Put
$$
 \pi_0=\mathrm{c\!-\!Ind}_N^{G_2}\xi .
$$

Here is the existence check independently of any parameter attachment. By the elementary pivot argument in XV, Edge, §1 (earlier working file), the double cosets of $N$ have representatives $a_j=\operatorname{diag}(t^j,1)$ with $j\ge0$. For $j>0$, conjugation by $a_j$ takes the upper unipotent with entry one into the character kernel. Thus a right $\xi$ eigenfunction in the left-covariant model vanishes off $N$. Its space is precisely the identity line. In any nonzero invariant subspace translate a function to be nonzero at one and average against $\xi^{-1}$ over $N/Z$. This preserves that value and extracts the line. The translates span, proving irreducibility.

For right invariance by $K_l=1+t^lM_2(O)$ with $l\ge1$, use the lower unipotent with entry $t$ on the left. It has character $-1$ and is contracted by $a_j^{-1}$ to depth $j+1$. Choose representatives of $N/Z$ inside $I\cup\Phi I$. These and their inverses have uniformly bounded entries. Thus all cosets in $Na_jN$ are excluded for sufficiently large $j$, uniformly in the right $N$ factor, by the same left covariance test at $a_j n$. The remaining double cosets are compact modulo center, yielding finite-dimensional fixed spaces. The identity-line coefficient is supported on $N$ and nonzero, proving supercuspidality by the compact coefficient criterion. Alternatively the invariant inner product by summation on cosets identifies the conjugate representation with the smooth dual by averaging on each finite-dimensional fixed space. All coefficients are then finite sums of translates with compact support modulo center.

## 5. Computing the matrix factors

Use $\psi_*(x)=\psi(t^{-1}x)$ and write $u(y)$ for the upper unipotent, $a(h)=\operatorname{diag}(h,1)$, and $w_2$ for the permutation swapping coordinates. The Whittaker function $W_*$ on the identity vector is supported on $u(F)N$ with
$$W_*(u(y)n)=\psi_*(y)\xi(n).$$
Indeed the characters agree on $u(O)$, and the functional is the sum of $f(u(y))\psi_*(-y)$ over $O\backslash F$. Each translate has only finitely many terms by compact support modulo $N$ and the determinant constraint. In particular $W_*(a(h))$ is the indicator of the units. This follows by looking at the last row in $ZI$ and $Z\Phi I$. For the latter coset the first entry of that row cannot vanish.

For $m=0$ take $y=0$, and for $m\ge2$ take $y=t^{1-m}$. Use the right translate by $u(y)$ and put $z_s=s-1/2$. The rank-two by rank-one functional equation expresses the gamma factor for $\psi_*$ as the quotient
$$
 \frac{\int_{F^\times} W_*(w_2 a(h^{-1})u(y))\alpha(h)^{-1}|h|^{-z_s}d^\times h}
 {\int_{F^\times} W_*(a(h)u(y))\alpha(h)|h|^{z_s}d^\times h}.
$$
There is no sign from $-1$ in $F$. The denominator is $1$ for $m=0$ if units have volume one. For $m\ge2$ it is
$$G(\alpha)=\int_{O^\times}\psi(t^{-m}h)\alpha(h)d^\times h.$$
The primitive Gauss sum is nonzero. More explicitly for the unnormalized sum the squared modulus is $2^m$ by additive Fourier orthogonality. Its Fourier transform as the unit character extended by zero vanishes on nonunits by primitivity and has constant magnitude on units. Since $\psi$ is real,
$$
 G(\alpha^{-1})/G(\alpha)=\alpha(t)^{-2m}W(\alpha)^2
$$
by (3).

At $y=0$ the matrix in the numerator has bottom row $(h^{-1},0)$. Only $Z\Phi I$ is possible. Comparison of bottom valuation and determinant gives $v(h)=-1$, and on that shell the matrix equals $\Phi\operatorname{diag}(h^{-1}/t,1)$. Thus the quotient is $\kappa i\,\alpha(t)2^{-z_s}$.

For $m\ge2$ the bottom row is $(h^{-1},h^{-1}y)$. Its second entry has strictly smaller valuation than its first, excluding $Z\Phi I$. Comparison with $ZI$ forces $v(h)=2v(y)$. Conversely on that shell
$$
 w_2 a(h^{-1})u(y)
 =u(h/y)\,(y/h) I_2\,
 \begin{pmatrix}h/y^2&0\\1/y&1\end{pmatrix}.
$$
The last matrix has character $-1$ just when $m=2$. Substitute $h=y^2 b$ with $b$ a unit. The numerator becomes
$$
 (-1)^{m-1}\,(-1)^{[m=2]}\,
 \alpha(y)^{-2}|y|^{-2z_s}G(\alpha^{-1}).
$$

To pass from $\psi_*$ to $\psi$, replace $W_*(g)$ by $W_*(a(t)g)$. The change $h'=th$ in both integrals, using $a(t)w_2=tI_2 w_2 a(t^{-1})$, multiplies the quotient by
$$
 \eta(t)\alpha(t)^2|t|^{2z_s}.
$$
This yields exactly the three rows of the table, including the power of $2^{-s}$. Both standard $L$-factors are one. Indeed every translate of $W_*$ restricted to the diagonal has bounded valuation support by the fixed bottom row of the translating matrix and comparison of determinants. These translates span by irreducibility. The zeta integrals are Laurent polynomials and the displayed nonzero constant denominators for $\psi_*$ generate the unit fractional ideal. The same reasoning applies to the dual and to the change of additive character. Thus the computation compares epsilon as well as gamma functions. For any further rescaling $\psi(b\,\cdot)$ the multipliers on both sides are $\eta(b)\alpha(b)^2|b|^{2z_s}$.

Consequently for the marked source $X_0\otimes\nu$ the explicit answer is $\pi_0\otimes(\nu\circ\det)$. Its center is $\eta\nu^2$. Every required character twist has been tested by substituting $\nu\alpha$ in the calculation. In rank two these form a characterizing family. The actual packet attachment with the enlarged carrier and projection follows by XV, Plane (earlier working file), Marks (earlier working file) and Recovery (earlier working file), starting with the displayed one-dimensional inducing character, twisted by $\nu\circ\det$. This does not put a quaternion plane inside a one-dimensional inducing space. The factor result here concerns the standard twists by characters.

## Inputs and references

* Local base Research XV (earlier working file), archive SHA-256 dda193553b8c02e3d449c1e8eb4321fa99d7980e32eff5cae5d8d64b045ebf08. The XIV source calculation (earlier working file) has SHA-256 f0d18a8131b886cee5d174cc943440119af4cdf0a76fee73f788d0511d4c7cb2. The edge proof (earlier working file) has SHA-256 6d1f0705ffbc2f037f7684e02ba96ccfc094a023f7f1fdf0531988ba5e84068d. Only its elementary matrix elimination is needed for §4.
* Local class field theory supplies the reciprocity identifications, the norm and transfer compatibilities in [Sharifi, Proposition 9.2.7](https://math.ucla.edu/~sharifi/notes/algnum-ch09.html) and the conductor filtration in [Milne, Chapter I, Propositions 4.3–4.4](https://www.jmilne.org/math/CourseNotes/CFT.pdf#page=55). We use the usual Artin conductor formula, upper numbering for quotients and lower numbering for subgroups.
* The local constant rules are [Česnavičius, Theorem 1.1(ii)–(v) and §1.4](https://arxiv.org/pdf/1312.3485#page=2), [Plymen, §3.2, equation (9)](https://arxiv.org/pdf/1606.01497#page=6) and the ordinary Tate normalization with self-dual measure. Formula (3) is the ramified rank-one annulus integral at $1/2$. The determinant correction from the auxiliary epsilon-zero to ordinary epsilon respects induction. On inertia invariants the induced Frobenius cycles the residue-degree number of copies with return map the original Frobenius, so the determinants of negative Frobenius agree. This also justifies the virtual induction rule used in (4).
* The analytic input for the matrix calculation is [Jacquet–Liu, §2.2, Theorem 2.3, equations (2.1)–(2.2)](https://arxiv.org/pdf/1601.03656#page=6) with ranks two and one and both rectangle indices zero. The characterization remark uses [their Theorem 1.3](https://arxiv.org/pdf/1601.03656#page=2). It is unnecessary for the factor equalities themselves.
