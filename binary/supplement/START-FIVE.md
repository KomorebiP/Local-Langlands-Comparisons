# Rank eight at Swan five

30 December 2026 · Working paper for independent review

[Read the main argument](Binary-five.md) · [Read the three-test result](S5-separation.md) · [Open the table](swan-five.csv) · [Previous checkpoint](START-FOUR.md)

I obtain a proposed local construction of all **16 families and 128 centered classes** at rank eight and Swan conductor five when the residue field is exactly $\mathbf F_2$. This includes $\mathbf Q_2$ and $\mathbf F_2((t))$. I compare both local factors against all irreducible tests of ranks one through four. The proof uses existing local results, including Ueda's lower-rank constructions and split integrals. It is a research draft awaiting outside review.

## What distinguishes the classes

At level $5/8$ none of these tests has the same level. Every one of the sixteen families has exactly the same pair conductors. The root numbers carry the extra information. The three tests in the last row are the standard factor, the unique centered character of break one, and either of the two cubics of Swan two with the specified determinant.

| Tests allowed | Distinct answers on 128 classes |
|---|---:|
| All characters | 88 |
| All tests through rank two | 96 |
| All tests through rank four with the Swan-two cubics removed | 96 |
| Best pair of individual tests through rank four | 96 |
| Three specified tests, of ranks one, one and three | 128 |

For instance, two octic inducing lines with the same value $\exp(2\pi i/8)$ on $1+u$ and opposite signs on $1+u^3$ give the same answers at equal standard value on all shallower tests and the cubic with label $i$. The break-one character separates them. The [inverse formulas and sharpness proof](S5-separation.md) also explain why some cubic of Swan two is necessary.

## Proof map

1. [Matrix types](S5-matrix.md) and [deeper matrix calculations](S5-deep.md) give the two bits, a unit value and a prime value of the compact induction.
2. [Arithmetic inventory](S5-arith.md) constructs ten inductions of lines from octic fields, four inductions of rank-two representations from a quartic and two primitive towers. [The tower calculation](S5-Hc.md) includes two evaluations of their crucial cubic sums.
3. At the quartic test of Swan three, read [the two nonselfdual tests on octic inductions](S5-octic.md), [the projective case on octic inductions](S5-projective.md), [the four rank-two inductions](S5-Q4.md) and [the primitive cases in §4](S5-Hc.md). An elementary symmetric term of degree four supplies the negative sign in S5-projective §3.
4. [Level one](S5-unit.md) is outside the strict length-one transfer range. It needs a direct argument in mixed characteristic. [The upper endpoint in §5](S5-Hc.md) covers the break $5/4$ where strict twisting first becomes available after induction.
5. [Assembly](Binary-five.md) records the common factor formulas, dependencies and scope. Together with the prior work this gives the proposed finite comparison $C_F(8,5)$. The all-field and unbounded-depth requirements of [Ueda R](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=7) are still open in this program. The argument does not extend the previous bound for all higher powers of two.

## Reading the index

All phase columns ending in 8 or 64 record exponents of the respective primitive root $\exp(2\pi i/n)$, with $n=8$ or $64$ as indicated. The index uses the phase conventions of the main argument. It is an index of the construction, with its infinite test range described by the formulas.

* The arithmetic families M$r.h$, N$r$ and H$e$ use the labels in [S5-arith §1](S5-arith.md). For I and J the number following the letter is the exponent modulo eight of $q_i$. Thus I0 and I4 have opposite real values, J2 and J6 opposite imaginary values. These labels specify how to select the member of each pair by arithmetic factors alone.
* The matrix columns give $a,b,U,z$ and the standard value $W$. For $U=\zeta_8^j$ the starting exponent of $z$ is the least nonnegative residue of $j(a+2b)$ modulo eight. The shift adds eight times its index to this exponent modulo 64.
* Where given, the arithmetic twist column takes the raw equal-characteristic representative of S5-arith to that row. The I and J entries are intentionally blank because the representative is specified up to an unramified sign. Given any representative in one of these families, take its unique shift with the indicated centered standard value. If its raw determinant and standard value are $d,W_0$, solve $c^8=d^{-1}$ and $c^5=W/W_0$, equivalently $c=(W/W_0)^5d^3$.
* The quadratic and level-half quartic columns divide the pair value by $W^r$. The higher-level columns divide by $W(Y)^8$. The level-one column uses $R_Y=1$ and the quotient for $R_Y=0$ is one. The last four columns are pair Swan conductors. Add $8r$ for the ordinary conductor.

## Reproduction

From the extracted directory use Python 3.12 without optimization, with the standard library only.

~~~text
python -B s5_checks.py
python -B s5_checks.py --csv
~~~

The first command compares the index byte for byte. The second regenerates it. The [script](s5_checks.py), contract (earlier working file), run record (earlier working file) and [output](s5-audit/stdout.txt) cover all three-test inversions, the 91 pairs of the recorded patterns, and the finite checks in the component scripts. The twenty octic-by-quartic sums use 532,480 terms in total. The four primitive cubic sums in the second prime use 32,768 terms. The checks neither prove a local correspondence nor validate the application of the analytic identities. In particular the I and J sign labels rely on §4 of S5-arith.

I used separate AI derivations and challenge passes. The quartic wild group review included self-review of the earlier dichotomy. I corrected the sign of the auxiliary cubic line sum in S5-unit §4. Its eighth power stays one. I also made explicit the reduction of a repeated translation before using the residual valuation estimate in §8. The most important remaining review points are the transport of the Whittaker functions at the weak cut in S5-deep §2 and S5-Q4 §3, the use of repeated parameters in S5-unit §8, and the ramification estimates in S5-Hc §4. I have not established priority or obtained independent human refereeing.

## Preservation

I used the local [Ueda R](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf) and [Ueda Q](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf) copies whose hashes are recorded in [START-FOUR](START-FOUR.md). The prior archive has SHA-256 digest 6c376db1e22cb9fa579788a2a53f7d19a8c075d51dcf73b18f15413799843265. The new archive retains all 104 earlier members byte for byte. SWAN5-SHA256SUMS.txt covers every other member of the new archive.
