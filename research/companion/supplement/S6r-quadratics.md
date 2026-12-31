# The four quartic inductions of index three

30 December 2026 · Arithmetic calculation for review

Use $L=F(u)$, $u^4=t(1+u)$, $\beta=\beta_+$ and the centered tests of [S6r-one-arith](S6r-one-arith.md). Take $V$ of rank two and Swan three over $L$ with determinant one at $u$. The four choices up to unramified twist are the two of type $I$ with determinant one and the two of type $J$ with determinant $\chi=\operatorname{AS}(1/u)$. I use the labels of [START-FIVE](START-FIVE.md), so the number after the letter is the exponent on $\zeta=\exp(2\pi\mathrm i/8)$ of the cubic value $G(\mathrm i)$ in [S5-arith §4.1](S5-arith.md) for $\operatorname{Ind}_{L/F}V$.

Set $X^0=\operatorname{Ind}_{L/F}(\beta V)$, $X=X^0\nu_z$ with $z^8=-1$ for $I$ and $z^8=1$ for $J$, and $W=W(X)$. In the following table $P$ is the centered ordinary product root and $P_\pm$ refers to $C_\pm$. All four phase columns are **exponents on $\zeta$**.

| Family | $P_{R_0}/W$ | $P_{R_1}/W$ | $P_+^2/W^3$ | $P_-/P_+$ | Split value $L$ of S6r-three |
|---|---:|---:|---:|---:|---|
| $I0$ | 4 | 0 | 3 | 5 | $\mathrm i$ |
| $I4$ | 0 | 4 | 7 | 1 | $-\mathrm i$ |
| $J2$ | 4 | 4 | 5 | 7 | $\mathrm i$ |
| $J6$ | 0 | 0 | 5 | 3 | $-\mathrm i$ |

These agree with [S6r-three (1)–(2)](S6r-three.md) at $a=1$, $b=1$ for $I$, $b=0$ for $J$. I calculate in $F=\mathbf F_2((t))$ with the constant-coefficient sign, using trace pullbacks throughout. The table transfers by [Dyadic §4](Dyadic.md) since the final representations and products have level at most $3/4$. The label within each determinant pair may be transported with the row. All unequal tests are constant within it by [S6p-assembly §1.1](S6p-assembly.md). The finite proof uses [S6r_quadratics.py](S6r_quadratics.py).

## 1. The inducing lines and the two small sums

Put
$$
 S=W_L(V),\qquad A=W_F(X^0)=W_L(\beta V),\qquad W=z^6A .
$$
Induction constants have square one by duality in characteristic two. The following intermediate table uses actual roots. Here $d$ is the quadratic field digit below.

| Family | $d$ | $S^2$ | $A$ |
|---|---:|---|---|
| $I0$ | 0 | 1 | $-1$ |
| $I4$ | 1 | 1 | $1$ |
| $J2$ | 0 | $-\mathrm i$ | $-1$ |
| $J6$ | 0 | $\mathrm i$ | $1$ |

Use [S5-arith §4](S5-arith.md) over $L_f=k((u))$ for $k=\mathbf F_{2^f}$, with $f=1$ on $I$ and $f=3$ on $J$. Let $\Psi$ denote its absolute trace sign. Take the quadratic $B=L_f(s)$ and inducing line $\mu$ for $V|_{L_f}$ with
$$
 u=\frac{P s^2}{1+s+d s^2},\qquad
 \mu(1+xs^2)=\Psi(Cx).
$$
On $I$ use $P=C=1$, $d=0,1$. On $J$ take any $P^3=P+1$, $C=P^2$, $d=0$. The tame part is trivial. The permutation sign is $\Delta=\operatorname{AS}(P/u+d)$ and the determinant gives
$$
 \mu(s)^2=(-1)^d\mu(1+s+d s^2).
$$
Try all first digits of $\mu$ with the prescribed squares. This includes all the required descents on $J$. Extending unramified by degree $f$ raises each root to its $f$th power by the odd cyclic permutation formula with the constant-coefficient sign. The resulting roots here determine the originals. Indeed $S^4=1,-1$ respectively by S5-arith §4, $A^4=1$ by [S6-one-standard §1](S6-one-standard.md), and $G(\mathrm i)^4=1$ by S5-arith §4.1.

For $S^2,A$ use the line sums of $\mu,\mu\beta_B$ with arguments $s^{-5},s^{-6}$, where subscripts on characters indicate norm pullback. The breaks are 2 and 3. The differential on $B$ is
$$
 \frac{\mathrm dt}{t}
 =s^2 J(s)\,\mathrm ds,\qquad
 J(s)=\frac{P}{(1+s+d s^2)(1+s+(d+P)s^2)}.
$$
Square the first answer, including the exterior line value $\mu(s)^5$. In the second include $\mu(s)^6\beta_B(s)^6$ and the induction constant $W_{L_f}(\Delta)=\Psi(P)$. Indeed its Tate sum with argument $u^{-2}$ leaves residue unit $P$ and the differential on $L_f$ is $\mathrm du/(1+u)$. For the cubic label use the $z^3=s$ calculation of S5-arith §4.1, with its own local variable $z$. Include the quadratic induction constant over $v^3=u$, which is also $\Psi(P)$. In that sum $\operatorname{AS}(P/v^3+d)$ at argument $v^{-6}$ leaves the unit $P$ modulo $v^2$, with differential $v^2\,\mathrm dv/(1+v^3)$. These are the functions `standard` and `cubic`. The results at a given $G$ do not depend on the choices left in $\mu$.

## 2. The two monomial products

Write $B_\pm$ for the rank-three off-diagonal parts of $\beta C_\pm^0|_L$ in [S6r-one-arith §2](S6r-one-arith.md). With $\eta$ the unramified sign, that calculation gives
$$
 B_+=\eta\chi B_-,\qquad B_-^\vee=\eta B_- .
$$
In fact the former ratio comes from the conjugate of $\chi$ which is $\eta\chi$ on the cubic field. Put $H(V)=W_L(V B_-)$. Its unramified shift exponent on $L$ is $10+6=16$. I claim
$$
 H(V)^2=G(\mathrm i)^2=
 \begin{cases}1&I,\\-1&J.\end{cases}
$$
On the tame cubic $M$ with $w^3=t$, $q=w/u$, $v^3=u$, the line inducing $B_-$ agrees on units with $\operatorname{AS}(q^{-5})$. Indeed the pullback of $\beta$ on $1+q^j$, $j=1,3,5$, has values $-\mathrm i,\mathrm i,1$ by $q^3=u/(1+u)$. Under $q\mapsto q/(1+q)$ they become $\mathrm i,\mathrm i,-1$. The quotient has values $-1,1,-1$, and is quadratic on units by S6r-one-arith §2. Since $q^{-5}\sim v^{-5}+v^{-1}$ modulo Artin–Schreier differences and integral terms, this changes the line of S5-arith §4.1 only by a quadratic of break one on units. The unramified ambiguity has order dividing four and disappears at exponent sixteen. Strict twisting against $V_M\operatorname{AS}(v^{-5})$ of break five gives a sign, proving the square identity.

Before either centering shift the two answers are $S H(V)$ against $C_-^0$ and $W_L(V\chi)H(V\chi)$ against $C_+^0$. For $I$ we have $V\chi=V\eta^d$ since $V\Delta=V$. Thus only the exponent five in $S$ detects this change. For $J$ we have $V\chi=V^\vee$, giving inverse values for both factors by duality and the even exponent sixteen. Using $S^4=-1$ in the latter case gives
$$
 \frac{P_+^2}{W^3}=z^{24} w_+^{42}\frac{S^2}{A^3},
 \qquad
 \frac{P_-}{P_+}=(w_-/w_+)^{21}
 \begin{cases}(-1)^d&I,\\-S^2&J.\end{cases}                       \tag{1}
$$

## 3. The two tower products

Set $M_e=\beta R_e|_L$, $e=0,1$. This entry has break $7/4$ and $W_L(M_e)^2=(-1)^{1+e}$ by [S6r-one-arith (1)](S6r-one-arith.md). I compute
$$
 T_e=\frac{W_L(M_e V)}{W_L(M_e)^2}
 =\begin{cases}
 1 & J,\ e=1,\\
 -1 & \text{otherwise}.
 \end{cases}                                                     \tag{2}
$$
This gives $P_{R_e}/W=(-1)^{1+e}T_e/A$, since $z^{16}=1$. The ratio $T_e$ has two-power order by [Deligne–Henniart 4.2](https://publications.ias.edu/sites/default/files/Number43.pdf#page=20) applied to $V-1-\det V$ against $M_e$. Indeed $M_e\chi=M_e^\vee$ so the remaining quotient is a sign. On passing to $L_f$ and then adjoining $v^5=t$, the resulting quotient is the $5f$th power, by induction in dimension zero and strict tame twisting on the two pure products of equal dimension and level. Consequently the sign in (2) is determined by that computation.

### 3.1. Reduction to two line sums

Use the tower field $N$ of [S6p-tower §1](S6p-tower.md) with leading parameter one, and the compositum $K=N L_f$ of [S6q-mixed §§2–3](S6q-mixed.md) with $j=1$. The notation in this section uses $v^5=t$. Thus $N/k((v))$ has prime $\pi$, $K$ has prime $\rho$, and
$$
 H=\pi^4/v,\quad H^3+e\pi^4 H^2=1+\pi^9+\pi^{12},\qquad
 u=\pi^5(1+e\pi+\pi\rho).
$$
The tower line $\lambda$ of break six may be taken first with binary constants, then pulled back by the unramified norm. Indeed the construction in S6p-tower §1 with $r=1$ and binary $e$ defines the quartic field and the cyclic equations over the binary field itself. The auxiliary constants $d_0,q$ are used only to check the central sign over enlarged constants. The same verification gives the induction on inertia and an unramified adjustment on the line. In particular $\lambda$ has order dividing four on units.

Over $L_f(v)$ the entry $M_e$ is induced from $K$ by the line $\gamma=\lambda_K\beta_K$. The degree $[K:L_f]=20$, the quartic step after the tame quintic has single jump seven, and the line has break $7+4(35/4-7)=14$. These are the field calculations in S6q-mixed with unchanged binary equations. After induction in dimension zero the required ratio is $W_K(\gamma V_K)/W_K(\gamma)^2$.

Put $Q=KB$. The quadratic $Q/K$ has jump five since the quadratic jump after tame quintic restriction is five, below the quartic jump seven. Thus $V_K$ is induced by $\mu_Q$. Its break is $7+4(15/2-7)=9$ and $\mu_Q$ has break $5+2(9-5)=13$. The line $\gamma_Q$ has break $5+2(14-5)=23$. The differential has orders 40 on $K$ and $86=2\cdot40+6$ on $Q$. Thus the common Tate argument is $c=\rho^{-55}$, of valuation $-110$ on $Q$. Write $U$ for the stationary unit modulo $\rho^7$ for $\gamma$ with this argument. Then $cU$ linearizes $\gamma$ on depth eight.

Let $E_Q(\xi)$ denote the normalized Gauss sum at $c$ for a line of break 23 **omitting** the exterior factor $\xi(c)^{-1}$. The formula computed by the script is
$$
 T_e^{5f}
 =\Delta_K(U)^{-1}(\det V)_K(\rho)^{55}
 \frac{E_Q(\gamma_Q\mu_Q)}{E_Q(\gamma_Q)} .                       \tag{3}
$$
Indeed induce the quotient of the two full line sums. Its denominator becomes $W_K(\gamma)W_K(\gamma\Delta_K)$. Restoring the target denominator contributes $\Delta_K(cU)^{-1}$ by strict twisting since $5<14/2$. The remaining exterior change is $\mu_Q(c)^{-1}$. On $K^\times$ this combines with $\Delta_K(c)^{-1}$ to give $(\det V)_K(c)^{-1}$ as claimed. No value of the tower line on a prime is needed.

### 3.2. Reproduction of (3)

The following are the finite series and trace operations in the script.

* Use `field(1,e,1)` of S6q_mixed with binary coefficients. It gives $\pi,u$ in $\rho$ and the unit of the differential multiplied by $\pi^{-15}$. Multiplying that unit by $(\pi/\rho^4)^{15}$ gives $J_K$ defined by $c\,\mathrm dt/t=\rho^{-15}J_K\,\mathrm d\rho$.
* In $P/u+d$ kill all negative even powers of $\rho$ by adding $g^2+g$, with $g$ of pole order ten. The result $D$ has pole order five. Use the prime $x=\rho^3(s^{-1}+g)$ of $Q$. Its equation $x^2+\rho^3x=\rho^6D$ determines $\rho$ by iteration of $\rho=(x^2+\rho^3 x)/(\rho^5 D)$. The denominator is a unit power series in $\rho$, so this contracts. Recover $s$ by $s=\rho^{10}/(\rho^{10}g+\rho^7 x)$. The additive unit for $c\,\mathrm dt/t=x^{-24}J_Q\,\mathrm dx$ is
$$
 J_Q=J_K(\rho)\,(\rho/x^2)^{-15} x^{-6}\,\mathrm d\rho/\mathrm dx .
$$
* Use multiplication determinants for all norms. For a prime $b$ of the lower field and prime $a$ above it in degree $h$, compute modulo $b^n$ by reducing along $b^i a^j$, $i<n$, $j<h$. These have successive distinct leading degrees. The constant term of the reduction of $a^h$ gives the prime norm. On $Q$ use the two maps to $K$ and $B$ through moduli $\rho^{15}$ and $s^3$, requiring $x^{30}$ and $x^{60}$ respectively. On $K$ use the maps to $N,L_f$ through $\pi^7,u^3$, and $u^4$ for the prime norm after removing one factor $u$. The script keeps $\rho$ and $s$ modulo $x^{72}$, with the base series through degree 84 in $\rho$ as in S6q-mixed. The additive units are needed only modulo $\rho^{15},x^{24}$.
* For $\gamma$ first take the unramified norm of the argument to binary constants, then the two indicated ramified norms. Use the two possible orientations of the tower character in [S6r-octic (6)](S6r-octic.md). For example the script checks that the norms of $1+\rho^{15}$ to $N$ and $L_f$ are $1+\pi^5+e\pi^6$ and $1$ at the respective precisions. The fifth exponent must be $2e$ modulo four for this digit to disappear. An earlier trial loop admitted surplus choices with the wrong fifth digit. I restrict the sums to the two actual orientations. The exponents on $\mathrm i$ at $1+\pi^j$, $j=1,\ldots,6$, are
$$
 (a,2a,b,0,d',2),\qquad
 (a,b,d')=\begin{cases}(1,3,0),(3,1,0)&e=0,\\(0,1,2),(0,3,2)&e=1.\end{cases}
$$
The algorithm divides by successive generators to read each character. In $k$ use the binary basis $1,P_0,P_0^2$ for $P_0^3=P_0+1$, with just $1$ in degree one.
* For a line $\xi$ of break $n$ and differential unit $J$ at the chosen argument, form $G$ by $\xi(1+b x^j)=\Psi(b[x^{n-j}]G)$ for $j>n/2$ through $n$, with the appropriate prime $x$. These groups are additive modulo depth $n+1$. The Tate sum after averaging leaves $G/J$ modulo $x^{\lceil n/2\rceil}$, by trace duality. At odd $n$ use this unit $V_0$ directly with value $\Psi([x^n]J V_0)\xi(V_0)^{-1}$. At even $n$ sum over the additional free digit at $n/2$ and divide by $\sqrt{|k|}$. Only the stationary unit is required at $n=14$. At $n=2$ in §1 the square of the normalized sum is computed by integer arithmetic.

For each $P=1$ with $d=0,1$ and each of the three roots of $P^3=P+1$ with $d=0$, the script tries all $2^f$ first digits of $\mu$ and both tower orientations at each $e$. It checks (3) gives the right side of (2) in every case. The check includes all possible descents without deciding which surplus choices themselves descend. It also checks the two small sums and cubic label from §1, then evaluates (1) and the two tower quotients. This completes the arithmetic table.
