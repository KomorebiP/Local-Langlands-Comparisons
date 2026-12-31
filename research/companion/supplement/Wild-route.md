# The first wild layer in all ranks over the binary Laurent series field

Research argument for review · 30 December 2026

## 1. Claim and proof strategy

Let $F=\mathbf F_2((t))$, and use geometric reciprocity. I work with $\psi(x)=(-1)^{[t^0]x}$, of conductor ideal $tO$. Thus a pair of dimensions $n,r$ with ordinary conductor $a$ has epsilon exponent $a-nr$ in $2^{-s}$. Write $W(V)=\varepsilon(1/2,V,\psi)$ and use the same letter for representations on the matrix side. The comparison transfers to the additive character of conductor ideal $O$ used in [Swan bound](Swan-bound.md) by the usual determinant law. The normalized center or determinant is one on $t$.

**Claim.** Subject to the local inputs identified below, $C_F(N,1)$ holds simultaneously for every $N$. For $d>1$ the normalized Swan-one entries have trivial determinant or center. In each rank there is exactly one such entry on each side for each standard root number in $\mu_d$. Match them by that number. Match tame entries by the depth-zero rule of Ueda, Proposition 21.5, and characters by reciprocity. The following extra assertion is the main point. These labels give all the required comparisons with every other entry in the table.

For $n\ge 2r$ the normalized mixed and wild pairs have the following central constants. A letter $T_d$ denotes any normalized tame entry, $X_d$ a normalized Swan-one entry and $z_d=W(X_d)$. This includes $T_1=1$ and the unique normalized conductor-two character $X_1$, with $z_1=1$.

| Pair | $a-nr$ | Central epsilon |
|---|---:|---|
| $X_n,T_r$ | $r$ | $z_n^r$ |
| $T_n,X_r$ | $n$ | $z_r^n$ |
| $X_n,X_r$, $(n,r)\ne(2,1)$ | $n$ | $z_r^n$ |
| $X_2,X_1$ | $2$ | $-1$ |

The pair Euler factors are one in these unequal ranks. Undoing the normalization is by the usual unramified changes of variable. The assertion concerns rank pairs in this table. It includes genuinely wild representations of arbitrarily large $2$-power rank. It leaves higher Swan bounds, other fields and unrestricted pairs open.

I give separate calculations on the two sides. The local building blocks are simple types, Rankin–Selberg integrals, the depth-zero result, local ramification theory, Deligne–Henniart stability, the orthogonal local constant theorem, and the finite identities in [XVI, Quaternion](inputs/Quaternion.md). I do not take the local correspondence in wild degrees or a global comparison of its values as input. The argument is relative to these theorems. I do not assert that every proof upstream of every imported theorem avoids global methods.

## 2. Matrix entries

Write $U_j$ for the upper unitriangular group, $K_j=\mathrm{GL}_j(O)$, and $I_j$ for the inverse image of the upper unitriangular group modulo $t$. Since the residue field has two elements this is the Iwahori subgroup. Let $\Phi_j$ have ones on the superdiagonal and $t$ in the bottom left, so $\Phi_j^j=t$. In dimension one use $\Phi_1=t$. The character on $I_j$ is
$$
 \xi_j(k)=\psi\left(\sum_{i=1}^{j-1} k_{i,i+1}+k_{j1}/t\right).
$$
For $j=1$ this means the character of $O^\times$ reading the coefficient of $t$. For $j>1$ it is the affine generic character. Conjugation by $\Phi_j$ preserves it. Give $\Phi_j$ the value $\zeta_j\in\mu_j$. This defines a character on $H_j=\langle\Phi_j\rangle I_j$ trivial on scalar $t$.

For $j>1$ compactly induce from $H_j$. These are the normalized Swan-one supercuspidals. Indeed [Bushnell–Henniart §§2.1–2.2](https://arxiv.org/pdf/1302.4304#page=5) give the affine character from the simple stratum of level one on a complete chain, with parameter $\Phi_j^{-1}$, and show that the center is tame. Their count at fixed tame center is $j(q-1)=j$, with these $j$ extensions inequivalent. Here every nonzero residue coefficient is one. This uses only their matrix classification, before §2.3. The type calculation also works with inseparable parameter field, or one may use the companion matrix for $X^j+tX+t$ in the same affine coset. In that presentation $\Phi_j$ normalizes the affine character and generates the same extension group.

The simple Whittaker function $W_j$ is supported on $U_j H_j$ with
$$
 W_j(u h)=\psi\left(\sum_i u_{i,i+1}\right)\xi_j(h).
$$
For tame supercuspidals use the depth-zero compact induction from the center times $K_j$ and the corresponding function supported in $U_j F^\times K_j$ with finite normalized Bessel function $J$ on $K_j$. Concretely, take a nonzero vector on the finite Whittaker line and its dual coefficient normalized to one at identity. It is equivariant under the nondegenerate upper unitriangular character on both sides. Inflating the coefficient and extending with left equivariance gives the Whittaker function, by compact Frobenius reciprocity. On $I_j$ its value is just the upper character, with no bottom-left term.

One useful fact in this binary case is
$$
 J(k)\ne0,\quad \bar k e_1=e_1\quad\Longrightarrow\quad \bar k\text{ upper unitriangular}.
$$
Indeed $\bar k$ belongs to the first-column stabilizer. Conjugating all $1+e_1\ell$ with $\ell e_1=0$ by $\bar k$ forces $\bar k^{-1}e_2=e_2$ modulo the first line by the two character laws. More generally, if $\bar k$ preserves the first $j$-space and acts there upper unitriangular, conjugate $1+e_j\ell$ for $\ell$ vanishing on that space. Both matrices are upper unitriangular, and equality of character values gives $\bar k^{-1} e_{j+1}=e_{j+1}$ modulo that space. This proves the fact by induction, including for $J(k^{-1})$. Finite Bessel functions here live on $\mathrm{GL}_j(\mathbf F_2)$, so equality of additive signs really does identify the binary linear forms.

## 3. A direct mixed and wild pair calculation

Use [Jacquet–Liu, Theorem 2.3](https://arxiv.org/pdf/1601.03656#page=6) with $j=0$, $b=n-r$, and rank-$r$ function $W_r'$ (the two additive signs coincide). The denominator integrates
$$
 W_n(\operatorname{diag}(g,I_b^{\rm mat})h)\,W_r'(g)\,|\det g|^{s-b/2}
$$
over $U_r\backslash \mathrm{GL}_r$. Here $I_b^{\rm mat}$ denotes the identity matrix, and $h$ is a right translation specified below. In the dual integral write $A=w_r{}^t g^{-1}$ with $w_r$ the reversal matrix. The two Whittaker arguments, after applying the contragredient operation, are
$$
 M=\begin{pmatrix}0 & I_b^{\rm mat}\\ A & A Y\end{pmatrix},
 \qquad A.
$$
Indeed the rectangular variable contributes $-{}^t(X;0) w_b$ to $Y$, with $(X;0)$ formed by appending one zero row to $X$. Thus all columns of $Y$ except the first are free. Right translation $h=1+c E_{1,r+1}$ adds $c e_1$ as first column. The functional equation has central sign one. The exponent in $2^{-s}$ contributed by this dual integrand is $v(\det A)$. Positive absolute-value and measure factors will not affect signs.

I use the ordinary matrix conductor formula [Bushnell–Henniart (5.4.1)](https://arxiv.org/pdf/1510.01528v2#page=24). For the three kinds of pairs in §1 the normalized levels differ, so the exponent $a-nr$ is $nr$ times the larger level. The levels are $0$ in the tame case and $1/j$ for Swan one. Hence the numerator, divided by a constant nonzero denominator, is a monomial of the indicated exponent. It suffices to integrate its indicated determinant shell. On this shell I will find a constant phase on the nonzero support, with positive measure. Its magnitude after division at $s=1/2$ is one by unitarity and the Rankin–Selberg functional equation (conjugation gives the dual representations and $\psi=\psi^{-1}$). All our normalized representations are unitary. The integrals are Laurent polynomials in unequal supercuspidal ranks. No cancellation from a different determinant shell can affect this calculation.

### 3.1. Wild larger entry and tame smaller entry

Take $h=1$. In the denominator $W_n$ forces $g\in U_r I_r$. To see this, an element of $U_n\Phi_n^a I_n$ has last row with first position of minimum valuation determined by $a\bmod n$, and that minimum determines the central shift. For a last row $e_n^t$ this forces $a=0$. Now a block diagonal element in $U_n I_n$ has first block in $U_r I_r$, by eliminating from the bottom rows. The two upper characters cancel. Thus the denominator has positive constant value.

On the numerator shell $v(\det A)=r$, the tame support permits $A=t k$, $k\in K_r$, after left upper row operations. Such operations on $A$ multiply $M$ by the corresponding left unitriangular matrix on the bottom rows, and the two signs cancel. A direct inversion gives
$$
 \Phi_n^r M^{-1}
 =\begin{pmatrix} I_b^{\rm mat}&0\\ tY & k^{-1}\end{pmatrix}.
$$
Thus membership in $I_n U_n$ forces $Y$ integral and $k^{-1}\in I_r$. Indeed the first $b$ pivot columns have identity top block, so their lower entries must be in $tO$, and the remaining integral invertible block must be upper triangular modulo $t$. These conditions also suffice. The bottom-left character reads zero since the first column of $Y$ vanishes. The upper signs of $k^{-1}$ and $k$ cancel. The only remaining scalar in $W_n(M)W_r'(A)$ is $\zeta_n^r$. The support conditions are nonempty and open. Taking $r=1$ identifies the standard central epsilon value with $\zeta_n$.

### 3.2. Smaller entry wild, either larger entry

Use $h=1+t^{-1}E_{1,r+1}$. For the denominator the translation is the left upper shear with column $t^{-1}g e_1$ followed by the block diagonal matrix. Its extra sign is $\psi(g_{r1}/t)$. The large support forces determinant valuation zero by the last row, also for a tame larger entry where the last row forces the central shift zero. Thus the small support gives $g\in U_r I_r$. On these representatives all signs cancel, including the extra character of the small simple type. The denominator is positive and constant.

Now restrict the numerator to $v(\det A)=n$. Write $A=\Phi_r^n k=t\Phi_r^b k$ modulo left unipotents, with $k\in I_r$. The center of the large entry is trivial, so replace $M$ by $M/t$. Its inverse is
$$
 C=\begin{pmatrix} Z & k^{-1}\Phi_r^{-b} \\ tI_b^{\rm mat} & 0\end{pmatrix},
 \qquad Z=tY,\qquad Z_1=e_1.
$$
We need $C\in I_n U_n$. For a simple large entry this is exactly the support condition. For a tame large entry the initial requirement is $C\in K_n U_n$ with nonzero finite Bessel coefficient. The first column of the compact term reduces to $e_1$, so §2 gives the same condition, and conversely on this support the value is nonzero.

Here are the elimination and the phase in detail. Membership in $I_n U_n$ is equivalent to a factorization $C=L U$ with $L$ lower triangular in $I_n$ and $U\in U_n$. This is ordinary elimination without row swaps, requiring at each step a unit pivot with every entry below it in $tO$. At step $j$ among the first $b$ columns the current column begins with a vector $d_j=B_{j-1}Z_j$ of length $r$, then $t$, then zeros. Here $B_0=1$. We require $d_{j,1}$ a unit and $d_{j,i}\in tO$ for $i>1$. For subsequent columns, the first $r$ coordinates $x$ transform to
$$
 (x_2+x_1 d_{j,2}/d_{j,1},\ldots,x_r+x_1 d_{j,r}/d_{j,1},t x_1/d_{j,1}).
$$
In particular this is $\Phi_r L_j x$ with $L_j$ the identity except for first column $(1,d_{j,2},\ldots,d_{j,r})^t/d_{j,1}$. Thus $B_j=\Phi_r L_j B_{j-1}$. All $L_j$ belong to $I_r$, $d_1=e_1$ and $L_1=1$. The intervening $t$ in the next unprocessed column is one row lower at each step, justifying the induction. The final block is
$$
 P=B_b k^{-1}\Phi_r^{-b}\in I_r
$$
since $\Phi_r$ normalizes $I_r$. Every allowed sequence $d_2,\ldots,d_b$ occurs by the invertibility of the successive $B_j$. For example all may be $e_1$. The resulting domains have positive measure.

At each pivot $j<b$ the entry $U_{j,j+1}$ is $d_{j+1,r}/t$, by the last coordinate in the displayed transformation. The next entry $U_{b,b+1}$ is $P_{r1}/t$. The remaining upper character on the last $r$ rows is the upper character of $P$ modulo $t$. Consequently the upper sign is
$$
 \left(\prod_{j=2}^b \psi(d_{j,r}/t)\right)\xi_r(P).
$$
This formula still applies in rank $r=1$. Conjugation invariance under $\Phi_r$ gives
$$
 \xi_r(P)=\xi_r(k)^{-1}\prod_{j=1}^b \xi_r(L_j).
$$
For $r>1$, $\xi_r(L_j)=\psi(d_{j,r}/t)$ since $d_{j,1}$ reduces to one. For $r=1$ it reads the first digit of $d_{j,1}^{-1}$, equal to that of $d_{j,1}$. Hence these signs cancel the preceding product. Inverting $C$ does not change the signs. For a simple larger entry there is also the sign $\psi(L_{n1}/t)$. This is negative exactly if $b=1$, by the first column of $C$, or equivalently $(n,r)=(2,1)$ in our range. For a tame larger entry there is no such sign. Finally the small entry on $A$ has value $\zeta_r^n\xi_r(k)$. This proves the remaining matrix rows in §1.

## 4. The binary arithmetic list, with a local exhaustion argument

For a rank $d>1$ of Swan one every irreducible Weil entry has one positive break $1/d$. Its determinant is tame, by integrality of character breaks, so after normalization the determinant is trivial. The inertia restriction is irreducible. Indeed if its irreducible summands formed an orbit of length $f>1$, induction from the unramified field of degree $f$ would make the Swan exponent a multiple of $f$. Here multiplicity one follows since the unramified stabilizer quotient is cyclic. All images in this argument may be taken finite by normalizing an unramified scalar.

Write $d=m h$ with $m$ odd and $h=2^k$. Clifford theory now gives induction from $L=\mathbf F_2((u))$, $u^m=t$, of a degree-$h$ representation irreducible on wild inertia. Indeed, the inertia orbit of one wild constituent has odd size and multiplicity one since the stabilizer modulo wild inertia inside inertia is cyclic. The constituent degree is a power of two. The full Weil stabilizer therefore has index $m$ with its whole index coming from inertia, and fixes a totally ramified tame extension of degree $m$. Every such field has the indicated uniformizer by Hensel's lemma. The inducing representation has Swan one by the induction formula. In the following arguments the formula for any finite separable field $B/A$ and inducing representation $V$ is
$$
 \operatorname{Sw}_A(\operatorname{Ind} V)=f_{B/A}
 \left[\operatorname{Sw}_B(V)+\dim V\,(\mathfrak d_{B/A}-e_{B/A}+1)\right],
$$
where the different exponent is measured in $B$. This is the Artin conductor-discriminant formula after subtracting dimensions for ramified irreducible entries with no inertia invariants on the respective sides. I use it in that setting.

For $h=1$ there is only one Swan-one line on units. For $h>1$ I prove uniqueness over $L$ up to unramified twist. For a finite-image inducing representation $V$ write $P$ for the image of wild inertia. It acts irreducibly.

**Primitivity.** If $V$ were induced from a proper open finite-index subgroup, irreducibility under wild inertia would force wild inertia transitive on the cosets. The corresponding extension would be totally wildly ramified of positive $2$-power degree. The inducing representation must be wild, since otherwise the restriction to wild inertia on the cosets would contain an invariant vector. The different correction is at least one and the inducing Swan exponent at least one, contradicting Swan one. This excludes imprimitivity, since a system of blocks gives such an induction. Thus every abelian normal subgroup in the finite image acts by scalars, by its weight-space decomposition.

**Projective image.** Let $A$ be the projective image of $P$, and $E$ the elements of order dividing two in its center. This is a nonzero elementary abelian characteristic subgroup, since $P$ acts irreducibly in dimension greater than one. The scalar commutator of lifts of $E$ is an alternating pairing into $\{\pm1\}$. The preimage of its radical in $P$ is abelian and normal in the whole image, so the pairing is nondegenerate. Each element of $A$ gives a scalar commutator character of $E$, realized by a unique element of $E$ under this pairing. Hence $A$ is the direct product of $E$ and the kernel of this character map. A nontrivial kernel would have a central involution in $A$, belonging to $E$ and the kernel, which is impossible. Thus $A=E$. Since the trace of any nonscalar element of $P$ vanishes by conjugation with a lift pairing nontrivially with it, character orthogonality gives $|A|=h^2$.

**Tame action.** Over maximal unramified constants let $e$ be the order of the action of a tame generator on $A$. The projective inertia quotient has tame part exactly $e$. In fact any projective matrix centralizing $A$ is itself in $A$, by the same commutator argument and Schur's lemma. Thus the kernel in the odd-order tame complement is trivial. The projective extension above the tame field with $v^e=u$ has elementary abelian group $A$ and all its breaks are at most $e/h$, by the upper numbering rule and the bound for $V$. Work over $\overline{\mathbf F}_2((v))$ for this inertia calculation.

Artin–Schreier character classes here have unique reduced polar representatives $\sum c_j v^{-j}$ with $j>0$ odd, of break the largest such $j$. This follows by removing even powers by squares, with regular terms soluble over the complete ring with algebraically closed residue field. A pole of odd order $j$ gives break $j$ by taking a uniformizer in the quadratic extension. Thus every eigencharacter of the tame action on $A^\vee$ occurs in a graded coefficient space of some weight $j\le e/h$, and its order is $e/\gcd(e,j)\ge h$.

Decompose $A$ over $\mathbf F_2$ under the odd-order tame action. Frobenius preserves each isotypic space, since it acts on the cyclic group by squaring or its inverse. Any non-self-dual isotypic space would be totally isotropic and its preimage abelian normal, contradicting primitivity. Each nontrivial simple constituent is therefore self-dual. An eigenvalue of odd order $a>1$ with irreducible degree $2s$ then satisfies $2^s\equiv-1\bmod a$, by the orbit under squaring. We have
$$
 h\le a\le 2^s+1,\qquad 2s\le 2k.
$$
The order $a$ is odd, so equality with $h$ is impossible. This forces $s=k$, $a=h+1$, one constituent and $e=h+1$. Only pole order one occurs.

The Artin–Schreier coefficient space is therefore a line over $\mathbf F_{h^2}$ in $\overline{\mathbf F}_2$, since a primitive $(h+1)$-st root generates that field over $\mathbf F_2$. It is stable under squaring, using the Frobenius lift fixing $v$. Such a line is exactly $\mathbf F_{h^2}$. This fixes the kernel on wild inertia. In the resulting translation coordinates $A=\mathbf F_{h^2}$, tame inertia acts by norm-one multipliers and Frobenius by squaring or its inverse. Every invariant alternating pairing is
$$
 (a,b)\longmapsto (-1)^{\operatorname{Tr}_{\mathbf F_{h^2}/\mathbf F_2}(c\,a b^h)},
 \qquad c\in\mathbf F_h.
$$
Indeed one writes a bilinear form by the trace pairing, and intertwining a tame eigenvalue with its inverse forces the map $b\mapsto c b^h$. Symmetry forces $c^h=c$ and then alternation holds. Frobenius invariance forces $c=1$ for the nondegenerate pairing.

**Uniqueness of the lift.** Two projective representations on this same $A$ with this commutator are conjugate. Lift a symplectic basis to matrices, scale each to square one, and use the usual tensor product of $k$ pairs of anticommuting involutions. The resulting matrix algebra has dimension $h^2$ and a single irreducible module. After identifying their restrictions, the two projective maps on the Weil group differ by a cocycle in the projective centralizer $A$ vanishing on wild inertia. It is a coboundary. On tame inertia the first cohomology vanishes by averaging on a finite odd quotient. Once the cocycle is killed there, its remaining values are tame invariants, hence zero. The resulting linear maps differ by a scalar character of break at most $1/h<1$, necessarily unramified since the residue field is binary.

## 5. Existence and standard constants

For $h>1$ the following explicit tower over $L$ generalizes the quaternion example. It is a binary instance of the Heisenberg groups used in the Swan-one literature, for example [Imai–Tsushima, *Local Galois representations of Swan conductor one*](https://msp.org/pjm/2023/326-1/pjm-v326-n1-p03-s.pdf). I give the needed group argument here, independently of a parameter identification.
$$
 v^{h+1}=u,\qquad y^{h^2}+y=v^{-1},\qquad z^2+z=y^{h+1}.
$$
Adjoin constants $\mathbf F_{h^2}$. The valuations of the successive roots give successive ramification degrees $h+1,h^2,2$. In the top field $y,z$ have valuations $-2,-(h+1)$. The wild transformations for $a\in\mathbf F_{h^2}$ are
$$
 y\mapsto y+a,\qquad z\mapsto z+\sum_{i=0}^{k-1}(a^h y)^{2^i}+b,\qquad b^2+b=a^{h+1}.
$$
Both choices of $b$ are in the constant field by the absolute trace test. Tame transformations send $(v,y,z)$ to $(\lambda v,\lambda^{-1}y,z)$ for $\lambda^{h+1}=1$. Frobenius squares constants fixing the displayed variables. This accounts for the extension degree. The square of a wild lift translates $z$ by $\operatorname{Tr}_{\mathbf F_h/\mathbf F_2}(a^{h+1})$, giving the preceding nondegenerate commutator by polarization.

The uniformizer $y^{h/2}/z$ has difference valuation two under a transformation with $a\ne0$, from the leading term $y^{h/2}$ in the translation of $z$. In the numerator of the difference the term of valuation $-2h$ dominates the term of valuation $-(h+1)$. The central involution gives difference valuation $h+2$. The nontrivial tame elements act nontrivially on the leading term. The lower inertia groups thus have orders $2h^2(h+1)$ at zero, $2h^2$ at one and $2$ from two through $h+1$, then one.

The wild group has a unique irreducible with nontrivial central sign, of dimension $h$, by the symplectic basis calculation. Its Frobenius–Schur indicator is
$$
 \frac1h\sum_{a\in\mathbf F_{h^2}} (-1)^{\operatorname{Tr}_{\mathbf F_h/\mathbf F_2}(a^{h+1})}
 =\frac{1-(h+1)}h=-1.
$$
Thus the representation is symplectic. Choose the intertwiner for the tame generator preserving the alternating form by scaling, then its sign so that the $(h+1)$-st power is one. It is unique with these properties. A Frobenius intertwiner preserving the form therefore conjugates this operator by the required power, by uniqueness. Frobenius in the Weil group has no required finite order. Its chosen operator has finite order since a power centralizes the wild group and is scalar symplectic. This defines a symplectic Weil lift. Its Swan conductor, by the lower groups and the central sign, is
$$
 h(2h^2+2h)/(2h^2(h+1))=1.
$$

Induce to $F$ from $L$. The resulting representation is symplectic, by orthogonal direct sum of the alternating forms on the coset copies. Its inertia restriction is irreducible. Here are details ensuring that induction has no repetitions. Over maximal unramified constants the $m$ conjugates replace $u$ by $\zeta u$, $\zeta^m=1$. For $\zeta\ne1$ write $v'=\lambda v$ with $\lambda^{h+1}=\zeta$. If $\lambda\notin\mathbf F_{h^2}$ the projective wild kernels differ by the distinct reduced Artin–Schreier coefficient spaces. If $\lambda\in\mathbf F_{h^2}$ one may take $y'=\lambda^{-1}y$. On the kernel of the translations of $y$, the two central character classes are $y^{h+1}$ and $\lambda^{-(h+1)}y^{h+1}$. Their difference has an odd pole of order $h+1$ in the field with uniformizer $1/y$, and is nontrivial. This proves distinctness. The induced Swan is one by tame induction.

For $h=1$ use the quadratic character of $L$ of conductor two, with uniformizer value chosen below. Its conjugates over the unramified closure are distinct by the leading Artin–Schreier coefficient, or by the last unit digit. Thus induction again has irreducible inertia and Swan one. Let $\delta$ be the determinant of the permutation of the $m$ embeddings by Frobenius. The permutation determinant is unramified as $m$ is odd. Choose the line value at $u$ to be $\delta$. Its restriction to $F^\times$ on $t$ is then $\delta^m=\delta$, and for $m>1$ on units it is trivial, so the induced determinant is one. For $m=1$ the normalized rank-one character itself has nontrivial determinant on units.

The tame permutation representation has central epsilon value $\delta$. Indeed its nontrivial tame eigencharacters split into Frobenius cycles. For a cycle of length $f$ the Frobenius scalar after cycling is one by the permutation model. Its induction from the unramified degree $f$ extension contributes sign $(-1)^{f-1}$ at this additive conductor, times its normalized Gauss sum. Dual cycles cancel in pairs. A self-dual nontrivial cycle has length $2a$ with residue character trivial on $\mathbf F_{2^a}^\times$. Its normalized Gauss sum is one. Grouping by the lines over that subfield gives the sum $2^a-1$ on the trace-zero line and $-1$ times the character on every other line, yielding $2^a$ before normalization. These signs give precisely $\delta$. The trace additive character on $L$ reads the constant coefficient in $u$. The conductor-two Tate sum of the inducing line is $\delta$ at this additive conductor. The induction law therefore gives root number one for this odd-dimensional entry, including $m=1$.

For even $d$ the symplectic entry has root number $\pm1$ by duality in residual and field characteristic two. In every rank the chosen root is in $\mu_d$. All normalized Swan-one entries are its twists by $\nu_z(t)=z\in\mu_d$, by §4 and extension of unramified scalars across a totally ramified field. These give distinct classes and all root numbers in $\mu_d$, since the exponent for the standard epsilon factor is one. In rank one the normalized wild character is unique.

## 6. The arithmetic pairs and the boundary

In each mixed case one tensor factor is wild of pure positive break and the other is tame with determinant one. Apply [Deligne–Henniart, Theorem 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) to the tame factor minus its dimension. This gives the mixed formulas. For $X_n,X_r$ with $n>2r$ apply the same theorem to $X_n-n$ against $X_r$, since $1/n<(1/r)/2$. These arguments include the rank-one tests. The unequal slopes give the conductor in §1 by taking the larger slope, since the higher group near the last break acts trivially on the shallower entry and has zero invariants on the deeper one.

At $n=2r$ the strict inequality fails. First suppose $r$ even. Take the two symplectic representatives of §5. Their tensor is orthogonal with trivial determinant and lifts to the spin group. Indeed the representation of $\mathrm{Sp}_n(\mathbf C)\times\mathrm{Sp}_r(\mathbf C)$ on this tensor factors through the special orthogonal group and the source is simply connected. The second Stiefel–Whitney class therefore vanishes. Apply [Deligne (1.4)–(1.5), p. 301](https://publications.ias.edu/sites/default/files/Number26.pdf#page=3) to the real virtual representation $X_n\otimes X_r-nr\mathbf1$ of dimension zero and determinant one. In characteristic two the orthogonal local constant is already one, independently of the spin calculation. Since $W(\mathbf1)=1$, this gives central constant one for the tensor, in agreement with $z_r^n=1$. For the use of this formula in field characteristic two see also [Ueda, Lemma 21.6](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=158). Equivalently take maximal compact symplectic groups on the two finite images, with their invariant quaternionic structures. Their tensor is the complexification of a real orthogonal representation and the same lift applies. All normalized twists preserve the equality since $n=2r$ is a multiple of both ranks.

### 6.1. A residue-field extension of the exceptional sign

Let $K=\mathbf F_2((u))$, $\ell/K$ unramified with residue field $k$, and $D$ the determinant-one Swan-one quaternion parameter of rank two over $K$. For a quadratic line $\alpha$ over $\ell$ trivial on constants and of conductor two put
$$
 \alpha(1+c u)=(-1)^{\operatorname{Tr}_{k/\mathbf F_2}(a c)},\qquad a\in k^\times .
$$
I claim
$$
 W_\ell(D|_\ell\otimes\alpha)=(-1)^{\operatorname{Tr}_{k/\mathbf F_2}(a^{-1})}. \tag{1}
$$
Use the additive character of conductor ideal $O$ for this computation, since the determinant of this tensor is one. A change back to constant-coefficient character leaves the answer unchanged.

Use [Quaternion §§1–3](inputs/Quaternion.md) with its $t$ replaced by $u$. That note proves the representation identity
$$
 X_0=\operatorname{Ind}_B\lambda-\operatorname{Ind}_M\beta
$$
for the unnormalized quaternion representation, with $B,M$ totally ramified of degrees six and four, and $D$ an unramified twist of $X_0$ by $i$ or $-i$ on $u$. The two descriptions agree by §4. Restriction to $\ell$ is a single summand per induction by total ramification. Denote the resulting norm lifts by $\lambda_\ell,\beta_\ell$ and the fields by $B_\ell,M_\ell$. Put $\Theta=\operatorname{Ind}_B1-\operatorname{Ind}_M1$. By Quaternion identity (2), $\det\Theta=1$ and its largest break is at most $1/3$. Deligne–Henniart therefore gives
$$
 W_\ell(\Theta|_\ell\otimes\alpha)=W_\ell(\alpha)^2=1.
$$
Here the strict comparison is $1/3<1/2$ and the last equality uses quadratic duality. The unramified normalization by $i$ also contributes one because the tensor conductor is four. By dimension-zero induction the desired value is
$$
 \frac{W_{B_\ell}(\lambda_\ell\alpha_B)}{W_{B_\ell}(\alpha_B)}
 \frac{W_{M_\ell}(\alpha_M)}{W_{M_\ell}(\beta_\ell\alpha_M)},
$$
where subscripts $B,M$ on $\alpha$ indicate norm lifts from $\ell$.

For the localization in Quaternion §3 the coefficients now become
$$
 C_B=u^{-2}(a+\sqrt a\,w^2),\qquad C_M=u^{-2}a.
$$
To verify the first, use the note's uniformizer $w$ with $u=w^6/(1+w+w^2)^3$. On digits $1+c w^j$ for $j=3,4,5$ the coefficients of $u$ in the norms are respectively $c+c^2,0,c$. Indeed the cubic intermediate field has uniformizer $s_0$ with $s_0^3=u$, and $w$ has trace and norm $d=s_0/(1+s_0)$ over it. The quadratic norm at $j=3$ is $1+c(d^3+d^2)+c^2d^3$, and the other two use traces $d^4$ and $d^5+d^4+d^3$. Only the coefficient of $s_0^3$ contributes at the last cubic norm since these perturbations start in degree at least two. The trace digits for $w^3,w^4,w^5$ are $1,0,1$. Since $\operatorname{Tr}(a c^2)=\operatorname{Tr}(\sqrt a\, c)$ the claimed coefficient follows. For $M$ the uniformizer is $x$ with $u=x^4/(1+x)$. The digit $1+c x^2$ is a square, and $1+c x^3$ gives $c$ by trace, with higher terms too deep. These digit tests generate the required quotients by principal-unit filtration.

Thus localization gives $\lambda_\ell(C_B)^{-1}\beta_\ell(C_M)$. The common scalar cancels because the restriction ratio is unramified quadratic or trivial and the scalar has even valuation. On $1+c w^2$ the character $\lambda_\ell$ reads $(-1)^{\operatorname{Tr}(c)}$, by the norm and $\lambda(1+w)^2=-1$. This proves (1), using $\operatorname{Tr}(a^{-1/2})=\operatorname{Tr}(a^{-1})$.

### 6.2. Odd smaller rank at the boundary

For odd $r$ put $u^r=t$ and $K=F(u)$. Choose $X_{2r}=\operatorname{Ind}_{K/F} D$ and $X_r=\operatorname{Ind}_{K/F}\alpha_0$ as in §5. The tensor is induction of $D\otimes X_r|_K$. The induction constant has power $2r$, giving one by the tame permutation calculation of §5. By Mackey, the restriction $X_r|_K$ is a sum over Frobenius orbits of $\zeta\in\mu_r$. A representative of orbit size $f$ contributes an induction from the unramified degree $f$ field of $K$, with the conjugate of $\alpha_0$ restricted there. Indeed the conjugate roots of $X^r-t$ are $\zeta u$ and their composita with $K$ are exactly these unramified fields. On the last unit digit the conjugate character has coefficient $\zeta$ or $\zeta^{-1}$ according to the choice of indexing, by unramified norm linearization. These are quadratic characters trivial on constants. The degree-two tensor inside each induction again kills its induction sign. Applying (1) multiplies signs whose exponent is the sum of all the $r$-th roots of unity in the residue closure, since each trace sums exactly one Frobenius orbit of inverse roots. The sum is zero if $r>1$ and one if $r=1$. This gives precisely the asserted exceptional sign. Again unramified normalization choices have no effect at $n=2r$.

## 7. Assembly, scope and provenance

Tame against tame is [Ueda, Proposition 21.5, pp. 157–158](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=157). The Green label corresponds to its unramified induction with prime value $(-1)^{d-1}$ times the prescribed central value. This is a bijection by the depth-zero classification and the Frobenius-orbit description of tame irreducibles. Proposition 21.5 uses the finite calculation in Lemma 21.4. This is an imported preprint result. The simple characters and the explicit arithmetic entries in §§2 and 4–5 then give the remaining bijection of the normalized lists. The equalities proved in §§3 and 6 cover every remaining required pair. The standard root number actually matches the labels since $W(X_1)=1$ and the test against $T_1$ gives $\zeta_n$ on the simple matrix entry. This proves the claimed first-layer statement relative to the specified inputs.

This is a draft proof for independent review. The decisive comparisons to check are the translated integral in §3.2, projective uniqueness in §4 and the passage through residue extensions in §6.1. I rely on the original quaternion note for its finite-group and local-constant identities. I do not assert independent verification of every earlier proof, the entirety of Ueda's depth-zero proof or the upstream orthogonal theorem. No numerical experiment substitutes for those inputs. In particular the scalar sign at $(2,1)$ must not be dropped. This argument uses that $F$ has characteristic two and exactly two residue elements. The [separate transfer argument](Binary-transfer.md) treats mixed characteristic with the same residue field. Already the first-column argument and the invariant coefficient line require changes at larger residue fields. At higher Swan bounds the candidate list is not exhausted by these two kinds of entries.

The starting package has SHA-256 237f814020d46011038fc15674cab497a4e7a7546f8283744516d482c3429b46. The Ueda reduction PDF read for Proposition 21.5 and Lemma 21.6 had SHA-256 69abbf709659bd9c2b81b2a013d65ccb89d4ef07908a757790f0c817aab0f34a. The prior Quaternion chapter had SHA-256 70b8db447b719df8b33c5276534a3137ce0a50b50f887f5e77f72e8e8cc3ae76. Standard local-field tools used above include the Artin conductor induction formula, ramification in tame base change and the lower ramification definition as in Serre, *Local Fields*, Chapters III, IV and VI.
