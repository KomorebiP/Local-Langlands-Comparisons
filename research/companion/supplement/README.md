# Paper XI, Research XVI and Ueda's reductions

Research draft for review · 30 December 2026

**Question.** Can the prime-power constructions of Paper XI be combined with the latest extension and Ueda's theorems to construct the full complex local Langlands correspondence for general linear groups over nonarchimedean local fields?

**Answer.** I get a terminating mathematical procedure in both directions using global existence results and local calculations. I do not have a purely local proof of existence for all inputs. The procedure does not call a precomputed local Langlands partner. Its correctness uses a substantial part of existing proofs. The distinction matters because the ordinary correspondence for these groups is already a theorem.

## Why the prime powers matter

Paper XI [§19, ordinary and dyadic towers](https://github.com/KomorebiP/The-Komorebi-Program/blob/f8291c47d045467c90bdf3e0729cfe6054466ea6/papers/paper-xi/current/publication/source/traditional/Paper_XI_Traditional_Final.tex#L2016-L2209) constructs representations for every height. [Ueda's Theorem A](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=6) starts with bijections for **every irreducible parameter** in those ranks over **every finite tame extension**, respecting transport, determinants, twists, duality and pair factors, including the largest rank against itself.

For example, over $\mathbf F_2((t))$, take rank eight. The smallest XI tower has standard conductor 68. A maximal simple stratum from a root of $X^8+tX+t$ and its inverse gives a supercuspidal of standard conductor 9. Its level $1/8$ cannot occur among the scalar twists of the XI towers, and its unramified self-twists exclude it from the explicit primitive family of XVI. This example concerns the named families. The wider search in XVI includes it.

There is useful information **inside** a tower. For the height-three example with $(1,3,5)$ and a fixed simple character and center, eight unramified choices are possible before the extension is specified. Tests up to ranks one, two and four leave respectively four, two and one choices. One specified rank-four comparison suffices. Its ordinary pair conductor is $173$, coprime to $8$. Thus if $g_0$ is the reference epsilon value and $g$ the required value, the twisting scalar is $(g/g_0)^5$ when the ratio is an eighth root of unity. This does not by itself supply the required value or determine which simple character a new parameter needs. See [Tower, §§3–5](Tower.md).

## What changed since XVI.1

In [Catalogue §3](inputs/Catalogue.md) the final choice used geometric trace comparisons. Here I retain the finite search for actual compact inductions in §§1–2. I replace the final lookup with exact comparisons against lower ranks whose own matches have been computed. There are two proofs worth separating.

| Route | What proves existence | What it adds |
|---|---|---|
| [Reconstruction §§3–7](Reconstruction.md) | A simultaneous comparison on one finite Galois quotient at a time. The global choices are allowed to change on larger quotients. | The finite tests force the same answer on every sufficiently large quotient. Ueda A then fills the degrees between successive powers. At $p=2$, the stage through eight uses auxiliary comparisons in ranks $1,2,3,4,8$ and reaches rank 15. |
| [Finite Swan bound §§1–4](Swan-bound.md) | A family of finite table comparisons with no assumed coherence. Section 2 derives them from the global input and numerical counting. | A rank $n>1$ irreducible of conductor $c$ needs only ranks up to $n$ and Swan conductor up to $c-n$, recursively. Only pairs with smaller rank at most half the larger one are compared. Ueda's separate half-rank theorem recovers the remaining identities after all ranks have been treated. |

The first proof also works in every rank directly if the unrestricted simultaneous theorem is used. In the second proof, a target of rank $d$ and Swan conductor $w$ only needs tests of ranks $r\le d/2$ with Swan conductor at most $\lfloor2rw/d\rfloor$. The overall bound follows because this never exceeds $w$. After lower ranks are known, at most $M-1$ distinguishing columns need be retained among $M>0$ candidates. Neither this column count nor the Swan bound is a claim of practical efficiency.

* [Local computation](Local-computation.md) specifies the input model and the catalogue, equivalence, local reciprocity, Tate sum, Whittaker and Rankin–Selberg calculations. Inputs use finite Galois data or compact induction data and multisegments. Arbitrary unramified scalars are kept separately.
* [Reconstruction §8](Reconstruction.md) uses the fixed-quotient step of Henniart's mixed-characteristic proof. [Function fields](Function-fields.md) uses Katz and Lafforgue to prove the corresponding simultaneous comparison in positive characteristic.
* [The first wild table](First-table.md) works through all normalized entries for ranks one and two and Swan conductor at most one over $\mathbf F_2((t))$. It uses the two quaternion rows of XVI, a direct tame calculation and a counting theorem. Its comparisons involve six rank-two by rank-one values.
* [Evidence and scope](Review.md) records the inputs, verification and limits. Arithmetic checks (earlier working file) and their output (earlier working file) cover selected finite identities, with no general-purpose implementation of the correspondence.

## What remains for an independent local construction

Find a local proof that the two finite tables in [Swan bound §1](Swan-bound.md) admit a simultaneous matching for every rank bound and every Swan bound. The exact statement requires just one finite existence assertion at a time. There is no need to choose compatible solutions as the bounds grow. The present argument establishes this step globally. A successful local proof would remove that dependence.

There is a second, distinct issue in [Paper XI, Conjecture 66 and the following proposition](https://github.com/KomorebiP/The-Komorebi-Program/blob/f8291c47d045467c90bdf3e0729cfe6054466ea6/papers/paper-xi/current/publication/source/traditional/Paper_XI_Traditional_Final.tex#L1836-L1925). Given an actual completed candidate, comparing it with the reconstructed class tests the ordinary factor requirement H5 when the stipulated tests characterize that class. Realization of specified breakwise maps, phases, markings and transport on the **same** candidate is additional data. Knowing the correct ordinary representation does not construct these witnesses for an arbitrary prescribed packet. I have left Conjecture 66 open.

The earlier files and publication are unchanged. The package contains copies of the main TeX source (earlier working file), [XIV counterexample](source/Counterexample.md) and previous archive (earlier working file). The TeX file is for source reference. Its external includes remain in the original repository. The standalone copies under the inputs directory retain their historical links. To follow the old cross-volume links use the original archive with its sibling folders together.
