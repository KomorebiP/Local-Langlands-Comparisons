# A finite criterion using only unequal prime powers and inertial classes

Research argument for review · 30 December 2026

I work in the conventions of [Local computation](Local-computation.md). The target is the ordinary complex correspondence over *all* nonarchimedean local fields, with field transport, twists, contragredients, determinant and all pair factors. I use Ueda's unbounded Theorem B and then Theorem A as external local results. The purpose is to isolate a smaller local identity whose proof would suffice. The argument itself neither imports a global count nor assumes a completed correspondence.

## 1. Tables without unramified choices

Work over one field $F$ of residue characteristic $p$, uniformizer $\varpi$ and additive character $\psi$ of conductor ideal $O$. Use the following finite data on each side separately for integers $k,W\ge0$.

1. Use only ranks $d=1,p,\ldots,p^k$ and Swan conductor at most $W$. Take classes modulo *all unramified twists*. Normalize each representative to have determinant (respectively center) one at $\varpi$. Record rank, Swan, the determinant or center on units, and the number $t_v$ of unramified self-twists at vertex $v$. Put $e_v=d_v/t_v$. These are finite lists by [the catalogue proof](Local-computation.md). An orbit of normalized representatives is obtained by twisting by $\mu_{d_v}$ and contains exactly $e_v$ classes. Compute $t_v$ by these same finite equivalence tests. For characters $e_v=1$.
2. Record the arrows of duality, character twist and field automorphism **on inertial classes**. For a finite test allow any finite list of characters and automorphisms and record a special symbol when an image lies outside the table. It suffices to use characters trivial at $\varpi$. All these actions make sense on inertial classes. They need not preserve the chosen normalized representatives.
3. For every pair $i,j$ with $d_i>d_j$ record only the ordinary pair conductor $a_{ij}$ and central epsilon value $c_{ij}$ of the chosen representatives. Weil pairs use tensor products, matrix pairs Rankin–Selberg factors. Both Euler factors are trivial. Both $t_i$ and $t_j$ divide $a_{ij}$ by the self-twist shift. If the representatives are changed by $z_i\in\mu_{d_i}$, $z_j\in\mu_{d_j}$ then
$$
c_{ij}\longmapsto c_{ij}\,y_i^{b_{ij}}y_j^{b_{ji}},
\qquad y_i=z_i^{t_i},\quad b_{ij}=a_{ij}/t_i,\quad b_{ji}=a_{ij}/t_j. \tag{1}
$$
Here the indices on $b$ name the endpoint used for division. The conductor and the other data are independent of the lifts.

No pair conductor or phase compares two classes of the same rank. Rank one is identified by the character on units and the normalization on $\varpi$.

**Finite criterion.** For every field, every $k,W$ and every finite selection of the actions in step 2, the vertex sets must admit a bijection preserving the data of steps 1–2, the conductors and the lift-independent products in §2. One does not choose compatible bijections across these finite problems. Existence of an arbitrary permutation of the right size is insufficient.

For effective tests on a given field, automorphisms can be restricted to a dense set. In characteristic zero the group is finite. In $\mathbf F_q((T))$ use coefficient field automorphisms and substitutions taking $T$ to a polynomial of valuation one. On the matrix side a sufficiently small perturbation fixes the finite table on the normalizer modulo its central translations after passing to inertial classes. This follows in standard order coordinates by preserving the residue matrices of a finite set of representatives, the lattice chain and the designated central subgroup. On the Weil side, approximate coefficients of a separable polynomial for a generator of the relevant finite Galois extension. For sufficiently close perturbations, Hensel's lemma gives one nearby root for each old root in the same extension. The correspondence of roots respects the Galois action since the disjoint root balls can be taken of common radius. A chosen generator and its nearby root generate the same field by Krasner's lemma. The induced semilinear identification thus commutes with the finite Galois action up to the choice of a root, which changes it by inner conjugacy. Consequently stabilizers of these classes are open. The proof can alternatively quantify over all finite lists of actual automorphisms.

## 2. Exact elimination of the scalar equations

For every matrix vertex $i$ with $e_i>1$, choose a vertex $j(i)$ of lower rank with
$$
\gcd(b_{i,j(i)},e_i)=1,\qquad
w_{j(i)}\le\lfloor w_i/p\rfloor .
$$
This is guaranteed by [the orientation theorem](Orientation.md), since unramified normalization of the detector preserves the conductor. This test belongs to the finite list even at the boundary $w_i=W$. A candidate permutation must preserve the conductor exponents, so the same marked edges can be used on the Weil side. No advance choice of an arithmetic partner for a matrix test is required. On both sides take the same integer $u_i$ inverse to $b_{i,j(i)}$ modulo $e_i$.

On **each** side independently take $h_i=1$ if $e_i=1$ and otherwise compute in increasing rank
$$
 h_i=(c_{i,j(i)}\,h_{j(i)}^{-b_{j(i),i}})^{u_i}.
$$
Retain precisely the following phase data:
$$
 H_i=h_i^{e_i},\qquad C_{ij}=c_{ij}h_i^{-b_{ij}}h_j^{-b_{ji}}\quad(d_i>d_j). \tag{2}
$$
These are Laurent monomials in the original epsilon values. $h_i$ itself need not be a root of unity. By (1) and induction $h_i$ changes by the factor $y_i$, so (2) is independent of all chosen lifts. Even the longest expression $C_{ij}$ only uses the edge in question and two descending paths of at most $k$ edges. One can require the identities for every admissible detector choice or use any one common choice after aligning the conductor data.

Conversely, suppose the products agree under the candidate permutation. Take
$$
 y_i=h_i^{\rm Weil}/h_i^{\rm matrix}.
$$
The first equality in (2) says $y_i^{e_i}=1$. The second gives exactly (1) for the required phase ratios. Twisting the matrix representatives by any $z_i$ with $z_i^{t_i}=y_i$ therefore makes **all** unequal-degree comparisons exact, for the same representatives. Distinct such roots give the same isomorphism class. Uniqueness also follows recursively from the detecting edges.

This step deals with a real obstruction. Knowing separately that each required ratio is an allowed root of unity does not establish that a single correction at each vertex will work. The two types of products in (2) impose the compatibility. Testing them uses no extraction of roots of the measured epsilon values.

The maps on representatives extend uniquely to all unramified twists since the self-twist groups coincide. Any normalized extension is a bijection on that vertex's normalized classes. The two entries of a pair can be shifted independently, so the full gamma identities for these degrees follow from the measured conductor and phase.

## 3. The implication to the full correspondence

**Theorem.** Given [Ueda, Theorems B and A, pp. 6–7](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=6), the finite criterion is necessary and sufficient for the full target of this note. In the sufficient direction there is no additional requirement to compare equal prime powers, to choose scalar corrections, or to assume that a putative map on normalized entries is natural.

**Proof.** Necessity follows by restricting the full correspondence, using unramified equivariance and choosing corresponding representatives before applying (2).

For sufficiency take representatives of isomorphism classes of local fields. For one such field take all normalized entries of prime-power ranks. For each exact rank, unit determinant or center, Swan conductor and self-twist count the lists are finite, and their cardinalities agree by the criterion. Take the product of the finite sets of bijections on these exact blocks. Impose the following closed conditions.

* Commute with the remaining unramified twists on normalized entries.
* Match every unequal-rank gamma factor for $\psi$.
* On the induced inertial classes commute with duality, character twists and automorphisms.

Every finite collection of these conditions involves a finite table and finitely many actions. Increase its bounds to include the required images. Sections 1–2 give a solution on that table, extendible arbitrarily as a block bijection elsewhere. Thus compactness gives a simultaneous solution. With the countable dense automorphism tests one can equivalently use the finitely branching tree argument of [Swan bound §3](Swan-bound.md). Extend by arbitrary unramified twists and call the resulting bijections $A$. The determinants give centers on all of $F^\times$. The additive change law now gives the pair identities for every additive character. On these degrees the Euler factors are one.

To prove full equivariance, first observe a uniqueness statement. Two systems with the same inertial assignment, the center condition, rank-one reciprocity and all unequal prime-power comparisons coincide. Induct on the rank $n=p^a$. Every lower test has a common preimage by lower-rank bijectivity. The two possible outputs for a given input are unramified twists of each other with fixed center. The single test from §2 forces equality unless $e=1$, when equality is automatic.

For a character $\chi$ compare $A$ with $R\mapsto A(R\chi)\chi^{-1}$. For a lower test $S$ whose map already respects twists, compare $A(R\chi)$ with $A(S\chi^{-1})$ in the gamma identity. The opposite twists cancel on both sides. Thus the two candidate outputs have the same lower tests. Their inertial class and center agree, so the preceding argument applies. This is induction on rank and proves compatibility with all character twists. For duality compare $A$ with $R\mapsto A(R^\vee)^\vee$, using the functional equation for dual pairs with inverse additive character. For a field automorphism compare with the conjugated system, using the transported additive character. In each case the inertial action was imposed in the finite problem and the same uniqueness applies. Transport to every isomorphic field is therefore independent of the chosen isomorphism.

We now have PP1, PP2 and unequal-degree PP3 in **every** power over **every** finite separable extension. Apply Ueda B to obtain the equal-degree identities, and A for arbitrary ranks and the segment rule. This last implication would be unjustified for an isolated finite bound. The proof is complete.

## 4. What the reduction leaves

The unresolved local theorem is existence of the inertial bijections with the invariant products (2) and the finite action data. The preceding equivalence is a reduction, not a proof of this existence. For instance a wrong phase at a vertex may change $H_i$ while preserving every conductor. The advantage over the original table is that neither equal-degree pairs, intermediate composite ranks, nor unramified lift choices occur in the comparison. Character twists are tested on inertial classes and field automorphisms only inside each field. The finite problems use no commutation with restriction to a larger field. The argument does require the full unbounded quantifier in Theorem B.
