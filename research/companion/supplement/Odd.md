# Swan one at the powers of an odd prime

Research proof for review · 30 December 2026

Let $F$ be a nonarchimedean local field of residue characteristic $p>2$, $k=\mathbf F_q$ its residue field. **Claim.** In [the Swan table](Swan-bound.md), retain just $1,p,p^2,\ldots,p^a$ and take $W=1$. All these tables admit simultaneous matchings, with all unequal-degree comparisons. The comparison against a character of arbitrary conductor also holds. I give an arithmetic construction and an exhaustion proof. The sign of the standard epsilon factor in §2 is essential. I use no assumed Langlands correspondence at these prime powers.

Use a uniformizer $t$ and an additive character of conductor ideal $\mathfrak p$ inducing $\Psi(x)=\exp(2\pi i\operatorname{Tr}_{k/\mathbf F_p}(x)/p)$, initially the constant-coefficient character over $F=k((t))$. Use $W$ for the central epsilon value with that additive character and $s_V$ for the tame twisting element of [Dyadic](Dyadic.md). It is measured by $W(V\theta)/W(V)=\theta(s_V)$ for tame $\theta$. For Swan one it has valuation one by [Deligne–Henniart 4.2, 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=20). All finite groups below can be enlarged on constants as needed.

## 1. A local construction and count

Throughout §§1–2 take $F=k((t))$. Fix $h=p^j>1$. An irreducible Swan-one Weil representation in this rank is irreducible on wild inertia. Indeed the unramified orbit has size dividing the Swan exponent and the remaining inertia orbit has prime-to-$p$ size dividing $h$, as in [Wild-route §4](Wild-route.md). Both multiplicities are one by cyclicity. Normalize an unramified scalar to work with finite image.

Here are the changes to that section's classification.

* Primitivity follows by the same different bound. In a putative induction, transitivity by wild inertia forces a totally ramified extension of positive $p$-power degree. The inducing entry must be wild and the positive different correction would give Swan at least two.
* In the center of the projective wild image take elements killed by $p$. Their lifted commutator has values in $\mu_p$. Its radical has abelian normal preimage in the wild group and is trivial projectively by primitivity. The splitting by this commutator and character orthogonality as in that section give elementary abelian projective wild image $A$ of size $h^2$, with a perfect alternating pairing. The projective tame complement acts faithfully.
* If its order is $e$, every tame eigenvalue on $A^\vee$ has order $e/\gcd(e,i)\ge h$ from a reduced Artin–Schreier pole $1\le i\le e/h$, $p\nmid i$, over the tame field with $v^e=t$ and algebraically closed constants. This follows by taking the highest pole filtration. A pole of order $i$ in the sense of a reduced leading term has break $i$ by the cyclic Artin–Schreier formula. Each $\mathbf F_p$-isotypic space is Frobenius stable since $q$ is a power of $p$. An isotypic space of non-self-dual type would be totally isotropic and give a nonscalar abelian normal preimage. For self-dual type the eigenvalue order $a\ge h>2$ divides $p^b+1$ with simple degree $2b\le2j$ by its orbit under $p$-power. Thus $b=j$, $a=e=h+1$, and only pole one occurs.
* Write the coefficient line as $c\mathbf F_{h^2}$, using $y^{h^2}-y=c/v$ for translation coordinates as in [Dyadic §2.1](Dyadic.md). The commutator is the exponential of $2\pi i/p$ times
$$
 \operatorname{Tr}_{\mathbf F_{h^2}/\mathbf F_p}(C x y_0^h),\qquad C^h=-C,\quad C\ne0.
$$
Indeed the only Frobenius power intertwining the tame action with its inverse is $h$, and skew symmetry gives $C^h=-C$. As before $b_0=c^{q-1}\in\mathbf F_{h^2}^\times$ and the action on translations is $x\mapsto x^q/b_0$. Invariance gives $C/b_0^{h+1}=C^q$. Thus $Cc^{h+1}\in k^\times$ classifies the kernel and commutator up to the change of translation coordinates. For the converse the ratio of two possible $C$'s lies in $\mathbf F_h^\times$, so equality of the products forces the ratio of the two $c$'s into $\mathbf F_{h^2}^\times$.
* For a fixed pairing use the symplectic basis argument with lifts scaled to have $p$-th power one and the $p$-dimensional shift and diagonal matrices in place of the two anticommuting involutions. The projective centralizer is $A$. The same cocycle argument applies by averaging on the prime-to-$p$ tame quotient and using $A^{I_{\rm tame}}=0$. The remaining character has break $\le1/h$ and is tame.

This gives **at most** $(q-1)^2$ inertial classes, allowing $q-1$ choices of unit character for the last twist.

For existence use the equations
$$
 v^{h+1}=t,\qquad y^{h^2}+y=v^{-1},\qquad z^p-z=y^{h+1}.
$$
Here the plus sign in the middle equation gives a convenient rescaled translation space. The construction is of the Heisenberg type used for Swan one, cf. [Imai–Tsushima](https://msp.org/pjm/2023/326-1/pjm-v326-n1-p03-s.pdf). Take a finite constant extension containing all the roots used in the transformations below. Valuations give successive ramification degrees $h+1,h^2,p$. In the top field $y,z$ have valuations $-p,-(h+1)$. For $a^{h^2}=-a$ put $P(X)=\sum_{i=0}^{j-1}X^{p^i}$. The wild transformations are
$$
 y\longmapsto y+a,\qquad z\longmapsto z-P(a^h y)+b,\qquad b^p-b=a^{h+1}.
$$
The last equation for $z$ is preserved since $-(a^h y)^h+a^h y=a y^h+a^h y$. A tame rotation takes $(v,y,z)$ to $(\lambda v,\lambda^{-1}y,z)$ for $\lambda^{h+1}=1$. Frobenius fixes the variables and raises constants to $q$. These account for the entire degree. Up to reversing the commutator, the central pairing is $P(a^h a'-{a'}^h a)$. For fixed $a\ne0$ and $a'=a x$ with $x\in\mathbf F_{h^2}$, the argument is $a^{h+1}(x-x^h)$ and runs over $\mathbf F_h$, since both factors are negated by $h$-power. The trace onto $\mathbf F_p$ is surjective. Hence the pairing is perfect.

The uniformizer $y^{h/p}/z$ has difference valuation two under a noncentral wild element, because the term containing $y^{h/p}P(a^h y)$ has valuation $-2h$ and dominates the term involving $z$ of valuation $-(h+1)$. A nonidentity central element gives valuation $h+2$. Tame rotations act faithfully on the leading term. Thus the lower inertia orders are $p h^2(h+1)$ at zero, $p h^2$ at one and $p$ from two through $h+1$, then one.

Choose a nontrivial central character. It has a unique irreducible wild realization of dimension $h$ by the finite Heisenberg argument (the corresponding central summand of the group algebra is a full matrix algebra by the pairing). Its determinant is one. A wild element has $p$-th power one by summing the displayed translation law and using $p\mid\binom p2$. For a noncentral element multiplication of its spectrum by all $p$-th roots preserves multiplicities by conjugation, so the determinant is one since $p$ is odd. Central elements also have determinant one. The tame implementer can be chosen with $(h+1)$-st power one and determinant one, uniquely, since $\gcd(h,h+1)=1$. A Frobenius implementer conjugates it to the required power by this uniqueness and may itself be scaled to determinant one. It has finite order since a power centralizes the wild group and the determinant is fixed. This gives a determinant-one Weil representation, with Swan exponent
$$
 \frac{h}{p h^2(h+1)}(p h^2+h p)=1.
$$

Scaling $t$ by elements of $k^\times$ preserves the additive character and moves the twisting element of valuation one through all $q-1$ possibilities by naturality. Tame twists preserve this element by the ratio formula and change the unit determinant by an arbitrary character since raising to $h$ is bijective on the residue characters. The upper bound is thus attained. For each $s$ there is exactly one inertial class of unit determinant one, with exactly $h$ determinant-one extensions differing by the unramified $\mu_h$.

## 2. The sign via a ramified quadratic induction

For any determinant-one representative $V$ just constructed, I claim $W(V)^h=1$. Put $F^+=k((t^2))$ and let $\sigma$ be the involution of $F/F^+$ taking $t$ to $-t$. Its action preserves the additive character. By duality of epsilon factors,
$$
 s_{V^\vee}=(-1)^h s_V=-s_V\pmod{1+\mathfrak p}.
$$
Indeed apply $W(X^\vee)=\det X(-1)/W(X)$ to $X=V\theta^{-1}$ and divide by the formula without the twist. Thus $V\mapsto(V^\sigma)^\vee$ is an involution of the $h$ determinant-one extensions of a fixed class. There is a fixed point since $h$ is odd. Use it for $V$ for now.

Write $H=W_F$, $G=W_{F^+}$ and take $g\in G-H$. With $\rho$ the matrices of $V$, let $B$ be a nondegenerate bilinear form with
$$
 B(\rho(x)v,\rho(g x g^{-1})w)=B(v,w)\qquad(x\in H).
$$
The form $(v,w)\mapsto B(w,\rho(g^2)v)$ has the same invariance and is proportional to $B$. Applying the transformation twice restores $B$ by invariance. Its scalar thus has square one, and its $h$-th power is one by taking determinants since $\det \rho(g^2)=1$. Therefore the scalar is one.

Realize $\operatorname{Ind}_H^G V$ on $V\oplus V^*$ by labeling the spaces by $1,g$. The symmetric pairing between $v$ in the first space and $g w$ in the second can be taken to be $B(w,v)$, with the two spaces isotropic. It is preserved by $H$ by the displayed identity and by $g$ by the scalar-one relation. In a paired basis the action of $H$ is $\mathrm{diag}(A,A^{-t})$, $A\in\mathrm{SL}_h$. The other coset acts by such block matrices followed by the swap, initially with $A\in\mathrm{GL}_h$. Rescaling the two paired bases inversely changes $\det A$ for $g$ by an arbitrary $2h$-th power, so one can take $A\in\mathrm{SL}_h$ there too.

In particular this action factors through $\mathrm{SL}_h(\mathbf C)\rtimes C_2$ with the swap acting by inverse transpose. A finite orthogonal complex representation is realizable over the reals. Its first and second Stiefel–Whitney classes equal those of $h$ copies of $\operatorname{Ind}_H^G\mathbf1$. Here is a topological justification. For the hyperbolic representation of that semidirect product use the complex orthogonal group, homotopy equivalent to its compact real form. Restriction of the cohomology of the classifying space in degrees one and two with $\mathbf F_2$ coefficients to the swap subgroup is an isomorphism. The fibration over $BC_2$ has fiber $B\mathrm{SL}_h(\mathbf C)$ with vanishing first and second cohomology by connectedness and simple connectedness, and has a section. On the swap subgroup the two representations are exactly $h$ copies of the same two-point permutation action. Pull back to the common finite quotient recording the coset and the matrices.

The virtual difference $\operatorname{Ind}_H^G(V-h\mathbf1)$ is real of dimension zero, determinant one and $w_2=0$. By [Deligne (1.4)–(1.5)](https://publications.ias.edu/sites/default/files/Number26.pdf#page=3) its root number is one. Induction in virtual dimension zero gives $W_F(V)=1$ for this choice of $V$, since the trivial character has root one in the self-dual normalization. The additive character can be taken to be the trace pullback of the constant-coefficient character on $F^+$ scaled by $1/2$. The $h$ unramified choices now give exactly $\mu_h$ since the standard exponent is one. Twisting by tame $\theta$ proves in general
$$
 W(R)^h=\det R(s_R).
$$
In particular the arithmetic rows have exactly one representative per allowed triple $(\det R,s_R,W(R))$.

## 3. Matrix pairs with the signs retained

Use the notation of [Dyadic §1](Dyadic.md) for the affine type. Write $\Phi_d(s)$ for the rotation with bottom-left entry $s=t/\alpha$ and put $z_d$ equal to its value on the inducing line, so $z_d^d=\omega_d(s)$. In the range here $n>r$ are both odd with $n\ge3r$. The central sign $\omega_r(-1)^{n-1}$ in [Jacquet–Liu Theorem 2.3](https://arxiv.org/pdf/1601.03656v3#page=7) is one.

Use [Wild-route §3](Wild-route.md) for the integral, with the **inverse** additive character on the smaller row. The support and unitary magnitude arguments apply, with unipotent terms cancelling between the two characters. The exponent for unequal levels is $nr$ times the larger normalized level by the [Bushnell–Henniart conductor formula](https://arxiv.org/pdf/1510.01528v2#page=24). For a large wild and small tame entry the first calculation there uses $\Phi_n(s_n)^r M^{-1}$ with lower blocks $-s_nY,k^{-1}$, for $A=s_n k$ modulo unipotents. The first column of $Y$ is zero and support on the determinant shell requires $k\in I_r^+$ as in Dyadic §1. The large character on the inverse of this block matrix reads the positive upper sum of $k$, cancelled by the inverse character on the smaller entry. The result is $z_n^r\omega_r(s_n)$. In particular $z_n$ is the standard root and $s_n$ the tame twisting element.

For a wild smaller entry of rank $r>1$ abbreviate $s=s_r$. In the inverse Whittaker model conjugate by the diagonal with entries $1,-1,\ldots,1$. The compact character and rotation become
$$
 \chi(k)=\psi\left(-\sum k_{i,i+1}+k_{r1}/s\right),\qquad
 \Phi=\Phi_r(-s),\qquad \chi(\Phi)=\omega_r(-1)z_r .
$$
Indeed the diagonal sends $\Phi$ to $-\Phi_r(s)$. The translation in the denominator is now $1-s^{-1}E_{1,r+1}$. Its shear contributes $\psi(-g_{r1}/s)$ which cancels the small bottom-left term. The upper terms cancel as well. As in Dyadic §1 the last row forces the determinant valuation and scalar residue in that argument. This yields a nonzero positive denominator.

On the numerator shell write $A=a\Phi^n k$ with $a$ a scalar unit, $k\in I_r^+$ modulo left unipotents. Put $b=n-r$. Divide $M$ by $s$, extracting $\omega_n(s)$. The inverse of $M/s$ is
$$
 C=\begin{pmatrix} Z & -a^{-1}k^{-1}\Phi^{-b}\\ sI_b &0\end{pmatrix},
 \qquad Z=-sY,\quad Z_1=e_1 .
$$
The support condition is $C\in I_n^+ U_n$ by the first column, using [Character twists §2](Character-twists.md) for a tame larger entry.

Eliminate the first $b$ columns as in Wild-route §3.2. Given the first $r$ entries $d_j$ of the current pivot column we require $\bar d_j=e_1$. The map on following columns is
$$
 (x_2-x_1d_{j,2}/d_{j,1},\ldots,x_r-x_1d_{j,r}/d_{j,1},-s x_1/d_{j,1})=\Phi L_j x
$$
where $L_j\in I_r^+$ has first column $(1,-d_{j,2},\ldots,-d_{j,r})^t/d_{j,1}$ and the other columns of the identity. Here $L_1=1$. The final block is
$$
 P=-a^{-1}(\Phi L_b)\cdots(\Phi L_1)k^{-1}\Phi^{-b}.
$$
Thus $\bar a=-1$ is necessary and sufficient once those pivot conditions hold. Absorb the principal unit into $k$ and take $a=-1$. The allowable pivot domains have positive measure by invertibility of the successive column transformations.

For $j<b$ the adjacent upper elimination entry is $-d_{j+1,r}/s$, followed by $-P_{r1}/s$ at step $b$. In $C^{-1}$ the upper unipotent contributes with opposite signs. On the remaining diagonal block the inverse gives the negative of the upper sum of $P$ modulo $\mathfrak p$. The large affine bottom-left term vanishes since the first column of the lower elimination factor has diagonal one with its only other entry $s$ in row $r+1<n$. The last entry of the inverse column is $-s$ times a strictly subdiagonal entry of the inverse trailing lower triangular block, hence lies in $\mathfrak p^2$. The resulting phase apart from the center is therefore
$$
 \psi\left(\sum_{j=2}^b d_{j,r}/s\right)\chi(P).
$$
By invariance under $\Phi$ we have $\chi(P)=\chi(k)^{-1}\prod_j\chi(L_j)$ and $\chi(L_j)=\psi(-d_{j,r}/s)$. This leaves $\chi(k)^{-1}$. Multiplying by the small value on $A$ cancels it and contributes $\omega_r(-1)^{n+1}z_r^n=z_r^n$. The entire root is $z_r^n\omega_n(s)$ whether the larger row is tame or wild.

For a wild character in the smaller position the separate computation of [Character twists](Character-twists.md) applies without exception since $n\ge3$. This finishes all required matrix calculations.

## 4. Matching and transfer

Match rank one by reciprocity, tame entries by [Ueda, Proposition 21.5](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=157), and positive Swan-one rows in rank $h>1$ by $(\det R,s_R,W(R))=(\omega,s,z)$. Sections 1–2 and the affine classification [Bushnell–Henniart §§2.1–2.2](https://arxiv.org/pdf/1302.4304#page=5) give bijectivity. In a pair with a positive break, the larger break is strictly more than twice the other since $n\ge pr$ or the other row is tame. Thus [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) gives exactly the formulas of §3 by subtracting the dimension from the shallower entry. The exponents agree by the unequal-break conductor rule. This proves the equal-characteristic case.

For mixed characteristic apply [Dyadic §4](Dyadic.md) verbatim on the arithmetic side using $\Psi$ above. The length-one comparison is independent of the parity of $p$. In the scaling argument it suffices to use finite-order tame characters and normalized finite-image representations before extending by unramified twists. All ranks $>1$ here have breaks below one. The matrix computation of §3 works in either characteristic. Every excluded wild character comparison follows separately by [Character twists §4](Character-twists.md). The additive and unramified shift laws give the required normalizations. This proves the stated claim. The odd-prime argument here concerns powers of $p$. It does not claim the other ranks at odd $p$ or the higher Swan layers.
