# Degree-four digits with a wild quadratic residual entry

30 December 2026 · Arithmetic comparison for review

Let \(F\) have residue field exactly \(\mathbf F_2\), \(K=F_4\) its unramified extension of degree four, and \(k=\mathbf F_{16}\). Use prime \(t\), additive conductor ideal \(\mathfrak p_F\), trace pullbacks and geometric reciprocity. Write \(\epsilon_k(x)=(-1)^{\operatorname{Tr}_{k/\mathbf F_2}x}\). Use \(\xi_a\) for the break-one line of digit \(a\), trivial on \(t\) and the residue roots of unity, and \(\xi_0=1\). Fix \(d\) of degree four over \(\mathbf F_2\). Put
\[
 \delta=\det R,\qquad X=\operatorname{Ind}_{K/F}(\xi_d R),\qquad
 U=\operatorname{Ind}_{K/F}\xi_d,\qquad
 U'=\operatorname{Ind}_{K/F}(\xi_d\delta),\qquad X^\circ=U\oplus U',
\]
where \(R\) is irreducible of rank two and Swan one over \(K\). In particular \(\delta\) is tame. The three possible digit orbits and \(15^2\) residual families give the \(675\) arithmetic families of [S8-orbits §3](../supplement/S8-orbits.md). All arguments below concern their arithmetic factors. The split realization of the rank-eight entry is a separate question.

## 1. Normalized answers

Write \(S\) for the parameter of the rank-two partner of \(R\) over \(K\), using the given additive character, and put \(s=\overline{t\det S}\in k^\times\). Equivalently \(s\) is characterized entirely by the arithmetic line ratios in §2. For an irreducible test \(Y\) of rank \(m\le4\), level \(y\), put
\[
             A(Y)=\frac{W_F(X\otimes Y)}
                         {W_F(U\otimes Y)\,W_F(U'\otimes Y)} .
\]
Use individual central epsilon values even if a summand in the denominator has inertia invariants. If \(y=1\) let \(b_i\), \(1\le i\le m\), be the linear digits of \(Y\) with multiplicities in an algebraic closure of the residue field. For \(y<1\) set all \(b_i=0\). Then
\[
 \begin{array}{ll}
 A(Y)=1, & y>1,\\[2mm]
 A(Y)=\displaystyle\epsilon_k\left(s\sum_i\frac1{d+b_i}\right),
       & y\le1,\ d\notin\{b_i\}.
 \end{array}                                                     \tag{1}
\]
The sum belongs to \(k\). For example it is \(P'(d)/P(d)\) for \(P(Z)=\prod_i(Z+b_i)\). For lower tests it is \(m/d\). If a digit coincides, necessarily \(m=4\) and \(Y=\operatorname{Ind}_{K/F}(\xi_d\tau)\) for a tame line \(\tau\). In that case
\[
 A(Y)=
 \epsilon_k\left(s\sum_{i=1}^{3}\frac1{d+d^{2^i}}\right)
 \frac{W_K(R\tau)}{W_K(\tau)W_K(\delta\tau)} .                    \tag{2}
\]
In particular the coincident digit contributes a genuine residual factor.

The center and standard are
\[
 \det X=\det X^\circ=\delta|_{F^\times},\qquad
 W_F(X)=\psi_K([d]/t)^2\,\delta(t/[d])\,\epsilon_k(s/d).          \tag{3}
\]
Here \([d]\) is the multiplicative lift. Indeed the permutation sign occurs twice, and \(\xi_d^2=1\). The induction constant also occurs twice and is the unramified sign for degree four at this additive conductor. Use (1) at the trivial character. The two line roots over \(K\) are obtained by averaging on \(1+\mathfrak p_K\) with Tate argument \([d]/t\). The unique surviving residue is one. Thus the two line values are \(\psi_K([d]/t)\) and \(\psi_K([d]/t)\delta(t/[d])\). In particular the determinant-adjusted product, after normalization by its **own** standard to the \(m\)-th power, gives exactly the corresponding normalized answer for \(X\) at every lower test.

## 2. An odd-index calculation with a line

We use the local quadratic character-twist comparison as in [Through-seven §1](../supplement/Through-seven.md). Let \(D\) be a quadratic representation of odd Swan \(a\), with tame determinant \(\delta_D\). Work over a dyadic local field with an additive character \(\psi\) of conductor ideal the maximal ideal. Let \(B\) be a line of break \(a\), with \(C\) of valuation \(-a\) linearizing it at depth \(l=(a+1)/2\). For the odd-index minimal parameter \(S_D\),
\[
      \frac{W(DB)}{W(B)W(\delta_D B)}
                 =\psi(\det S_D/C).                              \tag{4}
\]
Only the last digit of \(B\) enters. Here are details to cover odd \(a\) and mixed characteristic.

The quadratic type has period two and invertible parameter of shift \(-a/2\) in base valuation units. Its character on increments of shift strictly greater than \(a/4\) is the strict trace character. Hence \(v(\operatorname{tr} S_D)\ge-\lfloor a/4\rfloor\) by tameness of the center on scalar increments. Also \(v(\det S_D)=-a\). At a vertex maximal order \(\mathfrak M\), increments in \(\mathfrak p^l\mathfrak M\) have shift at least \(l-1/2=a/2\). The determinant twist is linear there because \(2l=a+1\). The Fourier support in the strict integral of [S6-standard §1](../supplement/S6-standard.md) is
\[
      C+S_D+\mathfrak p^{1-l}\mathfrak M
        =(C+S_D)(1+\mathfrak p^l\mathfrak M).
\]
Indeed \(S_D/C\) has positive chain shift, so is integral and nilpotent on reduction at the vertex. The usual cancellation on this coset gives, after division by \(W(B)^2\),
\[
 \psi(\operatorname{tr} S_D)\,
 \delta_D(C)^{-1}\,\theta_D(1+S_D/C)^{-1}
 B(1+\operatorname{tr}(S_D)/C+\det(S_D)/C^2)^{-1}.
\]
The field unit acts trivially since \(\operatorname{tr}(S_D^2)=(\operatorname{tr} S_D)^2-2\det S_D\) and \(v(\operatorname{tr}(S_D^2)/C)>0\). Both increments inside \(B\) have depth at least \(l\). Its linear term cancels the first phase exactly. The remaining argument of \(\psi\) is integral, so its negative has the same sign. Finally \(W(\delta_D B)/W(B)=\delta_D(C)^{-1}\) by the tame line change. This proves (4).

At \(a=1\), (4) reads
\[
    W_K((R-1-\delta)\xi_c)=\epsilon_k(s/c)\quad(c\ne0).          \tag{5}
\]
The notation on the left is multiplicative on virtual representations. Trace duality determines \(s\) uniquely. For the present tests we only need its compatibility under odd unramified extension. In such an extension \(M/K\), \(R_M\) remains irreducible by its slope denominator. The new digit \(s_M\) is Galois-fixed by (5) and conjugation, hence belongs to \(k\). On lines pulled back from \(K\) the virtual ratio is raised to \([M:K]\) by unramified induction, since both sides have equal dimensions and Swan. Comparing (5) on all \(c\in k^\times\) gives \(s_M=s\) by oddness. For general unramified degrees see [S8-equal §2](S8-equal.md).

## 3. Removing a lower residual at the endpoint

Let \(V=R-1-\delta\). If \(B\) has break one and \(P\) has dimension \(r\) with all breaks below one, then
\[
                   W_K(V B P)=W_K(VB)^r .                         \tag{6}
\]
This also applies over the unramified fields just used. For this argument unramified variation permits finite-image lifts component by component. Indeed at the upper level one the two sides of each virtual comparison have equal dimensions and equal Swan.

Expand \(P-r\) into integral combinations of \(\operatorname{Ind}_{J/K}(\lambda-1)\) as in [S7q-twists §3](../supplement/S7q-twists.md). All permutation jumps are below one. With \(h=\Psi_{J/K}\), the line \(\lambda\) has break strictly below \(h(1)\), and \(B_J\) has break \(h(1)\). Thus \(B_J\lambda\) has the same last character as \(B_J\). By induction in dimension zero it suffices to compare the two twists by these lines of \(V_J\).

If \(J/K\) is wild, convexity and a genuine positive slope change before one give \(2h(1/2)<h(1)\). All breaks of \(V_J\) are at most \(h(1/2)\) and its determinant is trivial. [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) gives one for both twists. If \(J/K\) is tame of ramification degree \(a\), then \(a\) is odd, \(h(1)=a\), and \(R_J\) has pure slope \(a/2\). Its rank and slope denominator force irreducibility. Apply (4) over \(J\). The two high lines give identical values because their last characters agree. Changing the additive character to one of conductor ideal the maximal ideal is harmless by the rank and determinant of \(V_J\). This proves (6).

## 4. Applying the calculation to each sector

The projection formula and induction in dimension zero give exactly
\[
                 A(Y)=W_K(V\xi_d Y_K).
\]
For \(y>1\) the test after twisting is still pure of slope \(y\), strictly larger than twice the slope of \(R\). Strict twisting gives the first line of (1). For \(y<1\) apply (6) to \(Y_K\) and (5) to \(\xi_d\).

At \(y=1\) take the unramified digit sectors as in [S7q-upper §1](../supplement/S7q-upper.md). A test orbit of length \(g\mid m\) has dimension \(m/g\) per digit, where \(g\in\{1,2,3,4\}\). After restriction to \(K\), only \(g=3\) can require a further extension to define an individual digit, and that extension has degree three. For an orbit over \(k\) take one representative \(b\) and its unramified field \(M/K\). On its eigenspace the test is \(\xi_b P\), with all breaks of \(P\) below one. Away from a coincidence, induction in dimension zero, (5) and (6) give
\[
      \epsilon_{k_M}\big((m/g)s/(d+b)\big).
\]
Taking the residue trace back to \(k\) sums over this orbit. The product gives (1).

At coincidence the degree forces \(m=g=4\), and there is one tame line in each of the four residual sectors. Use the representative \(b=d\) to specify \(\tau\) in (2). In that sector \(\xi_d^2=1\), giving precisely the last ratio of (2). All others use (5) and (6). For the **absolute** value, let \(\tau_i\) be the corresponding residue conjugates, so that the conjugate digits are \(d^{2^i}\), and put \(c_i=d+d^{2^i}\). Then
\[
   W_F(X\otimes Y)=W_K(R\tau)
       \prod_{i=1}^3\left[
         \psi_K([c_i]/t)^2\,\tau_i(t/[c_i])^2
                \delta(t/[c_i])\,\epsilon_k(s/c_i)\right].        \tag{7}
\]
The induction constant has exponent eight. The first factor can also be written \(W_K(R)\tau(t/[s])\) by the ordinary quadratic strict integral. Indeed the argument for \(R\) is \(S\), and the tame determinant twist contributes \(\tau(\det S)^{-1}\). Formula (7) needs no division by Euler factors of the replacement.

## 5. Swan and the choice of lift

The irreducible \(X\) has no pair inertia invariants against these smaller tests by the inertia-orbit criterion for unequal ranks. Its pair Swan is \(8m\) for \(y\le1\) off coincidence and \(8my\) above one. At coincidence three rank-two sectors over \(K\) have Swan two each, and \(R\tau\) has Swan one. Ground induction multiplies the sum by four, giving **28**. The corresponding Swan for \(X^\circ\) is only \(24\), and its tame sector can have inertia invariants. These differences are why (2) is stated at the level of central epsilon factors.

There are four unramified self-twists of \(X\). The four digit sectors are distinct on inertia and each is irreducible there by coprimality for \(R\). There are two lifts per family after fixing the determinant at the prime. The unramified quotient between them sends \(t\) to \(z\) with \(z^8=1,\ z^4=-1\). The standard and all off-coincidence values are unchanged. A single coincident test distinguishes them since \(z^{28}=-1\). Thus matching standards alone would not choose this last scalar.
