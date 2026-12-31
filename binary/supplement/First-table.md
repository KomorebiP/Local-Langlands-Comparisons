# The complete first wild table over the binary Laurent series field

I verify $C_F(2,1)$ from [the finite criterion](Swan-bound.md) with $F=\mathbf F_2((t))$ and $\psi(x)=(-1)^{[t^{-1}]x}$. Each entry $(a,W)$ means $W\,2^{-a(s-1/2)}$. The columns are **all** normalized characters of Swan conductor at most one, namely $1$ and $\alpha$ with $\alpha(t)=1$ and $\alpha(1+tu)=(-1)^{\bar u}$. Both are trivial on $1+t^2O$. For these unequal ranks the Euler factors are one.

| Normalized rank-two entries on either side | $1$ | $\alpha$ |
|---|---|---|
| Tame $T$ | $(2,-1)$ | $(4,+1)$ |
| Wild $X_+$ | $(3,-1)$ | $(4,-1)$ |
| Wild $X_-$ | $(3,+1)$ | $(4,-1)$ |

The first column distinguishes the two wild entries. The second column has the exceptional sign from Research XVI. I use the quaternion calculation as an input, give the tame computations here and check exhaustion.

## 1. Tame Weil entry

Let $E/F$ be unramified quadratic with residue field $k_2=\mathbf F_4$. Let $\lambda$ be trivial on principal units, nontrivial on $k_2^\times$, and have $\lambda(t)=-1$. Put $T=\operatorname{Ind}_{W_E}^{W_F}\lambda$. The two choices are conjugate and the induction is irreducible. Its determinant is trivial since the sign of the permutation on a Frobenius lift cancels $\lambda(t)$. The unramified quadratic induction constant is one for this $\psi$, by applying induction to the trivial character.

For the trivial test the local root number is
$$
-\tfrac12\sum_{x\in k_2^\times}\bar\lambda^{-1}(x)(-1)^{\operatorname{Tr}(x)}=-1.
$$
Here $\bar\lambda$ denotes the residue character. The trace of $1$ is zero, and the other two nonzero elements have trace one and character values adding to $-1$. For the second test the character upstairs is $\lambda(\alpha\circ N_{E/F})$ of conductor two, and $\lambda(t)^2=1$. Writing a unit as $x(1+ty)$ gives
$$
\tfrac14\sum_{x\in k_2^\times}\bar\lambda^{-1}(x)
\sum_{y\in k_2}(-1)^{\operatorname{Tr}((1+x)y)}=1.
$$
Only $x=1$ survives. Unramified induction doubles the conductor exponent here, giving $2$ and $4$.

## 2. Tame matrix entry

Let $K=\mathrm{GL}_2(O)$. Inflate the sign character of $\mathrm{GL}_2(\mathbf F_2)\simeq S_3$ and extend it trivially on the center to $F^\times K$. Take its compact induction. The finite character is cuspidal since the nontrivial upper unipotent acts by $-1$. By the depth-zero type classification this gives a supercuspidal. Write $a(y)=\operatorname{diag}(y,1)$, $u(x)$ for upper unitriangular translation and $w$ for the swap matrix. The Whittaker function supported on $u(F)D F^\times K$ with $D=a(t^{-1})$ is
$$
W(u(x)D z k)=\psi(x)\operatorname{sgn}(\bar k).
$$
Indeed $D^{-1}u(x)D=u(tx)$, whose sign for $tx\in O$ agrees with $\psi(x)$. Use [the unequal-rank functional equation](Local-computation.md) with $\mathrm{vol}(O^\times)=1$. Write $z_s=s-1/2$.

For the first test $W(a(y))$ is one on $v(y)=-1$ and zero elsewhere. This follows from the last row and determinant, which fix the central valuation and then $v(y)$. For $W(w a(y^{-1}))$ the same method gives $v(y)=-1$, with $v(z)=1$. At $y=t^{-1}b$, $b$ a unit, the remaining compact matrix has reduction $w$, hence sign $-1$. Thus the two integrals are $2^{z_s}$ and $-2^{-z_s}$.

For the second test right translate by $u(t^{-1})$. On the original shell the factor $\psi(yt^{-1})$ equals $\alpha(y)$, so the first integral is again $2^{z_s}$. In the dual integral the bottom row of $w a(y^{-1})u(t^{-1})$ has minimum valuation $-v(y)-1$. Comparing determinants gives $v(y)=-3$. For $y=t^{-3}b$ one has
$$
w a(y^{-1})u(t^{-1})
=u(t^{-2}b)D\,t^2 I_2
\begin{pmatrix}1&0\\tb^{-1}&b^{-1}\end{pmatrix}.
$$
The compact sign is positive and $\psi(t^{-2}b)=\alpha(y)$, cancelling the test. Hence the dual integral is $2^{-3z_s}$. Division gives the first row in both columns. The central sign at $-1$ is trivial in this field.

## 3. The two wild entries

Use [Research XVI, Quaternion §§1–5](inputs/Quaternion.md) and its [source group in XIV §2](source/Counterexample.md). The two Weil extensions $X_{0,\kappa}$ with $\kappa=\pm1$ have determinant the unramified quadratic character $\eta$ and Swan conductor one. Their explicit matrix inputs are compact inductions from the Iwahori normalizer with character on the rotation matrix $\left(\begin{smallmatrix}0&1\\t&0\end{smallmatrix}\right)$ equal to $\kappa i$, center $\eta$ and the affine generic character of Quaternion §4. The calculations there on **each** side give $(3,-\kappa i)$ and $(4,-W(\alpha)^2)$. Tate's two-term sum on $1,1+t$ gives $W(\alpha)=(1+1)/2=1$.

Twist both constructions by the unramified character with value $i$ on $t$. This normalizes the determinant and center to one. The factors pick up $i^3$ and $i^4$ respectively. Thus the normalized rows have $(3,-\kappa)$ and $(4,-1)$. This sign uses the choice of $\kappa$ in Quaternion §1. Choosing the other square root of $-1$ interchanges the two rows.

## 4. Exhaustion

The normalized depth-zero matrix list has one entry. The other two irreducibles of $S_3$ have a nonzero vector fixed by the upper unipotent, and the value on the scalar $t$ is prescribed. I use the [level-zero classification in Bushnell's account of simple types](https://maths.dur.ac.uk/events/Meetings/LMS/2011/GRAF11/papers/bushnell.pdf#page=10). For Swan one, [Bushnell–Henniart §§2.1–2.2, Proposition and final Remark](https://arxiv.org/pdf/1302.4304#page=5) show that the center is tame and precisely $n(q-1)$ supercuspidals have any specified tame center. Here the normalized tame center can only be trivial and $n(q-1)=2$. This uses the matrix classification before §2.3.

[Henniart's numerical theorem](https://www.numdam.org/article/ASENS_1988_4_21_4_497_0.pdf#page=3) gives the same **total normalized** counts on the Weil side by the orbit argument of [Swan bound §2](Swan-bound.md). The two wild choices are distinct already by their first epsilon values. Hence the displayed entries exhaust both lists. The rank-one list is identified by reciprocity, completing the finite comparison.

This verifies one entire rectangle, using prior written proofs for the quaternion entries and an external counting theorem. There is no rank-two against rank-two comparison in its definition. It does not prove the universal assertion for arbitrary rectangles.
