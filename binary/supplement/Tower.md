# Which twist rank determines the unramified choice?

Research draft · 30 December 2026

I fix the full simple character in Paper XI and a compatible central character. There are exactly $n=p^d$ supercuspidal completions in this problem. One comparison in rank $n/p$ separates all $n$. Even the full collection of gamma factors in ranks strictly below $n/p$ leaves a nontrivial ambiguity if $d>1$. I give the exact ambiguity at every smaller rank and a version for any totally ramified parameter field of full degree $p^d$.

The argument uses simple types, the Rankin–Selberg conductor formula and the local converse theorem. It works on the representation side alone. The problem of finding the right simple character for a given Weil representation and proving the requisite equalities across the two sides remains.

## 1. Conventions and what is fixed

Let $F$ be a nonarchimedean local field of residue characteristic $p$, with uniformizer $t$ and residue cardinality $Q$. All representations are smooth and complex. A scalar twist of a matrix representation is via the determinant. Write $\mu_a$ for the complex roots of unity of order dividing $a$, and $\nu_z$ for the unramified character with $\nu_z(t)=z$.

Let $\pi$ be supercuspidal of $\mathrm{GL}_n(F)$, $n=p^d>1$. Assume it contains a full simple character $\theta$ of a maximal simple stratum $[\mathfrak A,b,0,\beta]$ with $K=F[\beta]$ totally ramified of degree $n$. The order has period $n$. Write $\mathfrak P=\operatorname{rad}\mathfrak A$.

**Completions.** With this $\theta$ and the central character of $\pi$ fixed, the complete list, without repetitions, is
$$
\pi_z=\pi\otimes(\nu_z\circ\det),\qquad z\in\mu_n.
$$
Indeed the normalizer is $J_\theta=K^\times J^1$ and $J_\theta/J^1=K^\times/U_K^1$. The extended maximal simple type $\Lambda$ restricts to the unique Heisenberg representation of $J^1$ above $\theta$. In the type decomposition the residual representation has rank one. Extensions differ by characters of $K^\times/U_K^1$. Fixing the center kills their ratios on $F^\times$, hence on all residue units because the residue fields coincide. The remaining quotient is cyclic of order $n$ by valuation. A uniformizer of $K$ has determinant of $F$-valuation one, so the indicated twists realize all choices. The classification gives distinct compact inductions for distinct extensions over this fixed character. In particular $\pi$ has no nontrivial unramified self-twist. See [Bushnell, §§4.1–4.3](https://maths.dur.ac.uk/events/Meetings/LMS/2011/GRAF11/papers/bushnell.pdf#page=10) and [§§9.1–9.3](https://maths.dur.ac.uk/events/Meetings/LMS/2011/GRAF11/papers/bushnell.pdf#page=28).

If the entire $\Lambda$, including its value on a uniformizer of $K$, is already fixed, there is **one** such induction. The finite choice above arises when the extension on that generator is still free, or when comparing possible unramified twists of a completed candidate. This distinction also applies to Paper XI's enlarged dyadic inducing spaces, which recover the same representation.

For supercuspidals $\rho,\tau$ of ranks $u,\ell$ write $a$ for the ordinary pair conductor exponent and put
$$
\operatorname{sw}(\rho\times\tau)
 =a(\rho\times\tau)-u\ell+
 \#\{\nu\text{ unramified}\mid \nu\rho\simeq\tau^\vee\}.
$$
Let $c(\psi)$ be signed so the exponent of $Q^{-s}$ in $\epsilon(s,\rho\times\tau,\psi)$ is $a(\rho\times\tau)+u\ell c(\psi)$. Thus $c=0$ for conductor ideal $\mathcal O_F$ and $c=-1$ for conductor ideal $t\mathcal O_F$. For $\ell<n$, both Rankin–Selberg $L$-factors are one and the unramified shift of $s$ gives
$$
\frac{\gamma(s,\pi_z\times\tau,\psi)}{\gamma(s,\pi\times\tau,\psi)}
 =z^{E_\pi(\tau)},\qquad
 E_\pi(\tau)=a(\pi\times\tau)+n\ell c(\psi). \tag{1}
$$
Indeed use $\nu_z=|\cdot|^w$ with $Q^{-w}=z$. The same ratio holds for epsilon values at $1/2$. In particular the additive correction disappears modulo $n$. See [Bushnell–Henniart, §5.4](https://arxiv.org/pdf/1510.01528v2#page=24) and [their conductor convention in §1.2](https://arxiv.org/pdf/1302.4304#page=3). By multiplicativity, indistinguishability against all supercuspidals up to a rank bound implies the same against all irreducible generic tests up to that bound, including nonunitary twists.

## 2. The first change in degree

Write $\Theta_\rho$ for the endo-class of $\rho$, $\mathbb A$ for endo-class distance, $\Phi$ for the structure function, and $\lambda_\rho=\operatorname{sw}(\rho)/\operatorname{rank}(\rho)$ for normalized level. I use the following matrix-side results of Bushnell and Henniart.

* [§§4.2–4.4](https://arxiv.org/pdf/1510.01528v2#page=16) give $\lambda_\pi=b/n$ and continuity and piecewise linearity of $\Phi$. On each open interval off the jumps its slope is the reciprocal of the degree of the approximating field. That degree divides the representation rank, since the field acts on the defining vector space. Above the last jump the slope is one.
* [§5.1](https://arxiv.org/pdf/1510.01528v2#page=21) gives the ultrametric inequality and equality of the two structure functions from their distance onward, using continuity at the endpoint. Unequal levels give distance the larger level. The zero class has level zero, structure function $x$ and distance $\lambda_\rho$ from $\Theta_\rho$.
* [§5.4, (5.4.1)](https://arxiv.org/pdf/1510.01528v2#page=24) gives
$$
\frac{\operatorname{sw}(\rho^\vee\times\eta)}
{\operatorname{rank}(\rho)\operatorname{rank}(\eta)}
 =\Phi_{\Theta_\rho}\big(\mathbb A(\Theta_\rho,\Theta_\eta)\big). \tag{2}
$$
I use the conductor formula before the comparison with Weil representations in §6. To compute $\pi\times\tau$, take $\rho=\tau^\vee$ and $\eta=\pi$ and use symmetry.

Put $\Theta=\Theta_\pi$, $r=-k_0(\beta,\mathfrak A)$ and $x_0=r/n$. Here $0<r\le b$. If $\beta$ is minimal over $F$, set $r=b$, $m=1$, $\sigma=\mathbf1$ on $\mathrm{GL}_1(F)$ and $\Theta'=0$. Otherwise take a simple approximation $[\mathfrak A,b,r,\gamma]$ equivalent to $[\mathfrak A,b,r,\beta]$. Write $m=[F[\gamma]:F]<n$. This is a divisor of $n$. It is totally ramified since its units stabilize the complete chain and the residue field acts on a one-dimensional graded piece. Indeed a uniformizer of the field shifts the chain positively, so its maximal ideal acts by zero there.

For this approximation there exists a full simple character for $\gamma$ agreeing with $\theta$ on the common $H^{r+1}$. This is the first reduction in the [proof of the lemma in §5.3](https://arxiv.org/pdf/1510.01528v2#page=23), with $k=r+1\le b$. Transfer that character to the rank-$m$ realization on $F[\gamma]$ itself, using Bushnell–Kutzko, Theorem 3.6.14. Its parameter field is now of full degree, the character is maximal, and §4.3 of Bushnell above gives a supercuspidal completion $\sigma$. Write $\Theta'=\Theta_\sigma$. If $\gamma$ is scalar this can be a positive-level character of $F^\times$. Its structure function is still $x$ by the slope rule and continuity. Only the minimal case uses the trivial character by convention.

I claim
$$
\mathbb A(\Theta,\Theta')=x_0,\qquad
\Phi_\Theta(x_0)=\Phi_{\Theta'}(0)+x_0/m. \tag{3}
$$
Agreement on $H^{r+1}$ gives distance at most $x_0$. In the minimal case this follows directly from the distance to zero. On $(0,x_0)$ the slopes are $1/n$ and $1/m$ respectively, since the least normalized jump of the approximation, if present, is strictly greater than $x_0$ by §4.3. A smaller distance would force equality on an interval with unequal slopes. This proves the equality of distances and then the second identity by continuity. Immediately to the right of $x_0$ the common slope is $1/m$.

## 3. The optimal detector within these completions

**Proposition.** For every supercuspidal $\tau$ of rank $\ell<n$, let $x=\mathbb A(\Theta,\Theta_{\tau^\vee})$ and $S_\sigma=\operatorname{sw}(\sigma^\vee\times\sigma)$. Then $x\ge x_0$ and
$$
\begin{aligned}
x>x_0\quad &\Longrightarrow\quad
 \operatorname{sw}(\pi\times\tau)=\frac nm\operatorname{sw}(\sigma\times\tau),\\
x=x_0\quad &\Longrightarrow\quad m\mid\ell,\qquad
 a(\pi\times\tau)=n\ell+\frac nm\frac{\ell}{m}S_\sigma+\frac{\ell}{m}r.
\end{aligned} \tag{4}
$$
Moreover $p\nmid r$. Consequently $\sigma^\vee$ of rank $m$ separates all $n$ choices by a single epsilon value. All tests of smaller rank together fail to separate them.

**Proof.** If $x<x_0$, the structure function for $\tau^\vee$ has slope $1/n$ on a nonempty interval before $x_0$. This forces $n\mid\ell$, impossible. For $x>x_0$ the distance from $\Theta'$ is also $x$ by ultrametricity, and (2) gives the first identity. The use of Swan exponents retains the self-twist correction even if $\ell=m$. For $x=x_0$, the slope immediately on the right forces $m\mid\ell$. Now (2) gives $\Phi_{\Theta'}(0)=S_\sigma/m^2$. Substitution of (3) proves (4).

Since $n/m$ is divisible by $p$, if $p\mid r$ then every $a(\pi\times\tau)$ in (4) is divisible by $p$. By (1) an order-$p$ unramified twist has the same gamma factors for every such test and has the same center. The [Jacquet–Liu local converse theorem, Theorem 1.3](https://arxiv.org/pdf/1601.03656v3#page=3) applied through half rank would make this a self-twist, contradicting §1. This proves $p\nmid r$. For the Paper XI towers it also follows immediately from their formula for $r$.

For $\tau=\sigma^\vee$ we have $x=x_0$ and $\ell=m$, so $E_\pi(\tau)\equiv r\bmod p$, a unit modulo $n$. If $\ell<m$, only $x>x_0$ is possible and $p$ divides $E_\pi(\tau)$. Thus an order-$p$ ambiguity survives every such test. For $m=1$ the lower range is empty. This proves the proposition.

**Reconstruction rule.** Given an expected nonzero central epsilon value $g$ for this test, compute the reference value $g_0$ for one completion. If $g/g_0\notin\mu_n$, no completion passes this comparison. Otherwise the unique one passing it is $\pi_z$ with
$$
z=(g/g_0)^u,\qquad uE_\pi(\sigma^\vee)\equiv 1\pmod n.
$$
The phase of $g_0$ still has to be computed. Conductors alone are identical throughout the orbit.

**Exact ambiguity for any rank bound.** Iterate the approximation to get $\pi_D=\pi,\pi_{D-1},\ldots,\pi_0$ with ranks $N_D=n>N_{D-1}>\cdots>N_0=1$. At each step choose the character agreeing as above. For $1\le B<n$, let $i$ be the least index with $N_i>B$. The subgroup of $\mu_n$ invisible to every test of rank at most $B$ is precisely
$$
\mu_{n/N_i}. \tag{5}
$$
Indeed for $\ell<m$ the first identity in (4) gives $a(\pi\times\tau)=(n/m)a(\sigma\times\tau)$ since neither pair has equal ranks. This scales the signed exponent by $n/m$ as well. Iterate until rank $N_i$. Then every exponent is a multiple of $n/N_i$, and $\pi_{i-1}^\vee$ at this stage has exponent prime to $p$ before scaling. Its rank is allowed. This proves both inclusions in (5).

## 4. The nested towers of Paper XI

Take $F=\mathbb F_p((t))$ and $0<h_1<\cdots<h_d$ with $p\nmid h_i$. Set $q_i=(p+1)h_i$. The main sources are [XI, lines 2018–2044](https://github.com/KomorebiP/The-Komorebi-Program/blob/f8291c47d045467c90bdf3e0729cfe6054466ea6/papers/paper-xi/current/publication/source/traditional/Paper_XI_Traditional_Final.tex#L2018-L2044), [2079–2104](https://github.com/KomorebiP/The-Komorebi-Program/blob/f8291c47d045467c90bdf3e0729cfe6054466ea6/papers/paper-xi/current/publication/source/traditional/Paper_XI_Traditional_Final.tex#L2079-L2104) and [2162–2185](https://github.com/KomorebiP/The-Komorebi-Program/blob/f8291c47d045467c90bdf3e0729cfe6054466ea6/papers/paper-xi/current/publication/source/traditional/Paper_XI_Traditional_Final.tex#L2162-L2185). I use the actual native simple characters constructed recursively, with compatible central characters as stated there.

**Order of indices.** The rank-$p^j$ stage $\pi_j$ uses the last $j$ entries $h_{d-j+1},\ldots,h_d$. Its leading level in its own order is $p^{j-1}q_d$. Its final critical exponent is $-q_{d-j+1}$. After scaling the chain to rank $n$, the successive positive levels are $p^{d-j}q_{d-j+1}$. In particular the full stratum has
$$
b=p^{d-1}q_d,\qquad r=q_1,\qquad m=p^{d-1},\qquad \lambda_{\pi_d}=q_d/p.
$$
The last correction uses $q_1$, while $q_d$ determines the normalized level. See [odd tower, lines 199–220](https://github.com/KomorebiP/The-Komorebi-Program/blob/f8291c47d045467c90bdf3e0729cfe6054466ea6/papers/paper-xi/current/publication/source/traditional/appendices/odd_tower.tex#L199-L220), [245–270](https://github.com/KomorebiP/The-Komorebi-Program/blob/f8291c47d045467c90bdf3e0729cfe6054466ea6/papers/paper-xi/current/publication/source/traditional/appendices/odd_tower.tex#L245-L270), [odd synthesis, lines 80–91](https://github.com/KomorebiP/The-Komorebi-Program/blob/f8291c47d045467c90bdf3e0729cfe6054466ea6/papers/paper-xi/current/publication/source/traditional/appendices/odd_synthesis.tex#L80-L91), [dyadic tower, lines 24–38](https://github.com/KomorebiP/The-Komorebi-Program/blob/f8291c47d045467c90bdf3e0729cfe6054466ea6/papers/paper-xi/current/publication/source/traditional/appendices/dyadic_tower.tex#L24-L38) and [239–255](https://github.com/KomorebiP/The-Komorebi-Program/blob/f8291c47d045467c90bdf3e0729cfe6054466ea6/papers/paper-xi/current/publication/source/traditional/appendices/dyadic_tower.tex#L239-L255).

**Which character transfers.** At the step from rank $p^{j-1}$ to $p^j$, $j\ge2$, put $r_j=q_{d-j+1}$. On the common $H^{\lfloor r_j/2\rfloor+1}$ the new character is the transferred previous one times
$$
1+X\longmapsto \psi_F\big(\operatorname{tr}_{M_{p^j}(F)/F}(\delta X)\big),
\qquad \delta\in\mathfrak P^{-r_j}.
$$
Here $\mathfrak P$ is the radical at this stage and $\psi_F$ has conductor ideal $t\mathcal O_F$. For $X\in\mathfrak P^{r_j+1}$ the product lies in $\mathfrak P$, whose matrix trace lies in $t\mathcal O_F$ because modulo $t$ it strictly lowers the complete flag. Thus the correction disappears on $H^{r_j+1}$, exactly as (3) requires. This is a matrix-trace computation. On scalar principal units, the transferred determinant character evaluates at $u^p$, including $u^2$ in the dyadic case. See [odd character, lines 149–216](https://github.com/KomorebiP/The-Komorebi-Program/blob/f8291c47d045467c90bdf3e0729cfe6054466ea6/papers/paper-xi/current/publication/source/traditional/appendices/odd_character.tex#L149-L216) and [dyadic character, lines 287–335](https://github.com/KomorebiP/The-Komorebi-Program/blob/f8291c47d045467c90bdf3e0729cfe6054466ea6/papers/paper-xi/current/publication/source/traditional/appendices/dyadic_character.tex#L287-L335). For $j=1$ use $\pi_0=\mathbf1$. An independently chosen character of the same nominal degree and level need not have the required agreement.

**Closed formula.** Put $S_0=0$ and
$$
S_j=\sum_{i=1}^j(p^{2i}-p^{2i-2})h_{d-j+i}.
$$
These are the self-pair Swan exponents. Indeed (3) with the left slope $1/p^j$ gives $S_j=p^2 S_{j-1}+(p-1)q_{d-j+1}$, recovering XI's ordinary self-pair conductor $p^{2j}-1+S_j$ using torsion one. By (4) and the scaling in (5),
$$
\boxed{\displaystyle
a(\pi_d\times\pi_{j-1}^\vee)
=n p^{j-1}+p^{d-j+1}S_{j-1}+p^{d-j}q_{d-j+1}}
\qquad(1\le j\le d). \tag{6}
$$
Its $p$-adic valuation is exactly $d-j$. For $p^{j-1}\le B<p^j$ the precise remaining ambiguity is $\mu_{p^{d-j}}$. In particular the single rank-$n/p$ detector has ordinary exponent
$$
n(n/p)+pS_{d-1}+q_1=n(n/p)+(S_d+q_1)/p.
$$
The same ranks work after any known scalar twist of $\pi_d$ by twisting each test inversely.

**Arithmetic checks.** These are tests of the formulas, with no computation of an absolute epsilon phase.

| $p$ | $(h_i)$ | leading level and successive critical levels | $S_d$ | test ranks | ordinary exponents in (6) | numbers of choices left |
|---|---|---|---|---|---|---|
| 2 | $(1,3,5)$ | $60,18,3$ | 279 | $1,2,4$ | $68,94,173$ | $4,2,1$ |
| 3 | $(1,2)$ | $24,4$ | 152 | $1,3$ | $33,79$ | $3,1$ |

The last inverse exponents are $5\bmod 8$ and $4\bmod 9$. I also enumerated $p\in\{2,3,5,7\}$, $1\le d\le5$, all allowed strictly increasing tuples with $h_d\le12$. Across 1,940 tuples and 7,784 stages, the recurrence gave the direct sum for $S_d$, (6) gave $np^{j-1}+p^{d-j}(S_j+q_{d-j+1})/p$, and the valuation was $d-j$ throughout.

## 5. Coverage and the existing finite tests

**Why the primitive tests miss the final choice.** For a supercuspidal test of rank $\ell<n$ and level different from $q_d/p$, the unequal-level case of (2) gives
$$
a(\pi_d\times\tau)=n\ell+\max\{\ell\,p^{d-1}q_d,\ n\operatorname{sw}(\tau)\}.
$$
This is divisible by $p^{d-1}$. All ranks prime to $p$ have unequal level, since $\ell\lambda_\tau$ is integral. The primitive unramified-extension tests of [Research XVI.1, Result, lines 9–21](inputs/Result.md#L9-L21) also have integral level, including their scalar twists. In rank $\ell>1$ their inducing subgroup has determinant valuations in $\ell\mathbb Z$, so they admit an unramified self-twist of order $\ell$ as in [Absolute, line 14](inputs/Absolute.md#L14). Apply the shift formula to their standard epsilon factor against the trivial character. This forces $\ell\mid a(\tau)$, hence integral normalized level. Rank-one characters already have integral level. Thus for $d>1$ even all these tests leave at least $\mu_{p^{d-1}}$. The trivial test realizes exactly that kernel. This makes no objection to the finite characterization for the different target family in XVI.1.

**A missing family at the very same ranks.** For every $d\ge2$ and every positive $s$ prime to $p$, choose a totally ramified degree-$n$ field $L/F$ and a uniformizer $\varpi_L$. For example $X^n+tX+t$ is Eisenstein and separable over $\mathbb F_p((t))$. On the chain of fractional ideals of $L$, the minimal element $\varpi_L^{-s}$ gives a maximal simple stratum and full simple character of normalized level $s/n$ by [Bushnell–Henniart, §4.2, Proposition](https://arxiv.org/pdf/1510.01528v2#page=16). Extend and induce by §1. This yields an actual supercuspidal of Swan $s$ with trivial unramified self-twist group.

A character of $F^\times$ has integral level. Twisting an XI tower by one therefore takes the maximum of two unequal levels by (2) against that character. The reduced denominator stays $p$ or becomes $1$, and can never be $p^d$. Scalar twists of the XVI primitive family retain an unramified self-twist of order $n$. The separate quaternion chapter is rank two. Hence these explicit families, even enlarged by arbitrary scalar twists, miss the displayed examples. For $p=2$, $n=8$, $s=5$, the ordinary conductor is $13$, while the smallest XI tower has Swan $60$ and ordinary conductor $68$. This rules out exhaustion by those particular constructions. It leaves open a broader catalogue or other constructions.

**Relation to Ueda.** [Theorem A, pp. 6–8](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=6) uses compatible bijections in every supplied rank $1,p,\ldots,p^k$ over every finite tame extension of the base field, with pair comparisons including equal ranks. Compare also [§18, Lemma 18.14 and Proposition 18.15](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=123) for the use of a smaller rank to determine an unramified choice. The result above calculates that choice within a prescribed matrix family, including the exact residual ambiguity below each rank. It supplies neither a bijection for all prime-power inputs nor a proof that the predicted comparison value is correct for the chosen detector and all other partners. No priority claim is made.

### Source versions

Paper XI at Git commit f8291c47d045467c90bdf3e0729cfe6054466ea6, main TeX SHA-256 a579be9790f04c3738f74ec02a1fdc3e1ae82f664cc00fc450535208ea832a23. Research XVI.1 local manifest (earlier working file) SHA-256 b6dfe8f8bbbc8418e94c7b57b37bdca781e9917c6c5b0948818a9aea03ed9fd0.
