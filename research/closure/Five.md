# Rank eight and Swan five by a tame cubic cover

We give the full argument in [the LaTeX section](five/Proof.tex) of [Two lower layers](LowerLayers.tex). In this section we use the local results and hypotheses of [Reciprocal cuts](../paper/ReciprocalCuts.tex), including its prescribed comparisons through rank four. We obtain all 16 families at Swan five, with no separate hypothesis on this layer. The proof is a written mathematical argument. The accompanying check covers the finite sums.

## How the reduction works

The strict reciprocal cuts leave exactly four test levels. The reverse boundary character reduces level $1/2$ to one generator of $G_2$, and the forward character reduces level one to the linear coefficient. A single Fourier step takes the rank-eight parameter to rank three and Swan five. We construct that row by induction along $w^3=u$ from a line $\eta$ of Swan five. The two interior levels $2/3,3/4$ become lines of Swan two and three. Consequently the outstanding comparisons reduce to Tate sums on one field through Swan nine.

Write $\zeta=\exp(2\pi i/8)$ and normalize $\eta(w)=1$. We choose $\eta(1+w)=\zeta^i$, $\eta(1+w^3)=(-1)^d$ and $\eta(1+w^5)=-1$. The split labels of [Binary-five](../companion/supplement/Binary-five.md) are given by

$$
a=i\bmod2,\qquad b=(a+d)\bmod2,\qquad
U=\begin{cases}
\zeta^{i+4(1-b)}&a=0,\\
\zeta^{4-i}&a=1.
\end{cases}
$$

The centered standard eighth power is $\eta(1+a w+d w^2)^{-3}$. The proof includes the tame contribution of the cubic permutation representation at the Fourier origin. The two nontrivial cubic characters there are exchanged by Frobenius with square $-2$. After positive normalization their phase disappears in the eighth power. For the cubic probe the logarithmic term at index two is essential. If the split field value is $v$, then the transformed line has value $v^{-1}$ on $1+u$.

We use the weak-group comparison in [the split formula](../paper/split.tex), the Fourier identity, both boundary formulas, polynomial detection, the standard integral, transfer and the coprime count of the main paper. The proposed octic and primitive tower computations in the companion supply an independent consistency check. In particular the detailed ramification statements in S5-Hc and the repeated-parameter argument in S5-unit are unnecessary for this deduction. Our proof does not certify those arguments or remove the local hypotheses of the main paper.

## Exact reproduction

From the project root, run Python with assertions enabled.

~~~text
python -B closure/five/compare.py --companion companion/supplement/swan-five.csv
~~~

We evaluate the 112 line quotients in $\mathbf Z[\zeta]$ directly, reducing by $\zeta^4=-1$. The script verifies the standard line phases, both cubic tests, four quartic tests, the quadratic response, the unit digit and the distinctness of the sixteen ordered cubic signatures. It optionally compares all 128 centered lifts with the companion. The program uses only the standard library. The symbolic proof in the LaTeX section works independently of this enumeration.

The run passed under Python 3.12.14. We also copied the companion Python sources and the stored index into a fresh temporary directory and ran the original `s5_checks.py` there with bytecode writing disabled. It reproduced the 128-row index byte for byte, with SHA-256 digest `698e689e7b4810e14b8a391d50d749b05b5837b5ad9f84ae64c5dcedd3ab1a56`. Its 532,480 octic-by-quartic terms and 32,768 primitive terms belong to the earlier construction. Their agreement with the present formulas tests the recorded predictions and leaves the analytic and geometric proofs for mathematical review.
