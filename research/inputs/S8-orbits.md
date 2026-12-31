# The next conductor in rank eight

30 December 2026 · Consequence and boundary of the Swan-seven proof

Let $F$ have exactly two residue elements, in either characteristic. Write $W$ for the standard root and $w$ for Swan. Work with the proposed comparisons against every test of ranks through four from [S7q-assembly §5](../companion/supplement/S7q-assembly.md). I describe exactly which part of $w=8$ is reached immediately by twisting and count the other arithmetic entries.

## 1. Twisting the complete range below level one

There is a unique character $\xi$ of break one with value one at the prime. Its nonzero digit is the sign of the first principal coefficient. For every irreducible arithmetic entry $Z$ of rank eight with $w<8$ and constructed partner $\Pi_Z$, assign
$$
                  Z\xi\quad\longleftrightarrow\quad
                         \Pi_Z\otimes(\xi\circ\det).
$$
Both entries have Swan eight since the scalar twist is deeper than the initial row. On the split side this follows from the scalar twist rule for the leading stratum, or the unequal-level conductor formula with a character. Both preserve the required determinant relation. All the comparisons follow by moving the character across the pair to the smaller test, using the twist compatibility of the smaller partners and the unrestricted test conductors in the earlier layers. This also works with any character of break $h\ge1$, giving Swan $8h$.

At level one these are exactly the arithmetic entries with a single Frobenius-fixed leading digit. In fact the digit must be one and canceling it leaves break below one by [S7q-upper §1](S7q-upper.md). On the split side this set can be specified without testing a type label. It consists precisely of those supercuspidals whose inverse twist has Swan below eight. The inverse twist is unique and recovers the old assignment. This proves a bijection of these subsets. For $h>1$ the result just gives the subsets obtained by the displayed twisting procedure. It does not assert that one high digit drop puts an arbitrary row below level one.

## 2. Counting the low rows

The following uses the formulas of [Geometry-route §1](Geometry-route.md) and the arithmetic counts as in the earlier layers. Write $t$ here for the order of the unramified self-twist group, including the identity. An orbit gives $8/t$ lifts with determinant one at the prime.

| $w$ | $t=1$ | $t=2$ | $t=4$ | $t=8$ | Total families | Centered lifts |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 30 | 30 | 30 |
| 1 | 1 | 0 | 0 | 0 | 1 | 8 |
| 2 | 1 | 4 | 0 | 0 | 5 | 24 |
| 3 | 4 | 0 | 0 | 0 | 4 | 32 |
| 4 | 6 | 13 | 54 | 0 | 73 | 208 |
| 5 | 16 | 0 | 0 | 0 | 16 | 128 |
| 6 | 28 | 70 | 0 | 0 | 98 | 504 |
| 7 | 64 | 0 | 0 | 0 | 64 | 512 |
| Total | 120 | 87 | 54 | 30 | **291** | **1,446** |

These same counts apply after the fixed scalar twist. In particular this gives the full torsion-one subset of Swan eight.

## 3. The remaining arithmetic inputs

For a level-one parameter let $f$ be the length of the orbit of its last digit. Fix one representative $d$ per orbit and the line $\xi_d$ over $F_f$ trivial on the prime and on residue roots of unity with that first digit. Here $F_f/F$ is unramified of degree $f$. By the eigenspace argument,
$$
        X=\operatorname{Ind}_{F_f/F}(\xi_d Z),
          \qquad \dim Z=8/f,\qquad \operatorname{level} Z<1.
$$
Conversely this is irreducible for every such irreducible $Z$, since conjugates in different digit sectors cannot intertwine. Fixing $d$ removes exactly the Frobenius redundancy. Unramified shifts upstairs are all restrictions from downstairs, and the self-twist order is multiplied by $f$. Hence the number of centered lifts per family is the smaller rank divided by the smaller self-twist order. This argument counts lifts by their number and does not require the centered prime values of the inducing parameter to induce literally to centered prime values downstairs.

| $f$ | Regular digit orbits | Rank of $Z$ | Families of $Z$ per digit | Rank-eight families | Centered lifts |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 8 | 291 | 291 | 1,446 |
| 2 | 1 | 4 | 348 | 348 | 996 |
| 4 | 3 | 2 | 345 | 1,035 | 1,710 |
| 8 | 30 | 1 | 255 | 7,650 | 7,650 |
| Total | | | | **9,324** | **11,802** |

For example, for $f=2$ the four possible Swans $0,1,2,3$ of $Z$ have respectively $60,9,135,144$ families over the field with four residue elements. For $f=4$ there are $120$ tame and $225$ Swan-one families per digit orbit. Independently the rank-eight Swan-eight count by self-twist order is $120,267,837,8100$. The [calculation](../companion/supplement/s7q_checks.py) checks both totals and the refined order counts.

## 4. Next implication to prove

The immediate task beyond scalar twisting is to construct and compare the unramified inductions for the three remaining orbit lengths. This requires control of the split descent and pair factors. An inventory of the inducing objects only gives the arithmetic side. In the degree-two orbit a residual quartic meets restricted tests of rank as high as four. The previous half-rank correspondence alone does not supply an arbitrary quartic-by-quartic identity. One should separate disjoint leading orbits from coincident ones before deciding how much of such a comparison is really needed. In the coincident case the test itself decomposes after unramified restriction. For a rank-four test with orbit length two its pieces there have rank two. This is one reason to pursue the degree-two orbit directly.
