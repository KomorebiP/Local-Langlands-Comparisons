# The twelve quartic towers and transfer of the simple-character digits

30 December 2026 · Arithmetic calculation for review

Use $E,k=\mathbf F_4,\Psi$ and the parameters $a,c,\ell$ of [S6p-upper-two](S6p-upper-two.md), with $\Psi$ the absolute trace sign. For $R_{r,e}$ of [S6-two §3](S6-two.md), $r\in k^\times$, $e\in k$, I obtain
$$
 \boxed{a=0,\qquad c=r^2,\qquad \ell(z)=\Psi(r^2e z)\quad(z\in k).}   \tag{1}
$$
These are also the digits of its length-one transfers with the corresponding prime and residue identification. Tame twists do not change the digits. In §§1–2 I calculate the labels in equal characteristic. In §3 I use tests below level one to transport all the digits, including those of the monomial quartics.

## 1. A line for the symplectic tower

Over $E=k((t))$ take the constant-coefficient sign. Let $U=k((v))$ with $v^5=t$. The tower equations are
$$
 y^{16}+y=r(v^{-3}+e v^{-8}),\qquad Z^2+Z=y^5+r^2e v^{-5}.
$$
In enlarged constants choose $d_0^4+d_0=1$, $q^2+q=d_0$ and set
$$
 X=y^4+y+d_0,\qquad Y=y+y^2+q .
$$
Over $U$ put $N=U(X)$, so $X^4+X=r(v^{-3}+e v^{-8})+1$. The cyclic quartic over $N$ defined by
$$
 Y^2+Y=X,\qquad S^2+S=XY+r^2e v^{-5}
$$
supplies a line with the required central sign. Indeed $y^5+(y^4+y)(y+y^2)$ reduces to $y$ modulo Artin–Schreier differences. The remaining linear terms in $y^5+XY$ give total coefficient
$$
 1+d_0+\sqrt{d_0}+q+q^{1/4}
 =1+d_0+d_0^{1/4}=0
$$
after including that first $y$. Thus over enlarged constants $S$ differs from $Z$ by a polynomial in $y$. The central extension is nontrivial by S6-two §3.1. The involution of the first equation lifts by $S\mapsto S+Y$ and has order four.

Write $x=X+re v^{-2}$, so $x^4+x=r v^{-3}+re v^{-2}+1$. This proves total ramification of $N/U$ of degree four and break three, with regular translations by $k$. The subgroup fixing $X$ on projective translations is the maximal isotropic subspace $k\subset\mathbf F_{16}$. A faithful character of the cyclic quartic restricts to a weight of the abelian preimage with nontrivial central sign. Its induction therefore gives the tower on inertia by nondegeneracy of the commutator pairing. Absorb an unramified shift in this line $\lambda$ so that
$$
 R_{r,e}|_U=\operatorname{Ind}_{N/U}\lambda .
$$
Its values on units do not depend on that shift. Since the permutation determinant is trivial and the tower is symplectic, $\lambda|_{U^\times}=1$. Its break is $3+4(15/4-3)=6$.

Choose $\pi$ by $x=r\pi^{-3}$ with $h=\pi^4/v$ of leading unit one. The residue of $x v$ gives the leading choice of prime after dividing by $r$, and the remaining cube root on principal units is unique. Then
$$
 h^3+e\pi^4 h^2=1+\pi^9+r^{-1}\pi^{12},\qquad
 \frac{\mathrm dt}t=\frac{\mathrm dv}v=\pi^8 h^{-3}\,\mathrm d\pi .
$$
The square of $\lambda$ on units is $\operatorname{AS}(X)$, of reduced leading pole $r\pi^{-3}$. Thus
$$
 \lambda(1+z\pi^6)=\Psi(r^2z)\quad(z\in k).
$$
The Tate argument $r^2\pi^{-15}$ gives this last digit. Hence for a tame $\theta$ of $E$ trivial at $t$ the root ratio on $U$ is $\theta(r^{-40})$. Indeed the exterior norm uses four conjugates of the constant, the leading residue of $N_{N/U}\pi/v$ is one, and the fifth power is the norm on residue lifts to $E$. Tame restriction raises the original root ratio to its fifth power since both exponents agree and the permutation determinant is unramified. The ratio on $E$ is $\theta(c^{-4})$ by [S6-top §2](S6-top.md). This gives $c=r^2$ since $k^\times$ has order three. Also $a=0$ by [S6p-upper-two §2](S6p-upper-two.md).

## 2. First unit values in equal characteristic

Use the quadratic line $\chi_d=\operatorname{AS}(d/t)$ on $E$ for each $d\in k^\times$. Write
$$
 G=\frac{W_E(R_{r,e}\chi_d)}{W_E(\chi_d)^4}.
$$
This is a sign by duality. The same tame comparison raises $G$ to its fifth power. Over $U$ the denominator is one by duality, and the numerator is $W_N(\lambda\,\operatorname{AS}(d v^{-5}))$ with induction constant one. To check the latter, the three nontrivial permutation lines are $\eta_b=\operatorname{AS}(b(r v^{-3}+re v^{-2}+1))$, $b\in k^\times$. Each has break three and linearizer $br v^{-3}$ on depth two. In fact the second digit is trivial by squaring, the third is the trace sign with coefficient $br$, and the additive character reads the constant coefficient. Its Tate sum therefore leaves the unit one modulo depth two, with trivial additive value. The exterior factor is $\eta_b(v)^3=\Psi(b)$ by the constant term in the Artin–Schreier symbol. Their product is one since the three nonzero elements sum to zero.

Here are the needed first digits of the cyclic character. Put $p=re$ and set
$$
 g=p^2\pi^{-4}+p\pi^{-2}+p^2\pi^{-1},\qquad
 D=Y+g,\quad A=X+g^2+g,\quad T=r^2 e v^{-5}+Xg+g^2 A.
$$
Then $D^2+D=A$ and the central right hand side reduces to $AD+T$, using $(g^2+g)D\sim g^2A$. I use these expansions:
$$
 \begin{aligned}
 h&=1+e\pi^4+e^2\pi^8+\pi^9+r^{-1}\pi^{12}+O(\pi^{16}),\\
 A&=r\pi^{-3}+p^2\pi^{-1}+p e^2+O(\pi^8),\\
 T&\sim r^2e\,\pi^{-5}+\text{terms of pole order below five}.
 \end{aligned}
$$
For a direct check of the last line, the possible orders above four in $v^{-5}=\pi^{-20}h^5$ are $20,16,12,11,8$, with coefficients $1,e,e^2,1,r^{-1}$. The products $Xg,g^2A$ have possible orders above four only at $12,11,10,9,8,7,5$ by substitution. The coefficients cancel at $11,9,7$ in $T$. At orders $20,10,5$ they are $r^2e,p^2,p$, respectively, giving the displayed reduced coefficient by two square roots at twenty and one at ten. The other even poles reduce below five.

For $z=b\pi^5$ with $b\in k$, the norm $1+z+z^2 A$ of $1+zD$ agrees with $1+z$ through depth six. The norm and logarithmic residue calculation of [S5-Hc §2](S5-Hc.md) gives
$$
 \lambda(1+z)=\Psi\left(\operatorname{Res}_{\pi}
 \frac{(A+T)\mathrm dz + T z^2\mathrm dA + A^2 z\,\mathrm dz + A z\,\mathrm dA}
 {1+z+z^2 A}\right)
 =\Psi(r^2 e b).
$$
Use the reduced $T$ here. Only its fifth pole against $\mathrm dz$ contributes. The coefficient of $\pi^{-6}$ in $A\,\mathrm dA/\mathrm d\pi$ vanishes by the displayed expansion.

The other line $\alpha=\operatorname{AS}(d v^{-5})$ has break eleven. Its reduced pole terms of order at least five are $d\pi^{-11}+d\pi^{-5}$ since $d^{1/4}=d$. Take the Tate argument $C=d v^{-5}$ of valuation $-20$. The exterior factor is trivial by $\lambda|_{U^\times}=1$ and the even degree for $\alpha$. Since
$$
 C\,\mathrm dt/t=\pi^{-12}d h^2\,\mathrm d\pi,
$$
averaging on depth six leaves $V=1+(r^2/d)\pi^5$ modulo $\pi^6$. Indeed the digit coefficients at $11,\ldots,6$ are $d,0,0,0,0,r^2$. The additive value is one by the zero coefficient of degree eleven in $Vh^2$. The logarithmic residue of $\alpha$ at $V$ gives $\Psi(r^2)$, and $\lambda(V)=\Psi(r e/d)$. Hence
$$
 G=G^5=\Psi(r^2+r e/d).
$$
The rank-four line identity of [S6p-upper-two §6](S6p-upper-two.md) gives $G=\ell(c/d)^{-1}\Psi(c)$. As $c=r^2$ these values give (1).

## 3. Transport with probes strictly below one

Here let $A_0$ be any quartic parameter of Swan three over $E$, with label $a,c,\ell$ over the equal-characteristic field. I show these three data agree on transfer with the same residue field and prime convention. Only finished representations and tensors of break strictly below one are transferred. Use [Česnavičius–Imai §§2.4–2.11](https://arxiv.org/pdf/1504.02546#page=4) as in [Dyadic §4](Dyadic.md). In particular tame characters trivial on the prime keep their residue labels under this convention, using tame roots of the prime. The standard tame ratios determine $c$.

For $d\in k^\times$ take the determinant-one rank-two Swan-one test of label $d$, with dual split polynomial $Z^2-[d]/t$. Its label is preserved by the tame ratios, and a possible unramified sign is immaterial at pair exponent six. By [S6p-lower-two §1](S6p-lower-two.md) the quotient by $W(A_0)^2$ gives $\Psi(da/c)$ for every $d$. Thus $a$ is preserved by trace duality.

To read $\ell$ take the three cyclic tame cubics
$$
 T_b=E(w),\qquad w^3=t/[b],\qquad b\in k^\times.
$$
They correspond under transfer by the Eisenstein description of [Česnavičius–Imai §2.5](https://arxiv.org/pdf/1504.02546#page=4). Choose $\omega^2+\omega+1=0$ in $k$ and a conductor-three line $\beta$ on $T_b$ trivial on $w$ and on residue lifts, with
$$
 \beta(1+w)=-1,\qquad \beta(1+[\omega]w)=i,\qquad
 \beta(1+[x]w^2)=\Psi(x).
$$
These choices are compatible by squaring, and determine the character on units. The induced cubic $B_b$ has determinant one, break $2/3$ and root $-i$. For the root, the cyclic cubic induction constant is one by duality of the two inverse permutation lines of order three. The Tate sum with argument $w^{-2}$ is
$$
 \frac{\beta(w)^2}{2}\sum_{x\in k}\beta(1+[x]w)^{-1}.
$$
Indeed the trace of the negative powers $w^{-1},w^{-2}$ is zero and the second digit cancels against the additive sign. The trace additive character on residue units is $\Psi$. The first-digit function has polarization $\Psi(xy)$ by multiplying the units, also in mixed characteristic since $v_{T_b}(2)\ge3$. Thus its values at $0,1,\omega,\omega^2$ are $1,-1,i,i$.

These test choices really correspond. The transferred line induction retains its field and has inducing break two. Its second digit can be normalized to $\Psi$ by conjugating $w$ by a cube root of unity, since squaring permutes the three nonzero multipliers. The determinant forces trivial residue character and $\beta(w)^3=1$. The normalized sum above without the exterior factor is one for first value $+1$ at $1+w$, and $-i$ or $i$ for first value $-1$ according as the value at $1+[\omega]w$ is $i$ or $-i$. Thus the preserved root $-i$ forces $\beta(w)=1$ and the indicated unit choices.

Finally apply the tame cubic calculation of [S6p-lower-two §§3–4](S6p-lower-two.md) over $E$. The descent and probe argument is unchanged for $w^3=t/[b]$. The trace sends $wO_{T_b}$ into $tO_E$, the coefficient $[x]^{-1}/t$ for the higher probes is unchanged, and the three conjugates still act by multiplication of $w$ by cube roots. Comparing the test $B_b$ with the trivial inducing line gives
$$
 \frac{W_E(A_0 B_b)}{W_E(A_0)^3}
 =\ell(b^2)^{-1}\,
 \beta\left(1+\left[\frac{ab+1}{c}\right]w
              +\left[\frac{a^2 b^2}{c^2}\right]w^2\right)^{-1}.
$$
Indeed the first principal unit has norm $1+[b]^2t^{-2}B^{-3}$ for $B=[c]u^{-3}$, so its only relevant digit is $b^2$ since the third digit acts trivially. In the reverse unit the terms of orders one, two and four of the polynomial in $-w^{-2}$ contribute, using $t=[b]w^3$ and $b^3=1$. The constant and frame terms are trivial as in S6p-lower-two §4. All correction factors are now fixed under transfer. Squaring permutes $k^\times$, so all three values of $\ell$ agree, proving the assertion in either characteristic.

