# An arithmetic construction in the first wild layer of local Langlands for general linear groups

Research draft for review · 30 December 2026

**What I can construct.** For every nonarchimedean local field with residue characteristic $p$, I give a local matching in ranks $1,p,p^2,\ldots$ for irreducible complex Weil representations and supercuspidals of Swan conductor at most one. It matches the factors of all unequal ranks in this range and all rank-one twists, even of arbitrary conductor. In residue characteristic two I get the same bounded table in **every rank** with the smaller test rank at most half the larger. These are proposed proofs with the local inputs specified in the notes.

**What is still missing.** I do not have a purely local construction with the required comparisons at all Swan conductors. Increasing the rank bound through every prime power leaves this separate variable unbounded. That is why I cannot invoke [Ueda's Theorems B and A](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=6) to claim the full theorem. The ordinary complex local correspondence is already established. The earlier [reconstruction](Reconstruction.md) uses global existence results.

## The construction in one row

For a wild row of Swan one and rank $d>1$, choose an additive character of conductor ideal $\mathfrak p$. Read three pieces of data on the Weil side.

1. The determinant will be the central character $\omega$.
2. The standard epsilon value at $1/2$ gives the value $z$ of a rotation matrix.
3. The ratios after tame character twists give a uniformizer $s$ modulo principal units. For each such twist $\theta$, the ratio is $\theta(s)$.

The matrix has ones on the superdiagonal, $s$ at bottom left and zeros elsewhere. Its $d$-th power is $sI$. The proofs show $z^d=\omega(s)$ and use the corresponding affine character to compactly induce the representation. The work is to prove exhaustion on both sides and the comparisons between different rows. [Assembly](Assembly.md) gives the combined theorem, its limits, and how to extend it to scalar twists.

## What the second layer adds

In residue characteristic two, through Swan two, I match every required unequal-rank **pair conductor** in the power-of-two ranks. For the new rows with two unramified self-twists I also match **all character tests**. Over the two-element residue field these facts determine the entire inertial assignment at this bound. The higher-rank epsilon identities remain open.

For example, in rank four over $\mathbf F_2((t))$ or $\mathbf Q_2$, five new inertial classes appear at Swan two. Against a rank-two Swan-one test the pair conductors are $11,10,12,12,12$. On the tied three the squares of the standard root numbers give the three different cube roots of unity. There is a specific remaining list of [57 scalar checks](Standard.md) for the entire table of ranks one, two and four at this bound. This is a reduction to finite calculations. I have not run those 57 comparisons.

## Proof map

| Question | Where to read |
|---|---|
| Exactly what suffices for the full target? | [Prime-power criterion](Prime-power-test.md) and [recovery of the unramified twist](Orientation.md) |
| Which inputs of that criterion have been supplied? | [Assembly](Assembly.md) |
| How are the wild arithmetic representations constructed? | [Binary model](Wild-route.md), [arbitrary dyadic residue](Dyadic.md), [odd prime powers](Odd.md) |
| How are the exceptional signs handled? | [Mixed-characteristic binary norm](Binary-transfer.md) and [direct character integrals](Character-twists.md) |
| What extends to higher conductors? | [Swan two](Second-layer.md) and [standard factors and the remaining test](Standard.md) |
| How do the counts work and where could geometry enter? | [Counting and geometric parameters](Geometry-route.md) |
| How does the actual arithmetic action from XI fit? | [Packet realization](Packet.md) |

The [packet construction](Packet.md) puts a supplied H1–H4 datum on the selected candidate with group-algebra operators and a finite projector under the stated hypotheses. It gives stronger single-matrix results in particular cases, including the quaternion example. A canonical construction of those inputs for every parameter, and arbitrary prescribed native placements, remain separate. H5 still requires the relevant factor comparisons on that same candidate.

The checkpoint (earlier working file) records review scope and reproducible checks. The [old overview](README.md) and its files are preserved as they stood before this extension. No priority claim or peer certification is intended.
