# A local construction at Swan three and a test that distinguishes two assignments

Research update · 30 December 2026

[Read the main argument](Binary-three.md) · [Open the 32 rank-eight entries](swan-three.csv) · [Previous checkpoint](START-EIGHT.md)

I extend the binary prime-power comparison from Swan bound two to **Swan bound three**. Binary means the residue field has exactly two elements, as for $\mathbf Q_2$ or $\mathbf F_2((t))$. In this update the representations are complex irreducible Weil representations and supercuspidals. The ordinary complex correspondence is established. My target is a construction from local data, including recovery of the scalar on the matrix type.

## What this gives

| Range | Proposed result |
|---|---|
| Rank eight at Swan three | All four arithmetic orbits, their four matrix partners and every one of the 32 normalized lifts. The test ranks one through four may have arbitrary Swan conductor. |
| Ranks through eight | The half-rank comparison at Swan bound three, using the [earlier extension](Through-seven.md) below rank eight. |
| All powers of two | The finite comparison of [Prime-power test](Prime-power-test.md) at Swan bound three, for every rank bound simultaneously. Character twists of these rows can also be compared with each other. |

These are proposed deductions from local results. I rely on the local rank-two input, [Ueda's quartic theorem](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=5), his [split integral calculations](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=40), the local counts and the other references in the proofs. The previous [Four revisited](Four-revisited.md) treats quartic rows through Swan two without his quartic theorem. This update uses the theorem for deeper quartic inputs.

## The decisive rank-three test

At rank eight every new row has standard conductor eleven. The standard root $W$ selects a lift inside an inertial class because the shift exponent three is coprime to eight. But two different classes can have exactly the same set of standard roots. Let $D_3$ be the normalized cubic Swan-one test with root one. The ratio
$$
 g=\frac{W(V\times D_3)}{W(V)^3}
$$
is independent of the unramified lift. On the four orbits it is $-1,1,\mathrm i,-\mathrm i$ respectively. Thus $g$ selects the orbit and $W$ selects the lift.

The two real choices can be interchanged while keeping $W$ fixed. Every smaller power-of-two test still passes. Even the comparisons with the larger power-of-two entries in this third layer remain valid. The cubic test then fails. This is the [counterexample in §4](Binary-three.md). It shows why a bounded assignment cannot be presumed canonical. At higher powers the two self-dual choices are left explicitly interchangeable. I have not determined the correct choice there for the unrestricted correspondence.

## Proof map

* [Arithmetic fields and cubic tests](S3-fields.md) constructs the four inputs. Two use symplectic representations. The other two use induction of order-four characters from the field $u^8=t(1+u)$ in equal characteristic.
* [The matrix calculation](S3-shallow.md) constructs the four simple types and evaluates the complete rank-eight test table.
* [The deeper arithmetic comparisons](S3-deep-arith.md) give the rank-two and rank-four signs at level $1/2$. Section 4 proves an endpoint lemma for the half-integral break of a scalar last action. [The cubic-extension calculation](S3-endpoint.md) gives another derivation of the same torsion-one quartic result. The two arguments share the norm idea.
* [Higher powers](S3-higher.md) treats $n\ge16$, including the change of field that puts a test of rank $n/4$ in the strict range of [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22). Its §4.1 also supplies $8$ against $4$ at Swan one on the smaller side.

## Reproduction and review

Run these from the extracted folder with Python 3.12 and the standard library.

~~~text
python -B s3_checks.py
python -B s3_checks.py --csv
~~~

The [CSV](swan-three.csv) uses integer exponents of $\exp(2\pi\mathrm i/32)$ from the second through eighth columns. The last column is an ordinary sign. The Weil shift is measured from the first table of S3-fields and the matrix prime is the value on $\varpi$ in S3-shallow. The table records formula values for normalized lifts. The checks do not independently integrate 32 matrix coefficients.

The [script](s3_checks.py) checks two 64-term cubic sums, the norm tables by elimination over truncated rings, 96 further norm digits across four quaternion settings, four finite residue sums, 72 resultant evaluations, and the shift inequalities for rank eight and sample powers through 4096. See contract (earlier working file), [output](s3-audit/stdout.txt) and record (earlier working file). During the derivation one monomial calculation gave a negative sign before determinant normalization. The shift for the rank-three Swan-two test contributes $z^{16}=-1$, so the final quotient is positive. The dimension-zero induction argument and independent norm checks in S3-fields §4 make the cancellation explicit.

I used separate AI reviews of the matrix, arithmetic and higher-rank calculations. This is a research draft. Those reviews and the finite checks do not certify the proofs or verify the entire cited literature. I have not assessed priority.

## What remains

[Theorem B of Ueda's reduction](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=7) still needs unbounded conductors and the required extensions of the ground field. The next binary rank-eight layer, Swan four, has 73 inertial classes and 208 normalized entries by [the count in §5](Binary-three.md). It includes equal-level tests in both ranks two and four. The separate [Paper XI packet problem](Packet.md) still requires its own construction of the input data and prescribed placements.

All 74 members of the earlier archive are retained byte for byte. Its SHA-256 is fc17e1c167190878843c1a558f3063d255b69d52a064a08cc6ca14c69b867383. SWAN3-SHA256SUMS.txt covers all the other members of the new archive.
