# The 44 octic rows against all totally ramified cubic tests at levels one, four thirds and five thirds

30 December 2026 · Direct calculation over $F=\mathbf Q_2$

Use $t=2$, the additive character with conductor ideal $(2)$ and $\psi(1/2)=\mathrm i$, and trace pullbacks. Take any of the 44 centered rows $X$ of [S7-octic](S7-octic.md), with its actual mixed-characteristic inducing label, and let $H$ be its character identified by [S7-lines](S7-lines.md). I obtain
$$
 \frac{W_F(X\otimes Y)}{W_F(Y)^8}
   =\begin{cases}
       H((1+T)^3),& b=3,\\
       1,& b=4,5,
     \end{cases}                                                   \tag{1}
$$
for every $Y=\operatorname{Ind}_{K/F}\xi$, $K=F(w)$, $w^3=2$, with $\xi$ of break $b$. This includes every totally ramified cubic test at these levels. Indeed a totally ramified cubic representation is induced from a line over a totally ramified tame cubic, by the tame inducing description in [Through-seven §2](Through-seven.md). The wild degree divides three and is a power of two, and an unramified inducing part or repeated wild block would give nontrivial unramified torsion. The field is unique up to isomorphism by extraction of cube roots of units in binary residue. Tame induction divides the line break by three. In particular at $b=3$ the unique leading digit is one repeated three times. At $b=4,5$ all irreducible cubic tests with this Swan are totally ramified, since an unramified induction of degree three has Swan divisible by three. I include reducible inductions in the calculation as well.

There is no comparison of the high characters across characteristics in (1). In particular the two choices of $h$ at $g=5$ are tested separately. The denominator and numerator have respective Swan exponents $8b$ after taking the eighth power and using the unequal levels. Thus the ratio is unchanged by any unramified twist of $Y$. Take $\xi(w)=1$, which suffices since $K/F$ has residue degree one. A change of additive character has no effect on the normalized ratio since $\det X=1$.

## 1. Reducing to two lines

Write $L=F(u)$, $u^8=2A$, $A=1+u^g+hu^4$, and $X=(\operatorname{Ind}_{L/F}\lambda)\nu_z$, with $\lambda(u)=1$, $z^8=\lambda(A)$. Put
$$
 M=LK,\qquad p=u^3/w,\qquad p^3=uA,\qquad p^{24}=2A^9 .
$$
The two ramification indices are coprime, so $M/F$ is totally ramified of degree 24 and $p$ is a prime. Before the centering twist the tensor is induced from
$$
 \gamma=(\lambda\circ N_{M/L})(\xi\circ N_{M/K}).
$$
The induction constant of $M/F$ is one. The permutation is the tensor of the two field permutations, hence has trivial determinant and breaks $<1$. By the length-one comparison used in [S7-octic](S7-octic.md) the two permutations and thus their tensor transfer to the corresponding equal-characteristic ones. The orthogonal formula there gives root one. This applies only to the permutations. The induction constant of $K/F$ disappears to the eighth power by self-duality.

The different exponent of $M/F$ is $3(7+g)+2$ by tameness of $M/L$. Thus the additive conductor ideal exponent on $M$ is $1-3g$. The conductor-discriminant formula gives the unit conductor
$$
                       N=8b+1-3g=2s
$$
of $\gamma$ from the pair Swan $8b$, also checked at the last digit below. The Tate argument is $p^{-8b}$. Its exterior factor is trivial, since $N_{M/L}p=uA$, $N_{M/K}p=-w$, and the unit characters have exponent dividing eight. Centering contributes $z^{8b}=\lambda(A)^b$. On $K$ the additive conductor ideal exponent is one, so the Tate argument is $w^{-b}$.

## 2. The cubic characters and their denominator

Put $\zeta=\exp(2\pi\mathrm i/8)$. On units modulo $w^6$ the three generators $1+w,1+w^3,1+w^5$ have orders $8,2,2$. The successive powers of the first at exponents $1,2,4$ have first nonzero increments in degrees $1,2,4$, respectively, proving independence and generation. Write the three values as $\zeta^j,(-1)^d,(-1)^e$. The break-three characters have $e=0$, $j$ even and $d=1$. Break four takes $e=0$ and $j$ odd, and break five takes $e=1$. There are $4,8,16$ choices, respectively. Here $j,d,e$ refer only to the cubic line.

In [S7q_cubic.py](S7q_cubic.py) the function kchars checks $W_K(\xi)^8=1$ for each by direct summation over the $2^b$ odd unit expansions $\sum_{i=0}^b x_iw^i$. In the additive exponent modulo eight sum $12x_i/2^{(b-i)/3}$ for $i\equiv b\pmod3$ by taking traces. Subtract the multiplicative exponent and collect counts of powers of $\zeta$, subtracting opposite counts. For $b$ odd a single absolute coefficient $2^{(b+1)/2}$ remains. For $b=4$ two absolute coefficients 4 remain with relative phase $\pm\mathrm i$. Dividing by $2^{(b+1)/2}$ yields an eighth root in every case.

## 3. Norms and traces with the mixed-characteristic carries

I use actual integer power sums of the eight roots of each of the following polynomials, by Newton's identities,
$$
   Z^8-2Z^g-2h Z^4-2,\qquad
   Z^8+2^g Z^{8-g}+16h Z^4-128 .
$$
The roots in question are the conjugates of $u$ and of $2/u$. Denote the power sums by $P_a$ and $R_a$, respectively. The needed data for unit exponents $1\le i<N$ are as follows.

* For the octic norm write $c=\gcd(3,i)$. The value of $N_{M/L}(1+p^i)$ is $(1+(uA)^{i/c})^c$ by the three cubic conjugates. Reduce modulo $u^{8-g}$, a binary ring since $v_L(2)=8$.
* For the cubic norm let $E_r$ be the elementary symmetric functions of the eight conjugates of $u^{3i}$, computed exactly from $P_{3ia}$ for $1\le a\le8$. Then $N_{M/K}(1+p^i)=\sum_{r=0}^8 E_r w^{-ir}$. For $-ir=3q+a$, $0\le a<3$, add $2^q E_r$ to the coefficient of $w^a$. This is integral since $v_F(E_r)\ge \lceil3ir/8\rceil\ge\lceil ir/3\rceil$. Reduce each of the three coefficients modulo four for the six binary digits. This retains the carry in degree three.
* For $0\le i<N$, put $\psi_M(p^{i-8b})=\zeta^{D_i}$. This has $D_i=0$ unless $8b-i=3k$, by tracing first to $L$. In that case
$$
                 D_i=12R_{9k}/2^{8k}\pmod8 ,
$$
since $p^{-3k}=2^k/u^{9k}$. The additive values are fourth roots or signs by $48-8b\ge 1-3g$. In particular $D_{N-1}=4$.

To reconstruct a unit from factors $1+p^i$ use binary expansion modulo $p^N$, where $N\le38$. A sum of two expansions is their coefficientwise XOR plus the carry from overlapping bits times $2=p^{24}A^{-9}$. No further carries from this correction survive since $48>N$. For the correction only $A^{-9}$ modulo $p^{N-24}$ is needed when $N>24$. This is a genuinely binary computation of length at most fourteen. Solve $u=p^3/A$ by substitution starting at zero, gaining at least three digits each iteration. In this ring $A^{16}=1$. This implements the full mixed-characteristic multiplication by $1+p^i$ used below.

## 4. Exhaustive Tate computation

Write $\gamma(1+p^i)=\zeta^{G_i}$. The script checks $G_{N-1}=4$. On the subgroup of units $1+p^s O_M$ modulo $p^N$, both the multiplicative and the translated additive phases are signs and the increments add without carries. For a representative $V=\sum_{a=0}^{s-1}v_a p^a$, summing over this whole subgroup gives zero unless
$$
             \sum_{a=0}^{N-1-i}v_a D_{i+a}=G_i\pmod8,
                       \qquad s\le i<N .
$$
The equations taken downwards determine the bits uniquely since $D_{N-1}=4$, starting with $v_0=1$. The sum on this one coset contributes $2^s$ times the representative term, canceling the Tate normalization. To evaluate $\gamma(V)$ start from 1 and multiply by $1+p^i$ whenever the current bit $i$ differs from that in $V$, in increasing order. This also checks all digits beyond the low representative, through $N-1$. The exact answer is then
$$
               \lambda(A)^b \gamma(V)^{-1}
                       \zeta^{\sum_{a=0}^{s-1}v_aD_a}.
$$

Running `python -B S7q_cubic.py` checks 176, 352 and 704 such sums in the three respective cases. Each of the first 176 equals the cube of the degree-one normalized line answer computed independently by [S7_lines.py](S7_lines.py), which gives $H((1+T)^3)$ by multiplicativity. The other 1,056 are all one. This proves (1) by a finite calculation for the 44 octic inductions. The remaining twenty rank-eight rows require their own comparison or a more general argument.
