# The square of the mixed binary quartic factor

30 December 2026 · Local calculation for review

For the two centered binary monomials $C_\pm$ and either symplectic tower $R_i$, $i=0,1$, I get the same square on the two sides,
$$
 W(C_\pm\times R_i)^2=(-1)^i W(C_\pm)^{-2}.                          \tag{1}
$$
This is the input needed for the mixed pairs on the repeated rows in [S6q-repeated](S6q-repeated.md). Here the ordinary test $C_\pm$ has first value $s=\pm\mathrm i$ and the tower has first value $m=(-1)^i$, as in [S6q-matrix §4](S6q-matrix.md). Use the test shifts of [S6q-monodrop](S6q-monodrop.md). The proof also works after other centered shifts of $C_\pm$ by the shift rule.

## 1. Arithmetic

The quartic product has Swan eleven and determinant one. Its root on the unramified quadratic $E$ is the negative of its square on $F$ by the shift exponent eleven. Each separate root on $E$ is likewise the negative of the ground square by the shift exponent three. In [S6q-mixed (4)](S6q-mixed.md) the two labels for the monomial are $\ell(1)=-1,\ell(\omega)=-s$. Consequently the quotient there is $-sm$. The shift on $C_\pm$ contributes its sixteenth power in the quotient, which is one. This gives $smW(C_\pm)^2$ for the binary pair square, equal to (1) since $W(C_\pm)^4=s^{-1}$.

## 2. Split integral

Use quartic parameters $B=u^{-3}$, $D=w^{-3}$ for $C_\pm$ and the dual of $R_i$ respectively, with $u^4=t(1+u+u^3)$, $w^4=t(1+w^3)$. Use the same powers basis $1,Z,Z^2,Z^3$ for their two companion matrices, with degrees $0,-3,-6,-9$ in quarter steps. Put $U=B-D$ and $p=tD$. Thus $U$ has degree at least $-2$ and only a last column. The second and third coefficient residues of [S6q-matrix §3](S6q-matrix.md) give
$$
 \overline{t^2\operatorname{tr}(D^2 U)}=1,\qquad
 \overline{t\operatorname{tr}(U^2)}=0 .
$$
Indeed for the first identity the last-coordinate functional on $D^2 U$ reads just the difference of the coefficients of $Z$ after scaling. Reduction of $D^4,D^5$ introduces only terms of higher valuation by the coefficient bounds. For the second use the integral trace of the rank-one difference.

The separation cut is $1/2$. The common approximation can be taken to be $D$, with the other polynomial differing by a last column of exact degree $-2$. Its initial correction is nonzero by the first trace identity. Use [Ueda R §§7.1–7.5](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=35). The common quartic is minimal of index three. The weak rectangle is the sum of field increments of degree one or higher and all increments of degree at least two. The strict rectangle consists of the latter by the recursion at $3/4$. Therefore there are just two cosets, represented by $0,p$. There is no further block in either powers frame, and the graph projections in (7.11) are identity maps. The two characters act on the entire weak group, since the inducing characters are one-dimensional and the field symbols of degree one agree. On adding a strict increment to either representative the changes in the two character actions cancel the graph trace. More explicitly the residual trace coefficient is a difference of $B,D$ times a positive increment, or a commutator with $p$. The commutator with $D$ vanishes and the remaining terms against a degree-two change have positive total degree. Explicitly at $p+v$ with $v$ strict the change factor relative to $p$ is $\psi(\operatorname{tr}(Uv((1+p)^{-1}-1)))=1$, by the bound $-2+2+1>0$.

Put $T=P_D(B)$ and $S=P_B(D)$. From (7.12)–(7.13), up to positive normalization, the phase is the product of the inverse first action on $T$ and the direct second action on $S$, divided by the phase of $1+\gamma$. The monic trace and central signs are trivial as in S6q-matrix §2. Here
$$
 \gamma=\psi(-\operatorname{tr}(U p))
     \theta_B(1+p)\theta_D(1+p)^{-1}.
$$
To compute the first character compare $1+p$ with $1+tB$. The strict correction together with the graph sign is
$$
 \psi\left(-\operatorname{tr}(U p)-\operatorname{tr}(BtU(1+tB)^{-1})\right)=-1 .
$$
In fact the two linear terms in $tDU$ cancel modulo the additive conductor after doubling, and $t\operatorname{tr}(U^2)$ is invisible. The denominator correction leaves $t^2\operatorname{tr}(D^2U)$ of residue one. Further terms have positive degree. Hence $\gamma=-s^{-1}m$, since the two values on their own $1+tB,1+tD$ are $s^{-1},m$ by the quartic unit calculation. In particular $\gamma^2=-1$, and the inverse phase of $1+\gamma$ has square $-\gamma$.

The translation $t^3 T$ is $u$ times a unit with zero first digit. Indeed its first two digits are given by S6q-matrix §3 before dividing by the leading residue, at $a=c=1,b=0$. Likewise $t^3 S$ is $w$ times a unit. On squaring the translation factors only the prime actions remain, since higher units square trivially and the second character has square one on all principal units. If the actions on $u,w$ are $x,y$ then $x^4=s$, $y^4=1$ and $W(C_\pm)^2=x^6$, $W(R_i)^2=y^6=1$ by the strict standard integral. The square in question is consequently $x^{-2} y^2(-\gamma)=m/W(C_\pm)^2$, proving (1).
