# Quadratic Swan-three tests against unramified line rows

30 December 2026 · Arithmetic calculation for review

Let \(F\) have residue field \(\mathbf F_2\), in either characteristic. Take a prime \(t\), an additive character of conductor ideal \((t)\) and trace pullbacks. Write \(F_n/F\) for the unramified extension of degree \(n\), \(k_n\) for its residue field, and \(\xi_d\) for the line of [S8-outer §1](S8-outer.md) on \(F_n\) with digit \(d\in k_n\), trivial on \(t\) and on residue roots. Include \(\xi_0=1\).

Take an irreducible rank-two Weil representation \(Y\) of Swan three and put
\[
 q=\frac{W_F(Y\xi_1)}{W_F(Y)},\qquad
 (\det Y)(1+t)=(-1)^e,\qquad e\in\{0,1\}.
\]
Its determinant has break at most one. For \(T=\operatorname{Tr}_{k_n/\mathbf F_2}\) put \(E_2(d)=\sum_{0\le i<j<n}d^{2^i}d^{2^j}\). These sums always use all \(n\) conjugates with repetitions. We get \(q^2=(-1)^e\) and
\[
 F_n(d):=\frac{W_{F_n}(Y|_{F_n}\xi_d)}{W_{F_n}(Y|_{F_n})}
     =q^{T(d)}(-1)^{\,e E_2(d)+T(d^3+d)}.                      \tag{1}
\]
The exponent of \(q\) is the integer zero or one. In the notation \(X=\operatorname{Ind}_{F_8/F}(\xi_d\tau)\) with \(\tau\) tame, the resulting formula is
\[
           \frac{W_F(X\otimes Y)}{W_F(Y)^8}
              =(\det X)(t)^3\,F_8(d).                           \tag{2}
\]
The arithmetic proof uses neither a base-change theorem for types nor any rank-eight correspondence.

## 1. A quadratic induction after at most an unramified cubic

Unramified shifts of \(Y\) do not affect (1), so use finite image. By Swan integrality and the odd tame orbit size, \(Y\) is irreducible on wild inertia. It stays so over unramified extensions. A two-block system gives induction of a line from a ramified quadratic. Its jump precedes \(3/2\) since the last wild group acts by scalars. The jump is integral, hence one, and the line has break two by the index change \(x\mapsto 2x-1\).

In the absence of blocks the projective wild group is the four-group \(V\) by [S7q-upper §5](../supplement/S7q-upper.md). Its tame action has order one or three. A fixed vector for both tame inertia and Frobenius would give two blocks via the abelian preimage of its span. Thus a trivial tame action requires Frobenius to cycle the three nonzero vectors. In that case the projective jump is one, by abelian integrality after enlarging the constants and the strict bound \(3/2\). After degree-three unramified restriction the conjugation action on \(V\) is trivial. The centralizer of the projective four-group in \(\operatorname{PGL}_2(\mathbf C)\) is itself, so the projective image is \(V\), with the wild group mapping onto it. For instance diagonalize one involution and normalize another to exchange the two coordinates. The matrices centralizing both projectively are exactly those four projective classes. This description also shows that any two embedded four-groups are conjugate and that all permutations of the three involutions are realized by conjugation (exchange the diagonal and swap involutions by the sum-and-difference basis, or use a diagonal entry \(\mathrm i\) to exchange the two off-diagonal involutions).

We exclude the order-three tame action. Over the tame cubic with prime \(v^3=t\) and sufficiently large unramified constants the projective quotient has just one positive jump \(j<9/2\), by irreducibility under tame rotation. It is a quadratic-character jump, odd since \(j<2v_{F(v)}(2)\) in mixed characteristic, and odd by squaring units in equal characteristic. The value three would give trivial action on the third principal-unit grade, contradicting the rotation. Thus \(j=1\).

Compare with a binary rank-two row \(D\) of Swan one, which exists by the smaller rank-two input and [Geometry-route §1](../supplement/Geometry-route.md). That row admits no two-block system since its slope is \(1/2\). Its projective wild group is also \(V\), the tame order must be three by abelian integrality, and the analogous jump is one. The two projective actions on wild inertia have the same kernel. Indeed over the common tame cubic with sufficiently large constants their nonzero projective characters restrict to the three nonzero digits of a binary plane of break-one characters. Restriction to wild inertia is determined by the first unit digit. Rotation forces this plane to be \(a\mathbf F_4\), and ground Frobenius preserves it, so \(a^2\mathbf F_4=a\mathbf F_4\). The plane is exactly \(\mathbf F_4\).

Conjugate the projective actions to agree on wild inertia. Their discrepancy on the Weil group is a cocycle with values in its projective centralizer \(V\), trivial on wild inertia. Changing the conjugation by an element of \(V\) kills its value on a tame generator since one minus rotation is invertible. It then vanishes on inertia, and its Frobenius value is tame-fixed, hence zero. Consequently \(Y\) would be a line twist of \(D\). A character of integral break cannot raise \(1/2\) to \(3/2\). This excludes that case.

Hence on \(B=F_s,\ s=1\) or \(3\), we have
\[
                Y_B=\operatorname{Ind}_{J/B}\lambda
\]
for a quadratic \(J/B\) of jump one and a line of break two. In the cyclic Frobenius case choose any of the three nontrivial projective characters after the cubic step. The preimage of its kernel in the projective image gives the inducing quadratic, by the two eigenlines of that involution. Its character has leading digit \(\alpha\) in the trace-zero plane of \(k_3\). Indeed the three nonzero digits are cycled by squaring, so their sum is zero. In particular \(\alpha^3=\alpha+1\). For \(s=1\), \(\alpha=1\).

## 2. The two constants in the quadratic field

Choose a prime \(u\) of \(J\) with
\[
                u^2=t(\nu+a u),\qquad \bar\nu=1.
\]
The normalization follows by residue scaling. The coefficient \(a\) is a unit by the different exponent two. In residue calculations write \(a\) also for its residue. For \(x\) a residue element, the norm of \(1+[x]u\) has first digit \(ax+x^2\). The quadratic character of \(J/B\) kills these norms, so
\[
                 a^2=1/\alpha.
\]
The last digit of \(\lambda\) on \(1+[z]u^2\) is \(L=\alpha+e\) in the absolute trace pairing. Indeed \(t\equiv u^2\bmod u^3\), and the restriction of \(\lambda\) to \(B^\times\) is the determinant times the quadratic permutation sign. Thus \(L\ne0\); in particular \(e=0\) for \(s=1\).

For \(s=3\) let \(\beta=\alpha^2\) be another projective digit. The ratio of the two inducing weights is the restriction of that second projective character, because on the projective stabilizer of order two the eigenvalue ratio is its nontrivial sign. If \(\sigma\) is the quadratic involution, the conjugate quotient of \(1+[x]u\) has second digit \(ax\), by \(\sigma u=ta-u\) and \(v_J(2)\ge2\) in mixed characteristic. Comparing this with the norm calculation yields
\[
                  La=a\beta+\sqrt\beta,\qquad
                  e=\alpha^2+\alpha\beta+\beta^2=1 .
\]
In both cases
\[
                   \alpha L^2=1,\qquad
                   a^2/L^2=1,\qquad
                   a^2/L+1/L^2=e .                              \tag{3}
\]

## 3. The Tate sum and its polar sign

Extend the constants from \(k_s\) to any \(k=k_n\) containing it, keeping \(u\), and pull \(\lambda\) back by the unramified norm. This is still the inducing line by Mackey restriction. Write \(\epsilon_k(x)=(-1)^{\operatorname{Tr}_{k/\mathbf F_2}x}\). The trace additive character on the quadratic field has conductor ideal \(O_J\). Use argument \(C=c u^{-3}\) with \(c\) a base unit of residue \(L/a\). Indeed \(\operatorname{Tr}_{J/B}(u^{-1})=-a/\nu\), so averaging at depth two selects residue one in the Tate sum, including after twisting. The pullback of \(\xi_d\) is trivial at depth two and on the representatives \(1+[x]u\) has value \(\epsilon_k(d(ax+x^2))\).

Suppress the common factors in the two sums. The untwisted summand at \(x\) is
\[
       G_k(x)=\lambda_k(1+[x]u)^{-1}\psi_{J_k}(C[x]u),
\]
where \(J_k=JF_n\). Its additive part depends linearly on the residue since \(\operatorname{Tr}_{J/B}(u^{-2})=a^2/\nu^2+2/(t\nu)\) is integral. In multiplying two representatives, an additive lift error in the coefficient of \(u\) lies at depth at least three. Hence
\[
      G_k(x+y)=G_k(x)G_k(y)\epsilon_k(Lxy).
\]
Put \(h(d)=(ad+\sqrt d)/L\). Translation by \(h(d)\) gives
\[
      F_n(d)=\xi_d(N_{J_k/F_n} C^{-1})\,G_k(h(d))^{-1}.         \tag{4}
\]
The exterior is linear in \(d\) and must be retained. The induction constant cancels in this ratio. Its polar sign is therefore
\[
 \frac{F_n(d+d')}{F_n(d)F_n(d')}
       =\epsilon_k\!\left(e dd'+d^2 d'+d(d')^2\right).          \tag{5}
\]
This follows by expanding \(Lh(d)h(d')\), squaring the square-root terms inside the trace and applying (3).

## 4. The missing linear digit in even extensions

Polarization alone does not fix the value on trace-one elements in an even extension. For \(k/k_s\) put \(P=\operatorname{Tr}_{k/k_s}\), \(U(z)=\sum_{i<j}z_i z_j\) using the relative conjugates, and \(V(z)=\sum_{i<j}(z_i^2z_j+z_i z_j^2)\). By expanding the unramified norm of \(1+[x]u\) modulo \(u^3\) we get
\[
       G_k(x)=G_{k_s}(Px)\epsilon_{k_s}(L U(x)).
\]
The coefficient of \(u\) agrees with the chosen lift modulo \(u^2\) and the additive part matches by trace. The exterior in (4) descends by \(P\) since \(C\) comes from the original quadratic. Thus
\[
      F_n(d)=F_s(Pd)\epsilon_{k_s}\big(e U(d)+V(d)\big).         \tag{6}
\]
Indeed \(P h(d)=h(Pd)\). In the sum over pairs defining \(L U(h(d))\) the two groups of square-root terms are invariant as sums under relative Galois, so they may be squared in the absolute trace of the **base** field. This gives (6) by the same calculation as (5).

By unramified induction \(F_s(1)=q^s\), since both twists have the same shift exponent. Equation (5) at \(1,1\) gives \(q^{2s}=(-1)^e\). To justify removing the odd power, the binary ratio \(q\) has two-power order by [Deligne–Henniart 4.2](https://publications.ias.edu/sites/default/files/Number43.pdf#page=20) applied to \(2(\xi_1-1)\) against \(Y\). This virtual difference has determinant one and smaller break, and its quotient is \(q^2\). Hence \(q^2=(-1)^e\).

Now the right side of (1) has the polar sign (5) by the elementary formula for \(E_2(d+d')\), using \(q^2=(-1)^e\). At \(n=s\) both expressions are Frobenius invariant and agree at one. Their ratio is an additive sign invariant under squaring, hence either trivial or the absolute trace sign. Since \(s\) is odd, the value at one forces triviality. The right side of (1) satisfies (6) by
\[
 E_2(d)=E_{2,k_s/\mathbf F_2}(Pd)+\operatorname{Tr}_{k_s/\mathbf F_2} U(d),
 \qquad V(d)=(Pd)^3+P(d^3).
\]
This proves (1) for all multiples of \(s\). For the other degrees pass to degree \(3n\). On digits from \(k_n\) both sides are cubed by unramified induction and by the repeated-conjugate formula respectively. The left side has two-power order by the same doubled virtual difference over \(F_n\), so cubing is injective here.

## 5. Tame and unramified factors

For a representation without wild invariants use the tame variation class \(c(V)\) of [Ueda R Lemma 8.7, p. 52](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=52), with \(W(V\tau)/W(V)=\tau(c(V))^{-1}\) for tame \(\tau\). Its image under tame restriction is obtained by inclusion. The binary class for \(Y\) is \(t^{-3}\) modulo principal units by the shift exponent. The class does not change on twisting \(Y_{F_8}\) by \(\xi_d\). Indeed after adjoining the constants of §1, both inducing lines have the same last digit and Tate argument in §3. A further tame twist has identical effect on both sums. Equality of classes descends by injectivity of the inclusion on valuation and residue. This last point avoids extracting an odd root from a tame character value.

Finally the unramified degree-eight induction constant for the rank-two product is squared, hence one. Decomposing the unramified permutation into characters gives \(W_{F_8}(Y_{F_8})/W_F(Y)^8=(-1)^3\). Thus the exterior multiplier is \(-\tau(t)^3=(\det X)(t)^3\), as in (2).
