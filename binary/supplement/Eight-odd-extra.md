# Odd test ranks below half rank

Additional research draft for independent review · 30 December 2026

This argument continues [Eight-arithmetic §6](Eight-arithmetic.md). Section numbers 1 through 6 refer there. This larger-rank argument is separate from the rank-eight proof.

## 7. Odd smaller ranks in the same interval

Here is a generalization of §6. Keep $F$ binary, let $m\ge8$ be a power of two, take $P$ of the same torsion-two kind in rank $2m$ with normalized determinant, and let $B$ be any Swan-one test of odd rank $m/2<r<m$. Then
$$
 \frac{W(P\otimes B)}{W(B)^{2m}}
 =
 \begin{cases}
 \Psi_4(a)&r=m-1,\\
 1&r\le m-3 .
 \end{cases}
$$
The corresponding torsion-one ratio is one throughout by §5.

### 7.1. Tame extensions and the line over $M$

Use §6.1 replacing $4,3,5$ by $m,r,m+1$. More explicitly take $B_0$ induced from $w^r=t$ of $\operatorname{AS}(1/w)$, so the test over $E$ has tame twisting element $t$ and unramified determinant. The residue twist on the larger entry is removed by the same two-primary and odd-order argument, and its unramified multiplier has $m$-th power one. The $(m+1)$-st root extension $v^{m+1}=t/a$ has trivial permutation determinant since fourth-power Frobenius on the roots acts by the square of a permutation after a choice of lift, and the cycles of tame inertia have odd order. The tensor of the symplectic and orthogonal entries is symplectic, so the odd power of its sign is unchanged.

Put $g_0=\gcd(r,m+1)$, $R=r/g_0$, $L=(m+1)/g_0$. In each compositum after restricting the test by Mackey, write $v=A s^R$, $w=B' s^L$ for a uniformizer $s$ and residue constants $A,B'$. Indeed $w^R/v^L$ is a constant whose $g_0$-th power is $a$. Choose $s$ as a product of integer powers of $v,w$ using a Bézout relation for $R,L$. Then $v/s^R,w/s^L$ are powers of that constant. This also proves that the compositum is the Laurent series field $C$ in $s$ over the resulting finite constant extension of $\mathbf F_4$. When $r=m-1$ the gcd is one, there is one summand, the constants are $\mathbf F_4$, and $A^{m+1}a=(B')^r$. All remaining induction constants are raised to $m$, hence disappear by the orthogonal permutation formula of Deligne and quadratic duality. The additive character on $C$ is the absolute trace sign of the constant coefficient by odd tame ramification and residue trace.

Write $b=A^{-1}$ and $d_0=(B')^{-1}$. The tower after extending constants has equations
$$
 y^{m^2}+y=b s^{-R},\qquad Z^2+Z=y^{m+1},\qquad
 \chi=\operatorname{AS}(d_0 s^{-L})
$$
where $\chi$ denotes the test on $C$. The translation subgroup $\mathbf F_m$ is maximal isotropic for the commutator pairing of [Wild-route §5](Wild-route.md). As in §6.2 its abelian preimage has $m$ weight lines permuted transitively by wild inertia. Choose a line. Frobenius on $C$ permutes the lines, so composing with a translation gives a lift preserving this line. On $y^m+y$ this lift acts by addition of a constant $l^m+l$, where $l$ is its translation coordinate. Choose a constant $d$ such that the lift fixes $x=y^m+y+d$, solving $d^{|k_C|}+d=l^m+l$ over the algebraic closure. Then $d^m+d$ is in $k_C$. We obtain
$$
 M=C(x),\qquad x^m+x=b s^{-R}+d^m+d .
$$
Its degree and ramification index are $m$ by valuation and odd $R$. The stabilizer of the chosen line equals $W_M$, by the common inertia stabilizer and chosen Frobenius lift. The representation is therefore induction of a line $\lambda$ from $M$. Its permutation determinant is one by the even affine permutations of §1 applied in dimension $\log_2 m\ge3$. Thus $\lambda|_{C^\times}=1$ and again the desired summand root is $W_M(\lambda\chi_M)/W_M(\chi_M)$ as in §6.2.

The index function from $C$ to $M$ is linear of slope one up to $R$, and of slope $m$ afterwards. This follows by adjoining constants to split the additive equation, whose nonzero translation characters all have pole order $R$. Consequently the two breaks upstairs are $2R$ for $\lambda$ and
$$
 D=R+m(L-R)
$$
for $\chi_M$. The former comes from the original break $(m+1)R/m$.

### 7.2. Localization for $r\le m-3$

Since $m(L-R)>3R$, one has $D>4R$. The coefficient $d_0s^{-L}$ has $M$-valuation $-mL=-(D+1)-\delta_M$, where $\delta_M=(R+1)(m-1)-m$ by the different and trace character. I check that
$$
 \chi_M(1+Z_1)=\psi_M(d_0s^{-L}Z_1)
 \qquad(v_M(Z_1)\ge D-2R).
$$
Choose a monomial uniformizer $\pi=s^i x^j$ by $mi-Rj=1$. Since $x^m=b s^{-R}(1+O_M(\pi^{(m-1)R}))$, there is an expansion $s=b^{-j}\pi^m(1+O_M(\pi^{(m-1)R}))$. As in §6.4 the possible discrepancy is the absolute trace of the residue of $d_0s^{-L}Z_1\,dZ_1/(1+Z_1)$. The correction to the leading monomial of $s^{-L}$ has pole order at most $mL-(m-1)R=D$. This term gives no residue since $2(D-2R)>D$.

For the leading monomial the linear term contributes zero since $mL$ is even. For any series $u$ of constant term one, if $u'/u=\sum_{i\ge1}h_i\pi^{i-1}$, then $h_{2i}=h_i^2$. Indeed expand $u$ successively as a product of $1+c_j\pi^j$ and use geometric series for the logarithmic derivatives of the odd factors. Thus $h_{mL}=h_L^m$. Here $D-2R=m(L-R)-R>L$ since $r\le m-3$. Apply this to $u=1+Z_1$ to see that $h_L=0$. This proves the displayed linearization.

The Tate sum is now supported on arguments in $d_0s^{-L}(1+\mathfrak p_M^{2R+1})$ by averaging over the units in the displayed formula. The twisting line $\lambda$ is one there by its conductor and restriction to $C^\times$. Hence the ratio is one in each summand.

### 7.3. The last odd rank $r=m-1$

Here $R=r$, $L=m+1$, $D=3m-1$, and $k_C=\mathbf F_4$. Put $\pi=sx$. As in §6.3 the equation for $x$ gives
$$
 s=b^{-1}\pi^m(1+b^{-r}\pi^{r^2}+O(\pi^{mr})),\qquad
 x=b\pi^{-r}(1+O(\pi^{r^2})).
$$
I first show that on $1+\mathfrak p_M^{m+1}$ the only digit seen by $\lambda$ through index $2r$ is the final one, namely
$$
 \lambda(1+\textstyle\sum_{i=m+1}^{2r} X_i\pi^i)
 =\Psi_4(\sqrt b\,X_{2r}).
$$
As in §6.3 pass to a finite unramified extension $M'$ containing the constants needed, then to $N=M'(y)$ with $y^m+y=x+d$. The square of the weight character on inertia is $\operatorname{AS}(x+d)$, from the polynomial $\sum_{i=0}^{\log_2 m-1}y^{2^i}$ and the translation-square sign $\operatorname{Tr}_{m/2}(l^{m+1})=\operatorname{Tr}_{m/2}(l)$ on $l\in\mathbf F_m$. Pairing at index $r$ and squaring units gives the final digit as claimed.

For $m+1\le i<2r$ put $j=r+m(i-r)$, and $\tau=\pi y$. Then $\tau$ is a uniformizer of $N$ with
$$
 \tau^m+\pi^{m-1}\tau=\pi^m(x+d)=b\pi(1+O(\pi^r)),\qquad
 y=b\tau^{-r}(1+O(\tau^{r^2})).
$$
The character upstairs on inertia is $\operatorname{AS}(y^{m+1})$. It is trivial on $1+B\tau^j$ for any residue $B$. Indeed the next term after the initial pole of order $m^2-1$ has pole at most $2r<j$. No positive multiple of $j$ equals $m^2-1$ since the multiplier would have to be $1$ modulo $m$, while $3m-1\le j<m^2-1$.

For precision, the norm here satisfies
$$
 N_{N/M'}(1+B\tau^j)\equiv1+B b^{i-r}\pi^i\bmod\pi^{2r+1}.
$$
The conjugates are $\tau+l\pi$, $l\in\mathbf F_m$. In the trace of their $j$-th powers the first surviving binomial term is $\tau^{j-r}\pi^r$ since $j\equiv m-1\bmod m$ and $\sum_l l^r=1$. This gives the asserted term since $j-r=m(i-r)$. Both later terms and the correction from $\tau^m=b\pi(1+O_N(\tau^{r^2}))$ have valuation in $\tau$ at least $mi+r^2>2mr$. For the elementary sum of order $2\le l_0<m$, every term after collecting powers is a scalar times $\tau^{l_0 j-t_0}\pi^{t_0}$ with $t_0$ a positive multiple of $r$. This follows by scaling the translation labels by $\mathbf F_m^\times$ and the vanishing of $\binom m{l_0}$ in characteristic two. The least valuation $l_0 j+t_0 r$ occurring must be divisible by $m$, since the sum is in $M'$ and these valuations are distinct for distinct $t_0$. Thus $t_0/r\equiv l_0\bmod m$, so this valuation is at least $l_0(j+r^2)=l_0 mi>2mr$. The order-$m$ term has valuation $mj>2mr$ too. This proves the norm congruence. Surjectivity of the unramified trace proves the zero digits, since all higher terms in that unramified norm start at $2i>2r$.

Finally average the two Tate sums over $1+\mathfrak p_M^{2r+1}$. The linearization argument of §7.2 applies there since $2(2r+1)>D$ and $2r+1>L$. The remaining arguments are $d_0s^{-L}(1+P)$ with $P=\sum_{i=m+1}^{2r}X_i\pi^i$. Put $C_0=d_0 b^{m+1}$. The common phase relative to $P=0$ is
$$
 \Psi_4\left(C_0 X_{m+1}^{m}
  +C_0 b^{-r}\sum_{\substack{m+1\le i<j\le2r\\i+j=3m-1}}X_iX_j\right).
$$
Indeed $h_{mL}=h_L^m$ gives the first term. The first correction to $s^{-L}$ picks the coefficient of $P\,dP$ of index $3m-1$ in logarithmic indexing. The index is odd, so each unordered pair occurs once. Higher powers cannot contribute by $3(m+1)>3m-1$, and all subsequent corrections have pole order at most $2m$. The extra numerator factor is $\Psi_4(\sqrt b X_{2r})$.

All pairs except $(m+1,2r)$ cancel between the two sums, with nonzero common factors by additive orthogonality. Summation over $X_{2r}$ forces $X_{m+1}=\sqrt b\, b^r/C_0$ in the numerator and zero in the denominator. Thus the ratio is $\Psi_4(C_0(\sqrt b\, b^r/C_0)^m)$. Its argument simplifies to
$$
 d_0^{1-m} b^{1-m/2}=d_0^{1-m} b^{m+1}=a,
$$
since $b^3=1$ and $A^{m+1}a=(B')^r$. This proves the stated generalization. Together with §6 this handles every odd test in the intervening interval. These arguments leave even tests of Swan one in that interval untreated when such ranks occur.
