# The 29 remaining direct comparisons in rank four

Research argument for review · 30 December 2026

I return to [the 57-entry table](Fifty-seven.md). I use the local rank-two theorem, the arithmetic arguments there and in [R4-arithmetic](R4-arithmetic.md), and the local integral calculations of R as in [Separated](Separated.md). Here is a second proof of the 29 entries previously obtained using Q, without invoking a rank-four correspondence. The earlier proof and its CSV remain unchanged.

## 1. The scalar in torsion one

The matrix proof of [Eight-matrix](Eight-matrix.md) works verbatim with $n=4,m=2$. The index-two stratum still has its index-one predecessor step. The two even/odd products remain central, and the two odd generators implement the same flip with opposite signs. The odd-weight basis consists of $10,01$, the operator $T$ is a real orthogonal two-by-two matrix, $B^2=-I$ and $T^2=-B$. The grade-one carries, of degree at least five, still drop out. Thus a self-dual lift has unramified quadratic center and standard root $-1$. Orient it by the Swan-one $D$ of rank two just as in that proof. If $z^4=-1$, its normalized twist has
$$
 g=W(P\times D)=z^3,\qquad W(P)=-z^2=g^2 .
$$
These are precisely the first two required values of [the tensor-induction calculation](R4-arithmetic.md). Every fourth root of $-1$ occurs once as $g$. The tame rank-two test $T$ with trivial center gives $W(P)^2=-1$ by the scalar-class replacement of [R 18.18–19](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=125). This proves the standard, detecting and tame comparisons for the same representative.

## 2. The endpoint at integral test level

Let $\pi$ be any of $P,B_*,B_i$, and $\tau$ have rank one or two and level $y=1$. I use the notation $b,A,D,a_j,d_i$ of [Separated §§2–4](Separated.md), with $b=1/2$. Here $D$ denotes the companion for the dual test. I get
$$
 W(\pi\times\tau)=W(\tau)^4\,\psi(-a_2\operatorname{tr}(D^{-1})).
 \tag{1}
$$
Here is the full change in that argument at this endpoint.

* The comparison on the terminal weak group is unchanged. For $1\le j\le4$ one has $j-1/2>\lfloor j/2\rfloor$. The strict character on the first side is available even for the nonminimal index-two row, by projection to the scalar cut $b$.
* In the forward value only $i=1$ can have $\lceil iy\rceil-ib=b$. Its phase is $\psi(-(d_1/d_0)\operatorname{tr}(A^2))=1$, because $\operatorname{tr}(A^2)=a_1^2-2a_2$ is integral and $d_1/d_0$ has positive valuation. The reverse additive factor from the graph is unchanged by the first inequality.
* In the reverse translation the $j=1$ contribution still cancels the subleading frame factor. Among $j\ge2$ equality $(j-1)y=\lfloor jb\rfloor$ occurs only for $j=2$. Its contribution is (1), since it is a residue sign. All quadratic terms of the translation have shift at least two before multiplication by $D$, so they give no further phase.

The first residue $\overline{ta_2}$ is one exactly for $B_i$. The leading polynomials are $(Z^2+1)^2$ for $P,B_*$ and $(Z^2+c)(Z^2+c^2)$ for $B_i$ in the graded convention of [Separated §5](Separated.md). The second residue $\overline{\operatorname{tr}(D^{-1})/t}$ is one for a character, and in rank two it is one precisely for $S_j$. Indeed the leading matrix of $tD$ has the two distinct nonidentity cubic roots as eigenvalues for $S_j$ by [R4-level-one §1](R4-level-one.md). For $T\chi,D\chi$ both leading eigenvalues are one by scalar twisting a row of strictly lower level. Dualization negates the symbols and has no effect in the residue field.

It follows that $P\chi$ has standard root $W(\chi)^4=1$. Against all five new rank-two tests $P$ and $B_*$ give the fourth power of the test root. The $B_i$ change just the three signs at $S_j$. This gives the remaining one character test and $5\cdot5=25$ rank-two comparisons, in exact agreement with [Fifty-seven §§2–3](Fifty-seven.md). The arithmetic comparison here uses the entire torsion-one row of R4-arithmetic, including its wild line tests. The input on the distinct $S_j$ is the same rank-two matching as in R4-level-one. In total the additional comparisons number $3+1+25=29$.

## 3. Larger test depths

For $y>1$ the strict proof of [Separated](Separated.md) applies unchanged with $m=2$. Indeed the forward minimum is strictly greater than $1/2$, and $(j-1)y>\lfloor j/2\rfloor$ for every $j\ge2$. The arithmetic answer is $W(\tau)^4$ by strict Deligne–Henniart for the corresponding test. At rank two and Swan one or zero the required values are in the old table. At rank one all torsion-two character tests were already supplied by [Standard](Standard.md), including the nontrivial sign at level one. The old large entries are covered by [Deep-test](Deep-test.md) for positive-depth tests beyond the table. This gives a local check on the shallow quartic assignment against arbitrary lower tests for which the rank-two correspondence is supplied. It gives no unrestricted correspondence for quartic rows of higher Swan.
