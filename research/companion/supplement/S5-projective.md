# The octic inductions against the self-dual quartics at Swan three

30 December 2026 · Arithmetic calculation for review

I complete the octic calculation of [S5-octic](S5-octic.md) with the other quartic case. Work over $F=\mathbf F_2((t))$ with $\psi_F$ the constant-coefficient sign, using trace pullbacks throughout. Let $X$ be a centered row of [S5-arith §1](S5-arith.md) from
$$
 L=F(u),\qquad u^8=t(1+u^g),\qquad g=1,3.
$$
In this note I absorb the centering twist into the inducing line $\lambda$. It has break $4,2$ respectively and $\lambda|_{F^\times}=1$ by the determinant of the octic permutation. For a quartic $Y$ of Swan three in the projective case of [S5-Q4 §1](S5-Q4.md), I get
$$
 \frac{W_F(X\otimes Y)}{W_F(Y)^8}
 =\begin{cases}-1&g=1,\\1&g=3.\end{cases}                 \tag{1}
$$
These are the signs $(-1)^a$ for $R_Y=0$. All final inputs and pairs have breaks below one, so [Dyadic §4](Dyadic.md) gives the same answer for their length-one transfers.

## 1. Two inductions

Use [S4-wild §6](S4-wild.md). Over $K=F(t^{1/5})$, the restriction of $Y$ is induced from a line $\gamma$ of break six on a totally ramified quartic $H/K$ of single permutation break three. The original quotient has two-power order by [Deligne–Henniart 4.2](https://publications.ias.edu/sites/default/files/Number43.pdf#page=21), applied to $X-8\mathbf1$. Its fifth power is the quotient after restriction to $K$. Indeed induction in dimension zero and tame twisting by the degree-five permutation give this identity since the permutation determinant is unramified and the two Swan exponents agree. Thus (1) follows from the same signs over $K$.

Set $L'=LK$ and $N=L'H$. The permutation of $L'/K$ has its single break at $j=5g/7<3$ by tame change. The upper group at three fixes $L'$ and acts transitively on the four conjugates defining $H$, by the projective translation description. Consequently the product is a field with both steps totally ramified. More explicitly, inertia already acts transitively on the eight conjugates of $L'$, and the subgroup fixing one still acts transitively on the four conjugates of $H$. The permutation of $H$ over $L'$ has single break $k=8\cdot3-5g$ by upper subgroup change. In the other direction the permutation of $N/H$ has break $j$. Indeed the subgroup defining $H$ still has the full octic translation image at $j$, since its action on the four letters can be corrected by the upper group at three without changing its octic action. The upper index change for $H/K$ is the identity up to three.

Inducing back from $H$ gives the quotient $W_H(X|_H\otimes\gamma)/W_H(\gamma)^8$. Here $X|_H$ is induced from $\lambda_N$, the pullback of $\lambda$ to $N$. Replacing the octic permutation by eight copies of one against $\gamma$ has no cost by [DH 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22), since $j<3$ and the permutation is even. Thus the quotient reduces to
$$
 \frac{W_N(\gamma_N\lambda_N)}{W_N(\gamma_N)}.                   \tag{2}
$$
Also $\lambda_N|_{H^\times}=1$ by the induction determinant. The breaks are

| $g$ | $k$ | $\gamma_N$ | $\lambda_{L'}$ | $\lambda_N$ |
|---|---:|---:|---:|---:|
| 1 | 19 | 43 | 20 | 23 |
| 3 | 9 | 33 | 10 | 13 |

These follow by the index functions $8x-5g$ and $4x-3k$ above the respective jumps. In the second row the line twist is strict, but one still needs a linearizing argument from $H^\times$. For clarity, by [DH 3.8](https://publications.ias.edu/sites/default/files/Number43.pdf#page=18), for a totally ramified step with upper index function $ex-d$ above its last permutation break $J$, at depth $m=ex-d$ with $x>J$ the norm of $1+z$ agrees with $1+\operatorname{Tr}z$ through all grades strictly below $2x-J$ and the trace has valuation at least $\lceil x\rceil$. This is the characteristic-two form with truncated exponential $1+z$.

Choose $C\in H$ with $\gamma(1+z)=\psi_H(Cz)$ for $v_H(z)\ge4$. The different of $H/K$ is twelve, so $\psi_H$ has conductor ideal $\mathfrak p_H^{-8}$ and $v_H(C)=-15$. For $g=3$ take $m=20$ in $N/H$. Then $x=35/8$ and $2x-15/7>6$. Thus $\gamma_N$ is linearized by $C$ on this group. Averaging the two conductor-34 Tate sums at argument $C$ on that group forces the unit to be one modulo $\mathfrak p_N^{14}$. The line of break thirteen is trivial there and on $C$. This proves the second row of (1).

## 2. The displaced unit for $g=1$

Now $N/H$ and $N/L'$ have different exponents twelve and sixty respectively. The conductor ideal of $\psi_N$ is $\mathfrak p_N^{-76}$. Put
$$
 D=u^{-5},\qquad \delta=D/C,\qquad
 v_N(C)=-120,\quad v_N(D)=-100,\quad v_N(\delta)=20 .
$$
On $L$ the additive sign is given by the differential $\mathrm du/(1+u)$, since $\mathrm dt/t=\mathrm du/(1+u)$. Hence $D$ linearizes $\lambda$ on the fourth unit group by its last sign. It linearizes $\lambda_{L'}$ on the twentieth group by tame trace and the elementary bound on the higher norm terms.

For depth $m=22$ the two norm estimates are
$$
 \begin{array}{c|cc}
   & x & 2x-J\\ \hline
 N/H &27/8& 27/4-5/7>6\\
 N/L'&79/4&79/2-19>20 .
 \end{array}
$$
The trace valuations are at least four and twenty. Consequently $C,D$ linearize the two lines on the twenty-second group. Average the conductor-44 Tate sums at argument $C$ over that group. The surviving units modulo $\mathfrak p_N^{22}$ are $1$ and $1+\delta$, respectively, by additive duality. This half-conductor cut gives one coset in each case, with the same size. Since the exterior multiplier $\lambda_N(C^{-1})$ is one, (2) equals
$$
 \psi_N(C\delta)\,\gamma_N(1+\delta)^{-1}\lambda_N(1+\delta)^{-1}. \tag{3}
$$

## 3. Two norms at depth twenty

Write $E_i$ for the $i$th elementary function of the conjugates in the indicated extension. Over $H$ the trace of $\delta$ has valuation at least four by the different. The reciprocal $y=u^{-1}$ satisfies $y^8+y^7+t^{-1}=0$. Newton sums over the integers before reduction give $\operatorname{Tr}(y^5)=-1$ and $\operatorname{Tr}(y^{10})=1-10t^{-1}$. Thus in characteristic two $\operatorname{Tr}D=1$ and $E_2(D)=t^{-1}$. It follows that
$$
 v_H(E_2(\delta))=-20+30=10 .
$$
All higher terms have valuation at least $\lceil60/8\rceil=8$. Therefore $\gamma_N(1+\delta)=\psi_N(C\delta)$.

Over $L'$ the trace of $\delta$ has valuation at least twenty by the different. Put $A=C^{-1}\in H$, of $H$-valuation fifteen. In the conjugates over $K$ the differences of any two entries $A$ have $H$-valuation at least eighteen. Indeed after the tame quintic step the inertia image in the normal closure of $H/K$ is the regular group of four translations, so the normal closure is unramified over $H$. The single lower jump three then gives valuation four for differences of conjugate primes. Expand $A$ in the prime. The common term in $E_2(A)$ cancels by $\binom42=6$, giving $K$-valuation at least $\lceil33/4\rceil=9$. Also
$$
 E_3(A)=N_{H/K}(A)\operatorname{Tr}_{H/K}(C),\qquad
 v_K(E_3(A))\ge15+\lfloor(-15+12)/4\rfloor=14.
$$
As $v_{L'}(D)=-25$, the second and third terms for $\delta=DA$ have valuations at least $22,37$ in $L'$. The **fourth term** has valuation exactly $-100+8\cdot15=20$. Its leading digit is one. The cross term of the trace with this term is invisible. Thus
$$
 \lambda_N(1+\delta)=-\psi_N(D\delta)=-1.
$$
The first minus sign uses the last nontrivial digit of $\lambda_{L'}$. For the second equality $\operatorname{Tr}_{N/H}(D^2/C)=1/C$ by characteristic two, and $\psi_H(1/C)=1$. Substitution in (3) proves the first row of (1). Dropping the fourth term at depth twenty would reverse this answer.
