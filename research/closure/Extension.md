# A split rank change for local Langlands comparisons at unequal slopes

Komorebi P. · 30 December 2026 · Research revision for review

[Read the new paper](../output/pdf/RankChange.pdf) · [AMS source](RankChange.tex) · [Earlier rank-eight addendum](../output/pdf/LowerLayers.pdf) · [Reciprocal cuts](../output/pdf/ReciprocalCuts.pdf) · [Reproduction log](extension-verification.log)

## The question

Can we construct the comparison locally, with one partner for each irreducible row that works against every prescribed test through half its rank? We allow the geometry of curves over finite fields. The target is a construction in all ranks and levels, with no appeal to global automorphic existence. This revision establishes additional induction steps under explicit local inputs. The full construction remains open in this project.

## The new implications

| Result | What it supplies | Inputs to keep in view |
|---|---|---|
| Theorem 1.1, pp. 1–6 | A change of prime on the split side. The rank drops from $n$ to $n-v$ and Swan stays $v$. The standard powers agree, as do the normalized pair phases at unequal slopes. | Binary Laurent series, $0<v<n$ and $\gcd(n,v)=1$ on each input. The type, count, standard integral and unequal-level matrix inputs appear on p. 1. |
| Theorem 5.2 and Corollary 6.2, pp. 6–10 | An induction step at every odd $n\ge5$ with Swan $n-2$ in either characteristic. Tests through half rank have no conductor bound and need no coprimality. | Binary residue field, the Fourier identity of the earlier addendum, the cuts, endpoint and determinant variation, a quadratic comparison over $\mathbf F_2((u))$, and a compatible system through $\lfloor n/2\rfloor$ over the original field. Mixed characteristic also uses the length-one Weil comparison. |
| Theorem 7.1 and Corollary 7.2, pp. 10–12 | The lower comparisons already identify every level-one polynomial, with multiplicity. This discharges the digit assumption in the preceding step and the regular-orbit assumption in the earlier $n=s+1$ construction at Swan $s$. | Binary residue field in either characteristic, the strict character and endpoint descriptions, and lower bijections preserving the factors listed in Theorem 7.1. |

Theorem 7.1 is a statement about **any** such lower system. We twist its input and output by the same quadratic character to obtain another system with the same comparison laws. Thus we can read the first $m=\lfloor d/2\rfloor$ coefficients of both $f(T)$ and $f(T+1)$, counting the constant terms. The top two coefficients are fixed by monicity and the center. Any difference would have degree at most $d-2$ and be divisible by $T^m(T+1)^m$. The proof uses the whole lattice chain, including for repeated digits. No identification of the original system with its twist is assumed. [Section 7 source](TwoPoints.tex)

At $(n,v)=(9,7)$ the count gives **64 inertial families**. Figure 3 lists the six test bidegrees of positive slope below one through rank four. They give five slopes because (2, 1) and (4, 2) both have slope one half. For the quartic of Swan two the calculation needs just the first coefficient of the transformed determinant unit. We do not need a split rank change of the quartic. Figure 4 illustrates why carries miss the relevant entries in mixed characteristic. [Ground-field comparison](PrimeChange.tex)

## Further checks at rank eight

These address individual proof obligations in the [illustrated addendum](README.md). They do not change its conditional total of 9,324 families or add the rank-nine count to it.

* [Octic norms at Swan four](FieldFour.md) derives $g_r^2=r^2$, $h_r=-r$ and $k_r=1$ under the specified field and root-number inputs. The [field check](four/fieldcheck.py) covers four lifts, eight quartic shifts and 448 pole reductions. This calculation concerns the Weil phases. The split type and flag identifications are separate.
* [Reverse integrals at Swan six](WeakSix.md) keeps the overlap factors for the twelve and sixteen families. The [mask check](six/weakcheck.py) verifies the five opposite volume pairs, 256 mask pairings and 8,192 quartic boundary evaluations.
* [The 22 induced contacts](InducedSix.md) evaluates the twelve opposite-bit tests on the degree-eight field and checks the volumes for all eighteen full-field families. The four same-class tests still use the depth-zero calculation of [Contact22](Contact22.md).

The reference edition of [Ueda's reduction preprint](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf) is identified by SHA-256 in the reverse-integral note. The external local results, type realizations and prescribed lower comparisons remain inputs. The arguments have received parallel internal checks. Independent mathematical refereeing and an assessment of priority remain outstanding.

## Lean and reproduction

Use Python 3.12 with assertions enabled, Lean 4.24.0 including Std, and Tectonic on the command path. From the extracted root run

~~~text
python -B closure/verify_extension.py --pdf
~~~

This checks the two addendum manifests, compiles and replays six Lean modules in temporary directories, runs fourteen finite checks and builds both addenda. The [base release guide](../README.md) covers the separate original paper and its own environment. To run just the three new finite checks use

~~~text
python -B closure/verify_extension.py --new-finite-only
~~~

| New module | Named theorems | Scope |
|---|---:|---|
| [Assembly](Assembly.lean) | 23 | Recovery from seven readings, simultaneous lifts, stabilizers and descent to an equivariant bijection. The final theorem assumes agreement of the reduced supports, the centering and twist laws and a local evaluation implication. |
| [ChangeBounds](ChangeBounds.lean) | 15 | Periodic displacement, exponents, strict inequalities, mixed-characteristic bounds and reconstruction through rank four. |
| [TwoPoints](TwoPoints.lean) | 17 | Binary polynomial translation, arbitrary truncation lengths, uniqueness and an explicit reconstruction algorithm. |

Together with the earlier twenty named theorems, this gives 75 across the six modules. Kernel replay checks 458 declarations, of which 323 are theorem constants including generated ones. The only external axioms used are Lean's standard propositional extensionality, classical choice and quotient soundness. The representation theory, Fourier transforms and local integrals remain written proofs.

The [rank calculation](six/rankcheck.py) uses multiplication matrices. For coprime $0<v<n\le15$ it checks one coordinate choice per polynomial label, giving 629 models, 39,802 strict units, 191 even middle signs and 187,870 ordered pairs of increasing slopes. The combined sign is negative for 24,457 pairs. Figure 2 shows why retaining just one of the two corrections fails. These finite checks have a separate [contract](extension-contract.json), [manifest](rank-audit/manifest.json) and [output](rank-audit/stdout.txt).

## What remains

1. At equal slopes the sum of the two leading terms can cancel. The principal units in the proof of Lemma 3.2 can cease to be units. A general split calculation must then recover the conductor drop, the normalized root and any Euler contribution together.
2. For general noncoprime rank and Swan, the periodic displacement need not be constant. A replacement has to track several cycles, the multiplicity action and stabilizers. The determinant argument in Section 5 avoids this for the smaller probes in that application.
3. The two-point argument uses a binary residue field. Extending it requires control of the normalized translates and available probes over larger residue fields. The present induction steps also require lower systems and leave other ranks and levels to be constructed.

The earlier archive is preserved entry for entry. Its SHA-256 is `ac3eec0c79849ac774fbb70235d2c1d2a0bb647742cd25cbf548201b6b61e9bd`. The [extension manifest](EXTENSION-SHA256.txt) lists the additional sources, evidence and paper.
