# Fixing the last first-octic digit across characteristics

30 December 2026 · Comparison of arithmetic labels

The choice of the bit $l$ in [S6p-assembly §1.1](S6p-assembly.md) requires attention here. For odd $j$ the upper level-one probe used the actual inducing line in the mixed-characteristic field. The lower tests did not determine $l$ there. I identify it with the transferred digit by comparing an equal-level quotient in both characteristics. This avoids assuming that length-one transfer preserves the level-one probe.

Use the octic and quartic
$$
 L=F(u),\quad u^8=t(1+u),\qquad K=F(v),\quad v^4=t(1+v).
$$
Take $\lambda$ on $L$ of conductor six, trivial on $u$, with values $\zeta_8^j,(-1)^l,-1$ on $1+u,1+u^3,1+u^5$. On $K$ use $\beta_\pm$ of conductor three, trivial on $v$, with $\beta_\pm(1+v)=\pm \mathrm i$. These digits make sense in either characteristic since the unit laws through these depths agree. Write $X^0=\operatorname{Ind}\lambda$ and $C_\pm^0=\operatorname{Ind}\beta_\pm$. I claim that the quotient
$$
 \frac{W_F(X^0\otimes C_-^0)}{W_F(X^0\otimes C_+^0)}
 =\zeta_8^{-2(1+2l)}                                                \tag{1}
$$
holds with the **actual** digits. The right hand side is the quotient of the two equal-characteristic values in [the octic calculation](S6r-octic.md). I verify directly that its finite sums remain unchanged.

## 1. The common truncated ring

Put $M=LK$ and $x=v/u^2-1$. It satisfies
$$
 (1+u)(1+x)^4=1+u^2(1+x).
$$
After dividing by $1+u$ this is Eisenstein over $L$, since the constant is $(u-u^2)/(1+u)$. Thus $M$ has degree 32 over $F$, $x$ is its prime, and the two induced factors tensor to the induction of the product of the two norm pullbacks. The different exponents of $L/F$ and $M/L$ are both eight by differentiation. The different exponent of $M/F$ is forty, so the trace additive conductor ideal has exponent $32-40=-8$. The induction constant cancels in (1).

There is a canonical identification in these coordinates of the rings through $x^{32}=0$ with the images of $u,v,x$ fixed. Indeed $\mathcal O_L/(u^8)=\mathbf F_2[u]/(u^8)$ by the Eisenstein equation. Adjoin $x$ using the displayed monic relation and reduce $v$ by $v=u^2(1+x)$. The ideal $(u^8)$ is $(x^{32})$. Both $v$ and $u$ have their indicated valuation on this ring.

For the line on $M$ the unit character is determined by this ring. Compute the norm of a unit by multiplication determinants on the $x$-powers bases, reducing to $\mathcal O_L/(u^6)$ and $\mathcal O_K/(v^3)$, respectively. The necessary quotients are both through $x^{24}=0$. For the prime values use the same determinants through $x^{32}=0$. The two norms of $x$ have valuation one in their target fields. Thus after stripping their primes one knows the units modulo $u^7$ and $v^3$, respectively, sufficient even in the second case. This proves equality of the unit actions and prime values.

## 2. Additive signs and centering

In equal characteristic the line has break fourteen, since its induction has Swan 23 and the induction difference is $40+1-32=9$. The comparison of unit characters proves the same conductor in mixed characteristic. In the Tate sum take the argument $x^{-23}$ since the line conductor exponent is fifteen and the additive ideal has exponent $-8$.

Every trace needed for the additive sign has the form
$$
 \operatorname{Tr}_{M/F}(x^{-23}z)
 =\operatorname{Tr}_{L/F}\big(u^{-6}\operatorname{Tr}_{M/L}
                  (x (u/x^4)^6 z)\big),\qquad z\in\mathcal O_M.
$$
For the inner trace modulo $u^7$ the unit $u/x^4$ is known modulo $x^{28}$ from the previous ring. The multiplication matrix over $\mathcal O_L/(u^7)$ is therefore identical. The outer trace of each $u^{-m}$, $0\le m\le6$, is integral with the same residue in both characteristics by the reciprocal equation $T^8+T^7-t^{-1}=0$ and Newton's identities. The remainder from $u^7$ has positive valuation. Consequently all additive signs agree. This proves (1).

The actual quartic lifts are identified using their standard roots. The permutation root of the four letters is transported by [Dyadic §4](Dyadic.md) since its break is $1/3$, and its unramified determinant is the same. For instance the action on the three nonzero translation differences is the tame cubic action with Frobenius acting by squaring, as in [S5-unit §6](S5-unit.md). To justify identifying the permutation itself, the transferred field is the same quartic by that section. The raw line sum at $v^{-3}$ transfers directly by the reciprocal equation $T^4+T^3-t^{-1}=0$, as above. The determinant at $t$ is $\pm\mathrm i$ by restriction and the permutation sign. Hence shifting by $w_\pm=\exp(\mp2\pi\mathrm i/16)$ gives the designated centered lifts. The quotient for centered tests is (1) times $(w_-/w_+)^{23}$. A large unramified twist does not alter it since the two pair Swans coincide.

By [S6p-upper-one §3.1](S6p-upper-one.md) the first-octic block is intrinsic and $I=\zeta_8^{3j}$ identifies $j$ in both characteristics. The centered quotient just computed distinguishes the two $l$ values at each $j$, and transfers by [Dyadic §4](Dyadic.md) since both factors have largest break less than one. Thus the same bit works for the upper comparison of [S6p-assembly](S6p-assembly.md) and for all four equal-level roots.
