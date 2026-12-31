# Degree-two digits with a wild quartic residual entry

30 December 2026 · Arithmetic comparison for review

Take \(F\) with residue field exactly \(\mathbf F_2\), \(K/F\) unramified quadratic, \(k=\mathbf F_4\), \(d\in k\setminus\mathbf F_2\), and \(\sigma\) the nontrivial automorphism of \(K/F\). Use geometric reciprocity, prime \(t\), additive conductor ideal \(\mathfrak p_F\), and trace pullbacks. The line \(\xi_c\) is trivial on \(t\) and the residue lifts, with first digit \(c\) in the absolute trace pairing. In particular \(\xi_c\xi_b=\xi_{c+b}\).

Let \(R\) be an irreducible quartic over \(K\) of Swan \(a=1,2,3\). Put
\[
 \delta=\det R,\quad V=R-3-\delta,\quad X=\operatorname{Ind}_{K/F}(\xi_d R),
 \quad U=\operatorname{Ind}_{K/F}\xi_d,\quad
 U'=\operatorname{Ind}_{K/F}(\xi_d\delta),\quad X^\circ=3U\oplus U'.
\]
These are the \(9+135+144=288\) wild residual families in [S8-orbits §3](../supplement/S8-orbits.md). The determinant \(\delta\) is tame, \(V\) has dimension zero and determinant one, and both ground determinants are \(\delta|_{F^\times}\). The unramified permutation signs occur four times.

## 1. Result

There is a character \(H_R\) of \(G_4(k)=(1+Tk[T])\bmod T^4\), given explicitly in §5, such that for every irreducible \(Y\) of dimension \(m\le4\) and level \(y\), the central epsilon ratio
\[
         A(Y)=\frac{W_F(X\otimes Y)}
               {W_F(U\otimes Y)^3 W_F(U'\otimes Y)}
             =W_K(V\xi_d Y_K)                                      \tag{1}
\]
has the following values. The last equality is induction in dimension zero. If \(y=1\), write \(b_1,\dots,b_m\) for the leading digits with multiplicity. If \(y<1\), put \(b_i=0\).

* For \(y>1\), \(A(Y)=1\).
* For \(y\le1\) with no \(b_i=d\),
\[
              A(Y)= H_R\left(\prod_i(1+T/(d+b_i))\right).           \tag{2}
\]
* A coincidence forces \(Y=\operatorname{Ind}_{K/F}(\xi_d P)\) for an irreducible \(P\) of rank \(r=m/2\le2\) and level below one. Then
\[
        A(Y)=H_R(1+T)^r\,
             \frac{W_K(R\otimes P)}{W_K(P)^3 W_K(\delta P)} .        \tag{3}
\]
The residual pair in (3) is within the smaller rank-four comparison, including equal slopes. No general quartic-by-quartic comparison is assumed.

The standard is
\[
       W_F(X)=\psi_K([d]/t)^4\,\delta(t/[d])\,H_R(1+T/d).
\]
Indeed apply (2) to \(Y=1\) and use Tate averaging with \([d]/t\) on the four lines. The fourth power of the unramified induction constant is one, and the displayed additive fourth power is also one since \(4/t\) has positive valuation. For \(y<1\) the correction in (2) is exactly the \(m\)-th power of the standard correction.

## 2. A tame normalization

Choose a tame line \(\mu\) with \(\mu^4=\delta\), possible since \(|k^\times|=3\) and the prime value can be chosen separately. Put \(R_0=R\mu^{-1}\), so \(\det R_0=1\). For any positive pure-level \(B\) over \(K\),
\[
              W_K(VB)=W_K((R_0-4)\mu B).                           \tag{4}
\]
Indeed the difference of the two virtual inputs is \((4\mu-3-\delta)B\). The factor in parentheses is tame of rank zero and determinant one. Apply [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22). In particular centering the quartic need not preserve its prime lift. Formula (4) compensates by putting the same tame factor on the other side.

## 3. The 144 Swan-three residuals

Here \(R_0\) has slope \(3/4\). We use the arithmetic Fourier comparison in [S7-fourier §§1–4](../supplement/S7-fourier.md) over the residue field \(k\). We spell out the two changes from the binary formulation.

First, in equal characteristic the inverse local transform of a rank-four irreducible of Swan three is a rank-one input of Swan three. It has no tame character at the opposite puncture after the global extension used in that computation. Indeed the explanation in [S7q-upper §2](../supplement/S7q-upper.md) applies over any finite residue field. The determinant-one condition at output infinity forces the tame determinant at output zero to be trivial, since there is no nonconstant geometric tame character of the affine line. The only potentially nontrivial tame term at zero is the transform of the one tame input line at infinity, and a nontrivial Kummer character gives its inverse. Thus the input can be normalized to be trivial at infinity. Global reciprocity then gives the value of its line at a nonzero closed point \(c\) as \(H_R(\prod_\nu(1+T/c^\nu))\), with \(\nu\) the residue conjugates. The local conductor calculation [S7-fourier (5)](../supplement/S7-fourier.md) gives the sector multiplicity, with no assumption on the residual rank or slope other than the strict drop below one. Consequently (6) there gives precisely this character on the inverse leading polynomial at level one, and one at higher levels. The argument works for products of pure-level constituents. In mixed characteristic define \(H_R\) using the length-one partner of \(R_0\). Its independence of the auxiliary choice will also follow from §5.

Second, at the boundary a whole sector may be written \(\xi_c Q\) over its unramified digit field \(M/K\), with all breaks of \(Q\) below one. This follows by [S7q-upper §1](../supplement/S7q-upper.md), whose last-group bound and exhaustion by the unramified-field line digits use the residue cardinality of the stabilizer and work also over \(k\). Include \(\mu_M\) in \(Q\). In mixed characteristic apply [S7q-twists (2)](../supplement/S7q-twists.md) over \(M\) at both lengths one to
\[
                          ((R_0)_M-4)Q .
\]
This is a rank-zero input entirely below the cutoff. The line on the other side may be the linear Artin–Schreier line with the same digit. Induction in dimension zero returns exactly the equal-characteristic calculation above over the ground field with residue \(k\). This proves (2) for Swan three, even if \(Y_K\) has slope \(3/4\) before adding the scalar. No calculation of a pair at that earlier slope is needed.

### Higher tests over \(K\)

For clarity we give the rank bounds for extending [S7q-upper §§2–6](../supplement/S7q-upper.md) to this nonbinary ground field. Use (4) and let \(Z\) be any constituent of \(\mu\xi_d Y_K\) of level \(y>1\). In equal characteristic the preceding Fourier argument suffices. If \(v_K(2)\ge2\), use length two for \(1<y<2\) and strict twisting above \(3/2\), as in [S7-transfer §2](../supplement/S7-transfer.md). The virtual determinant is trivial, so comparison characters may be chosen freely.

Suppose \(v_K(2)=1\). Above \(3/2\) strict twisting suffices. At \(3/2\) all inertia-irreducible pieces have even rank by Swan integrality, hence are wild irreducible in these dimensions. Pass first to their unramified fields by induction. The last group acts by scalars. Central Brauer induction as in [S5-Hc §5](../supplement/S5-Hc.md) gives inducing lines from fields of permutation jumps strictly below \(3/2\), with line breaks \(h(3/2)\) for the respective index changes \(h\). No such field is tame since \(3e/2\) would not be integral at odd ramification index \(e\). Thus \(2h(3/4)<h(3/2)\) by the genuine positive slope change. Strict twisting gives one in each summand.

Only \(4/3\) and \(5/4\) remain. At \(4/3\) the test is induced from a line over a tame cubic. More generally for a line induced from a field with all permutation breaks below one, apply [S7q-upper §2](../supplement/S7q-upper.md) using the transformed length \(h(1)\) and [S7q-twists](../supplement/S7q-twists.md). The proof only uses \(h(1)\le e=v_J(2)\) in the inducing field \(J\), and the equal-characteristic identity over the original residue field. No uniqueness of the tame cubic is required.

At \(5/4\) the test is a wild irreducible quartic. For a two-block system the first field is ramified quadratic of jump one. The restriction of \(R_0\) stays irreducible of slope \(3/4\), since the index is unchanged through one and the upper group at one acts transitively on the two blocks and kills \(R_0\). The inducing test has transformed level \(3/2\) and the field has \(v(2)\ge2\). Use length two there. With four blocks but no two-block system, the primitive four-letter permutation quotient has a single wild jump by [S7q-upper §4](../supplement/S7q-upper.md). Below one use the preceding line reduction. At or above one the same transitivity and length-two argument applies, or strict twisting if the transformed test level reaches two.

For a primitive quartic use the projective four-dimensional binary symplectic space of [S7q-upper §§5–6](../supplement/S7q-upper.md). A tame fixed space gives two blocks after odd unramified restriction. Otherwise the odd tame order \(c\) is three or five. After adjoining a tame \(c\)-th root of a prime and odd unramified constants, the Frobenius-stable isotropic plane gives induction from a line. The odd steps raise the normalized ratio to an odd power, with no determinant correction by the unramified permutation signs and equal exponents. It has two-power order by Deligne–Henniart 4.2. For \(c=5\) the projective jump is single by irreducibility. For \(c=3\) the jumps are odd below \(15/4\), and three is excluded by the trivial rotation on the third unit grade. Thus there is again just one jump \(j\). If \(j<c\) the entire line field has permutation breaks below one over \(K\). Otherwise the line break is at least \(2j\) by the commutator and conjugate-unit argument in S7q-upper §6, strictly above twice \(3c/4\). This proves the higher formula in all cases. The binary cancellation used there for a rank-two test over a ramified cubic is not used here, since that requires test rank six.

## 4. The other 144 residuals

For \(a=1\) strict twisting gives one already at level one. For \(a=2\) it gives one above one. At one we show that the result is independent of all residual data below the leading digits.

For a line \(B\) of break one over an unramified extension \(M/K\) and any \(P\) of rank \(r\) with breaks below one,
\[
                 W_M(V_M BP)=W_M(V_M B)^r.                        \tag{5}
\]
Use the argument of [S84-arithmetic §3](S84-arithmetic.md). Expand \(P-r\) by [S7q-twists §3](../supplement/S7q-twists.md) into integral combinations of line differences induced from \(J/M\) of permutation breaks below one. With \(h=\Psi_{J/M}\), the two high lines in each difference have the same last digit at break \(h(1)\). If \(J/M\) is wild, \(2h(1/2)<h(1)\) and strict twisting applies. If it is tame, put \(e=e(J/M)\), odd. Every constituent of \(R_J\) has slope \(e/2\). Its dimension is two or four. It remains to verify independence of the lower digits of the high line in this case.

Use a conductor-one additive character on \(J\). For all these constituents take the smaller partners with parameters \(S_i\), including repetitions. Write \(S=\bigoplus S_i\). If the high line has strict coefficient \(C\) of valuation \(-e\), the product of its character comparisons divided by the four reference line factors and corrected by the tame determinant has value
\[
                        \psi_J(E_2(S)/C).                         \tag{6}
\]
Here \(E_2\) is the second elementary coefficient. To verify this, use the nilpotent comparison of [S6p-residual §3](../supplement/S6p-residual.md) at cut \(e\) against a line. All weak increments are strict at this odd integral cut. The first companion change has shift at least \(-\lfloor e/2\rfloor\), by \(v(c_j)\ge-\lfloor je/2\rfloor\) in its monic polynomial. The forward principal action at \(1+S_i/C\) has shift \(e/2>e/4\) and trivial trace phase, since \(\operatorname{tr}(S_i^2)=(\operatorname{tr} S_i)^2-2E_2(S_i)\) has valuation strictly above \(-e\). The center cancels by the tame determinant adjustment. The product reverse argument \(\det(1+S/C)\) is strict, with its trace term canceled by the monic frame. Terms of order at least three have positive valuation after pairing with \(C\). This gives (6), since the remaining argument is integral and its negative has the same residue sign. The computation needs the rank-four character-twist comparison only. Formula (6) is unchanged by replacing the line by one with the same last digit. This proves (5).

In particular \(W_M(V_M\xi_c)=\epsilon_{k_M}(s_M/c)\) for \(c\ne0\), with \(s_M=\overline{t E_2(S)}\) from (6) at \(e=1\). Define \(H_R(P)=\epsilon_k(s_K[T]P)\) when \(a=2\), where \([T]P\) denotes the linear coefficient. For the digit fields occurring over \(K\) the possible extension degrees are \(1,2,3\). At degree three, \(s_M=s_K\) by Galois invariance and the odd-power comparison on base digits as in [S84-arithmetic §2](S84-arithmetic.md). At degree two use the regular quadratic calibration of §5 on \(K\). It computes this same quotient as \(\epsilon_k(s_K\operatorname{Tr}_{k_M/k}(1/c))\) for regular \(c\). For \(c\in k\) the unramified square gives the same result. Combining with (5) gives (2).

## 5. Reading the character from the smaller split type

Use the ordinary parameter \(S\) of the partner of \(R\) over \(K\), \(P_S(Z)=Z^4+\sum_{j=1}^4 c_j Z^{4-j}\), and write \(\theta\) for the diagonal field principal action, with all copies. For \(P\in G_4(k)\) let \(\sum p_i(P)T^i=TP'/P\). Then
\[
 H_R(P)=\theta(\widetilde P(tS))^{-1}
       \epsilon_k\left(\sum_{j=2}^4\overline{t^{j-1}c_j}\,p_{j-1}(P)\right).       \tag{7}
\]
A coefficient lift is immaterial since a full extra digit makes the shift strictly larger than \(a/4\). Terms of degree four or more are invisible since \(4(1-a/4)>a/4\).

Indeed for each regular digit \(c\) of degree one or two let \(L_c\) be unramified induction of \(\xi_c\) and put \(P=\prod_\nu(1+T/c^\nu)\). By induction in dimension zero,
\[
 W_M(V_M\xi_c)= \frac{W_K(R\otimes L_c)}
                 {W_K(L_c)^3\,W_K(\delta L_c)}.
\]
Here \(M/K\) is the unramified digit field. The displayed quotient is known on the split side by the smaller character and quadratic comparisons [Ueda Q, Theorem I.1](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=5). Apply [S7-upper §3](../supplement/S7-upper.md) as in [S7-reciprocity (3)](../supplement/S7-reciprocity.md) at scalar cut one. The coefficient bounds \(v(c_j)\ge1-j\) suffice also with a repeated first type, using the full polynomial before taking diagonal actions. In mixed characteristic the negative companion of the dual detector supplies the plus signs in the lifted factors, and all reverse trace terms after frame cancellation are integral. The additional central value \(\delta(P_D(0))^{-1}\) cancels exactly with \(W_K(\delta L_c)/W_K(L_c)\) by line induction and tame twisting. The remaining expression is the right side of (7), computed independently of (2).

For \(a=2\) this reduces to \(\epsilon_k(s_K p_1(P))\) by strict evaluation and the trace-square bound in §4. For \(a=1\) it is trivial. For \(a=3\), the linear and irreducible quadratic factors generate \(G_4(k)\). Indeed all degree-two polynomials with constant one are available by multiplication, and \((1+xT)(1+T^2)/(1+xT+T^2)\) gives \(1+xT^3\) modulo \(T^4\). Thus (7) identifies the entire character, independently of the centering in §2.

## 6. Coincidences and conductors

At coincidence apply the digit decomposition to \(Y\). Its digit orbit is exactly \(\{d,d^2\}\), so the residual \(P\) in (3) has rank \(r\le2\) and slope below one. The two sectors after restriction and twisting are \(P\) and \(\xi_1 P^\sigma\). Use the preceding level-one formula on the second, including its residual part, and retain the first exactly. This gives (3). The ground pair Swan is \(8my\) above level one, \(8m\) at or below one off coincidence, and
\[
                    8r+2\operatorname{Sw}_K(R\otimes P)
\]
at coincidence, by unramified induction. The true pair Euler factors are one by irreducibility and unequal ranks. The comparison with \(X^\circ\) is a ratio of central epsilon factors, without an assumption that the replacement has trivial Euler factors. Unramified variation and the matched determinant give the usual restorations of the epsilon functions.
