# Simultaneous matching on a finite Galois quotient in positive characteristic

I work over a local function field $F$ with residue field $k=\mathbf F_q$. This supplies the existence step for a finite table of the kind considered in [Research XVI.1, Catalogue](inputs/Catalogue.md). The input is global automorphy over a function field. I derive the required local identities using functional equations and a polynomial calculation.

## 1. The statement

Let $h:G_F\twoheadrightarrow H$ be any continuous finite quotient of the absolute Galois group. View each $R\in\operatorname{Irr}_{\mathbf C}(H)$ as a representation of $W_F$ by inflation and restriction. The map $W_F\to H$ is onto by density. Use reciprocity with uniformizers going to geometric Frobenius, Rankin–Selberg factors and Artin factors in matching Tate normalizations, and self-dual measures.

**Proposition.** There is a simultaneous choice of irreducible supercuspidals $\pi_R$ of $\mathrm{GL}_{\dim R}(F)$, injective on isomorphism classes, with the following properties.

* $\omega_{\pi_R}=\det R$ via reciprocity. In degree one the match is reciprocity itself.
* $\pi_{R^\vee}\simeq\pi_R^\vee$ and $\pi_{R\otimes\chi}\simeq\pi_R\otimes(\chi\circ\det)$ for every character $\chi$ of $H$, identified locally by reciprocity.
* For **every** $R,S\in\operatorname{Irr}_{\mathbf C}(H)$ and every nontrivial continuous additive character $\psi$ of $F$,
$$
L(s,\pi_R\times\pi_S)=L(s,R\otimes S),\qquad
\varepsilon(s,\pi_R\times\pi_S,\psi)=\varepsilon(s,R\otimes S,\psi).
$$

This includes all equal degrees and self-pairs. It immediately gives the standard conductor by taking $S=1$. The proposition concerns existence on one quotient. It makes no assertion of surjectivity for that quotient or of an effective procedure to evaluate global automorphic representations.

## 2. One global quotient

Choose $F=k((T^{-1}))$ and write $K=k(T)$, with target place $\infty$. With compatible base points, [Katz, Theorem 1.4.1 and Corollaries 1.4.10–11, pp. 76, 82–83](https://www.numdam.org/article/AIF_1986__36_4_69_0.pdf#page=15) gives a continuous retraction
$$
r:\pi_1(\mathbf G_{m,k})\longrightarrow G_F
$$
of the arithmetic local map at $\infty$, factoring through the quotient tame at $0$. Compose $G_K\to\pi_1(\mathbf G_{m,k})$ with $h r$. This extends the entire quotient at once. In particular, all the representations $\widetilde R$ obtained from it restrict to the prescribed $R$ at $\infty$, are unramified away from $0,\infty$, and are tame at $0$. They are irreducible since their restrictions at $\infty$ are irreducible. Duality, tensor products and determinants commute with this pullback.

Fix $\ell\ne\operatorname{char} k$ and an identification $\overline{\mathbf Q}_\ell\simeq\mathbf C$. Finite group representations can be realized over a number field and transported through this identification. Thus $\widetilde R$ gives an irreducible lisse sheaf on $\mathbf G_m$ with finite-order determinant. Apply the Galois-to-automorphic direction of [Lafforgue, Theorem VI.9(i), pp. 157–158](https://www.laurentlafforgue.org/math/fulltext.pdf#page=158). I use existence of a cuspidal $\Pi_R$ unramified wherever $\widetilde R$ is unramified, with matching unramified Satake and Frobenius parameters. Put $\pi_R=(\Pi_R)_\infty$.

The central character agrees with $\det\widetilde R$ at all good places by the normalized Satake formula. The ratio is a Hecke character trivial away from finitely many places. Weak approximation on the remaining places and triviality on $K^\times$ force this ratio to be trivial everywhere. The argument includes rank one. The global contragredient and twists by the characters of the common quotient have the requisite good parameters, so strong multiplicity one gives the asserted duality and twisting identities after restriction. At this stage $\pi_R$ is irreducible. I still have to prove supercuspidality and all the pair identities.

## 3. Isolating a single place

Write
$$
\gamma(s,A,\psi)=\varepsilon(s,A,\psi)\frac{L(1-s,A^\vee)}{L(s,A)}
$$
with both entries dualized for a pair. Choose a nontrivial additive character $\Psi$ of $\mathbb A_K/K$. I use the following ingredients from Lafforgue's account.

| Ingredient | Location |
|---|---|
| Galois local factors, including unramified evaluation and deep character twists | [Lemmas VI.4 and VI.7, pp. 154, 156](https://www.laurentlafforgue.org/math/fulltext.pdf#page=154) |
| Grothendieck's functional equation and Laumon's product formula | [Theorems VI.6 and VI.8, pp. 155–157](https://www.laurentlafforgue.org/math/fulltext.pdf#page=155) |
| Unramified Rankin–Selberg factors and stability for highly ramified character twists | [Lemmas B.1 and B.3, pp. 221–222](https://www.laurentlafforgue.org/math/fulltext.pdf#page=221) |
| Global Rankin–Selberg functional equation and Henniart's isolation argument | [Theorem B.9 and Proposition B.11, pp. 226–229](https://www.laurentlafforgue.org/math/fulltext.pdf#page=226) |

Here is the isolation argument in the present two-place situation. Take a finite-order Hecke character $\eta$ trivial at $\infty$, arbitrarily deeply ramified at $0$ and unramified elsewhere. Indeed, splitting degree by a uniformizer idèle at $\infty$ identifies the degree-zero idèle classes with $(\prod_v\mathcal O_v^\times)/k^\times$, since $\operatorname{Pic}^0(\mathbf P^1)=0$. Take a character on the units at $0$ trivial on $k^\times$ and nontrivial on a prescribed deep unit layer, factoring through the finite quotient by the next layer. Such characters exist by separation of points in finite abelian groups. Extend by triviality on the other unit factors and the degree splitting. In particular the entire component at $\infty$ is trivial.

Compare the pairs $(\Pi_R\otimes(\eta\circ\det),\Pi_S)$ and $(\widetilde R\otimes\eta,\widetilde S)$, using class field theory for the Galois twist. Away from $0,\infty$ the local $L$-factors, their duals and the epsilon factors agree by the unramified formulas. These formulas allow ramification of $\Psi_v$.

Put $n=\dim R$, $m=\dim S$. At $0$ both local $L$-factors and both dual factors are $1$ for a sufficiently deep twist. Both epsilon factors then equal
$$
\varepsilon(s,\eta_0,\Psi_0)^{nm-1}
\varepsilon(s,\eta_0\,\omega_{\Pi_{R,0}}^m\omega_{\Pi_{S,0}}^n,\Psi_0).
$$
This uses B.3 and VI.7(ii) with the central characters already identified, since $\det(\widetilde R\otimes\widetilde S)=(\det\widetilde R)^m(\det\widetilde S)^n$. There are only finitely many pairs, so the depth can be chosen simultaneously.

Divide the two global functional equations after removing $0$ and $\infty$ from the Euler products. The partial functions agree on the two sides, as do their duals. They are nonzero rational functions. The product of the two remaining gamma factors therefore agrees, and the factor at $0$ cancels. Since $\eta_\infty=1$, I obtain
$$
\gamma(s,\pi_R\times\pi_S,\Psi_\infty)
=\gamma(s,R\otimes S,\Psi_\infty). \tag{1}
$$
The calculation works for every global $\Psi$. To cover an arbitrary local character $\Psi_\infty(a\,\cdot)$ with $a\in F^\times$, approximate $a$ by an element of $K^\times$ and use the corresponding global multiple of $\Psi$. Both local factors are unchanged by a sufficiently small multiplicative unit perturbation of $a$. On the analytic side the Rankin–Selberg change of variables uses only central character values for a unit, as in [Henniart–Lomelí, §§2.2(iv), 2.6](https://arxiv.org/pdf/1305.5452#page=3). On the arithmetic side the multiplier for a unit $u$ is $\det(R\otimes S)(u)$. This follows from Tate's rank-one formula and the uniqueness of Deligne's epsilon factors, since multiplying by the determinant preserves induction for virtual representations of dimension zero by transfer. Compare [Ueda, §3.1, p. 13](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=13). Only local constancy on $F^\times$ is needed here. Thus (1) holds for every $\psi$.

## 4. Recovering supercuspidality from a polynomial

Write $X=q^{-s}$ and let $\doteq$ mean equality up to $cX^b$ with $c\ne0$ and $b\in\mathbf Z$. For irreducible smooth $\pi,\tau$, write $(\rho_i)_i,(\sigma_j)_j$ for their full supercuspidal supports, with repetitions, in normalized induction. Form the polynomial
$$
P_{\pi,\tau}(X)=\prod_{i,j} L(s,\rho_i\times\sigma_j)^{-1}.
$$
Its constant coefficient is one. The key identity is
$$
\gamma(s,\pi\times\tau,\psi)\doteq
\frac{P_{\pi,\tau}(X)}{P_{\pi,\tau}(qX)}. \tag{2}
$$

I verify (2) directly from the [Bernstein–Zelevinsky classification and Jacquet–Piatetski-Shapiro–Shalika formulas, Lafforgue B.4–B.5, pp. 222–223](https://www.laurentlafforgue.org/math/fulltext.pdf#page=223). For supercuspidals $\rho,\sigma$, the roots of $A(X)=L(s,\rho\times\sigma)^{-1}$ are simple and indexed by unramified twists taking $\rho$ to $\sigma^\vee$. The dual pair has the reciprocal roots. Thus its inverse Euler polynomial at $1-s$ is $A(qX)$ up to a Laurent monomial.

For segments based at $\rho,\sigma$ with successive twists by $|\det|^i,|\det|^j$ of lengths $d\ge e$, B.5(ii) gives the gamma factor up to a Laurent monomial as
$$
\prod_{j=0}^{e-1}\frac{A(q^{-(d-1+j)}X)}{A(q^{1-j}X)}
=
\prod_{j=0}^{e-1}\prod_{i=0}^{d-1}
\frac{A(q^{-(i+j)}X)}{A(q^{1-i-j}X)}.
$$
The equality telescopes in $i$. Interchanging the segments covers the other ordering. Now multiply over segment pairs by B.5(i). This proves (2) even when the original $L$-factor differs from the product over the support.

On the arithmetic side put
$$
Q_{R,S}(X)=\det\!\left(1-X\Phi\mid(R\otimes S)^{I_F}\right)
$$
with $\Phi$ geometric Frobenius. The inertia image is finite, so the invariants of the dual are dual to the invariants. The same reciprocal-root argument gives
$$
\gamma(s,R\otimes S,\psi)\doteq Q_{R,S}(X)/Q_{R,S}(qX).
$$
Combine this with (1) and (2). Both polynomial ratios are regular at zero with value one. Consequently the Laurent monomial comparing the ratios is one. The rational function $P_{\pi_R,\pi_S}/Q_{R,S}$ is invariant under $X\mapsto qX$ and has value one at zero. Comparing Taylor coefficients there, $q^j\ne1$ for all $j>0$ forces
$$
P_{\pi_R,\pi_S}(X)=Q_{R,S}(X). \tag{3}
$$

For $S=R^\vee$ the order of vanishing of $Q_{R,S}$ at $X=1$ is $\dim\operatorname{End}_H(R)=1$. Indeed Frobenius acts semisimply by finite image and the inertia group together with Frobenius maps onto $H$. On the other side duality gives the dual support. By B.5(iii) each ordered pair of identical support entries contributes exactly one zero at $1$, and distinct entries contribute none. The order is therefore $\sum_\rho m_\rho^2$, where $m_\rho$ is the multiplicity of the exact isomorphism class $\rho$ in the support of $\pi_R$. The sum can equal one only for a single entry of multiplicity one. Hence $\pi_R$ is supercuspidal.

For arbitrary $R,S$, equation (3) now gives equality of the actual inverse Euler polynomials. Apply it also to the dual pair and substitute in (1) to get equality of epsilon factors. Finally the order at $1$ for $R,S^\vee$ is $\dim\operatorname{Hom}_H(S,R)$ on the arithmetic side and $\mathbf 1_{\pi_R\simeq\pi_S}$ on the analytic side. This proves injectivity and completes the proposition.

## 5. What the global input costs

This proof uses the forward construction from a global Galois representation and the unramified comparison of VI.9(i). The isolation in §3 follows the argument in [Lafforgue, proof of Proposition VI.11(ii), p. 163](https://www.laurentlafforgue.org/math/fulltext.pdf#page=163). I do not invoke his conclusion VI.9(ii) at the ranks being matched, the local correspondence in Chapter VII, or an existing local bijection.

There is a substantive dependency inside VI.9(i). [Proposition VI.11(i), pp. 159–162](https://www.laurentlafforgue.org/math/fulltext.pdf#page=159) uses the lower-rank global theorems VI.9 and VI.10(i), including the reverse global direction and lower-rank factor comparisons, in the converse theorem argument. In that induction the factor comparison is proved by global functional equations, analytic estimates and the globalization of supercuspidals in Lemma VI.12, whose trace formula proof is given on pp. 162–163. That globalization supplies no local Galois parameter. The proof of the global theorem precedes the deduction of the local bijection. Thus the argument here is independent of a completed local bijection in this specific sense, with a major global theorem as input. It provides no mixed-characteristic globalization.
