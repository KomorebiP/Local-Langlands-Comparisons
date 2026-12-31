# The finite criterion through Swan one

Research synthesis · 30 December 2026

**Theorem proposed for review.** Let $F$ be a nonarchimedean local field of residue characteristic $p$. For every integer $k\ge0$ the finite criterion of [Prime-power test §§1–2](Prime-power-test.md) holds on ranks $1,p,\ldots,p^k$ at Swan bound one, including its required actions. The same match works at all $k$. On these rows every comparison against a character holds, of any conductor. For $p=2$ the [half-rank table](Swan-bound.md) at Swan bound one holds even when the ranks range over **all** positive integers.

**Construction.** Fix $\psi$ of conductor ideal $\mathfrak p$ inducing the absolute trace character as in the proofs. Take rank one by reciprocity. On the tame rows use the unramified induction and finite Green character rule of [Ueda, Proposition 21.5](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=157). For rank $d>1$ of Swan one, I read the determinant, the standard central epsilon value $z$ and the element $s$ determined by the ratios of that value after tame character twists. The element $s$ has valuation one and is determined modulo principal units. On the matrix side use the affine generic compact induction of that center with rotation $\Phi_d(s)$ acting by $z$. The required consistency equation is $z^d=\omega(s)$ in our ranks. The construction is reversible by enumerating normalized finite arithmetic entries as in [Local computation](Local-computation.md) or using the explicit models of [Dyadic](Dyadic.md) and [Odd](Odd.md), with length-one transfer where appropriate.

**Proof.** The two cited notes give exhaustion, uniqueness of the wild labels, the standard and pair identities and change of normalizations. In particular the unequal prime powers satisfy $n\ge pr$. For $p=2$ the boundary $n=2r$ is included. Rank one and tame checks in the two arguments use established results. For a mixed-characteristic Dyadic endpoint I use the [local rank-two theorem as stated by Ueda, Proposition 18.2](https://arxiv.org/pdf/2612.08157v4#page=95). The binary endpoint has an alternative [norm calculation](Binary-transfer.md). The character calculation at arbitrary conductor is in [Character twists](Character-twists.md).

For completeness, the actions in the finite criterion also follow.

* Both sides are equivariant under unramified twists. In a wild row the shift changes $z$ by the twisting scalar, since the standard exponent is one in the present convention. The stabilizer is trivial. In a tame row of rank $d$ the stabilizer has order $d$ by regularity and the induction rule. Thus the self-twist counts agree.
* For tame rows the Green orbit and unramified construction commute with field maps, duality and tame twists by finite field transport, inversion and multiplication by the residue norm character. The prime value sign $(-1)^{d-1}$ is its own inverse. For a wild row these compatibilities also follow by uniqueness from the matched determinant and all standard tame twists. Contragredients use duality of local constants. Field maps use the transported additive character and its determinant change law. Tame twisting preserves Swan one. These arguments identify the actual representatives before returning to the normalized slice.
* Twisting a row of rank $d>1$ here by a wild line of Swan $h\ge1$ gives Swan $dh>1$ on both sides, by the unequal levels or the standard character calculation. Thus the out-of-table symbols match as well. Rank-one actions are those of characters.

This proves the required action conditions. Exact comparisons give the invariant products automatically. For $W=0$ restrict the same solution. I do not use an extension of a truncated theorem of Ueda.

## An unbounded family fixed inside any later solution

For this paragraph let $A$ denote the match just proved. On the union of all character twists of these rows set
$$
 A^*(R\chi)=A(R)\chi .
$$
This is well-defined and bijective onto the corresponding matrix union. In rank $d>1$ two such presentations differ only by a tame character since a wild twist of the original row leaves the layer. The same argument works in reverse. All standard character tests remain exact by absorbing the twists. The assignments commute with characters, duality and field maps and match centers and standard conductors. For a pair of twisted rows whose product of twisting characters is tame, move this product to one side and use the proved comparison. When one rank is one no condition on the product is necessary.

**Forced wild labels.** In any full solution, a Swan-one row of rank $d>1$ must have exactly the center, tame twisting element and standard value above. Hence all its scalar twists are forced too. They may be fixed before attempting the remaining finite comparisons. The same logic does not automatically distinguish two tame rows by just their standard values. The explicitly matched tame rows here are the usual depth-zero choices. I make no uniqueness assertion about a permutation satisfying only a truncated subset of constraints on them.

## Relation to the global target

[Ueda's Theorem B and Theorem A](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=6) require the full prime-power hypotheses at unbounded conductors. A finite test in [Prime-power test](Prime-power-test.md) is required for every field, rank bound, Swan bound and finite action list. The calculation here settles all rank bounds at $W=1$. The [second-layer result](Second-layer.md) preserves all recorded unequal-degree conductors at $p=2,W=2$, with [additional standard identities](Standard.md). It does not yet provide the phase products there.

The ordinary reconstruction under the global inputs of [Reconstruction](Reconstruction.md) remains available independently of these local arguments. If a full local proof is the objective, the missing statement is simultaneous equality of the remaining finite data by local means. If the original arithmetic realization in Paper XI is required, [Packet](Packet.md) specifies which supplied data and forms of realization enter that additional problem.
