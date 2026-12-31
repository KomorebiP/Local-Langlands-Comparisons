# Wild character twists in all ranks

I give a direct matrix calculation with arbitrary residue field, also in mixed characteristic. It extends the rank-one column of [the binary calculation](Wild-route.md) to unbounded conductor. The normalization here is with $\psi$ trivial on $\mathfrak p$ and nontrivial on $O$. Write $\varpi$ for a uniformizer.

## 1. Formula

Let $\pi$ be a unitary supercuspidal of rank $n\ge2$ of depth zero or Swan conductor one. Write $\omega$ for its tame center. Use an affine generic character with upper coefficients one and lower-left coefficient $\alpha$ in the latter case. In depth zero put $\alpha=0$. Let $\chi$ be a unitary character of conductor $h+1$, $h\ge1$. Choose $\lambda\in O^\times$ with
$$
\chi(1+\varpi^h x)=\psi(-\lambda x)\quad(x\in O),\qquad d=-\lambda.
$$
The central epsilon formula is
$$
 W(\pi\chi)=
 \omega(\varpi^h/d)\,
 \psi\big(-\mathbf1_{n=2}\alpha\varpi^{h-1}/d\big)\,
 W(\chi)^n .\tag{1}
$$
Here $W$ means the epsilon value at $s=1/2$. For $\alpha\ne0$ its residue is defined by the actual character on the lower-left entry divided by $\varpi$. Only for $n=2,h=1$ can the extra factor be nontrivial. The exponent of $q^{-s}$ in this convention is $nh$, so this determines the complete function. General unramified changes follow by rescaling. I make no priority claim.

## 2. Denominator

Use [Jacquet–Liu Theorem 2.3](https://arxiv.org/pdf/1601.03656#page=6) with smaller rank one and $j=0$. Put $b=n-1$. For the affine case use the Whittaker function supported on $U_n\langle\Phi\rangle Z I^+$ for the extended affine character. Here $U_n$ is upper unitriangular, $I^+$ is the inverse image of the upper unitriangular subgroup of the residue group, and $\Phi$ shifts the chain one step. Use [Bushnell–Henniart §§2.1–2.2](https://arxiv.org/pdf/1302.4304#page=5) with a diagonal unit change to set the upper coefficients to one. In depth zero use the normalized finite Bessel coefficient on $K=\mathrm{GL}_n(O)$, extended to $U_n Z K$ as in [the binary calculation §2](Wild-route.md).

A finite Bessel coefficient nonzero at a matrix stabilizing the first line forces the matrix to be scalar times upper unitriangular. Divide out its first eigenvalue. At each step conjugate $1+e_j\ell$ for a row $\ell$ vanishing on the first $j$ coordinates. If the first $j$ columns are upper unitriangular the conjugate is again in the upper unipotent. The two equivariance laws force the inverse matrix to fix $e_{j+1}$ modulo the first $j$ coordinates. Varying $\ell$ by all residue scalars uses nondegeneracy of the additive pairing.

Right translate the large function by $1+\varpi^{-h}\lambda E_{12}$. For the diagonal argument with first entry $y$ this adds $\psi(\varpi^{-h}\lambda y)$. In the affine case the last row forces chain shift zero, and reduction forces $y\in1+\mathfrak p$. In depth zero the last row forces central valuation zero and the Bessel observation again forces $y\in1+\mathfrak p$. On that set the untranslated value is one. The denominator is a positive multiple of
$$
 D=\int_{O^\times}\chi(y)\psi(\varpi^{-h}\lambda y)\,d^\times y .
$$
The unit integral equals the one on $1+\mathfrak p$ by averaging over $1+\mathfrak p^h$. With
$G=\int_{O^\times}\chi^{-1}(x)\psi(\varpi^{-h}x)\,d^\times x$
we have $D=\chi(d^{-1})\overline G$, nonzero by Tate's Gauss sum.

## 3. Dual integral

By the unequal-level conductor formula of [Bushnell–Henniart §5.4](https://arxiv.org/pdf/1510.01528v2#page=24), the ordinary conductor is $n+nh$. The two levels are $h$ and either $1/n$ or $0$. Thus the quotient is a monomial with exponent $nh$ in $q^{-s}$. It suffices to compute the phase on this shell since the denominator is constant and the central gamma value has absolute value one for unitary inputs, by the functional equation and conjugation.

In the dual integral write $A=g^{-1}$ for the inverse scalar argument, so $v(A)=nh$ on this shell. After contragredients and translation the large argument is
$$
 M=\begin{pmatrix}0&I_b\\A&AY\end{pmatrix},\qquad
 Y_1=\varpi^{-h}\lambda.
$$
The other $b-1$ entries of $Y$ are free additive variables, from reversing the transposed rectangle and negating it. Set $A=\varpi^{nh}k$ with $k\in O^\times$. Then
$$
 C=\varpi^h M^{-1}=
 \begin{pmatrix}-\varpi^hY&\varpi^{-bh}k^{-1}\\\varpi^h I_b&0\end{pmatrix}.
$$
The determinant is a unit, so the support condition in the affine case is $C\in d I^+ U_n$ by the first column. In depth zero a compact term in $C\in K U_n$ must reduce to a matrix with first column $\bar d e_1$. Applying §2 to its inverse gives the same condition, sufficient as well.

Write $C=L U$ with $L$ lower triangular and $U$ upper unitriangular. The pivots $d_i=L_{ii}$ must all reduce to $d$, with $d_1=d$. The only other lower entries are the subdiagonal $\varpi^h$. Elimination gives
$$
 U_{j,j+1}=-d_{j+1}/\varpi^h,\qquad
 \prod_{i=1}^n d_i=(-1)^b k^{-1}.
$$
In fact column $j+1$ has zero in row $j+1$ before elimination. Solving its first $j$ rows gives $U_{j,j+1}$ from the top entry by multiplication by $(-\varpi^h)^{j-1}/(d_1\cdots d_j)$. Thus $Y_2,\ldots,Y_b$ can be exchanged successively for $d_2,\ldots,d_b$ with constant positive absolute Jacobian on these units. At fixed earlier pivots $k\mapsto d_n$ preserves multiplicative measure. The resulting domain is the independent product of $d+\mathfrak p$ for $d_2,\ldots,d_n$.

The upper character of $U^{-1}$ gives $\prod_{i=2}^n\psi(d_i/\varpi^h)$. In the affine case the lower-left character is evaluated on $d L^{-1}$. Its bottom left entry has valuation $h(n-1)$ and for $n=2$ is $-\varpi^h/d_2$. After division by $\varpi$ this gives exactly the extra factor of (1). The center contributes $\omega(\varpi^h/d)$. The smaller character contributes
$$
 \chi(\varpi)^{nh}\chi((-1)^b/d)\prod_{i=2}^n\chi^{-1}(d_i).
$$
Each pivot integral has the phase of $G$, by the same last-layer averaging that restricts $G$ to units reducing to $d$. Divide by $D$ and the sign $\chi(-1)^b$ in the functional equation. The remaining phase apart from the center and lower-left terms is
$$
 \chi(\varpi)^{nh}(G/|G|)^n=W(\chi)^n
$$
by Tate's formula in this convention. This proves (1), including when the rectangle has zero rows.

## 4. What is now automatic on the arithmetic side

For an irreducible Weil candidate $R$ with this determinant and level, apply [Deligne–Henniart, Theorem 4.6 and Lemma 4.7](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) to $R-n\mathbf1$ against $\chi$. When the largest break of $R$ is strictly less than $h/2$, only the determinant evaluated at the inverse linearizing coefficient is needed. That inverse agrees with $\varpi^h/d$ modulo principal units by the last-layer formula, and the determinant is tame. The conductors match by the single-break rule. Thus all wild character tests for depth zero and for Swan one in rank $n>2$ are automatic once rank, level and center match. In rank two with Swan one this leaves only $h=1$. For $\mathbf F_2((t))$ the [quaternion calculation](inputs/Quaternion.md) and [binary proof](Wild-route.md) give exactly the extra minus sign there.

All rank-one comparisons for the normalized binary tame and Swan-one rows in all ranks therefore extend to arbitrary depth. Unramified changes of the test are variable shifts. For any scalar twist of these rows one incorporates the scalar in the test. This is an unbounded family of comparisons. It does not handle arbitrary higher-rank tests.
