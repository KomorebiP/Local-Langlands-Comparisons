# Six fixed tests or three adaptive tests for 504 centered classes

30 December 2026 · Finite reconstruction for review

Assume the input is in rank eight at Swan six with binary residue field, and is centered, so its determinant or center has value one at the fixed prime $t$. The input may be on either side of the proposed comparison in [START-TORSION](START-TORSION.md). I do not assume its number of unramified self-twists or any pair conductors are known. An individual test is a single irreducible of rank one through four. Its answer consists of the pair conductor and root at $1/2$, with additive conductor ideal $\mathfrak p_F$. The Euler factors are one. I count the standard factor as one test, against the trivial line.

**Claim conditional on the comparison tables.** The smallest size of a fixed list separating all classes is six, with minimum total rank eighteen. If the choice of successive tests can depend on the previous answers, the minimum worst-case number is three. Both statements are about identifying a member of this finite collection. A separating list does not by itself prove agreement at the other tests.

## 1. Direct reconstruction

Use $\zeta=\exp(2\pi\mathrm i/192)$. Each class is a row of [the centered table](swan-six-centered.csv). The phase columns record exponents on $\zeta$. Use the usual quartic tests $R_0,R_1,C_+,C_-$ of [S6r-five §1](S6r-five.md). Let $H$ denote the unique character of break one with $H(t)=1$. Then $W(H)^8=1$ by duality since $H$ is quadratic. The six tests are the standard factor, these four quartics and $H$.

Here is the adaptive rule, requiring no advance knowledge of the torsion number.

1. Read the standard root $W=\zeta^w$. Keep just the rows with this value.
2. If $16$ divides $w$, use $C_+$. Otherwise use $R_0$. Keep the rows having the observed pair Swan and pair root at this test. If there is only one, return it.
3. For the remaining candidates find the first test in the order $H,R_0,R_1,C_+,C_-$ whose answers are all different on those candidates. Use this test and read the unique row with the resulting answer.

The [verification](s6r_checks.py) runs this algorithm on the 504 rows and checks the returned row in every column. It stops at step two for 172 classes and at step three for 332. The numbers using each sequence after the standard test are

| First quartic | Stop | $H$ | $R_0$ | $R_1$ | $C_+$ | $C_-$ |
|---|---:|---:|---:|---:|---:|---:|
| $R_0$ | 128 | 72 | 0 | 32 | 68 | 52 |
| $C_+$ | 44 | 48 | 48 | 12 | 0 | 0 |

For example the following calls to [the decoder](s6r_decode.py) begin with $W=1$. The answers after the first argument are successive pairs consisting of the pair Swan and the raw root exponent on $\zeta$. For a test of rank $m$ subtract $8m$ from its ordinary pair conductor to get the pair Swan.

~~~text
python -B s6r_decode.py 0
python -B s6r_decode.py 0 22 24
python -B s6r_decode.py 0 22 24 19 96
~~~

The first call leaves 30 possibilities and requests $C_+$. Its answer $(22,24)$ leaves four and requests $R_0$. The answer $(19,96)$ gives the family **R0.D**, standard root one, pivot root $-1$. The same family has another centered lift with the same standard root and pivot root $+1$. The last test detects this distinction. The input roots are computed externally to the lookup. The decoder assumes the stated stratum and the test conventions.

## 2. Why these counts are sharp

Consider all answers possible for an individual test, modulo factors independent of the centered class. Every unramified shift of a test gives a known multiplier determined by the pair conductor, which is included in its answer. The [unequal-level formulas](S6p-assembly.md) and [equal-level table](swan-six-comparison.csv) imply that a single test can distinguish at most what one of the following twenty columns distinguishes.

* Four quartic columns each record the ordered pair of Swan and raw phase.
* Four columns are $W^m$ for $m=1,2,3,4$.
* Two are $W^2(-1)^\alpha,W^4(-1)^\alpha$. Two more are $W^3 q_i,W^3 q_{-i}$ for the two cubic labels.
* Eight are $U_1^r(-1)^{Bf+C(p+r)}$ for binary $r,f,p$. These include even the triples that might not be realized by any allowed upper test.

Indeed the unequal-level conductors are constant for a fixed test. The test determinant and its own standard root in the earlier formulas are fixed as well, and all equal-level tests are covered by the four quartics and their shifts. I use the enlarged set of columns only to obtain upper bounds on the possible number of distinct answers. For attainment let $Q_-$ be the cubic of Swan two labeled $-i$ in [S6p-lower-matrix §1](S6p-lower-matrix.md).

| Fixed budget | Largest number of distinct answers | An attaining list |
|---:|---:|---|
| 1 | 133 | $C_+$ |
| 2 | 324 | $C_+,Q_-$ |
| 3 | 448 | $R_0,C_+,W$ |
| 4 | 484 | $R_0,C_+,W,H$ |
| 5 | 500 | $R_0,R_1,C_+,W,H$ |
| 6 | 504 | $R_0,R_1,C_+,C_-,W,H$ |

Here $W$ denotes the test by the trivial line. To verify the first five maxima, for each subset of the indicated size in the twenty columns count distinct projected rows. The driver takes the maximum and checks the indicated attaining lists separately. For the sixth row the upper bound is the number of classes. The minimum total rank follows because **each of the four equal-level families is necessary** for a fixed list. Indeed each index-one family has exactly one odd pair Swan among the four, at its nearest test. Twisting by the unramified sign preserves its standard root and every unequal-level answer, since all those Swan exponents are even. Among the quartics only its nearest test sees the change. All four nearest choices occur. Thus at least four rank-four tests and two further tests are needed, with total rank at least eighteen.

Finally the lower bound for two adaptive tests requires a separate check. For every first column among the twenty, group the rows by its value. In at least one group every one of the twenty candidate second columns has a repeated value. The driver tests these quantifiers in this order. A less informative first test also leaves that group together, and no single allowed test can finish. This proves the adaptive lower bound.
