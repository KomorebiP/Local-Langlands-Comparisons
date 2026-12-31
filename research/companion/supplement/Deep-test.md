# A direct comparison with a principal series for arbitrary positive-depth tests

Research argument for review · 30 December 2026

## 1. Statement

Let $F$ be any nonarchimedean local field. Write $t$ for a uniformizer, $\mathfrak p=tO$, and take $\psi$ of conductor ideal $\mathfrak p$. Suppose $\pi$ is supercuspidal of rank $n$ and either depth zero or Swan one. Write $\omega$ for its tame central character. Let $\tau$ be supercuspidal of rank $1\le r<n$ and **any** Swan conductor $w>0$. For a character in rank one this means ordinary conductor $w+1$. Write $\tau\omega$ for twisting by $\omega\circ\det$.

I obtain the matrix identity
$$
 \gamma(s,\pi\times\tau,\psi)=
 \gamma(s,\tau,\psi)^{n-1}\gamma(s,\tau\omega,\psi) \tag{1}
$$
except possibly when $\pi$ has Swan one, $n=r+1$ and $w=1$. In that case multiply the right side by $\psi(-\alpha/d_\tau)$ as specified below. All the Euler factors are one. The ordinary pair conductor is $nr+nw$.

In particular for $n=8$ and $1\le r\le4$ there is no exception, at any positive depth. The method uses the ordinary split Rankin–Selberg functional equation, a conductor formula and a comparison on a single determinant shell. It needs neither a local correspondence nor a prime-power reduction.

For the exception, use the simple type with upper adjacent coefficients one and lower-left character $\psi(\alpha k_{n1}/t)$ on the pro-unipotent Iwahori, with $\alpha$ a unit. The residue of the unit $d_\tau$ is characterized by
$$
 \gamma(s,\tau\eta,\psi)/\gamma(s,\tau,\psi)=\eta(t^w/d_\tau)
 \qquad(\eta\text{ tame}). \tag{2}
$$
The proof will also give existence and uniqueness modulo $\mathfrak p$ in (2). In the depth-zero case set $\alpha=0$.

## 2. Three Whittaker vectors

I first take unitary inputs. Put $U_j$ for the upper unitriangular subgroup and $I_j^+$ for the inverse image of the upper unitriangular subgroup modulo $\mathfrak p$. Write $\lambda(k)=\psi(\sum_i k_{i,i+1})$ on $U_j$ or $I_j^+$. On $I_n^+$ put
$$
 \lambda_\alpha(k)=\lambda(k)\psi(\alpha k_{n1}/t).
$$
Use large Whittaker functions $W$ normalized by $W(1)=1$, with left upper character $\lambda$ and right $I_n^+$ character $\lambda_\alpha$.

* For the Swan-one representation take the compact-induction function supported on $U_n F^\times\langle\Phi\rangle I_n^+$. Here $\Phi$ has superdiagonal ones and bottom left $t/\alpha$. Its values are determined by the Whittaker character and the extended affine character. This is the matrix classification of [Bushnell–Henniart, §§2.1–2.2](https://arxiv.org/pdf/1302.4304#page=5) and the model of [the first wild layer](Wild-route.md).
* For depth zero use the finite Whittaker coefficient inflated to $\mathrm{GL}_n(O)$, extended by the center and the left upper character. Finite cuspidal genericity gives this coefficient with value one at identity and right $I_n^+$ character $\lambda$.
* As a comparison use the normalized principal series $\Pi_\omega=1^{\times(n-1)}\times\omega$. It is irreducible by the Bernstein–Zelevinsky criterion for unitary characters. I use the same right character $\lambda$ as in depth zero.

Here is a construction of the third vector. Realize induction from the lower Borel $\overline B$. Take the section $f$ on $\overline B I_n^+$ with $f(1)=1$, the left induction law and right $\lambda$, zero off this set. The two prescriptions agree on the intersection since all inducing characters are tame. Lower-upper elimination gives $I_n^+=(I_n^+\cap\overline B)U_n(O)$, so $f|_{U_n}$ equals $\lambda$ on $U_n(O)$ and vanishes elsewhere. Its class in twisted $U_n$-coinvariants is nonzero. Indeed if it were a finite sum of twisted translation differences, averaging against $\lambda^{-1}$ over a compact subgroup containing all these translating elements and $U_n(O)$ would give zero. Evaluation at the identity gives the positive volume of $U_n(O)$ with the chosen measure instead. Such compact subgroups exist by dilation of $U_n(O)$ by diagonal elements. A functional on the coinvariants nonzero on this class gives the required normalized Whittaker function.

## 3. Support supplied by one column or one row

For any of these three normalized vectors let $H(C)=W(C^{-1})$. Its left $I_n^+$ and right $U_n$ characters are $\lambda_\alpha^{-1}$ and $\lambda^{-1}$. If the first column of $C$ belongs to $a e_1+\mathfrak p O^n$ for $a\in O^\times$, then
$$
 H(C)\ne0\quad\Longleftrightarrow\quad C\in aI_n^+U_n. \tag{3}
$$
Indeed divide by $a$, and use a left element of $I_n^+$ and a right upper unitriangular element to make the first block $\operatorname{diag}(1,D)$. A left shear in the first row with integral row vector $\ell$ passes through this block to a right shear with vector $\ell D$. Their characters agree whenever the value is nonzero. Thus
$$
 \psi(\ell_1)=\psi((\ell D)_1)\quad\text{for all }\ell\in O^{n-1}.
$$
This forces $D e_1\in e_1+\mathfrak p O^{n-1}$. Continue inside the trailing block. At each stage the relevant upper shear has lower-left contribution zero. The elimination ends at the identity, proving necessity. Sufficiency follows by the character laws and normalization.

By antidiagonal transpose, if the last row of $G$ is $e_n^t$, nonvanishing of $W(G)$ forces $G\in U_n I_n^+$. More precisely for $G=\operatorname{diag}(g,I_b)$, $b=n-r$, it forces $g\in U_r I_r^+$. Indeed in the transposed argument the first $b$ columns are already the coordinate columns and the same shear argument can pass through them without changing the trailing block. Thus on this diagonal block all three vectors give the same function, supported on $U_r I_r^+$ with value $\lambda(k)$ at $k\in I_r^+$.

## 4. Finding the translation without a type for the small row

Use the [Jacquet–Piatetski-Shapiro–Shalika functional equation in Jacquet–Liu, Theorem 2.3](https://arxiv.org/pdf/1601.03656v3#page=6) with $j=0$. Take $W'$ in the $\psi^{-1}$ model of $\tau$. Right translate $W$ by $h=1+\sum_{i=1}^r x_i E_{i,r+1}$ with column $x\in F^r$. By §3 the direct integral is independent of $s$ and of the three choices. Up to one common positive measure constant it is
$$
 D(x)=\int_{I_r^+}\lambda(k)W'(k)\psi(e_r^t k x)\,dk. \tag{4}
$$
Indeed the translation on the block diagonal amounts to a left shear of column $gx$. The integrand is invariant on the left by $U_r\cap I_r^+$.

Choose $W'$ with value $\lambda(k)^{-1}$ on $I_r^+\cap P_r$, where $P_r$ is the mirabolic group fixing the last coordinate row. This is possible by [Jacquet–Liu, Proposition 2.1](https://arxiv.org/pdf/1601.03656v3#page=5). On $P_r$ prescribe the function supported on $U_r(I_r^+\cap P_r)$ with this value and the inverse upper character. It is compactly supported modulo $U_r$ and extends to $F^\times P_r$ with the given center. For $r=1$ simply take $W'(1)=1$.

The pushforward under $k\mapsto e_r^t k$ of the measure $\lambda(k)W'(k)\,dk$ is nonzero. On the entire fiber over $e_r^t$ the density on the group is one. By compactness and local constancy it is one above a neighborhood of that row whose preimage has positive measure. Fourier uniqueness gives some $x$ with $D(x)\ne0$. This choice uses only $\tau$, the small vector and $\psi$.

## 5. One shell of the functional equation

All three large choices have pair exponent $nw$ in $q^{-s}$. For the two supercuspidal choices this follows from [Bushnell–Henniart (5.4.1)–(5.4.2)](https://arxiv.org/pdf/1510.01528v2#page=24) and the ultrametric inequality following them. The two levels are distinct, since $w/r>1/n$, so the larger is the normalized pair Swan. For the principal series use [Rankin–Selberg multiplicativity](https://doi.org/10.2307/2374264) and invariance of positive Swan under tame twists. No Euler factors occur because the two supercuspidal ranks differ and the test is of positive depth against the tame constituents of the principal series.

In the dual integral put $A=w_r{}^t g^{-1}$, where $w_j$ reverses the basis. The small argument of the original $W'$ is $A$. That of the original $W$ after translation is
$$
 M=\begin{pmatrix}0&I_b\\ A&AY\end{pmatrix},
 \qquad Y_1=x .
$$
Indeed the transposed rectangular variable with a zero row appended before transposition gives $-{}^t(X;0)w_b$ in $Y$, and the translation adds $x$ in its first column. The remaining columns are free. The power of $q^{-s}$ is $v(\det A)$. Since $D(x)$ is nonzero and constant, take the coefficient with $v(\det A)=nw$. Taking this coefficient is legitimate by absolute convergence in the dual half-plane and uniqueness of Laurent coefficients. It has nonzero integral for every choice of large vector.

First use an auxiliary Swan-one large vector of rank $n$, available independently of the target. On this shell its support forces
$$
 C=t^wM^{-1}=
 \begin{pmatrix}-t^wY&t^w A^{-1}\\t^w I_b&0\end{pmatrix}
 \in O^\times I_n^+U_n .
$$
Indeed $\det C$ is a unit and the rotation has determinant valuation one, so the scalar and rotation combine into a unit scalar since $\Phi^n=(t/\alpha)I_n$. In particular the **fixed** first column forces
$$
 -t^w x\equiv d_\tau e_1\bmod\mathfrak p O^r,\qquad d_\tau\in O^\times .
$$
The nonzero integral ensures this support is attained.

Now use (3) on that shell for every chosen vector. Write $C=d_\tau i u$ on the identical support, $i\in I_n^+$ and $u\in U_n$. Since the first column of $C$ equals $d_\tau i e_1$, one has
$$
 i_{n1}=\mathbf 1_{b=1}t^w/d_\tau .
$$
Thus at every supported point
$$
 W(M)=\omega(t^w/d_\tau)\lambda(u)^{-1}\lambda(i)^{-1}
 \psi\left(-\mathbf 1_{b=1}\alpha t^{w-1}/d_\tau\right).
$$
For the principal series and the depth-zero vector use $\alpha=0$. No Jacobian, additive sign from the small row or central sign $\omega_\tau(-1)^{n-1}$ in the functional equation changes between these comparisons. Dividing the two functional equations gives (1) and the stated correction by multiplicativity. Comparing the principal series for arbitrary tame unitary center $\eta$ with the one for trivial center proves (2), since the same $x$ works. Tame unit characters separate residues. Unramified shifts give the result for nonunitary twists, with the whole principal product shifted when twisting the large representation. Equivalently use the unramified exponent $nw$ on the left and $w$ on each small factor. Changes of the basic additive character are covered by the usual determinant law.

## 6. Consequence for the arithmetic matching

Suppose $V$ is an irreducible Weil representation matched to the large row in rank, Swan and determinant, and $T$ is an irreducible Weil test matching $\tau$ in rank, Swan, standard factor and the standard factor after twisting by $\omega$. If $V$ is tame, or if $nw>2r$ for a Swan-one $V$, [Deligne–Henniart, Theorem 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) applies to
$$
 V-(n-1)\mathbf 1-\det V
$$
against $T$. This virtual representation has dimension zero and trivial determinant. Its largest break is at most $1/n$ in the positive case, strictly smaller than half the test break $w/r$. The theorem gives the arithmetic counterpart of (1), with the conductor supplied by the larger break. Thus all these matrix comparisons follow using only two standard factors of the smaller entry. In particular $w\ge2$ suffices for every $r<n$. For $w=1$, $n=2r$ the strict inequality fails for a Swan-one $V$ and the [first-layer boundary calculation](Dyadic.md) is still needed in residue characteristic two. The matrix argument itself has no such strict-inequality requirement.

This closes comparisons against arbitrarily deep tests for these shallow larger rows once the small standard factors are supplied. It leaves the construction of genuinely higher-Swan large rows separate.
