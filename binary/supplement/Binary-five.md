# A local construction at rank eight and Swan five over a binary residue field

30 December 2026 · Research draft for independent review

[Reading guide](START-FIVE.md) · [Three-test reconstruction](S5-separation.md) · [128 centered classes](swan-five.csv) · [Previous layer](Binary-four.md)

## 1. Proposed statement

Let $F$ be a nonarchimedean local field with residue field **of size two**, in either characteristic. For complex irreducible Weil parameters and supercuspidals of rank eight and Swan conductor five, I obtain a proposed local bijection preserving determinant as central character, unramified twists and both local factors against **every irreducible test of ranks one through four**, with unrestricted test conductor. The construction has sixteen families under unramified twisting. On the 128 classes with center or determinant fixed to one on a uniformizer, the standard factor, one line of break one and one cubic of Swan two suffice to reconstruct the assignment. I prove that no two individual tests in these ranks suffice, counting the standard factor as one.

I use geometric reciprocity, a uniformizer $t$, the additive character of conductor ideal $\mathfrak p$ and $W$ for the value of the epsilon factor at $1/2$. In equal characteristic I read the constant term against the binary sign. The central characters of the rank-eight entries are unramified because their level is below one and the residue field is binary. I call an entry centered if its determinant or center takes $t$ to one.

The lower maps use local reciprocity, [Dyadic §4.1](Dyadic.md), [Ueda R, Theorem A at $k=1$](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=7) with the quadratic pair input, and [Ueda Q, Theorem I.1](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=5), including over the auxiliary fields. I also use the split integrals and type calculations in R, particularly §§7 and 18, as specified in the notes. I use the second slot dualized in R so the comparisons below concern ordinary pairs and ordinary tensors. The rank-eight identification is the proposed deduction here. I use no previously matched rank-eight representation to choose it.

## 2. The assignment

Write $\nu_c$ for the unramified character with value $c$ at $t$. For a centered input $X$, use the two tests $B(v)$ induced from the cubic $w^3=t$ with the line of conductor three taking $w$ to $-1$ and $1+w$ to $v=i,-i$. Put
$$
 q_v=\frac{W(X\otimes B(v))}{W(B(v))^8}.
$$
The calculations give
$$
 (-1)^a=q_i^4,\qquad (-1)^{1-b}=q_i/q_{-i},\qquad
 U=q_i^{-1}i^{b-1}(-1)^{b(1+a)},\qquad
 z=\big((-1)^a W(X)\big)^{13}.                                    \tag{1}
$$
Here $a,b$ are bits, $U^4=(-1)^a$, $z^8=U^{a+2b}$ and $W(X)=(-1)^a z^5$. On the matrix side take
$$
 \pi^8=t(1+a\pi+b\pi^2+\pi^7),\qquad A=\pi^{-5},\qquad
 \Lambda(1+\pi)=U,\quad \Lambda(\pi)=z.
$$
Take the compact induction of [S5-matrix §2](S5-matrix.md), which specifies the remaining values on the strict group. In particular $z$ denotes the matrix prime value here. The centering twist on the arithmetic side is a separate number.

On input of arbitrary determinant, center first by choosing any eighth root of its inverse value at $t$. Undo the same twist on the output. Replacing this choice by a factor $c$ with $c^8=1$ leaves both $q_v$ unchanged and multiplies $W(X)$ by $c^5$. Equation (1) then multiplies $z$ by $c^{65}=c$. Thus the construction is well-defined and commutes with every unramified twist.

### 2.1. Verification that the labels are exhaustive

By [Geometry-route (1)–(2)](Geometry-route.md) each side has $2^{5-1}=16$ families, with trivial group of unramified self-twists by coprimality. Each has eight centered lifts. On the matrix side [S5-matrix §§2–3](S5-matrix.md) also distinguishes the types by intertwining. On the Weil side I use [S5-arith §§1–5](S5-arith.md) and [S5-Hc §§1–3](S5-Hc.md). Write $\zeta=\exp(2\pi i/8)$.

| Arithmetic source | Count | $(a,b)$ | $U$ |
|---|---:|---|---|
| $M_{r,h}$ from $u^8=t(1+u)$, $r$ odd modulo eight, $h=0,1$ | 8 | $(1,1-h)$ | $\zeta^{(1+2b)r}$ |
| $N_r$ from $u^8=t(1+u^3)$, $r=2,6$ | 2 | $(0,0)$ | $\zeta^{-r}$ |
| $I$ from determinant-one rank two over $u^4=t(1+u)$ | 2 | $(0,1)$ | both signs |
| $J$ from the other rank-two determinant type over the same quartic | 2 | $(0,1)$ | both square roots of $-1$ |
| Primitive towers $H_e$ for $e=0,1$ | 2 | $(0,0)$ | $(-1)^e$ |

The calculations establish $q_v=U^{-1}v^{b-1}(-1)^{b(1+a)}$ and $W(X)^8=U^{5(a+2b)}$. In particular the conditions on $z$ are consistent since $5\cdot13=65$. These ordered cubic values distinguish the families before using any other tests. Within each family the eight centered standard values are distinct. This proves bijectivity. In the four $I,J$ rows one may use the line sums of S5-arith §4.1 to choose the sign, or use the value of the indicated cubic factor of the input. The latter uses only same-side local computation. For a second prescription using just one cubic see [S5-separation](S5-separation.md).


## 3. Factor verification

For an irreducible test $Y$ of rank $r\le4$ and Swan $w$, set $y=w/r$. The level $5/8$ cannot occur since $8$ would divide $r$. The Euler factors are one by different ranks. The pair Swan is
$$
 s=\max(5r,8w)
$$
by the arithmetic break rule and [Bushnell–Henniart §5.4](https://arxiv.org/pdf/1510.01528v2#page=24) on the matrix side. The ordinary conductor is $8r+s$ and the epsilon factor at parameter $v$ is $W_{\rm pair}\,2^{-s(v-1/2)}$. An unramified shift of either input by $\nu_c$ multiplies the pair value by $c^s$. Thus it suffices to check the centered values. I use the lower labels of [S4-two](S4-two.md), with $P$ now centered.

### 3.1. Shallower tests

The two independent calculations are [S5-arith](S5-arith.md) on Weil parameters and [S5-matrix §4](S5-matrix.md) on the split side. For centered $Y$ the common table is

| Test | $W_{\rm pair}/W(X)^r$ |
|---|---|
| Tame or $D_3,D_4$ of Swan one | $1$ |
| $D$ of rank two and Swan one | $U^{-2}(-1)^{a(1+b)}$ |
| $B_*$ or centered $P$ of rank four and Swan two | $(-1)^a$ |
| Each $B_j$ of rank four and Swan two | $U^{-2}(-1)^{ab}$ |

The orthogonal normalization $P_0$ instead has quotient $-(-1)^a$. Its determinant at the prime is $-1$, so centering contributes $c^{20}=(c^4)^5=-1$. The analogous tame correction for an arbitrary tame test is $\det Y(t^5)$. These cases exhaust $w<5r/8$ by integrality and the lower counts.

### 3.2. Deeper tests

For $y=3/4$ put $R_Y=0$ for inertially self-dual $Y$, and one otherwise. For $y=1$ take the sum of inverse leading digits over the algebraic residue field with multiplicities. It lies in $\mathbf F_2$. See [S5-unit §9](S5-unit.md) for the arithmetic interpretation. The matrix computation of [S5-deep §§2–4](S5-deep.md) gives

| Level | $W_{\rm pair}/W(Y)^8$ | Arithmetic argument |
|---|---|---|
| $2/3$ | $U^{-1}v^{b-1}(-1)^{b(1+a)}$ for $B(v)$ | [Induced families](S5-arith.md) and [primitive towers](S5-Hc.md) |
| $3/4$ | $(-1)^{a+(a+b)R_Y}$ | [Octic, four-line](S5-octic.md), [octic, projective](S5-projective.md), [quartic inductions](S5-Q4.md) and [towers §4](S5-Hc.md) |
| $1$ | $(-1)^{(a+b)R_Y}$ | [All cases in both characteristics](S5-unit.md) |
| $>1$ | $1$ | [Endpoint and strict comparison §5](S5-Hc.md) |

Indeed at $3/4$ the alternatives of [S5-Q4 §1](S5-Q4.md) are exhaustive. The four-line result for $M,N$ is $(-1)^b$, while the projective result is $(-1)^a$. The quartic inductions give $(-1)^{R_Y}$ and the primitive towers give one, as required. At the first possible level above one, namely $5/4$, a strict half-level argument on the original field would fail at equality. The Brauer induction in S5-Hc §5 makes it strict over the inducing fields. Thus the last row includes this endpoint.

### 3.3. Joining the two characteristics

For $y<1$ the completed Weil inputs and products have breaks below one. I use [Dyadic §4](Dyadic.md) with the same uniformizer and residue character. This preserves all the factors just compared. In particular the ordered cubic labels are unambiguous. The tame cubic permutation constant transfers, and the line root in either characteristic at argument $w^{-2}$ is $(1+v^{-1})/\sqrt2$ by [S5-unit §4](S5-unit.md). The two resulting determinant-one cubic representatives have distinct cubes of their standard roots. A change between centered lifts multiplies the standard value by a cube root of unity, so transfer cannot exchange the two families.

For the other lower labels the rank and Swan-one families are unique up to unramified twist. At level $1/2$ the torsion number singles out $P$, and the restriction to wild inertia over the unramified quadratic distinguishes $B_*$ by the Frobenius-fixed quadratic class. The other three labels have the same answer. Inertial self-duality at $3/4$ is preserved by the equivalence. On the split side the calculation is made directly over $F$.

At $y=1$ I make no length-one transfer of the test. The proof in S5-unit identifies the actual mixed-characteristic octics by their cubic invariants, the primitive rows by their projective action, and the quartic inductions by the transferred block system and the quartic prime equation. It treats the scalar digit and the residual representation separately. For $y>1$ the proof applies directly to all centered inputs.

## 4. Consequences and limits

The tables agree for every test in the asserted range for the chosen additive character. The usual change of additive character now gives the other normalizations by equality of the determinants. The comparison for all such tests and the center gives uniqueness by the local converse theorem used in [Reconstruction](Reconstruction.md). Moving a character twist to the lower argument therefore extends the assignment consistently to all character twists of these rows, using the lower maps. Duality follows by the functional equation. These deductions use the comparison of all factors, beyond the finite separation result.

Together with [Binary-four](Binary-four.md) this extends the proposed rank-eight comparison to Swan at most five. Combining also with [Through-seven](Through-seven.md) gives the finite statement $C_F(8,5)$ of [Swan-bound](Swan-bound.md). The new rank-eight layer by itself needs only the lower ranks one through four. The conclusion is conditional on the mathematics of the cited inputs and the new local calculations. I have not verified all the preprints independently.

For the next layer [Geometry-route (1)–(2)](Geometry-route.md) gives $32-4=28$ families of torsion one and $(9\cdot16-4)/2=70$ of torsion two at Swan six. The level is then $3/4$, equal to the quartic tests. This brings back possible cancellation of the last wild character and loss of the unequal-level conductor formula. The new three-test argument does not settle that case.

The unrestricted local target still calls for matching at unbounded prime-power ranks and depths over the extension fields in [R, Theorem B](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=7). Even the binary rank-eight all-depth input is unfinished. The separate [Paper XI packet requirements](Packet.md) are unchanged.
