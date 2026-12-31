# Rank eight at Swan six, conductors and the standard factor

30 December 2026 · Research draft for independent review

[Full comparison proposed through Swan five](START-FIVE.md) · [Three tests at Swan five](S5-separation.md) · [Swan-six table](swan-six-conductors.csv)

I work over a local field with exactly two residue elements, including $\mathbf Q_2$ and $\mathbf F_2((t))$. At Swan five the proposed comparison includes every pair factor with tests of ranks one through four. At Swan six I obtain a simultaneous match of **the standard factor and all pair conductors** in this test range, on 98 families and 504 centered classes. The remaining problem is to match the other epsilon values with the same assignment. I have not obtained $C_F(8,6)$.

## The first equal-level obstruction

Rank eight at Swan six has level $3/4$, just like rank four at Swan three. For irreducible tests of ranks one through four at different levels, the pair Swan conductor is $\max(6r,8w)$ at test rank $r$ and Swan $w$. At equal level it is bounded above by 24. **Fifty families drop strictly below 24 against all four tests** and 48 stay at 24 against all four. I find the same 15 ordered vectors on both sides.

Here are the seven shapes, displayed in increasing order within each row. The [CSV](swan-six-conductors.csv) keeps the order of the four actual tests. Add 32 for the corresponding ordinary conductors.

| Number of unramified self-twists | Pair Swans in increasing order | Families | Centered entries |
|---:|---|---:|---:|
| 1 | 19, 20, 22, 22 | 4 | 32 |
| 1 | 21, 21, 22, 22 | 8 | 64 |
| 1 | 23, 23, 23, 23 | 16 | 128 |
| 2 | 18, 20, 22, 22 | 4 | 16 |
| 2 | 20, 20, 22, 22 | 6 | 24 |
| 2 | 22, 22, 22, 22 | 12 | 48 |
| 2 | 24, 24, 24, 24 | 48 | 192 |

## How the comparison works

* [Tame twists and the last wild character](S6-top.md) gives a more general arithmetic argument. At any common positive level in residue characteristic two, for powers of two in dimension with scalar action on the last group, the ratios of roots under tame twists over the given field detect equality of the two last characters. One may separate the inertia constituents first over an unramified extension. This identifies whether the conductor drops. It does not give its exact new value.
* [Torsion one](S6-wild.md) constructs the 28 arithmetic families using two quartic towers tensored with a quadratic, six quartic inductions and twenty octic inductions. [Torsion two](S6-two.md) constructs the other 70 from quartics over the field with four residue elements.
* [The split calculation](S6-top-matrix.md) derives the conductor table by distances of simple characters and an independent count on a finite quotient of the chain order. [Explicit models](S6-models.md) give a second count and the parameters used for the standard factors.
* [The torsion-one standard calculation](S6-one-standard.md) and [the torsion-two standard calculation](S6-standard.md) compare the fourth powers of centered standard values **within each ordered conductor vector**. The latter uses [the arithmetic sum in S6-two §7](S6-two.md). The calculations include the weak group at the half cut in torsion one and restriction of the simple character to an unramified centralizer in torsion two.

To see that the ordering is consistent, use the lower correspondence of [Binary-five §1](Binary-five.md). It respects duality. The two inertially self-dual quartics $R_0,R_1$ lie in the first matrix group, and $C_+,C_-$ in the second. The test label on the matrix distance side is the **dual** of the ordinary test, so the latter two labels are exchanged when naming a nearest class. For each of the two groups the singleton minima occur once per test, and the other vectors are constant within that group. The standard invariants for the singleton minima are also constant within each group. Thus either order of the two labels inside each group yields the same comparison.

Write $W$ for the standard epsilon value at $1/2$ with additive conductor ideal $\mathfrak p$. The center is unramified. Center by prescribing value one at $t$. A change by $\nu_z(t)=z$, $z^8=1$, acts on $W$ by $z^6$. The four fourth roots of $I=W^4$ all occur, once each for torsion two and twice each for torsion one. Therefore a bijection respecting the conductor vectors, torsion and $I$ can be extended to a bijection preserving $W$, then equivariantly over the unramified twists. The standard Euler factor is one. This proves the claimed standard and conductor result, relative to the inputs and calculations above.

## What remains

The ordered vector together with $I$ leaves **32 groups**. Eight consist of one family, ten of two, two of three, four of four and eight of six. These sizes count families before choosing a centered lift. Standard matching in torsion one leaves a sign even within a single family. Each such row has an odd quartic pair exponent that can see this sign. Matching the starting value at that test is an additional condition.

The next calculation should compare the actual pair roots on these groups, including the effect of residue twists and the common summands in equal-level pairs. In particular there are two arithmetic families per value of $I$ among the sixteen rows with all four exponents 23. Their distinct line choices at $1+u^3$ are a direct target. A separating test must still be followed by verification of the other pair identities. For the unrestricted program the unbounded ranks, depths and extension fields in [Ueda R, Theorem B](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=7) remain outstanding.

## Reading the data

There is one row per arithmetic family. The proof gives multiplicities on the split side, with freedom remaining within the groups just described. The last column is the exponent of $\exp(2\pi i/24)$ in $I$, so the four standard values have exponents $I_{\rm col}+24j$ on the 96th root of unity, $0\le j<4$.

* Torsion-one labels use [S6-wild](S6-wild.md). The two letters after L distinguish the precise rank-two input, with I and J indexed as in [START-FIVE](START-FIVE.md). L1.$i.j$ and L3.$i$ use the octic line digits of [S6-one-standard §1](S6-one-standard.md).
* For torsion two use [S6-two](S6-two.md). The integers $0,1,2,3$ represent $0,1,c,c^2$ of $\mathbf F_4$ with $c^2+c=1$. R.$r.e.m$ denotes the tower with coefficients $r,e$ and twist $\tau(c)=\exp(2\pi i m/3)$. K.$j.h.p.l.m$ denotes a monomial with field index $j$, last coefficient $h$, values $i^p,i^l$ on $1+u_j,1+c u_j$ and the same twist convention. The script takes the smaller tuple in each squaring orbit. The fixed pullbacks of $C_+,C_-$ have $(p,l)=(2,3),(2,1)$ since the unramified norm of $1+c u_1$ is $1+u_1+u_1^2$.

## Reproduction and evidence

Run these commands in the extracted directory with Python 3.12 and its standard library.

~~~text
python -B s6_checks.py
python -B s6_checks.py --csv
python -B s5_checks.py
~~~

The [checks](s6_checks.py), [operator and line sums](s6_standard.py), contract (earlier working file), manifest (earlier working file) and [output](s6-audit/stdout.txt) document the finite part. The first command checks the supplied index, and the second regenerates it. The checks compare two enumerations under the stated formulas. They do not prove the character transfer, local functional identities or all ramification assertions. I used separate AI calculations and review passes. The principal further checks are the mixed-characteristic transfer of the final parameters, the weak-group operator and restriction arguments in the standard calculations, and the critical-index count. I have not independently verified every imported theorem or obtained outside refereeing.

The complete prior archive is retained as 127 byte-identical members. Its SHA-256 digest is 59b98adc1793d047d0653f21ff543cbc07d8e231b4b45fbbd2f03ea72d2ad4ea. SWAN6-SHA256SUMS.txt covers every other member of the new archive.
