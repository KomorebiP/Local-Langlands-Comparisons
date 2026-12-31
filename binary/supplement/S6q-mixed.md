# Mixed quartic pairs at Swan six

30 December 2026 · Arithmetic proof with finite calculations for review

I treat the two cross terms of the equal-level comparison at rank eight. On the unramified quadratic field $E$ these are a quartic tower against a quartic induced from a line, in either order. I use the equations of [S6-two](S6-two.md) and [S6p-tower](S6p-tower.md). First work over $E=k((t))$, $k=\mathbf F_4$, with additive character given by the absolute sign $\Psi$ of the constant coefficient. Write $\omega^2+\omega+1=0$, $\operatorname{Tr}$ for absolute residue trace and $\mathrm i=\sqrt{-1}$.

## 1. Result for distinct last characters

Write $R=R_{r,e}$ for a symplectic tower, and $M_j=\operatorname{Ind}_{K_j/E}\beta$, where $K_j=E(u)$ with $u^4=t(1+ju)$. Use $j,r\in k^\times$, $e\in k$. For the monomial take $\beta$ trivial on residue units, of break two with
$$
 \ell(x)=\beta(1+xu),\qquad
 \beta(1+xu^2)=\Psi(hx),\qquad h\in k^\times.
$$
In this section choose $\beta(t)=1$, equivalently $\beta(u)^4=\ell(j)$, to center the monomial. The permutation determinant is trivial. I obtain the following roots for $W_E(R\otimes M_j)$.

* If $r=1$, $e=0,1$ and $c=h/j\ne1$, then
$$
 \ell(c^2j)^{-1}(-1)^{e\operatorname{Tr}(cj)} .                     \tag{1}
$$
* If $c=r^2\ne1$ and $M_j$ is the restriction of a centered $C_\pm$, then $j=h=1$, $\ell(1)=-1$ and $\ell(\omega)=\mp\mathrm i$. The answer is
$$
 -\ell(\omega)(-1)^{\operatorname{Tr}(e)} .                          \tag{2}
$$
Indeed the value of $\ell(\omega)$ is the norm pullback value in [S6-two §7](S6-two.md). The two primitive digits $\omega,\omega^2$ give the same value there.

These expressions are independent of further centered lifts since the pair Swan on $E$ is twelve. In either case a residue twist $\tau$ of the large entry, trivial on $t$, multiplies the answer by $\tau(c)$. In fact the two leading coefficients are $c,1$, so their sum is $c^2$. The last scalar is that of the tower with coefficient $c^2$ by S6-two §§3,4,7. Apply the triple tensor argument of [S6q-towers §1](S6q-towers.md) with dimensions sixteen and four. Its tame ratio is evaluation at $(c^2)^{-4}=c$. The ground root equals this $E$-root by induction, with unramified induction constant to the sixteenth power.

These are precisely the mixed entries of [S6q-matrix (2)](S6q-matrix.md). In the first case the matrix data are $a=j$, $b=0$, $m=(-1)^e$. In the second they are $a=0$, $b=1$, $m=\ell(\omega)$ and the large tower's unit at $c^2$ is $\Psi(c e c^2)=\Psi(e)$. It is the monomial unit that occurs in (1).

## 2. Turning the product into one line

Use $U=E(v)$, $v^5=t$, and the quartic $N/U$ and line $\lambda$ of S6p-tower §1. Thus $R_U=\operatorname{Ind}_{N/U}\lambda$, $\lambda|_{U^\times}=1$, and $N/U$ has a single permutation jump three. Write its prime $\pi$ and series $H$ as
$$
 H=\pi^4/v,\qquad H^3+e\pi^4H^2=1+\pi^9+r^{-1}\pi^{12},\quad
 H(0)=1,\qquad \frac{\mathrm dt}t=\pi^8 H^{-3}\,\mathrm d\pi .
$$
The quartic $K_j U/U$ has permutation jump $5/3$. Its Galois closure has wild translations of order four with a transitive tame action on the three nonzero translations. These facts follow by tame restriction of S6-two §4. On restriction to $N$ the jump remains $5/3$ with regular wild translations, by the index change below three. For example the wild subgroup at three is already trivial on the monomial cosets and surjects onto the translations of $N/U$. Multiplying by it shows that the full monomial translations are attained in the kernel of the action on $N$. Thus $L=NK_j$ is totally ramified of degree sixteen over $U$, of degree four over $N$ and twenty over $K_j$. Over $K_j U$ the extension $L$ has jump $4\cdot3-5=7$.

By restriction and the tensor induction formula the pair over $U$ is induction from $L$ of
$$
 \gamma=(\lambda\circ N_{L/N})(\beta\circ N_{L/K_j}).
$$
The induction constants are one. For $N/U$ and $L/N$ the permutations preserve a real form and have determinant one. In the latter case translations and multiplication by cube roots are even, and Frobenius fixes the constants $k$ of the translation group. Apply [Deligne (1.4)–(1.5)](https://publications.ias.edu/sites/default/files/Number26.pdf#page=3) after subtracting the dimension. The different exponent of $L/U$ is $4\cdot12+8=56$. The trace additive conductor ideal on $L$ therefore has exponent $16-56=-40$. A line of break $n$ on $L$ adds $56+1-16=41$ upon induction in the Swan convention. For distinct leading characters the required $n$ is $5\cdot12-41=19$.

The root on $U$ is the fifth power of the root on $E$ by tame twisting with the permutation of $U/E$, which has trivial determinant. To justify extracting this power, the desired root without $\tau$ has two-power order. Over $K_j$ the rank-four restriction of the tower has break two and scalar last action. Remove that action with a line $\delta$ of break two. Such a line exists by the invariant last-character bound as in [S5-unit §8.1](S5-unit.md). Then $R|_{K_j}\delta^{-1}$ has smaller level, determinant $\delta^{-4}$ and $\delta\beta$ still has break two. One may take $\delta(u)=1$ and trivial residue character, so $\delta^4=1$. By [Deligne–Henniart 4.2](https://publications.ias.edu/sites/default/files/Number43.pdf#page=20) the quotient by $W_{K_j}(\delta\beta)^4$ has two-power order. This line root itself has two-power order. Its exterior factor has such order and the middle sum over four residue values is a Gaussian integer of modulus two divided by two, since the principal values have fourth powers one. Induction back gives the assertion. Thus any fourth root found on $U$ is already the original root on $E$.

## 3. Field and character arithmetic

Here are the finite operations used in [S6q_mixed.py](S6q_mixed.py). All series computations are over $k$. Put $z=u/\pi^5$ and
$$
 \rho=(z+1+e\pi)/\pi,\qquad
 \rho^4=\frac{H^{-5}+1+e\pi^4}{\pi^4}
             +j\pi H^{-5}(1+e\pi+\pi\rho).
$$
Indeed $z^4=H^{-5}(1+ju)$. Since $H=1+e\pi^4+O(\pi^8)$, this equation for $\rho$ is Eisenstein of degree four over $N$. Thus $\rho$ is a prime of $L$ and $\pi=j^{-1}\rho^4+\cdots$. For series inversion the first summand on the right has order at least four in $\pi$. Solving for the second term and dividing by the unit times $j$ gives a contracting iteration for $\pi$ as a series in $\rho$. The iteration for $H$ first divides its defining equation by $H^2$, and also contracts. The script verifies both fixed points at the required precision. It keeps $\pi,u$ through powers below 85 of $\rho$, enough even for the prime norms in §5, computed modulo $\rho^{80}$.

On $K_j$ the values of $\beta$ are specified by the two exponents $p,l$ on $\mathrm i$ for $\ell(1),\ell(\omega)$ and the second digit $h$. They satisfy $p\equiv\operatorname{Tr}(h)$ and $l\equiv\operatorname{Tr}(h\omega^2)$ modulo two. For the tower units use the reduced equations $D^2+D=A$, $S^2+S=AD+T$ from S6p-tower §2. The algorithm uses the following rules modulo $\pi^7$.

1. On squares of principal units use $\lambda^2=\operatorname{AS}(A)$ evaluated by the logarithmic residue. On $1+b\pi^5$ use $\Psi(r^2 e b)$.
2. At depths one and three try the two possible square roots on each of the generators with $b=1,\omega$. For $z_0=b\pi^d$, $2\le d\le6$, retain only the choices satisfying
$$
 \lambda(1+z_0+z_0^2 A)
 = \Psi\left(\operatorname{Res}_{\pi}
 \frac{(A+T)\mathrm dz_0+Tz_0^2\mathrm dA+A^2z_0\,\mathrm dz_0+
 A z_0\,\mathrm dA}{1+z_0+z_0^2 A}\right).
$$
This is the norm of $1+z_0D$ and the same trace calculation as in [S5-Hc §2](S5-Hc.md). The line exists by S6p-tower. Exactly two candidate tables survive, mutually inverse. Both yield the same final answer, so a choice of cyclic generator is unnecessary.
3. To evaluate a principal unit, divide successively by $1+b\pi^d$ for $b=1,\omega$ according to the bits of the current digit. Compute the two norms on $L$ by multiplication determinants in the respective bases $1,\rho,\ldots,\rho^{d-1}$ with $d=4,20$. The elements $\pi^s\rho^a$ for $0\le s<7$, $0\le a<4$ have distinct leading orders $0,\ldots,27$. Similarly the $u^s\rho^a$ for $s<3$, $a<20$ have orders $0,\ldots,59$. Triangular elimination therefore computes the two determinants at exactly the needed precision.

## 4. The single surviving unit

Take the Tate argument $C=\pi^{-15}$ of $L$-valuation $-60$. Its exterior value under $\gamma$ is one. Indeed $\lambda(\pi^{60})=\lambda(H)^{15}=1$ since $H$ through depth six is $1+e\pi^4$, a fourth power to this precision. The norm of $\pi$ to $K_j$ belongs to $E$ since $N$ and $K_j$ are linearly disjoint over $E$, and $\beta|_{E^\times}=1$ by the centering and unit conventions.

Write $C\,\mathrm dt/t=\rho^{-20}J\,\mathrm d\rho$ with $J$ a unit, computed using $\pi^{-7}H^{-3}\pi'(\rho)$. Determine $G$ modulo $\rho^{10}$ by
$$
 \gamma(1+b\rho^d)=\Psi\left(b[\rho^{19-d}]G\right),\qquad
 10\le d\le19,\quad b\in k.
$$
The upper unit subgroup is additive at this precision. The trace pairing is perfect, so averaging the Tate sum on depth ten leaves the single class $V=G/J\bmod\rho^{10}$. The surviving contribution, after normalization, is
$$
 \Psi\left([\rho^{19}]VJ\right)\,\gamma(V)^{-1}.                     \tag{3}
$$
The count is $3\cdot2\cdot2\cdot4=48$ choices of $(j,c,e,\ell)$ for (1), and $2\cdot4\cdot2=16$ choices of $(r,e,\pm)$ for (2). The script evaluates (3) for all 64 choices and both tower characters. The answers in exponents on $\mathrm i$ are respectively $-\log_{\mathrm i}\ell(c^2j)+2e\operatorname{Tr}(cj)$ and $2+2\operatorname{Tr}(e)+l$, proving (1) and (2) by finite calculation. These counts include both Frobenius labelings and omit the freely specified residue twist, whose effect was proved in §1.

All final pairs have levels below one. The line calculation was done solely in characteristic two. The transfer of the completed formulas uses [Dyadic §4](Dyadic.md) and the identification of the digits in S6p-tower §3.

## 5. The mixed pairs with a drop to 22

Now suppose $r=1$ and $h=j$. These calculations give **arithmetic targets**. No split comparison for them is used here. Write $M_j^0$ for the raw monomial with $\beta(u)=1$, trivial on residue units. The product has Swan eleven over $E$ by [S6-two §5](S6-two.md). Define
$$
 G_j(\ell)=
 \begin{cases}
 1&\ell(j)=1,\\
 \ell(\omega)&\ell(j)=-1,\ j=1,\\
 \ell(1)&\ell(j)=-1,\ j\ne1 .
 \end{cases}
$$
Then $G_j(\ell)=W_E(M_j^0)$ and the mixed quotient is
$$
 \frac{W_E(R_{1,e}\otimes M_j^0\otimes\tau)}
      {W_E(R_{1,e})W_E(M_j^0)}
   = G_j\big(x\mapsto\ell(x)\Psi(e x)\big)\ \tau(j^2).               \tag{4}
$$
The denominator is unchanged if $\tau$ is put on either one of its two factors by the tame rule with label one.

Here are the details for checking (4) with [S6q_mixdrop.py](S6q_mixdrop.py). Use the same fields as in §2, now at break $5\cdot11-41=14$ on $L$. For the raw monomial the argument $u^{-3}$ and differential $j\,\mathrm du/(1+ju)$ give
$$
 W_E(M_j^0)=2^{-1}\sum_{x\in k}\ell(x)^{-1}\Psi(1+j^2 x).
$$
Evaluating the four terms gives the displayed $G_j$. The determinant of the quartic permutation is one, so the induction constant is one by Deligne. On $N$ use $\pi^{-15}$ and the line $\lambda$ of break six as in §2. On $L$ use $\rho^{-55}$, with differential unit now $J(\pi/\rho^4)^{15}$. In each of the three sums of even break $n=2,6,14$ form $G$ as in §4 at depths $n/2+1,\ldots,n$, replacing $19$ by $n$. For differential unit $J_0$ the surviving units are
$$
 V=G/J_0+b\,\varpi^{n/2},\qquad b\in k,
$$
where the first term is truncated before depth $n/2$ and $\varpi$ is the given prime. Sum the four contributions as in (3) at coefficient $n$ and divide by two. The numerator has the additional exterior factor from the two norms of $\rho$ to powers 55. Compute $N_{L/N}\rho/\pi$ through depth six and $N_{L/K_j}\rho/u$ through depth two by reducing $\rho^4$ and $\rho^{20}$, respectively, on the bases of §3. The constant coefficient in each reduction gives the prime norm, since the characteristic is two. The unrecorded $\lambda(\pi)$ cancels in the quotient to exponent $55-15=40$, since $\lambda(\pi)^4=\lambda(H)=1$. The factor $\beta(u)$ is one.

The untwisted calculation over $U$ is thus the phase of the first sum on $L$ divided by the sum on $N$ and by $G_j(\ell)^5$. For $\tau$ the factor on the numerator is $\tau(j^2 d)$ where $d$ is the common leading residue of $V$ for the sum on $L$. Indeed $t\sim j\rho^{80}$, so $N_{L/E}(\rho)/t$ has residue $j^2$, and the contribution is $\tau((j^2)^{55}d^{-80})$. On descent take its square, the inverse of the fifth power on cubic roots.

For the untwisted fifth power there is no fifth-root ambiguity. Restrict $R_{1,e}$ to $K_j$ and multiply by $\beta$. The resulting rank-four entry has Swan seven since induction to $E$ adds four. It has sole break $7/4$. Indeed the monomial weights are distinct and transitive at $2/3$ while the tower is scalar. Above $2/3$ both act by scalars, so the product has a single break $11/16$ over $E$ by the Swan calculation. The index $4(11/16)-1=7/4$ is above the quartic permutation jump. Thus the entry is irreducible by integrality. It has determinant one since $\beta^4=1$. By [Ueda Q, Theorem I.1](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=5) and the strict standard integral as in [S6-standard §1](S6-standard.md), its standard root has order divisible only by two and three. Indeed the odd-index totally ramified parameter acts by a character, its fourth power becomes a unit modulo the center, and these units have residue order three and pro-two principal group. The additive phase is a sign, and additive scaling has no effect. The original induction constant disappears to the fourth power. The denominator likewise has order prime to five. Therefore the untwisted fourth root computed upstairs is the original quotient downstairs.

The finite calculation over $4\cdot3\cdot4=48$ choices of $e,j,\ell$ gives $G_j(x\mapsto\ell(x)\Psi(ex))$ in the untwisted ratio and $(j^2 d)^2=j^2$ for the residue argument, with the same results on the two tower choices. This proves (4).

### Reading the normalized targets

Use the conventions of [S6p-assembly §3](S6p-assembly.md). Write $P$ for the binary pair root and $W$ for the centered rank-eight root. Put $Z=G_j(x\mapsto\ell(x)\Psi(ex))$.

* For a large entry from a monomial against $R_i$ put $e=i$. Then $P/W=-Z\tau(j^2)$ since $W_E(R_i|_E)=-1$. The centering shift of the monomial contributes to exponent $11-3=8$, hence is one since $\ell(j)^2=1$.
* For a large entry from a tower against $C_\pm$ put $j=1$ and take the restricted monomial labels of §1. Shift the binary test by the unramified value $w_\pm=\exp(\mp2\pi\mathrm i/16)$. Then $P/W=Z\exp(\pm 2\pi\mathrm i\cdot3/8)$. Indeed $W_E(M_1^0)=\mp\mathrm i$ for the two test labels and the shift contributes $w_\pm^{22}$. The tower centering shift again has eighth power one.

These are the 44 mixed targets in the remaining 22 torsion-two rows. The same length-one transfer applies to (4) and the normalized targets.
