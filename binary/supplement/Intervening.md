# What the other half-rank tests ask for

Further reduction · 30 December 2026

Keep the notation of [Binary-two](Binary-two.md), $n=2m$ with $m\ge8$ a power of two. I consider the additional tests needed against a large binary row of Swan two **if all lower matches are supplied**. Outside the cases of that proof the test must have Swan one and rank $m/2<r<m$. These tests themselves have already been constructed by [Dyadic](Dyadic.md). The calculation below does not require a construction in every lower rank of higher Swan.

## 1. Matrix target throughout the interval

I get exactly $W(L)^{2m}$ except for a minus sign on the three $B_i$ at $r=m-1$.

To see this, repeat [Separated §§2–5](Separated.md) with $y=1/r$ and $b=1/m$. The strict difference inequality $(j-1/2)y>\lfloor j/m\rfloor$ holds for every $1\le j\le 2m$. It follows for $j<m$ by positivity, for $m\le j<2m$ by $r\le m-1$, and at $2m$ by $2m-1/2>2r$. The forward inequality $\lceil iy\rceil-ib>b$ on $1\le i\le r$ has the sole possible equality $i=r=m-1$. The corresponding trace is $\operatorname{tr}(A^m)/d_0$ in the residue character. It vanishes there because the first $m-1$ coefficients are integral, $ma_m$ is integral by evenness of $m$, and the Newton identity applies. The strict reverse inequality $(j-1)y>\lfloor j/m\rfloor$ for $j\ge2$ fails only by equality at $j=m,r=m-1$. The reversed correction is then $\psi(ra_m/d_0)$ since $D^r$ has scalar leading term $-d_0$. As before $ta_m$ has nonzero residue exactly for the three $B_i$. This proves the stated target.

## 2. Arithmetic checks and what is left

On the $B_*,B_i$ orbits and for even $r$, take the symplectic lift of the smaller entry from [Wild-route §5](Wild-route.md) in equal characteristic. Over the unramified quadratic extension $E$ the large inducing row is symplectic up to a tame character, as in [Binary-two §3](Binary-two.md). The tensor before that twist is orthogonal with spin lift, so has root one. An unramified correction of order dividing $m$ disappears since the upstairs exponent is $m$. To handle the residue twist apply the argument of [Eight-arithmetic §6.1](Eight-arithmetic.md). The smaller twisting element is $t$ upstairs by coefficient Frobenius and Swan one. The ratio under the order-three twist, trivial on $t$, has two-power order by Deligne–Henniart 4.2 since $1/m<1/r$, and order dividing three by their 4.6. Thus it is one. The induction constant is killed by the even dimension. This proves the predicted value since the small root is a sign on this lift. Restore twists and transfer as in Binary-two.

For odd $r$, the torsion-one case follows by orthogonality as in [Eight-arithmetic §5](Eight-arithmetic.md). There is a separate [proposed odd-rank calculation](Eight-odd-extra.md) for the torsion-two cases, which needs independent review and is not used in Binary-two.

For the remaining even $r$ on $P$, let $U=\operatorname{Ind}_{L/F}\lambda$ before sign orientation as in [Eight-arithmetic §1](Eight-arithmetic.md), and take the small symplectic representative $H$ of rank $r$. Work first in equal characteristic. Here $L$ is the wild degree-$n$ field, with $\lambda=\operatorname{AS}(1/u)$. The precise condition to prove is
$$
 W_L(H|_{W_L}\otimes\lambda)=-W_L(H|_{W_L}).
 \tag{3}
$$
Indeed the orientation sign of $U$ contributes one when raised to its pair exponent $n$, but the center-normalizing twist contributes $z^n=-1$. The denominator downstairs is $W_F(H\otimes\operatorname{Ind}_{L/F}1)=W_F(H)^n=1$. The permutation determinant is trivial and the break bound $1/(n-1)<1/(2r)$ allows strict Deligne–Henniart. Taking the ratio cancels the two induction constants, proving the equivalence.

One must retain the minus sign in (3). The upper index change of $L/F$ beyond $1/(n-1)$ is $x\mapsto nx-1$, by the affine translation group of the splitting field. Thus $H|_{W_L}$ has break $n/r-1$. When $r<n/3$ this is greater than two. Strict stability then gives the ratio as the value of $\lambda$ on the twisting element of the restricted representation, **not** automatically one. For $r\ge n/3$ that argument no longer gives the ratio. The first remaining even example is $n=16,r=6$. No obstruction to the original correspondence follows from this outstanding calculation.
