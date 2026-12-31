# A local comparison for rank eight through Swan four over a binary residue field

Research draft · 30 December 2026

Let $F$ be a nonarchimedean local field with **two elements in its residue field**, in either characteristic. I use complex irreducible Weil representations and supercuspidals, geometric reciprocity, a uniformizer $t$ and an additive character with conductor ideal $\mathfrak p_F$. Write $W$ for the central epsilon value. A centered row has determinant or central character one on $t$. The torsion number is the number of unramified self-twists. I use *family* to mean an orbit under unramified twist.

## 1. Proposed statement

Relative to the local results and computations specified below I obtain a bijection in rank eight at Swan conductor at most four, preserving determinants as centers, unramified shifts, and the factors against **every irreducible test of ranks one through four, with no bound on the test conductor**. This extends the prior rank-eight claim of [Binary-three](Binary-three.md) by one Swan layer. The new argument does not increase the Swan bound in ranks sixteen and above.

The lower maps in ranks one through four come from local reciprocity, the local quadratic input of [Dyadic §4.1](Dyadic.md), [Ueda R, Theorem A at $k=1$](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=7) with the quadratic pair input, and [Ueda Q, Theorem I.1](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=5). In particular I use Q also over extensions. I use the **split calculations** of R §§6–7, 16, 18 and 21, including their proofs for the repeated cases as identified in the individual notes. The rank-eight comparison is a proposed deduction. I assume no prior rank-eight matching. The references to the two preprints are to the copies identified in [Through-seven §1](Through-seven.md). Full working-copy SHA-256 digests are recorded in [the reading guide](START-FOUR.md).

For a lower test $L$ of rank $m\le4$, Swan $w$, put $s=\operatorname{Sw}(X\otimes L)$ and use the analogous conductor excess on the matrix side. Different ranks imply trivial Euler factors. In the present conventions the ordinary conductor is $8m+s$, and the epsilon function in the spectral variable $v$ is $W\,2^{-s(v-1/2)}$. At different levels $s=\max(4m,8w)$ for a new row by the arithmetic break calculation and [Bushnell–Henniart §5.4](https://arxiv.org/pdf/1510.01528v2#page=24). At equal levels both quantities must be recomputed. The comparisons use ordinary tensors and pairs. In R the second matrix input is dualized accordingly.

## 2. Exhaustion and the nine patterns

By [Geometry-route (1)–(2)](Geometry-route.md) the new family counts are $8-2=6$, $(27-1)/2=13$ and $(225-9)/4=54$. The arithmetic transfer is in the strict low-depth range $1/2<1$. The only same-level tests through rank four are the rank-two Swan-one $D$ and rank-four Swan-two $B_*, B_0,B_1,B_2,P_0$ of [S4-two](S4-two.md). The next table gives the **pair Swan**, not the ordinary conductor. The $B_j$ column applies separately for each $j$. Lower and upper labels in the proofs are local to the respective files.

| Torsion | Family | Orbits | Centered entries | $D$ | $B_*$ | $B_j$ | $P_0$ |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | $J$ | 1 | 8 | 5 | 10 | 16 | 12 |
| 1 | $Q$ of S4-wild | 1 | 8 | 6 | 12 | 16 | 11 |
| 1 | $M_r$ | 4 | 32 | 7 | 14 | 16 | 14 |
| 2 | I | 1 | 4 | 6 | 12 | 16 | 10 |
| 2 | II | 3 | 12 | 6 | 12 | 16 | 12 |
| 2 | III | 9 | 36 | 8 | 16 | 14 | 16 |
| 4 | $f=1$ | 3 | 6 | 4 | 8 | 16 | 12 |
| 4 | $f=2$ | 6 | 12 | 8 | 16 | 12 | 16 |
| 4 | $f=4$ | 45 | 90 | 8 | 16 | 16 | 16 |
| | **Total** | **73** | **208** | | | | |

The 90 entries in the last row illustrate why this table alone does not determine a correspondence. They all have exactly the same four conductor columns. The local constants and finite character labels carry additional information.

## 3. Building one assignment that passes all the tests

**Torsion four.** Use [S4-four](S4-four.md) with the simultaneous Frobenius orbits of the rank-two residue label and residual determinant over the unramified quartic. The three possible degrees of the first label are $f=1,2,4$. The finite label is regular relative to that subfield. The standard value chooses the two lifts in each orbit. Section 2 compares the common and disjoint classes and the quartic with no nonidentity self-twist. Sections 3–4 handle all other levels. In particular the cubic Swan-two comparison retains the norm digit of order two, and the quartic Swan-three comparison uses a trace coefficient detected by inertial self-duality.

**Torsion two.** Use [S4-two §§1–2](S4-two.md) to distinguish the three patterns. For type I use its §§3–4, including the comparison on the repeated class. For the other twelve, [S4-interior](S4-interior.md) proves the standard and unequal-level formulas up to a residual permutation and a twofold choice of lift. [S4-contact](S4-contact.md) fixes those choices. First select the interior quartic class using the two probes in §1. On the untwisted arithmetic model with orthogonal inducing row take the real split extension of §2. This comparison includes the standard value with sign. Choose the prime sign by the $D$-root on II or the $B_0$-root on III, then transport the three residue twists by the norm on the parameter field. Section 3.1 evaluates the remaining common-predecessor integral on II. Section 4 verifies that the residue twists preserve the comparisons, including the $P_0$-test whose arithmetic proof uses cancellation one level below the leading character. Thus the choices of §1 in S4-interior are made simultaneously. Different free choices there would require a new check.

**Torsion one.** Use [S4-wild](S4-wild.md) on the arithmetic side and [S4-types](S4-types.md) on the matrix side, as combined in [S4-assembly](S4-assembly.md). Two families have different approximation depths from the four octic inductions. The latter have raw invariant $W^2/\det(t)=r$ with $r^4=1$. This gives the matrix unit label $r^{-1}$, including the two nonreal cases. An odd pair exponent then fixes the orientation. In this part the equality of the phases requires both the local field sums and the weak-group calculations.

Each construction also counts its own outputs. In particular the interior quartic assignment is injective by the distinct probe signs, Frobenius descent and the regular action of the residue twists, and the two true sign choices in §2 of S4-contact are distinguished by the indicated detector. In the other torsion numbers use the distinctness checks in S4-four and S4-assembly. Since the counts in §2 agree, the assignment is onto. This is a proof plan with the local derivations in the linked notes, not an inference from testing a sample.

## 4. Compatibility and scope

On each orbit with torsion number $b$ the distinct centered choices form a torsor under $\mu_8/\mu_b$. The smaller factors on shifting by $\nu_z(t)=z$ change by $z^s$. The exponents in §2 and at unequal levels are divisible by $b$, as required. The indicated root comparison at exponent prime to eight for torsion one, at exponent six or fourteen for torsion two, and at exponent four for torsion four is faithful on this quotient. The chosen shifts therefore give the comparisons on the entire orbits. Center equality supplies all additive-character changes. This also supplies the conductor-ideal-$O$ normalization in [Swan-bound](Swan-bound.md).

There is an independent way to check the consequences for actions. Since the test range is unrestricted in conductor, the local converse theorem in the form used in [Reconstruction](Reconstruction.md) forces uniqueness of a supercuspidal partner given these factors and the center. Moving any character twist to the lower input shows that the assignment extends consistently to the union of all character twists of these rows. If different presentations describe the same input, the two candidates have identical comparisons. Duality follows by the functional equation and compatibility on lower tests. Field transport follows by changing the additive character and using all transported tests. No such uniqueness argument is available from the table of conductors alone.

Combining the result with [Through-seven](Through-seven.md) gives the proposed finite half-rank comparison $C_F(8,4)$. That consequence additionally depends on the earlier extension through ranks five to seven. The rank-eight step against ranks one to four does not. I have not established the all-field, all-depth hypotheses of [R, Theorem B](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=7), or the independent construction of all inputs and placements of [Paper XI](Packet.md). The earlier Swan-three ambiguity at other ranks also remains. The next layer at rank eight has $2^{5-1}=16$ families and 128 centered entries by the same count, now all of torsion one. Its level $5/8$ lies strictly between the equal-level tests of this note and the cubic test of level $2/3$.
