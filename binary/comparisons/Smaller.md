# Smaller assignments in the binary rank-eight comparison

## 1. A common choice through degree four

**Lemma.** For every local field $H$ of residue characteristic two we can choose bijections $C_{H,j}$ from irreducible complex Weil representations with finite inertia image of dimension $j$ to supercuspidals of $\mathrm{GL}_j(H)$, $1\le j\le4$. They respect transport by field isomorphisms, twists by characters, duals, determinant as central character, Swan conductor and level. For every ordered pair of these ranks with one rank at most two they preserve the two local factors for all conductors, spectral parameters and nontrivial additive characters. The leading digit with multiplicity at level one is preserved.

**Proof.** We use geometric reciprocity, the standard rank-two map, [Ueda's cubic Theorem 4.2, p. 16](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL3_local.pdf#page=16) and the inverse of [Ueda Q, Theorem I.1, pp. 5–6](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=5). Here Q denotes [Local constructions for the local Langlands correspondence for GL4](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf). Q §2.1.1(1), pp. 37–39 specifies the standard quadratic map of Bushnell–Henniart, *The local Langlands conjecture for GL(2)*, §33.4 and the same tame cubic map in residue characteristic two. They have the requisite standard comparisons for all character twists. Q §2.1.1 also lists local inputs on constants, types, algebraic induction and conductors. It requires no rank-eight comparison.

Q [Theorem 25.2.21, p. 1415](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=1415) gives $(2,2)$ and $(3,2)$ with the second entry dualized. Apply it to the contragredient in that position. Q (I.1) gives $(4,1)$ and $(4,2)$ in the ordinary convention. Symmetry supplies the transpose pairs. In particular this includes the nontrivial Euler factors in rank two against two. There is no invocation of an identity at $(4,4)$.

These maps are forced in the stated range. In ranks two and three the standard comparisons for all character twists and duals give the necessary gamma factors for [Jacquet–Liu, Theorem 1.3](https://arxiv.org/pdf/1601.03656#page=3), with the central character fixed. In rank four the generic nonsupercuspidal tests of rank two follow by multiplicativity from characters as in Q §I.1.3 and Lemma 1.1.7. Thus the same converse theorem applies. Transport by a field isomorphism preserves the functional equations and self-dual measures, so uniqueness first in degrees one through three and then in degree four gives transport of these maps. This also identifies the smaller assignments in earlier proofs whenever the corresponding bounded comparisons have been established. Twists and duality are part of the lower standard results in Q §2.1.1(1) and Theorem I.1(2).

In degree $j>1$ inertia invariants vanish since the unramified quotient admits only one-dimensional irreducibles. The Artin conductor is $j+\mathrm{Sw}$. The standard conductor of a split supercuspidal is $j(1+\mathrm{depth})$ by [Aubert–Baum–Plymen–Solleveld, Propositions 2.5–2.6](https://arxiv.org/pdf/1311.1606#page=10), also Q Lemma 1.1.2 in rank four. Equality of exponents for an additive character of conductor ideal $\mathcal O_H$ gives the asserted levels. Rank one is immediate from reciprocity.

After an unramified extension apply the same assignments over that field separately to each constituent of the arithmetic restriction. Clifford theory gives semisimplicity and each constituent has dimension at most the original one. Products of the constituent comparisons suffice in Section 12. This uses no assertion that a matrix coefficient or simple type is itself carried by base change.

## 2. Leading classes at level one

Use the arithmetic decomposition of [S7q-upper, §1](../supplement/S7q-upper.md). Write $q=|k_H|$, $t$ for a prime, and $\xi_b$ for the line of digit $b$ with trivial prime and residue values. For an irreducible test of rank $j$ at level one write $Y=\operatorname{Ind}_{K/H}(\xi_b R)$, where $K/H$ is unramified of degree $g$, $b$ has degree $g$ in the residue extension, and $R$ has rank $j/g$ and level below one. We show that the leading polynomial on the split side is
$$
               \prod_{a=0}^{g-1}(Z-b^{q^a})^{j/g}.
$$
Dualization changes the residue sign trivially. The reciprocal convention for probes is a separate operation.

* For $g=1$ twist down by the character of the given digit. The residual partner has level below one. On a lattice realizing its depth the integral grade of shift one acts trivially on a depth vector. Its determinant twist acts on that grade by the trace character of the scalar digit, since higher minors have valuation at least two. This gives $(Z-b)^j$.
* For $g>1$ with $R$ tame absorb its unramified line field. The full inducing line $\xi_b\tau$ over the unramified degree-$j$ extension has orbit length $j$ even when $g<j$. In degree two the regular unramified type has prime sign $-1$ as in the quadratic detector of Section 11. The same calculation permits a tame factor on the inducing line. At tests of break at most one retain it in the field character, and at larger breaks the selected scalar linearizer contributes its inverse tame value on both sides. In degree three Ueda's cubic Theorem 4.2 has trivial unramified correction. In degree four Q (1.1.3) has $\nu_4(t)=-1$. The leading coefficient acts by multiplication by $b$ on the whole residue space. When $j=4$, $g=2$ this includes each conjugate twice. The prime sign relative to the inducing line is $(-1)^{j-1}$.
* For $g>1$ with $R$ wild the only case is $j=4$, $g=2$, $\mathrm{Sw}_K R=1$. Its level $1/2$ is unchanged on unramified restriction, which remains irreducible by integrality of line breaks. Thus $R$ is irreducible on inertia. The tame inertia quotient has odd order in any finite image. Clifford theory therefore implies that $R$ is irreducible on wild inertia as well. Indeed a two-element orbit is impossible, and if wild inertia acts by scalars the cyclic tame quotient makes the inertia representation reducible. The inducing digit has two distinct conjugates, so the induction has exactly two unramified self-twists. Its partner is the algebraic induction of $C_{K,2}(R)\otimes(\xi_b\circ\det_K)$ with $\nu_2=1$. With $S$ the quadratic coefficient of shift $-1/2$, take ground coefficient $[b]/t+S$. Its multiple by $t$ has residue $b$ on each of the two graded $k_K$-lines. Each conjugate occurs twice. At shift $1/2$ the interior character retains the full determinant. This wild class differs from the preceding tame residual even when the leading polynomials agree.

For degree four see Q [§1.1.2.3, (1.1.3) and Proposition 1.1.19, pp. 36–37](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=36) and [§26.1.3, pp. 1416–17](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=1416). Proposition 1.1.19 identifies a candidate. The proof of Theorem I.1 uses exactly this candidate on the unramified strata via Theorems 7.2.28 and 8.4.13 in characteristic two and Theorem 12.2.1 in characteristic zero. See also the period-two calculations in Q §8.1, Corollary 8.2.17 and Proposition 12.3.5, pp. 546–47. This proves the lemma.

## 3. Prime sign in the rank-four test with a wild quadratic interior

Take $k_H=\mathbf F_2$, $K/H$ unramified quadratic with residue field $k=\mathbf F_4$ and nonidentity residue automorphism $\sigma$. Let $L/K$ be the totally ramified quadratic type field of the Swan-one interior and $\lambda$ the interior character on $L^\times$ after multiplying by $\xi_b\circ N_{L/K}$. The field action in the test of Section 14 is
$$
        a\longmapsto (-1)^{v_L(a)}\lambda(a)\,I(a).
$$
Here $v_L=v_K\circ N_{L/K}$ since the residue degree is one. The sign concerns a type-field prime. The correction $\nu_2$ of Q at a ground prime remains trivial.

**Proof.** We compare directly with [Bushnell–Henniart, §§5.5–5.8, especially (5.6.1), (5.6.3), (5.7.1)](https://arxiv.org/pdf/1103.5316#page=36), the algebraic induction used by Q. Here the tame parameter field is $K$ and the multiplicity is one. Choose a prime $x$ of $L$ with $x^2/t\in U_L^1$, possible by scaling by a residue root since squaring permutes $k^\times$. In the basis $1,x$ the associated graded matrix of $x$ is $\left(\begin{smallmatrix}0&t\\1&0\end{smallmatrix}\right)$. Representatives of the semilinear half-grade have the form
$$
       \begin{pmatrix}0&t u\\v&0\end{pmatrix}\sigma,\qquad u,v\in k.
$$
Conjugation by $x$ swaps the two coordinates. Conjugation by a nontrivial residue root $\zeta$ multiplies both by $a=\bar\zeta/\bar\zeta^\sigma$. Their commutator pairing is
$$
    (u,v)\longmapsto (-1)^{\operatorname{Tr}_{k/\mathbf F_2}(u v^\sigma)}
$$
since $b-b^\sigma=1$. Indeed multiply the two opposite semilinear matrices, evaluate the trace against $[b]/t$ and subtract the reverse trace. The $S$ term has positive shift on this product. The linear traces removed to normalize the operators are invariant under field conjugation. The centralizer radical acts by a scalar on this space since it is in the strict group at interior index one.

In the model of functions on $k$, $I(\zeta)$ is the permutation by $a$ and $I(x)$ is the Fourier transform with kernel $\frac12(-1)^{\operatorname{Tr}(u v^\sigma)}$. These operators intertwine the two actions by translations and modulations. They have the positive phase on the fixed vectors given by the unit delta function and the unit constant function. The Fourier operator squares to one and commutes with the permutation since $aa^\sigma=1$. We obtain
$$
 \operatorname{tr} I(\zeta)=1,\qquad
 \operatorname{tr}(I(\zeta)I(x))
    =\tfrac12\sum_{u\in k}(-1)^{\operatorname{Tr}(a^{-1}u u^\sigma)}=-1 .
$$
Indeed each nonzero $u$ has norm one and $\operatorname{Tr}(a^{-1})=1$. The permutation has one three-cycle so its determinant is one.

First normalize the interior character to be trivial at $t$ and on residue roots by a tame twist. This is possible since the norm of an embedded residue root is its square, and the prime value can be chosen independently. The proposed extension satisfies the kernel and determinant conditions of §5.6 Lemma 2. In the subgroup denoted $\,{}_p J_K$ there, write $h=x^n j$ with $j\in J_K^1$. This follows from $x^2/t\in U_L^1$ and the odd order of the residue units. The normalized interior type is one-dimensional. On $j$ the ground action is its scalar, and the trace at $\zeta h$ is the interior scalar at $h$ multiplied by
$$
             (-1)^n\operatorname{tr}\big(I(\zeta)I(x)^n\big)=1 .
$$
In (5.6.1) the sign multiplying the ground trace is one, by setting $h=1$ and using the normalized interior dimension one. Thus the extension has the given interior lift by §5.6 Lemma 3. The multiplicity-one case of (5.6.3)–(5.7.1) identifies it with algebraic induction. Undo the tame normalization by (5.7.3). On $L^\times$ both twists are through $N_{L/K}$. This proves the sign without a matching rank-eight integral.

## 4. Transport of a quadratic coefficient by tame twists

Let $R$ have rank two and Swan one over $H$. For the minimal quadratic coefficient $S$ of its partner put $z_R=\overline{t\det S}$. For every finite unramified $M/H$ one has
$$
              z_{R|_{W_M}}=z_R\qquad\text{in }k_M .
$$
Indeed $R_M=R|_{W_M}$ is irreducible by its level $1/2$. Let $\eta$ be any tame unitary line on $M^\times$ and let $\eta_0$ denote its restriction to $H^\times$. The virtual representation
$$
      V=\operatorname{Ind}_{M/H}\eta-\operatorname{Ind}_{M/H}1-\eta_0+1
$$
is tame of rank zero with trivial determinant by transfer. [Deligne–Henniart, Theorem 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) gives $W_H(R\otimes V)=1$, since the largest break of the tame input is at most zero and $0<(1/2)/2$. Induction in dimension zero, with trace pullback of the additive character of conductor ideal $\mathfrak p_H$, now gives
$$
     \frac{W_M(R_M\eta)}{W_M(R_M)}
       =\frac{W_H(R\eta_0)}{W_H(R)} .
$$
By the standard comparisons and [Bushnell–Henniart, *Langlands parameters for epipelagic representations of GLn*, §2.2 Lemma (2)](https://arxiv.org/pdf/1302.4304#page=6), the two sides are $\eta(\det S_M)^{-1}$ and $\eta(\det S)^{-1}$. Tame unitary characters separate $M^\times/U_M^1$. Multiply by $t$ and reduce to obtain the claim. This gives the required transport in S8-equal §2 with no affine count or root extraction.

## 5. Scope

The smaller-assignment lemma and the rank-four sign comparison use the stated lower-degree theorems as mathematical inputs. We have not independently reproved Ueda's preprints. The rank-eight local constructions and integral identities remain separate proof obligations.

The author PDFs checked were Q, 1,420 pages, SHA-256 b36826fee5b22abab592718be24c7159a8f231b9a78bf801852a3a71df69c028, and [Ueda's cubic paper](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL3_local.pdf), 106 pages, SHA-256 44c5982b5540d06ff1010cf1752ff1388d0cb97fa646e20b906c2c4386efcb46.
