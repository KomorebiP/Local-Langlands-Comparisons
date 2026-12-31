# Two equal-level matrix calculations at rank eight and above

Research argument for review · 30 December 2026

Let $F$ have residue field $\mathbf F_2$, $t$ a uniformizer and $\psi$ of conductor ideal $tO$. For $m=2^j\ge2$ let $B$ be any rank-$2m$ torsion-two entry of Swan two in [Standard §2.1](Standard.md). Its parameters are $(a,\xi)$ over $\mathbf F_4$, up to Frobenius, and the scalar $b$ on $\beta$, with $b^m=\xi(a)$. Use normalized centers at $t$. Let $D_m$ be the rank-$m$ Swan-one entry with rotation value one. Then the **matrix** central factors are

| Row | Pair Swan | $W(B\times D_m)$ |
|---|---:|---|
| $a=1$ | $2m-2$ | $-b^{-(m-1)}$ |
| $a\notin\mathbf F_2$ | $2m$ | $\xi(a)$ |

For $m=4$ the ordinary conductors are $38$ and $40$, respectively. A rotation value $z$ for the small entry multiplies the answers by $z$ to the indicated pair Swan. The pair conductors used below are those of [Second-layer §§1–2](Second-layer.md). This is a direct extension of [the rank-four argument §§2–5](R4-equal.md).

## 1. Vectors

Collect first the first coordinates of all $m$ blocks, then their second coordinates. Write $\Phi$ for the $m$-by-$m$ rotation with superdiagonal ones and bottom left $t$, $\mathfrak r$ for strictly upper triangular reduction in $M_m(O)$ and $I=1+\mathfrak r$. For $a=1$ take $C=I_2$. Otherwise use an integral basis of the unramified quadratic extension in which multiplication by $[a]$ reduces to
$$
 \bar C=\begin{pmatrix}1&1\\1&0\end{pmatrix}
$$
(the residue basis $1,a-1$ works). In the collected coordinates the compact group $J_0$ has $m$-by-$m$ blocks $H_{ij}\in p_{ij}I_m+\mathfrak r$, where $P=(p_{ij})$ belongs to $\mathrm{GL}_2(\mathbf F_2)$ in the scalar case and to the multiplication subgroup $\mathbf F_4^\times$ otherwise. The character $\vartheta$ on simultaneous lifts of $P$ is the permutation sign on the three nonzero vectors in the scalar case and $\xi(P)$ otherwise. On $1+X$ with $X_{ij}\in\mathfrak r$ it reads
$$
 \psi\left(\sum_{i=1}^2\sum_{h=1}^{m-1}(X_{ii})_{h,h+1}
      +t^{-1}\sum_{i,j} C_{ji}(X_{ij})_{m1}\right)
$$
by the trace formula. Put $J=\langle\beta\rangle J_0$. In the scalar case $\beta=\operatorname{diag}(\Phi^{-1},\Phi^{-1})$.

Take $L=\operatorname{diag}(I_m,Q)$ with $Q=\Phi/t=\Phi^{1-m}$ in the scalar case and $Q=t^{-1}I_m$ otherwise. Use the Whittaker function supported on $U_{2m}L^{-1}JL$ with value $\psi_U(u)\vartheta(H)$ at $uL^{-1}HL$, where $U$ denotes upper unitriangular matrices and $\psi_U$ reads adjacent upper entries. To check the intersection, $H\in L U_{2m}L^{-1}\cap J$ has determinant one and hence lies in $J_0$, with lower-left block zero. The residue $P$ is upper unitriangular. In the nonscalar case it is identity and the middle root reads $(H_{12})_{m1}/t$, as required by $\bar C_{21}=1$. In the scalar case the middle root reads $(H_{12})_{mm}$ because $Qe_1=e_m$. This is precisely the finite sign. Removing the finite upper lift does not alter the diagonal blocks. The character on each diagonal block in that case is
$$
 \lambda(k)=\psi\left(\sum_{h<m} k_{h,h+1}+k_{m1}/t\right)\qquad (k\in I).
$$
The rotation normalizes $I$ and preserves $\lambda$ by cycling the terms, so conjugation of the second diagonal block by $Q$ gives the required character. Thus the function is well defined. Use the inverse Whittaker character on $D_m$, with value $\lambda(k)^{-1}$ on $I$ and value one on all powers of $\Phi$.

## 2. The direct integral

Use [Jacquet–Liu, Theorem 2.3](https://arxiv.org/pdf/1601.03656v3#page=7) with $j=0$, without translation. The large vector on $\operatorname{diag}(g,I_m)$ forces $g\in U_m I$. Here is the support check for general $m$. An adjustment by a conjugated upper unipotent has block form
$$
 \begin{pmatrix}u&Z\\0&Q u' Q^{-1}\end{pmatrix},\qquad u,u'\in U_m .
$$
The lower-left block remains zero and the lower-right block has determinant one. For an element of $\beta^{-\ell}J_0$ whose lower-left block is zero, the determinant of the lower-right block has valuation $\ell$. Indeed write $\ell=mv+s$, $0\le s<m$. In the original size-two block order, remove $t^v$. The block rows of the product are the last $m-s$ rows of a $J_0$ element multiplied by $C^{-v}$ followed by its first $s$ rows multiplied by $tC^{-v-1}$. Divide these latter rows by $t$ and restore the original row order. The result is block upper triangular modulo $t$, with invertible diagonal reductions $\bar C^{-v}P$ or $\bar C^{-v-1}P$. Vanishing of the collected lower-left block makes these diagonal reductions upper triangular. Their bottom-right entries are units. Hence the collected lower-right determinant after row normalization is a unit, proving the valuation assertion. This forces $\ell=0$. Then $ug\in I$, as claimed.

Conversely representatives $g=k\in I$ occur and the value is $\lambda(k)$ since $\bar C_{11}=1$. Thus the two characters cancel and the denominator is a nonzero positive constant.

## 3. The dual integral

In the original Whittaker functions the arguments are
$$
 M=\begin{pmatrix}0&I_m\\A&AY\end{pmatrix},\qquad A,\qquad Ye_1=0,
$$
with the other columns free. Work on the shell $v(\det A)$ equal to the pair Swan. The small support and cancellation of the two upper characters allow representatives $A=\Phi^{v(\det A)}k$, $k\in I$. The functional-equation central sign is one.

**Nonscalar case.** Here $A=t^2k$, and
$$
 t^{-1}LML^{-1}=\begin{pmatrix}0&I_m\\ k&kY'\end{pmatrix},\qquad Y'=tY .
$$
Removing the center costs nothing. The last matrix has determinant a unit, so an upper adjustment must land in $J_0$. Its lower-left block has determinant a unit and therefore belongs to $I$. Consequently $Y'\in p_{22} I_m+\mathfrak r$. Since $Y'e_1=0$, one has $p_{22}=0$. The only possible multiplication matrix $P$ is $\bar C$. Conversely when $Y'\in\mathfrak r$, adding the lower block row to the upper one costs no middle character since $Q$ is scalar and $m>1$. It gives
$$
 \begin{pmatrix}I_m&I_m\\I_m&0\end{pmatrix}
 \begin{pmatrix}k&kY'\\0&I_m\end{pmatrix}.
$$
The first matrix is the simultaneous lift of $P$. The second gives $\lambda(k)$ since $kY'$ has zero first column. After the small character cancels, the phase is $\xi(a)$.

**Scalar case.** Here $A=\Phi^{2m-2}k$ and
$$
 LML^{-1}=\beta^{-(m-1)}
 \begin{pmatrix}0&I_m\\ k&kY'\end{pmatrix},\qquad Y'=Y\Phi^{m-1}.
$$
Moving the prefactor past the adjustment changes the lower diagonal adjusting block to $Q^2u'Q^{-2}$. Its determinant is one, which is all that is needed. Again the adjusted lower-left block belongs to $I$, so $Y'\in p_{22}I_m+\mathfrak r$. Now $Y'e_m=0$, forcing $p_{22}=0$. Conversely for $Y'\in\mathfrak r$ the second matrix is already in $J_0$, the block swap times $\left(\begin{smallmatrix}k&kY'\\0&I_m\end{smallmatrix}\right)$. The swap is odd in $\mathrm{GL}_2(\mathbf F_2)$. The upper-right block contributes no character since $C$ is scalar. After cancelling $\lambda(k)$ this leaves exactly $-b^{-(m-1)}$.

Both domains contain an open neighborhood of $k=I_m$, $Y=0$ in the indicated integration variables. The phase is constant on each nonzero support. All remaining measure and determinant weights are positive at the central point, and unitarity makes the central gamma values of modulus one. Since the Euler factors are trivial, this proves the table.
