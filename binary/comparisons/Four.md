# Swan four under the established correspondence

We identify the original choices for torsion four and the self-dual choice for the twelve full classes of torsion two. We use $\mathcal L$ for the existing correspondence, with its pair identities, and BH for Bushnell–Henniart, [*To an effective local Langlands correspondence*, v2](https://arxiv.org/pdf/1103.5316v2). We use the notation and induction conventions of [Types](Types.md). These arguments use the known correspondence to compare a specified candidate.

## The 54 torsion-four families

Take the labels $(a,\xi,b)$ of [S4-four §1](../supplement/S4-four.md), of simultaneous Frobenius period four on $(a,\xi)$, with $b^2=\xi(a)$. Write $E=F_4$, $T=F_f$ where $f$ is the degree of $a$, and $m=4/f$. The inducing quadratic $A$ over $E$ has $\det A|_{\mu_E}=\xi$, $\det A(t)=1$ and $W_E(A)=b^{-1}$. In fact $A=D_a\theta\nu$ with $\theta^2=\xi$, $\theta(t)=1$ and $\nu(t)=\theta(a)/b$. The epipelagic tame-twist formula gives $W_E(A)=\theta(a)^{-1}\nu(t)$. This uses the normalized $D_a$ with standard root one and determinant digit $a$ in [Bushnell–Henniart §§2.1–2.3](https://arxiv.org/pdf/1302.4304#page=6).

Use the period-two companion $\beta$ with $\beta^2=[a]/t$ on two copies of $E$ over $F$. For separability take
\[
 S=\begin{pmatrix}0&[a]/t\\1&t\end{pmatrix}.
\]
Then $F[S]=P_0$ contains $T$ by lifting the residue of $tS^2$, and $P_0/T$ is totally ramified quadratic since $tS$ has Eisenstein polynomial $X^2-t^2X-t[a]$. This parameter represents exactly the stratum of the note. Its difference from $\beta$ has shift one and $S\beta^{-1}\in1+\mathfrak P^3$ for the period-two radical $\mathfrak P$. Thus the simple character on $H^1=J^1=1+\mathfrak P$ is unchanged and takes value one on $S\beta^{-1}$. This choice also has $\operatorname{Tr}_{P_0/T}S=t$.

Use BH §§5.4–5.8 with $P=P_0E$. The full Heisenberg extensions $\kappa,\kappa_E$ in (5.6.1) are one-dimensional. Take the normalization of §5.6 with $t$ and $\mu_E$ in their kernels. The normalized compact action is trivial on the simultaneous residue lifts from $\mathrm{GL}_m(\mathcal O_T)$. Indeed it factors through the residue quotient since the trace character of $\beta$ is trivial on simultaneous first congruence elements. Its character factors through determinant since the only possibilities are $\mathrm{GL}_4(\mathbf F_2)$, $\mathrm{GL}_2(\mathbf F_4)$ or a multiplicative group. The determinant on $\mu_E$ surjects onto $k_T^\times$ by the residue norm. Equation (5.6.1) at the identity gives its sign $+1$. Apply it again to $x=[a^{-1/2}]S$. We have $t x^2\in U_P^1$, so $x\in {}_pJ_E(t)$, and therefore
\[
                       \kappa_E(S)=\kappa(S).
\]

The upper epipelagic type for $\mathcal L_E(A)$ may be taken at this same $S$ by the determinant digit, center and root classification of Bushnell–Henniart §2.2. Its scalar on $S$ is $b$ since $\psi_E(t)=1$. Write the upper type as $\chi\odot\kappa_E$ with $\chi$ tame on $E^\times$. On residue scalars and on $S$ this says
\[
 \bar\chi^2=\xi,\qquad \chi(N_{P/E} S)\kappa_E(S)=b .
\]
Thus $\chi$ is regular for $E/T$. In BH (9.6.5) the unramified induction correction is trivial since the wild degree is two, the unramified degree is four and the residue characteristic is two. BH §3.6 gives the Green label $\bar\chi^2=\xi$ downstairs and the scalar $\chi(N_{P_0/T} S)\kappa(S)=b$. The norms here agree by unramified scalar extension. The scalar on $\beta$ is also $b$. These are all the data of [S4-four §1](../supplement/S4-four.md). This proves equality with $\mathcal L_F(\operatorname{Ind}_{E/F}A)$, including both lifts of each of the $3+6+45=54$ families. The two apparent prime signs are fixed by $b$, without invoking any pair integral in rank eight.

## The twelve classes of torsion two with distinct conjugate interiors

Take $E=F_2$, $k=\mathbf F_4$. Follow [S4-interior §1](../supplement/S4-interior.md) literally. For the self-dual raw quartic $A_0$ use the endo-class of its actual quartic partner $\mathcal L_E(A_0)$. In [S4-contact §1](../supplement/S4-contact.md) this is the instruction to take the unique $p$ giving the class of $A_0$. We explain why this choice, followed by the single sign test in that note, suffices under established LLC. It is unnecessary for this proof to read the class from the two proposed numerical probes.

**Reading the interior class.** A rank-four supercuspidal of torsion one and Swan two has a totally ramified parameter field of degree four by the maximal type and torsion formulas in BH §§4, 6.3. Its period-four stratum has index two. We give the elementary normal form to explain how to read the label without any probe evaluation. Use the chain of [S4-contact §1](../supplement/S4-contact.md) with one-dimensional $k$-layers indexed cyclically by $i\bmod4$ and chain shift $\Delta e_i=e_{i+1}$, $e_{i+4}=te_i$. The parameter $Y$ has shift $-2$ in chain units. The initial symbol of $tY^2$ is a constant $d$ on the layers, since this is a field unit in a totally ramified extension. Rescaling the layers puts the initial shift at $\gamma=s\Delta^{-2}$ with $s^2=d$ on residues. Write the next grade as $\Delta^{-1}\operatorname{diag}(p_i)$, using residue coefficients.

On the shift-one grade the symbol of $tY^2-[d]$ has entries $s(p_i+p_{i-2})$. Either both parity sums are nonzero or both vanish, since a nonzero initial field symbol is invertible on the graded space. The vanishing case is impossible. Conjugation by $1+\Delta\operatorname{diag}(u_i)$ changes the $p_i$ by $s(u_i-u_{i-2})$ modulo the order. If both sums vanished this would remove the whole next grade. A diagonal grade-zero map with alternating values would then commute with the parameter modulo the order without being a field multiplication modulo the radical, contradicting the simple stratum condition $k_0<0$. Thus both sums are nonzero. Conjugation of the kind just used places them at positions zero and one. Independent even and odd layer rescaling multiplies these entries by reciprocal factors. Since squaring is bijective they may be made equal to a unique $p\ne0$. Replacing the parameter modulo the order by the displayed $Y$ of S4-contact gives the same simple-character set by equivalence of simple strata.

For clarity, the leading $d$ and the product of those two sums can be read in the character itself. The restriction to $U^2$ is the trace character of $\gamma$ by shift, so its grade-two character determines the leading maps. On a shift-one shear from one parity to the other, repeated after two positions to commute with $\gamma$, the predecessor determinant is one, and the normalized trace of the perturbation pairs the shear coefficient with the opposite parity sum. These are exactly the two radical directions of (1) in S4-contact over $E$. Conjugation by $U^1$ does not change the two evaluations, since the commutator pairing on those directions vanishes. A chain normalizer preserving the leading maps rescales these two sums reciprocally or exchanges them. By BH §§2.1–2.2 equivalent realizations on this chain are conjugate and their orders agree under conjugacy, so the product $p^2$ is invariant. This gives the same three class labels. The exceptional rank-two label is $d$ by the approximation of shift $-2$ and the conductor formula, as in [Second-layer §2](../supplement/Second-layer.md). The correspondence matches this label by preservation of pair conductors.

**Descent and the sign.** The two conjugate upper endo-classes are distinct in II and III. Indeed the full quartic type has no residue extension and the field norm acts by fourth powers on residue units. Thus two partners in the same class differ by a tame twist, whereas the arithmetic classes are distinct modulo tame twists. The latter is the orbit condition in the two rows of [S4-two §1](../supplement/S4-two.md). BH (2.3.1)–(2.3.4), (5.8.2) and §9 give the simple character of the lower partner of $X_0=\operatorname{Ind}_{E/F}A_0$ by restriction and descent, with multiplicity one. In particular it is the class constructed in S4-contact using the same interior character.

There is no further finite-label ambiguity in the self-dual raw lift. On the first radical grade the normalized operators of S4-contact (1) are real translations and signs. Indeed all traces in those characters are integral by the bound $-2+1=-1$ in period-four chain units, so the phases have order at most two. The paired even and odd directions modulo radical give the translation and sign model, and conjugation by the field prime exchanges the directions. The normalized Fourier operator $U$ of §2 is real and orthogonal, as are the residue permutations. Hence the displayed extension is self-dual. For the other self-dual type, namely the actual partner of $X_0$, conjugate onto the same simple character. By BH (3.4.2) and the uniqueness of compact induction from this fixed full-degree character, its ratio to the displayed extension is a tame character of the parameter field, and self-duality makes its square trivial. The residue group has order three. The ratio is therefore one on units. Only the choice $U$ or $-U$ survives.

The twist of prime value $i$ interchanges these types since the determinant of a parameter-field prime has ground valuation two. Against $D$ in II the pair Swan is six. Against $B_0$ in III it is fourteen. These exponents can also be read using just the upper quartic partner. A rank-two label meeting $d$ has pair Swan three by the predecessor distance of $1/4$ and the quadratic structure function $1/4+x/2$, multiplied by the rank product eight. A distinct label gives four. The upper restrictions of the indicated tests contribute respectively $3$ and $3+4$, then induction multiplies by two. This uses the ordinary conductor theorem of [Bushnell–Henniart §5.4](https://arxiv.org/pdf/1510.01528v2#page=24) and lower-rank pair preservation. The prime twist therefore negates the selected phase. The actual partner is one of the two choices and satisfies the selected comparison, so the sign rule in S4-contact picks it uniquely.

Finally, for a residue twist $\tau$ of $A_0$ the induced partner changes its field action by $\tau\circ N_{P_0/E}$, where $P_0/E$ is the quartic parameter field. This is precisely BH (9.1.3) and (3.1.1), since the multiplicity is one and the maximal tame part is $E$. It is the transport rule of S4-contact §4. This proves the pair identities for all $3+9=12$ families, with all unramified shifts, when selecting the upper class from the actual quartic partner. Deriving that class from just the two sign probes is a separate computational assertion.

## The repeated family I

Here we use [Ueda R §25.2, Lemma 25.2, p. 178](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=178), with its actual Part 6 hypotheses on p. 177. They hold by taking the established correspondence over all finite separable extensions at all prime-power degrees. This invokes the preprint's disjoint replacement lemma, not its bounded comparison in degree eight.

Let $P$ be the raw quartic of [S4-two §3](../supplement/S4-two.md), $\eta$ the unramified quadratic character, and $T'=\operatorname{Ind}_{E/F}\vartheta$ the tame quadratic with $\vartheta(t)=1$ and nontrivial cubic residue label. Write $X=P\otimes T'$. On wild inertia $X$ has precisely two copies of the constituent of $P$. BH §§6.1–6.3 put the actual partner on the same simple character as the proposed multiplicity-two type. There is precisely one finite cuspidal of $\mathrm{GL}_2(\mathbf F_2)$, since the two nontrivial characters of $\mathbf F_4^\times$ form one regular orbit. Hence the two lifts differ by an unramified twist $z$ and have identical centers, so $z^8=1$.

Use just the test $D$, of rank two and Swan one. Its class differs from that of $P$ by degree. Use the actual one-copy operator of $\mathcal L_F(P)$ for $T_1$. The product of the simultaneous characters for $\mathcal L_F(P)$ and $\mathcal L_F(P)\eta$ is $\eta\circ N_{H/F}$ on the totally ramified quartic parameter field $H$. This is exactly the character used for the repeated type. Even the action on a prime is specified. Lemma 25.2 now equates its factor against $D$ to the product for those two one-copy types. On the arithmetic side the same replacement holds with $P$ and $P\eta$, since $T'-1-\eta$ is tame of rank zero and determinant one and $P\otimes D$ has no wild invariants. Thus the proposed type and the actual partner agree on this test. The pair Swan is $2\cdot3=6$ by the single-copy contact conductor, also obtained from the structure function below. Consequently $z^6=1$. The remaining possibilities $z=\pm1$ are self-twists. This proves the actual prime scalar of the original type I assignment.

## The six torsion-one families

The following proof uses the raw arithmetic models of [S4-wild §1](../supplement/S4-wild.md) and the field and character constructions of [S4-types §§2–3](../supplement/S4-types.md). It replaces all pair evaluations beyond the single orientation observation in [S4-assembly §1](../supplement/S4-assembly.md). In particular we use **equality** of the observation under the two assignments. The proof does not rely on any tabulated absolute value for that observation.

### Contact conductors

The two observations on an unramified family needed here are
\[
 C_D(V)=\operatorname{Sw}(V\otimes D),\qquad
 I(V)=W(V)^2/\det V(t),
\]
with the Rankin–Selberg pair and center in the split formulas. The first is unchanged by unramified shifts. For the second, the numerator and denominator change by the same eighth power. We claim the following identifications.

| Arithmetic family | Split family | $C_D$ | Additional invariant when needed | Orientation test and its Swan |
|---|---|---:|---|---|
| $J$ | $B$ | 5 | | $D$, 5 |
| $Q$ | $C$ | 6 | | $P$, 11 |
| $M_r$ | $A_u$ | 7 | $r=u^{-1}$ | $D$, 7 |

We recall the arithmetic verification in equal characteristic. These tests and their products have all breaks strictly below one, so the length-one transfer carries both conductors and local constants, including determinant values on corresponding primes, into mixed characteristic.

* For $J=D\otimes D_4$ the identity $D\otimes D=1+\operatorname{Ad}D$ gives Swan $1+12/3=5$, since $D_4$ has slope $1/4$ and the projective quadratic has slope $1/3$.
* For $Q$ on $u^4=t(1+u)$ the restriction of $D$ is a tame rank-two representation times the line $\operatorname{AS}(1/u)$. Indeed after the tame step $w^3=t$ the projective equation $x^4+x=1/w$ has $x=u/w$, and $x^3=1+1/u$ gives the central character on wild inertia. The two copies of this sign cancel. The inducing pair has rank four and Swan two. Its induction adds four to the Swan by the different exponent four. Thus the result is six.
* For $M_r$ on $u^8=t(1+u)$ write $v^7=t$, $x=u/v$ over enlarged unramified constants. The splitting equation is $x^8+x=1/v$. The line at $r=-1$ is $\operatorname{AS}(u^{-3})$, by testing the prime and the two unit generators. Since $u^{-1}=x^7+1$, reduction modulo Artin–Schreier differences gives $\operatorname{AS}(x^{21}+1)$. Under translation by $b\in\mathbf F_8^\times$ the difference has reduced degree 17, with coefficient $b^4$, whereas the changes from varying $r$ have break at most 14 after the tame step. Thus the eight translated characters are distinct and still act nonscalarly at ground index $(1+(17-1)/8)/7=3/7$. The test $D$ acts by a scalar there. Transitivity consequently excludes any invariants of the product at that index. At $1/2$ the last characters cancel. Indeed on a common finite quotient the last lower group is central in wild inertia. The representations here restrict irreducibly to wild inertia, so the last characters are invariant. The embedding of this last group in the additive residue field makes a Frobenius lift act by $x\mapsto c x^2$. Thus the invariant dual space has at most two elements and the two nontrivial characters agree. The integer pair Swan lies in $[16\cdot3/7,8)$, so equals seven.

On the split side use [Bushnell–Henniart, *Higher ramification and the local Langlands correspondence*, §§4.2–4.4, 5.1, 5.3 and (5.4.1)](https://arxiv.org/pdf/1510.01528v2#page=16). In a chain of period eight the critical indices in $A,B,C$ are $3,1,1$ with predecessors $D,D,P$. Here are checks of these computations. For the first two matrices $\beta$ in S4-types §2, $t\beta^2-1$ has initial shift $1,3$ respectively with all eight coefficients one, since the two translates of the four-position mask by zero and four are complementary. For $C$, $(\beta^2-t^{-1})^2-t^{-1}\beta$ has initial shift $-11$ with all coefficients one, by adding the mask on $0,1,4,5$ and its translate by two. Each cyclic shift is coprime to eight, giving a full field by the distinct valuations of its first eight powers. Commuting with $\beta$ past the stated critical index forces the degree-zero diagonal to commute with that cyclic shift and hence to be constant. At equality the projections to individual predecessor copies witness failure. The quadratic predecessor has critical index four. The intermediate quartic in $C$ has critical index two on this chain by the same calculation on one four-layer copy.

A predecessor is at distance exactly the critical index divided by the period. Indeed agreement one step beyond the index follows by the reduction in the proof of BH §5.3, and a smaller distance would force the structure functions to agree on a segment with different reciprocal-degree slopes. Thus $P$ is at distance $1/4$ from $D$, $A,B$ are at $3/8,1/8$ from $D$, and $C$ is at $1/8$ from $P$ and hence $1/4$ from $D$. The test functions there are $\Phi_D(x)=1/4+x/2$ up to $1/2$ and $\Phi_P(x)=5/16+x/4$ up to $1/4$, by continuity and those slopes. Dualizing the self-dual tests changes no class. The formula gives $16\Phi_D(x)=7,5,6$ and $32\Phi_P(1/8)=11$ as claimed. In particular it supplies the odd test for $C$ without needing any absolute root against $P$.

### The four-way ambiguity

For the octic arithmetic lines $\lambda_r$ of S4-wild, $\lambda_r(t)=r^{-1}$ since $t=u^8/(1+u)$. The permutation field has trivial sign by its affine group of degree eight. In the Tate sum with argument $u^{-4}$ the trace additive character is obtained from $dt/t=du/(1+u)$ in characteristic two. The generator values of the line on $1+u,1+u^3$ are $r,-1$. After the last digit sums out the normalized sum is
\[
 \frac12\sum_{x,y=0,1} r^{-x-2y}(-1)^{1+x+y+xy}
 =\frac{-1+r^{-2}+r^{-1}+r^{-3}}2.
\]
It is $r$ for $r^2=1$ and $-1$ otherwise. The induction constant has square one by duality, so $I(M_r)=r$.

For the split $A$ use the chain notation of S4-types §2. Write $K=F[\beta]$, $\rho=t\beta^2-1$ and $u=\theta(1+\rho)$ for the strict character on principal field units. We recall why the split invariant is $u^{-1}$. The grade-two quotient of the weak group is represented by the eight-bit shift-two matrices $X=[2,x]$. The grade-two part of the strict group consists of the periodic symbols $H=\{h:h_{i+4}=h_i\}$. Indeed the repeated quadratic centralizer imposes precisely this condition and all higher steps are strict. On $U^3$ and on these periodic symbols the character is the linear trace at $\beta$. For the periodic symbols this follows by lifting the four generators to paired elementary shears in the quadratic centralizer. Each has determinant one there, and cross terms in the degree-four trace occur twice. Write
\[
 A(x)=\psi(-\operatorname{tr}\beta X)\Lambda(1+X).
\]
The product in degree four gives $A(x)A(y)=(-1)^{f(x,y)}A(x+y)$ with $f(x,y)=\sum_i x_{i+2}y_i$ and $A(h)=1$ for $h\in H$. Summation on each $H$-coset gives zero unless $f(x,H)=0$, equivalent to $x\in H$. Hence $\sum_x A(x)^{-1}=16I$.

In the Godement–Jacquet equation on a coefficient of the inducing space, take the inverse strict trace character on $U^3$ extended by zero. The trace annihilator is $\mathfrak P^{-2}$, and the transformed support is $\beta+\mathfrak P^{-2}=\beta U^2$. The direct integral is positive. Against the inverse coefficient on the dual side the higher terms cancel and the remaining phase is the preceding sum times $\Lambda(\beta^{-1})$, since $\operatorname{tr}\beta=0$. Applying the equation to arbitrary coefficient vectors and using unitarity gives $\Lambda(\beta^{-1})=W I$. Squaring and using $t\beta^2=1+\rho$ gives
\[
                 I(A_u)=W^2/\omega(t)=u^{-1}.
\]
The two choices of the coefficient $a$ and the two field-character extensions give exactly the four fourth roots as $u$. To see the sign, write $y_i=1$ for $0\le i<4$ and zero otherwise, $z_i=a[i=0]$, with indices modulo eight. The initial symbol of $\rho$ is all ones and the next is $b_i=y_{i-3}y_i+z_i+z_{i-4}$. The trace of $\beta\rho^2$ has parity
\[
 \sum_i b_i b_{i+2}+y_{i+3}(b_i+b_{i+1})+z_{i+2}
 \pmod 2 ,
\]
where all three terms are summed. The next digit occurs twice and cancels. The supports of $b$ are $\{3\}$ and $\{0,3,4\}$, giving parities $0$ and $1$. Since $2\rho$ has shift at least nine, $u^2=(-1)^a$. The two extensions differ on $1+\rho$ by sign because $\rho$ is a field prime, $H^1=U_K^1H^2$, and $U_K^1\cap H^2=U_K^2$. Conjugation by the field preserves the prescribed strict character.

### The absolute odd test on the octic inductions

We give a shorter check of the sign normalization for the nonreal $r$. This argument only needs the high digits of an inducing line. Use the equal-characteristic fields of [S3-deep-arith §§1–2](../supplement/S3-deep-arith.md) over the **binary constants**, so the parameter called $\delta$ there is one.

Write $L=F(u)$, $V=D|_{W_L}\lambda_r$, $g_r=W_F(M_r\otimes D)$ and take $r^2=-1$. Then
\[
 V^\vee=V\chi,\qquad \chi=\lambda_r^{-2}=\operatorname{AS}(1/u).
\]
The latter identity follows on $u,1+u$ and the higher units. The representation $V$ is irreducible since the upper group at $1/3$ fixes $L$ and already acts irreducibly on $D$. Its Swan is $7-2=5$ by induction and the different exponent eight of $L/F$. Therefore $\chi$ has break one, strictly below half the break $5/2$ of $V$. By [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) the quotient $W_L(V\chi)/W_L(V)$ is a sign. It equals $g_r^{-2}$ by induction of the difference and duality in characteristic two.

Pass to $K=\mathbf F_2((v))$, $u=v^3$. The quotient cubes, hence is unchanged. Indeed the tame permutation module differs from three trivial lines by a virtual tame module of rank zero with unramified determinant, so by the same strict twisting theorem the correction is identical for the equal conductors of $V$ and $V\chi$.

Set
\[
 h=v^8(1+v^3)^{-1/3},\quad b^2+b=h^{-1}+1,\quad
 w=b^{-1},\quad \pi=v^3(b+v^{-4}+v^{-2}+v^{-1}),\qquad M=K(b).
\]
By the quaternion calculation in S3-deep-arith §2, $V|_{W_K}$ is induced from $R=\rho_M(\lambda_r\circ N_{M/L})$, where on shifts at least seven
\[
 \rho_M(1+Z)=\psi_M(w^{-3}Z).
\]
Here the additive residue differential is $dh/h$, of valuation ten. For the high digits put $H=\pi^{14} w^{-3}(dh/h)/d\pi$. The data needed are
\[
 H=1+\pi^3+\pi^4\bmod \pi^7,\qquad
 \begin{array}{c|ccccccc}
 j&7&8&9&10&11&12&13\\\hline
 N_{M/L}(1+\pi^j)\bmod u^4&
 1+u^2+u^3&1&1+u^3&1&1&1&1+u^3 .
 \end{array}
\]
For reproducibility, $\pi+\pi'=v^3$ and
\[
 n=\pi\pi'=v^{-2}((1+v^3)^{1/3}+1)+v^5+v^6
   \equiv v+v^4+v^5+v^6+v^7\bmod v^{10}.
\]
Start $s_0=0,s_1=v^3$ and recur $s_j=v^3s_{j-1}+n s_{j-2}$. Take the cubic norm of $1+s_j+n^j$ using $N(A+vB+v^2C)=A^3+uB^3+u^2C^3+uABC$. For $H$ use $w=v^4/(1+v\pi+v^2+v^3)$, $dh/h=v^2\,dv/(1+v^3)$ and $v\equiv\pi^2+\pi^7+\pi^8+\pi^{10}+\pi^{13}\bmod\pi^{14}$ from the quadratic equation. These give the displayed coefficients.

Hence $R(1+\pi^j)$ is $-1$ for $j=10$ and $+1$ for the other six displayed $j$. Both factors are trivial on $U_M^{14}$, the first by linearization and the second by the norm bound. So $R$ has conductor exponent eleven. The pullback of $\chi$ has break three by the cubic tame step and the quadratic jump five. Use $C'=w^{-3}\pi^3$ of valuation $-21$ as Tate argument. Averaging on $1+\pi^j$ for $j=7,8,9,10$ retains only units $U$ satisfying
\[
       [\pi^{10-j}]UH=[j=10],
       \qquad U\equiv1+\pi^3\bmod\pi^4 .
\]
The same conditions hold after twisting by $\chi$. On all surviving units the pullback of $\chi$ is $-1$, since $N_{M/K}(1+\pi^3)\equiv1+v^3\bmod v^4$ and $\chi|_{W_K}=\operatorname{AS}(1/v^3)$. The exterior factor contributes $+1$. Indeed $N_{M/K}(w)=h/(1+h)$ and $N_{M/K}(w)/n\equiv v^7(1+O(v^4))$, so $(w/\pi)^3$ has norm with no third digit. The quotient of the Tate sums is therefore $-1$, proving $g_r^2=-1$ for both nonreal $r$.

For $r^2=1$ the raw inducing line is self-dual, giving $g_r^2=1$. Likewise the raw $J$ and $Q$ in S4-wild are self-dual, as are $D$ and the raw quartic $P$. Their selected test phases are signs by duality. Thus the arithmetic quadratic-twist sign choices giving $1,1,r^{-1}$ in [S4-assembly §1](../supplement/S4-assembly.md) exist. These results transfer to mixed characteristic on the final pairs of level below one.

### Uniqueness and scope of the orientation

The six split models are thus pairwise nonisomorphic even up to unramified twist. By the torsion-one count in [Geometry-route](../supplement/Geometry-route.md) there are exactly six such families at rank eight and Swan four. As $\mathcal L$ preserves rank, Swan, self-twists, the contact conductors and $I$, the table above identifies the actual partner family in each case.

For fixed $X$ in one of these families take the corresponding split class in that table. Fix its center to $\det X$ and select the unique lift whose pair root for the indicated **one test** is the arithmetic root. Existence holds since the established partner is in that class. For uniqueness, the remaining twists have $z^8=1$ and act on the selected phase by $z^5,z^{11},z^7$ respectively. These are faithful on $\mu_8$. The selected partner is therefore $\mathcal L_F(X)$ and has *all* the required factors. This also works if the standard root is prescribed first, in which case $z^4=1$ remains. It proves that the class and matching orientation used in S4-assembly pick the actual partner, independently of the longer split integral evaluations. For the arithmetic lifts normalized as above, the prescribed roots are exactly $1,1,r^{-1}$ on $B,C,A_{r^{-1}}$ respectively. Their occurrence on the split side follows from the established correspondence and the family identification. This proof does not reverify every intermediate formula of S4-types §§5–7.

## Scope

The resulting identification rules cover all $54+12+1+6=73$ residual families at Swan four under the established correspondence. Type I additionally invokes the disjoint replacement of Ueda R, Lemma 25.2. For II and III we read the actual quartic class. The [two-probe calculation](Probe.md) for recovering that class is separate. For torsion one the single matching root suffices after the class is fixed. This proof does not supply an independent construction of local Langlands.
