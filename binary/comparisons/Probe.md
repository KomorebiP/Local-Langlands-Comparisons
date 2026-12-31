# Two quadratic probes for the interior quartic

We give the extra check for the choice of $p$ in [S4-contact §1](../supplement/S4-contact.md). It is optional in the proof of Theorem 15.1. The rule using the actual smaller partner in [Four](Four.md) avoids this evaluation.

Use the unramified quadratic field $E$ over the binary ground field. Its residue field is $k=\mathbf F_4$ with trace sign $\Psi$. In the normal form of [Four](Four.md), the torsion-one quartic of Swan two has leading label $d\in k^\times$, $s^2=d$ and second label $p\in k^\times$. Set $\kappa=sp^2$. Use multiplicative lifts of these letters in field formulas. Assume the quartic center is trivial. This is obtained for the raw self-dual inputs by centering at $t$, since their determinants are unramified. It does not alter the simple character. In particular the centering step must precede the two measurements. If the raw central value at $t$ is $\epsilon$ and the centering twist takes $t$ to $z$, then $z^4=\epsilon^{-1}$. Each of the two distinct-label pairs has Swan four, so the centering multiplies its root by $\epsilon^{-1}$.

Use the quartic coefficient $Y$ of S4-contact with
\[
 P_Y(Z)=(Z^2-d/t)^2-\kappa Z/t,\qquad h=tY^2-d.
\]
For each of the two nonzero digits $j\ne d$ take the ordinary determinant-one quadratic of Swan one with digit $j$. We claim that the pair root at this test is
\[
                         \Psi\big(\kappa/(d+j)\big).
\]
The two tests therefore recover $p$. Indeed the reciprocals of the two different denominators are distinct nonzero elements of $k$, hence form a binary basis. Use trace duality and then the bijectivity of squaring.

## Principal unit on the quartic

The symbol of $h$ is $sp\delta$ in the notation of S4-contact. Write $\gamma=s\delta^{-2}$ for the predecessor. In the degree-one part of the period-four radical the even-source and odd-source halves of $h$ are separately repeated shear symbols for the centralizer of $\gamma$. Each lifts to a unipotent centralizer shear of determinant one. The predecessor simple character is trivial on those shears and the perturbation contributes the trace of $Y-\gamma$. Subtracting the linear trace of $Y$ therefore makes both operators the identity. In multiplying the two halves, the extra trace of $\gamma$ against their product is a repeated diagonal entry with multiplicity two, zero in the residue trace. Thus the normalized action at $1+zh$ is trivial, for any integral scalar $z$. There is no remaining choice of a half-grade eigenvalue.

The actual scalar is $\psi_E(z\operatorname{tr}(Yh))$. Newton's identities give $\operatorname{tr}Y=0$ and $\operatorname{tr}Y^3=3\kappa/t$, so $\operatorname{tr}(Yh)=3\kappa$. This proves the action $\Psi(\bar z\kappa)$. In these residue expressions $\kappa$ denotes its residue. All computations work equally in mixed characteristic.

## Two translations

Use [Ueda R, pp. 38–42, (7.4), (7.9), (7.11)–(7.13)](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=38). Put the quartic first and the dualized quadratic second. A separable coefficient for the second slot is $C$ with $C^2=tC+j/t$ as in Section 13. The determinant-one quadratic is self-dual. The distinct labels give coprime initial relations at the scalar cut $1/2$. In the terminal powers norms all differences of weights are half integers, on both squares and on the rectangle. In particular there is no grade $1/4$ there. This last statement concerns the terminal norms, even though the original quartic chain has quarter grades.

Consequently the terminal weak increments on the rectangle are strict. In (7.13) the linear traces of $YvL'$ and $-CL'v$ give the trace of $(L'Y-CL')v$, canceling the graph character pointwise by cyclicity. Higher products have positive shift after multiplication by the coefficient. The reverse sum contributes positive volume. Each terminal translation commutes with its coefficient and persists through the earlier cuts. Thus (7.4) and the translation assertion on pp. 38–39 allow the evaluations on the original inducing vectors. We may normalize both unshifted values to one. The subleading coefficients of the polynomials are $0,-t$, so the monic frame terms are trivial, as is the central sign.

The two translations to evaluate are $P_C(Y)$ and $P_Y(C)$. On removing the central factors, the first is
\[
       1+\frac{h}{d-j}-\frac{t^2Y}{d-j}.
\]
The last term has shift $3/2$ and changes no character. Thus the preceding scalar is $\Psi(\kappa/(d+j))$. For the second, after removing $(j-d)^2/t^2$, we obtain
\[
 1+\frac{2t^2 C}{j-d}+
   \frac{t^4 C^2-\kappa t C}{(j-d)^2}.
\]
Only $tC$ can contribute. The strict character has trivial value there, since $t\operatorname{tr}(C^2)=t^3+2j$ is in the maximal ideal. Both central factors act trivially. Taking inverse coefficients and passing from the local coefficient to the central phase leaves the same sign, as claimed.

The local input in this short proof is the split evaluation and projection machinery in R. We use no rank-eight integral. As a numerical check on the last inversion alone, for every $d$ the three possible nonzero $\kappa$ give the ordered sign vectors $(+,-),(-,+),(-,-)$ in some order. This check says nothing by itself about the representation-theoretic evaluation.
