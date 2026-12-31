# A third Swan layer for the binary prime-power criterion

Research proof for independent review · 30 December 2026

Let $F$ be a nonarchimedean local field with **two residue elements**, in either field characteristic. I work with irreducible complex Weil representations and supercuspidals. Set the additive conductor ideal to $\mathfrak p_F$ and use $W$ for the epsilon value at $1/2$. Characteristic-zero examples include $\mathbf Q_2$ and its finite totally ramified extensions.

## 1. Results and hypotheses

I obtain the following proposed results, relative to the local inputs of the linked proofs.

* The [finite prime-power criterion](Prime-power-test.md) holds at Swan bound three for every $k$, simultaneously on ranks $1,2,4,\ldots,2^k$, including its actions. One can also compare arbitrary character twists of the constructed rows with each other in distinct power-of-two ranks.
* In rank eight the assignment can be chosen to match **every** irreducible test of rank at most four, at arbitrary test depth, for every rank-eight row of Swan at most three and every character twist of such a row. Using the proposal in [Through-seven](Through-seven.md) below rank eight, this proves the bounded comparison [C_F(8,3)](Swan-bound.md).
* These two assertions have different uniqueness consequences. Even with all power-of-two ranks present in the third layer, the restricted tests admit a wrong choice in rank eight. I exhibit it in §4.

I use the local rank-two input of [Dyadic §4.1](Dyadic.md), the local comparisons and counts detailed in [Binary-two](Binary-two.md), [Ueda's rank-four preprint, Theorem I.1](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=5) in rank four, and the local machinery of [his reduction R, especially §§7 and 18.7](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=40). Use R, Theorem A at $k=1$ for rank three with the rank-two pair input specified in Through-seven. The match in rank eight itself does not require the proposed extension of R in ranks five to seven. I have not assumed an existing rank-eight correspondence.

## 2. Assembly in rank eight

The lower maps agree with the rows used in the smaller calculations. For rank three and Swan one the center and standard value already identify the single binary inertial class and its lift. For the rank-three Swan-two tests I need only coverage and the standard values. For rank four through Swan two use [Four-revisited](Four-revisited.md) and uniqueness against the lower tests. Use all the older rank-eight rows as proved in Binary-two. It remains to match the four new orbits of [S3-fields](S3-fields.md) with those of [S3-shallow](S3-shallow.md).

For a normalized rank-eight row $V$ of Swan three and the binary rank-three Swan-one test $D_3$ with determinant or center one and standard value one, put
$$
 g(V)=W(V\times D_3)/W(V)^3.
$$
I write $\times$ for the relevant pair, using tensor product on the arithmetic side. This quotient is independent of the unramified lift of $V$ because the numerator has exponent nine and the standard factor has exponent three. The following table combines the two calculations. In the first two rows take the symplectic arithmetic lift with root one. In the last two take the indicated inducing character with prime value one before normalizing. The arithmetic fields $L_j$ have equation $u^j=t(1+u)$ over $\mathbf F_2((t))$. The mixed-characteristic inputs are the transferred parameters.

| Arithmetic representative | $g$ | Matrix unit label $u$ of S3-shallow | $W^8$ after normalization |
|---|---:|---:|---:|
| $H$, cubic restriction of $D_8$ | $-1$ | $1$ | $1$ |
| $Q$, induction of $D_2$ from $L_4$ | $1$ | $-1$ | $1$ |
| $M_+$, induction from $L_8$ with $\lambda(1+u)=+\mathrm i$ | $\mathrm i$ | $\mathrm i$ | $-\mathrm i$ |
| $M_-$, induction from $L_8$ with $\lambda(1+u)=-\mathrm i$ | $-\mathrm i$ | $-\mathrm i$ | $\mathrm i$ |

The matrix unit label and the inducing field uniformizer are separate variables. Choose the matrix lift with the same $W$. In each matched orbit the possible values are the eight roots of the last column, each occurring once since raising an eighth root of unity to its third power is invertible. This defines a bijection on all 32 entries. It commutes with unramified shifts, which extends it to the entire inertial orbits.

Here are the checks on that **same** assignment. Let $L$ have rank $r\le4$ and Swan $w$. All Euler factors are trivial. By unequal levels the pair exponent is $\max(3r,8w)$ and the ordinary conductor adds $8r$.

| Test | Central pair value | Arithmetic proof |
|---|---|---|
| Tame | $W(V)^r\det L(t^3)$ | [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) |
| $D_3$ | $gW(V)^3$ | [S3-fields §3](S3-fields.md) |
| $D_4$ of Swan one, center and root one | $W(V)^4$ | [S3-higher §4.1](S3-higher.md), including $n=8$ |
| Rank two of Swan one, or a nonscalar torsion-two rank-four test $B_i$ of Swan two | $g^2 W(L)^8$ | [S3-deep-arith §§1–3](S3-deep-arith.md) |
| Other rank-four tests of Swan two | $W(L)^8$ | [S3-deep-arith §§1–5](S3-deep-arith.md) and [the cubic endpoint argument](S3-endpoint.md) |
| Rank three of Swan two | $W(L)^8$ | [S3-fields §4](S3-fields.md) |
| $w/r\ge3/4$ | $W(L)^8$ | Strict Deligne–Henniart above $3/4$, [Eight-arithmetic §4](Eight-arithmetic.md) at equality |

Unramified shifts of the two specified Swan-one tests contribute the shifting scalar raised to $3r$. On the matrix side use the center for $\det L$ and [S3-shallow §§3–4](S3-shallow.md) for the whole table. The positive levels strictly below $3/4$ possible in these ranks are $1/4,1/3,1/2,2/3$, so the comparisons exhaust the tests. The determinant change formula gives every additive character. Uniqueness follows by [Jacquet–Liu, Theorem 1.3](https://arxiv.org/pdf/1601.03656v3#page=3) and multiplicativity. It also follows directly on these normalized entries from the table, since the conductor specifies Swan three and $g,W$ distinguish every lift. Transport and duality now follow by applying the same uniqueness to the transformed assignment using the known lower compatibilities and the functional equation.

## 3. Passage to every power of two

Take the rank-eight choice of §2. For higher powers use [S3-higher](S3-higher.md) at Swan three and [Binary-two](Binary-two.md) for every older orbit. In degrees one, two and four use the local maps of §1. In every comparison involving at least one new orbit, consider the larger rank.

* If its Swan is three, the new tables apply. In ranks $n\ge16$ the only test below level $3/n$ of positive depth is the Swan-one test at rank $n/2$ and its unramified translates. At level $4/n$ a Swan-one test at $n/4$ is treated by induction along the maximal isotropic subgroup in S3-higher §4.3. The Swan-two tests at $n/2$ use that calculation and the half-integral endpoint of S3-deep-arith §4. All higher test levels are at least $6/n$.
* If its Swan is at most two and the smaller Swan is three, use the arbitrary-depth comparisons in [Binary-two §2](Binary-two.md) or the supplied lower theorem. At these unequal levels the answer only uses the standard value of the test on the normalized binary rows. The remaining comparisons were already proved.

Thus every requested comparison holds with consistent lifts. This gives the lift-independent products in the finite criterion. Self-twist counts agree and the field and duality actions on the new rows follow from §2 and S3-higher §5. For ranks at least eight any wild character twist of break $j$ sends an entry in this range to Swan $nj>3$, by the unequal-level rule. This gives the same exit from the finite table on each side. For ranks at most four use the full supplied maps, including returns under character twisting.

One may extend the assignment to all character twists of the matched entries. In ranks at least eight two presentations of such an entry differ only by an unramified twist of their shallow representatives, by the preceding exit calculation and the absence of nontrivial tame residue characters. Thus the extension is well defined and bijective on the two unions. To compare a pair, move the product of both twisting characters onto the smaller test. If that product is unramified the known comparison applies. Otherwise the larger untwisted entry still has level at most $3/n$, while the new test in rank at least eight has level at least one. Its standard factor matches by the character comparisons already proved for that smaller row. For a test of rank at most four use the full lower map even if its level decreases. This proves the asserted comparison for twisted pairs without imposing a Swan bound on the twisting characters.

## 4. A counterexample to uniqueness from the restricted table

Keep every row fixed except $H$ and $Q$ in §2. **Swap their matrix orbits**, always retaining the unique lift with the original $W$. This is possible since $W^8=1$ on both. The altered bijection respects the actions. In particular the root-one representatives on both sides are self-dual, fixed under field transport since the original $g$ and $W$ are preserved, and the swap extends equivariantly on their unramified translates. Field transport here is binary, so changing the uniformizer by a unit preserves the normalization. The additive-character change contributes only the already matched determinants, trivial on units for these tests.

Against smaller powers of two, all entries of the second table are unchanged since the only correction depending on $g$ is its **square**. In larger power-of-two ranks through Swan three these rows can occur as a test. For any such larger row the level $3/8$ is at least twice its level. The preceding comparisons depend on this test only through its standard value. Thus the swap is invisible at every rank in this bounded family. The same reasoning holds after arbitrary character twists as in §3.

Against $D_3$, however, the arithmetic quotient on $H$ is $-1$ and its new matrix quotient is $+1$. This refutes uniqueness from the restricted comparisons even when every power-of-two rank is included at this Swan bound. It does not contradict [Ueda's Theorem B](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=7), which assumes unbounded Swan conductors over all the required fields.

In fact an independent choice of this kind is possible in each rank $2^s$ for $3\le s\le k$ by S3-higher §5. There are at least $2^{k-2}$ systems at a finite bound $k\ge3$, with the lower maps fixed. For ranks above eight I have not proved which of the two assignments will pass additional tests. This is a limitation of the information used at this stage.

## 5. Next range

Neither increasing $k$ at fixed Swan bound nor adding scalar twists gives the missing all-depth hypotheses. In particular rank eight at Swan four is outside the twist union just proved. From [Geometry-route (1)–(2)](Geometry-route.md), the counts of its inertial classes by unramified self-twist order $1,2,4$ are
$$
 8-2=6,\qquad(27-1)/2=13,\qquad(225-9)/4=54.
$$
Thus there are 73 orbits and $6\cdot8+13\cdot4+54\cdot2=208$ normalized entries. Rank two at Swan one and rank four at Swan two now have **the same level** as the large entry. The unequal-level comparison alone no longer gives the conductors. Determining which of these smaller rows cancels the leading action, then recovering the common phase on each lift, is a concrete next problem.
