# Recovering the unramified twist in arbitrary rank

Research proof for review, 30 December 2026. Base archive 237f814020d46011038fc15674cab497a4e7a7546f8283744516d482c3429b46. I extend [Tower §§1–3](Tower.md) to parameter fields with a residue extension and arbitrary multiplicity. I use the matrix theory only.

## 1. Statement

Let $\pi$ be an irreducible complex supercuspidal of $\mathrm{GL}_n(F)$ over a nonarchimedean local field, with endo-class $\Theta$ of degree $D$ and ramification index $e$. Use $D=e=1$ for the zero class. Let $t=n/e$. Then $t$ is the number of unramified self-twists, by Bushnell–Kutzko 6.2.5, also stated in [Anandavardhanan et al., Remark 7.7](https://ems.press/content/serial-article-files/32580#page=34). Write $\nu_z$ for the unramified character with value $z$ on a uniformizer. With inertial class and center fixed, the distinct completions are the twists $\pi\nu_z$ for $z\in\mu_n$ modulo $\mu_t$. Identify this quotient with $\mu_e$ by $z\mapsto y=z^t$.

Fix an additive character of conductor ideal $O_F$. For a supercuspidal test $\tau$ of rank $\ell<n$ put $a_\pi(\tau)=a(\pi\times\tau)$. There are no Euler factors for this pair. The unramified shift rule gives
$$
t\mid a_\pi(\tau),\qquad
\frac{\gamma(s,\pi\nu_z\times\tau,\psi)}{\gamma(s,\pi\times\tau,\psi)}
=y^{a_\pi(\tau)/t}. \tag{1}
$$
Indeed all elements of $\mu_t$ are self-twists. Changing the conductor of $\psi$ only adds a multiple of $n\ell$ to the exponent before division.

Use the decreasing-degree simple approximations of §2, ordered here in *increasing* degree
$$
1=D_0<D_1<\cdots<D_h=D,\qquad
1=e_0\mid e_1\mid\cdots\mid e_h=e.
$$
The ramification indices need not change strictly. Denote the corresponding full-degree supercuspidal realizations by $\sigma_i$ on $\mathrm{GL}_{D_i}$. Full degree means that the degree of the parameter field is the representation rank. $\sigma_0$ can be a positive-level character. When $D=1$ there is no nontrivial ambiguity.

**Theorem.** For $1\le B<n$, the number of choices invisible to *all* supercuspidal twists of rank at most $B$ is
$$
\begin{cases}
 e/e_i & \text{for the least }i\text{ with }D_i>B,\\
 1 & B\ge D .
\end{cases} \tag{2}
$$
The kernel in $\mu_e$ is the unique subgroup of that order. Generic twists give the same answer by multiplicativity.

If $e$ is a prime power greater than one, let $j$ be the **last strict increase** of $e_i$ as $i$ increases. The single test $\sigma_{j-1}^\vee$ distinguishes every completion. No lower rank suffices even using all tests together. The rank $D_{j-1}$ divides $n$, is at most $D/2$, and the test has normalized level at most that of $\pi$.

When $n=p^a$ for the residue characteristic $p$, this is a smaller **power of $p$**, possibly one. The discriminating test has Swan conductor at most $\lfloor \operatorname{sw}(\pi)/p\rfloor$. The case $e=1$ needs no test. These bounds concern the unramified choice within one inertial class.

## 2. Local inputs and choice of approximations

Use [Bushnell–Henniart, §§4.2–4.4, 5.1, 5.3 and 5.4](https://arxiv.org/pdf/1510.01528v2#page=16). For ranks $u,v$ define the pair Swan exponent as the ordinary conductor minus $uv$ plus the number of unramified twists identifying the first entry with the dual of the second. Equation (5.4.1) expresses this divided by $uv$ as the structure function $\Phi$ at the endo-class distance, dualizing one argument. The functions coincide from the distance onward. Their slopes away from jumps are reciprocals of simple approximation degrees, hence reciprocals of divisors of the realizing ranks.

Realize each class in degree $d$ equal to its own degree on its parameter field $E$. The ideal chain has period $a=e(E/F)$. Transfer of simple characters and extension of a maximal simple type give supercuspidal realizations. See [Bushnell §§4.1–4.3, 9](https://maths.dur.ac.uk/events/Meetings/LMS/2011/GRAF11/papers/bushnell.pdf#page=10). For $d>1$ write the stratum $[\mathfrak A,b,0,\beta]$. If minimal take $r=b$ and lower representation the trivial character. Otherwise set $r=-k_0(\beta,\mathfrak A)$ and take the equivalent simple approximation $[\mathfrak A,b,r,\gamma]$ of §4.3. Let its degree be $m<d$ and ramification index $a'$. Then $m\mid d$ by the field action, and $a'\mid a$ because its uniformizer translates the chain by $a/a'$ steps. Transfer the approximating character to rank $m$. Continue until degree one.

The first reduction in the [proof of the lemma in §5.3](https://arxiv.org/pdf/1510.01528v2#page=23) at $k=r+1$ gives agreement on $H^{r+1}$ with a full character of the approximation. Thus successive classes $\Theta,\Theta'$ have distance at most $x_0=r/a$. In the minimal case use the distance to zero. Otherwise $r<b$ and the next normalized jump of the approximation, if any, is larger than $x_0$. Before $x_0$ the slopes are $1/d$ and $1/m$. Coincidence of functions above the distance forces distance exactly $x_0$. By continuity
$$
 \Phi_\Theta(x_0)=\Phi_{\Theta'}(0)+x_0/m.
$$
The common slope immediately to its right is $1/m$. At a minimal step the lower function is the identity. The level stays the same at nonminimal steps and drops to zero at a minimal step.

## 3. One step with a residue extension

Let $\rho,\sigma$ be the two realizations above, with ranks $d,m$, indices $a,a'$ and self-twist counts $f=d/a$, $f'=m/a'$. Write $S=\operatorname{sw}(\sigma^\vee\times\sigma)$. Then $f'\mid S$, since an unramified self-twist fixes the epsilon monomial, $f'\mid m^2$, and the Euler correction is $f'$. This includes the character case.

For any test $\tau$ of rank $\ell<d$ put $x=\mathbb A(\Theta,\Theta_{\tau^\vee})$. A value $x<x_0$ would require slope $1/d$ in an interval for the test and hence $d\mid\ell$. For $x>x_0$ its distance to the lower class is also $x$ and the Swan conductor scales by $d/m$. For $x=x_0$ the right slope forces $m\mid\ell$. Consequently
$$
\frac{a_\rho(\tau)}f =
\begin{cases}
a\ell+\dfrac a{a'}\dfrac{\operatorname{sw}(\sigma\times\tau)}{f'} & x>x_0,\\[5pt]
a\ell+\dfrac{\ell}m\left(\dfrac a{a'}\dfrac S{f'}+r\right)& x=x_0.
\end{cases} \tag{3}
$$
For the first line, the smaller pair has Swan exponent divisible by $f'$ even if $\ell=m$. Its ordinary conductor is divisible by $f'$ by the self-twist shift and the Euler correction is zero or $f'$. For the second line substitute $\Phi_{\Theta'}(0)=S/m^2$ in §2. The test $\sigma^\vee$ realizes that line with $\ell=m$.

Put $b_0=a/a'$. Then
$$
\gcd(r,b_0)=1. \tag{4}
$$
Otherwise a prime divisor of this gcd divides all exponents in (3). The element of that prime order in $\mu_a$ gives two nonisomorphic completions with the same center and every smaller-rank gamma factor. Multiplicativity and [Jacquet–Liu, Theorem 1.3](https://arxiv.org/pdf/1601.03656v3#page=3) contradict this. The argument does not require $a'$ and $f'$ to be relatively prime.

## 4. Induction and the explicit inverse

For $1\le\ell<m$ only the first case is possible and neither pair has an Euler correction. Thus
$$
 a_\rho(\tau)/f=(a/a')\,a_\sigma(\tau)/f'. \tag{5}
$$
Under the surjection $\mu_a\to\mu_{a'}$, $y\mapsto y^{a/a'}$, the old kernel for these tests pulls back to the new one. For $m>1$ the tests of rank strictly below $m$ already separate $\sigma$'s completions by local converse. For $m=1$ there is no lower ambiguity since $a'=1$. The kernel just below rank $m$ therefore has order $a/a'$. At rank $m$ the test $\sigma^\vee$ kills that kernel by (3)–(4). This proves (2) by induction for full-degree realizations.

For general $\pi$ take tests of rank strictly less than $D$. The conductor formula gives $a_\pi(\tau)=(n/D)a_{\sigma_h}(\tau)$ since both share the same endo-class and the Euler corrections vanish. Dividing by $n/e$ yields exactly the exponent for $\sigma_h$ divided by $D/e$. This proves the assertion for arbitrary multiplicity, also for $B\ge D$ since the lower tests already distinguish everything.

If $e$ is a prime power, then at the last strict increase $e_j/e_{j-1}$ contains the prime dividing $e_j=e$. Equations (3)–(4) make the exponent for $\sigma_{j-1}^\vee$ a unit modulo $e$. Subsequent steps with unchanged index preserve it by (5). Its rank is at most $D/2$ by divisibility, and the Swan bound for $n=p^a$ follows from the level bound and $D_{j-1}\le n/p$. For $e$ with several prime divisors the tests at the strict increases jointly suffice by pulling the kernels back successively.

For a reference $\pi$ divide the required gamma value at $1/2$ by the reference value for the distinguishing test. Call the result $u$. If $u\notin\mu_e$ no completion works. Otherwise for $k=a_\pi(\tau)/t$ the unique solution in the prime-power case is $y=u^{k^{-1}\bmod e}$. Any $z$ with $z^t=y$ gives the same class $\pi\nu_z$. Existence of the right inertial class and comparison against other tests are separate problems. One can find a distinguishing test by enumerating normalized representatives modulo unramified twist in the ranks and Swan bound just proved and looking for $\gcd(k,e)=1$.
