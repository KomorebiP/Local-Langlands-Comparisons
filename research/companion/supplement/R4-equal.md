# Eight pair comparisons at rank four over a binary residue field

Research proof for review · 30 December 2026

Let $F$ be a nonarchimedean local field with residue field $\mathbf F_2$, $t$ a uniformizer, $\psi$ trivial on $tO$ and nontrivial on $O$. Use the labels and local inputs of [Standard §2](Standard.md), [Second-layer](Second-layer.md) and [Dyadic](Dyadic.md). Normalize the centers or determinants to be one on $t$. For the four rank-four torsion-two Swan-two rows $R$ the data upstairs are a Frobenius orbit of $(a,\xi)$ over $\mathbf F_4$, with $a\ne0$, and the scalar $b$ satisfying $b^2=\xi(a)$ and $W(R)=b^{-1}$. Here $W$ denotes the epsilon value at $1/2$. Let $T$ be the tame rank-two row and $D$ either centered rank-two Swan-one row.

**Claim.** The arithmetic and matrix central pair values agree as follows. The number in parentheses is the pair Swan, hence the exponent in this additive convention. The ordinary conductor adds eight.

| Larger row | $T$ | $D$ |
|---|---|---|
| $a\notin\mathbf F_2$ (three orbits) | $\xi(a)^{-1}$ (4) | $\xi(a)$ (4) |
| $a=1$ (one orbit) | $1$ (4) | $-b^{-1}$ (2) |

This addresses eight of the comparisons in [Standard §4](Standard.md). Centered lift choices are retained in the formulas. The two rank-two Swan-one lifts have the same pair values since both exponents are even. The Euler factors are one.

## 1. Arithmetic values

Against $T$ apply [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) to the virtual tame factor $T-2$ against $R$. Its determinant is trivial, giving $W(R)^2$.

Write $E/F$ for the unramified quadratic extension. Work over $E$ with $\psi_E=\psi\circ\operatorname{Tr}_{E/F}$. Write $D_c$ for a determinant-one rank-two Swan-one parameter upstairs with tame twisting element $s_{D_c}=t/[c]$ for $c\in\mathbf F_4^\times$. The other determinant-one choice differs by the unramified quadratic character. Take $D_1=D|_{W_E}$ as in [Standard §2](Standard.md). Write
$$
 R=\operatorname{Ind}_{E/F} A,\qquad A=D_a\otimes\tau\nu,
$$
with $\tau(t)=1$, $\tau$ tame and $\tau^2|_{O_E^\times}=\xi$, and $\nu$ unramified with $\nu(t)^2=1$. This follows from the rank-two labels and $\det A(t)=1$. For $R\otimes D$ the induction constant has fourth power one, so the computation is that of $A\otimes D_1$ upstairs.

For any $c,d$ the tensor $Q_{c,d}=D_c\otimes D_d$ has root one. Both factors are symplectic. The invariant orthogonal form on the tensor is real on a compact model and the action lifts to the spin group through the simply connected $\mathrm{SL}_2\times\mathrm{SL}_2$. Apply [Deligne (1.4)–(1.5)](https://publications.ias.edu/sites/default/files/Number26.pdf#page=3) to $Q_{c,d}-4\mathbf1$. This works in both characteristics.

For $c\ne d$, $Q_{c,d}$ is purely wild of break $1/2$ by the last-character calculation of [Second-layer §1](Second-layer.md). Its tame twisting element satisfies
$$
 s_{Q_{c,d}}=s_{D_c}s_{D_d}\pmod{1+\mathfrak p_E}.
$$
To see this first use $\mathbf F_4((t))$ with the constant-coefficient trace character. The twisting element of a wild representation is unchanged by an unramified twist, by the shift formula. The distinct nonidentity elements $c,d$ form a Frobenius orbit, so the coefficient automorphism squaring constants preserves this tensor up to unramified twist and exchange of factors. Its twisting element has valuation two and leading unit fixed by squaring, hence is $t^2$ modulo principal units. This equals the indicated product since $cd=1$. Scaling $t$ by elements of $\mathbf F_4^\times$ preserves the additive character and transports this pair to every unordered distinct pair. The identity is intrinsic in the three tame twisting elements. It therefore transfers in mixed characteristic by the length-one comparison of [Dyadic §4](Dyadic.md), which identifies all three elements in a common uniformizer convention by testing tame lines. The breaks of the two rows, tensor and tame twists are all below one.

Consequently for $a\ne1$ the root after twisting $Q_{a,1}$ by $\tau\nu$ is
$$
 (\tau\nu)(t^2/[a])=\tau(a)^{-1}=\xi(a),
$$
since $\tau$ has order dividing three.

For $a=1$ take $D_a=D_1$. Then $Q_{1,1}=\mathbf1\oplus S$ with $S$ purely wild of break $1/3$, Swan one and root one. Indeed the projective image and the irreducibility on the group at $1/3$ give this by [Second-layer §1](Second-layer.md). The element $s_S$ is $t$ modulo principal units. In equal characteristic this follows by coefficient Frobenius as above, since $D_1$ is preserved up to unramified quadratic twist. More intrinsically $s_S=s_{D_1}$, so the same equality transfers by the argument above using $\operatorname{End}(D_1)-\mathbf1$ for $S$. The nontrivial cubic $\tau$ has $W_E(\tau)=1$ by the three-term residue Gauss sum and $\tau(t)=1$. Thus $W_E(Q_{1,1}\tau)=1$ and $W_E(Q_{1,1}\tau\nu)=\nu(t)$, since the exponent is one.

To determine this scalar let $\eta$ be the unramified quadratic line of $F$. Induction gives $W_E(D_1)=W_F(D)W_F(D\eta)=-1$ because the induction constant is squared, $W_F(D)^2=1$, and the standard exponent is one. Hence $b^{-1}=W_E(A)=-\nu(t)$ by $s_{D_1}=t$, proving the second row of the table.

## 2. Compact model in an interleaved basis

Use the two size-two blocks of [Standard §2.1](Standard.md) and interleave their coordinates in the order $x_1,y_1,x_2,y_2$. Thus the new paired subspaces are $(x_i,y_i)$. Put
$$
 \Phi=\begin{pmatrix}0&1\\t&0\end{pmatrix},\qquad
 \mathfrak r=\begin{pmatrix}tO&O\\tO&tO\end{pmatrix},\qquad I=1+\mathfrak r.
$$
For $a\ne1$ let $C$ be the multiplication matrix of $[a]$ in an integral basis of $O_E$ with $\bar C_{21}=1$ and $\bar C_{11}=\epsilon$ for $\epsilon=0$ or $1$. In residue coordinates use the basis $1,a-\epsilon$. Then
$$
 \bar C=\begin{pmatrix}\epsilon&1\\1&1-\epsilon\end{pmatrix}.
$$
Take $\epsilon=1$ against $D$ and $\epsilon=0$ against $T$. For $a=1$ take $C=I_2$.

In the interleaved basis the compact subgroup $J_0$ consists of matrices with two-by-two blocks
$$
 H_{ij}\in p_{ij}I_2+\mathfrak r,\qquad
 P=(p_{ij})\in
 \begin{cases}
 \mathbf F_4^\times\text{ in its multiplication representation}& a\ne1,\\
 \mathrm{GL}_2(\mathbf F_2)&a=1 .
 \end{cases}
$$
For the residue scalar in this membership use any integral lift. On the simultaneous lifts of $P$ the inducing character is $\xi(P)$ in the first case and the sign of the permutation of the three nonzero vectors in the second. On $1+X$ with blocks in $\mathfrak r$ it is
$$
 \vartheta(1+X)=
 \psi\left(\sum_i (X_{ii})_{12}
       +t^{-1}\sum_{i,j} C_{ji}(X_{ij})_{21}\right).
$$
These formulas follow by interleaving the simple character $\psi(\operatorname{tr}\beta X)$. Set $J=\langle\beta\rangle J_0$, with $\vartheta(\beta)=b$. For the scalar case $\beta=\operatorname{diag}(\Phi^{-1},\Phi^{-1})$ in these coordinates.

Put $Q=t^{-1}I_2$ for $a\ne1$ and $Q=\Phi^{-1}$ otherwise, and put $L=\operatorname{diag}(I_2,Q)$. Use the Whittaker function
$$
 W_4(uL^{-1}H L)=\psi\left(\sum_{i=1}^3 u_{i,i+1}\right)\vartheta(H),
 \quad u\in U_4,\ H\in J,
$$
zero off this support, with $U_j$ upper unitriangular. To verify the intersection condition, an element in $L U_4 L^{-1}\cap J$ has determinant one, hence is in $J_0$, with $H_{21}=0$. The residue $P$ is upper unitriangular, hence identity for the nonscalar case, and possibly a transvection in the scalar case. For $a\ne1$ the upper triangular diagonal blocks give the two ordinary upper characters, and the middle character is $\psi((H_{12})_{21}/t)$ by $\bar C_{21}=1$. For $a=1$ the second diagonal block in $L U_4 L^{-1}$ is lower unitriangular with lower entry $t$ times the original upper entry, giving exactly its upper character after division by $t$. The middle entry of $L^{-1}HL$ is $(H_{12}Q)_{21}=(H_{12})_{22}$, giving the sign of the finite transvection. In the latter case multiplying by the inverse finite upper lift leaves both diagonal blocks unchanged. These are all terms. Thus compact induction gives the indicated function.

## 3. Matrix integral and denominator

Use [Jacquet–Liu Theorem 2.3](https://arxiv.org/pdf/1601.03656v3#page=7) with $j=0$ in the form of [Wild-route §3](Wild-route.md). Use the inverse character on the smaller function $W_2$. Its support is $U_2\langle\Phi\rangle I$ for $D$ and $U_2 F^\times\mathrm{GL}_2(O)$ for $T$. On $k\in I$ the respective values are
$$
 \psi(-k_{12}-k_{21}/t),\qquad \psi(-k_{12}),
$$
by the simple character and the finite sign. These formulas hold in mixed characteristic because the arguments are integral. The smaller center and the functional-equation sign are trivial.

Translate the larger function on the right by $1+\lambda E_{13}$, taking $\lambda=0$ except in the scalar case against $T$, where $\lambda=t^{-1}$. The denominator uses $\operatorname{diag}(g,I_2)$ and this translation contributes $\psi(\lambda g_{21})$ by left equivariance. I claim the large support on this block diagonal is exactly $g\in U_2 I$.

Indeed left adjustments in the interleaved coordinates have form
$$
 \begin{pmatrix}u&Z\\0&Qu'Q^{-1}\end{pmatrix},\qquad
 u,u'\in U_2,\quad Z\in M_2(F).
$$
If adjusted into $\beta^{-\ell}J_0$, the lower-left block vanishes and the lower-right block has determinant one. For a matrix in $\beta^{-\ell}J_0$ with lower-left block zero the lower-right determinant has valuation $\ell$. Here is a verification. Before interleaving, $\beta^{-2i}$ is $t^i$ times simultaneous multiplication by $C^{-i}$. The two residue diagonal blocks of the resulting matrix after removing $t^i$ are both $\bar C^{-i}P$. For $\ell=2i+1$ one further left multiplication by $\beta^{-1}$ gives upper-right residue $\bar C^{-i}P$ and lower-left residue after dividing by $t$ equal to $\bar C^{-i-1}P$, with the diagonal blocks divisible by $t$. In either parity vanishing of the interleaved lower-left block forces both leading residue matrices upper triangular and therefore with nonzero bottom-right entries. The asserted valuation follows by taking the determinant of the last interleaved block. This gives $\ell=0$, hence $ug\in I$. Conversely the support contains all such representatives by the explicit compact model.

On representatives $g=k\in I$ the large value before the shear is $\psi(k_{12}+C_{11}k_{21}/t)$. The smaller term and the shear therefore cancel the large phase in every case, including $C=I_2$ against $T$, since the last remaining argument there is $2k_{21}/t\in tO$. Thus the denominator is a nonzero positive constant.

The dual integral uses $W_4(M) W_2(A)$ with
$$
 M=\begin{pmatrix}0&I_2\\ A&AY\end{pmatrix},\qquad
 Y=(\lambda e_1,\ y)
$$
and $y\in F^2$ free. Changing $A$ by left upper unipotents cancels exactly on the two Whittaker factors. The pair exponent in the conductor-$\mathfrak p$ convention is the shell $v_F(\det A)$ by the functional equation. Use the exponents in the table from [Second-layer](Second-layer.md). On the required shell I now check a constant phase on a nonempty open domain. All measure and determinant factors are positive. By unitarity and the functional equation the central gamma factor has magnitude one, so the phase determines it.

## 4. The two cases with nonscalar $C$

Here $\lambda=0$, $Q=t^{-1}I_2$ and $A=t^2 k$ with $k\in I$ against $D$ or $k\in\mathrm{GL}_2(O)$ against $T$, modulo upper unipotents. Divide $L M L^{-1}$ by the central $t$ to get
$$
 X=\begin{pmatrix}0&I_2\\ k&kY'\end{pmatrix},\qquad Y'=tY .
$$
The determinant now has valuation zero, so we must adjust $X$ into $J_0$. The lower-left block after adjustment is $u' k$ of determinant a unit, forcing $p_{21}=1$ and $u'k\in I$. Then $u'$ is integral and $k\in I$. The lower-right block forces $Y'\in p_{22}I_2+\mathfrak r$ since $I$ preserves this coset. The first column of $Y'$ is zero, forcing $p_{22}=0$. The only possible residue multiplication matrix is
$$
 P=\begin{pmatrix}1&1\\1&0\end{pmatrix},
$$
which represents $a$ against $D$ and $a^{-1}$ against $T$. Conversely $k\in I$ and $Y'\in\mathfrak r$ suffice. Adding the lower block row to the upper block row costs no middle Whittaker phase since the adjustment has off-diagonal block $I_2$ and $Q$ is scalar. It gives
$$
 \begin{pmatrix} k&I_2+kY'\\ k&kY'\end{pmatrix}
 =\begin{pmatrix}I_2&I_2\\I_2&0\end{pmatrix}
 \begin{pmatrix}k&kY'\\0&I_2\end{pmatrix}.
$$
The displayed lift of $P$ can replace the multiplication lift since their quotient is a simultaneous diagonal copy of a matrix congruent to the identity, invisible to $\vartheta$. The upper-right block $kY'$ contributes zero by its vanishing first column. Thus the phase is
$$
 \xi(P)\psi(k_{12}+C_{11}k_{21}/t)\,W_2(k)=\xi(P).
$$
The conditions hold on open sets including $k=I_2$, $y=0$.

## 5. Scalar $C$ against $D$

Now $\lambda=0$, $Q=\Phi^{-1}$ and $A=tk$, $k\in I$. We have
$$
 L M L^{-1}=\operatorname{diag}(\Phi,\Phi)
 \begin{pmatrix}0&I_2\\ k&kY'\end{pmatrix},\qquad Y'=Y\Phi .
$$
The diagonal factor is $\beta^{-1}$. After removing this factor on the left, the lower adjusting unipotent is $\Phi^{-1}Qu'Q^{-1}\Phi=u'$ since $\Phi^2=tI_2$. Thus again $p_{21}=1$ and $Y'\in p_{22}I_2+\mathfrak r$. This time the second column of $Y'$ vanishes, so $p_{22}=0$. Conversely for $Y'\in\mathfrak r$ the displayed second matrix is already in $J_0$. It is the simultaneous block swap times $\left(\begin{smallmatrix} k&kY'\\0&I_2\end{smallmatrix}\right)$. The swap is odd in $\mathrm{GL}_2(\mathbf F_2)$, while $kY'$ costs no character since $C$ is scalar. Multiplying by $W_2(k)$ cancels the first block character, leaving $-b^{-1}$. Again the support contains an open neighborhood of $k=I_2$, $y=0$.

## 6. Scalar $C$ against $T$

Take $\lambda=t^{-1}$, $Q=\Phi^{-1}$ and $A=t^2 k$ with $k\in\mathrm{GL}_2(O)$. Divide out the central $t$ to obtain
$$
 X=\begin{pmatrix}0&\Phi/t\\ \Phi k&\Phi kY'\end{pmatrix},\qquad
 Y'=Y\Phi=\begin{pmatrix}r_1&t^{-1}\\r_2&0\end{pmatrix},\qquad r=ty .
$$
The adjusted lower-left block $\Phi u'k$ has determinant of valuation one, so must have $p_{21}=0$. It must belong to $\mathfrak r=\Phi\mathfrak A_2$ for the Iwahori order $\mathfrak A_2$. Thus $u'k\in I$ and $k\in I$. The lower-right block is in $I$ since $p_{22}=1$, and that condition is unchanged if $u'$ is removed because $\Phi$ normalizes $I$. Write $k=\left(\begin{smallmatrix}d&f\\ c&e\end{smallmatrix}\right)$. The block is
$$
 \Phi k Y'=
 \begin{pmatrix}
 c r_1+e r_2&c/t\\
 t(d r_1+f r_2)& d
 \end{pmatrix}.
$$
The condition is precisely $r_1\in O$ and $r_2\in O^\times$, by invertibility of $k$ and reduction modulo $t$.

To see sufficiency set
$$
 B=\begin{pmatrix}1&-r_1/r_2\\0&1\end{pmatrix},\qquad
 Z=B k^{-1}\Phi^{-1}.
$$
Add $Z$ times the bottom block row to the top. The new upper-left block is $B$ and the upper-right block is $\Phi/t+B Y'$. Its diagonal is zero and the two off-diagonal entries are $2/t$ and $1+r_2$, respectively in $O$ and $tO$. Thus the resulting matrix $H$ is in $J_0$ with residue $P=I_2$. This works also in mixed characteristic. The support is open and nonempty, for example at $k=I_2$ and $r=(0,1)^t$.

The left adjustment contributes the additive argument $(ZQ)_{21}=(B k^{-1})_{21}/t$, reducing to $\overline{c/t}$. The value $\vartheta(H)$ reads the sum of the two block characters on $B$ and $\Phi k Y'$, with argument
$$
 -r_1/r_2+c/t+d r_1+f r_2\equiv c/t+f\pmod{tO}.
$$
Removing the adjustment therefore leaves $\psi(f)$, cancelling the small value $W_2(k)$. This proves the last entry and the table.

## 7. Scope

The argument uses the previously constructed type, the pair conductor and arithmetic labels in the cited workspace notes, the local functional equation and local-constant theorems. It does not require matching higher-rank partners in advance. It treats the binary residue case. The finite sign character in the scalar calculation and the set of residue matrices in the nonscalar calculation use that restriction essentially.
