# An unramified quartic digit with quadratic interior

We treat the 675 inertial rows
\[
 X=\operatorname{Ind}_{K/F}(\xi_d R),\qquad K=F_4,\quad
 k=k_K=\mathbf F_{16},\qquad \dim R=2,\quad \operatorname{Sw}_K R=1
\]
over the binary ground field, where \(d\in k\) has exact degree four. We give an extended type over \(F\) and compute the comparison with every test through rank four having the same leading digit orbit. We assume the smaller correspondences of [S8-equal §§1–2](S8-equal.md). The type and the real form in §§1–2 below are independent of the integral in §§3–4.

Use the prime \(t\), conductor-one character \(\psi_F\) and trace character \(\psi_K\) of [S8-outer](S8-outer.md). Write \(\epsilon_k\) for the absolute trace sign and \([x]\) for a residue lift by roots of unity. Take
\[
 \beta=[d]/t,\qquad
 \xi_d(1+tu)=\psi_K([d]u),\qquad \xi_d(t)=\xi_d([x])=1
 \quad(x\ne0).
\]
This is a quadratic character. Put \(\delta=\det R\), which is tame since its break is at most \(1/2\) and integral. We start with unitary data and restore unramified twists at the end.

## 1. The field and simple character

For the parameter of the smaller split partner of \(R\) we use
\[
 z=\overline{t\det_K S}\in k^\times,\qquad s=[z]/t,\qquad
 S=\begin{pmatrix}0&s\\1&t\end{pmatrix},\qquad
 S^2=tS+s.
\]
Here \(z\) can first be read from the partner in any of its quadratic powers bases, or from [S8-equal (1)](S8-equal.md). The trace \(t\) makes \(L=K[S]\) separable even in equal characteristic. It is a totally ramified quadratic field by the slope of the polynomial. Its basis \(1,S\) has weights \(0,-1/2\) in ground units.

To see the freedom in this choice, the original companion has trace integral and determinant of valuation \(-1\). Its difference from the displayed companion has degree at least zero by the weights and the definition of \(z\). On one plus the radical of the period-two order over \(K\), the two trace characters agree. The two field primes \(tS\) and its original counterpart differ multiplicatively by an element of this group. Together with residue roots and the radical group each generates the same extended group. Thus we use the original inducing character in these coordinates. For its restriction \(\ell\) to \(L^\times\),
\[
 \ell|_{K^\times}=\delta,\qquad
 \ell|_{U_L^1}=1,\qquad
 \ell(S)^2=\delta(s),\qquad
 W_K(R\tau)=\ell(S)^{-1}\tau(-s)^{-1}                   \tag{1}
\]
for any tame line \(\tau\) over \(K\). Indeed a principal increment is \(tx+ty S\) with \(x,y\in\mathfrak o_K\), and its product with \(S\) has trace in \(t\mathfrak o_K\). Also \(S^2/s=1+(t/s)S\) is principal. The last identity is the odd-index standard factor as in [S6-standard §1](../supplement/S6-standard.md) on the minimal quadratic type, with \(\psi_K(\operatorname{tr}_K S)=1\), and a determinant twist. In particular \(\ell(S)\) is specified by the smaller standard factor.

On the eight-dimensional ground space \(L\) take
\[
 A=\beta+S .
\]
Then \(F[A]=L\), since the residue of \(tA\) recovers \([d]\) by Hensel lifting and then \(S=A-\beta\). Write \(\mathfrak A,\mathfrak P\) for the period-two order and radical on this space, so \(\mathfrak P^i\) has minimum shift \(i/2\). Write \(\mathfrak P_K=\mathfrak P\cap\operatorname{End}_K L\). The strict and weak groups and the simple character are
\[
 \begin{split}
 H^1&=(1+\mathfrak P_K)(1+\mathfrak P^2),\qquad J^1=1+\mathfrak P,\\
 \theta(1+V)&=\psi_F(\operatorname{tr}_F A V)
                          &&(V\in\mathfrak P^2),\\
 \theta(1+V)&=\xi_d(\det_K(1+V))\psi_K(\operatorname{tr}_K S V)
                          &&(V\in\mathfrak P_K).
 \end{split}                                                     \tag{2}
\]

For clarity, the approximation \(\beta\) is minimal unramified of critical depth one. Its strict recursion keeps the \(K\)-linear radical and all shifts \(>1/2\), with determinant character \(\xi_d\) on the former. Its weak recursion keeps all shifts \(\ge1/2\). The change \(S\) has critical depth \(1/2\) over \(K\), since its leading action generates the graded quadratic extension. Over \(F\), commutation past the leading degree of \(\beta\) first forces \(K\)-linearity on grades. The \(K\)-linear projection of the commutator with \(\beta\) vanishes, by the decomposition into Frobenius-semilinear maps. Thus at the next grade commutation past \(-1/2\) forces commutation with the leading \(S\) and hence graded \(L\)-linearity. A projection onto the first \(K\)-coordinate attains the bound. This gives critical depth \(1/2\) for \(A\). Its strict and weak recursion at half that depth makes no further change to the positive groups. The proper step multiplies the preceding character by the trace term of \(S\), giving (2) by [Ueda R §§6.1–6.3, 7.1](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=35). On the intersection of the two displayed domains the determinant terms of order two are invisible. In particular
\[
                  \theta|_{U_L^1}=\ell\,(\xi_d\circ N_{L/K}).
\]

## 2. Two fixed lines and the field action

Take the Heisenberg representation \(\eta\) of \(J^1\) above \(\theta\). For \(V\in\mathfrak P\) put
\[
 M(V)=\psi_F(-\operatorname{tr}_F A V)\eta(1+V).
\]
It depends only on the grade modulo \(\mathfrak P^2\), since products in \(\mathfrak P^3\) have trivial trace phase against \(A\). The same computation gives
\[
             M(V)M(W)=\psi_F(\operatorname{tr}_F A V W) M(V+W).
\]
In the basis \(1,S\) the two slots on this grade are
\[
 U(b)=\begin{pmatrix}0&b\\0&0\end{pmatrix},\qquad
 D(c)=\begin{pmatrix}0&0\\tc&0\end{pmatrix},
 \qquad b,c\in\operatorname{End}_{\mathbf F_2}(k),
\]
with any integral lifts in the matrices. Each slot acts additively under \(M\), trivially for multiplication maps by (2) and the unipotent determinant. Their commutator is
\[
 (-1)^{\operatorname{tr}_{\mathbf F_2}((db-bd)c)}.
\]
Here the trace is the matrix trace on endomorphisms of \(k\). This pairs opposite copies of \(\operatorname{End}_{\mathbf F_2}(k)/k\) perfectly, by regularity of \(d\). Each copy has dimension twelve over \(\mathbf F_2\).

Consequently \(\dim\eta=2^{12}\), and each slot has a unique fixed line for its normalized operators. Choose unit vectors \(e_+,e_-\) on the upper and lower fixed lines with positive inner product. In fact its modulus is \(2^{-6}\), since the lower orbit of an upper fixed unit vector is an orthonormal basis permuted regularly by the lower group. Conjugation by \(K^\times\) preserves both slots and conjugation by \(S\) exchanges them on the grade. These statements are exact on \(M\) because the normalizing trace is invariant under field conjugation. Principal field units act by scalars in \(\eta\).

For \(a\in L^\times\), choose the unitary intertwiner \(I(a)\) of the conjugation action on \(\eta\) fixing both vectors at even half-step index \(2v(a)\) and swapping them at odd index. Such intertwiners exist since \(\theta\) is preserved, and the positive inner product ensures that fixing the phase of one vector fixes the other. They form a representation by uniqueness and are trivial on principal units. In particular \(I(S)^2=I(s)\) since \(S^2/s\) is principal.

Define the character \(\alpha\) of \(L^\times\) by
\[
 \boxed{\quad\alpha|_{K^\times}=\delta,\qquad
 \alpha|_{U_L^1}=\ell\,(\xi_d\circ N_{L/K}),\qquad
 \alpha(S)=-\ell(S)\xi_d(-s).\quad}                            \tag{3}
\]
The restrictions agree since \(\xi_d^2=1\), while \(S^2/s\) has norm one. Thus \(\alpha(S)^2=\delta(s)\) gives exactly the required relation. With these lifts \(\xi_d(-s)=\xi_d(-1)\), which can be negative in mixed characteristic. We retain it through the factor calculation. Use
\[
 \Lambda(a j)=\alpha(a)I(a)\eta(j),\qquad
 \Pi_X=\mathrm{c\!-\!Ind}_{L^\times J^1}^{\mathrm{GL}_8(F)}\Lambda .
\]
This is well defined on the intersection \(U_L^1\) by (2). It is the full-line extended type, with scalar central character \(\delta|_{F^\times}=\det X\) by transfer and the even power of the permutation determinant. The scalar of a residue root on the two fixed lines is \(\delta([x])\), and the scalar of the swap for the field prime \(tS\) is \(-\delta(t)\ell(S)\xi_d(-s)\). No scalar action of the residue roots on the whole space has been assumed.

**Real form.** If \(\delta=1\) this construction is selfdual with trivial center, for either sign of the swap. Indeed \(\operatorname{tr}_F(AV)\) is integral for \(V\in\mathfrak P\) by the block shapes, and all the characters in (2) are signs. The orbit basis just used makes all the \(M\)-operators real by their multiplication and commutator formulas. Take \(e_-\) to be the positive normalized sum of that basis. The complex conjugate of each \(I(a)\) satisfies the same defining requirements, hence equals it. Finally \(\ell(S)^2=1\). This proves the real assertion without evaluating an integral. In this case the selfdual test with \(\tau=1\) below has central factor of square one by the functional equation. The two extensions differing by a prime sign give opposite answers by [R (7.14)](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=42), since the translation below has odd half-step index.

## 3. Separation and the two integrals

A test through rank four with this digit orbit has rank exactly four and, after conjugating its label, is
\[
                   Y=\operatorname{Ind}_{K/F}(\xi_d\tau)
\]
for a tame line \(\tau\) over \(K\). This follows from the orbit length as in [S8-equal §1](S8-equal.md). In the dualized slot of R use the partner of \(Y^\vee\), with parameter \(\beta\) and field character
\[
                   \Lambda_{Y^\vee}(a)=(-1)^{v_K(a)}
                              \xi_d(a)\tau(a)^{-1}.
\]
This uses the unramified quartic prime sign and \(\xi_d^{-1}=\xi_d\). In particular in mixed characteristic we can work at the *same* lift \(\beta\).

Let \(P_Z\) denote the characteristic polynomial of multiplication by \(Z\) over \(F\) on its indicated space. For nonidentity \(\sigma\in\operatorname{Gal}(K/F)\) put \(\Delta_\sigma=\beta-\beta^\sigma\) and \(G=\prod_{\sigma\ne1}\Delta_\sigma\). The two translations are
\[
 \begin{split}
 T=P_\beta(A)&=S G\prod_{\sigma\ne1}(1+S/\Delta_\sigma),\\
 B=P_A(\beta)&=(-s)\prod_{\sigma\ne1}
                      (\Delta_\sigma^2-t\Delta_\sigma-s^\sigma).
 \end{split}                                                    \tag{4}
\]
All the \(\Delta_\sigma\) have valuation \(-1\). Thus \(v(T)=-7/2,\ v(B)=-7\). At the common coefficient \(\beta\) the separation is \(y=1/2\), with initial relations the quadratic of the leading \(S\) and the linear relation at zero, coprime since the quadratic constant is nonzero. Equivalently the block variable \(P_\beta(A)\) has leading \(G S\) and nonzero leading square. The strict and weak groups at this endpoint on the first space are exactly (2), since the current centralizer cut \(1/4\) includes all positive \(K\)-linear grades. On the second space both are \(1+t\operatorname{End}_{\mathfrak o_F}(\mathfrak o_K)\). Thus no preceding vector projections change the inducing vectors, using the endpoint identification of [R §§7.2–7.3](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=38).

Write \(L_0:K\to L\) and \(L':L\to K\) for the maps
\[
             f(\beta)\mapsto f(A)\quad(\deg f<4),\qquad
             g(A)\mapsto g(\beta)\quad(\deg g<8).
\]
Then \(L'L_0=1\) and \(L=L_0(K)\oplus T L_0(K)\) with second summand the kernel of \(L'\). These blocks in their powers bases come from an upper unitriangular change of the powers of \(A\), by monicity of \(P_\beta\). The leading map of \(L_0\) is the inclusion of \(K\), since \(1,t\beta,(t\beta)^2,(t\beta)^3\) are a residue basis and \(t(A-\beta)\) has shift \(1/2\). Together with (4), this gives a split norm with weights \(0,-7/2\) on the two blocks. The leading map of \(L'\) is projection onto the first coordinate.

Here is a check that the block predecessor in R gives the character (2) in the actual field coordinates. The map \(h\) taking \(u+GSv\) to \(L_0(u)+T L_0(v)\) for \(u,v\in K\) belongs to \(1+\mathfrak P\) by the leading maps just computed. The repeated block action of \(\beta\) is \(h\beta h^{-1}\). Pulling its aligned strict character back by \(h\), [R (6.9)](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=28) uses \(h^{-1}Ah-\beta\) in place of \(S\) in the proper step. Their difference modulo degree zero is \([\beta,h-1]\). Its trace against the \(K\)-linear part of a strict increment vanishes by cyclicity, while the part in \(\mathfrak P^2\) is invisible by degree. Thus the pullback equals (2). Conjugation by \(h\in J^1\) preserves (2), as required.

The Whittaker row \(\lambda_X\) in the inducing space is proportional to \(e_+^*\). Indeed it is nonzero by R Lemma 7.3. The upper shears from the second block to the first of shift at least \(1/2\) in the displayed frame are upper unitriangular in the powers frame. Their leading grades cover all \(U(b)\), since arbitrary residue maps between the two graded coordinates lift to such shears. Their Whittaker character is exactly the trace factor removed in \(M\). Hence the assertion follows from uniqueness of the upper fixed line. Normalize \(\lambda_X(e_+)=1\) and take \(e_-\) as initial vector.

In [R (7.11)–(7.13)](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=41) the reverse rectangle consists of \(x:K\to L\) of shift at least \(1/2\). Indeed the old weak bound is \(1/2\) and the new \(K\)-linear weak bound \(1/4\) cuts out the same positive grades. Thus \(L'x\) has shift at least one by integrality on \(K\), and \(xL'\) at shift \(1/2\) lies wholly in the lower slot. It follows that
\[
 \begin{split}
 \lambda_X\big(\Lambda(1+xL')e_-\big)
   &=\psi_F(\operatorname{tr}_F A xL')\lambda_X(e_-),\\
 \Lambda_{Y^\vee}(B^{-1})\,\Lambda_{Y^\vee}((1+L'x)^{-1})
   &=\Lambda_{Y^\vee}(B)^{-1}\psi_F(-\operatorname{tr}_F\beta L'x).
 \end{split}
\]
The second equality uses the strict trace character on the matrix group. The graph phase
\(\psi_F(-\operatorname{tr}_F((L'A-\beta L')x))\) cancels both trace factors by cyclicity. Thus the reverse integral is a positive multiple of \(\Lambda_{Y^\vee}(B)^{-1}\), because \(\lambda_X(e_-)>0\). The forward evaluation on \(T^{-1}\) gives \(\alpha(T)^{-1}\), since its odd translation swaps the two vectors.

The monic correction has exponent \(-8\operatorname{tr}_F\beta+4\operatorname{tr}_F A=4\operatorname{Tr}_{K/F}(t)\) in the conductor ideal. The exterior central sign has even exponent eight. Taking phases in [R (7.9)](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=40) therefore gives
\[
 \boxed{\quad W_F(\Pi_X\times\Pi_Y)
   =\alpha(T)^{-1}\Lambda_{Y^\vee}(B)
   =-\alpha(T)^{-1}\xi_d(B)\tau(B)^{-1}.\quad}               \tag{5}
\]
The conductor excess is \(28\), either from [R (7.6)](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=40) or the valuation of \(\det_F T\). The Euler factors are one.

## 4. Arithmetic check and the 675 labels

Put \(c_\sigma=d-d^\sigma\). Mackey restriction followed by unramified induction gives
\[
 W_F(X\otimes Y)=W_K(R\tau)
                 \prod_{\sigma\ne1}W_K(R\,\xi_{c_\sigma}\tau^\sigma).
\]
Each induction sign occurs with even exponent. For the three nonidentity terms apply [S8-equal (1)](S8-equal.md) with argument \(\Delta_\sigma\). Tate averaging for the line gives
\[
 W_K(\xi_{c_\sigma}\tau^\sigma)^2
   =\psi_K(2\Delta_\sigma)\tau^\sigma(\Delta_\sigma)^{-2}
   =\tau^\sigma(\Delta_\sigma)^{-2}.
\]
Here \(\Delta_\sigma\) has trace zero and the wild character squares to one. Also \(\tau^\sigma(\Delta_\sigma)=\tau(-\Delta_{\sigma^{-1}})\) and \(\tau(-1)=1\). By (1) the answer is
\[
 \boxed{\quad
 W_F(X\otimes Y)=
    \ell(S)^{-1}\delta(G)^{-1}\tau(-sG^2)^{-1}
    \epsilon_k\!\left(\sum_{\sigma\ne1} z/c_\sigma\right).\quad}    \tag{6}
\]
The arithmetic Swan conductor is \(4(1+3\cdot2)=28\), and no inertia invariants occur.

To compare (5), use \(N_{L/K}(1+S/\Delta)=1+t/\Delta-s/\Delta^2\). The \(t/\Delta\) terms here and in (4) have valuation two. They are invisible to \(\xi_d\). Thus
\[
 \begin{split}
 \alpha(T)&=-\ell(S)\xi_d(-s)\delta(G)
              \epsilon_k\!\left(\sum_{\sigma\ne1}d z/c_\sigma^2\right),\\
 \xi_d(B)&=\xi_d(-s)
              \epsilon_k\!\left(\sum_{\sigma\ne1}d z^\sigma/c_\sigma^2\right),
 \qquad \tau(B)=\tau(-sG^2).
 \end{split}
\]
Under the absolute trace, conjugate each summand of the second sign by \(\sigma^{-1}\) and reindex. The sum of both sign exponents then becomes \(\sum z/c_\sigma\) under that trace. This proves (6) on the split side, including the cancellation of the prime sign against the sign of the quartic test. It works for either characteristic of \(F\). The comparison extends to nonunitary unramified twists by the identical conductor exponents. In particular a ground twist of prime value \(a\) induces the twist on \(R\) of prime value \(a^4\), changing \(\ell(S)\) and the scalar of \(I(S)\) in \(\Lambda(S)\) by \(a^{-4}\), just as \(v_F(\det_F S)=-4\) requires.

Finally choose one \(d\) per orbit. The three orbits are distinguished by the conductor drop to \(28\) against the corresponding quartic test, since distinct leading digits give excess \(32\) by the disjoint initial relations at level one. For fixed \(d\) the ratios as \(\tau\) varies recover \(z\) by (6) using residue characters. For fixed \(d,z\) all models above have the same \(\theta\), hence the same \(\eta\) and normalized intertwiners. Intertwining of \(\theta\) lies in \(L^\times J^1\) by the full-groups lemma of R §7.1. Thus distinct characters \(\delta\) on residue roots give distinct inertial classes by the compact induction intertwining criterion, as unramified twists leave those actions unchanged. Conversely prime values are adjustable by unramified twist, which also covers both choices of the square root in (1). This yields \(3\cdot15\cdot15=675\) distinct split families. The smaller quadratic types have the same two inertia labels \(z,\delta|_{[k^\times]}\), by the minimal companion description in §1 and the rank-two comparison. The calculation concerns the coincident orbit and does not itself assert the comparisons at other test levels.
