# Swan six, the 48 matrix families with constant pair Swan 24

30 December 2026 · Equal-level calculation for review

Let $F$ have residue field $\mathbf F_2$ and prime $t$, in either characteristic. Use an additive character of conductor ideal $\mathfrak p_F$, with trace pullbacks. Put $E/F$ unramified quadratic, $k=\mathbf F_4$, $\operatorname{Tr}=\operatorname{Tr}_{k/\mathbf F_2}$, $\Psi(x)=(-1)^{\operatorname{Tr}(x)}$ and write $[x]$ for the multiplicative lift. I use the assignment of [S6p-upper-two §1](S6p-upper-two.md) on its 48 nonbinary-leading classes. These are precisely the torsion-two families with all four quartic test Swans equal to 24 by [S6-top-matrix](S6-top-matrix.md). The ordinary pair conductor is 56 and the Euler factors are one.

## 1. Formula

Take the rank-eight row $\Pi$ and the rank-four test $Y$ centered, writing $Y$ also for the matrix partner of the indicated test under the lower comparison. In the interior quartic model of the large row use
$$
 u^4=t(1+[a]u+u^3),\quad B=[c]u^{-3},\quad
 c\in k^\times\setminus\{1\},\quad a\in k,\quad
 \ell(x)=\theta(1+[x]u).
$$
Here $\theta$ is the interior simple character and $\xi$ is the actual action of the residue lifts of $E^\times$ on the inducing space. In the second slot use the **dual** test with model
$$
 w^4=t(1+bw+w^3),\qquad D=w^{-3},\qquad m=\theta_{Y^\vee}(1+w).
$$
Thus $m^2=(-1)^b$. The test labels in [S6-wild §1](S6-wild.md) give
$$
\begin{array}{c|rrrr}
 Y&R_0&R_1&C_+&C_-\\ \hline
 b&0&0&1&1\\
 m&1&-1&-i&i
\end{array}                                                       \tag{1}
$$
including the centering convention of §4. I obtain
$$
 \boxed{
 W(\Pi\times Y)=
 \xi(c)\,\ell(c^2(a+b))^{-1}\,
 m^{\operatorname{Tr}(c(a+b))}\,(-1)^{b[a\ne b]} .
 }                                                                \tag{2}
$$
Here the exponent of $m$ is lifted to zero or one and $[a\ne b]$ denotes the indicator. The entire expression is unchanged by simultaneous Frobenius conjugation of the large data.

| $a$ | $W/\xi(c)$ at $b=0$ | $W/\xi(c)$ at $b=1$ |
|---|---|---|
| $0$ | $1$ | $-m/\ell(c^2)$ |
| $1$ | $m/\ell(c^2)$ | $1$ |
| $c$ | $m/\ell(1)$ | $-1/\ell(c)$ |
| $c^2$ | $1/\ell(c)$ | $-m/\ell(1)$ |

If the rows are not centered, multiply (2) by $\omega_\Pi(t)^3\omega_Y(t)^6$. Indeed an unramified change of either factor acts by its 24th power. This specifies the orientation for the actual tensor with $Y$, even when the arithmetic representatives $C_\pm$ have nontrivial determinant at $t$.

## 2. The coprime calculation and changes of parameter

Use [Ueda R (7.4), (7.9), (7.12)–(7.13)](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=39) in the scalar meeting as in [S6p-lower-matrix §2](S6p-lower-matrix.md). Both parameters are minimal of level $3/4$. The return of $t^3B^4$ on grades is the nonbinary scalar $c$ with its conjugate, whereas $t^3D^4$ has return one. Equivalently the graded relations after trivializing the prime symbol are $(Z^4+c)(Z^4+c^2)$ and $Z^4+1$. They are coprime. The same holds for any parameters giving the stated strict trace characters. Powers weights and rectangular shifts all belong to $\frac14\mathbf Z$ at this cut, so the weak bound $3/8$ is strict. The two strict trace actions cancel the graph phase pointwise and the translations are evaluated on the inducing spaces. The fixed central sign is one, and the monic frame phase is trivial since the two integral traces occur with multiplicities four and eight. The remaining constants are positive and cancel in the phase by unitarity.

For actual parameters $B',D'$ write $P_{B'},P_{D'}$ for their characteristic polynomials **over $F$**. The forward translation is inverted and the reverse translation contributes the direct action of the dual test. Removing central powers of $t$ gives the unit arguments
$$
 F'=t^3 P_{D'}(B'),\qquad G'=t^6 P_{B'}(D').                        \tag{3}
$$
The product of the inverse action on $F'$ and the direct action on $G'$ is the desired phase. In particular the second action is already dualized.

### 2.1. Replacing the field representatives

By the interior conjugacy of [S6-standard §2](S6-standard.md) and the quartic models of [S6-top-matrix §2](S6-top-matrix.md), identify the simple characters so $B'=B+U$, $D'=D+V$, with shifts of $U,V$ at least $-1/4$ in ground units. This is the trace dual bound for agreement on the second unit group in period four. For $B$ use it first on the $E$-linear centralizer, which gives the same shift in the full order. In particular the model unit actions on $E$-linear principal units of $E(u)$ and on the binary quartic principal units are those of $\theta$ and $\theta_{Y^\vee}$.

Put $F_0=t^3P_D(B)$, $G_0=t^6P_B(D)$ and denote the first variations in direction $(U,V)$ by $\dot F,\dot G$. The unit arguments $F',G'$ agree with $F_0+\dot F,G_0+\dot G$ modulo shifts at least one, and the first variations have shift at least $1/2$. Indeed each replacement of a parameter in the homogeneous polynomial expression gains at least $1/2$. The chain offsets telescope in determinant terms of the characteristic coefficients. The same estimates apply after multiplying by the unit inverses, since the initial translations are invertible on grades by coprimality. Thus the perturbation of the two character actions combined is
$$
 \psi\big(-\operatorname{tr}(B F_0^{-1}\dot F)
           +\operatorname{tr}(D G_0^{-1}\dot G)\big).               \tag{4}
$$
Here the quotients lie in the strict groups. Replacing the actual trace parameters by $B,D$ in (4) changes each trace by positive shift.

For detail let $H=B\otimes1-1\otimes D$ and $\dot H=U\otimes1-1\otimes V$. Both traces of (4) can be taken on the tensor space. The first is
$$
 \operatorname{tr}_{\otimes}((B\otimes1)H^{-1}\dot H),
$$
before its minus sign, and the second is $\operatorname{tr}_{\otimes}((1\otimes D)H^{-1}\dot H)$. For the first identity the $D$ variation is determinant differentiation in the test space. The $B$ variation follows by cyclically moving $U$ to the end of the trace in every differentiated power of $B$. This gives $P_D'(B)/P_D(B)$, the partial trace of $H^{-1}$, where the prime here denotes polynomial differentiation. For the second identity interchange the roles, replacing $H,\dot H$ by their negatives. These polynomial identities need no assumption of distinct eigenvalues or commutation of $U$ with $B$. Therefore the argument in (4) reduces to
$$
 -\operatorname{tr}_{\otimes}(\dot H)=-4\operatorname{tr}(U)+8\operatorname{tr}(V).
$$
Both traces are integral since the shifts exceed $-1$. This phase is one in either characteristic. Consequently one can use $F_0,G_0$ in (3) even when the original field realization was chosen independently of the displayed equations.

## 3. Evaluating the two units

Let $P_{a,c}$ be the quartic polynomial of $B$ over $E$ and write $P_{a,c}(Z)=Z^4+\sum_{j=1}^4 p_j Z^{4-j}$. The relevant residues are
$$
 \overline{t p_2}=c^2a^2,\qquad
 \overline{t^2p_3}=a,\qquad
 \overline{t^3p_4}=c .
$$
These are the one-copy identities of [S6p-upper-matrix §3.2](S6p-upper-matrix.md), from the Newton sums for $Z^4+[a]Z^3+Z-t^{-1}$. Also $p_1$ is integral. The term in $p_1$ begins at the third unit digit. All third digits have trivial character by the strict trace with multiplicity four, and every error by one ground digit is invisible. Thus in the next two displays it suffices to give coefficient residues through the second digit.

On the first side,
$$
 \begin{aligned}
 F_0&=t^3P_{b,1}(B)\\
 &\equiv 1+c+c(a+b)u+(bc^2+bca)u^2\\
 &=c^2\big(1+c^2(a+b)u+b(1+c^2a)u^2\big).
 \end{aligned}
$$
Indeed $t^3B^4=[c]^4(1+[a]u+u^3)^{-3}$ and $tB=[c]u/(1+[a]u+u^3)$. The strict sign on $1+[z]u^2$ is $\Psi(caz)$. The inverse action is therefore
$$
 \xi(c)\,\ell(c^2(a+b))^{-1}\,(-1)^{b\operatorname{Tr}(ca+a)} .     \tag{5}
$$
The residue factor uses $\xi(c^2)^{-1}=\xi(c)$.

For the test side take the product over both embeddings of $E$. For one embedding,
$$
 \begin{aligned}
 t^3 P_{a,c}(D)&\equiv
  1+c+(a+b)w+(c^2a^2+ab)w^2\\
 &=c^2\big(1+c(a+b)w+(a^2+cab)w^2\big).
 \end{aligned}
$$
Its product with its conjugate is $G_0$. The residue is one, and its first and second digits are
$$
 R=\operatorname{Tr}(c(a+b)),\qquad
 S=\operatorname{Tr}(a+cab)+[a\ne b].
$$
The direct dual action is $m^R(-1)^{b S}$. Multiplying by (5) proves (2). The [finite check](S6q_matrix.py) recomputes characteristic digits from rational matrices at $t=2$ with a primitive cube root of unity, then verifies the phase in all $48\cdot4$ cases per choice of $c$. The two choices give conjugate labelings of the same families.

## 4. Which binary character occurs

The self-dual and nonself-dual cases respectively have $b=0,1$ by [S6-top-matrix §2](S6-top-matrix.md). Let $s=\theta_Y(1+w)$ be the character for the **ordinary** test, using the positive parameter $w^{-3}$. For the dual one may retain the same parameter because negation changes the strict parameter by $2w^{-3}$ of positive shift. The principal-unit character is inverted, so $m=s^{-1}$. I identify the signs or fourth roots without assuming an ordering of the two characters inside each group.

### 4.1. The towers

Let $\omega\in k^\times$ have order three. Take a line $\chi$ on $E$ of break one and inverse leading digit $\omega$, trivial at $t$ and on residue lifts. Put $Z=\operatorname{Ind}_{E/F}\chi$. It is an irreducible quadratic. Use [Ueda Q, Theorem I.1](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=5) over $F$ against $Z$, and over $E$ against $\chi$. For a centered $Y=R_e$ the determinants are trivial and induction gives
$$
 \frac{W_F(Y\otimes Z)}{W_F(Z)^4}
   =\frac{W_E(Y_E\otimes\chi)}{W_E(\chi)^4}.                       \tag{6}
$$
Use the ground calculation of [S6p-lower-two §3.2 (4)](S6p-lower-two.md), now with binary ground field. The two inverse leading digits over $F$ are $\omega,\omega^2$, since the quadratic has unramified torsion two and its leading digit cannot be made zero by any binary twist. Thus $R=N=1$ and $P_3=0$ in that calculation. For clarity the forward factor has inverse unit action $(s(-1)^{b+b})^{-1}=s^{-1}$, and the reverse factor after frame cancellation is $(-1)^{b+b}=1$. This establishes the left side of (6) as $m$. Over $E$ the single digit instead gives $\ell_E(\omega)^{-1}\Psi(a\omega^2+1)$, with $a,\ell_E$ taken for $Y_E$ at $c=1$. By [S6p-tower (1) and §3](S6p-tower.md) these data are $a=0$ and $\ell_E(x)=\Psi(e x)$ for $R_{1,e}$. Since $\Psi(1)=1$ and $\operatorname{Tr}(\omega)=1$, (6) gives $m=(-1)^e$. This works after length-one transfer as well. Only the tower labels are transferred. The level-one probes are evaluated directly over the current ground field.

### 4.2. The two monomials

Here $b=1$. The strict odd-index standard calculation of [S6-standard §1](S6-standard.md) in rank four gives
$$
 W(Y)^4=\theta_Y((1+w+w^3)^3)=s^3=s^{-1}=m
$$
for the centered test. The third digit is invisible as above. On the arithmetic side start with the raw inducing line $\beta$ of [S6-wild §1](S6-wild.md), with $\beta(1+u)=\pm i$, $\beta(u)=1$, $u^4=t(1+u)$ in equal characteristic. The permutation determinant is unramified quadratic, so the raw determinant at $t$ is $-\beta(1+u)^{-1}=\pm i$. The induction constant has fourth power one by duality. The four-unit Tate sum at $u^{-3}$ gives $(-1+\beta(1+u)^{-1})/\sqrt2$ by [S5-octic §1](S5-octic.md), whose fourth power is $-1$. Centering multiplies the fourth power by $(\pm i)^{-3}$ since the standard shift exponent is three. Thus the centered value is $\mp i$, proving the orientation of (1). Both the standard factor and its centering transfer by [Dyadic §4](Dyadic.md).

This calculation identifies the matrix-side target, with the individual binary test labels fixed by the lower comparisons. The equal-level arithmetic values on the rank-eight rows require their own calculation.
