# Level-one tests on the Swan-eight unramified line rows

30 December 2026 · Supplementary argument for review

We continue [S8-outer](S8-outer.md), with its prime, additive character, assumptions on smaller partners and notation \(E=F_8,\ K=F_f,\ r=8/f\). Here \(f>1\), \(d\) has exact degree \(f\), and \(X=\operatorname{Ind}_{E/F}(\xi_d\tau)\) has eight unramified self-twists. We obtain the pair comparison against **all level-one tests of rank at most four**. The fixed test digit is already in S8-outer §4. The other cases divide according to the leading digit, and at coincident digits one must still distinguish the wild classes. We also get all test levels for \(f=2\).

## 1. The possible smaller entries

Write \(g>1\) for the orbit length of the test digit \(b\). By [S7q-upper §1](../supplement/S7q-upper.md) the inducing representation over \(F_g\) is \(\xi_b\) times an irreducible residual entry of level below one and rank \(m/g\), \(m\le4\). Thus we may write
\[
          Y=\operatorname{Ind}_{H/F}(\xi_b R),\qquad H=F_j,\quad m=jh,
\]
in just two forms.

* If the residual entry is tame, include its unramified line field in \(H\). Then \(j=m,\ h=1,\ R\) is a tame line. Here \(b\) may have degree two in \(k_4\).
* Otherwise \(j=g=2,\ h=2\), and \(R\) has Swan one over \(H\), by integrality.

Write \(A=[d]/t\) and \(B=[b]/t+S\) for the ordinary parameters of the two types. In the first case set \(S=0\) and use the repeated scalar polynomial with multiplicity \(j/g\) over \(F_g\). In the second take the quadratic parameter \(S\) of the smaller partner of \(R\) over \(H\). Thus \(v(\operatorname{tr}_H S)\ge0,\ v(\det_H S)=-1\), where the subscript denotes matrix trace or determinant over \(H\).

Here are the specific facts about type normalization we use. In [Ueda R §§17.4–5, 21.1](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=101) the wild line has dimension one over its unramified stabilizer. The tame correction (17.15) is trivial on residue units in characteristic two of the residue field. The label exponent in (21.1) is one and the quadratic residue character there is trivial. Taking the scalar origin \(\xi_d\), trivial on residue roots, gives exactly the Green label of \(\tau\) and the prime sign of S8-outer §1. This also describes the test in the first case. For degree four use [Ueda Q (1.1.3) and Proposition 1.1.19](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=36). Its corrections are unramified. The rank-two and rank-three cases use the same one-copy prescription as [Through-seven](../supplement/Through-seven.md).

In the second case Q uses unramified algebraic induction of the quadratic type of \(\xi_b R\), with \(\nu_2=1\). The field \(F[B]\) contains \(H\). Indeed \(tB\) reduces to \(b\) in the residue field of the quadratic parameter extension, so Hensel lifting recovers \([b]\) in \(F[B]\), and then \(S\). Over \(H\) the addition of this scalar preserves the commutators of \(S\). Multiplication by \(\xi_b\circ\det_H\) gives the new strict character at shifts greater than \(1/2\), where the quadratic terms of the determinant are invisible. At the boundary \(1/2\) we retain the full determinant in \(J\) below. By interior lifting in Q §1.1.2.3 the simple character on principal field units is that of \(R\) multiplied by \(\xi_b\) on the \(H\)-determinant. The prime acts through the matched center \(\det(\xi_b R)(t)\) since the permutation sign is squared. For the residue roots of \(H\) we determine the action on the Whittaker functional in §3. We do not require scalar action on the entire Heisenberg space.

## 2. One quadratic digit under extension of constants

We record the needed compatibility of the quadratic parameters, without assuming a general base-change theorem for types. For a rank-two Swan-one row \(R\) over a field \(H\) with finite residue field \(k\) of characteristic two put
\[
                   s_R=\overline{t\det S}\in k^\times .
\]
Write \(\epsilon_k(z)=(-1)^{\operatorname{Tr}_{k/\mathbf F_2}z}\). For a line \(\eta\) of break one with digit \(c\ne0\) and any lift \(C\) of \(c\), the rank-two character comparison gives
\[
 \frac{W_H(R\eta)}{W_H(\eta)^2}
       =(\det R)(C/t)^{-1}\epsilon_k(s_R/c).                 \tag{1}
\]
Here and below the residue sign is the absolute trace sign. This is the cut-one calculation of [S5-unit §6, (8)](../supplement/S5-unit.md) with quadratic index one. Indeed the forward principal unit has shift \(1/2>1/4\), with trivial phase since \(t\operatorname{tr}(S^2)\) has positive valuation. The reverse linear term cancels the monic frame exactly and the second coefficient gives the displayed sign. Any tame part of \(\eta\) cancels on the reverse principal unit. The scalar term uses the actual determinant. In particular the formula determines \(s_R\) uniquely by trace duality.

The digit is unchanged on unramified restriction, under the residue inclusion. First twist to determinant one by a tame line, possible since the residue multiplicative order is odd and a prime value can be chosen independently. This preserves the digit by (1) with the twist moved to \(\eta\), and the tame Tate ratio \(\chi(C/t)^{-1}\) for a twist \(\chi\). For determinant one, (1) transfers to equal characteristic by [S7q-twists (2)](../supplement/S7q-twists.md) at lengths one applied to \(R-2\). The same transfer commutes with unramified extension. On restriction the representation stays irreducible, since the denominator of its unchanged slope is two.

Over \(k((t))\) start with a determinant-one row restricted from \(\mathbf F_2((t))\). Its digit is one by invariance under squaring the constants and nonvanishing, also over every further extension. The automorphisms \(t\mapsto at,\ a\in k^\times\), preserve the constant-term sign and permute the line digits by scaling. Formula (1) therefore gives all \(q-1\) distinct residual digits, with the same scaling after extension of constants. They exhaust the determinant-one inertial families. Indeed there are \((q-1)^2\) Swan-one families by [Geometry-route (1)](../supplement/Geometry-route.md) and rank two, equally distributed among \(q-1\) determinant restrictions by tame twisting. Unramified changes preserving determinant one do not affect (1). This proves the compatibility. The same argument identifies residue conjugates by applying Frobenius to (1).

## 3. Distinct digit orbits

Let \(M=E\otimes_F H\), a product of \(u=\gcd(8,j)\) unramified fields of degree \(\operatorname{lcm}(8,j)\). Use both embeddings, with conjugation on each component understood. Write
\[
                C=[d]+[b]\in M^\times,\qquad c=\bar C,\qquad L=C/t.
\]
All components are units before division by \(t\). Subscripts \(M\) on characters indicate pullback by norms or by restriction of Weil representations, and \(\psi_M\) is the product trace character. All formulas on \(M\) are products over components. Put \(\eta=(\xi_d\tau)_M(\xi_b)_M\). Its digit on each component is \(c\).

By Mackey restriction, unramified induction and (1), the arithmetic value is
\[
 (-1)^m\psi_M(hL)\,\eta(L)^{-h}\,(\det R)_M(L)^{-1}
 \begin{cases}
 1,&h=1,\\
 \epsilon_{k_M}(s_R/c),&h=2 .
 \end{cases}                                                \tag{2}
\]
For \(h=1\) this is just Tate averaging, using \(L\) itself as argument. For \(h=2\) use §2. The induction sign is \((-1)^{h(8j-u)}=(-1)^m\). Keeping the actual sum of the two lifts in \(C\) avoids any ambiguity of additive phases over \(\mathbf Q_2\).

For the split calculation let \(P_Z\) denote the characteristic polynomial over \(F\) with full multiplicities. With \(\Lambda_X,\Lambda_Y\) denoting the indicated evaluations on the Whittaker rows, the second in the inverse convention from the dual slot, the value is
\[
 \psi_F(m\operatorname{tr}_F A+8\operatorname{tr}_F B)\,
   \Lambda_X(P_{-B}(A))^{-1}\Lambda_Y(P_{-A}(B))^{-1}.        \tag{3}
\]
Indeed use [R (7.9), (7.12)–(7.13)](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=40) with first companion \(A\) and dual second companion \(-B\). The relations are coprime on the grade. All rectangular increments at the scalar cut one are strict since their weights differ by integers. In the reverse integral the two strict traces cancel the graph phase by cyclicity, with all products of two increments invisible. The exterior central sign has exponent eight. The monic phases give the displayed trace sum and \(P_A(-B)=P_{-A}(B)\). The translations are read on the field by [R 18.18(ii) and its proof](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=128), using the full powers before field evaluation. Positive volume factors disappear on taking phases.

For \(h=2\) set \(p=\operatorname{tr}_H S,\ v=\det_H S\) and \(J=1+p/L+v/L^2\). For \(h=1\) put \(p=0,\ J=1\). First evaluate (3) provisionally using \(\det(\xi_b R)\) on \(H^\times\) in the quadratic case. We justify exactly this evaluation below. The first translation is \(N_{M/E}(L^h J)\in K^\times\), of valuation \(-m\). Its scalar action is
\[
             (-1)^m(\xi_d\tau)_M(L^h J).
\]
Indeed the only difference on \(K^\times\) from \(\xi_d\tau\) is the unramified sign. The second translation is the product over the eight conjugates of \(A\) of \(L+S\), keeping \(b,S\) fixed. Its scalar part \(D=N_{M/H}(L)\) has valuation \(-8\). For \(h=1\) this belongs to \(F_g\) even if \(j>g\). The value on \(D\) is \((\xi_b)_M(L)^h(\det R)_M(L)\).

For \(h=2\) the remaining unit is the product of \(1+S/L\) over these same conjugates. Its determinant is \(N_{M/H}J\). The character of \(R\) on it is trivial. Indeed the increment has shift at least \(1/2\), and its linear term paired with \(S\) has trace of positive valuation by \(v_H(\operatorname{tr} S^2)\ge0\). Higher terms have positive total shift after pairing. Thus the only further multiplier on this unit is \((\xi_b)_M(J)\).

Finally the trace phase in (3) is \(\psi_M(hL+p)\). The combined inverse action on \(J\) gives
\[
              \eta(J)^{-1}=\psi_M(-p-v/L)\qquad(h=2)
\]
since \(J-1\) has valuation at least one and \(L\) linearizes \(\eta\) there. This cancels \(p\) and gives exactly the last sign of (2). For \(h=1\) there is no correction.

**Calibration for \(h=2\).** Use the very same second-slot parameter, initial space and Whittaker functional, first testing it with the ground line \(\xi_1\). Its digit is disjoint from \(b\). The preceding integral evaluation still applies with first dimension one, \(E=F,\ M=H,\ d=1,\ \tau=1\). The sign from \(P_A(-B)=-P_{-A}(B)\) cancels the exterior second-center sign in (7.9). The line has no induction sign, and on the arithmetic side the quadratic unramified induction constant is squared. Thus the provisional answer is again exactly the arithmetic one by the same calculation, now with \(D=(1+[b])/t\). It is the actual answer by the supplied rank-four comparison against characters.

To see what this determines, keep the initial second vector variable in (7.12)–(7.13). After the strict graph cancellation the numerator contains its original Whittaker functional, and the denominator contains the same functional applied after the inverse translation on the dual type. The successive projectors preserve the value at identity and commute with the translations by [R §7.3 and pp. 128–129](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=128). Equation (7.9) initially applies to vectors with nonzero numerator. If the numerator vanishes on \(v\), choose \(v_0\) with nonzero numerator and subtract the identities for \(v+v_0\) and \(v_0\) after clearing the common scalar coefficient. Hence equality of the local coefficient forces proportionality of these two functionals for every initial vector. The proportionality has the calculated phase and modulus one, the latter also following from unitarity on the finite-dimensional inducing space. The principal field unit and the prime have their known scalar actions. Removing them leaves the prescribed inverse determinant evaluation on the residue lift of \(1+b\), a generator of \(k_2^\times\). Its powers give precisely the needed row evaluation on every residue lift. The initial functional is independent of the first slot by R Lemma 7.3, and the scalar meeting cut is still one. This validates (3) and its evaluation for rank eight. The pair Swan is \(8m\) by distinct leading orbits.

## 4. Coincident digits

Now \(f=g\) and one can arrange \(b=d\). This requires \(f=2\) or \(4\).

**Tame residual.** The two parameters have the same orbit of wild lines. Apply the calculation of [R §§21.1–7](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=153) on this orbit. For precision, we use its proof with wild degree one, without invoking its general prime-power hypotheses in degree eight. Both stabilizer and parameter fields are \(K\). The common line is \(\xi_d\), which is its own inverse. The finite labels and prime scalars are exactly (21.1)–(21.2) as checked in §1. The second slot in R is dualized, so take its input to be \(Y^\vee\). In the explicit types this inverts the finite character and prime scalar and keeps the same principal digit.

The comparison of the additive scales in Proposition 21.8 now has zero adjoint correction and only comparisons of lines on distinct interior lifts. Explicitly with \(\beta=[d]/t\) the product is \(G=\prod_{\sigma\ne1}(\beta-\beta^\sigma)\). The off-diagonal line arguments are precisely these differences by Tate linearization, and the last-coefficient functional is \(\operatorname{Tr}_{K/F}(\,\cdot\,/G)\) by interpolation. Thus the scale agrees modulo principal units. Proposition 21.9 and the integral of Theorem 16.2 reduce the two expressions to the same depth-zero pair of degrees \(8/f,m/f\) over \(K\), evaluated at this scale. The exterior sign agrees by the determinants, including in mixed characteristic. The finite comparison is Proposition 21.5. These steps need only the rank-one arithmetic comparisons in Proposition 21.8. The matched sector has dimension \(8m/f\) and is tame, so the pair Swan is \(8m(1-1/f)\).

**Wild residual.** This is \(f=g=2,\ m=4\) and the quadratic \(R\) of §2. The wild classes are disjoint despite the identical leading digit. The test has irreducible wild constituents of degree two, and its split type has parameter field degree four by Q's interior description. The large entry has wild lines and parameter field degree two. Equal endo-classes would require equal degrees.

Use [R Lemma 18.17 and Proposition 18.19](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=125) on the large entry. In fact this replacement works for **every** test outside its wild class with disjoint split class. Write \(T=\operatorname{Ind}_{E/K}\tau\), tame of rank four. Replace \(X\) by three copies of \(\operatorname{Ind}_{K/F}\xi_d\) and one of \(\operatorname{Ind}_{K/F}(\xi_d\det T)\), and its type by the corresponding parabolic product. On the arithmetic side \(T-3-\det T\) has rank zero, trivial determinant and is tame against a representation with no wild invariants. On the split side the translation comparison in Proposition 18.19 uses the simultaneous field character (17.14), which is the product of precisely those four one-copy characters. This step only replaces a repeated type within its own class and the test is a single supercuspidal. Every resulting crossing is in ranks two against at most four, covered by [Through-seven](../supplement/Through-seven.md) using Q Theorem I.1 at \((4,2)\), Q Theorem 25.2.21 at \((2,2)\) and R Theorem A through degree three at \((3,2)\). The last two inputs are stronger than the half-rank statement alone. The one-copy partners agree by §1. This proves the comparison without a quartic self-pair. In this particular cancellation the coincident sector has dimension sixteen and break \(1/2\), the other sixteen dimensions have break one, and the pair Swan is \(24\).

For \(f=2\) all tests of levels different from one are outside the wild and split classes by the levels themselves. Hence the same replacement proves the remaining comparisons for these sixty families, including \(1<y\le2\).

The Euler factors are one by unequal ranks and irreducibility on the two sides of the correspondence. The equal-level calculations give the stated conductors by the coprime-grade formula, the common-class calculation or the replacement identities, respectively. Unramified shifts and changes of additive character follow by the matched exponents and determinants. Combining this note with S8-outer leaves \(1<y\le2\) for \(f=4,8\) within the non-scalar unramified line rows.
