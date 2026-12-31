# The six exchanged families against the opposite quartic group

30 December 2026 · Split calculation for review

I keep the notation of [S6q-last](S6q-last.md). Here the second digit $a$ of the large representation is binary and the ordinary test $Y$ has digit $b=1-a$. This accounts for the other twelve entries of those six families. The pair Swan is 22. I get
$$
 \frac{W_F(\Pi\times Y)}{W_F(\Pi)}
 =\begin{cases}
 -1 & a=1,\quad Y=R_i,\\
 -m w_\pm^{-2} & a=0,\quad Y=C_\pm.
 \end{cases}                                                       \tag{1}
$$
Here $m$ is the first-unit value on the dual of the test, and $w_\pm=\exp(\mp2\pi\mathrm i/16)$ is the shift of the monomial test. I compare the two joint-flag integrals to those for a repeated binary character. Only the translations change the answer.

## 1. Companions

Choose either ordinary binary quartic $U$ of digit $a$, and write $s$ for its first-unit value, $s^2=(-1)^a$. Let $D_a=u^{-3}$ and $D=w^{-3}$ be the binary coefficients for $U$ and $Y^\vee$, with
$$
 u^4=t(1+au+u^3),\qquad w^4=t(1+bw+w^3).
$$
Use the respective monic polynomials $Z=P_a(X), P_b(X)$. Let $d$ be the nonbinary element given by $\ell(x)=s^{\operatorname{Tr}x}(-1)^{aNx}\Psi(dx)$ as in S6q-last (1). Take the two companions $B_0,B_1$ over $F$ of
$$
 F_0=Z^2,\qquad F_1=(Z+t^{-1}[d]X^2)(Z+t^{-1}[d^2]X^2).
$$
For $F_0$ use the repeated binary supercuspidal of [S6q-repeated](S6q-repeated.md) with $\alpha=1$, and for $F_1$ use the prescribed type of S6q-last §2. Denote the representations by $\Pi_i$, their standard roots by $W_i$ and their pair roots by $P_i$. Use the **same** basis $f_0(X)+Zf_1(X)$, $\deg f_i<4$, on both spaces. Use quarter steps for degrees, so $t$ has degree four.

I use [Ueda R (7.4), (7.12)–(7.13)](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=39) for the full space and the [proof of R, Proposition 18.18, steps 4 and 5](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=128) for the repeated space. Both contacts are at $1/2$ with predecessor $D_a$. At this cut the second block has offset $-11$. The initial relations of $F_0,F_1$ are both the square of the block variable, and the test has nonzero displacement since $P_a(D)$ has degree $-11$. At $1/4$ the offset is $-10$. For $B_1$ this is the full field endpoint of S6q-last, for $B_0$ it is an intermediate cut. Include it in both projector sequences.

## 2. Equality of the reverse integrands after removal of the translations

Write $\Delta=B_1-B_0$. Only the last column changes. Its image in the polynomial frame is
$$
 -t^{-1}\operatorname{Tr}_{E/F}([d])X^2Z-t^{-2}X^4,
$$
with $X^4$ reduced using $Z=P_a(X)$. At the earlier cut the input has degree $-19$, and both output blocks have degree at least $-20$. At the meeting the input has degree $-20$, and the first and second output blocks have degrees at least $-20,-21$ respectively. In particular $\Delta$ has degree at least $-1$ at both cuts.

At $1/4$ the weak and strict groups coincide. Indeed both offsets are on the quarter grid, the changing half bound is half a step and the old half bound is one and a half steps. On this group the two projected vectors transform by characters in ratio
$$
 h\longmapsto\psi\big(\operatorname{tr}_F(\Delta(h-1))\big).        \tag{2}
$$
For $F_1$ use S6q-last (4) and its powers-frame verification. For $F_0$ use the same transferred predecessor with the companion carry $B_0-D_a I_2$ in the perturbation, as in R §7.1 and 18.18. The ratio is a character since each increment has degree at least one. Normalize both initial vectors to Whittaker value one, preserved by (7.4).

At the meeting both powers spaces have the same filtered blocks, hence the same weak group and rectangular lattice. For each reverse column $v$ the reduction $L'$ modulo $P_b$ is independent of $i$. Put $g=1+vL'$. Factor $g=u h$ by upper-block elimination, with $u$ an upper shear and $h$ block lower triangular. Each factor belongs to the terminal weak group. The diagonal and lower entries of $h$ belong to all earlier weak groups back to $1/4$, by the degree monotonicity of (7.3). Applying (7.4) first with $u,h$ and then with $1,h$ at the intermediate stages leaves the common upper Whittaker value and the character at $1/4$ on $h$. Indeed the monic upper change of basis preserves the Whittaker character and $\operatorname{tr}(\Delta(u-1))=0$ by the last column.

The ratio in (2) equals $\psi(\operatorname{tr}_F(\Delta v L'))$. To see this, both terminal factors have increments of degree at least one, so their product term against $\Delta$ has positive degree. This ratio cancels exactly the change in the graph
$$
 \psi\big(-\operatorname{tr}_F((L' B_i-D L')v)\big).
$$
The other varying action on $(1+L'v)^{-1}$ is common. This proves equality point by point. Both monic frame phases are one by integral traces and even multiplicities, as is the central sign. Translation by each polynomial commutes with its own projectors, so the translation factors are read on the initial lines. I use only the phases of the integrals, since all volume and modulus factors are positive.

## 3. Field translations

For the forward action put $T_i=P_b(B_i)$. On the repeated space evaluate at $D_a$ by R 18.18(ii) and S6q-repeated §2. For the other space use the actual $E$-linear $B$ of S6q-last (3). Write $H=D_a$ or $B$ respectively, and $z=1$ or $1+d$. In these evaluations
$$
 Q=\frac{t^2P_b(H)}H\equiv 1+[z]tH+(tH)^2\pmod{\text{degree }3}.  \tag{3}
$$
Indeed subtract the quartic polynomial of $H$. The constants coincide. In descending order the other three coefficient differences have residues $1,1+d,1$ after scaling by $1,t,t^2$ on the full side, with $d$ omitted on the repeated side. This follows from [S6q-matrix §3](S6q-matrix.md) and the subleading coefficient $a^3+3$ of residue $1+a$ for the binary polynomial. Errors from changing lifts have at least four extra steps. The third field digit has trivial character.

On the repeated side the unit action is $s^2=(-1)^a$, since on a single copy $1+tD_a$ has value $s^{-1}$ and the second unit contributes $(-1)^a$. On the full side I get **$s$**. To check the change of argument write $B=D_a+\delta$ as in S6q-last §2, so $\delta$ has degree $-1$. Replacing $tD_a$ by $tB$ in (3) contributes the strict correction
$$
 \psi(\operatorname{tr}_F(D_a[z]t\delta))=\Psi(dz).
$$
The second power changes only at degree four, and inverse-unit corrections have positive degree after pairing. The perturbation in S6q-last (4) on the argument with $D_a$ contributes the same sign, so they cancel. This leaves the transferred binary value
$$
 (s^{-1})^{\operatorname{Tr}z}(-1)^{aNz}\Psi(a)=s
$$
because $z$ is nonbinary. The trace phases for the full and repeated standard roots are both trivial since the rank-eight traces are twice the same integral coefficient. Thus the forward inverse action divided by $W_i$ is the reciprocal of the respective unit action. Its ratio, full over repeated, is $s$.

On the test side use $S_i=F_i(D)$. Remove the common factor $t^{-4}D^2$. For $S_0$ the unit is the square of $1+tD+(tD)^2$ through degree two, giving $(-1)^b$. For $S_1$ multiply $1+[1+d]tD+(tD)^2$ by its conjugate through the same degree. This gives $1+tD+(tD)^2\equiv 1+w+(1+b)w^2$ modulo $w^3$, with character $m$. The ratio of the direct actions is $m^{-1}$. The terms omitted in this calculation have trivial field character for the same reason as in (3).

I conclude that
$$
 \frac{P_1/W_1}{P_0/W_0}=\frac{s}{m}.
$$
For $a=1$ the repeated quotient is $ms$, and for $a=0$ it is $s w_\pm^{-2}$, by S6q-repeated §1. This gives (1), independently of the choice of $U$. The case $b=1$ uses $m^{-1}=-m$.

## 4. Arithmetic comparison

In [S6q-mixed §5](S6q-mixed.md) the modified first-unit function for $a=1$ has value one at $1$ since the large monomial has $\ell(1)=1$ and a binary tower digit gives trivial trace there. For $a=0$ the restricted monomial function has value $-1$ at $1$, reversed by $\Psi(e)$ since $e$ is nonbinary. In both cases $G_1=1$. The arithmetic results are $-1$ and $\exp(\pm 2\pi\mathrm i\cdot3/8)=-m w_\pm^{-2}$, respectively, agreeing with (1).
