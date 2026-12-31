# Local smaller assignments for the direct comparison

This note supplies item (2) of §8.2 for the arguments in §§9–14 and the listed supplements. All section numbers without a source refer to the illustrated manuscript. We work with finite-inertia complex Weil representations, geometric reciprocity and self-dual measures. We write $C_H$ in the direction from a Weil representation to a supercuspidal. We use the following sources.

* [Q, Ueda, *Local constructions for the local Langlands correspondence for GL4*](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf), especially §§I.1, 1.1, 2.1, 25.2.4 and 26.1.
* [C, Ueda, the cubic construction](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL3_local.pdf#page=16), Theorem 4.2.
* [B, Bushnell–Henniart, *To an effective local Langlands correspondence*](https://arxiv.org/pdf/1103.5316v2), the type-theoretic constructions in §§2, 3 and 5. We do not use the comparison theorem of §9.
* [Epi, Bushnell–Henniart, *Langlands parameters for epipelagic representations of GLn*](https://arxiv.org/pdf/1302.4304#page=6), the split calculation in §§2.1–2.2 only.
* [R, Ueda, *Local constructions for GLn, I*](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf), the simple-character conventions of §6 and the full-groups lemma of §7.1. No reduction theorem is needed here.

## 1. The smaller-input theorem

**Theorem.** Over every nonarchimedean local field $H$ of residue characteristic two there is a common choice $C_H$ of bijections in degrees $1,2,3,4$. These commute with field isomorphisms, quasi-character twists and duals and carry determinants to central characters. They preserve levels and Swan conductors. For irreducibles $U,V$ of dimensions $i,j$ at most four, with $\min(i,j)\le2$, we have
$$
\begin{aligned}
 L(s,C_H(U)\times C_H(V))&=L(s,U\otimes V),\\
 \varepsilon(s,C_H(U)\times C_H(V),\psi_H)
   &=\varepsilon(s,U\otimes V,\psi_H)
\end{aligned}
$$
for every nontrivial additive character, with unrestricted conductors. The level-one digits, type prescriptions and interior data used in §§10–14 agree with these maps as specified below. In particular the signs at an unramified prime and at a ramified type-field prime have different sources.

**Choice and factor comparison.** Take reciprocity in degree one. For degree two take the inverse of the quadratic parameter map of Bushnell–Henniart, *The local Langlands conjecture for GL(2)*, §33.4, with the local replacements in [Q §2.1.1(1), pp. 37–39](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=37). These supply pre-inductivity by the local induction law, the dyadic character sum and the determinant congruence in place of the global steps specified there. We need only the quadratic standard correspondence at this point. Take C Theorem 4.2 in degree three, since the residue characteristic is different from three. Its unramified correcting character is trivial. In degree four take the **inverse** of [Q Theorem I.1](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=5). We invoke these as local theorems with the inputs listed in Q §2.1. In particular the algebraic induction used in Q §2.1.1(3) is the algebraic map in B §5, before any comparison with a general correspondence.

| Ordered dimensions | Local input |
|---|---|
| $(1,1)$ | Reciprocity and Tate's equation |
| $(2,1),(3,1)$ | The standard comparisons at all character twists just specified |
| $(2,2),(3,2)$ | [Q Theorem 25.2.21, printed p. 1415, PDF leaf 1427](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=1427) |
| $(4,1),(4,2)$ | Q (I.1) and Theorem I.1(1), pp. 5–6 |
| Transposes | Symmetry of the Rankin–Selberg factors and of tensor products |

Theorem 25.2.21 is written for $\pi\times\tau^\vee$ against $A\otimes B^\vee$. Use $\pi=C_H(U)$ and $\tau=C_H(V^\vee)$. The quadratic duality gives precisely the displayed ordinary pair. In (I.1) take $\tau=C_H(V)$ directly. Conversely when an integral in R takes the dual of its second input, the input must be $C_H(V^\vee)$ for the ordinary comparison with $U\otimes V$. This retains the Euler factor on linked quadratic lines. For example if $U=V^\vee\otimes\mathrm{unr}(z)$ and $b$ is the number of unramified self-twists of $V$, that factor is $(1-z^b |k_H|^{-bs})^{-1}$. These results impose no requirement on a $(4,4)$, $(4,3)$ or $(3,3)$ pair.

**Canonicity.** The lower standard results give twisting and determinant compatibility. In degree three duality also follows by applying the two functional equations to all character twists and using local converse. In degree four both compatibilities are explicit in Q Theorem I.1(2). With the center fixed, the standard comparisons determine the assignments in degrees two and three by [Jacquet–Liu Theorem 1.3](https://arxiv.org/pdf/1601.03656#page=3). The same argument in degree four uses all supercuspidal quadratic tests, since every such test is in the image of the degree-two bijection. The generic nonsupercuspidal quadratic tests follow by multiplicativity from characters, as in Q §I.1.3. For this uniqueness argument one may first shift both candidates to unitary central character by the same unramified twist. The gamma identities follow from the displayed identities and their duals. Transport by a topological field isomorphism preserves the local equations and self-dual measures. Thus uniqueness in successive degrees gives field transport. This also identifies earlier choices of the smaller partner, provided they have the same bounded factors and center. No assertion about base change of a chosen lattice, matrix or type is used.

For $j>1$ the inertia-fixed subspace of a Weil irreducible is zero, since otherwise the representation factors through a cyclic group. The Artin conductor is $j+\mathrm{Sw}$. The split conductor of a degree-$j$ supercuspidal is $j(1+\mathrm{depth})$. One can use the argument of Q Lemma 1.1.2, p. 26, verbatim with $j$ in place of four. In a positive-level stratum of index $n$ and period $e$ the dual support is $\beta(1+\mathfrak P)$ of determinant valuation $-jn/e$. At level zero cuspidality of the finite type kills singular reduction on the dual support. The upper depth bound follows from the entrywise trace dual lattice as there. Comparing the standard exponents gives the level assertion, with degree one immediate from reciprocity.

Each field may be used as a new base field. This includes $F_i$ for $i=1,2,3,4,5,8,10,12,20,40$, their unramified detector extensions and all finite separable fields arising in the tame and Brauer calculations. There is no bound on the field degree. A restriction of an arithmetic test of rank at most four is a semisimple sum with each summand of rank at most four. Indeed one can first make its image finite by an unramified twist, since a positive Frobenius power centralizing inertia is scalar. Apply the corresponding map over the new field to each summand separately and multiply the factors. In an unramified extension the breaks are unchanged. In a ramified extension use the actual trace character, or use the change law with the matched determinants.

## 2. Digits, their multiplicities and the two polynomial conventions

Let $q=|k_H|$, let $t$ be a prime, and take $\psi_H$ of conductor ideal $\mathfrak p_H$ inducing the absolute trace sign on residues. Use its trace lift on unramified extensions. Let $\xi_b$ be trivial on $t$ and on residue roots and satisfy $\xi_b(1+tu)=(-1)^{\operatorname{Tr}(b\bar u)}$. The trace in this sign is to $\mathbf F_2$. In both characteristics $\xi_b^2=1$.

We recall the arithmetic argument to specify which coefficients have to be compared. For an irreducible $Y$ of level one, pass to a finite-image twist. In the last nonzero lower group $G_i$ the commutator with wild inertia vanishes since $[G_1,G_i]\subset G_{i+1}$. The action on any irreducible wild constituent is therefore scalar. Its stabilizer cuts out a tame extension of ramification index $e$ and residue degree $f$. The last character is invariant under this stabilizer, and its break over the tame field is $e$. In a common finite quotient include also the conjugates of all digit lines over the unramified field of degree $f$. They add no higher jump. The last group embeds additively in the top residue field by $g\mapsto\overline{(g(\pi)-\pi)/\pi^{i+1}}$ for a top prime $\pi$. A lift of arithmetic Frobenius of the stabilizer acts by $x\mapsto c x^{q^f}$. Its fixed subspace has size at most $q^f$, and so does the fixed character space by rank-nullity. The $q^f$ digit characters, including zero, already give that many distinct invariant restrictions. Indeed their nonzero differences retain break $e$ by tame restriction. Thus the last scalar is a digit, and inertia fixes it. This is the invariant-character argument of S7q-upper §1 over general residue fields.

Clifford theory on the digit eigenspaces now gives
$$
 Y=\operatorname{Ind}_{K/H}(\xi_b R_0),\qquad
 [K:H]=g,\quad \dim R_0=j/g,
$$
where $K/H$ is unramified, the Frobenius orbit of $b$ has size $g$ and $R_0$ is irreducible of level below one. Cancellation of the last scalar proves the strict inequality. The same decomposition holds after restoring the unramified twist.

We will use the following three polynomials for the multiset $b_i$ consisting of $b,b^q,\ldots,b^{q^{g-1}}$, each repeated $j/g$ times.
$$
 P(Z)=\prod_i(Z-b_i),\qquad
 P^{\rm ord}(T)=\prod_i(1+b_iT),\qquad
 P^{\rm inv}(T)=\prod_i(1+T/b_i).
$$
Thus $P^{\rm ord}(T)=T^jP(1/T)$ and $P^{\rm inv}(T)=P(T)/P(0)$ in residue characteristic two. Sections 10–12 use the ordinary polynomial of the high digit. The lower-rank inverse probes in S7q-assembly §3 and §14 use the inverse polynomial. For a disjoint shift $d$ the latter becomes $P(d+T)/P(d)$. Below one put $P(Z)=Z^j$ and only form the shifted quotient at $d\ne0$. Contragredience negates the coefficient and inverts the field label. It leaves the residue digit unchanged and never effects the operation $b\mapsto b^{-1}$. In mixed characteristic signs on actual field elements, particularly $\xi_b(-1)$, must be retained.

For $g=1$, twist $C_H(R_0)$ by $\xi_b\circ\det$. A positive-level interior coefficient $S$ has shift $>-1$ and adding the scalar $[b]/t$ leaves its commutator unchanged. The simple-character recursion with scalar predecessor inserts precisely the determinant twist. Indeed at shifts $>1/2$ the terms of order at least two in the determinant have valuation $>1$, and on the old centralizer the full determinant character is used. Equivalently on the shift-one grade the old depth vector is fixed and the new action is the trace of multiplication by $b$. For a depth-zero interior use the scalar coefficient itself and the old finite type. The leading polynomial on the whole graded residue space is $(Z-b)^j$ in either case. For $g>1$ the only cases are a tame residual and the quadratic wild residual with $j=4,g=2$. We verify these next.

## 3. Unramified line tests, including arbitrary tame labels

Suppose $R_0$ is tame. Diagonalizing tame inertia and absorbing the unramified inducing field gives $Y=\operatorname{Ind}_{M/H}(\xi_b\tau)$ with $[M:H]=j$ unramified and $\tau$ tame. The pullback of $\xi_b$ to $M$ is the line of the same digit by trace transitivity. The entire orbit has size $j$, so $\bar\tau$ is regular over $k_K$. Put $m=j/g$. The smaller partner on $K^m$ has coefficient $[b]/t$, with the following data.

* On $1+tM_j(\mathcal O_H)$ it has the trace character $1+tZ\mapsto\psi_H(\operatorname{tr}_H([b]Z))$.
* On $\mathrm{GL}_m(\mathcal O_K)$ take $\xi_b\circ\det_K$ times the inflated finite cuspidal of Green label $\bar\tau$ over $k_K$.
* The central prime $t$ acts by $(-1)^{j-1}\tau(t)$.

The first two prescriptions agree on their intersection by determinant linearization. Multiplication by $b$ on $k_K^m$ has characteristic polynomial $P$. For $m>1$ the finite label is a character orbit. On a simultaneous scalar $u\in\mathcal O_K^\times$ the inducing type acts by $\xi_b(u)^m\tau(u)$.

### Regular orbits of size two and three

Here $m=1$. We give the standard calculation, extending §11 to arbitrary $\tau$. By the index-one type construction the indicated compact induction is supercuspidal. Its central character equals $\det Y$ by the determinant formula for induction. It suffices by local converse to check all character twists. Work first with unitary representatives.

For a ground character $\eta$ of break at most one, put $\lambda=\xi_b\tau(\eta\circ N_{M/H})$. Write $b+c$ for its digit, taking $c=0$ if $\eta$ is tame. This is still regular. On the first principal subgroup the new type is the trace character at $B=[b+c]/t$. In the Godement–Jacquet equation of §9, with $j$ replacing eight, take its inverse trace character on that subgroup and zero elsewhere. The Fourier support is $B+M_j(\mathcal O_H)=B(1+tM_j(\mathcal O_H))$. The variable part cancels against the inverse coefficient. The phase is
$$
                  (-1)^{j-1}\psi_M(B)\lambda(B)^{-1}.
$$
The Tate integral for $\lambda$ has a single residue class because its break is one. It gives the same phase after induction, whose constant is $(-1)^{j-1}$ for a trace character of conductor ideal the maximal ideal. Indeed the permutation representation is the sum of the $j$ unramified characters of the cyclic quotient, and each contributes its inverse prime value for this additive conductor.

Let $\eta$ have integral break $a\ge2$. Put $n=\lfloor a/2\rfloor+1$, $k=a+1-n$ and choose $C\in H$ of valuation $-a$ with $\eta(1+x)=\psi_H(Cx)$ for $v(x)\ge n$. This follows by additive duality since $2n\ge a+1$. In the matrix equation take the inverse trace character of $C$ on $1+t^n M_j(\mathcal O_H)$. The new type restricts to this trace character before inversion. Its Fourier support is
$$
             C+t^{1-n}M_j(\mathcal O_H)
                 =C(1+t^k M_j(\mathcal O_H)).
$$
The determinant valuation is constant there. The phase outside the residual sum is
$$
 (-1)^{(j-1)a}(\xi_b\tau)(C)^{-1}
             \eta(C)^{-j}\psi_H(jC).
$$
For $n=k$ there is no residual sum. For $n=k+1$ write $c_0=\overline{t^a C}\ne0$. The residual sum runs over $Z\in M_j(k_H)$ with weight
$$
 Q(Z)=\psi_H(Ct^k\operatorname{tr}\widetilde Z)
           \eta(\det(1+t^k\widetilde Z))^{-1}.
$$
There is in addition the digit sign $\epsilon_{k_H}(\operatorname{tr}(D Z))$ only when $a=2$, with $D$ multiplication by $b$. Changing the lift by $t$ cancels by linearization. The polar form of $Q$ is $\epsilon_{k_H}(c_0\operatorname{tr}(Z Z'))$, by multiplying the two principal matrices. In the absence of the sign the sum is $q^{j(j-1)/2}$ times the $j$th power of its one-coordinate diagonal sum. Distinct diagonal coordinates are orthogonal, each off-diagonal coordinate has weight one and each transposed pair contributes $q$. These sums are nonzero by nondegeneracy. When $a=2$ translation by $D/c_0$ contributes the additional factor $Q(D/c_0)^{-1}$. The one-coordinate sum with its exterior terms is exactly the ground Tate phase for $\eta$, by averaging on $1+t^n\mathcal O_H$. This proves the split value
$$
 (-1)^{(j-1)a}(\xi_b\tau)(C)^{-1} W_H(\eta)^j
 \begin{cases}
 Q(D/c_0)^{-1}, & a=2,\\
 1, & a>2 .
 \end{cases}
$$

On the arithmetic side divide the Tate integral over $M$ by that for $\eta_M=\eta\circ N_{M/H}$. With argument $C$, averaging on $U_M^n$ selects $1\bmod t^k$ in both sums. The external ratio is $(\xi_b\tau)(C)^{-1}$. For $k\ge2$ there is no further multiplier. For $k=1$ complete the residue sum by $b/c_0$ as above. Its weight there equals $Q(D/c_0)$ by trace and determinant in the regular representation. The induction of $\eta_M$ is the sum of unramified translates of $\eta$, giving the remaining factor $(-1)^{(j-1)a}W_H(\eta)^j$. Thus all central phases agree. The support valuations give the exponents $j$ in the first range and $ja$ in the second, also the arithmetic Swan conductors. Both standard Euler factors are one. Unramified shifts and the covariance at other additive characters finish the comparison. This proves the regular detector prescription in these two ranks using only characters.

### Quartic orbits

In rank four every unramified induction of a regular line from degree four has four unramified self-twists, including $g=2,m=2$. By [Q (1.1.3) and Proposition 1.1.19, pp. 36–37](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=36), **inverting** the construction first multiplies the line by $\nu_4^{-1}$ with $\nu_4(t)=-1$, then applies algebraic induction. The actual adoption of this candidate is in [Q §26.1.3, printed pp. 1416–17](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=1428), via Theorems 7.2.28, 8.4.13 and 12.2.1.

Here B has parameter field $K$ of ramification index one, multiplicity $m$ and upper unramified field $M$. The positive groups are equal. Extend the trace character by $\xi_b\circ\det_K$ on the compact centralizer and by one at $t$. This is full in B §3.2. Indeed a full extension exists and the difference factors through the extended quotient, by one-dimensionality. On the finite group it factors through determinant, since $|k_K|\ge4$, and such characters together with the prime value preserve fullness. The lift of B (5.6.1) to $M$ is $\xi_b\circ N_{M/K}$ by the principal character and the normalized values on residue roots and $t$. The remaining tame character upstairs is $\tau\nu_4^{-1}$. B §§3.5–3.6 and (5.7.1) now give precisely $\bar\tau$ downstairs, with scalar $-\tau(t)$ on $t$. In particular there is no extra prime sign from the finite cuspidal character formula. This proves the quartic prescription even when the leading orbit is repeated.

## 4. The Swan-one quadratic and change of constants

Let $D$ have degree two and Swan one over $H$. A minimal parameter $S$ of $C_H(D)$ has shift $-1/2$ on a period-two chain. Set $z=\overline{t\det S}$. The determinant of $D$ is tame by integrality of character breaks. In the basis $(1,S)$ one may use
$$
 s=[z]/t,\qquad S=\begin{pmatrix}0&s\\1&t\end{pmatrix},\qquad
 S^2=t S+s .
$$
Indeed the old companion has integral trace and determinant of valuation $-1$ with the prescribed digit. The replacement has difference of nonnegative shift and the quotient of primes is a principal unit of the order. The radical trace character and the extended group generated by this radical, residue roots and a prime are unchanged. The polynomial of $tS$ is Eisenstein and separable. With $L=H[S]$, write $\ell$ for the scalar on $L^\times$. Then
$$
 \ell|_{H^\times}=\det D,\quad \ell|_{U_L^1}=1,\quad
 \ell(S)^2=(\det D)(s),\qquad
 W_H(D\chi)=\ell(S)^{-1}\chi(-s)^{-1}
$$
for tame $\chi$. On $U_L^1$ the increments are $tx+tyS$ with $x,y$ integral. Pairing with $S$ gives trace in $\mathfrak p_H$, since $\operatorname{tr}S=t$ and $\operatorname{tr} S^2=t^2+2s$ is integral. Also $S^2/s$ is principal. The last formula is Epi §2.2 Lemma (1)–(2) combined with the quadratic standard comparison. We use only the split lemma there. In particular this proves the sign convention of §13 at the actual determinant $-s$. Two such representations with the same $z$ differ by a tame twist. Indeed they have the same radical character after conjugation, and a tame twist realizes every ratio of field labels. The norm on embedded residue roots is squaring, and the norm of a field prime has valuation one.

For any finite unramified $M/H$, $D_M=D|_{W_M}$ is still irreducible because every constituent has slope $1/2$, impossible for a line. We claim that $z_{D_M}=z_D$ under the residue inclusion. For a tame character $\chi$ of $M^\times$ put $\chi_0=\chi|_{H^\times}$. The virtual representation
$$
  \operatorname{Ind}_{M/H}\chi-\operatorname{Ind}_{M/H}1-\chi_0+1
$$
is tame, of rank zero and determinant one by transfer. Against $D$ its central constant is one by [Deligne–Henniart Theorem 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22), since $0<(1/2)/2$. One may first take finite-image representatives by unramified variation. Induction in dimension zero gives
$$
 \frac{W_M(D_M\chi)}{W_M(D_M)}
     =\frac{W_H(D\chi_0)}{W_H(D)}.
$$
The split tame-twist formula above identifies these quotients with $\chi(\det S_M)^{-1}$ and $\chi(\det S)^{-1}$. Tame characters separate the classes modulo $U_M^1$. Multiply by $t$ and reduce to prove the claim. This argument works at even extension degrees, so no extraction of an even power occurs. With the stated separable companions for the same $z$, a quadratic extension of constants gives
$$
 W_M(D_M)=-W_H(D)^2,\qquad \ell_M(S)=-\ell(S)^2 .
$$
Indeed the induction constant is squared in rank two and the quadratic unramified shift has exponent one.

## 5. The rank-four test with a wild residual

Here $K/H$ is unramified quadratic, $k=k_K$, $\sigma$ is the nonidentity automorphism and $b\in k\setminus k_H$. Write
$$
 Y=\operatorname{Ind}_{K/H}(\xi_b D),\qquad
 \dim D=2,\qquad \mathrm{Sw}_K(D)=1.
$$
The two digits separate the inertia constituents. The quadratic $D$ is irreducible on inertia, since it remains irreducible under all unramified extensions. It is also irreducible on wild inertia. A two-element orbit would contradict odd order of the tame inertia quotient, and scalar wild action would give a reducible representation of inertia by cyclicity. Thus $Y$ has exactly two unramified self-twists. By Q (1.1.3) and §26.1.3 the required partner is algebraic induction of the $\xi_b\circ\det_K$ twist of $C_K(D)$, with **$\nu_2=1$**.

Take $S$ as in §4 over $K$, put $L=K[S]$, $\beta=[b]/t$, $A=\beta+S$. The residue of $tA$ recovers $b$, and lifting roots of unity gives $H[A]=L$. Multiplication by $tA$ acts as $b$ on both graded $k$-lines. Thus the leading polynomial is $(Z-b)^2(Z-b^\sigma)^2$. On the period-two chain let $\mathfrak P$ be the radical and $\mathfrak P_K$ its intersection with the $K$-linear endomorphisms. The groups and simple character are
$$
\begin{aligned}
 H^1&=(1+\mathfrak P_K)(1+\mathfrak P^2),\qquad J^1=1+\mathfrak P,\\
 \theta(1+X)&=\psi_H(\operatorname{tr}_H A X) \quad(X\in\mathfrak P^2),\\
 \theta(1+X)&=\xi_b(\det_K(1+X))\psi_K(\operatorname{tr}_K S X)
                         \quad(X\in\mathfrak P_K).
\end{aligned}
$$
To see this, commutation with $\beta$ lowers shift by one on the $\sigma$-semilinear summand, whereas commutation with $S$ lowers it by at most $1/2$. Thus commuting beyond the leading cut forces linearity on grades. The next cut is that of $S$ in the linear centralizer, since commuting on grades with the graded $S$ forces graded field multiplication and the first-coordinate projection attains the critical bound. In R (6.2) the first strict and weak off-linear bounds are $>1/2$ and $\ge1/2$. In the linear centralizer the interior index is one, and the twist there is the full determinant. On the intersection the higher determinant terms vanish. These data give the interior simple character of B (2.3.1)–(2.3.3).

Let $\eta$ be the Heisenberg representation on $J^1$, and $\lambda=\ell\,(\xi_b\circ N_{L/K})$. The field operators of the actual smaller partner are
$$
               a_0\longmapsto (-1)^{v_L(a_0)}\lambda(a_0) I(a_0).
               \tag{1}
$$
Here $I$ has the positive Fourier normalization of §14. In particular $v_L=v_K\circ N_{L/K}$ and the ground prime has even $L$-valuation. We prove the field-prime sign separately.

Choose a field prime $x$ with $x^2/t$ principal by adjusting a residue unit. In the basis $1,x$ the graded matrix of $x$ is $\left(\begin{smallmatrix}0&t\\1&0\end{smallmatrix}\right)$. The additional semilinear grade is
$$
   \begin{pmatrix}0&t u\\ v&0\end{pmatrix}\sigma,\qquad u,v\in k .
$$
After removing the linear phase $\psi_H(\operatorname{tr}_H A X)$, the two single directions are additive. In the product only the trace against $\beta$ of a product of two opposite increments can survive. Mixed linear and semilinear terms have zero trace. Subtraction of the reverse product gives the commutator sign with binary exponent
$$
       B(u,v)=\operatorname{Tr}_{k/\mathbf F_2}((b-b^\sigma)u v^\sigma).
$$
This form is symmetric, perfect and invariant under common multiplication by norm-one scalars. The two directions act by translations and signs on $\mathbf C[k]$. The $K$-linear radical is already in $H^1$ and acts by its prescribed scalar. A residue root $\zeta$ acts by the permutation $u\mapsto a u$ with $a=\bar\zeta/\bar\zeta^\sigma$. A prime $x$ exchanges the two directions, so use the Fourier matrix $q^{-1}((-1)^{B(u,v)})_{u,v\in k}$, $q=|k_H|$. The delta vector at zero and the normalized constant vector are exchanged with positive overlap. The Fourier matrix squares to one and commutes with the above permutation. Principal units act trivially in $I$. These are intertwiners because field conjugation preserves the removed linear trace. The relations and $x^2/t\in U_L^1$ give a genuine action. Formula (1) agrees with $\eta$ on the intersection $U_L^1$, so gives an extension on $L^\times J^1$. It is full since the intertwining group of the simple character is this group, by the full-groups lemma of R §7.1 in multiplicity one.

For every regular $\zeta$ the permutation has trace one and determinant one, the latter by odd order. Also
$$
 \operatorname{tr}(I(\zeta)I(x))
    =q^{-1}\sum_{u\in k}
       (-1)^{\operatorname{Tr}_{k/\mathbf F_2}((b-b^\sigma)a^{-1}u u^\sigma)}
    =-1 .
$$
Indeed $a$ is a nonidentity norm-one element, so $a^{-1}+a\ne0$. The coefficient after tracing to $k_H$ is nonzero. Every nonzero norm occurs $q+1$ times and $1-(q+1)=-q$. For the binary base this reads $(1-3)/2$.

Normalize $\lambda$ to be trivial on $t$ and the residue roots by a tame character through $N_{L/K}$. This is possible by squaring on the odd-order residue group and by choosing a square root of a prime value. The normalized extension satisfies the kernel and determinant conditions of B §5.6 Lemma 2. On the subgroup $\vphantom{J}{}_2 J_K(t)$ of B §5.5 write $h=x^n j$ with $j\in J_K^1=1+\mathfrak P_K$. Its scalar upstairs is multiplied in the ground trace at $\zeta h$ by
$$
               (-1)^n\operatorname{tr}(I(\zeta)I(x)^n)=1 .
$$
At $h=1$ the upper dimension and the ground trace at $\zeta$ are one. Thus the required sign product in B (5.6.1) is one. The identity for every $h$ proves by B §5.6 Lemma 3 that the normalized upper label is the required lift. Equations (5.6.3), (5.7.1) and (5.7.3) undo the normalization by the same field norm. This proves (1) directly from the algebraic map used by Q. In particular when $S$ is the chosen quadratic coefficient the sign is negative and the extra scalar is $\xi_b(-s)$, which can be nontrivial in mixed characteristic. This proves the smaller-instance extension needed at coincidence in §14 without comparing a rank-eight pair.

## 6. Quartic interiors used in §14

Now take the base to be $K=F_2$ over the binary field and write $k=\mathbf F_4$. Let $R_0$ be an irreducible quartic of Swan $a=1,2,3$. The unramified self-twist order $t_0$ divides both four and $a$ by the determinant and the unramified shift of the standard factor. It is the same on both sides by §1. On the split side it equals $m f$ for a parameter field of ramification index $e$, residue degree $f$ and multiplicity $m$ by Q Proposition 1.1.15. Thus $e=4/t_0$.

**Full, totally ramified fields.** If $t_0=1$ the field is totally ramified quartic. For odd $a$ multiplication by a parameter $S$ has successive powers $1,S,S^2,S^3$ of weights $-ja/4$, distinct modulo integers. This is a splitting basis. For $a=2$ the stratum on the period-four chain has index two and is nonminimal by the common divisor of the index and the ramification index. The critical integer is therefore $-1$. A quadratic approximation $w$ at $1/4$ is explicit. Number the four graded lines cyclically, with step $\Delta$ satisfying $\Delta^4=t$. The initial maps of $S$ carry each line to the one two steps earlier. The unit $t S^2$ in the totally ramified field has the same nonzero residue $d_0$ on all four lines. The products of the two maps around each parity cycle are therefore $d_0$ after accounting for $t$. Rescale a basis on each cycle to give the common initial map of $w=[d_0^{1/2}]\Delta^{-2}$. This minimal quadratic satisfies $\nu(S-w)\ge-1/4$ and its field acts through a shifted sum of two lines. In the notation of [R Proposition 6.6](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=26), the last-coefficient degree for $w$ is $1/2$, so $b_w=-1/2$. The polynomial $Q_w(S)$ has weight $b_w-1/4=-3/4$. The splitting basis
$$
         1,\quad S,\quad Q_w(S),\quad S Q_w(S)
$$
has the four weights $0,-1/2,-3/4,-5/4$. This argument uses the powers norm and permits an inseparable approximation. A quadratic test with digit $\overline{t\det w}$ can use $w$ itself by the companion equivalence of §4.

**Two unramified self-twists.** Here $a=2$. Put $M=F_4$ in the unramified extension notation, with $l=\mathbf F_{16}$. Q Proposition 1.1.11 gives $R_0=\operatorname{Ind}_{M/K}D'$ with $D'$ quadratic of Swan one and regular over $K$. Use Q (1.1.3) with $\nu_2=1$. If $z_{D'}\notin k$, the coefficient $S$ of §4 generates the full degree-four field over $K$, since $tS^2$ lifts the nontrivial residue extension. It is minimal, with $e=f=2$. Indeed the valuation is $-1/2$ and the normalized square generates the residue extension. The four powers through degree three give a splitting basis because $1$ and the normalized square have independent residues. The simple character at index one descends by B (2.3.1)–(2.3.3) on this chain. Its restriction is the specified quadratic trace character.

If $z_{D'}\in k$, choose $D$ over $K$ at that digit by the split affine type and the inverse of the quadratic map. The type exists at each nonzero digit by Epi §§2.1–2.2. By §4 we have $D'=D_M\chi$ for a tame $\chi$ on $M^\times$. A tame self-twist of $D_M$ must square to one by the center, so its residue part is trivial. Its unramified part is trivial by the standard exponent one. Consequently regularity of $D'$ is exactly regularity of the residue character of $\chi$, and
$$
             R_0=D\otimes\tau,\qquad \tau=\operatorname{Ind}_{M/K}\chi .
$$
This gives the repeated case. There are three possible digits and $(15-3)/2=6$ regular character orbits modulo unramified change per digit. The other regular pairs have non-descended digit, giving $(15-3)15/2=90$ full fields. These counts only use equivalence up to unramified twist.

Here is the finite label and prime scalar already over $K$. Write $L=K[S]$ for the quadratic field of §4, $\delta_0=\det D$ and $x=[z^{-1/2}]S$. Thus $x^2t$ is principal and $N_{L/K}x=-t^{-1}$. Use two copies of $S$ and the period-two radical. The strict and weak positive groups coincide at index one, with the trace character. Normalize its line extension to be trivial on $\mathrm{GL}_2(\mathcal O_L)$ and at $x$. This is possible since the trace character on the first congruence subgroup over $L$ is trivial by the principal-unit calculation of §4 applied to the diagonal entries. Conjugation by the centralizer preserves the trace character. Fullness follows as in §3 from the existence theorem and determinant on $\mathrm{GL}_2(k)$. Its normalized lift to $M$ has the same value one at $x$ by B (5.6.1), using the identity at one and then at $x$.

The tame character upstairs relative to this lift pulls back by $N_{LM/M}$. On residue roots this norm is squaring. Therefore by B §§3.6, 5.7 the finite Green label downstairs and the simultaneous scalar at $x$ are respectively
$$
 \left(\bar\delta_0\circ N_{l/k}\right)\bar\chi^2,\qquad
                   -\ell(x)^2\chi(t)^{-1}.
$$
For the first expression use the upper center $\det(D_M\chi)$ on residue roots. For the second use $\ell_M(x)=-\ell(x)^2$ by §4 and the restriction of the determinant on the scaling residue unit. The norm of $x$ is the same in the two quadratic fields after scalar extension. The negative sign is already contained in $\det\tau(-t^{-1})$. After twisting by $\rho=\xi_d$ on the two copies, the extra determinant twist on a simultaneous field element is trivial. In the one-copy convention of (1) the square of $-\ell(x)\rho(-t^{-1})$ is $\ell(x)^2$. Thus the repeated simultaneous scalar prescribed in §14 is the product of this square and $\det\tau(N_{L/K}x)$. This verifies the smaller data entering the repetition calculation. It does not assert that algebraic induction in rank eight has already been compared.

**Contact with a quadratic of Swan one.** For clarity, use [R (5.1) and the lemma on degrees in a truncation ball, pp. 17–18](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=17), whose split conductor input there is proved by local covers in Appendix B. A quadratic affine class has structure function $1/4+u/2$ up to $u=1/2$, by slope $1/2$ and continuity with the identity above that point. On the totally ramified quartic of Swan two the distance to the quadratic approximation is $1/4$. Indeed that truncation admits the quadratic approximation, and no smaller truncation can have a degree-two representative because the degree below the first critical depth is four. Distinct affine digits have distance $1/2$ by their coprime graded relations. In the full case with $e=f=2$ the non-descended affine relation also gives distance $1/2$ to every quadratic digit. In the repeated case the class equals the quadratic class at the descended digit. The three respective contact Swans for the quartic with a quadratic test are consequently
$$
         8(1/4+1/8)=3,\qquad 8(1/4+1/4)=4,\qquad 8/4=2 .
$$
We used duality in the second slot, which preserves a quadratic affine digit. Q (I.1) carries these conductors to the arithmetic pair. The aligned and crossed sector formula of §14 then gives $2(8+3)=22$, $2(8+4)=24$ and $2(8+2)=20$. This checks the interior choices and the three Swan-two contact entries without an equal-degree quartic comparison.

## 7. Dependency boundary and source verification

The theorem uses the cited lower-rank results as theorems, including Q's local inputs. It proves the required compatibility separately over every auxiliary field. Relative to those sources there is no remaining smaller-map assumption in §8.2(2). At the matched leading digit the pair over $K$ is a quartic against at most a quadratic, even when its ground test had rank four. In §§10–12 the quadratic detector is supplied over each new base by §3. The same statement applies to the regular quadratic probe in §14 and to the disjoint replacements in S8-equal. A repeated same-orbit comparison on the smaller quadratic uses the genuine $(2,2)$ identity, including the Euler factor. These uses do not require the equal-degree prime-power hypothesis at degree four in R.

Items (1) and (3) have independent obligations. In particular the earlier scalar family calculations, changes of compact models in rank eight, graph integrals, Fourier and transfer arguments and the rank-eight repeated-type comparison do not follow from this note alone. We have used no assertion in §15 of the manuscript, no established rank-eight correspondence and no general induction compatibility of local Langlands. This is a mathematical deduction from the lower-rank inputs. We have neither formalized it in Lean nor independently reproved Q.

We checked the following author PDF copies. The Q copy has 1,432 PDF pages with last numbered page 1,420. In its last chapters PDF locators differ from the printed numbers.

| File | SHA-256 |
|---|---|
| GL4_Complete.pdf | b36826fee5b22abab592718be24c7159a8f231b9a78bf801852a3a71df69c028 |
| GL3_local.pdf | 44c5982b5540d06ff1010cf1752ff1388d0cb97fa646e20b906c2c4386efcb46 |
| GLn_Red.pdf | 69abbf709659bd9c2b81b2a013d65ccb89d4ef07908a757790f0c817aab0f34a |
