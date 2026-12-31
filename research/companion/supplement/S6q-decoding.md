# Identifying a centered class with at most two pair tests

30 December 2026 · Finite consequence of the proposed comparison

I assume membership in the **torsion-two** stratum of rank eight and Swan six over a field with two residue elements. There are 70 families, each with four centered classes. I give a short way to recognize an entry from its standard root and at most two additional local factors. The underlying representation-theoretic inputs are those of [START-EQUAL](START-EQUAL.md). The separation statements below are finite calculations on the resulting table.

## 1. Data and normalization

An individual test is one irreducible of rank at most four. Its answer consists of the pair Swan and the pair root at the center, with additive conductor ideal $\mathfrak p_F$. Subtract $8m$ from the ordinary conductor for test rank $m$. I fix the following four tests.

* $D$ is the symplectic binary quadratic of Swan one.
* $H$ is the line of break one with $H(t)=1$. It is quadratic because the binary principal-unit quotient through the first digit has order two.
* $R_0,C_+$ are the symplectic tower and centered monomial of [S6q-matrix](S6q-matrix.md). In particular the latter uses the shift $\exp(-2\pi\mathrm i/16)$.

Write $\zeta_n=\exp(2\pi\mathrm i/n)$ and $W=\zeta_{96}^w$ for the standard root of the centered large entry. The exponent exists since $W^4=I$ is a 24th root. For each family the four lifts have exponents $i+24j$, $0\le j<4$, where $i$ is the integer in the column **I_24** of [the unequal-level table](swan-six-unequal.csv). There is a unique lift for each value by [S6-standard](S6-standard.md).

Write $P$ for the raw pair root. For $D$ the table gives $P/W^2=(-1)^\alpha$ and the pair Swan is twelve. For $H$ the pair Swan is eight and the column **line_24** gives $P$ itself, since $W(H)^8=1$ by duality. For either quartic take the Swan $s$ and exponent $x$ from [the equal-level table](swan-six-equal.csv). The raw root is
$$
 P=\zeta_{96}^{4x+kw},\qquad k=(24-s)/2 .
$$
This is simply the inverse of the normalization in [S6p-assembly §3](S6p-assembly.md). Thus $w$ and either table determine exactly the same finite dictionary of test answers.

## 2. Rule

The first choice depends only on the standard root. At every step discard entries inconsistent with the observation. Stop as soon as one remains.

| Condition | First test | Second test if needed |
|---|---|---|
| $w\equiv 2\pmod 4$ | $D$ | $H$ if $P/W^2=-1$, otherwise $R_0$ |
| All other $w$ in the table | $C_+$ | $H$ if the pair Swan is 24, otherwise $R_0$ |

For the four lifted copies of each family the answer counts are as follows.

| Tests actually used | Centered classes |
|---|---:|
| $D,H$ | 96 |
| $D,R_0$ | 48 |
| $C_+$ only | 64 |
| $C_+,H$ | 48 |
| $C_+,R_0$ | 24 |

The [driver](s6q_checks.py) enumerates all 280 classes, reads their answers from one dictionary and looks them up in the other in both directions. This establishes the rule by exhaustion of the table. The [lookup](s6q_decode.py) accepts $w$ followed by successive pairs of integers giving the pair Swan and **raw** root exponent modulo 96. For example, start with $W=1$.

~~~text
python -B s6q_decode.py 0
python -B s6q_decode.py 0 22 36
python -B s6q_decode.py 0 22 36 20 32
~~~

The first call requests $C_+$ from 18 candidates. The answer $(22,36)$ leaves four and requests $R_0$. The answer $(20,32)$ gives **R.1.2.2** at $W=1$. In the notation of [S6q-towers](S6q-towers.md) this is the tower $r=1,e=\omega$ with $\tau(\omega)=\zeta_3^2$. Its quartic interior digits are $c=1,a=0,\ell(x)=\Psi(\omega x)$. The remaining ambiguity of the centered extension is removed by $W=1$. The lookup assumes the promised input stratum. In particular it provides no test for membership in it, and the numerical answers themselves must be supplied or calculated from a representation.

## 3. Fixed tests and lower bounds

For the lower bounds I even grant all four quartic pair conductors in advance. At fixed $W$ these conductors determine how to normalize the raw answers. Other choices of unramified translates of the tests multiply the answers by known powers determined by these conductors or by the known unequal levels. The Euler factors are one. The information at any one test is therefore bounded by a single column of the following list.

* The four normalized quartic columns.
* The three lower columns $\alpha,q_i,q_{-i}$.
* The eight upper columns $U_1^r(-1)^{Bf+C(p+r)}$ with $r,f,p$ running over bits. This permits even triples that might never occur.

The completeness of this list follows from [S6p-assembly §§1–2](S6p-assembly.md). For each subset of at most four of the fifteen columns count the distinct tuples formed by adjoining the chosen entries to $I$ and the four conductors. This gives the maximum number of families separated for a fixed test budget. Since each initial block is copied at the four possible $W$ values, the computation on families applies separately to lift identification.

| Number of fixed tests | Maximum groups out of 70 | Attaining list |
|---:|---:|---|
| 0 | 17 | Empty |
| 1 | 44 | $C_+$ |
| 2 | 59 | $C_+,H$ |
| 3 | 67 | $R_0,C_+,H$ |
| 4 | 70 | $R_0,C_+,H,D$ |

The four fixed tests thus suffice even without the advance conductors, by §2. Three fixed tests fail even with the extra information. The lower bound for one adaptive test follows by grouping first on $I$ and the four conductors and checking within each group whether any one column is injective. At least one group admits no such column. Thus the worst-case adaptive minimum is two additional tests. The distinction concerns fixed tests chosen uniformly across the stratum versus choices allowed to depend on $W$ and the answers so far.

I also get a lower bound on the sum of ranks of a separating fixed list. All unequal tests together with both $R$ tests leave 68 groups, as do all unequal tests with both $C$ tests. Thus at least one test from each quartic group is necessary. The four quartics alone leave 64 groups. The six collisions are exactly the pairs of leading tower label $r=\omega$ with $e$ and $e+1$, at the same residue choice. This can also be seen from the trace in [S6q-mixed (2)](S6q-mixed.md). Since one needs at least four tests and all rank-one tests contribute at most one distinct column, the total rank is at least $4+4+1+2=11$. The four tests of §1 attain it.

These statements concern identification. A short separating list alone would not prove that the partners match every other factor. That part uses the separate identities of START-EQUAL.
