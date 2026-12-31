# A direct pair comparison for every non-scalar sector

We can prove the pair comparison for all $8,070+675+288=9,033$ non-scalar families without applying the local Langlands correspondence in rank eight. The inputs are classical local Langlands **through rank four**, including its pair factors throughout that range, analytic automorphic induction, the Bushnell–Henniart comparison with compact induction, and, in equal characteristic, global Langlands and local–global compatibility **for the tests of degree at most four**. We use the rank-eight trace formula and Rankin–Selberg theory. This is a relative proof. The same projection treats 171 scalar families by a separate choice of unramified field, as explained below. We use the lower pair laws as established results.

## The projection identity

Write $E/B$ for a cyclic unramified extension of degree $D$, $\psi_E=\psi_B\circ\operatorname{Tr}_{E/B}$ and $\mathcal X$ for the $D$ characters of $B^\times/N_{E/B}E^\times$. In the standard Rankin–Selberg convention put
$$
\lambda_{E/B}(\psi_B)=
\frac{\prod_{\eta\in\mathcal X}\varepsilon_B(s,\eta,\psi_B)}
     {\varepsilon_E(s,1,\psi_E)} .
$$
This is independent of $s$. If the largest ideal of triviality is $\mathfrak p_B^c$, then $\lambda=(-1)^{c(D-1)}$ by the formula for an unramified character. For products of local fields multiply the constants for each factor.

Let $\tau$ be a supercuspidal of $\mathrm{GL}_a(E)$, $a\le4$, regular under $\operatorname{Gal}(E/B)$, and let $\Pi=\mathrm{AI}_{E/B}\tau$ be its analytic, twisted-character lift. For a supercuspidal $\pi$ of $\mathrm{GL}_b(B)$, $b\le4$, set $Y=C_B^{-1}(\pi)$ and $\pi_E=C_E(Y|_{W_E})$ with $C$ the established lower correspondence, extended by normalized parabolic induction for an essentially tempered direct sum. Then
$$
\gamma_B(s,\Pi\times\pi,\psi_B)
=\lambda_{E/B}(\psi_B)^{ab}\,
 \gamma_E(s,\tau\times\pi_E,\psi_E). \tag{1}
$$
In particular the exponent is $ab$, not $Dab$. We need $Da=8$ and also $Da\le4$. A common unramified shift on each side allows reduction to unitary data since unramified characters of $E$ descend along the norm. For unitary data all factors are tempered, and equality of $\gamma$ after removal of the constant recovers the individual $L$ and $\varepsilon$ identities. Indeed the zeros from the reciprocal $L(s)$ have $\Re(s)\le0$ and the poles from the dual factor at $1-s$ have $\Re(s)\ge1$. In the rank-eight application the two Euler factors are one, as seen below.

## Characteristic zero

[Bushnell–Henniart–Kutzko, Ann. Sci. ENS 31 (1998), §2.6(c), p. 543, Appendix A.5 (4) and A.6–A.8, pp. 555–557](https://www.numdam.org/item/10.1016/s0012-9593%2898%2980106-7.pdf#page=8) give separately the epsilon quotient and the Euler factor identity with $\pi_E$ the Arthur–Clozel base change. The appendix uses global automorphic lifts, unramified Satake parameters, functional equations and highly ramified twists. The axioms introduced in their §3.1 are not hypotheses of §2.6. Their §2.1 restricts the argument to characteristic zero.

Here is one way of checking the required compatibility of that base change with arithmetic restriction without assuming any compatibility in degree eight. For each quadratic unramified step use the two identities just cited, temporarily writing analytic base change on the right. The arithmetic counterparts follow from the tensor projection formula and local induction in virtual dimension zero. Starting with reciprocity for $\mathrm{BC}_1$, proceed in the order
$$
 \mathrm{AI}_{2},\quad\mathrm{BC}_{2},\quad
 \mathrm{BC}_{3},\quad \mathrm{AI}_{4},\quad\mathrm{BC}_{4},
$$
where the subscript on induction is the output rank.

* To prove induction compatibility in rank $2h$, test against ranks $\le h$ for which base change is already known. For regular data, both candidates are supercuspidal by BHK §2.5 and cyclic Clifford theory. For nonregular data, the arithmetic irreducible upstairs is invariant by equivariance of the lower maps. It extends downstairs since the quotient is cyclic, by rescaling an intertwiner for its generator. Its analytic partner is thus the base change of a rank-$h$ partner already treated. BHK §2.6(a) and the elementary arithmetic formula give the sum of the two twists.
* For base change in rank $j$, test upstairs against supercuspidals of ranks $h\le\lfloor j/2\rfloor$. Their inductions in degree $2h\le j$ have just been identified. The same two factor formulas now give equality for the base change candidates. If the restriction is irreducible, analytic base change is supercuspidal by BHK §2.4 and compatibility with the quadratic self-twist. If the restriction splits, either summand is regular and induces the original arithmetic representation, so BHK §2.6(b) and the already established induction in rank $j$ give the required sum directly.

In either supercuspidal comparison equality of central characters follows by varying the additive character in the degree-one comparison. Apply [Jacquet–Liu, Theorem 1.3, pp. 2–3](https://arxiv.org/pdf/1601.03656#page=3). Iterate quadratic steps via BHK §2.3 and the compatibility of analytic base change with the tempered parabolic sum. This gives (1) for all unramified degrees $2,4,8$ in use. The same comparison for $\mathrm{AI}_{E/B}$ of output rank at most four now works for composite $D$ and regular data, by testing directly and invoking the converse theorem. It requires no transitivity in rank eight.

## Characteristic two

The printed [Henniart–Lemaire, Mém. SMF 124 (2011), III.3.6(b), p. 147](https://numdam.org/item/10.24033/msmf.436.pdf#page=155) compares two induced partners of equal upper rank. It does not by itself give (1). We can obtain the required mixed formula from their trace construction as follows. In this section we call that source HL and use [Henniart–Lomelí, *Uniqueness of Rankin–Selberg products*, §§2.2–2.6, Theorem 3.3](https://arxiv.org/pdf/1305.5452) for multiplicativity, the global functional equation and test globalization.

Identify $B=\mathbf F_q((T))$ and $E=\mathbf F_{q^D}((T))$, and take the constant extension
$$
 k=\mathbf F_q(T),\qquad k'=\mathbf F_{q^D}(T),\qquad v_0=(T).
$$
Write $\Psi$ for the residue character attached to $dT/T$, composed with the residue traces to $\mathbf F_2$, and use its trace pullback over $k'$. The local ideal exponents are one at $0,\infty$ and zero elsewhere. Both special places are inert. Thus $\prod_v\lambda_v=1$ with $\lambda_v=\prod_{w\mid v}\lambda_{k'_w/k_v}(\Psi_v)$. All other choices of the local character at zero follow at the end by scaling.

1. **Induced representation.** By [HL III.4.1–4.9, especially 4.3 and 4.6–4.9, pp. 152–160](https://numdam.org/item/10.24033/msmf.436.pdf#page=160), there are cuspidal automorphic representations $R$ of $\mathrm{GL}_a(\mathbb A_{k'})$ and $S$ of $\mathrm{GL}_{Da}(\mathbb A_k)$ having the prescribed components $\tau,\Pi$ at zero and satisfying Satake induction at almost every place. Their choice of an additional unramified inert place of large residue cardinality and a split place is possible here by choosing closed point degrees coprime to $D$ and divisible by $D$, respectively. This step is the trace comparison in Chapter III. No global parameter for $S$ is used. By III.4.3,
$$
 \omega_{S_v}=\Delta_v^a\prod_{w\mid v}
          \omega_{R_w}|_{k_v^\times},\qquad
 \Delta_v=\det\left(\bigoplus_{w\mid v}
                \operatorname{Ind}_{w/v}1\right).
 \tag{2}
$$
Indeed $\Delta_v$ is the localization of the product of the $D$ global cyclic characters, i.e. the power $D(D-1)/2$ of a generator. HL III.3.8, Remark (1) gives supercuspidality of the regular local lift.

2. **Test.** Globalize $\pi$ to a cuspidal $P$ over $k$ by [Henniart–Lomelí, Theorem 3.3, p. 6](https://arxiv.org/pdf/1305.5452#page=6). Its support at every place other than zero consists of characters, including at $1,\infty$ where it may only be a subquotient of a principal series. Over $k'$ take the automorphic sum $Q$ attached to restriction of its global parameter. The construction and local–global theorem in [HL IV.3.11–3.13, IV.4.1–4.3, pp. 178–180](https://numdam.org/item/10.24033/msmf.436.pdf#page=186) identify $Q_w$ at every place by restriction of the local parameter of $P_v$. In particular $Q_0=\pi_E$, and away from zero the cuspidal support consists of the norm pulls of the characters in the support of $P_v$. This remains true for a Steinberg segment, since restriction preserves the underlying Weil character sum. Each constituent of the global parameter used here has degree at most $b$. The global functional equation for $R\times Q$ means the product of the functional equations for the cuspidal summands of $Q$.

3. **Isolate zero.** Take a finite set $V$ containing $0,1,\infty$, all ramification and every exceptional place of Satake induction. Choose a unitary idele class character $\chi$ trivial at zero, unramified outside $V$, and of arbitrarily high even conductor $2l_v$ at each $v\in V-\{0\}$. For the rational function field the idele class group splits as
$$
 \mathbf Z\times\Big(\prod_v\mathcal O_v^\times\Big)/\mathbf F_q^\times
$$
using a prime idele at zero to split degree. Choose each unit character trivial on the residue roots and nontrivial on the last prescribed principal grade, and the degree character trivial. Twist $P$ by $\chi$, $Q$ by $\chi\circ N_{k'/k}$. At places outside $V$ Satake induction, restriction and the projection formula give equality of partial Euler products for $S\times(P\chi)$ and $R\times(Q\chi_{k'})$, and also for the duals. Apply the global functional equations. We get
$$
 \prod_{v\in V}\gamma_v(S_v\times P_v\chi_v)=
 \prod_{v\in V}\lambda_v^{ab}\prod_{w\mid v}
     \gamma_w(R_w\times Q_w\chi_w).
 \tag{3}
$$
Here $\chi_w=\chi_v\circ N_{w/v}$ and the local characters of the additive groups are understood. The constants can be inserted because their product is one.

4. **Each auxiliary place cancels.** Fix $v\in V-\{0\}$. By multiplicativity it suffices to treat one character $\xi$ of the twisted test support and its norm pulls $\xi_w$. These have arbitrarily high even conductor, since the extension at every place is unramified, the residue trace is surjective and the original supports are fixed. Let
$$
 A_w=\omega_{R_w}\oplus 1^{\,a-1},
 \qquad U_v=\omega_{S_v}\oplus 1^{\,Da-1},
 \qquad Z_v=\bigoplus_{w\mid v}\operatorname{Ind}_{w/v} A_w .
$$
These are Weil representations built from characters using reciprocity. In particular, $U_v$ does not use a parameter of $S_v$. By (2), $\dim U_v=\dim Z_v$ and $\det U_v=\det Z_v$. The high character calculation just below and multiplicativity down to Tate factors give
$$
\begin{aligned}
 \gamma_v(S_v\times\xi)
 &=\gamma_v(U_v\otimes\xi)
  =\gamma_v(Z_v\otimes\xi)\\
 &=\lambda_v^{a}\prod_{w\mid v}
        \gamma_w(A_w\otimes\xi_w)
  =\lambda_v^{a}\prod_{w\mid v}\gamma_w(R_w\times\xi_w).
\end{aligned}
$$
The middle equality on the first line is [Deligne–Henniart, Theorem 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22), applied to $U_v-Z_v$ against the line of break $2l_v-1$, taken larger than twice the largest break of the fixed data. All the high-twist Euler factors are one and the conductors agree. The second line is arithmetic induction in virtual dimension zero and the tensor projection formula. Multiplying over the $b$ characters gives the required local cancellation in (3).

**High character calculation.** Two fixed irreducible generic representations of the same degree and central character have equal $\gamma$ factors against every sufficiently highly ramified character of even conductor. This special case follows directly from the Godement–Jacquet functional equation. Its agreement with the standard rank-one test is recorded in [HL II.4.2, remark (2), p. 84](https://numdam.org/item/10.24033/msmf.436.pdf#page=92), immediately following the formula for the induction constant. Let $\psi$ have ideal exponent $c$, let $\xi$ have conductor $2l$, and take $l$ large enough for both representations to have a matrix coefficient normalized to one on $J=1+\mathfrak p^lM_n(\mathcal O)$. Choose $u$ with $v(u)=c-2l$ and $\xi(1+x)=\psi(ux)$ on $\mathfrak p^l$. The test function
$$
 \Phi(g)=1_J(g)\,\xi(\det g)^{-1}
$$
on the matrix algebra has Fourier transform supported on $uI+\mathfrak p^{c-l}M_n(\mathcal O)=uJ$ by determinant linearization. The direct zeta integrals for the twisted coefficients are equal and nonzero. On $uJ$ the dual coefficients agree by the common central character, so the dual integrals agree as well. This proves the claim by the functional equation. In particular we may replace the representation by the irreducible unitary principal series with characters its central character and copies of $1$.

Only zero remains in (3), where $\chi_0=1$. This proves (1). Scaling the additive character there gives (1) for any $\psi_B$ since (2) supplies the determinant sign and $\lambda(\psi_B(z\,\cdot))=\Delta(z)\lambda(\psi_B)$. No transitivity assertion from HL III.3.12 or rank-eight compatibility from IV.5.3 enters. For regular induction in output ranks $\le4$, (1), the lower pair laws and the half-rank converse identify the analytic lift with ordinary Weil induction.

## Applying the formula to the manuscript

Take a non-scalar digit over $K/F$ of degree $f=2,4,8$, write $A=\rho R$ and $X=\operatorname{Ind}_{K/F} A$. Use the **same** unramified field $E/F$ as in the manuscript's induction calculation, with $K\subseteq E$ and $D=[E:F]$. Do not pass from an analytic induction by stages to a one-step induction in degree eight.

* For the tame families take the specified upper line $\alpha=(\rho\circ N_{E/K})\tau_{\mathrm{tame}}$ and $E=F_8$. It is regular over $K$ by construction and over $F$ by the digit.
* For the wild families use the upper cuspidal $\tau$ over $E$ supplied by the already used Bushnell–Henniart parametrization over $K$. Its analytic lift to $K$ is $C_K(A)$ of rank at most four. Put $\alpha=C_E^{-1}(\tau)$. Regularity over $K$ and the lower compatibility just established give $\operatorname{Ind}_{E/K}\alpha\simeq A$, including the identity case $E=K$. By arithmetic transitivity $\operatorname{Ind}_{E/F}\alpha=X$, so $\alpha$ is regular over $F$ and the same holds for $\tau$ by equivariance.

In both cases set $\tau=C_E(\alpha)$ and use the manuscript's compact-induction calculation for $\mathrm{AI}_{E/F}\tau$. For a test $Y$ of rank $b\le4$, write $a=8/D\le4$. Then
$$
\begin{aligned}
\gamma_F(\mathrm{AI}_{E/F}\tau\times C_F(Y))
&=\lambda_{E/F}^{ab}\gamma_E(C_E(\alpha)\times C_E(Y|_{W_E}))\\
&=\lambda_{E/F}^{ab}\gamma_E(\alpha\otimes Y|_{W_E})\\
&=\gamma_F(X\otimes Y).
\end{aligned}
$$
The first equality is (1), the second is lower pair compatibility, and the third is arithmetic induction. Since $X$ and $Y$ are irreducible of unequal ranks, inertia invariants of $X\otimes Y$ vanish. Otherwise this invariant space, stable under a Frobenius lift, would contain an eigenline giving an unramified twist equivalence. The supercuspidal pair on the left also has trivial Euler factor by unequal ranks. The same holds for the duals. Thus the identity includes the epsilon functions, with the correct scalar. The prescribed central character follows by the determinant formula for induction or by scaling $\psi$. The construction commutes with unramified twist by the analytic character identity. If desired, uniqueness among rank-eight supercuspidals with these factors follows by the half-rank converse theorem.

## The 171 scalar families with a nontrivial stabilizer

For the scalar digit first twist by the inverse binary break-one line to get $Z$. For an unramified stabilizer of order $D>1$ take the degree-$D$ extension and extend one inertia constituent to its stabilizer, choosing the action of Frobenius to the power $D$ given by $Z$. Its dimension is $8/D$ by Clifford theory and it is regular over the ground field. Apply (1) to this representation's lower partner and move the binary twist back to the test. This gives the full pair law for $30,0,4,0,67,0,70,0$ families in increasing residual Swan order. No explicit choice of a historical scalar type is required. The short list in the accompanying paper then identifies the answer by its measured factors.

## Exact dependence on the compact-induction comparison

[Bushnell–Henniart, *To an effective local Langlands correspondence*, §§5.6–5.8, 9.1–9.6, especially (9.2.4) and (9.6.5), pp. 56–63](https://arxiv.org/pdf/1103.5316#page=56) compares **analytic automorphic induction** with the algebraic type. In the case where the tame parameter field is unramified and $p=2$, the character of (9.6.5) is trivial on units and takes a ground prime to $(-1)^{a(D-1)}$. This is a separate normalization from $\lambda^{ab}$ in (1). The argument uses the endo-class lifting result of [Bushnell–Henniart, *Local tame lifting IV*, §7.1 Corollary](https://doi.org/10.1112/S0024611503014114) in §9.1 and the twisted character formula and normalized transfer factor in §§9.2–9.6. The displayed calculation of (9.6.5) does not invoke a rank-eight Weil parameter, the pair law (1), or the full comparison of their Langlands maps. Their note on characteristic on p. 8 uses the availability of analytic induction and base change in positive characteristic. The lifting theorem is an imported representation-theoretic input. We checked its stated role via §9.1 and the published abstract. We have not audited the original 2003 proof in full. Our conclusion is relative to this input.

This argument uses full lower pair compatibility. In particular $D=2$ allows $a=4$, so tests over $E$ of ranks three and four cannot be dropped on the basis of rank alone. Equality of the lower maps with Ueda's in their comparison range follows by converse, but citing Ueda's half-rank pairs alone would not justify every equality above. The construction here uses no rank-eight inverse correspondence at any stage. An identification afterwards with the established rank-eight partner, if included, is a corollary obtained by uniqueness.

