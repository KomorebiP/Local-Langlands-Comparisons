# The twenty-eight torsion-one rows by quadratic integrals

We complete the arithmetic evaluations left in [the Swan-six reduction](Six.md), using its Fourier determinant formula (11), contact formula (10), and the prescribed quadratic correspondence over $K=\mathbf F_2((u))$. We use arithmetic in characteristic two only after transferring the original level-$3/4$ rows at length one. Nothing here requires transfer of a slope-three row. We keep the ordinary pairing and the constant-coefficient additive sign.

**Proposition.** On the arithmetic side the 28 rank-eight Swan-six inertial families with trivial unramified stabilizer have exactly the simultaneous normalized records of the 28 torsion-one entries of the two archived tables. There is a direct assignment to these records by a quadratic simple type, without identifying an octic field for any row. The assertion concerns the numerical values on the Weil side. The realization of their split partners is a separate implication.

## The quadratic models

By local Fourier equivalence the task is to produce the irreducible rank-two parameters $V$ of Swan six with trivial unramified stabilizer. We use the inverse of the local quadratic correspondence on the following explicit supercuspidals. This is a lower-rank input. In particular it preserves all character twists by local converse for rank two and the character comparisons.

Write $e_{i+2}=u e_i$ and use the complete chain, with ideals $\mathfrak P^m$ of shift at least $m$, and $U^m=1+\mathfrak P^m$. Choose
$$
 \pi=\begin{pmatrix}0&uB\\1&uA\end{pmatrix},
 \qquad \beta=\pi^{-r},\qquad m=(r+1)/2,\quad L=K(\pi).
$$
In the next table $f$ is an exponent modulo 48. The choices in a row are independent.

| $r$ | $A$ | $B$ | $f$ | Number including extensions |
|---|---|---|---|---|
| 1 | $u^3$ | $1$ | $0,12,24,36$ | 4 |
| 3 | $u^3,1$ | $1$ | $0,12$ | 8 |
| 5 | $u^3,1$ | $1,1+u$ | $0$ | 16 |

The polynomial $Z^2+uAZ+uB$ is separable Eisenstein. The chain is the field chain and the odd valuation of $\beta$ gives a minimal stratum. By the odd-index type construction of [Bushnell, §§4 and 9](https://maths.dur.ac.uk/events/Meetings/LMS/2011/GRAF11/papers/bushnell.pdf) we compactly induce from $J=L^\times U^m$. Write $\Lambda$ for its inducing character. On $U^m$ it reads
$$
          \Lambda(1+X)=(-1)^{[u^0]\operatorname{tr}(\beta X)}.
$$
In fact multiplication is additive at this cut since $2m-r=1$. Conjugation by $L^\times$ fixes it. The quotient of field units by the $m$th principal group is cyclic on $j=1+\pi$ of order $n=2^{m-1}$ for $m=1,2,3$. Choose every $n$th root $\Lambda(j)$ of the prescribed $\Lambda(j^n)$. These are exactly the extensions on units. Choose $\Lambda(\pi)^2=\Lambda(B+A\pi)$, which centers the prime value since $\pi^2=u(B+A\pi)$. The two choices differ by the unramified sign.

Denote by $\chi(a,b)$ the line of prime value one whose values on $1+u,1+u^3$ are $\zeta_{48}^a,(-1)^b$ and which is trivial on fourth units. We require $12\mid a$. Take $V$ to be the parameter of the compact induction twisted by $\chi(f,1)$. The twist has slope three, above the initial $r/2$. Thus $V$ is irreducible of Swan six, with determinant one on $u$. The stabilizer is trivial since before twisting the odd standard exponent and the central character of degree two exclude any self-twist. Distinctness will follow from the computed records.

## A finite Godement–Jacquet sum

Let $\chi=\chi(a,b)$ be the total character twist, including $\chi(f,1)$ when used for $V$. Put $k=\max(r,2\operatorname{Sw}\chi)$. These two arguments cannot agree. The ordinary degree-two standard conductor after twisting is $2+k$ by the unequal-break rule in the quadratic correspondence.

Choose a unit vector on the inducing coset. Its coefficient is $\Lambda\cdot(\chi\circ\det)$ on $J$ and zero outside. Use as test function the indicator of $U^7$. On this group the coefficient is one. The trace dual of $\mathfrak P^7$ is $\mathfrak P^{-6}$ and the Fourier transform is the additive trace sign on that ideal times a positive volume. Intersecting with $J$ at determinant valuation $-k$ leaves exactly $\pi^{-k}J^0$, where $J^0=O_L^\times U^m$. Indeed the valuation of the determinant of $\pi$ is one, and its chain shift is one. The functional equation has a single monomial since the direct integral is constant and the standard Euler factors are trivial. Its central phase is the phase of the following sum.

$$
 \Lambda(\pi)^k
 \sum_{e=0}^{n-1}\sum_{X\in\mathfrak P^m/\mathfrak P^7}
 \Lambda(j)^{-e}\chi\!\left(\det(\pi^{-k}j^e(1+X))\right)^{-1}
 (-1)^{[u^0]\operatorname{tr}(\pi^{-k}j^e(1+X)+\beta X)} .
$$

The cosets have equal measure, and changing a representative has no effect since $7-k\ge1$ and $\det U^7\subset 1+u^4 O_K$. The $X$ sum uses two binary entries per grade from $m$ through six. The series for inverses in this calculation need only coefficient $k\le6$ after multiplying $\pi^{-k}$ by $u^k$. The checker keeps sixteen digits and uses the integral adjugate divided by $B$. For $\chi$ only the first three digits of the unit determinant are needed. In particular for a determinant unit $1+xu+yu^2+zu^3$ its exponent is $a(x+2y)+24b(z+xy)$ modulo 48 with the last bit read modulo two. All sums after removing the prime phase are computed in $\mathbf Z[\zeta_8]$. The checker verifies the support and magnitudes required for the argument of each nonzero sum.

## Recovering the rows

We use $W(V)$ for $W(X)^4$ by (10) of [Six](Six.md). The break-one measurement is $(\det V)(1+u)^{-1}$. The quadratic and two cubic measurements are $W(V\chi(h,0))/W(V)$ with $h=24,36,12$ respectively, by (3) there. For the four quartics the pairs $(h,y)$ of first-unit exponent of the transformed line and standard exponent of the original probe are
$$
                    (24,0),\quad(0,0),\quad(12,-3),\quad(36,3).
$$
These are the labels computed in [Six](Six.md) from the common lower maps. Write $k=\operatorname{Sw}(V\chi(h,1))$, $d=6-k$ and
$$
                 G=W(V\chi(h,1))(-\zeta_{48}^y)^d.
$$
Then the pair Swan is $18+k$ and the actual phase is $G\zeta^d$ with one common $\zeta^2=W(X)$. When $k$ is even, division by $W(X)^{d/2}$ leaves $G$. For the first odd $k$ use the square divided by $W(X)^d$. In the $k=1$ case the archive divides by $W(X)$ instead of $W(X)^5$, so we multiply $G^2$ by $W(V)$. Every subsequent odd occurrence in the same row has the same $k$ and we divide by the first odd phase. These rules leave no sign choice in the comparison. The two signs of $\zeta$ simply interchange the two centered lifts at the same $W(X)$.

The program [quadratic.py](six/quadratic.py) constructs all the above records before consulting either archived table. It checks 28 distinct signatures with all 112 normalized contact expressions. The match includes the unequal-level data, with one simultaneous labeling for every test. The three counts by minimum $k$ are $4,8,16$. Distinct signatures imply distinct inertial classes by the shift laws. Together with the two induced calculations in [Six](Six.md) this reaches $28+22+48=98$ families. For an independent count of the torsion-one classes, twisting a slope-three rank-two row with the scalar last digit by the corresponding binary line strips the digit. A remaining integral positive slope can be stripped again in the same way since the wild restriction is irreducible, its last character is invariant and the binary last-group bound of [Six](Six.md) applies. A tame row of rank two has torsion two. The resulting odd Swan is $1,3$ or $5$. At each odd Swan $r$ the coprime count is $2^{r-1}$, and the possible higher scalar digits strictly below three contribute $4,2,1$ choices respectively. Only the digit at a given integer slope is fixed in a stripping step, with one fixed realizing character for it. This recovers exactly $4+8+16$.

The tables are used here as finite targets. Their entries on the split side must still be justified on actual split representations. The finite computation alone does not supply that implication.
